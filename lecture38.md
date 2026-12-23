(lec:disease)=
# The SIR model of disease spread

When a disease emerges and spreads across the world, it has potential to cause a huge amount of devastation, to both lives and livelihoods, as we know all too well from living through the COVID-19 pandemic. However, mathematical models can help both predict the spread of diseases and assess which measures may best mitigate against the worst effects of a pandemic.

## The model

In this lecture, we will learn about a simple, yet useful, model of disease spread, called the SIR (pronounced ‘ess-eye-arr') model. Individuals are classified as Susceptible, Infected, or Removed. We denote by $S(t)$, $I(t)$, and $R(t)$ the number of individuals in each of these three categories respectively (perhaps measured in units of thousands or millions of individuals depending on the context). Susceptible individuals are those who have a possibility of catching the disease and infected individuals have the disease. Removed individuals are either dead or have recovered from the disease and are now immune: the assumption being that getting the disease once guarantees immunity (which is true for chicken pox but not for COVID-19, for example).

We assume that the total number of individuals is fixed at $N$, so there are no births. We also assume there are no deaths from causes other than the disease. Deaths from the disease merely send an individual into the Removed category so do not affect $N$. Denoting by $\beta>0$ the infection rate and $\gamma>0$ the removal rate, the model is as follows

\begin{align}
\label{eq:sir_s}
\dot{S}&=-\beta IS,\\
\label{eq:sir_i}
\dot{I}&=\beta IS-\gamma I,\\
\label{eq:sir_r}
\dot{R}&=\gamma I.
\end{align}

Before we analyse this, let's make some comments about the parameters. We are assuming here that infections occur due to infected individuals transmitting the disease to susceptible individuals. Therefore the rate of decrease of susceptibles must be proportional to both the number of susceptibles and the number of infecteds. Hence susceptible individuals become infected at a rate $\beta$ proportional to the product of $I$ and $S$ (Equation {eq}`eq:sir_s`). However, the rate $\gamma$ at which people recover or die from the disease is just proportional to the number of infecteds (Equations {eq}`eq:sir_i`--{eq}`eq:sir_r`).

Equations ({eq}`eq:sir_s`--{eq}`eq:sir_r`) form a system of three ODEs. However, notice that

\begin{align}
\dot{S}+\dot{I}+\dot{R}=-\beta IS+\beta IS-\gamma I+\gamma I=0.
\end{align}

Therefore the total population size does not change. Indeed $S(t)+I(t)+R(t)=N$ so we can set $R(t)=N-I(t)-S(t)$. This means that Equation ({eq}`eq:sir_r`) follows automatically from Equations ({eq}`eq:sir_s`) and ({eq}`eq:sir_i`), as follows

\begin{align}
\mbox{LHS}=\dot{R}=\frac{\rm d}{{\rm d}t}[N-I-S]=-\dot{I}-\dot{S}=-\beta IS+\beta IS+\gamma I=\gamma I = \mbox{RHS}.
\end{align}

Thus we can reduce Equations ({eq}`eq:sir_s`--{eq}`eq:sir_r`) to the following planar system of ODEs

\begin{align}
\label{eq:sir_s2}
\dot{S}&=-\beta IS,\\
\label{eq:sir_i2}
\dot{I}&=\beta IS-\gamma I.
\end{align}

Now we have the model, we can start to analyse it to answer scientific questions. One such question is whether a newly-introduced disease will die out or start spreading. For the latter to happen, we need $\dot{I}>0$ just after the disease emerges in the population. At this point in time, almost everyone is susceptible, i.e. $S(0) \approx N$. Therefore, at the outbreak of an infection, Equation ({eq}`eq:sir_i2`) gives us

\begin{align}
\dot{I}\approx (\beta N-\gamma)I.
\end{align}

Therefore if $\beta N > \gamma$ then the number of infecteds will start to increase and the disease starts to spread through the population. Otherwise, the disease will die out (this is what happened to the $\epsilon, \zeta, \eta, \theta, \iota, \kappa, \lambda, \mu, \nu$, and $\xi$ variants of COVID-19, in case you wondered why we jumped from Delta to Omicron in 2021).

We can gain more insight into the behaviour of this system through drawing the phase portrait. First, we look for the equilibrium points, i.e., where $\dot{S}=\dot{I}=0$. For $\dot{S}$ to be zero, we need either $I=0$ or $S=0$. If $I=0$ then $\dot{I}=0$ automatically, so $(I,S)=(0,S_*)$ is an equilibrium point for any $S_*$. If $S=0$ then setting $\dot{I}=0$ in Equation ({eq}`eq:sir_i2`) means that $I=0$. Hence the only equilibrium points are $(I,S)=(0,S_*)$ for any $S_* \in [0,N]$.

Since we have a whole interval of fixed points along the $S$-axis, it is not that helpful to classify the equilibrium points as we did in Lectures {numref}`%s <lec:lin_planar>` and {numref}`%s <lec:lin2nonlin>`. Instead, to plot the phase portrait, we will use the nullcline technique. This requires a little digression, which will take the form of {numref}`Section %s <sec:nullclines>`.

(sec:nullclines)=
## Nullclines

````{prf:definition}

For a system of planar autonomous ODEs

\begin{align}
\dot{U}&=f_1(U,V),\\
\dot{V}&=f_2(U,V),
\end{align}

a **nullcline** is a curve whereby either $\dot{U}=0$ or $\dot{V}=0$. The curve $\dot{U}=0$ is called the **$U$-nullcline** and the curve $\dot{V}=0$ is called the **$V$-nullcline**.
````

Notice that a nullcline is different from an equilibrium point. In the former, either $\dot{U}=0$ or $\dot{V}=0$. In the latter, both $\dot{U}=0$ and $\dot{V}=0$. They are related, though: equilibrium points occur where the nullclines cross. The next example shows how to put nullclines into practice to draw the phase portrait of a planar system of autonomous ODEs.

````{prf:example}

Sketch the nullclines the following system of ODEs and use them to plot the phase portrait

\begin{align}
\label{eq:nullcline_eq1}
\dot{U} &= 2V-U^2, \\
\label{eq:nullcline_eq2}
\dot{V} &= 4-V-U.
\end{align}
````

**Solution.** The $U$-nullcline is the line $V=U^2/2$ and the $V$-nullcline is the line $V=4-U$. These are shown in {numref}`Figure %s <fig:simple_nullclines>` (red and blue curves). Along the $U$-nullcline, trajectories are vertical, since there is no change in the $U$-direction ($\dot{U}=0$). Similarly, along the $V$-nullcline, trajectories are horizontal.

The nullclines split the plane into four regions. In each region, the general direction of any trajectory can be classified into one of north-east (NE), north-west (NW), south-east (SE), or south-west (SW). Here, we are ignoring the exact direction: i.e. any direction between east and north (going anticlockwise) is classified as NE, any direction from north to west is NW, any direction from west to south is SW, and any direction from south to east is SE. We can determine which of the four options pertain to each region by picking representative points in each region and calculating the trajectory direction $(\dot{U},\dot{V})$ in each. This is best seen by constructing a table ({numref}`Table %s <tab:nullcline>`).

```{table} Trajectory directions
:name: tab:nullcline
:align: center

| $U$ | $V$ | $\dot{U}$ | $\dot{V}$ | Direction |
| :---: | :---: | :---: | :---: | :---: |
| 2 | 1 | -2 | 1 | NW |
| 3 | 2 | -5 | -1 | SW |
| 2 | 3 | 2 | -1 | SE |
| 1 | 2 | 3 | 1 | NE |
| -5 | 10 | -5 | -1 | SW |
```

We then add trajectory arrows in the appropriate directions in each of the four regions ({numref}`Figure %s <fig:simple_nullclines>`).
These arrows then enable us to sketch in some sample trajectories ({numref}`Figure %s <fig:simple_nullclines_phase>`).

```{figure} Images/mps125_simple_nullclines.png
---
width: 13cm
name: fig:simple_nullclines
---
Nullcline diagram for the system in Equations ({eq}`eq:nullcline_eq1`) and ({eq}`eq:nullcline_eq2`). The red curve is the $U$-nullcline and the blue curve is the $V$-nullcline. The black arrows denote the general direction (NE, NW, SE, or SW) of trajectories in each of the four regions demarcated by nullclines.
```

```{figure} Images/mps125_simple_nullclines_phase.png
---
width: 13cm
name: fig:simple_nullclines_phase
---
Phase portrait for the system in Equations ({eq}`eq:nullcline_eq1`) and ({eq}`eq:nullcline_eq2`). The red curve is the $U$-nullcline and the blue curve is the $V$-nullcline.
```

(sec:sir_pp)=
## Phase portraits for the SIR model

Let's apply the nullcline technique to the SIR model in Equations ({eq}`eq:sir_s2`)-({eq}`eq:sir_i2`). The nullclines are

\begin{align}
S\mbox{-nullcline:} & \quad S=0 \quad \mbox{or} \quad I=0,  \\
I\mbox{-nullcline:} & \quad  I=0 \quad \mbox{or} \quad I\ne 0 \quad \mbox{and} \quad S=\frac{\gamma}{\beta}.
\end{align}

These are sketched in {numref}`Figure %s <fig:sir_nullclines>`. Now, since $S,I\geq 0$ (as one cannot have a negative number of individuals) and also $S+I\leq N$ (as the population is of size $N$), we are only interested in trajectories in the triangle bounded by $S=0$, $I=0$, and $S+I=N$. This is called the **feasible region**.

There are two cases. If $\gamma/\beta \geq N$ then the $I$-nullcline is outside the feasible region (or on the boundary if $\gamma/\beta = N$). Here, every trajectory within the feasible region points in a roughly SW direction and ends up on the $S$-axis. The precise place the trajectory lands on the $S$ axis depends upon its initial condition. However, recall that the initial condition for a new disease is to have $I(0)$ quite small and $S(0)$ just less than $N$, so the trajectory ends up pretty close to $S=N$.

The other case is $\gamma/\beta <N$. Here, the $I$-nullcline splits the feasible region into two. To the right of the line $S=\gamma/\beta$, trajectories point in a broadly NW direction, then they cross $S=\gamma/\beta$ in a westerly direction, before switching to a roughly SW direction and eventually ending on the $S$-axis to the left of $S=\gamma/\beta$. Thus the limit of $S(t)$ as $t\rightarrow \infty$ will always be less than $\gamma/\beta$, even if the initial condition has $S(0)$ just less then $N$. The rest of the individuals will be removed from the system, via recovery or death. If the disease is such that ‘removed' often means ‘dead' then this is clearly highly problematic. If models suggest this then, to reduce deaths, the best thing is to put control measures in place as soon as possible. Mathematics can help understand how extreme those control measures need to be, to put the disease spread into decline. That will be the subject of our next, and final, lecture.

```{image} Images/mps125_sir_A.png
:width: 14cm
:align: center
:class: multi-panel-top
```

```{figure} Images/mps125_sir_B.png
---
width: 14cm
name: fig:sir_nullclines
class: multi-panel-bottom
---
The top panel shows the case where $\gamma/\beta>N$ and the disease dies out. The lower panel shows the case $\gamma/\beta <N$, where the disease spreads.
```

---

(sec:disease_ex)=
## {numref}`Lecture %s <lec:disease>` Homework exercises

````{homework}
1. For the following systems, plot the nullclines and the rough directions (i.e. SE, SW, NW, NE) of the trajectories in each region demarcated by the nullclines (see {numref}`Figure %s <fig:simple_nullclines>` for an example).

   1. $\dot{U}=V-U$, $\dot{V}=V-U^2$,

   2. $\dot{U}=V-U^2$, $\dot{V}=V-2U^2+2U$,

   3. $\dot{U}=V^2-U^2$, $\dot{V}=V-U^2+U$.
````
