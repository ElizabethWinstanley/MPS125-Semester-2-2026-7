r"""
Sphinx extension for dynamic cross-page numbering with editable starting counters
read directly from the YAML front matter of index.md.

Supports:
  - Lectures / Sections (starting at 21 -> Lectures 21..40, subsections 25.1, 38.2, etc.)
  - Unnumbered Homework Exercises headings (matching LaTeX \subsection*)
  - Equations across all pages (including multi-line align environments with multiple
    \label{...} targets and \nonumber lines) starting at 254
  - Figures (starting at 30) and Tables (starting at 1)
  - Definitions (starting at 17), Examples (starting at 32), Propositions (starting at 5),
    and Theorems (starting at 1) via sphinx-proof
  - Continuous Homework Exercises lists across lectures (starting at 47)
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any, Dict, List, Tuple

import yaml
from docutils import nodes
from docutils.parsers.rst import Directive
from sphinx.application import Sphinx
from sphinx.util import logging
from sphinx.util.docutils import SphinxRole
from sphinx_proof.nodes import NODE_TYPES

logger = logging.getLogger(__name__)

DEFAULT_COUNTERS: Dict[str, int] = {
    "lecture": 21,
    "equation": 254,
    "figure": 30,
    "table": 1,
    "definition": 17,
    "example": 32,
    "proposition": 5,
    "theorem": 1,
    "exercise": 47,
}

PROOF_COUNTER_TYPES = ("definition", "example", "proposition", "theorem")


# ---------------------------------------------------------------------------
# Custom docutils nodes, role, and directive
# ---------------------------------------------------------------------------
class eq_ref_node(nodes.Inline, nodes.Element):
    """Placeholder node for a dynamic cross-page equation reference."""


class homework_container(nodes.General, nodes.Element):
    """Wrapper container for a lecture's continuous homework exercise list."""


def visit_eq_ref_html(self, node):
    pass


def depart_eq_ref_html(self, node):
    pass


def visit_homework_html(self, node):
    self.body.append(self.starttag(node, "div", CLASS="homework-list"))


def depart_homework_html(self, node):
    self.body.append("</div>\n")


def visit_proof_enumerable_html(self, node):
    self.body.append(self.starttag(node, "div", CLASS="admonition"))


def depart_proof_enumerable_html(self, node):
    proof_numbers = getattr(self.builder.env, "_custom_proof_numbers_by_id", {})
    node_ids = node.attributes.get("ids", [])
    docname = getattr(self.builder, "current_docname", "")
    number = next(
        (
            proof_numbers[(docname, node_id)]
            for node_id in node_ids
            if (docname, node_id) in proof_numbers
        ),
        None,
    )
    if number is not None:
        proof_type = (
            node.attributes.get("type")
            or node.attributes.get("countertype")
            or node.attributes.get("realtype")
            or ""
        )
        for idx in range(len(self.body) - 1, -1, -1):
            if 'class="caption-number"' in self.body[idx]:
                self.body[idx + 1] = f"{proof_type.title()} {number} "
                break
    self.body.append("</div>")


class EqRefRole(SphinxRole):
    """Role {eq}`label` that resolves to the dynamic equation number (without extra parens)."""

    def run(self):
        target = self.text.strip()
        node = eq_ref_node(target=target)
        return [node], []


class HomeworkDirective(Directive):
    """Directive ```{homework} ... ``` whose top-level ordered list continues across lectures."""

    has_content = True

    def run(self):
        container = homework_container()
        self.state.nested_parse(self.content, self.content_offset, container)
        return [container]


# ---------------------------------------------------------------------------
# LaTeX align-line parser for exact LaTeX-equivalent equation numbering
# ---------------------------------------------------------------------------
def _split_top_level_lines(content: str) -> List[Tuple[str, str]]:
    """Split align body on top-level \\\\ (ignoring nested array/cases/matrix environments)."""
    parts: List[Tuple[str, str]] = []
    cur: List[str] = []
    depth = 0
    i = 0
    n = len(content)
    while i < n:
        if content.startswith(r"\begin{", i):
            depth += 1
            cur.append(r"\begin{")
            i += 7
        elif content.startswith(r"\end{", i):
            depth = max(0, depth - 1)
            cur.append(r"\end{")
            i += 5
        elif depth == 0 and content.startswith(r"\\", i):
            j = i + 2
            m_opt = re.match(r"\s*\[[^\]]*\]", content[j:])
            sep = r"\\"
            if m_opt:
                sep += m_opt.group(0)
                j += len(m_opt.group(0))
            parts.append(("".join(cur), sep))
            cur = []
            i = j
        else:
            cur.append(content[i])
            i += 1
    parts.append(("".join(cur), ""))
    return parts


def _parse_math_block(raw_text: str) -> Dict[str, Any]:
    """Inspect a math_block's raw LaTeX and identify which lines are numbered and their labels."""
    text = raw_text.strip()
    m = re.match(r"^\\begin\{(align\*?|equation\*?)\}(.*)\\end\{\1\}$", text, re.S)
    if not m:
        return {"numbered": False, "env": None, "lines": []}

    env = m.group(1)
    body = m.group(2)
    if env.endswith("*"):
        return {"numbered": False, "env": env, "lines": []}

    if env == "equation":
        if r"\nonumber" in body or r"\notag" in body:
            return {"numbered": False, "env": env, "lines": []}
        labels = [l.strip() for l in re.findall(r"\\label\{([^}]+)\}", body)]
        return {
            "numbered": True,
            "env": env,
            "lines": [{"text": body, "sep": "", "numbered": True, "labels": labels}],
        }

    # env == "align"
    row_parts = _split_top_level_lines(body)
    parsed_lines = []
    any_numbered = False
    for row_text, sep in row_parts:
        if not row_text.strip():
            parsed_lines.append({"text": row_text, "sep": sep, "numbered": False, "labels": []})
            continue
        is_num = (r"\nonumber" not in row_text) and (r"\notag" not in row_text)
        labels = [l.strip() for l in re.findall(r"\\label\{([^}]+)\}", row_text)] if is_num else []
        if is_num:
            any_numbered = True
        parsed_lines.append({"text": row_text, "sep": sep, "numbered": is_num, "labels": labels})

    return {"numbered": any_numbered, "env": env, "lines": parsed_lines}


def _make_anchor_id(label: str) -> str:
    """Produce a clean HTML anchor ID for an equation label."""
    safe = re.sub(r"[^a-zA-Z0-9_\-]+", "-", label.strip()).strip("-")
    return f"equation-{safe}"


# ---------------------------------------------------------------------------
# Reading editable starting counters from index.md YAML front matter
# ---------------------------------------------------------------------------
def _read_start_counters(srcdir: Path) -> Dict[str, int]:
    counters = dict(DEFAULT_COUNTERS)
    index_path = srcdir / "index.md"
    if not index_path.exists():
        return counters
    text = index_path.read_text(encoding="utf-8")
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not m:
        return counters
    try:
        meta = yaml.safe_load(m.group(1)) or {}
    except Exception as exc:
        logger.warning(f"[custom_counters] Could not parse index.md front matter: {exc}")
        return counters
    sc = meta.get("start_counters", {})
    if isinstance(sc, dict):
        for k, v in sc.items():
            if k in counters and isinstance(v, int):
                counters[k] = v
    return counters


def _get_toc_order(env) -> List[str]:
    """Return all document names in exact _toc.yml depth-first order."""
    order: List[str] = []
    visited = set()

    def walk(docname: str):
        if docname in visited:
            return
        visited.add(docname)
        order.append(docname)
        for child in env.toctree_includes.get(docname, []):
            walk(child)

    walk(env.config.master_doc)
    # Append any remaining docs not linked in toctree
    for docname in sorted(env.found_docs):
        if docname not in visited:
            order.append(docname)
    return order


# ---------------------------------------------------------------------------
# Sphinx build lifecycle hooks
# ---------------------------------------------------------------------------
def on_builder_inited(app: Sphinx):
    counters = _read_start_counters(Path(app.srcdir))
    app.env._custom_start_counters = counters
    app.env._custom_offsets_applied = False
    if not hasattr(app.env, "_custom_math_blocks"):
        app.env._custom_math_blocks = {}
    if not hasattr(app.env, "_custom_hw_counts"):
        app.env._custom_hw_counts = {}
    if not hasattr(app.env, "_custom_hw_heading_ids"):
        app.env._custom_hw_heading_ids = {}
    if not hasattr(app.env, "_custom_proof_nodes"):
        app.env._custom_proof_nodes = {}


def on_env_purge_doc(app: Sphinx, env, docname: str):
    for attr in ("_custom_math_blocks", "_custom_hw_counts", "_custom_hw_heading_ids", "_custom_proof_nodes"):
        d = getattr(env, attr, None)
        if isinstance(d, dict):
            d.pop(docname, None)


def on_doctree_read(app: Sphinx, doctree: nodes.document):
    env = app.env
    docname = env.docname

    # 1. Record math blocks in document order
    blocks = []
    for node in doctree.traverse(nodes.math_block):
        blocks.append(_parse_math_block(node.astext()))
    env._custom_math_blocks[docname] = blocks

    # 2. Record homework exercise counts in document order
    hw_counts = []
    for hw_node in doctree.traverse(homework_container):
        count = 0
        for child in hw_node.children:
            if isinstance(child, nodes.enumerated_list):
                count = sum(1 for li in child.children if isinstance(li, nodes.list_item))
                break
        hw_counts.append(count)
    env._custom_hw_counts[docname] = hw_counts

    # 3. Record section IDs for unnumbered "Homework exercises" headings
    hw_heading_ids = set()
    for sec in doctree.traverse(nodes.section):
        title_node = sec.next_node(nodes.title)
        if title_node is not None and "homework exercises" in title_node.astext().lower():
            for sec_id in sec.get("ids", []):
                hw_heading_ids.add(sec_id)
    env._custom_hw_heading_ids[docname] = hw_heading_ids

    # Record sphinx-proof directives in document order for stable numbering.
    proof_nodes = []
    for proof_type, node_type in NODE_TYPES.items():
        if proof_type not in PROOF_COUNTER_TYPES:
            continue
        for proof_node in doctree.findall(node_type):
            proof_nodes.append((proof_node.line or 0, proof_type, proof_node.get("ids", [])))
    proof_nodes.sort(key=lambda item: item[0])
    proof_nodes = [(proof_type, node_ids) for _, proof_type, node_ids in proof_nodes]
    env._custom_proof_nodes[docname] = proof_nodes


def on_env_updated(app: Sphinx, env):
    counters = getattr(env, "_custom_start_counters", DEFAULT_COUNTERS)
    toc_order = _get_toc_order(env)
    master_doc = env.config.master_doc

    # Avoid double-applying offsets if env-updated runs more than once in-memory
    if not getattr(env, "_custom_offsets_applied", False):
        # 1. Shift lecture / section numbers (and unnumber Homework exercises headings)
        lec_offset = counters["lecture"] - 1
        for docname, secmap in env.toc_secnumbers.items():
            if docname == master_doc:
                continue
            hw_ids = env._custom_hw_heading_ids.get(docname, set())
            for hw_id in list(hw_ids):
                secmap.pop(hw_id, None)
            if lec_offset != 0:
                for anchor, num_tuple in list(secmap.items()):
                    if num_tuple:
                        secmap[anchor] = (num_tuple[0] + lec_offset,) + num_tuple[1:]

        # 2. Shift figure, table, definition, example, proposition, theorem counters
        fig_offsets = {
            "figure": counters["figure"] - 1,
            "table": counters["table"] - 1,
        }
        for docname, ftype_map in env.toc_fignumbers.items():
            for ftype, offset in fig_offsets.items():
                if offset == 0 or ftype not in ftype_map:
                    continue
                for fig_id, num_tuple in list(ftype_map[ftype].items()):
                    if num_tuple:
                        ftype_map[ftype][fig_id] = (num_tuple[0] + offset,) + num_tuple[1:]

        env._custom_offsets_applied = True

    # Assign continuous sphinx-proof numbers across the exact TOC order.
    proof_numbers = {
        "definition": counters["definition"] - 1,
        "example": counters["example"] - 1,
        "proposition": counters["proposition"] - 1,
        "theorem": counters["theorem"] - 1,
    }
    proof_numbers_by_id = {}
    for docname in toc_order:
        ftype_map = env.toc_fignumbers.setdefault(docname, {})
        for proof_type, node_ids in env._custom_proof_nodes.get(docname, []):
            proof_numbers[proof_type] += 1
            number = (proof_numbers[proof_type],)
            proof_type_map = ftype_map.setdefault(proof_type, {})
            for node_id in node_ids:
                proof_type_map[node_id] = number
                proof_numbers_by_id[(docname, node_id)] = proof_numbers[proof_type]
    env._custom_proof_numbers_by_id = proof_numbers_by_id

    # 3. Assign global equation numbers across TOC order
    eq_num = counters["equation"] - 1
    eq_assignments: Dict[str, List[Dict[int, int]]] = {}
    eq_labels: Dict[str, Tuple[str, int, str]] = {}

    for docname in toc_order:
        doc_blocks = env._custom_math_blocks.get(docname, [])
        doc_assign = []
        for blk in doc_blocks:
            line_nums: Dict[int, int] = {}
            if blk["numbered"]:
                for idx, line_info in enumerate(blk["lines"]):
                    if line_info["numbered"]:
                        eq_num += 1
                        line_nums[idx] = eq_num
                        for lbl in line_info["labels"]:
                            eq_labels[lbl] = (docname, eq_num, _make_anchor_id(lbl))
            doc_assign.append(line_nums)
        eq_assignments[docname] = doc_assign

    env._custom_eq_assignments = eq_assignments
    env._custom_eq_labels = eq_labels

    # 4. Assign continuous homework exercise starting numbers across TOC order
    ex_num = counters["exercise"]
    hw_starts: Dict[str, List[int]] = {}
    for docname in toc_order:
        counts = env._custom_hw_counts.get(docname, [])
        starts = []
        for cnt in counts:
            starts.append(ex_num)
            ex_num += cnt
        hw_starts[docname] = starts
    env._custom_hw_starts = hw_starts


def on_doctree_resolved(app: Sphinx, doctree: nodes.document, fromdocname: str):
    env = app.env
    builder = app.builder

    # 1. Inject \tag{N} and HTML anchors into every math_block
    doc_blocks = env._custom_math_blocks.get(fromdocname, [])
    doc_assign = env._custom_eq_assignments.get(fromdocname, [])
    math_nodes = list(doctree.traverse(nodes.math_block))

    for idx, node in enumerate(math_nodes):
        # Prevent Sphinx from adding an external duplicate eqno span
        node["number"] = None
        if idx >= len(doc_blocks) or idx >= len(doc_assign):
            continue
        blk = doc_blocks[idx]
        line_nums = doc_assign[idx]
        if not blk["numbered"] or not line_nums:
            continue

        new_parts = []
        block_ids = list(node.get("ids", []))
        for line_idx, line_info in enumerate(blk["lines"]):
            text = line_info["text"]
            sep = line_info["sep"]
            if line_idx in line_nums:
                num = line_nums[line_idx]
                for lbl in line_info["labels"]:
                    anchor_id = _make_anchor_id(lbl)
                    if anchor_id not in block_ids:
                        block_ids.append(anchor_id)
                # Strip \label{...} so MathJax does not duplicate-label or warn
                text_clean = re.sub(r"\\label\{[^}]+\}\s*", "", text)
                text_tagged = f"{text_clean.rstrip()} \\tag{{{num}}}"
                new_parts.append(text_tagged + sep)
            else:
                new_parts.append(text + sep)

        env_name = blk["env"]
        rebuilt = f"\\begin{{{env_name}}}\n" + "".join(new_parts).strip() + f"\n\\end{{{env_name}}}"
        node["ids"] = block_ids
        node["nowrap"] = True
        node.clear()
        node += nodes.Text(rebuilt)

    # 2. Resolve all {eq}`label` references across pages
    eq_labels = getattr(env, "_custom_eq_labels", {})
    for ref_node in list(doctree.traverse(eq_ref_node)):
        target = ref_node["target"]
        if target in eq_labels:
            target_doc, num, anchor_id = eq_labels[target]
            uri = builder.get_relative_uri(fromdocname, target_doc) + f"#{anchor_id}"
            link = nodes.reference("", str(num), internal=True, refuri=uri, classes=["eq-ref"])
            ref_node.replace_self(link)
        else:
            logger.warning(f"[custom_counters] Equation label not found: {target} (in {fromdocname})")
            ref_node.replace_self(nodes.Text(f"??({target})"))

    # 3. Apply continuous starting exercise numbers to homework lists
    starts = env._custom_hw_starts.get(fromdocname, [])
    hw_nodes = list(doctree.traverse(homework_container))
    for hw_node, start_num in zip(hw_nodes, starts):
        for child in hw_node.children:
            if isinstance(child, nodes.enumerated_list):
                child["start"] = start_num
                break


def setup(app: Sphinx):
    app.add_node(eq_ref_node, html=(visit_eq_ref_html, depart_eq_ref_html))
    app.add_node(homework_container, html=(visit_homework_html, depart_homework_html))
    for node_type in NODE_TYPES.values():
        app.add_node(
            node_type,
            html=(visit_proof_enumerable_html, depart_proof_enumerable_html),
            override=True,
        )
    app.add_role("eq", EqRefRole(), override=True)
    app.add_directive("homework", HomeworkDirective)

    app.connect("builder-inited", on_builder_inited)
    app.connect("env-purge-doc", on_env_purge_doc)
    app.connect("doctree-read", on_doctree_read)
    app.connect("env-updated", on_env_updated, priority=900)
    app.connect("doctree-resolved", on_doctree_resolved, priority=900)

    return {
        "version": "1.0",
        "parallel_read_safe": True,
        "parallel_write_safe": True,
    }
