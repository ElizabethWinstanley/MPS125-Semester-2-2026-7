(lec:mom_impulse_collisions)=
# Momentum, impulse, and collisions

In the last few lectures, we have mainly focused on modelling the effect of forces on a single moving object. However, the physical world is full of many moving objects that collide with one another, affecting each others' motion. To answer questions about colliding objects, we need mathematical models of collisions and their effects on motion. In this lecture, we will start building such models. First, though, we need some definitions.

````{prf:definition}

The **momentum** of an object of mass $m$ moving with velocity ${\bf v}$ is $m{\bf v}$. If a force ${\bf F}(t)$ acts on an object of mass $m$ and velocity ${\bf v}(t)$ then the **impulse** of this force between time $t=t_1$ and $t=t_2$ is the difference in momentum, ${\bf I}=m{\bf v}(t_2)-m{\bf v}(t_1)$.
````

Impulse can also be understood as the integral of force. Suppose an object of mass $m$ is subject to a force ${\bf F}(t)$. Denoting the velocity of the object by ${\bf v}(t)$, and its acceleration by ${\bf a}(t)$ we have

\begin{align}
\int_{t_1}^{t_2}{\bf F}(t) \, {\rm d}t&=\int_{t_1}^{t_2}m{\bf a}(t) \, {\rm d}t \nonumber \\
&=\int_{t_1}^{t_2}m\dot{\bf v}(t) \,{\rm d}t \nonumber \\
&=m{\bf v}(t_2)-m{\bf v}(t_1) \nonumber \\
&={\bf I}.
\label{eq:impulse_as_force}
\end{align}

Here, the first equality in Equation ({eq}`eq:impulse_as_force`) is the second law of motion (Equation {eq}`eq:second_law_ndim`), the second uses ${\bf a}(t)=\dot{\bf v}(t)$ (Equation 180 from Semester 1), and the third is the Fundamental Theorem of Calculus that you learned in your Core module. A consequence of Equation ({eq}`eq:impulse_as_force`) is that the average force between $t_1$ and $t_2$ is ${\bf I}/(t_2-t_1)$.

````{prf:example}

A football of mass 0.3kg is headed. Its speed is 20ms${}^{-1}$ as it comes into contact with the player, and 15ms${}^{-1}$ in the opposite direction immediately after contact. The ball is in contact with the player's head for 0.05s. What is the magnitude of the average force on the player's head?
````

**Solution.** {numref}`Figure %s <fig:heading_footballs>` gives a diagram of the situation.

```{figure} Images/mps125_heading_footballs.png
---
width: 6cm
name: fig:heading_footballs
---
A football being headed. The left-hand side shows the situation before the header and the right-hand side is after the header.
```

Let's assume that the ball leaves the player's head in the direction ${\bf i}$. Then the initial momentum of the ball (in kgms${}^{-1}$) is $m{\bf v}_1=0.3 \times (-20 {\bf i}) = - 6{\bf i}$. The final momentum is $m{\bf v}_2=0.3 \times 15 {\bf i} = 4.5 {\bf i}$. Therefore the impulse is ${\bf I}=m{\bf v}_2-m{\bf v}_1=\left[ 4.5 - \left( -6 \right) \right] {\bf i}= 10.5 {\bf i}$. Since the ball is in contact with the player's head for 0.05s, the average force on the ball (in Newtons) is

\begin{align}
{\bf F} = \frac{\bf I}{0.05}{\bf i}=\frac{10.5}{0.05}{\bf i}=210{\bf i}.
\end{align}

By the third law of motion, the average force on the player's head is equal and opposite to that on the ball. Therefore average the force on the player's head is $-210{\bf i}$ N, which has a magnitude of $210$ N. $\square$

In the previous example, the ball and the head remained distinct objects. However, sometimes when objects collide, they coalesce or break apart. Even when these things happen, though, one thing remains the same throughout the collision: the total momentum of the objects.

````{prf:definition}

Suppose we have two moving objects, whose masses are $m_1$ and $m_2$ and velocities are ${\bf v}_1(t)$ and ${\bf v}_2(t)$ respectively. Then the **total momentum** of the objects is $m_1{\bf v}_1(t)+ m_2{\bf v}_2(t)$.
The **principle of conservation of momentum** says that the total momentum after a collision is equal to the total momentum before a collision.
````

It is possible to derive the principle of conservation of momentum from the laws of motion. We start by differentiating the total momentum and using the second law of motion:

\begin{align}
\frac{\rm d}{{\rm d}t}[m_1{\bf v}_1(t)+ m_2{\bf v}_2(t)]&=m_1\dot{\bf v}_1(t)+ m_2\dot{\bf v}_2(t) \nonumber \\
&={\bf F}_1(t)+{\bf F_2}(t),
\end{align}

where ${\bf F}_1(t)$ is the force of object 2 on object 1 and ${\bf F}_2(t)$ is the force of object 1 on object 2 during the collision. Now, the third law of motion says that ${\bf F}_2(t)=-{\bf F}_1(t)$. Hence

\begin{align}
&\frac{\rm d}{{\rm d}t}[m_1{\bf v}_1(t)+ m_2{\bf v}_2(t)]={\bf 0} \nonumber \\
\implies  \qquad & m_1{\bf v}_1(t)+ m_2{\bf v}_2(t)=\mbox{ a constant vector},
\end{align}

which is the principle of conservation of momentum.

````{prf:example}

Particles $A$ and $B$ are moving in the same straight line when they collide. The mass of $A$ is four times that of $B$. The speeds of $A$ and $B$ just before collision are 60 ms${}^{-1}$ and 40 ms${}^{-1}$ respectively. After collision they form a single particle. Find the two possible speeds of this particle.
````

**Solution.** Let the mass of particle $B$ be $M$ kg. Then the mass of particle $A$ is $4M$ kg and the mass of the combined particle, after collision, is $5M$ kg. Before the collision, particles $A$ and $B$ are either moving in the same direction or in opposite directions. We deal with these two cases in turn.

*Same direction.* Let the speed of the combined particle be $V$ms${}^{-1}$. {numref}`Figure %s <fig:collision>` gives a sketch of this situation.

```{figure} Images/mps125_collision.png
---
width: 10cm
name: fig:collision
---
Collision and coalescence of two particles moving in the same direction.
```

By conservation of momentum, working in kgms${}^{-1}$,

\begin{align}
&\mbox{Total momentum before collision}=\mbox{Total momentum after collision} \nonumber \\
\implies  \qquad &4M \times 60 + M \times 40 = 5M \times V \nonumber \\
\implies \qquad &240M + 40M = 5MV \nonumber \\
\implies \qquad &280 M = 5MV \nonumber \\
\implies  \qquad &V = \frac {280}{5} = 56,
\end{align}

so the speed of the combined particle is 56 ms${}^{-1}$.

*Opposite direction.* Let the speed of the combined particle be $W$ms${}^{-1}$. {numref}`Figure %s <fig:collision2>` gives a sketch of this situation.

```{figure} Images/mps125_collision2.png
---
width: 10cm
name: fig:collision2
---
Collision and coalescence of two particles moving in opposite directions.
```

By conservation of momentum, working in kgms${}^{-1}$,

\begin{align}
&\mbox{Total momentum before collision}=\mbox{Total momentum after collision} \nonumber \\
\implies \qquad &4M \times 60 - M \times 40 = 5M \times W \nonumber \\
\implies \qquad &240M - 40M = 5MW \nonumber \\
\implies \qquad &200 M = 5MW \nonumber \\
\implies \qquad &W = \frac {200}{5} = 40,
\end{align}

so the speed of the combined particle is 40 ms${}^{-1}$.$\square$

---

(sec:mom_impulse_collisions_ex)=
## {numref}`Lecture %s <lec:mom_impulse_collisions>` Homework exercises

````{homework}
1. A ball of mass 0.1 kg hits a wall in a direction perpendicular to the wall at a speed of 12 ms${}^{-1}$. It is in contact with the wall for 0.1 s after which it leaves the wall in the opposite direction at a speed of 10ms${}^{-1}$. What is the average force of the ball on the wall?

2. A ball of mass 0.1 kg hits a wall at an angle of $\pi/3$ to the wall in an upwards direction at a speed of 12 ms${}^{-1}$. It is in contact with the wall for 0.1s after which it leaves the wall at an angle of $\pi/4$ upwards at a speed of 10 ms${}^{-1}$. What is the average force of the ball on the wall?

3. A girl of mass 30 kg runs towards her grandad at a speed of 2 ms${}^{-1}$ and jumps into his arms, hitting him in the horizontal direction and causing him to step backwards at a speed of $a$ ms${}^{-1}$ whilst holding the girl. The grandad weighs 80 kg. What is the value of $a$?

4. A boy throws a tennis ball of mass 0.1 kg for a 20 kg dog to catch. The dog jumps and catches the ball in its mouth. Just prior to catching the ball, the dog is moving with velocity $5{\bf i}$ ms${}^{-1}$ and the tennis ball is moving with velocity $\left( {\bf j}-5{\bf i}\right)$ ms${}^{-1}$. What is the velocity of the dog with the ball in its mouth just after the dog catches the ball?

5. At time $t$, a particle of mass $m$ has position vector ${\bf {r}}$, where

   \begin{align*}
   {\bf r} = b \cos \left( wt \right) \, {\bf i} + b \sin \left( wt \right) \, {\bf j} +
   \frac {3bw^{2}t^{2}}{2\pi } {\bf k},
   \end{align*}

   and $b$ and $w$ are constants.
   Show that the velocity of the particle when $wt=\pi /6$ is

   \begin{align*}
   \frac {1}{2} bw \left( -{\bf i} + {\sqrt {3}}{\bf j}
   +{\bf k} \right).
   \end{align*}

   When $wt=\pi /6$, the particle collides and coalesces with a
   particle of mass $3m$ whose velocity immediately before the
   collision is

   \begin{align*}
   \frac {1}{6} bw \left( -3{\bf i} - {\sqrt {3}} {\bf j}
   \right).
   \end{align*}

   Find the velocity of the combined particle immediately after
   collision.

6. A bullet of mass 0.03 kg is fired from a gun with a horizontal velocity
   of 400 ms${}^{-1}$. Find the momentum of the bullet after it is fired.
   Explain carefully why the momentum
   of the gun is equal and opposite to that of the bullet,
   immediately after the bullet is fired. The gun is then brought to rest in 1.2 s by a horizontal force which rises uniformly from zero to $B$ N and then falls uniformly to zero. Find the value of $B$.

7. A footballer kicks a ball of mass $0.4$ kg.
   Before the impact between the ball and
   the footballer's boot, the ball is travelling in a straight line
   at a speed of $3$ ms$^{-1}$. After impact, the ball is travelling in
   the opposite direction at $5$ ms$^{-1}$. During the impact, the
   ball and boot are in contact for $0.02$ s. Calculate the magnitude of
   the impulse experienced by the ball, and the magnitude of the average
   force on the ball during the impact.
````
