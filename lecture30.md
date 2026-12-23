(lec:simple_pend)=
# The simple pendulum: from gravity to nonlinear ODEs

Way back in Lecture 8 from Semester 1, we highlighted the fact that many systems in nature are nonlinear, and that these require qualitative methods for solving. We then examined some of those methods for first order ODEs (recall ‘phase lines' and ‘direction fields'). In the remaining lectures, we will develop techniques for second order ODEs. We will also find out that these techniques can also be applied to systems of two first order ODEs.

In this lecture, we will begin this journey, starting from a gravity-motivated example: the simple pendulum. This models a bob of mass $m$ on the end of a string of negligible mass and length $l$, whose other end is attached to a frictionless pivot ({numref}`Figure %s <fig:simple_pendulum>`).

```{figure} Images/mps125_simple_pendulum.png
---
width: 6cm
name: fig:simple_pendulum
---
Simple pendulum.
```

The bob always remains a distance $l$ from the pivot.
Let us therefore consider the net force perpendicular to the string (i.e. tangential to the path of the bob). In {numref}`Figure %s <fig:simple_pendulum>`, when the string is vertical $\theta =0$. Therefore, the force acting on the bob perpendicular to the string is $-mg\sin(\theta)$.
By the second law of motion (Equation 106 from Semester 1), $ma=-mg\sin(\theta)$, where $a$ is the acceleration perpendicular to the string, in the direction of increasing $\theta$.

Denote by $s$ the arc length between the lowest location of the bob ($\theta=0$) and its current location. Then notice two things. First, $\ddot{s}=a$, and second, $s=l\theta$, as long as $\theta$ is measured in radians. (Why? Because the circumference of a circle of radius $l$ is $2\pi l$, so the arc length of a segment with angle $\theta$ is $2\pi l\times \theta/(2\pi)$). Altogether, we have

\begin{align}
&ma=-mg\sin(\theta),\nonumber \\
\implies \qquad & m\ddot{s}=-mg\sin(\theta),\nonumber \\
\implies \qquad & \ddot{s}=-g\sin(\theta),\nonumber \\
\implies \qquad & l\ddot{\theta}=-g\sin(\theta),\nonumber \\
\implies \qquad & \ddot{\theta}=-\frac{g}{l}\sin(\theta).
\label{eq:simple_pendulum}
\end{align}

Equation ({eq}`eq:simple_pendulum`) is a nonlinear second order ODE. These are not, in general, soluble by exact techniques. However, we can use graphical methods, which results in something called a ‘phase portrait'.

To make use of these methods, we start by turning the second order ODE from Equation ({eq}`eq:simple_pendulum`) into two first order ODEs using the following transformation

\begin{align}
U=\theta, \qquad V=\dot{\theta}.
\end{align}

Then, since $\ddot{\theta}=\dot{V}$, Equation ({eq}`eq:simple_pendulum`) can be written as

\begin{align}
\dot{V}=-\frac{g}{l}\sin(U),
\end{align}

which is a first order ODE in two dependent variables, $U$ and $V$. Since $\dot{U}=\dot{\theta}=V$, we have another first order ODE in the same two variables. In other words, we have a system of two ODEs

\begin{align}
\label{eq:simple_pendulum_planar1}
\dot{U}&=V, \\
\label{eq:simple_pendulum_planar2}
\dot{V}&=-\frac{g}{l}\sin(U).
\end{align}

````{prf:definition}

An **planar autonomous system of ODEs in two variables**, $U$ and $V$ is a pair of simultaneous equations of the following form

\begin{align}
\label{eq:planar_system1}
\dot{U}&=f_1(U,V), \\
\label{eq:planar_system2}
\dot{V}&=f_2(U,V),
\end{align}

where $f_1(U,V)$ and $f_2(U,V)$ are functions (which in this module will always be as smooth as they need to be). The **phase portrait** of a planar autonomous system of ODEs is a diagram showing solutions of the system in Equations ({eq}`eq:planar_system1`-{eq}`eq:planar_system2`) on the $(U,V)$-plane, for various initial conditions.
````

One way of plotting a phase portrait is to solve Equations ({eq}`eq:planar_system1`-{eq}`eq:planar_system2`) exactly and then plot the solution. However, when the functions are nonlinear, this is often impossible. Instead, over the next few lectures, we will be examining methods for plotting phase portraits of planar autonomous systems **without needing to solve the equations exactly**. This is a generalisation of the phase line techniques you learned in Lecture 8 of Semester 1.

In this lecture, we are going to use the very simplest method, called ‘join the dots' to plot the phase portrait of Equations ({eq}`eq:simple_pendulum_planar1`-{eq}`eq:simple_pendulum_planar2`) in the case $g/l=1$, i.e. the system

\begin{align}
\label{eq:simple_pendulum_planar1b}
\dot{U}&=V, \\
\label{eq:simple_pendulum_planar2b}
\dot{V}&=-\sin(U).
\end{align}

This method is very much like the children's activity of the same name, so don't over-think it! The idea is that, although we cannot write $U$ and $V$ as functions of $t$ in closed algebraic expressions, we do know how $U$ and $V$ change over time. Therefore, given values of $U(t)$ and $V(t)$, we can estimate the values of $U(t+\tau)$ and $V(t+\tau)$ for arbitrarily small $\tau$ as

\begin{align}
U(t+\tau) &\approx U(t)+\tau\dot{U}(t), \\
V(t+\tau) &\approx V(t)+\tau\dot{V}(t).
\end{align}

Thus on the $(U,V)$-plane, we can draw an arrow at the point $(U(t),V(t))$ in the direction towards $(U(t+\tau),V(t+\tau))$. This direction is given by the vector $(\dot{U}(t),\dot{V}(t))$ and represents how the solution changes over time when at the point $(U(t),V(t))$. If we plot a whole load of these vectors on the $(U,V)$ plane and then join them up, we get a picture of the solution. (Note that this method is not a million miles from the direction field method of Lecture 9 from Semester 1).

To apply this method to Equations ({eq}`eq:simple_pendulum_planar1b`-{eq}`eq:simple_pendulum_planar2b`), we first construct a table ({numref}`Table %s <tab:phase_plane_sp>`) of vectors $(\dot{U},\dot{V})$ for a range of values of $(U,V)$.

```{table} Calculations for constructing the phase portrait for the simple pendulum.
:name: tab:phase_plane_sp
:align: center

| $\downarrow V\,\vert\,U\rightarrow$ | $-\pi$ | $-\pi/2$ | $0$ | $\pi/2$ | $\pi$ | $3\pi/2$ | $2\pi$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| -1 | (-1,0) | (-1,1) | (-1,0) | (-1,-1) | (-1,0) | (-1,1) | (-1,0) |
| -0.5 | (-0.5,0) | (-0.5,1) | (-0.5,0) | (-0.5,-1) | (-0.5,0) | (-0.5,1) | (-0.5,0) |
| 0 | (0,0) | (0,1) | (0,0) | (0,-1) | (0,0) | (0,1) | (0,0) |
| 0.5 | (0.5,0) | (0.5,1) | (0.5,0) | (0.5,-1) | (0.5,0) | (0.5,1) | (0.5,0) |
| 1 | (1,0) | (1,1) | (1,0) | (1,-1) | (1,0) | (1,1) | (1,0) |
| 1.5 | (1.5,0) | (1.5,1) | (1.5,0) | (1.5,-1) | (1.5,0) | (1.5,1) | (1.5,0) |
```

Then we plot them in {numref}`Figure %s <fig:phase_plane_sp>` to give the phase portrait. We can join the arrows to give qualitative to solutions Equations ({eq}`eq:simple_pendulum_planar1b`--{eq}`eq:simple_pendulum_planar2b`).

```{figure} Images/mps125_phase_plane_sp2.png
---
width: 13cm
name: fig:phase_plane_sp
---
Phase portrait for the simple pendulum. Two qualitative solutions to Equations ({eq}`eq:simple_pendulum_planar1b`--{eq}`eq:simple_pendulum_planar2b`) are given by the red curves.
```

At any point where $(\dot{U},\dot{V})=(0,0)$, the solution does not change over time. This follows from the definitions of $\dot{U}$ and $\dot{V}$ as ‘the rates of change of $U$ and $V$ over time' respectively. At such points, called equilibrium points, we plot a dot on the phase portrait.

````{prf:definition}

For the system of ODEs in Equations ({eq}`eq:planar_system1`-{eq}`eq:planar_system2`), an **equilibrium point** is a point $(U_*,V_*)$ such that $f_1(U_*,V_*)=f_2(U_*,V_*)=0$.
````

---

(sec:simple_pend_ex)=
## {numref}`Lecture %s <lec:simple_pend>` Homework exercises

````{homework}
1. Write the following ordinary differential equation

   \begin{align*}
   \frac{d^{2}U}{dt^{2}}\ +\frac{dU}{dt} +\sin(U)= 0
   \end{align*}

   as a system of two first order equations in the form

   \begin{align*}
   \dot{U} = f_1(U,V),\qquad \dot{V}=f_2(U,V).
   \end{align*}

   Find the equilibrium points of the system and sketch a phase portrait of the system.
````
