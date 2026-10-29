---
id: example-lagrange-system-n1
type: example
aliases: [first-order linear DE as a system, "dx/dt = p(t)x + q(t)"]
tags: [ode/linear-systems]
sources: ["[[Lec04.pdf#page=4]]", "[[Lec04-en#^s4]]", "[[Lec15.pdf#page=27]]", "[[Lec15-en#^s27]]", "[[Lec15.pdf#page=28]]", "[[Lec15-en#^s28]]"]
prereqs: ["[[Lagrange's method for linear systems]]", "[[First-order linear equation]]"]
used_in: []
status: verified
---
# Example — Lagrange's method for a system with n = 1

> [!example] Example (boards)
> Consider a first-order linear DE ($n=1$):
> $$
> \begin{cases}\dfrac{dx}{dt}=p(t)x+q(t),\quad t\in(a,b),\quad x\in\mathbb{R}\\[2mm] \dfrac{dx}{dt}=p(t)x\end{cases}
> $$
> $$
> \frac{dx}{dt}=p(t)x\ \Rightarrow\ \frac{dx}{x}=p(t)dt\ \Rightarrow\ \ln|x|=\int p(t)dt\ \Rightarrow\ x=e^{\int p(t)dt}
> $$
> $\Rightarrow$ $\Phi(t)=e^{\int p(t)dt}$ is the “fundamental matrix” (this solution is nonzero);
> $$
> \underset{\text{particular solution}}{\varphi(t)}=\Bigl[\Phi\int\Phi^{-1}Q\,dt\Bigr]=\underbrace{e^{\int p(t)dt}}_{\Phi}\Bigl(\int\underbrace{e^{-\int p(t)dt}}_{\Phi^{-1}}\cdot\underbrace{q(t)}_{Q}dt\Bigr).
> $$
> ([[Lec15.pdf#page=27|L15, sl. 27]])
> $$
> \Rightarrow\ x(t)=\bigl[\Phi(t)\cdot c+\varphi(t)\bigr]=e^{\int p(t)dt}\cdot c+e^{\int p(t)dt}\Bigl(\int e^{-\int p(t)dt}\cdot q(t)dt\Bigr)=e^{\int p(t)dt}\Bigl[c+\int e^{-\int p(t)dt}\cdot q(t)dt\Bigr].
> $$
> ([[Lec15.pdf#page=28|L15, sl. 28]])

^example

The result agrees with the general-solution formula for a [[First-order linear equation|first-order linear equation]]. ([[Lec04.pdf#page=4|L4, sl. 4]])
