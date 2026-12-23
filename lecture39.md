(lec:Rnumber)=
# The infamous R number and control via vaccines

In this lecture, we will continue with our analysis of the SIR disease model from Equations ({eq}`eq:sir_s2`--{eq}`eq:sir_i2`), showing how it can be used to derive the ‘R number' which has become famous since the COVID-19 pandemic. We will also show how mathematical analysis can be used to indicate how much intervention might be necessary for enabling an epidemic to go into decline.

We learned in the previous lecture that if $\gamma/\beta \geq N$ then the number of infected individuals will go into decline. However, if $\gamma/\beta < N$ then, after the introduction of a disease, the number of infected individuals will grow first, only going into decline once the number of susceptibles has reached $S(t)=\gamma/\beta$, by which time many people may have caught the disease. This motivates the following definition.

````{prf:definition}

The **basic reproductive ratio** of a disease is

\begin{align}
\label{eq:r0}
R_0=\frac{\beta N}{\gamma}.
\end{align}

Expressed in words, $R_0$ measures the number of individuals that a single individual will infect just after the introduction of a disease. Typically, quoted $R_0$ numbers assume no interventions are in place to stop the spread of disease. **The $R$ number**,

\begin{align}
\label{eq:r_num}
R=\frac{\beta S(t)}{\gamma},
\end{align}

measures the number of individuals that a single individual is infecting at the time it is reported, which may well be affected by interventions (such as social distancing and mask wearing in the COVID-19 pandemic).
````

If $R_0\leq 1$, we are in the situation of {numref}`Figure %s <fig:sir_nullclines>`(a), so that the disease dies out soon after introduction. However, if $R_0> 1$ then we are in the situation of {numref}`Figure %s <fig:sir_nullclines>`(b) and the disease spreads initially. As it spreads, the $R$ number changes, gradually declining until the point where the trajectory crosses the $S=\gamma/\beta$ nullcline, at which point $R=1$. Then $R$ goes below 1, due to sufficiently many people being ‘removed' (let's assume they've become immune rather than died, as it's nicer, though mathematically it is the same thing), and the disease goes into decline.

Notice that the $R$ number depends upon time. It also depends implicitly upon any interventions that have been put in place to alter $\beta$ or $\gamma$. However, for a given population and disease, $R_0$ is fixed. {numref}`Table %s <tab:r0>` gives some estimates of $R_0$ values for various well-known diseases. The $R_0$ value depends upon the ‘well-mixedness' of the population, i.e. how much people tend to come into sufficient contact with one another to spread the disease. So it is not completely fixed for a given disease, but one can compute a range that depends upon the actual population in which the disease has occurred.

```{table} Empirical $R_0$ estimates for various diseases.
:name: tab:r0
:align: center

| Disease | $R_0$ |
| :---: | :---: |
| Influenza | 1-3 |
| COVID-19 | 2-5 |
| SARS | 2-5 |
| HIV | 2-5 |
| Smallpox | 5-7 |
| TB | 8-10 |
| Measles | 12-18 |
```

The $R$ and $R_0$ numbers can be used to ascertain the effect of intervention measures for helping slow the spread of a disease. From Equations ({eq}`eq:r0`) and ({eq}`eq:r_num`), we see that the $R$ number can be reduced by decreasing $\beta$, the infection rate. During the COVID-19 pandemic, authorities did this by a mixture of measures such as social distancing, mask wearing, and even full ‘lockdown' measures. For such measures to bring the $R$ number below 1, contacts would need to be reduced to less than $1/R_0$ of the value at the outbreak of the disease. For example, for measures to cause COVID-19 ($2 \lesssim R_0 \lesssim 5$) to go into decline just after its outbreak, governments needed to reduce contacts to below a half or even a fifth of their usual values. Moreover, the lower the contact rates, the quicker the decline. Such measures would have to cause quite a substantial change in the way of life for most people. This is why many governments implemented a strict lockdown period shortly after the COVID-19 outbreak (and those who got there sooner saw fewer deaths and required a shorter lockdown).

Another way to bring the $R$ number below 1 is via vaccines. Suppose we have a fully-effective vaccine (i.e. no-one vaccinated will get the disease, or very close to no-one). Suppose a proportion $p$ of the population are vaccinated. Then the number of people susceptible to the disease at the start of an outbreak is $(1-p)N$. For the disease to die out, we therefore need

\begin{align}
&\frac{\beta N(1-p)}{\gamma}<1,\nonumber \\
\implies \qquad & (1-p)R_0<1,\nonumber \\
\implies \qquad & p>1-\frac{1}{R_0}.
\end{align}

For example, to halt outbreaks of measles, which has $R_0 \approx 15$ with a fully-effective vaccine, we need to vaccinate at least $p\approx 1-\frac{1}{15} \approx 0.93$, i.e., $93\%$ of the population. Unfortunately, anti-vaccination trends related to measles (and based on widely-discredited research) led to the a drop in measles vaccinations in children during the early 21st century in the UK and many other countries, causing an increase in measles outbreaks.

If we had a 100% effective vaccine for COVID-19 then, assuming that $R_0=3$, we would need $>67\%$ uptake to cause the pandemic to go into decline. However, since the present vaccines are not 100% effective in stopping people getting and transmitting the disease, we need a much higher uptake rate, possibly also combined with other measures (such as mask wearing and social distancing) to force $R$ below 1.

---

(sec:Rnumber_ex)=
## {numref}`Lecture %s <lec:Rnumber>` Homework exercises

````{homework}
1. Here, we will include birth and death rates into the disease model of Equations ({eq}`eq:sir_s`--{eq}`eq:sir_r`). Assuming birth and death rates are equal, we can write the system as follows

   \begin{align}
   \label{eq:sirp_s}
   \dot{S}&=\mu N-\beta IS-\mu S,\\
   \label{eq:sirp_i}
   \dot{I}&=\beta IS-\gamma I-\mu I,\\
   \label{eq:sirp_r}
   \dot{R}&=\gamma I-\mu R,
   \end{align}

   where $N$ is the number of individuals in the population.

   1. Explain the meaning of each of the terms in Equations ({eq}`eq:sirp_s`--{eq}`eq:sirp_r`) that are not present in Equations ({eq}`eq:sir_s`--{eq}`eq:sir_r`).

   2. From Equations ({eq}`eq:sirp_s`--{eq}`eq:sirp_r`), show that we can write $S(t)+I(t)+R(t)=N$ if $S(t)+I(t)+R(t)$ does not vary in time.

   3. By setting $R(t)=N-S(t)-I(t)$, write Equations ({eq}`eq:sirp_s`--{eq}`eq:sirp_r`) as a system of two equations in $S$ and $I$, assuming that $S(t)+I(t)+R(t)$ does not vary in time.

   4. Determine an $R_0$-value for this system, whereby infections will increase after outbreak if $R_0>1$ and decrease if $R_0<1$.

   5. Find the equilibrium points of this system and sketch the phase portraits for the two separate cases, $R_0>1$ and $R_0 < 1$, using the nullcline technique and indicating the feasible region on each diagram.
````
