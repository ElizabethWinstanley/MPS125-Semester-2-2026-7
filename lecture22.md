(lec:third_law)=
# Resolving forces: the third law of motion

We have talked a lot about Newton's second law of motion, relating acceleration to force. Today, we will look at the third law of motion, which is of great importance when modelling forces between objects.

````{prf:definition}

When a body $A$ exerts a force ${\bf F}$ on a body $B$, the body $B$ exerts an ‘equal and opposite' force $-{\bf F}$ on $A$. This is called **Newton's third law** of motion, or just ‘the third law of motion'.
````

Since there is a second and a third law, you may be wondering whether there is a first law. Indeed there is, and it says that if an object is moving at a constant speed in a straight line (including a speed of 0) then it will carry on moving at this speed unless acted on by a force. This seems perhaps so obvious to us that we take it for granted, and indeed it has been assumed implicitly in several places these notes. However, prior to Newton's day, there were all sorts of theories as to what mechanisms cause objects to carry on moving once propelled. Newton's idea was to flip this question on its head and say, in effect, ‘Why shouldn't objects carry on moving once propelled? It's in their nature to do this unless disturbed by an external force.'

Anyway, back to the third law. {numref}`Figure %s <fig:block_on_table>` shows a block of mass $M$ at rest on a table.

```{figure} Images/mps125_contact_force.png
---
width: 8cm
name: fig:block_on_table
---
The application of the third law to a stationary block on a table.
```

Its weight ${\bf W}=m{\bf g}$ acts vertically downwards. Since the block has zero acceleration, the total force on the block is zero (by the second law of motion), so there must be another force to balance out ${\bf W}$. Let's call this force ${\bf N}$. Then, using ${\bf 0}$ to denote the zero vector,

\begin{align}
&{\bf N}+ {\bf W} = {\bf 0} \nonumber \\
\implies \qquad & {\bf N} = - {\bf W} = -m{\bf g}
\end{align}

This means that ${\bf N}$ is perpendicular to the table and has magnitude $mg$ (where $g=|{\bf g}|$).

````{prf:definition}

The force ${\bf N}$ is called the **normal contact force** or **normal reaction**.
````

Since the table exerts a force ${\bf N}=-{\bf W}$ on the block, the third law says that the block exerts a force $-{\bf N}={\bf W}$ on the table. In general, even if the surface is not horizontal, there will be a normal contact force ${\bf N}$ perpendicular to the surface. We see this in the following example.

````{prf:example}

A particle is sliding down a smooth plane inclined at an angle $\alpha$ to the horizontal. Find the components of the weight ${\bf W}$ parallel and perpendicular to the plane. Show that $| {\bf N} | = | {\bf W} | \cos(\alpha)$, where ${\bf N}$ is the normal reaction.
````

**Solution.** We start, as usual, with a force diagram ({numref}`Figure %s <fig:block_on_inclined_plane>`).

```{figure} Images/mps125_block_on_inclined_plane.png
---
width: 3.5cm
name: fig:block_on_inclined_plane
---
A particle on a smooth inclined plane.
```

In the previous lecture, we defined the components of a force along the vectors ${\bf i}$, ${\bf j}$, and ${\bf k}$. Similarly, we can define components along any set of mutually-perpendicular vectors, for example parallel and perpendicular to the plane.

```{figure} Images/mps125_inclined_particle_resolve.png
---
width: 7cm
name: fig:inclined_particle_resolve
---
Finding components parallel and perpendicular to a plane.
```

{numref}`Figure %s <fig:inclined_particle_resolve>` shows how to do this in our example. First we draw the vector ${\bf W}$. To find components parallel and perpendicular to the plane, we need to make ${\bf W}$ the hypotenuse of a triangle where the other sides are parallel and perpendicular to the plane. This triangle is given by the solid lines in {numref}`Figure %s <fig:inclined_particle_resolve>`. We can see from the dashed lines that the angle at the bottom of this triangle is $\alpha$. It follows that the component of ${\bf W}$ parallel to the plane is $|{\bf W}|\sin(\alpha)$ and the component perpendicular to the plane is $|{\bf W}|\cos(\alpha)$.

```{figure} Images/mps125_inclined_particle_forces.png
---
width: 7cm
name: fig:inclined_particle_forces
---
Forces resolved perpendicular and parallel to the plane.
```

Since the particle is moving parallel to the plane, there is no net force perpendicular to the plane. Therefore we can use {numref}`Figure %s <fig:inclined_particle_forces>` to find $|{\bf N}| = |{\bf W}| \cos(\alpha)$. $\square$

The previous example assumes that there is no friction between the plane and the particle. However, we can incorporate this friction, and this is shown in {numref}`Figure %s <fig:block_on_inclined_plane_fric>`.

```{figure} Images/mps125_block_on_inclined_plane_fric.png
---
width: 5cm
name: fig:block_on_inclined_plane_fric
---
A block on an inclined plane with friction.
```

Here, the component of the force parallel to the plane is $|{\bf W}| \sin(\alpha)-|{\bf F}|$ (rather than just $|{\bf W}|\sin(\alpha)$ as in the smooth case from {numref}`Figure %s <fig:inclined_particle_forces>`).

Now let's think about what will happen as we increase $\alpha$, starting from $\alpha=0$. You can try this yourself by placing an object, such as a block, on a tray or plank of wood. You will see that, if $\alpha$ is small, the block will stay still. But at some point, $\alpha$ is large enough so that the block starts to slide down the plane. Before this point, the magnitude of ${\bf F}$ increases with $\alpha$ to ensure that $|{\bf W}| \sin(\alpha)-|{\bf F}|=0$. After this point, ${\bf F}$ is constant and so $|{\bf W}| \sin(\alpha)-|{\bf F}|>0$. We denote this constant value of ${\bf F}$ by ${\bf F}_{\rm max}$. Experimental evidence has shown that $|{\bf F}_{\rm max}|$ is proportional to $|{\bf N}|$.

````{prf:definition}

Let $\mu$ be defined so that $|{\bf F}_{\rm max}|=\mu |{\bf N}|$. Then $\mu$ is called the **coefficient of static friction**.
````

---

(sec:third_law_ex)=
## {numref}`Lecture %s <lec:third_law>` Homework exercises

````{homework}
1. Draw diagrams to show the forces acting on a particle in each of the following situations:

   1. Sliding down a smooth plane inclined at an angle of $\frac {\pi }{6}$ to the horizontal.

   2. Sliding down a rough plane inclined at an angle of $\frac {\pi }{6}$ to the horizontal.

   3. Pulled across a rough horizontal plane by a string at an angle of $\frac {\pi }{6}$ to the horizontal.

   4. Held at rest on a smooth plane inclined at an angle of $\frac {\pi }{6}$ to the horizontal by a string parallel to the plane.

   5. Pulled up a rough plane inclined at an angle of $\frac {\pi }{6}$ to the horizontal by a string parallel to the plane.

2. A block is being pulled up a smooth plane inclined at an angle $\alpha$ to the horizontal, by a string which makes an acute angle $\beta$ with the plane. Draw a diagram of the forces acting on the particle. Find the components of the weight of the particle ${\bf W}$, the normal reaction ${\bf N}$ and the tension in the string ${\bf T}$ in the following directions:

   1. vertically upwards,

   2. up the plane,

   3. in the direction of a downward perpendicular to the plane.

3. A particle of mass $m$ is placed on a rough plane inclined at an angle $\pi/3$ anticlockwise to the horizontal. The coefficient of friction between the particle and the plane is $\mu = \sqrt{3}/4$. A horizontal force $P$ acts on the particle pulling it to the right.

   1. Show that the particle does not move up the slope provided $P \le 5\sqrt{3}mg$.

   2. Determine the least value of $P$ for which the particle does not move down the slope.
````
