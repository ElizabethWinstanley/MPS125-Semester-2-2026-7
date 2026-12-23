(lec:planets_gravity)=
# Motion close to the Earth's surface

## Gravity close to the Earth's surface revisited

In Lecture 17, and some of the subsequent lectures, we looked at the effect of gravity on motion of objects close to the Earth's surface. Here, we will show that this emerges as a special case of Newton's Law of Gravitation.

Let $P$ be an object of mass $m$ at distance $h$ from the Earth's surface. Denote the radius of the Earth by $R$, the mass of the Earth by $M_E$, and assume both $h \ll R$ and $m \ll M_E$.

```{figure} Images/mps125_grav_close_to_earth.png
---
width: 6cm
name: fig:grav_close_to_earth
---
Effect of gravity on an object close to the Earth.
```

Then the gravitational force on $P$ has magnitude

\begin{align}
F = \frac {GM_{E}m}{\left( R + h \right) ^{2}} = \frac {GM_{E}m}{R^{2}} \frac {1}{\left( 1 + \frac {h}{R} \right) ^{2}},
\label{eq:grav_near_earth1}
\end{align}

Since $h\ll R$, we have

\begin{align}
\left( 1 + \frac {h}{R} \right) ^{-2} \approx 1
\end{align}

so that

\begin{align}
F \approx \frac {GM_{E}m}{R^{2}}.
\end{align}

Now, $M_{E}\approx 5.98\times 10^{24}$ kg and $R \approx 6.38 \times 10^{6}$ m. Therefore

\begin{align}
g = \frac {GM_{E}}{R^{2}} \approx \frac {6.67\times 10^{-11} \times 5.98 \times 10^{24} }{\left[ 6.38 \times 10^{6} \right] ^{2}}
\frac { {\mbox {m${}^{3}$ kg${}^{-1}$ s${}^{-2}$ kg}}}{ {\mbox {m${}^{2}$}} } \approx 9.8\mbox{ ms}^{-2},
\label{eq:grav_near_earth2}
\end{align}

which is how we obtained the constant $g$ used in previous lectures.

````{prf:example}

The Moon has mass $M_{M}=7.36 \times 10^{22}$ kg and radius $R_{M}=1.74 \times 10^{6}$&nbsp;m. Calculate the acceleration due to gravity at the surface of the Moon.
````

**Solution.** Let the acceleration due to gravity at the surface of the Moon be $g_{M}$. Then, by an identical argument to that in Equations ({eq}`eq:grav_near_earth1`)-({eq}`eq:grav_near_earth2`), we have

\begin{align}
g_{M} &= \frac {GM_{M}}{R_{M}^{2}} \nonumber \\
& = \frac {6.67\times 10^{-11} \times 7.36 \times 10^{22} }{\left[ 1.74 \times 10^{6} \right] ^{2}} \frac {{\mbox{m${}^{3}$kg${}^{-1}$s${}^{-2}$ kg}}}{ {\mbox {m${}^{2}$}} } \nonumber \\
& = 1.62  \mbox { ms${}^{-2}$}.
\end{align}

$\square$

## Modelling resistance

So far, we have only modelled situations where the effect of gravity acts on its own. However, when an object is moving through a fluid, such as air or water, that fluid will exert a resisting force on the object. This force will grow with the speed of an object. Interestingly, though, experiments suggest that the magnitude of this force has a linear dependence on speed when the speed is low (called linear drag), but a quadratic dependence (called quadratic drag) when the speed is high. The reason for this is complicated and due to something called the Reynolds number, which you do not need to know about now but you may meet if you do fluid dynamics modules later in your degree.

Suppose an object of mass $m$ is dropped, falling under gravity in the direction $-{\bf k}$. There are two forces acting on the object, weight $-mg {\bf k}$ and air resistance ${\bf R}(t)$ ({numref}`Figure %s <fig:ball_air_res>`).

```{figure} Images/mps125_ball_air_res.png
---
width: 6cm
name: fig:ball_air_res
---
An object falling through air.
```

````{prf:definition}

If $\left| {\bf R} \right(t)| =m\lambda v(t)$, where $v(t)$ is the speed of the ball at time $t$ and $\lambda >0$ is a constant, then we say ${\bf R}(t)$ exerts a **linear drag** on the object. If $\left| {\bf R}(t) \right| =m\alpha v^2(t)$ where $\alpha>0$ is a constant then we say ${\bf R}(t)$ exerts a **quadratic drag** on the object.
````

Here we will examine the effect of linear drag. Then ${\bf R}(t) = m\lambda v(t) {\bf k}$ so the total force on the object at time $t$ is $m\lambda v(t) {\bf k} - mg {\bf k}$. By the second law of motion (Equation {eq}`eq:second_law_ndim`) we have

\begin{align}
&-m\frac {{\rm d}v}{{\rm d}t} {\bf k} =  m\lambda v(t) {\bf k} - mg {\bf k}.
\label{eq:k_vector_ball}
\end{align}

Since all the terms in Equation ({eq}`eq:k_vector_ball`) are either parallel or anti-parallel to $\bf k$ we can simply drop the $\bf k$ vector notation and divide by $m$ giving

\begin{align}
\frac {{\rm d}v}{{\rm d}t} = g-\lambda v(t).
\label{eq:ball_air_res}
\end{align}

This is a first order separable ODE. Remember them from Lecture 5 in Semester 1? It can be solved as follows (here we set $v=v(t)$ to ease notation)

\begin{align}
&\frac {{\rm d}v}{{\rm d}t} = g-\lambda v, \nonumber \\
\implies \qquad & \frac{1}{g-\lambda v}\frac {{\rm d}v}{{\rm d}t} = 1, \nonumber \\
\implies \qquad & \int\frac{1}{g-\lambda v}{\rm d}v = \int {\rm d}t, \nonumber \\
\implies \qquad & -\frac{1}{\lambda}\ln(g-\lambda v) = t+c, \mbox{ for a constant $c$} \nonumber \\
\implies \qquad & \ln(g-\lambda v) = -\lambda t-\lambda c,  \nonumber \\
\implies \qquad & g-\lambda v = A\exp(-\lambda t), \mbox{ where $A=\exp(-\lambda c)$} \nonumber \\
\implies \qquad & -\lambda v = A\exp(-\lambda t)-g, \nonumber \\
\implies \qquad & v(t) = \frac{g-A\exp(-\lambda t)}{\lambda}.
\end{align}

A sketch of the speed $v(t)$ as a function of time $t$ is shown below.

```{figure} Images/mps125_terminal_velocity.png
---
width: 12cm
name: fig:terminal_velocity
---
Speed of an object falling through air with linear drag.
```

For $\lambda >0$, as $t\rightarrow \infty$ we have $\exp (-\lambda t) \rightarrow 0$ and the speed of the particle approaches the constant value $g/\lambda$.

````{prf:definition}

The maximum speed of an object falling under gravity and subject to either linear or quadratic drag is called the **terminal velocity**.
````

---

(sec:planets_gravity_ex)=
## {numref}`Lecture %s <lec:planets_gravity>` Homework exercises

````{homework}
1. The planet Neptune has a mass of approximately $10^{26}$ kg, and a radius of 24764km. Using the value $G=6.67 \times 10^{-11}$ kg${}^{-1}$m${}^{3}$s${}^{-2}$, find the acceleration due to gravity at the surface of Neptune, correct to three significant figures.

2. An object of mass $m$ is dropped, falling under gravity in the direction $\bf k$.
   Air resistance ${\bf {R}}(t) = m\lambda [v(t)]^{2} {\bf {k}}$ is acting on the object, where $v(t)$ is the speed of the ball at time $t$ and $\lambda >0$ is a positive constant.
   Find the speed $v(t)$ of the object at time $t$ and the terminal velocity.
````
