(lec:power)=
# Resistance and power

## Work done by resistance

In the previous lecture we met the idea of conservation of mechanical energy, Equation ({eq}`eq:cons_mech_energy`). This only holds if the only force doing the work is gravity. If there is an additional constant force $R$, for example a resistance due to friction, then the change in total energy between time $t=t_1$ and $t=t_2$ is equal to the work done by $R$, i.e.

\begin{align}
mgh_2+\frac{1}{2}mv_2^2-(mgh_1+\frac{1}{2}mv_1^2)=R(h_2-h_1),
\label{eq:work_energy}
\end{align}

where $v_1=v(t_1)$, $v_2=v(t_2)$, $h_1=h(t_1)$, and $h_2=h(t_2)$.

````{prf:example}

A student of mass 80 kg skis down a slope of length 100 m which makes an angle of $\tfrac {\pi }{6}$ radians with the horizontal. The student experiences a constant resistance of 50&nbsp;N. If the student's speed at the top of the slope is 5 ms${}^{-1}$, find their speed at the bottom of the slope.
````

**Solution.** {numref}`Figure %s <fig:skier>` gives a diagram of the situation.

```{figure} Images/mps125_skier.png
---
width: 8cm
name: fig:skier
---
A sledge sliding down a slope.
```

The forces acting on the student are weight $mg$ acting vertically downwards, the normal contact force $N$ perpendicular to the plane, and the resistance of $50$ N parallel to the plane. The normal contact force $N$ does no work because it is perpendicular to the path of the student.
The vertical height through which the student moves is

\begin{align}
h= 100 \sin \left( \frac {\pi }{6} \right) {\mbox { m}} = 50 {\mbox { m}}.
\end{align}

At the top of the slope, the kinetic energy is

\begin{align}
K_1 =  \frac {1}{2} mv^{2} = \frac {1}{2} \times 80 \times 5^{2} {\mbox { J}} = 1000 {\mbox { J}},
\end{align}

whilst the gravitational potential energy is

\begin{align}
G_1 & =  mgh = 80 \times 9.8 \times 50 {\mbox { J}} = 39200 {\mbox { J}}.
\end{align}

At the bottom of the slope, let the student's speed be $v$ ms${}^{-1}$, so that the kinetic energy and gravitational potential energy are, respectively,

\begin{align}
K_2 & =  \frac {1}{2} \times 80 \times v^{2} {\mbox { J}} = 40v^{2} {\mbox { J}},
\nonumber
\\
G_2 & =  0 {\mbox { J}}.
\end{align}

Since the resistance is constant

\begin{align}
\begin{array}{c}
{\mbox {Work done by skier}} \\
{\mbox {against resistance}}
\end{array}
& =
\begin{array}{c}
{\mbox {constant}}
\\ {\mbox {resistance}}
\end{array}
\times
\begin{array}{c}
{\mbox {distance travelled in direction}}
\\ {\mbox {opposite that of resistance}}
\end{array}
\nonumber \\
& =
50 \times 100 {\mbox { J}} = 5000 {\mbox { J}}.
\end{align}

By Equation ({eq}`eq:work_energy`), we have

\begin{align}
K_1+G_1=K_2+G_2	+ {\mbox {work done against resistance}}.
\end{align}

Hence, working in Joules,

\begin{align}
&1000 + 39200 = 40v^{2} + 0 + 5000 \nonumber \\
\implies \qquad & v^{2} = \frac {35200}{40} = 880.
\end{align}

Therefore, the speed at the bottom of the slope is $29.7$ ms${}^{-1}$ to three significant figures. $\square$

## Power

Imagine an engine that is able to do a lot of work in a short time, for example by pulling a train over a fixed distance faster than other trains. That would be a powerful train, right? Or imagine a ‘strongman' who can push a truck faster over a 50m track faster than anyone else. That's a powerful person! In both of these examples, the notion of power relates to the ability to do lots of work in a short time.

````{prf:definition}

The rate of change of work over time is called **power**, $P=\dot{W}$.
Power is measured in **Watts**, W=Js${}^{-1}$, where J are Joules.
````

Now, suppose the work done is the result of a force ${\bf F}(t)$ acting in a direction ${\bf s}(t)$ on an object. Over a sufficiently small interval of time, from $t$ to $\delta t$, the force is approximately constant, so the work done over the time $\delta t$ is ${\bf F}(t)\cdot[{\bf s}(t+\delta t)-{\bf s}(t)]$. Thus the rate of change of work is approximately

\begin{align}
\frac{W(t+\delta t)-W(t)}{\delta t}\approx\frac{{\bf F}(t)\cdot[{\bf s}(t+\delta t)-{\bf s}(t)]}{\delta t}.
\end{align}

In the limit as $\delta t \rightarrow 0$, this approximation becomes exact, so that

\begin{align}
\dot{W}=\frac{{\rm d}W}{{\rm d}t}={\bf F}\cdot\frac{{\rm d}s}{{\rm d}t}={\bf F}\cdot{\bf v},
\end{align}

where ${\bf v}$ is the velocity of the object. By the definition of power as $P=\dot{W}$, this means that

\begin{align}
P={\bf F}\cdot{\bf v}.
\label{eq:pow_vel}
\end{align}

````{prf:example}

A train of mass $M$ is travelling along a straight level track. Its engine generates constant power $MP$. The train is subjected to a resistance $Mkv^{2}$, where $v$ is its speed and $k$ is a constant. Find the greatest possible speed of the train if it starts from rest. Show that the train reaches one half of its maximum speed after travelling a distance

\begin{align}
\frac {1}{3k} \ln \left( \frac {8}{7} \right) .
\end{align}
````

**Solution.** {numref}`Figure %s <fig:train>` gives a diagram of the situation.

```{figure} Images/mps125_train.png
---
width: 12cm
name: fig:train
---
A train.
```

In the direction of motion, the forces acting on the train are the resistance $Mkv^{2}$ (opposing the motion) and the engine's thrust force, $T$. By Equation ({eq}`eq:pow_vel`), the power generated by the engine is equal to the force times the velocity, i.e. $MP=Tv$. Therefore

\begin{align}
T = \frac {MP}{v}.
\end{align}

When the train is at its maximum speed, its acceleration is zero, and thus the engine thrust is equal to the resistance:

\begin{align}
& T=Mkv^{2}
\qquad 	\implies \qquad   \frac{MP}{v} = Mkv^{2}
\qquad \implies \qquad \frac{P}{k} = v^{3} .
\end{align}

Thus the maximum speed is $V=(P/k)^{1/3}$.

To obtain an equation for velocity, we use the second law of motion (Equation 258):

\begin{align}
&F=Ma \nonumber \\
\implies \qquad &T - Mkv^{2} = Ma,\nonumber \\
\implies \qquad &\frac {MP}{v} - Mkv^{2} = M\frac{{\rm d}v}{{\rm d}t},\nonumber
\\
\implies \qquad &\frac {P}{v} - kv^{2} = \frac{{\rm d}v}{{\rm d}t}.
\label{eq:train1}
\end{align}

By the chain rule,

\begin{align}
\frac{{\rm d}v}{{\rm d}t} = \frac {{\rm d}v}{{\rm d}x}\frac {{\rm d}x}{{\rm d}t}= v\frac {{\rm d}v}{{\rm d}x} ,
\label{eq:train2}
\end{align}

where $x$ is the distance travelled. Equations ({eq}`eq:train1`) and ({eq}`eq:train2`) give

\begin{align}
&v\frac {{\rm d}v}{{\rm d}x} = \frac {P}{v} - kv^{2} = \frac {P-kv^{3}}{v}, \nonumber \\
\implies \qquad & 1 = \frac {v^{2}}{P-kv^{3}} \, \frac {{\rm d}v}{{\rm d}x}.
\end{align}

This is a separable first order ODE (Equation 65 from Semester 1) so can be solved by integrating.
We start the integration at distance $x=0$, when the train starts from rest, so $v=0$.
We are interested the distance travelled when the speed $v=V/2$ is one half of the maximum speed $V$ (found above).
We therefore end the integration when $v=V/2$, and set $x=X$, which is the distance we wish to find, giving:

\begin{align}
&\int _{0}^{X} {\rm d}x = \int _{0}^{V/2} \frac {v^{2}}{P-kv^{3}}{\rm d}v
\nonumber \\
\implies \qquad & X = \int _{0}^{V/2} \frac {v^{2}}{P-kv^{3}}{\rm d}v .
\end{align}

To find the integral on the right-hand-side, make the substitution $w=P - kv^{3}$, so that
${\rm d}w = -3kv^{2} \, {\rm d}v$.
When $v=0$ we have $w=P$, while, when ${\displaystyle{v=\frac{1}{2}V=\frac{1}{2}\left( \frac{P}{k}\right)^{\frac{1}{3}}}}$ we have ${\displaystyle {v^{3} = \frac{1}{8} \frac{P}{k} }}$
and thus $w=P - P/8=7P/8$.
Then the integral becomes

\begin{align}
X  &	=  -\frac {1}{3k}\int _{w=P}^{7P/8}\frac {1}{w} \, {\rm d}w\nonumber \\
& =  \frac{1}{3k} \int _{w=7P/8}^{P} \frac {1}{w} \, {\rm d}w  \nonumber \\
& = \frac{1}{3k} \left[ \ln \left(w \right)\right] _{7P/8}^{P} \nonumber \\
& = \frac{1}{3k} \left[ \ln (P) - \ln \left( \frac{7P}{8} \right)\right] = \frac{1}{3k} \ln \left( \frac{8}{7} \right).
\end{align}

$\square$

---

(sec:power_ex)=
## {numref}`Lecture %s <lec:power>` Homework exercises

````{homework}
1. For each of the following problems, draw a clear diagram showing all the forces acting. Then decide whether the problem can be conveniently dealt with using conservation of mechanical energy, and explain why in each case.

   1. The motion of a smooth truck down a smooth hill, ignoring air resistance.

   2. The motion of a smooth truck down a smooth hill, with air resistance.

   3. The motion of a ball bouncing down the stairs.

2. Find the kinetic energy acquired by a body of mass 5 kg which falls freely from rest through a distance of 3 m. If the particle is then brought to rest by a vertical force of 70 N, find the further distance it falls.

3. A skier starts from rest at the top of a ski slope which is inclined at an angle $\theta$ to the horizontal, and comes straight down the slope. The coefficient of friction between the skier and the slope is $\mu$, and air resistance can be neglected. The vertical height travelled by the skier is $h$. Show that their speed $v$ at the bottom of the slope is given by

   \begin{align*}
   v^{2} = 2gh \left( 1- \mu \cot \theta \right) .
   \end{align*}

4. A man of mass 70 kg can run up a flight of 13 stairs, each 0.25 m in height, in 6 s, whereas his son,
   who has mass 40 kg, can run up the same stairs in 3 s.

   1. Calculate the work done by the man.

   2. Who has the greater rate of working?

5. A car of mass 1000 kg climbs a hill which makes an angle $\alpha$ to the horizontal, where $\sin \alpha = \frac {1}{8}$. The maximum speed of the car is 40 ms${}^{-1}$. If the power of the car is 100 kW, what is the frictional force acting on the car? After lubrication, this frictional force is halved. What is the new maximum speed of the car up the hill?
````
