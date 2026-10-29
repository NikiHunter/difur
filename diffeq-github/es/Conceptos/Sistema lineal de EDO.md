---
id: linear-system
type: definition
status: needs-check
tags:
- ode/linear-systems
---
# Sistema lineal de EDO

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Sistema lineal de EDO.md`](<../../../diffeq/es/Conceptos/Sistema lineal de EDO.md>). Edite la fuente, no este archivo.

El capítulo 4 del curso es «Sistemas lineales de ED». ([L15, diap. 4](../Fuentes/Texto/Lec15-es.md#s4))

<a id="def"></a>

> **Sistema lineal (diapositiva «§1. Existencia y unicidad»)**
>
> ```math
> \begin{aligned}\frac{dx_1}{dt}&=p_{11}(t)x_1+p_{12}(t)x_2+\dots+p_{1n}(t)x_n+q_1(t)\\ \frac{dx_2}{dt}&=p_{21}(t)x_1+p_{22}(t)x_2+\dots+p_{2n}(t)x_n+q_2(t)\\ &\dots\dots\dots\\ \frac{dx_n}{dt}&=p_{n1}(t)x_1+p_{n2}(t)x_2+\dots+p_{nn}(t)x_n+q_n(t)\end{aligned}
> ```
> $`x_1,\dots,x_n`$ son funciones independientes ⟦A-L15P05⟧; $`p_{11},\dots,p_{nn},q_1,\dots,q_n\in C[a,b]`$ son funciones dadas. Esto es un **sistema lineal** de ecuaciones diferenciales. ([L15, diap. 5](../Fuentes/Texto/Lec15-es.md#s5))

<a id="def2"></a>

> **Forma vectorial de un sistema lineal**
>
> ```math
> \mathbb{P}(t)=\begin{pmatrix}p_{11}(t)&\dots&p_{1n}(t)\\ \dots&\dots&\dots\\ p_{n1}(t)&\dots&p_{nn}(t)\end{pmatrix},\qquad Q(t)=\begin{pmatrix}q_1\\ \vdots\\ q_n\end{pmatrix},\qquad x(t)=\begin{pmatrix}x_1\\ \vdots\\ x_n\end{pmatrix};
> ```
> ```math
> \frac{dx}{dt}=\mathbb{P}(t)x+Q(t)=:f(t,x).
> ```
> ([L15, diap. 6](../Fuentes/Texto/Lec15-es.md#s6))

> [!WARNING]
> **⟦A-L15P05⟧ «funciones independientes» (abierto)**
>
> Probablemente se quiere decir «funciones incógnita», por oposición a las «dadas» $`p_{ij}`$, $`q_i`$. Se transcribe como en la diapositiva. ([L15, diap. 5](../Fuentes/Texto/Lec15-es.md#s5))
