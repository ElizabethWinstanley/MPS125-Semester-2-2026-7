(lec:work_energy)=
# Work and energy

Imagine you are pushing a broken-down car, perhaps with some friends unless you are very strong. The longer you push the car for, the more tired you get. After a long push you might say ‘this is hard work!' Moreover, if the car is heavier, so requires a larger force to move it, it feels like even harder work. Also, the longer you have to push it for, the harder the work. These informal ideas can be formalised mathematically in a concept called, unsurprisingly, ‘work'.

We also often informally talk about how much ‘energy' is required to do work: ‘I feel completely out of energy having pushed that car!' Like ‘work' the concept of ‘energy' can be formalised mathematically. We will see how via the example below.

````{prf:example}
:label: ex:pushed_car

A car of mass $m$ is pushed along a straight level road by a constant force of magnitude $P$. In addition, a constant resistance of magnitude $F$ is acting. The car moves between the points $A$ and $B$ a distance $s$ apart along the road. If the speed of the car at $A$ is $u$ and the speed of the car at $B$ is $v$, show that

\begin{align}
\frac {1}{2} mv^{2} - \frac {1}{2} mu^{2} = ( P - F)s.
\label{eq:pushed_car}
\end{align}
````

**Solution.** {numref}`Figure %s <fig:mps125_pushing_car>` gives a diagram of the situation.

```{figure} Images/mps125_pushing_car.png
---
width: 10cm
name: fig:mps125_pushing_car
---
A car being pushed with force $P$ resisted by friction force $F$.
```

By the second law of motion (Equation 258), $P - F = ma$,
where $a$ is the acceleration. Since $a$ is constant, we can use the following result for constant acceleration motion in a straight line (Equation 219)

\begin{align}
v^{2}=u^{2} + 2as.
\end{align}

Multiplying both sides by $m/2$,

\begin{align}
\frac {1}{2} mv^{2} = \frac {1}{2} mu^{2} + mas = \frac {1}{2} mu^{2} + \left( P - F \right)s,
\end{align}

which rearranges to give

\begin{align}
\frac {1}{2} mv^{2} - \frac {1}{2} mu^{2} = \left( P-F \right) s.
\end{align}

Here, $mv^{2}/2$ is the kinetic energy at $B$, whilst $mu^{2}/2$ is the kinetic energy at $A$. On the right-hand side, $Ps$ is the work done by the people pushing the car. $\square$

````{prf:definition}

The **kinetic energy** of a particle of mass $m$ moving with speed $v$ is

\begin{align}
E=\frac {1}{2} mv^{2}.
\label{eq:kinetic_energy}
\end{align}

The **work done** by a non-constant force $F(x)$ in moving from $x=a$ to $x=b$ is

\begin{align}
W=\int_{a}^{b} F(x) \, {\rm d}x.
\end{align}

Notice that if $F(x)=F$ is constant and $s=b-a$ then $W=\int_{a}^{b} F(x) \, {\rm d}x=F(b-a)=Fs$, as in {prf:ref}`ex:pushed_car`.
Kinetic energy and work are both measured in **Joules**, J=Nm, where N is a Newton and m is a metre.
````

```{figure} Images/mps125_work_nd.png
---
width: 6cm
name: fig:work_nd
---
Work in arbitrary dimensions.
```

In the case where the force is constant, we can extend the definition of work to arbitrary dimensions. In this case the work done is in the direction of motion, which need not be in the direction of the force itself. For example, in {numref}`Figure %s <fig:work_nd>` we have a force, ${\bf F}$, acting horizontally, but the object may be moving in a different direction, ${\bf s}$, at an angle $\theta$ to ${\bf F}$. Here,

\begin{align}
\begin{array}{c}
{\mbox {Work done by ${\bf F}$}}
\end{array}
& =
\left| {\bf F} \right| \times\mbox{distance moved in the direction of ${\bf {F}}$}
\nonumber \\ & =
|{\bf F}|\times|{\bf s}|\cos(\theta)
\nonumber \\ & =  {\bf F}\cdot{\bf s}.
\end{align}

````{prf:definition}

The **work done** by a constant force ${\bf F}$ moving an object along a vector ${\bf s}$ is $W={\bf F}\cdot{\bf s}$. We can also define kinetic energy in arbitrary dimensions. If a particle of mass $m$ is moving with velocity ${\bf v}$ then its **kinetic energy** is

\begin{align}
\frac {1}{2} m {\bf v}\cdot{\bf v} = \frac {1}{2} m\left| {\bf v} \right| ^{2}.
\end{align}
````

In {prf:ref}`ex:pushed_car`, we saw that the change in kinetic energy is equal to the work done (Equation {eq}`eq:pushed_car`). This is actually a general result.

````{prf:proposition}
:label: prop:work_energy

Suppose an object of mass $m$ is moved along the vector ${\bf s}$ between time $t=t_1$ and $t=t_2$ by a constant force ${\bf F}$ at a velocity ${\bf v}(t)$. Then the change in kinetic energy is equal to the work done in the direction of motion, i.e.

\begin{align}
\frac {1}{2} mv_{2}^{2} - \frac {1}{2} mv_{1}^{2} =  {\bf {F.s}},
\end{align}

where $v_1=v(t_1)$, $v_2=v(t_2)$ and ${\bf {s}}={\bf r}(t_{2}) - {\bf r}(t_{1})$ is the displacement of the object.
````

**Proof.** [This is a bit technical, and uses product rule for vectors, which may be new, so do not worry if it is hard to understand. I just put it here for completeness and for the keen.] By the second law of motion (Equation {eq}`eq:second_law_ndim`), ${\bf F} = m\dot{\bf {v}}$. Therefore

\begin{align}
\frac {\rm d}{{\rm d}t} \left[ \frac {1}{2} mv^{2} \right] & =
\frac {\rm d}{{\rm d}t} \left[ \frac {1}{2} m{\bf v}.{\bf v} \right]
= \frac {1}{2} m \frac {{\rm d}{\bf {v}}}{{\rm d}t} \cdot{\bf v} + \frac {1}{2}m {\bf v}\cdot \frac {{\rm d}{\bf v}}{{\rm d}t}
= m\frac {{\rm d}{\bf v}}{dt} \cdot{\bf v}
\nonumber \\
& =
{\bf F}\cdot{\bf v} = {\bf F}\cdot \frac {{\rm d}{\bf r}}{{\rm d}t}
= \frac {\rm d}{{\rm d}t} \left[ {\bf F}.{\bf r} \right] .
\end{align}

If the particle has speed $v_{1}$ at a point $P$ and speed $v_{2}$ at a point $Q$, then the above equation integrates to

\begin{align}
\left[ \frac {1}{2} mv^{2} \right]_{t_1}^{t_2} = \left[ {\bf F}.{\bf r} \right]_{t_1}^{t_2},
\end{align}

so

\begin{align}
\frac {1}{2} mv_{2}^{2} - \frac {1}{2} mv_{1}^{2} = {\bf F}\cdot{\bf r}(t_1)-{\bf F}\cdot{\bf r}(t_2)={\bf F}\cdot[{\bf r}(t_1)-{\bf r}(t_2)]= {\bf F}\cdot{\bf s},
\label{eq:workenergy}
\end{align}

where ${\bf s}= {\bf r}(t_2)-{\bf r}(t_1)$ is the displacement of the particle. $\square$

````{prf:definition}

Equation ({eq}`eq:workenergy`) is known as the **work-energy equation**.
````

Many problems involve gravity. The gravitational force will do work whenever an object changes its height.
This leads to the counterpart of kinetic energy, namely gravitational potential energy.

````{prf:example}
:label: ex:sledge

A sledge and rider are sliding down an icy slope. Treat the sledge and rider as a single particle of mass $m$. Ignore air resistance and friction. The sledge and rider start at the point $A$ on the slope, where they have speed $v_{A}$. At the point $B$ at the bottom of the slope, they have speed $v_{B}$.
Show that

\begin{align}
\frac {1}{2} mv_{B}^{2} - \frac {1}{2} mv_{A}^{2} = mgh,
\end{align}

where $h$ is the vertical height of $A$ above $B$.
````

**Solution.** {numref}`Figure %s <fig:sledge>` shows a diagram of the situation.

```{figure} Images/mps125_sledge.png
---
width: 6cm
name: fig:sledge
---
A sledge sliding down a slope.
```

The forces acting on $P$ are the weight, $mg$, acting vertically downwards and the normal contact force, $N$, acting perpendicular to the slope. Since $N$ is perpendicular to the path of $P$, the force $N$ does no work. Thus, as $P$ moves from $A$ to $B$,

\begin{align}
{\mbox {Work done by weight}} = mg \times {\mbox { distance moved in direction of weight}} = mgh.
\end{align}

By {prf:ref}`prop:work_energy`,

\begin{align}
{\mbox {Work done by weight}} = {\mbox { Change in kinetic energy of $P$}},
\end{align}

which gives

\begin{align}
mgh = \frac {1}{2} mv_{B}^{2} - \frac {1}{2} mv_{A}^{2}.
\end{align}

````{prf:definition}

If an object of mass $m$ is at a height $h$ above ground then its **gravitational potential energy** is $mgh$. Gravitational potential energy is measured in **Joules**, J=Nm, where N is a Newton and m is a metre.
````

The previous example establishes the following fact.

````{prf:proposition}

For an object of mass $m$ at height $h(t)$ moving at speed $v(t)$ with constant acceleration $g$ due to gravity, the sum of its gravitational potential energy and its kinetic energy is constant, i.e.

\begin{align}
mgh(t)+\frac{1}{2}mv^2(t)=\mbox{constant}.
\label{eq:cons_mech_energy}
\end{align}

This is called the **conservation of mechanical energy**. $\square$
````

---

(sec:work_energy)=
## {numref}`Lecture %s <lec:work_energy>` Homework exercises

````{homework}
1. Calculate the work done by a force ${\bf F} = 3{\bf i}$ N which moves its point of application from
   the point $A$ with co-ordinates $6{\bf i}$ m to the point $B$ with co-ordinates $6{\bf j}$ m.

2. A car of mass 1300 kg is travelling along a straight level road at 10 ms${}^{-1}$ when the traffic
   lights change from green to amber.
   The driver applies the brakes 23 m from the lights and just manages to stop on the line.
   There is a resistance to motion of 100 N additional to the braking force.
   Calculate the braking force, assuming it is constant.

3. The tension in an spring is given by $T(x) = kx$ where $k$ is the stiffness of the spring and $x$ is the extension of the spring. Find the work done by the spring if its extension increases from zero to $X$.

4. A rocket is projected vertically upwards from the surface of the Earth to a distance $x$ above the surface of the Earth. Let the mass of the Earth be $M$, the radius of the Earth be $R$ and the mass of the rocket be $\mu$. Assuming that the gravitational force on the spaceship is given by Newton's Law of Gravitation, calculate the work done by the gravitational force.
   If the initial speed of the rocket is $u$, show that the speed $v$ of the rocket when it is at the height $x$ above the Earth's surface is given by

   \begin{align*}
   v^{2} = u^{2} - \frac{2GMx}{R(R+x)}.
   \end{align*}

   Deduce that the maximum height of the rocket above the surface of the Earth is

   \begin{align*}
   x = \frac{u^{2}R^{2}}{2GM-u^{2}R}.
   \end{align*}
````
