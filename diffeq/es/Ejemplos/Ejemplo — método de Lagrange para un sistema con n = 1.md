---
id: example-lagrange-system-n1
type: example
aliases: [ED lineal de primer orden como sistema, "dx/dt = p(t)x + q(t)"]
tags: [ode/linear-systems]
sources: ["[[Lec04.pdf#page=4]]", "[[Lec04-es#^s4]]", "[[Lec15.pdf#page=27]]", "[[Lec15-es#^s27]]", "[[Lec15.pdf#page=28]]", "[[Lec15-es#^s28]]"]
prereqs: ["[[Método de Lagrange para sistemas lineales]]", "[[Ecuación lineal de primer orden]]"]
used_in: []
status: verified
---
# Ejemplo — método de Lagrange para un sistema con n = 1

> [!example] Ejemplo (pizarras)
> Consideremos una ED lineal de primer orden ($n=1$):
> $$
> \begin{cases}\dfrac{dx}{dt}=p(t)x+q(t),\quad t\in(a,b),\quad x\in\mathbb{R}\\[2mm] \dfrac{dx}{dt}=p(t)x\end{cases}
> $$
> $$
> \frac{dx}{dt}=p(t)x\ \Rightarrow\ \frac{dx}{x}=p(t)dt\ \Rightarrow\ \ln|x|=\int p(t)dt\ \Rightarrow\ x=e^{\int p(t)dt}
> $$
> $\Rightarrow$ $\Phi(t)=e^{\int p(t)dt}$ es la «matriz fundamental» (esta solución no se anula);
> $$
> \underset{\text{solución particular}}{\varphi(t)}=\Bigl[\Phi\int\Phi^{-1}Q\,dt\Bigr]=\underbrace{e^{\int p(t)dt}}_{\Phi}\Bigl(\int\underbrace{e^{-\int p(t)dt}}_{\Phi^{-1}}\cdot\underbrace{q(t)}_{Q}dt\Bigr).
> $$
> ([[Lec15.pdf#page=27|L15, diap. 27]])
> $$
> \Rightarrow\ x(t)=\bigl[\Phi(t)\cdot c+\varphi(t)\bigr]=e^{\int p(t)dt}\cdot c+e^{\int p(t)dt}\Bigl(\int e^{-\int p(t)dt}\cdot q(t)dt\Bigr)=e^{\int p(t)dt}\Bigl[c+\int e^{-\int p(t)dt}\cdot q(t)dt\Bigr].
> $$
> ([[Lec15.pdf#page=28|L15, diap. 28]])

^example

El resultado coincide con la fórmula de la solución general de una [[Ecuación lineal de primer orden|ecuación lineal de primer orden]]. ([[Lec04.pdf#page=4|L4, diap. 4]])
