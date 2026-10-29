---
id: example-lagrange-system-n1
type: example
status: verified
tags:
- ode/linear-systems
---
# Ejemplo — método de Lagrange para un sistema con n = 1

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Ejemplos/Ejemplo — método de Lagrange para un sistema con n = 1.md`](<../../../diffeq/es/Ejemplos/Ejemplo — método de Lagrange para un sistema con n = 1.md>). Edite la fuente, no este archivo.

<a id="example"></a>

> **Ejemplo (pizarras)**
>
> Consideremos una ED lineal de primer orden ($`n=1`$):
> ```math
> \begin{cases}\dfrac{dx}{dt}=p(t)x+q(t),\quad t\in(a,b),\quad x\in\mathbb{R}\\[2mm] \dfrac{dx}{dt}=p(t)x\end{cases}
> ```
> ```math
> \frac{dx}{dt}=p(t)x\ \Rightarrow\ \frac{dx}{x}=p(t)dt\ \Rightarrow\ \ln|x|=\int p(t)dt\ \Rightarrow\ x=e^{\int p(t)dt}
> ```
> $`\Rightarrow`$ $`\Phi(t)=e^{\int p(t)dt}`$ es la «matriz fundamental» (esta solución no se anula);
> ```math
> \underset{\text{solución particular}}{\varphi(t)}=\Bigl[\Phi\int\Phi^{-1}Q\,dt\Bigr]=\underbrace{e^{\int p(t)dt}}_{\Phi}\Bigl(\int\underbrace{e^{-\int p(t)dt}}_{\Phi^{-1}}\cdot\underbrace{q(t)}_{Q}dt\Bigr).
> ```
> ([L15, diap. 27](../Fuentes/Texto/Lec15-es.md#s27))
> ```math
> \Rightarrow\ x(t)=\bigl[\Phi(t)\cdot c+\varphi(t)\bigr]=e^{\int p(t)dt}\cdot c+e^{\int p(t)dt}\Bigl(\int e^{-\int p(t)dt}\cdot q(t)dt\Bigr)=e^{\int p(t)dt}\Bigl[c+\int e^{-\int p(t)dt}\cdot q(t)dt\Bigr].
> ```
> ([L15, diap. 28](../Fuentes/Texto/Lec15-es.md#s28))

El resultado coincide con la fórmula de la solución general de una [ecuación lineal de primer orden](<../Conceptos/Ecuación lineal de primer orden.md>). ([L4, diap. 4](../Fuentes/Texto/Lec04-es.md#s4))
