(lec:weak_strong_comp)=
# Weak and strong competition

In the previous lecture, we looked at modelling competition between two species where the negative effect of inter-specific competition is stronger than intra-specific competition for one species but not for the other (i.e. asymmetric competition). In this case, the first species is doomed to extinction unless measures are put in place to change the parameters (e.g. conservation interventions). But what happens if inter-specific competition is stronger than intra-specific for both species (called **strong competition**)? Or if inter-specific competition is weaker than intra-specific for both species (called **weak competition**)?

In this lecture, we will explore these questions using the simple competition model from Equations ({eq}`eq:simp_comp_u`--{eq}`eq:simp_comp_v`). As in the previous lecture, we will set $r_1=r_2=a_{11}=a_{22}=1$ for simplicity. Then we have

\begin{align}
\label{eq:simp_comp_u2_2}
\dot{U}=U-U^2-a_{12}UV,\\
\label{eq:simp_comp_v2_2}
\dot{V}=V-V^2-a_{21}UV,
\end{align}

but here we will assume that either $a_{12}$ and $a_{21}$ are both less than 1 or both greater than 1.

Denoting the equilibrium points by $(U_*,V_*)$, we have

\begin{align}
&\mbox{both } \begin{cases}
0=U_*-U_*^2-a_{12}U_*V_*\\
0=V_*-V_*^2-a_{21}U_*V_*
\end{cases}
\nonumber \\
\implies \qquad &
\mbox{both }\begin{cases}
0=U_*\left(1-U_*-a_{12}V_*\right)\\
0=V_*(1-V_*-a_{21}U_*)
\end{cases} \nonumber \\
\implies \qquad &
\mbox{both }\begin{cases}
0=U_* \quad \mbox{or} \quad 0=1-U_*-a_{12}V_*\\
0=V_* \quad \mbox{or} \quad 0=1-V_*-a_{21}U_*.
\end{cases}
\end{align}

As with the asymmetric competition case we have four possibilities for equilibrium points

- $U_*=0$ and $V_*=0$, so $(U_*,V_*)=(0,0)$

- $U_*=0$ and $1-V_*-a_{21}U_*=0$, which means $V_*=1$, so $(U_*,V_*)=(0,1)$

- $V_*=0$ and $1-U_*-a_{12}V_*=0$, which means $U_*=1$, so $(U_*,V_*)=(1,0)$

- $1-U_*-a_{12}V_*=0$ and $1-V_*-a_{21}U_*=0$.

In the latter case, we have $U_*=1-a_{12}V_*$ from the first equation, so the second gives $1-V_*-a_{21}(1-a_{12}V_*)=0$, meaning

\begin{align}
V_*=\frac{a_{21}-1}{a_{12}a_{21}-1}.
\end{align}

By symmetry,

\begin{align}
U_*=\frac{a_{12}-1}{a_{12}a_{21}-1}.
\end{align}

Notice that if $a_{21},a_{12}>1$ then $U_*, V_*>0$. Also if $a_{21},a_{12}<1$ then $U_*, V_*>0$. Hence, the following equilibrium point corresponds to a biologically meaningful situation, that of coexistence between the two species

\begin{align}
(U_*,V_*)=\left(\frac{a_{12}-1}{a_{12}a_{21}-1},\frac{a_{21}-1}{a_{12}a_{21}-1}\right).
\label{eq:coex_equil}
\end{align}

Equation ({eq}`eq:coex_equil`) is sometimes called the **coexistence equilibrium**.

The Jacobian for Equations ({eq}`eq:simp_comp_u2_2`--{eq}`eq:simp_comp_v2_2`) is

\begin{align}
J &= \left(\begin{array}{cc} 1-2U-a_{12}V & -a_{12}U \\
-a_{21}V & 1-2V-a_{21}U \end{array}\right).
\end{align}

Therefore

\begin{align}
\label{eq:jac_comp00_2}
J_{(0,0)} &= \left(\begin{array}{cc} 1 & 0 \\
0 & 1 \end{array}\right), \\
\label{eq:jac_comp01_2}
J_{(0,1)} &= \left(\begin{array}{cc} 1-a_{12} & 0 \\
-a_{21} & -1 \end{array}\right), \\
\label{eq:jac_comp10_2}
J_{(1,0)} &= \left(\begin{array}{cc} -1 & -a_{12} \\
0 & 1-a_{21} \end{array}\right), \\
\label{eq:jac_comp_coex}
J_{\left(\frac{a_{12}-1}{a_{12}a_{21}-1},\frac{a_{21}-1}{a_{12}a_{21}-1}\right)} &= \left(\begin{array}{cc} \frac{1-a_{12}}{a_{12}a_{21}-1} & \frac{a_{12}(1-a_{12})}{a_{12}a_{21}-1} \\
\frac{a_{21}(1-a_{21})}{a_{12}a_{21}-1} & \frac{1-a_{21}}{a_{12}a_{21}-1} \end{array}\right).
\end{align}

Now, $(0,0)$ is always an unstable node, as $J_{(0,0)}$ has a single positive eigenvalue equal to 1. But the natures of $J_{(1,0)}$ and $J_{(0,1)}$ depend on whether $a_{12},a_{21}<1$ or $a_{12},a_{21}>1$.

The eigenvalues of $J_{(0,1)}$ are $\lambda_1=1-a_{12}$ and $\lambda_2=-1$ (remember we can read them off the diagonal as this is a lower-triangular matrix). Thus if $a_{12}<1$ then $\lambda_1>0$ and $(0,1)$ is a saddle, so unstable, but if $a_{12}>1$ then $\lambda_1<0$ and $(0,1)$ is a stable node.

Similarly, the eigenvalues of $J_{(1,0)}$ are $\lambda_1=1-a_{21}$ and $\lambda_2=-1$ (remember we can read them off the diagonal as this is a lower-triangular matrix). Thus if $a_{21}<1$ then $\lambda_1>0$ and $(1,0)$ is a saddle, so unstable, but if $a_{21}>1$ then $\lambda_1<0$ and $(1,0)$ is a stable node.

Hence if $a_{12},a_{21}<1$ then the points $(1,0)$ and $(0,1)$ are both unstable and we cannot expect to see either species go extinct in the long term. However, if $a_{12},a_{21}>1$ then the points $(1,0)$ and $(0,1)$ are both stable, so it may be possible for either species to go extinct.

We need to explore a bit further. First, let's examine the eigenvalues of the coexistence equilibrium. These are (by a homework exercise!)

\begin{align}
\label{eq:coex_eval1}
\lambda_1&=\frac{(a_{12}-1)(a_{21}-1)}{a_{12}a_{21}-1},\\
\label{eq:coex_eval2}
\lambda_2&=-1.
\end{align}

Notice that if $a_{12},a_{21}<1$ then $\lambda_1$ is negative, so the equilibrium point is a stable node. However, if $a_{12},a_{21}>1$ then $\lambda_1$ is positive, so the equilibrium point is a saddle (which is unstable).

In conclusion, in the weak competition case, where $a_{12},a_{21}<1$, the coexistence equilibrium is the only stable point. Therefore neither of the competing populations go extinct and they both settle down to a population size given by Equation ({eq}`eq:coex_equil`).

However, in the strong competition case, where $a_{12},a_{21}>1$, the coexistence equilibrium is unstable, so each trajectory tends towards one of the two stable equilibria at $(1,0)$ and $(0,1)$. In this case, one of the species dies out and the other survives. Which one survives depends upon the trajectory that the population starts on. In other words, it depends upon the history of the system. This dependence of long-term behaviour on the history of the system is called **hysteresis**. A plot of the system with $a_{12}=a_{21}=2$ is given in {numref}`Figure %s <fig:strong_comp>`.

```{figure} Images/mps125_simp_comp_strong.png
---
width: 13cm
name: fig:strong_comp
---
Phase portrait for Equations ({eq}`eq:simp_comp_u2_2`--{eq}`eq:simp_comp_v2_2`) with $a_{12}=a_{21}=2$.
```

---

(sec:weak_strong_comp_ex)=
## {numref}`Lecture %s <lec:weak_strong_comp>` Homework exercises

````{homework}
1. For the system in Equations ({eq}`eq:simp_comp_u2_2`--{eq}`eq:simp_comp_v2_2`) with $a_{12}=a_{21}=1/2$, find and classify the equilibrium points. Calculate the eigenvectors of the Jacobian at each equilibrium point and plot the phase portrait.

2. Repeat the previous question but this time with $a_{12}=2$, $a_{21}=3$.

3. Show that the eigenvalues of Equation ({eq}`eq:jac_comp_coex`) are given by Equations ({eq}`eq:coex_eval1`) and ({eq}`eq:coex_eval2`).
````
