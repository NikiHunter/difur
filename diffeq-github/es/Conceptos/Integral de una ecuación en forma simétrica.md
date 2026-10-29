---
id: symmetric-form-integral
type: definition
status: verified
tags:
- ode/symmetric-form
---
# Integral de una ecuación en forma simétrica

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Integral de una ecuación en forma simétrica.md`](<../../../diffeq/es/Conceptos/Integral de una ecuación en forma simétrica.md>). Edite la fuente, no este archivo.

```math
m(x,y)dx+n(x,y)dy=0 \qquad (1.2.1)
```
([L2, diap. 19](../Fuentes/Texto/Lec02-es.md#s19))

<a id="def"></a>

> **Definición 1.2.5**
>
> Una función $`u(x,y)`$ se llama **integral** de la ecuación (1.2.1) si
> 1. $`u\in C^1(G)`$;
> 2. $`\begin{vmatrix}\dfrac{\partial u}{\partial x}&\dfrac{\partial u}{\partial y}\\ m&n\end{vmatrix}\equiv0`$ en $`G`$.
>
> ([L2, diap. 19](../Fuentes/Texto/Lec02-es.md#s19))

<a id="def2"></a>

> **Definición 1.2.6**
>
> Una integral se llama **suave** si
> ```math
> \left|\frac{\partial u}{\partial x}\right|+\left|\frac{\partial u}{\partial y}\right|\neq0\quad\text{en}\quad G.
> ```
> ([L2, diap. 19](../Fuentes/Texto/Lec02-es.md#s19))

El determinante desarrollado (pizarra del teorema 1.2.4): $`\dfrac{\partial u}{\partial x}n-\dfrac{\partial u}{\partial y}m\equiv0`$. ([L2, diap. 22](../Fuentes/Texto/Lec02-es.md#s22))

Véase [Teorema de la integral suave](<Teorema de la integral suave.md>), [Integral general](<Integral general.md>).
