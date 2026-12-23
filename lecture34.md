(lec:lin2nonlin)=
# From linear to nonlinear planar systems

In the last three lectures, we have been looking at linear planar autonomous systems, which can be solved exactly. Such systems are given by Equations ({eq}`eq:planar_lin_system1`-{eq}`eq:planar_lin_system2`), or equivalently by the matrix formalism in Equation ({eq}`eq:plan_lin_matrix`). We ended by classifying the nature of the equilibrium point at the origin in the case where $\det(A) \neq 0$, where $A$ is the matrix from Equation ({eq}`eq:plan_lin_matrix`).

Today, we will see how this classification carries over to the nonlinear situation. The idea is that, if we take the phase portrait of a nonlinear system and zoom in to an equilibrium point, then what we see ‘looks like' a linear system. Therefore the qualitative nature of that linear system carries over the nonlinear system.

Let's flesh this idea out formally. We start with the planar autonomous system of nonlinear ODEs from Equations ({eq}`eq:planar_system1`-{eq}`eq:planar_system2`)

\begin{align}
\label{eq:planar_system1b}
\dot{U}&=f_1(U,V), \\
\label{eq:planar_system2b}
\dot{V}&=f_2(U,V).
\end{align}

Suppose $(U_*,V_*)$ is an equilibrium point of the system. Recall from {numref}`Lecture %s <lec:simple_pend>` the definition of an equilibrium point as a point where
$f_1(U_*,V_*)=0$ and $f_2(U_*,V_*)=0$. We want to examine the trajectories in a small region of phase space around this equilibrium point, so let

\begin{align}
\label{eq:nonlinU_linx}
U(t)&= U_* + x(t),\\
\label{eq:nonlinV_liny}
V(t)&= V_* + y(t).
\end{align}

If $x(t)$ and $y(t)$ are small, we have

\begin{align}
f_1(U,V)&=f_1(U_*+x(t),V_*+y(t)) \approx f_1(U_*,V_*)+ \frac{\partial f_1}{\partial U}(U_*,V_*)x(t)+\frac{\partial f_1}{\partial V}(U_*,V_*)y(t), \\
f_2(U,V)&=f_2(U_*+x(t),V_*+y(t))\approx f_2(U_*,V_*)+ \frac{\partial f_2}{\partial U}(U_*,V_*)x(t)+\frac{\partial f_2}{\partial V}(U_*,V_*)y(t),
\end{align}

This approximation arises from the Taylor series of $f_1$ and $f_2$, which you met in your Core module. Now, $\dot{U}= \dot{x}$ and $\dot{V}= \dot{y}$, by Equations ({eq}`eq:nonlinU_linx`) and ({eq}`eq:nonlinV_liny`) respectively. Furthermore, since $f_1(U_*,V_*)=0$ and $f_2(U_*,V_*)=0$, we have

\begin{align}
\label{eq:linapprox1}
\dot{x}& \approx \frac{\partial f_1}{\partial U}(U_*,V_*)x(t)+\frac{\partial f_1}{\partial V}(U_*,V_*)y(t), \\
\label{eq:linapprox2}
\dot{y}&\approx \frac{\partial f_2}{\partial U}(U_*,V_*)x(t)+\frac{\partial f_2}{\partial V}(U_*,V_*)y(t).
\end{align}

Aha! Equations ({eq}`eq:linapprox1`) and ({eq}`eq:linapprox2`) form a planar linear autonomous system, just like that in Equations ({eq}`eq:planar_lin_system1`-{eq}`eq:planar_lin_system2`). The matrix form is as follows

\begin{align}
\dot{\bf x} &= J_{(U_*,V_*)}{\bf x}
\label{eq:linapprox_matrix}
\end{align}

where

\begin{align}
{\bf x}&=\left(\begin{array}{c}x \\ y\end{array}\right), \nonumber \\
J_{(U_*,V_*)} &= \left(\begin{array}{cc}\dfrac{\partial f_1}{\partial U}(U_*,V_*)&\dfrac{\partial f_1}{\partial V}(U_*,V_*)\\[0.5cm]
\dfrac{\partial f_2}{\partial U}(U_*,V_*)&\dfrac{\partial f_2}{\partial V}(U_*,V_*)\end{array}\right).
\label{eq:jacobian}
\end{align}

````{prf:definition}

The matrix $J$ in Equation ({eq}`eq:jacobian`) is called the **Jacobian matrix**. It is named after Carl Jacobi, who was the first Jewish mathematician to be appointed professor at a German university.
````

Phew! The derivations from Equation ({eq}`eq:planar_system1b`) to ({eq}`eq:jacobian`) may seem rather daunting. Do not worry about this. It is not very important that you know them in detail. The important thing is to be able to put the results into practice, to help you plot phase portraits for specific examples.

To do this, notice that we have a linear planar autonomous system for each equilibrium point, given by Equation ({eq}`eq:linapprox_matrix`). We can therefore use the classification of equilibrium points from {numref}`Figure %s <fig:eqpt_classification>` to find their nature and therefore plot the phase portrait.

````{prf:example}
:label: ex:nonlin_pp

Find and classify the equilibrium points of the following system of ODEs

\begin{align}
\label{eq:planar_nonlin_ex1}
\dot{U}&=U(1-U), \\
\label{eq:planar_nonlin_ex2}
\dot{V}&=V(U+2).
\end{align}

Sketch the phase portrait for the above system.
````

**Solution.** The equilibrium points occur when $\dot{U}=\dot{V}=0$. Now, $\dot{U}=0$ means that $U(1-U)=0$, which means $U=0$ or $U=1$. But we also need $\dot{V}=0$, which means that $V(U+2)=0$, so that $V=0$ or $U=-2$. The latter case contradicts $U(1-U)=0$. Hence we must have $V=0$ and either $U=0$ or $U=1$. In other words, the equilibrium points are $(0,0)$ and $(1,0)$.

Writing $f_1=U(1-U)$ and $f_2=V(U+2)$, as in Equations ({eq}`eq:linapprox1`)-({eq}`eq:linapprox2`), we have

\begin{align}
\frac{\partial f_1}{\partial U} = 1-2U, \quad
\frac{\partial f_1}{\partial V} = 0, \quad
\frac{\partial f_2}{\partial U} = V, \quad
\frac{\partial f_2}{\partial V} = U+2.
\end{align}

Therefore, recalling Equation ({eq}`eq:jacobian`), we have

\begin{align}
\label{eq:jac_ex00}
J_{(0,0)} &= \left(\begin{array}{cc} 1 & 0 \\
0 & 2 \end{array}\right), \\
\label{eq:jac_ex10}
J_{(1,0)} &= \left(\begin{array}{cc} -1 & 0 \\
0 & 3 \end{array}\right).
\end{align}

Starting with $J_{(0,0)}$, we see that the trace is $T=3$ and the determinant is $D=2$. Therefore, since $4D<T^2$, $(0,0)$ is an unstable node ({numref}`Figure %s <fig:eqpt_classification>`).

Since $J_{(0,0)}$ is a diagonal matrix, the eigenvalues can be read off the diagonal as $\lambda_1=1$ and $\lambda_2=2$. For $\lambda_1$, the corresponding eigenvector is $\left(\begin{array}{c} x_1 \\ y_1 \end{array}\right)$ where

\begin{align}
&\left(\begin{array}{cc} 1 & 0 \\ 0 & 2 \end{array}\right)\left(\begin{array}{c} x_1 \\ y_1 \end{array}\right)=\left(\begin{array}{c} x_1 \\ y_1 \end{array}\right) \qquad
\implies \qquad \begin{cases}x_1=x_1 \\ 2y_1=y_1\end{cases}
\end{align}

which means that $x_1$ is arbitrary and $y_1=0$. Setting $x_1=1$, we conclude that the eigenvector corresponding to $\lambda_1$ is

\begin{align}
\left(\begin{array}{c} x_1 \\ y_1 \end{array}\right)=\left(\begin{array}{c} 1 \\ 0 \end{array}\right).
\end{align}

This means that there are trajectories coming out of $(0,0)$ in the direction $(1,0)$.

For $\lambda_2$, the corresponding eigenvector is $\left(\begin{array}{c} x_2 \\ y_2 \end{array}\right)$ where

\begin{align}
&\left(\begin{array}{cc} 1 & 0 \\ 0 & 2 \end{array}\right)\left(\begin{array}{c} x_2 \\ y_2 \end{array}\right)=2\left(\begin{array}{c} x_2 \\ y_2 \end{array}\right) \qquad
\implies \qquad  \begin{cases}x_2=2x_2 \\ 2y_2=2y_2\end{cases}
\end{align}

which means that $y_2$ is arbitrary and $x_2=0$. Setting $y_2=1$, we conclude that the eigenvector corresponding to $\lambda_2$ is

\begin{align}
\left(\begin{array}{c} x_2 \\ y_2 \end{array}\right)=\left(\begin{array}{c} 0 \\ 1 \end{array}\right).
\end{align}

This means that there are trajectories coming out of $(0,0)$ in the direction $(0,1)$.

For $J_{(1,0)}$, we see that the determinant is $D=-3$, which is negative. Therefore $(1,0)$ is a saddle ({numref}`Figure %s <fig:eqpt_classification>`). Since $J_{(1,0)}$ is a diagonal matrix, the eigenvalues can be read off the diagonal as $\lambda_1=-1$ and $\lambda_2=3$. For $\lambda_1$, the corresponding eigenvector is $\left(\begin{array}{c} x_1 \\ y_1 \end{array}\right)$ where

\begin{align}
&\left(\begin{array}{cc} -1 & 0 \\ 0 & 3 \end{array}\right)\left(\begin{array}{c} x_1 \\ y_1 \end{array}\right)=\left(\begin{array}{c} -x_1 \\ -y_1 \end{array}\right) \qquad
\implies \qquad \begin{cases}-x_1=-x_1 \\ 3y_1=-y_1\end{cases}
\end{align}

which means that $x_1$ is arbitrary and $y_1=0$. Setting $x_1=1$, we conclude that the eigenvector corresponding to $\lambda_1$ is

\begin{align}
\left(\begin{array}{c} x_1 \\ y_1 \end{array}\right)=\left(\begin{array}{c} 1 \\ 0 \end{array}\right).
\end{align}

This means that there are trajectories coming into (as $\lambda_1<0$) $(1,0)$ in the direction $(1,0)$.

For $\lambda_2$, the corresponding eigenvector is $\left(\begin{array}{c} x_2 \\ y_2 \end{array}\right)$ where

\begin{align}
&\left(\begin{array}{cc} -1 & 0 \\ 0 & 3 \end{array}\right)\left(\begin{array}{c} x_2 \\ y_2 \end{array}\right)=3\left(\begin{array}{c} x_2 \\ y_2 \end{array}\right) \qquad
\implies \qquad \begin{cases}-x_2=3x_2 \\ 3y_2=3y_2\end{cases}
\end{align}

which means that $y_2$ is arbitrary and $x_2=0$. Setting $y_2=1$, we conclude that the eigenvector corresponding to $\lambda_2$ is

\begin{align}
\left(\begin{array}{c} x_2 \\ y_2 \end{array}\right)=\left(\begin{array}{c} 0 \\ 1 \end{array}\right).
\end{align}

This means that there are trajectories coming out of (as $\lambda_2>0$) $(1,0)$ in the direction $(0,1)$. A sketch of the phase portrait is given in {numref}`Figure %s <fig:planar_nonlin_ex>`.

```{figure} Images/mps125_planar_nonlin_ex.png
---
width: 10cm
name: fig:planar_nonlin_ex
---
Phase portrait for Equations ({eq}`eq:planar_nonlin_ex1`--{eq}`eq:planar_nonlin_ex2`).
```

---

(sec:lin2nonlin_ex)=
## {numref}`Lecture %s <lec:lin2nonlin>` Homework exercises

````{homework}
1. Find all of the equilibrium points of each of the following systems, and determine their nature (e.g. unstable spiral, stable node, saddle, etc.). For part (a), sketch the phase portrait.

   1. $\dot{U} = U-V,\quad\dot{V} = U+V-2UV^{2}$,

   2. $\dot{U}=-3V+UV-10,\quad\dot{V}=1-U$,

   3. $\dot{U}=V^{2}-1,\quad\dot{V}=U$.
````
