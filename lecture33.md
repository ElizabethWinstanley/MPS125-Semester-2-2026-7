(lec:spiral_centre)=
# Spirals and centres

Last lecture, we examined linear planar autonomous systems, as described by Equations ({eq}`eq:plan_lin_matrix`), but where the eigenvalues of the matrix $A$ are both real. In that situation, the origin is either a saddle or a node (Figures {numref}`%s <fig:plan_lin_ex_plot>`, {numref}`%s <fig:phase_plane_un>`, and {numref}`%s <fig:saddle_ex>`). In this lecture, we will look at situations where the eigenvalues are not real.

In this case, the eigenvalues are given by (Equation {eq}`eq:eval_td`)

\begin{align}
\lambda = \frac{T \pm \sqrt{T^2-4D}}{2},
\end{align}

where $T^2<4D$. It is convenient to define $\sigma=T/2$ and $\omega=\sqrt{4D-T^2}/2$ so that

\begin{align}
\lambda_{1} &= \sigma + {\rm i}\omega,\\
\lambda_{2} &= \overline{\lambda}_{1} = \sigma -{\rm i}\omega.
\label{eq:sigma_omega}
\end{align}

Recall from your Core module that $\overline{\lambda}_{1}$ is called the **complex conjugate** of $\lambda_{1}$. The eigenvectors are also complex, and can be written as

\begin{align}
\label{eq:complex_ev_w1}
{\bf W}_1 &= \left(\begin{array}{c}1\\ z\end{array}\right), \\
\label{eq:complex_ev_w2}
{\bf W}_2 &= \overline{\bf W}_1,
\end{align}

where

\begin{align}
\label{eq:complex_ev_z}
z = \frac{\sigma + {\rm i}\omega - a_{11}}{a_{12}},
\end{align}

recalling that

\begin{align}
A = \left(\begin{array}{cc}a_{11}&a_{12}\\
a_{21}&a_{22}\end{array}\right).
\end{align}

You will prove Equations ({eq}`eq:complex_ev_w1`), ({eq}`eq:complex_ev_w2`), and ({eq}`eq:complex_ev_z`) as a homework exercise. From Equation ({eq}`eq:plan_lin_sol`), we have

\begin{align}
{\bf S}(t)= \alpha_{0}\exp(\lambda_{1}t){\bf W}_1 + \beta_{0}\exp(\lambda_{2}t) {\bf W}_2,
\label{eq:plan_lin_sol2}
\end{align}

and so

\begin{align}
\label{eq:plan_lin_sol_complex}
{\bf S}(t)= \exp(\sigma t)\left[\alpha_{0}\exp({\rm i}\omega t)\left(\begin{array}{c}1\\ z\end{array}\right)+ \beta_{0}\exp(-{\rm i}\omega t)\left(\begin{array}{c}1\\ \overline{z}\end{array}\right)\right].
\end{align}

```{figure} Images/mps125_complex2real.png
---
width: 10cm
name: fig:complex2real
---
We show $\alpha_{0}\exp({\rm i}\omega t)$ and $\alpha_{0}\exp({\rm i}\omega t)+\beta_{0}\exp(-{\rm i}\omega t)$ on an Argand diagram, in the case $\alpha_0,\beta_0>0$. The length of the line from the origin to $\alpha_{0}\exp({\rm i}\omega t)$ is $\alpha_0$. The length of the line from $\alpha_{0}\exp({\rm i}\omega t)$ to $\alpha_{0}\exp({\rm i}\omega t)+\beta_{0}\exp(-{\rm i}\omega t)$ is $\beta_0$. We see that $\alpha_{0}\exp({\rm i}\omega t)+\beta_{0}\exp(-{\rm i}\omega t)$ will only hit the real axis if $\alpha_{0} = \beta_{0}$.
```

For ${\bf S}(t)$ to be real, we require that $\alpha_{0} = \beta_{0}$, as shown graphically in {numref}`Figure %s <fig:complex2real>`.

In this case, we define $\theta$ and $r$ so that $z= r\exp({\rm i}\theta)$, giving

\begin{align}
{\bf S}(t)&= \exp(\sigma t)\left[\alpha_{0}\exp({\rm i}\omega t)\left(\begin{array}{c}1\\ z\end{array}\right)+ \alpha_{0}\exp(-{\rm i}\omega t)\left(\begin{array}{c}1\\ \overline{z}\end{array}\right)\right]\nonumber \\
&= \exp(\sigma t)\left[\alpha_{0}\exp({\rm i}\omega t)\left(\begin{array}{c}1\\  r\exp({\rm i}\theta)\end{array}\right)+ \alpha_{0}\exp(-i\omega t)\left(\begin{array}{c}1\\  r\exp(-{\rm i}\theta)\end{array}\right)\right]\nonumber \\
&= \alpha_{0}\exp(\sigma t)\left[\left(\begin{array}{c}\exp({\rm i}\omega t)\\  r\exp[{\rm i}(\theta+\omega t)]\end{array}\right)+ \left(\begin{array}{c}\exp(-{\rm i}\omega t)\\  r\exp[-{\rm i}(\theta+\omega t)]\end{array}\right)\right]\nonumber \\
&= 2\alpha_{0}\exp(\sigma t)\left(\begin{array}{c}\cos(\omega t) \\ r\cos(\omega t + \theta)\end{array}\right).
\end{align}

Recalling that

\begin{align}
{\bf S}(t)=\left(\begin{array}{c}U(t)\\ V(t)\end{array}\right),
\end{align}

and substituting in initial values $U(0)= U_{0}$ and $V(0)= V_{0}$ gives

\begin{align}
\label{eq:lin_plan_complex_sol1}
U(t)& = U_{0}\exp(\sigma t)\cos(\omega t)\\
\label{eq:lin_plan_complex_sol2}
V(t)& = \frac{V_{0}}{\cos(\theta)}\exp(\sigma t)\cos(\omega t+\theta).
\end{align}

The derivation from Equation ({eq}`eq:plan_lin_sol2`) to ({eq}`eq:lin_plan_complex_sol2`) may seem a bit daunting! But don't worry if you do not understand it fully. The important thing is that you can put the results into practice. Let's look at Equations ({eq}`eq:lin_plan_complex_sol1`--{eq}`eq:lin_plan_complex_sol2`) and use them to give us insight into some general properties of the corresponding phase plot. We see that both $U(t)$ and $V(t)$ oscillate over time, bounded by $|U_{0}\exp(\sigma t)|$ and $\big|\frac{V_{0}}{\cos \theta}\exp(\sigma t)\big|$ respectively. This means that trajectories oscillate around the origin, growing or shrinking depending on the sign of $\sigma$. There are three cases.

- If $\sigma<0$ then this bound decreases in magnitude over time, towards zero. Hence trajectories spiral in. This case is called a **stable spiral**.

- If $\sigma=0$ then trajectories form closed loops. We call this kind of equilibrium point a **centre**.

- If $\sigma>0$ then trajectories spiral out. This is called an **unstable spiral**.

These cases, together with the three cases from last lecture (unstable node, stable node, and saddle) constitute the classification of equilibrium points. We summarise these in the following.

````{prf:definition}

For the linear planar autonomous system from Equation ({eq}`eq:plan_lin_matrix`), if the determinant of $A$ is non-zero so that there is a single equilibrium point at the origin, we say that the **classification** or **nature** of the origin ${\bf 0}$ is one of the following, dependent upon the trace $T$ and the determinant $D$ of $A$.

- If $D<0$ then ${\bf 0}$ is a **saddle**.

- If $D>0$, $T>0$, and $4D\leq T^2$ then ${\bf 0}$ is an **unstable node**. If, in addition to this, $4D=T^2$ then ${\bf 0}$ is an **unstable degenerate node**.

- If $D>0$, $T<0$, and $4D\leq T^2$ then ${\bf 0}$ is a **stable node**. If, in addition to this, $4D=T^2$ then ${\bf 0}$ is a **stable degenerate node**.

- If $D>0$, $T>0$, and $4D> T^2$ then ${\bf 0}$ is an **unstable spiral**.

- If $D>0$, $T<0$, and $4D> T^2$ then ${\bf 0}$ is a **stable spiral**.

- If $D>0$ and $T=0$, then ${\bf 0}$ is a **centre**.
````

These cases are summarized in {numref}`Figure %s <fig:eqpt_classification>`. Notice that an equilibrium point is stable iff $T<0$ and $D>0$.

```{figure} Images/mps125_eqpt_classification.png
---
width: 11.7cm
name: fig:eqpt_classification
---
Classification of equilibrium points.
```

````{prf:example}

For the system of ODEs in Equation ({eq}`eq:plan_lin_matrix`) with

\begin{align}
A = \left(\begin{array}{cc} 1 & -3 \\
2 & -2 \end{array}\right).
\label{eq:spiral_ex}
\end{align}

state the nature of the equilibrium point (i.e. whether it is a saddle, stable node, or unstable node) and sketch a phase portrait.
````

**Solution.** The trace of $A$ is $T=-1$ and the determinant is $D=4$. Since $D>0$ and $T<0$ the equilibrium point is stable. Since $T^2-4D=-15<0$, it is a spiral. Equations ({eq}`eq:lin_plan_complex_sol1`--{eq}`eq:lin_plan_complex_sol2`) can be used to calculate the trajectories explicitly. However, for a qualitative sketch, there is no need to go to all this bother. We know that trajectories spiral towards the origin, so the final thing we need to know is whether they are clockwise or anticlockwise. A simple way to check this is to find $\dot{U}$ and $\dot{V}$ for a single point. For example, if $U=1$ and $V=0$ then, by Equations ({eq}`eq:plan_lin_matrix`) and ({eq}`eq:spiral_ex`),

\begin{align}
\left(\begin{array}{c} \dot{U} \\
\dot{V} \end{array}\right) = \left(\begin{array}{cc} 1 & -3 \\
2 & -2 \end{array}\right)\left(\begin{array}{c} 1 \\
0 \end{array}\right)=\left(\begin{array}{c} 1 \\
2 \end{array}\right),
\end{align}

which points up. Therefore trajectories cross the positive $U$ half-axis from below to above, so the spiral is anti-clockwise. A sketch is given in {numref}`Figure %s <fig:spiral_ex>`.

```{figure} Images/mps125_spiral_ex.png
---
width: 10cm
name: fig:spiral_ex
---
A stable spiral.
```

---

(sec:spiral_centre_ex)=
## {numref}`Lecture %s <lec:spiral_centre>` Homework exercises

````{homework}
1. For the system of ODEs in Equation ({eq}`eq:plan_lin_matrix`) with the following values of $A$, state the nature of the equilibrium point and sketch a phase portrait.

   \begin{align*}
   \mbox{(a) }A &= \left(\begin{array}{cc} -1 & 2 \\
   -2 & -1 \end{array}\right), \\
   \mbox{(b) }A &= \left(\begin{array}{cc} 1 & -2 \\
   2 & 1 \end{array}\right), \\
   \mbox{(c) }A &= \left(\begin{array}{cc} 1 & 2 \\
   2 & -1 \end{array}\right).
   \end{align*}

2. Suppose that the eigenvectors of

   \begin{align*}
   A = \left(\begin{array}{cc}a_{11}&a_{12}\\
   a_{21}&a_{22}\end{array}\right)
   \end{align*}

   are nonreal. Derive the formulae for the eigenvectors of $A$ given in Equations ({eq}`eq:complex_ev_w1`), ({eq}`eq:complex_ev_w2`), and ({eq}`eq:complex_ev_z`).
````
