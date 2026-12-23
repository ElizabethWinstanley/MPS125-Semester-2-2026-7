(lec:node_saddle)=
# Nodes and saddles

In principle, the result of Equation ({eq}`eq:plan_lin_sol`) gives us all we need to plot phase portraits of linear planar autonomous systems of ODEs, as in Equation ({eq}`eq:plan_lin_matrix`). In this lecture and the next, we will examine the various shapes of solution that can emerge from such phase portraits. Ultimately, this will lead to a classification of the solutions based on their qualitative behaviour. Let's write down Equation ({eq}`eq:plan_lin_matrix`) again

\begin{align}
\label{eq:plan_lin_matrix2}
\dot{\bf S} = A{\bf S}
\end{align}

This lecture will focus on situations where the eigenvalues of $A$ are real. Recall that an eigenvalue is a number such that $\det(A-\lambda I)=0$, where $I$ is the $2\times 2$ identity matrix. If we write

\begin{align}
A = \left(\begin{array}{cc}a_{11}&a_{12}\\
a_{21}&a_{22}\end{array}\right),
\end{align}

then $\det(A-\lambda I)=0$ means that

\begin{align}
0 &= \det\left(\begin{array}{cc}a_{11}-\lambda &a_{12}\\
a_{21}&a_{22}-\lambda\end{array}\right)\nonumber \\
&=(a_{11}-\lambda)(a_{22}-\lambda)-a_{12}a_{21}\nonumber \\
&=\lambda^2-(a_{11}+a_{22})\lambda +a_{11}a_{22}-a_{12}a_{21}\nonumber \\
&= \lambda^2-T\lambda +D,
\end{align}

where $T$ is the trace of $A$ and $D$ is the determinant of $A$. Hence

\begin{align}
\label{eq:eval_td}
\lambda = \frac{T \pm \sqrt{T^2-4D}}{2}.
\end{align}

Therefore for the eigenvalues to be real, we need that $T^2-4D\geq 0$. There are three cases of interest.

- If $0<D\leq T^2/4$ then $+\sqrt{T^2-4D}\leq |T|$ so Equation ({eq}`eq:eval_td`) gives two eigenvalues with the same sign. If in addition $T<0$ then these eigenvalues are both negative. Denote the eigenvalues by $\lambda_1$ and $\lambda_2$, with corresponding eigenvectors ${\bf W}_1$ and ${\bf W}_2$ respectively. Looking at Equation ({eq}`eq:plan_lin_sol`), we see that all trajectories go into the origin. This is called a **stable node**. We saw an example of this last lecture, in {numref}`Figure %s <fig:plan_lin_ex_plot>`.

- If $0<D\leq T^2/4$ and $T>0$ then these eigenvalues are both positive. Denote the eigenvalues by $\lambda_1$ and $\lambda_2$, with corresponding eigenvectors ${\bf W}_1$ and ${\bf W}_2$ respectively. Looking at Equation ({eq}`eq:plan_lin_sol`), we see that all trajectories go out of the origin. This is called an **unstable node**. A sketch of this situation is given in {numref}`Figure %s <fig:phase_plane_un>`. Notice that this is just {numref}`Figure %s <fig:plan_lin_ex_plot>` with the arrows reversed!

  ```{figure} Images/mps125_phase_plane_un.png
  ---
  width: 13cm
  name: fig:phase_plane_un
  ---
  An unstable node.
  ```

- If $D<0$ then $+\sqrt{T^2-4D}>|T|$ so Equation ({eq}`eq:eval_td`) gives one positive eigenvalue and one negative. Denote by $\lambda_1$ the negative eigenvalue and $\lambda_2$ the positive one and by ${\bf W}_1$ and ${\bf W}_2$ the respective eigenvectors. Looking at Equation ({eq}`eq:plan_lin_sol`), we see that the trajectories where $\alpha_0=0$ come out of the origin in a straight line parallel to ${\bf W}_2$, and for $\beta_0=0$ they go into the origin in a straight line parallel to ${\bf W}_1$. This type of equilibrium point is called a **saddle**. An example sketch of a saddle is given in {numref}`Figure %s <fig:saddle_ex>`, and we will go through the details of the calculation that leads to this figure very shortly.

You may have noticed that we have not considered the $D=0$ case. In this case, the matrix is noninvertible, so there is not a unique fixed point. Indeed, we either get a line or a plane of fixed points. We will not deal with such cases in this module.

````{prf:example}

For the system of ODEs in Equation ({eq}`eq:plan_lin_matrix2`) with

\begin{align}
A = \left(\begin{array}{cc} -1 & 2 \\
3 & -2 \end{array}\right).
\end{align}

state the nature of the equilibrium point (i.e. whether it is a saddle, stable node, or unstable node) and sketch a phase portrait.
````

**Solution.** The trace of $A$ is $T=-3$ and the determinant is $D=-4$ so the origin is a saddle. By Equation ({eq}`eq:eval_td`), the eigenvalues are

\begin{align}
\lambda = \frac{T\pm \sqrt{T^2-4D}}{2}=\frac{-3 \pm \sqrt{(-3)^2-4(-4)}}{2}=\frac{-3 \pm 5}{2}=-4\,\mbox{ or }\,1.
\end{align}

For $\lambda=-4$, the eigenvector is

\begin{align}
{\bf W}_1=\left(\begin{array}{c} x_1 \\
y_1 \end{array}\right),
\end{align}

where

\begin{align}
&A{\bf W}_1=-4{\bf W}_1, \nonumber \\
\implies \qquad & \left(\begin{array}{cc} -1 & 2 \\
3 & -2 \end{array}\right)\left(\begin{array}{c} x_1 \\
y_1 \end{array}\right)=\left(\begin{array}{c} -4x_1 \\
-4y_1 \end{array}\right), \nonumber \\
\implies \qquad  & \begin{cases}-x_1+2y_1=-4x_1 \\ 3x_1-2y_1=-4y_1 \end{cases}, \nonumber \\
\implies \qquad  & 3x_1=-2y_1.
\end{align}

Therefore, picking $x_1=2$, we have $y_1=-3$ so

\begin{align}
{\bf W}_1=\left(\begin{array}{c} 2 \\
-3 \end{array}\right).
\end{align}

Therefore there are straight-line trajectories into the origin in the direction $(2,-3)$, and also $(-2,3)$.
For $\lambda=1$, the eigenvector is

\begin{align}
{\bf W}_2=\left(\begin{array}{c} x_2 \\
y_2 \end{array}\right),
\end{align}

where

\begin{align}
&A{\bf W}_2={\bf W}_2, \nonumber \\
\implies \qquad  & \left(\begin{array}{cc} -1 & 2 \\
3 & -2 \end{array}\right)\left(\begin{array}{c} x_2 \\
y_2 \end{array}\right)=\left(\begin{array}{c} x_2 \\
y_2 \end{array}\right), \nonumber \\
\implies \qquad  & \begin{cases}-x_2+2y_2=x_2 \\ 3x_2-2y_2=y_2 \end{cases}, \nonumber \\
\implies \qquad  & x_2=y_2.
\end{align}

Therefore, picking $x_2=1$, we have $y_2=1$ so

\begin{align}
{\bf W}_2=\left(\begin{array}{c} 1 \\
1 \end{array}\right).
\end{align}

Therefore there are straight-line trajectories out of the origin in the direction $(1,1)$, and also $(-1,-1)$.

At long times, by Equation ({eq}`eq:plan_lin_sol`), we see that ${\bf S}(t) \approx \beta_0{\bf W}_2 \exp(t)$ for some $\beta_0$. This means that all trajectories end up asymptotically close to the line through the origin in the direction $(1,1)$. A sketch is given in {numref}`Figure %s <fig:saddle_ex>`.

```{figure} Images/mps125_saddle.png
---
width: 13cm
name: fig:saddle_ex
---
A saddle.
```

---

(sec:node_saddle_ex)=
## {numref}`Lecture %s <lec:node_saddle>` Homework exercises

````{homework}
1. For the system of ODEs in Equation ({eq}`eq:plan_lin_matrix`) with the following values of $A$, state the nature of the equilibrium point (i.e. whether it is a saddle, stable node, or unstable node) and sketch a phase portrait.

   \begin{align*}
   \mbox{(a) }A &= \left(\begin{array}{cc} -1 & 0 \\
   0 & -3 \end{array}\right), \\
   \mbox{(b) }A &= \left(\begin{array}{cc} 1 & 2 \\
   2 & 3 \end{array}\right), \\
   \mbox{(c) }A &= \left(\begin{array}{cc} 1 & 2 \\
   2 & 1 \end{array}\right).
   \end{align*}
````
