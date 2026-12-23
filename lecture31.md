(lec:lin_planar)=
# Linear planar systems

Last lecture, we learned a simple graphical technique for finding qualitative solutions to planar autonomous systems of ODEs (such as in Equations {eq}`eq:planar_system1`-{eq}`eq:planar_system2`). The nice thing about this is it is super simple -- as easy as joining the dots on a picture! The bad thing is it does not give us much precise information. For example, in {numref}`Figure %s <fig:phase_plane_sp>`, there is a circular trajectory drawn. But how do we really know that this is a closed loop rather than a spiral inwards or outwards? We have plotted trajectory arrows for $-1.8<U<5$ and $-1.2<V<1.7$ but what happens outside that region? How do we know whether or not there is important information outside that region? Altogether, the ‘join the dots' method is cute and simple, but leaves us with a lot of questions.

In the next few lectures, we will start to develop methods for incorporating more accurate information into the phase portrait. The starting point will be to consider a particular class of planar autonomous systems, whereby $f_1(U,V)$ and $f_2(U,V)$ are linear functions (in Equations {eq}`eq:planar_system1`-{eq}`eq:planar_system2`).

````{prf:definition}

A **planar linear autonomous system of ODEs** is one given by the following equations

\begin{align}
\label{eq:planar_lin_system1}
\dot{U}&=a_{11}U+a_{12}V, \\
\label{eq:planar_lin_system2}
\dot{V}&=a_{21}U+a_{22}V,
\end{align}

where $a_{11}$, $a_{12}$, $a_{21}$, and $a_{22}$ are constants.
````

The great thing about planar linear autonomous systems is that, unlike most nonlinear systems, we can solve them exactly. Furthermore, as we will show in {numref}`Lecture %s <lec:lin2nonlin>`, many of the qualitative features of their solutions can be used in the nonlinear case.

To find the solution to Equations ({eq}`eq:planar_lin_system1`-{eq}`eq:planar_lin_system2`), it helps to put them in the following matrix form

\begin{align}
\label{eq:plan_lin_matrix}
\dot{\bf S} = A{\bf S}
\end{align}

where

\begin{align}
{\bf S}=\left(\begin{array}{c}U \\ V\end{array}\right)
\, \mbox{ and }\,
A = \left(\begin{array}{cc}a_{11}&a_{12}\\
a_{21}&a_{22}\end{array}\right).
\end{align}

Notice that if $\det(A)\neq 0$ then Equation ({eq}`eq:plan_lin_matrix`) has a single equilibrium point at the origin. Why? Well $\det(A)\neq 0$ means that the matrix is invertible, so ${\bf S}=A^{-1}\dot{\bf S}$. Equilibrium points occur when $\dot{\bf S}={\bf 0}$ so ${\bf S}=A^{-1}\dot{\bf S}={\bf 0}$.

Our starting point for analysing Equation ({eq}`eq:plan_lin_matrix`) will be to look for straight-line trajectories. In particular, we look for vectors ${\bf S}={\bf W}$ such that the change in ${\bf W}$ over time is proportional to ${\bf W}$. This means that once you are on the line through the origin parallel to ${\bf W}$, you stay there. Such vectors are given by

\begin{align}
\dot{\bf W}=\lambda{\bf W},
\label{eq:plan_lin_eval}
\end{align}

for some constant scalar $\lambda$. However, by Equation ({eq}`eq:plan_lin_matrix`), $\dot{\bf W} = A{\bf W}$, and so

\begin{align}
A{\bf W}=\lambda{\bf W}.
\end{align}

Aha! You have seen that before in your core module, I hope! It's an eigenvector equation. To remind you:

````{prf:definition}

Let $M$ be an $n\times n$ matrix and ${\bf v}$ an $n$-dimensional vector. Then ${\bf v}$ is an **eigenvector** of $M$ if there exists some scalar $\lambda$ such that $M{\bf v}=\lambda {\bf v}$. In this case, we say that $\lambda$ is the **eigenvalue** associated to ${\bf v}$. We also sometimes say that ${\bf v}$ is the eigenvector associated to $\lambda$.
````

So we see that either $\lambda=0$ so that ${\bf W}$ is a fixed point or, more typically, $\lambda\neq 0$ so that ${\bf W}$ is an eigenvector of ${\bf A}$ with associated eigenvalue $\lambda$.

````{prf:proposition}
:label: prop:plan_lin_eval

Equation ({eq}`eq:plan_lin_eval`) is a linear ODE and has solutions

\begin{align}
{\bf W}(t)= {\bf W}_{0}\exp(\lambda t),
\label{matrix_soln}
\end{align}

where ${\bf W}_{0}$ = ${\bf W}(0)$ is a constant vector.
````

**Proof.** [Feel free to skip this proof. It is just in for the keener students, and for completeness.] Write ${\bf W}=(W_1,W_2)$. Then, by Equation ({eq}`eq:plan_lin_eval`), $\dot{W_i}=\lambda W_i$ for each $i \in \{1,2\}$. Then, by Example 9 from Semester 1, $W_i=W_{i,0}\exp(\lambda t)$, where $W_{i,0}=W_i(0)$. If we let ${\bf W}_0=(W_{1,0},W_{2,0})$ then we have ${\bf W}(t)= {\bf W}_{0}e^{\lambda t}$, as promised. $\square$

{prf:ref}`prop:plan_lin_eval` says two things. First, if a trajectory starts on the line through the origin parallel to a real-valued eigenvector then it will stay there, as ${\bf W_{0}}\exp(\lambda t)$ is always on this line. Second, if the real part of $\lambda$ is positive, i.e. $Re(\lambda)>0$, then the trajectory will move away from the origin, but if $Re(\lambda)<0$ then the trajectory will move towards the origin. We can do even better than {prf:ref}`prop:plan_lin_eval`, though, and find an exact solution to Equation ({eq}`eq:plan_lin_matrix`), as follows.

````{prf:theorem}

In Equation ({eq}`eq:plan_lin_matrix`), suppose that $A$ has two non-zero eigenvalues $\lambda_{1}$ and $\lambda_{2}$ with $\lambda_{1}\neq\lambda_{2}$ and associated eigenvectors ${\bf W}_1$ and ${\bf W}_2$, respectively. Then the equation of a trajectory is given by

\begin{align}
\label{eq:plan_lin_sol}
{\bf S}(t)= \alpha_{0}\exp(\lambda_{1}t){\bf W}_1 + \beta_{0}\exp(\lambda_{2}t) {\bf W}_2,
\end{align}

where ${\bf S}(0)=\alpha_{0}{\bf W}_1 + \beta_{0}{\bf W}_2$ is the starting point for the trajectory, at time $t=0$.
````

**Note.** As mathematical modellers, we don't often deal in ‘theorems'. But this result is such a biggie that it seems the only sensible word to use.

**Proof.** [Again, feel free to skip this, it is not essential knowledge but just for completeness.] Since $\lambda_{1}$ and $\lambda_{2}$ are distinct, ${\bf W}_1$ and ${\bf W}_2$ are non-parallel. Therefore any location, ${\bf S}(t)$, on the $(U,V)$-plane can be written as a linear combination of the constant vectors ${\bf W}_1$ and ${\bf W}_2$, in other words

\begin{align}
\label{eq:st_w1w2}
{\bf S}(t)=\alpha(t){\bf W}_1+\beta(t){\bf W}_2.
\end{align}

Differentiating Equation ({eq}`eq:st_w1w2`) with respect to $t$ gives

\begin{align}
\label{eq:dotst_w1w2}
\dot{\bf S}(t)=\dot{\alpha}(t){\bf W}_1+\dot{\beta}(t){\bf W}_2.
\end{align}

Equally, we can substitute Equation ({eq}`eq:st_w1w2`) into Equation ({eq}`eq:plan_lin_matrix`) to give

\begin{align}
\dot{\bf S}(t)&=A[\alpha(t){\bf W}_1+\beta(t){\bf W}_2] \nonumber \\
&=\alpha(t)A{\bf W}_1+\beta(t)A{\bf W}_2 \nonumber \\
&=\alpha(t)\lambda_1{\bf W}_1+\beta(t)\lambda_2{\bf W}_2.
\label{eq:dotst_w1w2_2}
\end{align}

Equating the right-hand sides of Equations ({eq}`eq:dotst_w1w2`) and ({eq}`eq:dotst_w1w2_2`) gives

\begin{align}
\dot{\alpha}(t){\bf W}_1+\dot{\beta}(t){\bf W}_2=\alpha(t)\lambda_1{\bf W}_1+\beta(t)\lambda_2{\bf W}_2.
\end{align}

Since ${\bf W}_1$ and ${\bf W}_2$ are non-parallel, we can equate coefficients to give

\begin{align}
\label{eq:dotalpha}
\dot{\alpha}(t)&=\lambda_1\alpha(t), \\
\label{eq:dotbeta}
\dot{\beta}(t)&=\lambda_2\beta(t).
\end{align}

The solutions of Equations ({eq}`eq:dotalpha`) and ({eq}`eq:dotbeta`) are, respectively,

\begin{align}
\label{eq:alphat}
\alpha(t)&=\alpha_0\exp(\lambda_1 t), \\
\label{eq:betat}
\beta(t)&=\beta_0\exp(\lambda_2 t),
\end{align}

for constants $\alpha_0$ and $\beta_0$. Therefore, by Equation ({eq}`eq:st_w1w2`)

\begin{align}
{\bf S}(t)=\alpha_0\exp(\lambda_1 t){\bf W}_1+\beta_0\exp(\lambda_2 t){\bf W}_2,
\end{align}

as required. $\square$

````{prf:example}

Find the equation of a trajectory for the system of ODEs in Equation ({eq}`eq:plan_lin_matrix`) with

\begin{align}
A = \left(\begin{array}{cc} -1 & 0 \\
0 & -2 \end{array}\right).
\end{align}

Sketch a few example trajectories on the $(U,V)$ plane.
````

**Solution.** Since $A$ is a diagonal matrix, the eigenvalues can be read off the diagonal, so $\lambda_1=-1$ and $\lambda_2=-2$. An eigenvector associated to $\lambda_1=-1$ is then a vector ${\bf W}_1$ such that $A{\bf W}_1=\lambda_1{\bf W}_1$. Thus, if we let

\begin{align}
{\bf W}_1=\left(\begin{array}{c} x_1 \\
y_1 \end{array}\right),
\end{align}

then

\begin{align}
&\left(\begin{array}{cc} -1 & 0 \\
0 & -2 \end{array}\right)\left(\begin{array}{c} x_1 \\
y_1 \end{array}\right)=\left(\begin{array}{c} -x_1 \\
-y_1 \end{array}\right) \qquad
\implies \qquad  \begin{cases}-x_1=-x_1 \\ -2y_1=- y_1 \end{cases}
\end{align}

which means $y_1=0$ and $x_1$ is arbitrary. Therefore, picking $x_1=1$, we have

\begin{align}
{\bf W}_1=\left(\begin{array}{c} 1 \\
0 \end{array}\right).
\end{align}

Now to examine the eigenvector associated to $\lambda_2=-2$. This is a vector ${\bf W}_2$ such that $A{\bf W}_2=\lambda_2{\bf W}_2$. Thus, if we let

\begin{align}
{\bf W}_2=\left(\begin{array}{c} x_2 \\
y_2 \end{array}\right),
\end{align}

then

\begin{align}
&\left(\begin{array}{cc} -1 & 0 \\
0 & -2 \end{array}\right)\left(\begin{array}{c} x_2 \\
y_2 \end{array}\right)=\left(\begin{array}{c} -2x_2 \\
-2y_2 \end{array}\right) \qquad
\implies \qquad \begin{cases}-x_2=-2x_2 \\ -2y_2=-2y_2 \end{cases}
\end{align}

which means $x_2=0$ and $y_2$ is arbitrary. Therefore, picking $y_2=1$, we have

\begin{align}
{\bf W}_2=\left(\begin{array}{c} 0 \\
1 \end{array}\right).
\end{align}

By Equation ({eq}`eq:plan_lin_sol`), the equation of an arbitrary trajectory is

\begin{align}
\label{eq:plan_lin_sol_ex}
&\left(\begin{array}{c} U(t) \\
V(t) \end{array}\right)={\bf S}(t)= \alpha_{0}\exp(-t)\left(\begin{array}{c} 1 \\
0 \end{array}\right) + \beta_{0}\exp(-2t)\left(\begin{array}{c} 0 \\
1 \end{array}\right) .
\end{align}

To sketch Equation ({eq}`eq:plan_lin_sol_ex`) for various initial conditions $(\alpha_0,\beta_0)$, it helps to start by examining the separate cases, $\alpha_0=0$ and $\beta_0=0$. For $\alpha_0=0$, we have $U(t)=0$ and $V(t)=\beta_{0}\exp(-2t)$, so trajectories start at $(0,\beta_0)$ and then decay exponentially along the vertical axis towards the origin. Likewise, when $\beta_0=0$, we have $V(t)=0$ and $U(t)=\alpha_{0}\exp(-t)$, so trajectories start at $(\alpha_0,0)$ and then decay exponentially along the horizontal axis towards the origin.

Right, those were the easier trajectories to sketch. Now the harder cases, where both $\alpha_0 \neq 0$ and $\beta_0 \neq 0$. As an example, we can might pick $\alpha_0=\beta_0=1$. Here, $U(t)=\exp(-t)$ and $V(t)=\exp(-2t)$. Thus, at time $t=0$, we have $U(0)=V(0)=1$, so the trajectory starts at $(1,1)$. As $t \rightarrow \infty$, we have $U(t), V(t)\rightarrow 0$, so the trajectory ends at the origin. However, we can gain further information by noticing that $V(t)/U(t)=\exp(-t) \rightarrow 0$ as $t \rightarrow \infty$. In other words, $V(t)$ tends to zero faster than $U(t)$ at large times, so we have $V(t)$ much smaller than $U(t)$. This means that the trajectory goes into the origin in a direction asymptotically parallel to the $U$-axis. A sketch is given in {numref}`Figure %s <fig:plan_lin_ex_plot>`.

```{figure} Images/mps125_lin_planar_example.png
---
width: 13cm
name: fig:plan_lin_ex_plot
---
Phase portrait for an example linear planar system. We will see in {numref}`Lecture %s <lec:node_saddle>` that this is called a stable node.
```

---

(sec:lin_planar_ex)=
## {numref}`Lecture %s <lec:lin_planar>` Homework exercises

````{homework}
1. Find the equation of a trajectory for the system of ODEs in Equation ({eq}`eq:plan_lin_matrix`) with the following values of $A$. Plot a few example trajectories on the $(U,V)$ plane.

   \begin{align*}
   \mbox{(a) }A &= \left(\begin{array}{cc} 1 & 0 \\
   0 & 2 \end{array}\right), \\
   \mbox{(b) }A &= \left(\begin{array}{cc} 1 & 2 \\
   2 & 1 \end{array}\right), \\
   \mbox{(c) }A &= \left(\begin{array}{cc} 1 & 0 \\
   -2 & 3 \end{array}\right).
   \end{align*}
````
