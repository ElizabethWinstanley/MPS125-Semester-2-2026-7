(lec:res_mot_grav)=
# Resisted motion under gravity

In the last lecture we showed how the speed of an object falling under gravity is affected if air resistance is acting. In this lecture we will consider an example where an object is projected vertically upwards, and consider its motion under both gravity and air resistance.

````{prf:example}

Consider a ball projected vertically upwards with initial speed $u$.
The ball moves under gravity with air resistance $m\lambda v$ acting,
where $m$ is the mass of the ball, $v$ its speed and $\lambda$ is a positive constant.
Show that the time taken for the ball to reach the maximum height above the point of projection is

\begin{align}
T = \frac {1}{\lambda } \ln \left( 1 + \frac {\lambda u }{g} \right) .
\end{align}

Determine the maximum height of the ball above the point of projection.
````

**Solution.** The forces acting on the ball are its weight $-mg{\bf k}$ and the resistance ${\bf R} = -m\lambda v{\bf k}$ ({numref}`Figure %s <fig:ball_throw>`).

```{figure} Images/mps125_ball_throw.png
---
width: 6cm
name: fig:ball_throw
---
A ball just after being thrown upwards.
```

Using the second law of motion (Equation 258) gives

\begin{align}
&m\frac {{\rm d}v}{{\rm d}t} {\bf k} = -mg {\bf k} - m\lambda v {\bf k}, \nonumber \\
\implies \qquad & m\frac {{\rm d}v}{{\rm d}t} = -mg -m\lambda v,
\end{align}

and so we have

\begin{align}
&\frac {{\rm d}v}{{\rm d}t} = -\left( g+\lambda v \right),  \nonumber \\
\implies \qquad & \int \frac {1}{g+\lambda v}{\rm d}v = -\int{\rm d}t.
\label{eq:ball_throw_1}
\end{align}

To perform the integral on the left-hand-side, let $w=g+\lambda v$, so that ${\rm d}w = \lambda \, {\rm d}v$, and, since $-\int{\rm d}t = c - t$, where $c$ is a constant, we have

\begin{align}
c - t
& = \int \frac {1}{g+\lambda v}{\rm d}v
\nonumber \\
& = \frac{1}{\lambda }  \int \frac{1}{w} {\rm d}w
\nonumber \\ &
= \frac{1}{\lambda } \ln (w)
\nonumber \\ &
= \frac{1}{\lambda}\ln(g+\lambda v).
\label{eq:ball_throw}
\end{align}

At time $t=0$, the ball has speed $v(0)=u$, so by Equation ({eq}`eq:ball_throw`), $\ln(g+\lambda u)/\lambda = c$. Therefore, again using Equation ({eq}`eq:ball_throw`),

\begin{align}
\frac{\ln(g+\lambda v)}{\lambda} = \frac{\ln(g+\lambda u)}{\lambda}-t.
\label{eq:ball_throw2}
\end{align}

Let $t=T$ be the time that the ball is at its maximum height. Here, the ball's speed is $v(T)=0$. Therefore, by Equation ({eq}`eq:ball_throw2`),

\begin{align}
\frac{\ln(g)}{\lambda}=\frac{\ln(g+\lambda u)}{\lambda}-T,
\end{align}

so we have

\begin{align}
T & =  \frac {1}{\lambda } \ln \left( g+ \lambda u \right) - \frac {1}{\lambda } \ln (g) \nonumber \\
& =	\frac {1}{\lambda } \ln \left( \frac {g+\lambda u}{g} \right) \nonumber \\
& = \frac {1}{\lambda } \ln \left( 1 + \frac {\lambda u}{g} \right).
\label{eq:ball_throwT}
\end{align}

Let $z(t)$ be the height of the ball above the point of projection. Then $v(t)={\dot z}(t)$, so to find $z(t)$, we need to find an expression for $v(t)$ and integrate. Equation ({eq}`eq:ball_throw2`) gives

\begin{align}
&\ln(g+\lambda v)= \ln(g+\lambda u)-\lambda t, \nonumber \\
\implies \qquad & g+\lambda v = \exp[\ln(g+\lambda u)-\lambda t] = (g+\lambda u)\exp(-\lambda t), \nonumber \\
\implies \qquad & \lambda v = (g+\lambda u)\exp(-\lambda t)-g, \nonumber \\
\implies \qquad & v = \frac{(g+\lambda u)\exp(-\lambda t)-g}{\lambda}, \nonumber \\
\implies \qquad & z(t)=\int v \, {\rm d}t = \int \frac{(g+\lambda u)\exp(-\lambda t)-g}{\lambda} \, {\rm d}t=-\frac{(g+\lambda u)\exp(-\lambda t)}{\lambda^2}-\frac{gt}{\lambda}+c,
\label{eq:ball_throwz}
\end{align}

where $c$ is a constant.
Since $z(0)=0$ (as $z(t)$ is the height of the ball above point of projection), we have

\begin{align}
c=\frac{g+\lambda u}{\lambda^2}.
\end{align}

The ball is at its maximum height when $t=T$, where $T$ is given in Equation ({eq}`eq:ball_throwT`). Therefore, by Equation ({eq}`eq:ball_throwz`),

\begin{align}
z(T)&=-\frac{(g+\lambda u)\exp(-\lambda T)}{\lambda^2}-\frac{gT}{\lambda}+\frac{g+\lambda u}{\lambda^2} \nonumber \\
&=-\frac{(g+\lambda u)\exp(-\ln(1+\lambda u/g))}{\lambda^2}-\frac{g\ln(1+\lambda u/g)}{\lambda^2}+\frac{g+\lambda u}{\lambda^2} \nonumber \\
&=-\frac{(g+\lambda u)}{\lambda^2(1+\lambda u/g)}-\frac{g}{\lambda^2}\ln\left(1+\frac{\lambda u}{g}\right)+\frac{g+\lambda u}{\lambda^2}\nonumber \\
&=-\frac{g}{\lambda^2}-\frac{g}{\lambda^2}\ln\left(1+ \frac{\lambda u}{g}\right)+\frac{g+\lambda u}{\lambda^2}\nonumber \\
&=\frac{u}{\lambda}-\frac{g}{\lambda^2}\ln\left(1+ \frac{\lambda u}{g}\right).
\end{align}

$\square$

---

(sec:res_mot_grav_ex)=
## {numref}`Lecture %s <lec:res_mot_grav>` Homework exercises

````{homework}
1. A particle of mass $m$ is thrown vertically upwards with speed $u$. In addition to gravity, there is a resistance to motion of $m\lambda v^{2}(t)$ acting on the particle, where $v(t)$ is its speed at time $t$. Show that the maximum height of the particle is given by

   \begin{align*}
   H=\frac{1}{2\lambda }\ln \left(1+\frac{\lambda u^{2}}{g}\right) .
   \end{align*}

   Show that the time taken by the particle to reach its maximum height is

   \begin{align*}
   T=\frac{1}{\sqrt{g\lambda }} \tan^{-1}\left(u\sqrt{\frac{\lambda }{g}}\right).
   \end{align*}

2. A particle of mass $m$ is thrown vertically upwards with speed $u$. In addition to gravity, there is a resistance to motion of $m\lambda v^{2}(t)$ acting on the particle, where $v(t)$ is its speed at time $t$. Show that the speed of the particle on reaching the level from which it was thrown is given by

   \begin{align*}
   V^{2}= \frac {gu^{2}}{\lambda u^{2} + g} .
   \end{align*}

   Show that the time taken by the particle to travel from its maximum height to the level from which it was thrown is given by

   \begin{align*}
   T_{D} = \frac {1}{2a\lambda } \ln \left( \frac {a+V}{a-V} \right) ,
   \end{align*}

   where

   \begin{align*}
   a = {\sqrt {\frac {g}{\lambda }}}.
   \end{align*}
````
