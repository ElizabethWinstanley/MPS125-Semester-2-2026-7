(lec:force_ndim)=
# Forces in more than one dimension

In Lecture 10 from Semester 1 we met forces in one dimension, and saw several examples in subsequent lectures. However, as we discussed in Lecture 15 from Semester 1, restricting ourselves to one dimension is very limiting as there are (at least) three dimensions in physical space.

```{figure} Images/mps125_pendulum.png
---
width: 6cm
name: fig:pendulum
---
Simple pendulum.
```

For example, {numref}`Figure %s <fig:pendulum>` shows a pendulum bob swinging on the end of a string. Assuming that the string has negligible mass and also ignoring friction, there are two forces acting in different directions. The first is the force of gravity that acts in a downwards direction and second is the tension on the string, which acts at an angle $\theta$ to the vertical. We can write each of these forces in vector notation. The force due to gravity is

\begin{align}
{\bf F}_G=-mg{\bf k},
\end{align}

where $m$ is the mass of the bob, $g$ is the gravitational constant and ${\bf {k}}$ is a unit vector pointing vertically upwards. Assuming the horizontal direction in {numref}`Figure %s <fig:pendulum>` is ${\bf i}$, the tension in the string is

\begin{align}
{\bf F}_T=T[-\sin(\theta){\bf i}+\cos(\theta){\bf k}],
\end{align}

where $T$ is the magnitude of the tension in the string. In other words, the tension in the string consists of a force of $T\sin(\theta)$ in the negative horizontal direction and a force of $T\cos(\theta)$ in the upwards direction.
Here we have used the following result:

````{prf:definition}

The **component** of a force ${\bf F}$ in a direction making an angle $\theta$ with the direction of the force is

\begin{equation}
| {\bf F} | \cos (\theta ).
\end{equation}
````

In general, any force in three dimensions can be written as

\begin{align}
{\bf F}=F_x{\bf i}+F_y{\bf j}+F_z{\bf k},
\end{align}

where $F_x$, $F_y$, and $F_z$ are scalar constants.

````{prf:definition}

$F_x$, $F_y$, and $F_z$ are called the **components** of ${\bf F}$. The **magnitude** of ${\bf F}$ is $|{\bf F}|$ so that

\begin{align}
|{\bf F}|=|F_x{\bf i}+F_y{\bf j}+F_z{\bf k}|=\left|\left(\begin{array}{c}F_x \\ F_y \\ F_z\end{array}\right)\right|=\sqrt{F_x^2+F_y^2+F_z^2}.
\end{align}
````

The last equality uses the ever-handy theorem often attributed to Pythagoras, but which was also known contemporaneously (and probably even earlier) in India, as well as possibly in ancient Egypt and Mesopotamia (modern day Iraq and surrounding regions) prior to Pythagoras. As is often the case, history is much more complex than our naming conventions suggest!

You may recall from your Core module that the sum of two vectors, ${\bf v}_A$ and ${\bf v}_B$, can be visualised by drawing ${\bf v}_A$ and ${\bf v}_B$ as two edges of a triangle. The third edge then represents ${\bf v}_A+{\bf v}_B$. Since forces are vectors, the same idea holds for forces, as shown in {numref}`Figure %s <fig:res_force>`.

````{prf:definition}

Let ${\bf F}_A$ and ${\bf F}_B$ be two forces applied on an object. Then the overall force on the object, called the **resultant force**, is ${\bf F}_R={\bf F}_A+{\bf F}_B$, and can be visualised using {numref}`Figure %s <fig:res_force>`.

```{figure} Images/mps125_res_force.png
---
width: 8cm
name: fig:res_force
---
The resultant force.
```
````

In Lecture 10 from Semester 1 we met the second law of motion in one dimension (Equation 106), which is a fundamental law linking motion and force. It also applies in arbitrary dimensions. Specifically, if the position vector ${\bf r}(t)$ is the location of an object of mass $m$ relative to some origin ${\bf O}$ at time $t$, and the object is subject to a net force of ${\bf F}$, then the second law says

\begin{align}
{\bf F}=m{\bf a}=m\ddot{\bf r},
\label{eq:second_law_ndim}
\end{align}

where ${\bf a}$ is the acceleration of the object. (You may wish to recall the definitions of velocity and acceleration in arbitrary dimensions from Lecture 15 of Semester 1, Equations (179) and (180). The force ${\bf F}$ may be a constant force, or it may be a function of location and/or velocity, denoted ${\bf F}({\bf r},\dot{\bf r})$. We saw this in the one dimensional case in Semester 1 (Equation 106). The multi-dimensional version of Equation (106) is

\begin{align}
\ddot{\bf r}=\frac{1}{m}{\bf F}({\bf r},\dot{\bf r}).
\label{eq:second_law_ndim2}
\end{align}

We can derive the units of force from Equation ({eq}`eq:second_law_ndim`). We know that the dimensions of acceleration are space$\times$time${}^{-2}$, and the usual units we use are ms${}^{-2}$. These ‘usual units' are called the ‘SI units', where SI stands for ‘Système international', which is French for ‘International System', and constitute the internationally-recognised default units for various physical quantities. The SI units of mass are kg. Therefore, by Equation ({eq}`eq:second_law_ndim`), the SI units for force must be kgms${}^{-2}$.

````{prf:definition}

The SI unit of force is called a **Newton** (after Sir Isaac Newton), and we write
N=kgms${}^{-2}$. The force on an object due to gravity is called the object's **weight**, ${\bf W}$.
````

Near the surface of the Earth, ${\bf W}=-mg{\bf k}$, where $m$ is the mass of the object, $g$ is the gravitational acceleration, and ${\bf k}$ is a unit vector pointing away from the centre of the Earth.

````{prf:example}

A particle of mass 2kg starting from rest is acted on by a single force of magnitude $F=4$N for 5s. The force of 4N then stops acting on the particle. A constant resistance of magnitude $R$N is then the only force acting on the particle. The constant resistance brings the particle to rest in a further 8s. Find the value of $R$.
````

**Solution.** Let's denote the first 5s of motion as Stage 1 and the next 8s as Stage 2. Since the force is constant in Stage 1, the acceleration is a constant, which we denote by $a_{1}$. Similarly, we denote the acceleration in Stage 2 by the constant $a_{2}$. Let $V$ be the speed of the particle after $5$s. {numref}`Figure %s <fig:force_example>` shows a graph of the particle's velocity over time.

```{figure} Images/mps125_force_example.png
---
width: 8cm
name: fig:force_example
---
Graph of velocity against time
```

Using Newton's Second Law (Equation {eq}`eq:second_law_ndim`) during Stage 1 gives

\begin{align}
&F = ma_{1}\nonumber \\
\implies \qquad  & a_{1} = \frac {F}{m} = \frac {4}{2} \frac {{\mbox {kgms${}^{-2}$}}}{{\mbox {kg}}}= 2 \, {\mbox {ms${}^{-2}$}}.
\end{align}

Since the motion is in a straight line with constant acceleration, we can use $v=u+at$ (Equation 211) with $u=0$ms${}^{-1}$, $v=V$ms${}^{-1}$, $a=2$ms${}^{-2}$, and $t=5$s. This gives

\begin{align}
V = \left( 0 + 2\times 5 \right) {\mbox {ms${}^{-2}$}} \times {\mbox {s}} = 10 \, {\mbox {ms${}^{-1}$.}}
\end{align}

For Stage 2, since the motion is still in a straight line with constant acceleration, we can use $v=u+at$ again, but this time with $v=0$ms${}^{-1}$, $u=10$ms${}^{-1}$, $a=a_{2}$ms${}^{-2}$, and $t=8$s, to give

\begin{align}
a_{2} = \frac {v-u}{t} = \frac {0-10}{8} \frac {{\mbox {ms${}^{-1}$}}}{{\mbox {s}}} = -\frac {5}{4}\,  {\mbox {ms${}^{-2}$.}}
\end{align}

Using Newton's Second Law for the second stage of the motion, we have

\begin{align}
-R \, {\mbox {N}} = 2\times \left( - \frac {5}{4} \right) {\mbox {kg}} \times {\mbox {ms${}^{-2}$}} = -2.5 \, {\mbox {N}},
\end{align}

noting that the LHS uses negative $R$, since the resistance is in the opposite direction to the force. Therefore $R=2.5$. $\square$

````{prf:example}

Willow and Jaden are moving a boulder. Willow is pushing the boulder at an angle of $\pi/4$ to the direction of motion using a force with a magnitude of 500 N, whilst Jaden is pushing at an angle of $\pi/6$ to the direction of motion using a force of magnitude $F$ N. The friction of the boulder on the ground offers a resistance of magnitude $R$ N in a direction opposite to the motion. The boulder is moving at a constant velocity. Find $F$ and $R$.

```{figure} Images/mps125_jaden_willow.png
---
width: 6cm
name: fig:jaden_willow
---
Forces on the boulder
```
````

**Solution.** We begin, as always, with a diagram, given in {numref}`Figure %s <fig:jaden_willow>`.
Denoting by ${\bf i}$ the horizontal vector in {numref}`Figure %s <fig:jaden_willow>` and ${\bf j}$ the vertical vector, we can write each of the three forces on the boulder in vector notation, as

\begin{align}
\label{eq:willow}
\mbox{Willow: }&-500\sin\left(\frac{\pi}{4}\right){\bf i}+500\cos\left(\frac{\pi}{4}\right){\bf j}=-250\sqrt{2}{\bf i}+250\sqrt{2}{\bf j}, \\
\label{eq:jaden}
\mbox{Jaden: }&F\sin\left(\frac{\pi}{6}\right){\bf i}+F\cos\left(\frac{\pi}{6}\right){\bf j}=\frac{F}{2}{\bf i}+\frac{\sqrt{3}F}{2}{\bf j}, \\
\label{eq:resistance}
\mbox{Resistance: }&-R{\bf j}.
\end{align}

Since the boulder is moving at a constant velocity, the forces in Equations ({eq}`eq:willow`-{eq}`eq:resistance`) must sum to zero, as visualised in {numref}`Figure %s <fig:jaden_willow2>`.

```{figure} Images/mps125_jaden_willow2.png
---
width: 3cm
name: fig:jaden_willow2
---
Resolving the forces
```

This means that

\begin{align}
\left(\begin{array}{c} 0 \\ 0\end{array}\right)&=-250\sqrt{2}{\bf i}+250\sqrt{2}{\bf j}+\frac{F}{2}{\bf i}+\frac{\sqrt{3}F}{2}{\bf j}-R{\bf j} \nonumber \\
&=\left(\begin{array}{c} -250\sqrt{2} \\ 250\sqrt{2}\end{array}\right)+\frac{F}{2}\left(\begin{array}{c} 1 \\ \sqrt{3}\end{array}\right) + \left(\begin{array}{c} 0 \\ -R\end{array}\right) \nonumber \\
&=\left(\begin{array}{c} -250\sqrt{2} + \frac{F}{2} \\ 250\sqrt{2}+ \frac{\sqrt{3}F}{2}-R\end{array}\right).
\label{eq:jaden_willow_resolving}
\end{align}

From the top line of Equation ({eq}`eq:jaden_willow_resolving`), we have

\begin{align}
&0=-250\sqrt{2}+\frac{F}{2} \nonumber \\
\implies & F=500\sqrt{2} \approx 707.
\end{align}

Then from the bottom line of Equation ({eq}`eq:jaden_willow_resolving`), we have

\begin{align}
&0=250\sqrt{2}+\frac{\sqrt{3}F}{2}-R \nonumber \\
\implies & R=250\sqrt{2}+\frac{\sqrt{3}F}{2}=250\sqrt{2}+250\sqrt{3}\sqrt{2} \approx 966.
\end{align}

Therefore, the resistance is approximately 966 N.
$\square$

---

(sec:force_ndim_ex)=
## {numref}`Lecture %s <lec:force_ndim>` Homework exercises

````{homework}
1. Sage, Jake, Milo, and Rhian are trying to move a statue. Each person has tied a rope to the statue and is pulling at a slightly different angle with a slightly different force. Sage is pulling the statue due North with a force of 450N, Jake is pulling at an angle ten degrees clockwise of North with a force of 500N, Milo is pulling at an angle ten degrees anti-clockwise of North with a force of 600N, and Rhian is pulling at an angle 20 degrees clockwise of North with a force of 550N. There is also a resistance to motion, ${\bf R}$, caused by friction. The statue is moving at constant velocity. Find the direction and magnitude of ${\bf R}$.

2. Absalom is pushing a car of mass $10^{3}$kg on a horizontal road with an acceleration of 0.2ms${}^{-2}$. When his sister Tamar comes to Absalom's aid, exerting the same force on the car as Absalom, the acceleration is 0.5ms${}^{-2}$. There is a constant resistance $R$ acting horizontally on the car. Calculate $R$.

3. A person of mass 70 kg is travelling in a lift. Find the force between the person and the floor of the lift when the lift is

   1. ascending with an acceleration of 1.5ms${}^{-2}$,

   2. descending with an acceleration of 0.5ms${}^{-2}$.

   You may use $g=9.8$ms${}^{-2}$ as the gravitational acceleration.
````
