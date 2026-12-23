(lec:apples_planets)=
# On apples and planets

It is often said that ‘Newton discovered gravity'. This is of course completely untrue. People have always known that things fall to the ground when dropped! However, what he did discover about gravity was truly remarkable.

Newton was concerned with understanding the causes of planetary motion: something that had occupied the thoughts of some of the greatest minds of his time and before. In deep thought one day about the motion of planets, so the story goes, the penny dropped. Except the penny was an apple. Falling off a tree. And a revolutionary thought occurred to Sir Isaac: perhaps the force that caused this apple to drop was the same one that causes the planets to move. Perhaps, moreover, any object with mass exerts a force on every other object with mass. But that force is so small that it is only easily observed for really massive objects like planets.

Now these are pretty out-there thoughts, if you think about it. But his ideas fitted observations so well, about both planetary motion and falling apples, that they could not be ignored. Indeed, over the following decades and centuries, they were shown experimentally to be highly accurate. Without a shadow of a doubt, this was one of the most remarkable achievements in the field of mathematical modelling. That anyone can have thoughts that are so wild and yet so accurate is truly inspirational.
But enough of the hype, let's see the equation.

````{prf:definition}

Any two objects will attract one another with a force of magnitude

\begin{align}
F=\frac {GM_{1}M_{2}}{R^{2}},
\label{eq:law_of_gravity}
\end{align}

where $M_{1}$ and $M_{2}$ are the masses of the objects, $R$ is the distance between the centre of mass of each body, and $G\approx 6.67 \times 10^{-11}$ m${}^{3}$kg${}^{-1}$s${}^{-2}$ is the **Gravitational Constant**. Equation ({eq}`eq:law_of_gravity`) is called **Newton's Law of Gravitation**. It is an example of an **inverse square law** as $F$ is proportional to the inverse square of $R$. The force exerted on $M_1$ acts in the direction of the straight line towards $M_2$, and the force on $M_2$ acts in the opposite direction.
````

````{prf:example}

Calculate the magnitude of the gravitational force between

1. two students, each of mass 70 kg, sitting 1 m apart,

2. the international space station (ISS) and the Earth, using

   - Mass of the Earth $= 6\times 10^{24} {\mbox { kg}}$,

   - Radius of the Earth $= 6000 {\mbox { km}}$,

   - Mass of the ISS $= 4\times 10^{5} {\mbox { kg}}$,

   - Height of the ISS above the Earth's surface $= 350 {\mbox { km}}$.
````

**Solution.** (a) By Equation ({eq}`eq:law_of_gravity`)

\begin{align}
\left| {\bf F} \right| & = \frac {6.67 \times 10^{-11} \times 70 \times 70}{1^{2}} {\mbox { N}} \nonumber \\
& \approx 3.27 \times 10^{-7}{\mbox { N}}.
\end{align}

(b) In Equation ({eq}`eq:law_of_gravity`), $R$ is the distance between the centres of the bodies. Therefore

\begin{align}
R & = {\mbox {height of the ISS above the Earth's surface}} + {\mbox {radius of the Earth}} \nonumber \\
& = 350 {\mbox { km}} + 6000 {\mbox { km}} \nonumber \\
& =	6350 {\mbox { km}} \nonumber \\
& = 6.35 \times 10^{6} {\mbox { m}}.
\end{align}

Then the magnitude of the gravitational force is

\begin{align}
\left| {\bf F} \right| & =
\frac { 6.67 \times 10^{-11} \times 6 \times 10^{24} \times 4 \times 10^{5}}{\left[ 6.35 \times 10^{6} \right] ^{2}} {\mbox { N}} \nonumber \\
& \approx 3.97 \times 10^{6} {\mbox { N}} .
\end{align}

$\square$

At the start of the lecture, we noted that Newton was thinking about the movement of the planets when he came up with his theory of gravitation. So let's see how we can apply Equation ({eq}`eq:law_of_gravity`) to the motion of planets.

````{prf:example}

A planet, $P$, is moving round the Sun, $S$. Let the displacement vector of $P$ relative to $S$ be ${\bf r}(t)$ where

\begin{align}
{\bf r}(t) = R\left[ {\bf i} \cos \left( \omega t \right) + {\bf j} \sin \left( \omega t \right) \right] ,
\end{align}

with $R$ and $\omega$ being positive constants.

1. Show that the planet moves around the Sun on a circle of radius $R$.

2. Show that the planet returns to its original position when $t=T$, where $T = \dfrac {2\pi }{\omega }$.

3. Find the velocity, speed and acceleration of the planet.

4. Use Newton's Law of Gravitation to show that

   \begin{align}
   \frac {R^{3}}{T^{2}} = \frac {GM_{S}}{4\pi ^{2}}
   \end{align}

   where $M_{S}$ is the mass of the Sun.
````

**Solution.** (a) We have $\left| {\bf r} \right| = {\sqrt {R^{2}\cos ^{2} \left( \omega t \right) + R^{2} \sin ^{2} \left( \omega t \right) }}={\sqrt {R^{2}}}=R.$ Therefore the planet moves round the Sun on a circle of radius $\left| {\bf r} \right| =R$.

```{figure} Images/mps125_planet_round_sun.png
---
width: 6cm
name: fig:planet_round_sun
---
Planet orbiting the Sun.
```

(b) At time $t=0$, the position vector of the planet is ${\bf r}= R {\bf i}$. The planet will return to its original position at time $t=T$, where

\begin{align}
R\left[ {\bf i} \cos \left( \omega T \right) + {\bf j} \sin \left( \omega T \right) \right] = R{\bf i}.
\end{align}

Equating coefficients gives $\cos(\omega T) = 1$ and $\sin(\omega T) = 0$. The lowest positive value of $\omega T$ for which these equations are satisfied is $\omega T = 2\pi$, which means

\begin{align}
T = \frac{2\pi }{\omega }.
\label{eq:T_omega}
\end{align}

(c) The velocity of the planet relative to the Sun is

\begin{align}
{\dot {\bf r}} = -R\omega {\bf i} \sin \left( \omega t \right) + R\omega {\bf j} \cos \left( \omega t \right) .
\end{align}

Therefore the speed of the planet is

\begin{align}
\left| {\dot {\bf r}} \right| = {\sqrt {R^{2} \omega ^{2} \sin ^{2} \left( \omega t \right) + R^{2} \omega ^{2} \cos ^{2} \left( \omega t \right) }} = {\sqrt {R^{2}\omega ^{2}}} = R\omega ,
\end{align}

which is a constant. The acceleration of the planet is

\begin{align}
{\ddot {\bf r}} = -R\omega ^{2} {\bf i} \cos \left( \omega t \right) - R\omega ^{2} {\bf j} \sin \left( \omega t \right)
=-\omega ^{2} {\bf r}.
\end{align}

(d) Using Newton's Second Law (Equation {eq}`eq:second_law_ndim`), if $M_{P}$ is the mass of the planet and $M_{S}$ is the mass of the Sun,

\begin{align}
{\mbox { component of the force on $P$ in the direction ${\overrightarrow{PS}}$}}=M_{P}\left| {\ddot {\bf r}} \right| =
M_{P}R\omega ^{2}.
\end{align}

By Newton's Law of Gravitation (Equation {eq}`eq:law_of_gravity`),

\begin{align}
&M_{P}R\omega ^{2} = \frac {GM_{S}M_{P}}{R^{2}} \nonumber \\
\implies \qquad & R\omega ^{2} = \frac {GM_{S}}{R^{2}}.
\end{align}

Using Equation ({eq}`eq:T_omega`), we have

\begin{align}
\frac {4\pi ^{2}}{T^{2}} R = \frac {GM_{S}}{R^{2}},
\end{align}

which rearranges to give

\begin{align}
\frac {R^{3}}{T^{2}} = \frac {GM_{S}}{4\pi ^{2}}.
\label{eq:kepler}
\end{align}

$\square$

````{prf:definition}

In the previous example, $T$ is known as the **period** of the orbit. Notice that $GM_{S}$ is the same for all planets. Therefore, by Equation ({eq}`eq:kepler`), ${R^{3}}/{T^{2}}$ is the same for all planets. This is known as **Kepler's third law**.
````

````{prf:example}

Use Kepler's third law (Equation {eq}`eq:kepler`) to estimate the mass of the Sun, given that the radius of the Earth's orbit is $1.50 \times 10^{11}$ m.
````

**Solution.** By Equation ({eq}`eq:kepler`)

\begin{align}
&\frac {R^{3}}{T^{2}} = \frac {GM_{S}}{4\pi ^{2}},\nonumber \\
\implies \qquad & M_{S} = \frac {4\pi ^{2}R^{3}}{GT^{2}}.
\end{align}

For Earth, $T = 365 {\mbox { days}}= 365\times 24 \times 60 \times 60 {\mbox { s}}\approx 3.154 \times 10^{7} {\mbox { s}}$. Therefore we have

\begin{align}
M_{S} & =
\frac {4\pi ^{2} \times \left[ 1.50 \times 10^{11} \right] ^{3}}{6.67 \times 10^{-11} \times \left[ 3.154 \times 10^{7} \right] ^{2} }
\frac {{\mbox {m${}^{3}$}}}{{\mbox {m${}^{3}$kg${}^{-1}$s${}^{-2}$s${}^{2}$}}}
\nonumber \\
& = 2.00 \times 10^{30} {\mbox { kg}}.
\end{align}

$\square$

---

(sec:apples_planets_ex)=
## {numref}`Lecture %s <lec:apples_planets>` Homework exercises

````{homework}
1. Use Newton's Law of Gravitation to show that the units of Newton's Universal Gravitational Constant are kg${}^{-1}$ m${}^{3}$ s${}^{-2}$.

2. A particle is projected with speed $u$ vertically upwards from a planet of mass $M$ and radius $R$. If, at time $t$, the particle has speed $v$ and is a distance $r$ from the centre of the planet, show that the equation of motion of the particle can be written in the form

   \begin{align*}
   v \frac {dv}{dr} = - \frac {GM}{r^{2}},
   \end{align*}

   where $G$ is Newton's Universal Gravitational Constant. By integrating the equation of motion for the particle, show that

   \begin{align*}
   \frac {1}{2} \left( v^{2} - u^{2} \right) = \frac {GM}{r} - \frac {GM}{R}.
   \end{align*}

   Hence show that the particle can escape to infinity only if its speed of projection $u$
   satisfies

   \begin{align*}
   u > {\sqrt {\frac {2GM}{R}}}.
   \end{align*}

   The minimum value of $u$ is known as the *escape velocity* of the planet.
   Calculate the escape velocity of the Earth, given that the mass of the Earth is $6\times 10^{24}$kg and its radius $6000$km, and using the value $G= 6.67 \times 10^{-11}$ kg${}^{-1}$ m${}^{3}$ s${}^{-2}$, giving your answer correct to three significant figures.

3. Use Kepler's third law to estimate the distance of each of the following planets from the Sun

   1. Mercury, whose orbit takes about 88 days,

   2. Mars, whose orbit takes about 687 days,

   3. Saturn, whose orbit takes about 29 years.

4. The distance from the Earth to the Sun is called an Astronomical Unit (AU). Venus is about 0.72 AU from the Sun and Uranus is about 19.2 AU from the Sun. Estimate the periods of their orbits.

5. A black hole is formed by a body whose escape velocity exceeds
   the velocity of light $c$. Show that the radius $R$ of a black hole of mass $M$ satisfies the inequality

   \begin{align*}
   R< \frac {2GM}{c^{2}}.
   \end{align*}

   Hence find the maximum radius of a black hole having the same mass as the Sun, using $c= 3 \times 10^{8}$ ms${}^{-1}$, $M=2.0\times 10^{30}$ kg and $G=6.67 \times 10^{-11}$kg${}^{-1}$ m${}^{3}$s${}^{-2}$. Show that the acceleration due to gravity at the surface of a black hole of maximum radius is approximately $5.53 \times 10^{10}$ times greater than the acceleration due to gravity
   at the surface of the Sun itself. You are given that the radius of the Sun is
   $6.96 \times 10^{8}$ m. Discuss whether a constant gravitational acceleration
   could be a reasonable model near the surface of the black hole.
````
