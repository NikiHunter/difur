---
id: fundamental-system-existence
type: theorem
status: verified
tags:
- ode/linear-homogeneous
---
# Teorema de existencia de un sistema fundamental

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Teorema de existencia de un sistema fundamental.md`](<../../../diffeq/es/Conceptos/Teorema de existencia de un sistema fundamental.md>). Edite la fuente, no este archivo.

<a id="thm"></a>

> **Teorema 3.2.3**
>
> Toda EDLH-$`n`$ tiene un sistema fundamental de soluciones. ([L12, diap. 13](../Fuentes/Texto/Lec12-es.md#s13))

<a id="proof"></a>

<details>
<summary><b>Demostración (pizarra)</b></summary>

Consideremos una EDLH-$`n`$ arbitraria en $`(a,b)`$. Planteamos para esta ecuación los siguientes problemas de Cauchy (en el punto $`t_0\in(a,b)`$):

| Problema de Cauchy 1 | Problema de Cauchy 2 | … | Problema de Cauchy $`n`$ |
|---|---|---|---|
| $`x_0=1`$, $`x_0'=0`$, …, $`x_0^{(n-1)}=0`$ | $`x_0=0`$, $`x_0'=1`$, …, $`x_0^{(n-1)}=0`$ | … | $`x_0=0`$, $`x_0'=0`$, …, $`x_0^{(n-1)}=1`$ |
| $`\Downarrow`$ $`\exists\,\varphi_1(t)`$ es solución del problema de Cauchy | $`\Downarrow`$ $`\exists\,\varphi_2(t)`$ | … | $`\Downarrow`$ $`\exists\,\varphi_n(t)`$ |

```math
\mathcal{W}(t_0)=\begin{vmatrix}1&0&\dots&0\\ 0&1&&0\\ \vdots&0&\ddots&\\ 0&0&&1\end{vmatrix}=1\neq0\ \Rightarrow\ \varphi_1,\varphi_2,\dots,\varphi_n\ \text{son linealmente independientes}\ \Rightarrow\ \text{SFS}.\ ∎
```
([L12, diap. 14](../Fuentes/Texto/Lec12-es.md#s14))

</details>
