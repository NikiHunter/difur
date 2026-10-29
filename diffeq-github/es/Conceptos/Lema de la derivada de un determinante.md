---
id: determinant-derivative-lemma
type: lemma
status: verified
tags:
- ode/liouville
---
# Lema de la derivada de un determinante

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Lema de la derivada de un determinante.md`](<../../../diffeq/es/Conceptos/Lema de la derivada de un determinante.md>). Edite la fuente, no este archivo.

> [!TIP]
> **Observación (diapositiva)**
>
> Consideremos el determinante
> ```math
> \Delta(t)=\begin{vmatrix}a_{11}(t)&\dots&a_{1n}(t)\\ \dots&\dots&\dots\\ a_{n1}(t)&\dots&a_{nn}(t)\end{vmatrix}.
> ```
> ([L16, diap. 6](../Fuentes/Texto/Lec16-es.md#s6))

<a id="thm"></a>

> **Lema 4.5.1**
>
> ```math
> \frac{d}{dt}\Delta(t)=\begin{vmatrix}\dot a_{11}(t)&\dots&\dot a_{1n}(t)\\ \dots&\dots&\dots\\ a_{n1}(t)&\dots&a_{nn}(t)\end{vmatrix}+\dots+\begin{vmatrix}a_{11}(t)&\dots&a_{1n}(t)\\ \dots&\dots&\dots\\ \dot a_{n1}(t)&\dots&\dot a_{nn}(t)\end{vmatrix}
> ```
> ([L16, diap. 6](../Fuentes/Texto/Lec16-es.md#s6))

<a id="proof"></a>

<details>
<summary><b>Demostración (pizarra)</b></summary>

```math
\Delta(t)=\sum_{i_1\dots i_n}(-1)^{\sigma(i_1\dots i_n)}a_{1i_1}a_{2i_2}\dots a_{ni_n},
```
aquí $`\sigma`$ es la paridad de la permutación. Entonces
```math
\dot\Delta(t)=\sum_{i_1\dots i_n}(-1)^{\sigma(i_1\dots i_n)}\bigl[\dot a_{1i_1}a_{2i_2}\dots a_{ni_n}+a_{1i_1}\dot a_{2i_2}\dots a_{ni_n}+\dots+a_{1i_1}a_{2i_2}\dots\dot a_{ni_n}\bigr].\ ∎
```
([L16, diap. 7](../Fuentes/Texto/Lec16-es.md#s7))

</details>

> [!IMPORTANT]
> **El último paso no está desarrollado**
>
> En la pizarra no se dice explícitamente que el $`k`$-ésimo grupo de términos del corchete es el desarrollo del determinante con la $`k`$-ésima fila derivada.
