---
id: fundamental-matrix-existence
type: theorem
status: verified
tags:
- ode/linear-systems
---
# Teorema de existencia de una matriz fundamental

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Teorema de existencia de una matriz fundamental.md`](<../../../diffeq/es/Conceptos/Teorema de existencia de una matriz fundamental.md>). Edite la fuente, no este archivo.

<a id="thm"></a>

> **Teorema 4.2.3**
>
> Existe una matriz fundamental. ([L15, diap. 16](../Fuentes/Texto/Lec15-es.md#s16))

<a id="proof"></a>

<details>
<summary><b>Demostración (pizarra)</b></summary>

Consideremos $`e_i=(0,\dots,1,\dots,0)^T`$ (el uno en la posición $`i`$), $`1\le i\le n`$; fijemos $`t_0\in(a,b)`$. Por el teorema de existencia de solución del problema de Cauchy con datos iniciales $`(t_0,e_i)`$ $`\Rightarrow`$ $`\exists\,x_i(t)`$: $`x_i(t_0)=e_i`$. Formemos la matriz $`\Phi(t)=(x_1(t)\ x_2(t)\ \dots\ x_n(t))`$:
```math
\det\Phi(t_0)=W(t_0)=\det(e_1\ e_2\ \dots\ e_n)=\det E=1\neq0
```
$`\Rightarrow`$ $`x_1(t),\dots,x_n(t)`$ son linealmente independientes $`\Rightarrow`$ $`\Phi(t)`$ es una matriz fundamental. ∎ ([L15, diap. 17](../Fuentes/Texto/Lec15-es.md#s17))

</details>
