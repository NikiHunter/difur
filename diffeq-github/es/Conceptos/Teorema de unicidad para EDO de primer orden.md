---
id: uniqueness-theorem-first-order
type: theorem
status: verified
tags:
- ode/first-order
---
# Teorema de unicidad para EDO de primer orden

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Teorema de unicidad para EDO de primer orden.md`](<../../../diffeq/es/Conceptos/Teorema de unicidad para EDO de primer orden.md>). Edite la fuente, no este archivo.

<a id="thm"></a>

> **Teorema 1.1.2 (de unicidad)**
>
> Sea $`y'=f(x,y)`$. Si $`f,\ \dfrac{\partial f}{\partial y}\in C(G)`$, entonces $`\forall(x_0,y_0)\in G`$ es un punto de unicidad. ([L1, diap. 12](../Fuentes/Texto/Lec01-es.md#s12))

La unicidad desaparece donde $`\dfrac{\partial f}{\partial y}`$ deja de ser continua. ([L1, diap. 12](../Fuentes/Texto/Lec01-es.md#s12)) Ejemplo: [Ejemplo — falta de unicidad para y′ = 2√y](<../Ejemplos/Ejemplo — falta de unicidad para y′ = 2√y.md>).

> [!IMPORTANT]
> **La demostración no se da en la lección 1**
>
> El teorema 1.1.2 se da solo como enunciado. En las diapositivas la unicidad se demuestra únicamente para sistemas normales en el capítulo 2 — véase [Teorema de unicidad](<Teorema de unicidad.md>); las diapositivas no deducen explícitamente el teorema 1.1.2 a partir de ese resultado.
