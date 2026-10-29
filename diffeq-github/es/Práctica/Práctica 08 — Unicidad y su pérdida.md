---
id: practice-08
type: practice
status: checked-with-sympy
tags:
- practice
- added-by-claude
- ode/first-order
added_by: claude
---
# Práctica 08 — Unicidad y su pérdida

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Práctica/Práctica 08 — Unicidad y su pérdida.md`](<../../../diffeq/es/Práctica/Práctica 08 — Unicidad y su pérdida.md>). Edite la fuente, no este archivo.

> [!NOTE]
> **Añadido por Claude — no procede de las clases**
>
> Los problemas se escribieron para esta bóveda al estilo de los problemarios clásicos (el problemario de ecuaciones diferenciales de A. F. Filíppov y otros parecidos); ninguno está copiado de un libro.
> Cada respuesta se comprueba con sympy sustituyéndola en la ecuación y en las condiciones iniciales (`python3 scripts/build_practice.py --check`).

Teoría: [Punto de unicidad](<../Conceptos/Punto de unicidad.md>), [Teorema de unicidad para EDO de primer orden](<../Conceptos/Teorema de unicidad para EDO de primer orden.md>), [Solución singular](<../Conceptos/Solución singular.md>).

## Problema 8.1

Muestre que el problema de Cauchy $`y'=3y^{2/3}`$, $`y(0)=0`$ tiene infinitas soluciones. ¿Por qué no se aplica el teorema de unicidad?

**Respuesta:** Por ejemplo, $`y\equiv0`$ e $`y=x^{3}`$; en general $`y=0`$ para $`x<c`$ e $`y=(x-c)^{3}`$ para $`x\ge c`$ ($`c\ge0`$). La derivada $`f_y=2y^{-1/3}`$ no está acotada cerca de $`y=0`$.

<details>
<summary><b>Solución</b></summary>

1. Comprobación por sustitución: $`y=x^{3}:\ y'=3x^{2}=3\,(x^{3})^{2/3}`$.
2. Pegando con el cero se obtienen las soluciones $`y_c=\begin{cases}0,&x<c\\(x-c)^{3},&x\ge c\end{cases}`$ para todo $`c\ge0`$.
3. La hipótesis del teorema de unicidad no se cumple: $`\dfrac{\partial f}{\partial y}=2y^{-1/3}\to\infty\ \ (y\to0)`$.

</details>

## Problema 8.2

Halle los puntos de no unicidad de $`y'=x\sqrt{y}`$ ($`y\ge0`$).

**Respuesta:** Por $`(x_0,0)`$ pasan $`y\equiv0`$ e $`y=\dfrac{(x^{2}-x_0^{2})^{2}}{16}`$ para $`x^{2}\ge x_0^{2}`$: los puntos del eje $`Ox`$ no son puntos de unicidad; para $`y>0`$ hay unicidad.

<details>
<summary><b>Solución</b></summary>

1. Comprobación por sustitución: $`y=\dfrac{x^{4}}{16}:\ y'=\dfrac{x^{3}}{4}=x\sqrt{\dfrac{x^{4}}{16}}`$.
2. La hipótesis del teorema de unicidad no se cumple: $`\dfrac{\partial f}{\partial y}=\dfrac{x}{2\sqrt y}\to\infty\ \ (y\to0+,\ x\neq0)`$.

</details>

## Problema 8.3

Demuestre que el problema de Cauchy $`y'=\sin(xy)`$, $`y(0)=0`$ solo tiene la solución $`y\equiv0`$.

**Respuesta:** $`y\equiv0`$ es la única solución.

<details>
<summary><b>Solución</b></summary>

1. Las hipótesis del teorema de unicidad se cumplen en todo el plano: $`f=\sin(xy),\ \dfrac{\partial f}{\partial y}=x\cos(xy)\in C(\mathbb{R}^{2})`$.
2. Comprobación por sustitución: $`y\equiv0:\ 0=\sin0`$.

</details>

## Problema 8.4

Resuelva $`y'=\sqrt{1-y^{2}}`$ y halle todos los puntos de no unicidad.

**Respuesta:** Las soluciones son $`y=\sin(x+C)`$ (donde $`\cos(x+C)\ge0`$) e $`y\equiv\pm1`$; la unicidad falla exactamente en los puntos con $`|y|=1`$.

<details>
<summary><b>Solución</b></summary>

1. Separamos las variables: $`\dfrac{dy}{\sqrt{1-y^{2}}}=dx\quad(|y|<1)`$.
2. Integramos: $`\arcsin y=x+C`$.
3. Soluciones singulares: $`y\equiv\pm1`$; las curvas $`y=\sin(x+C)`$ son tangentes a ellas.

</details>
