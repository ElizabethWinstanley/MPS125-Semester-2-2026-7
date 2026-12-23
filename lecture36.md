(lec:competing_animals)=
# Modelling competing species

In the last few lectures, we have been putting the theory in place for qualitative analysis of planar systems of autonomous ODEs. These are incredibly valuable for analysing interacting organic systems, which we see all through nature. In the remaining lectures, we will be looking at various specific systems that we can model using these systems.

Today, we will look at competing species. The model can be used for a wide range of biological organisms, from single-celled organisms to fungi, from plants to animals. However, we will focus our attention on a particular situation, that of squirrels in Britain.

For many centuries, the red squirrel was native to Britain. However, in 1876, when so-called ‘exotic animals' were all the rage amongst wealthy Brits, one such Victorian gentleman, called Thomas Brocklehurst, brought some grey squirrels to Britain and eventually released then into the wild. For some reason, other wealthy Victorians decided this was a great idea and followed suit.

Unfortunately for the red squirrel, the grey squirrel was far better at exploiting the available resources than the red. Consequently, wherever the grey squirrel existed, it was hard for red squirrels to obtain enough resources to survive and reproduce. Over the coming century, the red squirrel ended up being replaced by the grey squirrel across almost all of England and Wales and quite a bit of Scotland. In this lecture we will look at how mathematics can give insights into this phenomenon.

## A simple competition model

How do we model competition between two species? Well, in the absence of competition, a good model is given by the logistic model from Equation (45) in Semester 1. For example, if there are $U(t)$ million red squirrels and $V(t)$ million grey squirrels, and there is no competition (e.g. if they live in separate islands), we have

\begin{align}
\label{eq:logistic_red}
\dot{U}=r_1U-a_{11}U^2,\\
\label{eq:logistic_grey}
\dot{V}=r_2V-a_{22}V^2.
\end{align}

Here, $r_1>0$ and $r_2>0$ are the net reproduction rates of red and grey squirrels, respectively. The quantity $a_{11}>0$ represents competition between red squirrels and other red squirrels, which is called the ‘intra-specific competition rate'. The quantity $a_{22}>0$ is the intra-specific competition rate for grey squirrels.

Now to add competition between the two species. Notice that number of deaths of red squirrels due to the presence of greys must be an increasing function of both $U(t)$ and $V(t)$, since there must be both reds and greys present to elicit a competition. Therefore the simplest way to construct an inter-species competition term is to incorporate a term $-a_{12}UV$ into Equation ({eq}`eq:logistic_red`) and $-a_{21}UV$ into Equation ({eq}`eq:logistic_grey`), where $a_{12},a_{21}>0$.

````{prf:definition}

For two species, $U(t)$ and $V(t)$, the **simple competition model** is given by

\begin{align}
\label{eq:simp_comp_u}
\dot{U}=r_1U-a_{11}U^2-a_{12}UV,\\
\label{eq:simp_comp_v}
\dot{V}=r_2V-a_{22}V^2-a_{21}UV.
\end{align}

The parameters $a_{11}$ and $a_{22}$ are the **intra-specific competition rates**, whilst $a_{12}$ and $a_{21}$ are the **inter-specific competition rates**.
````

In the literature, the system in Equations ({eq}`eq:simp_comp_u`--{eq}`eq:simp_comp_v`) is often called the ‘Lotka-Volterra competition model', after the two people who are credited with proposing the model. It is also sometimes called the ‘Lotka-Volterra model'. However, this is a bit confusing as there are two models referred to as the ‘Lotka-Volterra model', the other being a predator-prey model. So, to avoid confusion we'll stick to the name ‘simple competition model'.

There are six parameters in Equations ({eq}`eq:simp_comp_u`--{eq}`eq:simp_comp_v`), so to avoid getting bogged down in algebra the first time we analyse this model, it helps to put some numbers on these. For simplicity, we will let $r_1=r_2=a_{11}=a_{22}=1$ so

\begin{align}
\label{eq:simp_comp_u2}
\dot{U}=U-U^2-a_{12}UV,\\
\label{eq:simp_comp_v2}
\dot{V}=V-V^2-a_{21}UV.
\end{align}

Now for the important bit, which is the relative magnitude of inter- and intra-specific competition. In the case of red and grey squirrels, there is evidence to suggest the deleterious effect on reds of inter-specific competition is greater than that of intra-specific competition, but the opposite is true for grey squirrels. This means $a_{12}>a_{11}>a_{21}$ and $a_{12}>a_{22}>a_{21}$. For simplicity, we set $a_{12}=2$ and $a_{21}=1/2$, leading to

\begin{align}
\label{eq:simp_comp_u3}
\dot{U}=U-U^2-2UV,\\
\label{eq:simp_comp_v3}
\dot{V}=V-V^2-\frac{UV}{2}.
\end{align}

Now, the model in Equations ({eq}`eq:simp_comp_u3`--{eq}`eq:simp_comp_v3`) is not a terribly precise model. It has not been parametrised from data, but for mathematical and pedagogical convenience. However, as we will see in the homework exercises, the analysis of this model produces results that are qualitatively similar to any situation where $a_{12}>a_{11},a_{22}>a_{21}$, so it is a good model for giving us the key ideas.

## Analysis of an asymmetric competition model

To analyse Equations ({eq}`eq:simp_comp_u3`--{eq}`eq:simp_comp_v3`), we follow the approach of {prf:ref}`ex:nonlin_pp` begin by calculating the equilibrium points, i.e., where $\dot{U}=\dot{V}=0$. Denoting the equilibrium points by $(U_*,V_*)$, we have

\begin{align}
&\mbox{both } \begin{cases}
0=U_*-U_*^2-2U_*V_*\\
0=V_*-V_*^2-\frac{U_*V_*}{2}
\end{cases}
\nonumber \\
\implies \qquad &
\mbox{both }\begin{cases}
0=U_*\left(1-U_*-2V_*\right)\\
0=V_*(1-V_*-\frac{U_*}{2})
\end{cases}  \nonumber \\
\implies \qquad &
\mbox{both }\begin{cases}
0=U_* \quad \mbox{or} \quad 0=1-U_*-2V_*\\
0=V_* \quad \mbox{or} \quad 0=1-V_*-\frac{U_*}{2}.
\end{cases}
\end{align}

One equilibrium point is $(U_*,V_*)=(0,0)$. Another is where $U_*=0$ and $0=1-V_*-U_*/2=1-V_* \implies V_*=1$, so that $(U_*,V_*)=(0,1)$. A third is where $V_*=0$ and $0=1-U_*-2V_*=1-U_* \implies U_*=1$, so that $(U_*,V_*)=(1,0)$. If we try to solve $0=1-V_*-U_*/2$ and $0=1-U_*-2V_*$ simultaneously, we would have both $2V_*=2-U_*$ and $2V_*=1-U_*$, so $1-U_*=2-U_*$ which is never true. Hence there are just three equilibrium points, which are are $(0,0)$, $(0,1)$, and $(1,0)$.

We now examine the nature of each equilibrium point in turn. The Jacobian is

\begin{align}
J &= \left(\begin{array}{cc} 1-2U-2V & -2U \\
-\frac{V}{2} & 1-2V-\frac{U}{2} \end{array}\right),
\end{align}

Therefore

\begin{align}
\label{eq:jac_comp00}
J_{(0,0)} &= \left(\begin{array}{cc} 1 & 0 \\
0 & 1 \end{array}\right), \\
\label{eq:jac_comp01}
J_{(0,1)} &= \left(\begin{array}{cc} -1 & 0 \\
-\frac{1}{2} & -1 \end{array}\right), \\
\label{eq:jac_comp10}
J_{(1,0)} &= \left(\begin{array}{cc} -1 & -2 \\
0 & \frac{1}{2} \end{array}\right).
\end{align}

The eigenvalues of $J_{(0,0)}$ can be read off the diagonal, and we see a repeated eigenvalue of $1$. Thus $(0,0)$ is an unstable node. As it is a diagonal matrix, we can read off the eigenvectors as $(1,0)$ and $(0,1)$, so trajectories point out of $(0,0)$ in the directions $(1,0)$ and $(0,1)$.

Since $J_{(0,1)}$ is a lower-triangular matrix, the eigenvalues can be read off the diagonal, giving a repeated eigenvalue of $\lambda=-1$. The corresponding eigenvector is $(x,y)$ where

\begin{align}
&\left(\begin{array}{cc} -1 & 0 \\
-\frac{1}{2} & -1 \end{array}\right)\left(\begin{array}{c} x \\ y \end{array}\right)=\left(\begin{array}{c} -x \\ -y \end{array}\right) \qquad
\implies \qquad  \begin{cases}-x=-x \\ -x/2-y=-y\end{cases}
\end{align}

which means that $y$ is arbitrary and $x=0$. Thus an eigenvector corresponding to $\lambda$ is

\begin{align}
\left(\begin{array}{c} x \\ y \end{array}\right)=\left(\begin{array}{c} 0 \\ 1 \end{array}\right).
\end{align}

This means that trajectories come into (as $\lambda<0$) $(0,1)$ in the direction $(0,1)$.

Since $J_{(1,0)}$ is an upper-triangular matrix, the eigenvalues can be read off the diagonal, as $\lambda_1=-1$ and $\lambda_2=1/2$. For $\lambda_1$, the corresponding eigenvector is $(x_1,y_1)$ where

\begin{align}
&\left(\begin{array}{cc} -1 & -2 \\
0 & \frac{1}{2} \end{array}\right)\left(\begin{array}{c} x_1 \\ y_1 \end{array}\right)=\left(\begin{array}{c} -x_1 \\ -y_1 \end{array}\right) \qquad
\implies \qquad \begin{cases}-x_1-2y_1=-x_1 \\ y_1/2=-y_1\end{cases}
\end{align}

which means that $x_1$ is arbitrary and $y_1=0$. Thus an eigenvector corresponding to $\lambda_1$ is

\begin{align}
\left(\begin{array}{c} x_1 \\ y_1 \end{array}\right)=\left(\begin{array}{c} 1 \\ 0 \end{array}\right) .
\end{align}

This means that trajectories come into (as $\lambda_1<0$) $(1,0)$ in the direction $(1,0)$.

For $\lambda_2$, the corresponding eigenvector is $(x_2,y_2)$ where

\begin{align}
&\left(\begin{array}{cc} -1 & -2 \\ 0 & \frac{1}{2} \end{array}\right)\left(\begin{array}{c} x_2 \\ y_2 \end{array}\right)=\frac{1}{2}\left(\begin{array}{c} x_2 \\ y_2 \end{array}\right) \qquad
\implies \qquad \begin{cases}-x_2-2y_2=x_2/2 \\ y_2/2=y_2/2\end{cases}
\end{align}

which means that $3x_2=-4y_2$. Thus an eigenvector corresponding to $\lambda_2$ is

\begin{align}
\left(\begin{array}{c} x_2\\ y_2 \end{array}\right)=\left(\begin{array}{c} -4 \\ 3 \end{array}\right)
\end{align}

This means that trajectories come out of (as $\lambda_2>0$) $(1,0)$ in the direction $(-4,3)$.

{numref}`Figure %s <fig:asym_comp>` gives a sketch of the phase portrait for $U,V>0$ (which is the biologically realistic situation). We see that all trajectories tend towards $(U,V)=(0,1)$, which is a situation where we have no red squirrels ($U=0$), just grey squirrels. This is what we are seeing in the British Isles. The grey squirrel is gradually causing the red squirrel numbers to move towards zero. The red squirrel is only maintaining its existence where there are active efforts to conserve it.

```{figure} Images/mps125_simp_comp_asym.png
---
width: 14cm
name: fig:asym_comp
---
Phase portrait for Equations ({eq}`eq:simp_comp_u3`--{eq}`eq:simp_comp_v3`).
```

---

(sec:competing_animals_ex)=
## {numref}`Lecture %s <lec:competing_animals>` Homework exercises

````{homework}
1. For each of the following sets of parameter values, find and classify the equilibrium points of the simple competition model (Equations {eq}`eq:simp_comp_u` and {eq}`eq:simp_comp_v`), sketch the phase portrait, and explain what the results mean for the survival of each species.

   1. $r_1=r_2=a_{11}=a_{22}=1$, $a_{12}=1/2$, $a_{21}=2$.

   2. $r_1=r_2=a_{11}=a_{22}=1$, $a_{12}<1<a_{21}$ but otherwise $a_{12}$ and $a_{21}$ are arbitrary.

   3. $r_1=r_2=1$, $a_{11}=a_{22}=2$, $a_{12}=a_{21}=1$.
````
