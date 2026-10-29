---
id: vector-norms
type: property
status: verified
tags:
- ode/normal-systems
---
# Normas vectoriales

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Normas vectoriales.md`](<../../../diffeq/es/Conceptos/Normas vectoriales.md>). Edite la fuente, no este archivo.

<a id="def"></a>

> **Normas de un vector (diapositiva)**
>
> $`x=\begin{pmatrix}x_1\\ \vdots\\ x_m\end{pmatrix}\in\mathbb{R}^m`$;
> ```math
> \|x\|=\sqrt{x_1^2+x_2^2+\dots+x_m^2}\ \text{— norma euclídea del vector;}\qquad |x|=\max_{1\leqslant i\leqslant m}|x_i|.
> ```
> ([L6, diap. 10](../Fuentes/Texto/Lec06-es.md#s10))

<a id="thm"></a>

> **Desigualdad entre las normas**
>
> ```math
> \frac{1}{\sqrt m}\|x\|\leqslant|x|\leqslant\|x\|
> ```
> ([L6, diap. 10](../Fuentes/Texto/Lec06-es.md#s10))

<a id="proof"></a>

<details>
<summary><b>Demostración (pizarra; en la pizarra la dimensión se denota $`n`$)</b></summary>

```math
|x|^2=\max_{1\le i\le n}|x_i|^2\le x_1^2+x_2^2+\dots+x_n^2\ \Rightarrow\ |x|\le\|x\|.
```
Por otro lado,
```math
\underbrace{x_1^2+x_2^2+\dots+x_n^2}_{\|x\|^2}\le n\cdot\underbrace{\max_{1\le i\le n}|x_i|^2}_{|x|^2}\ \Rightarrow\ \|x\|\le\sqrt n\,|x|.
```
Así, $`|x|\le\|x\|`$ y $`\|x\|\le\sqrt n\,|x|`$ $`\Rightarrow`$ $`\dfrac{1}{\sqrt n}\|x\|\le|x|\le\|x\|`$. ∎ ([L6, diap. 11](../Fuentes/Texto/Lec06-es.md#s11))

</details>
