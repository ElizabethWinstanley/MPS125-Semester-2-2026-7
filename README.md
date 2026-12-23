# MPS125: Mathematical Modelling — Semester 2 Online Lecture Notes

This repository contains the MyST Markdown / Jupyter Book source for the Semester 2 lecture notes of **MPS125: Mathematical Modelling**, configured to automatically build and publish HTML pages via GitHub Actions and GitHub Pages.

## Repository Contents

- `index.md` — Homepage (Module Information, Copyright statement, and editable `start_counters` YAML header).
- `lecture21.md` – `lecture40.md` — Verbatim Markdown source for Lectures 21 to 40 (one file per lecture).
- `Images/` — Place your 38 `.png` figure files here (see `Images/README.txt` for the exact filename list).
- `_config.yml` & `_toc.yml` — Jupyter Book configuration and lecture ordering.
- `_ext/custom_counters.py` — Custom Sphinx extension that dynamically computes cross-page lecture, subsection, equation, figure, table, definition, example, proposition, theorem, and homework exercise numbers from the starting values in `index.md`.
- `_static/custom.css` — Styling matching the Sheffield MPS online lecture notes layout.
- `.github/workflows/deploy.yml` — GitHub Actions workflow that automatically rebuilds and redeploys HTML whenever you commit changes to `main`.

## Editing Starting Counters

Open `index.md` and edit the `start_counters:` block at the top of the file:

```yaml
---
start_counters:
  lecture: 21
  equation: 254
  figure: 30
  table: 1
  definition: 17
  example: 32
  proposition: 5
  theorem: 1
  exercise: 47
---
```

Commit the change on GitHub and all pages and cross-references will automatically renumber on rebuild.

## Deploying on GitHub Pages

1. Create a new **Public** repository on GitHub (default branch `main`).
2. Copy your 38 `.png` files into the `Images/` folder.
3. Push all files—including `.github/workflows/deploy.yml`—to `main`.
4. On GitHub, go to **Settings → Pages → Build and deployment → Source** and choose **GitHub Actions**.
5. Check the **Actions** tab: once **Build and Deploy MPS125 Notes** finishes (1–2 minutes), your live site will be available at `https://<username>.github.io/<repo-name>/`.
