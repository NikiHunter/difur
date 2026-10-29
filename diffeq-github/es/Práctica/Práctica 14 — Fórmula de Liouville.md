---
id: practice-14
type: practice
status: checked-with-sympy
tags:
- practice
- added-by-claude
- ode/liouville
added_by: claude
---
# Práctica 14 — Fórmula de Liouville

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Práctica/Práctica 14 — Fórmula de Liouville.md`](<../../../diffeq/es/Práctica/Práctica 14 — Fórmula de Liouville.md>). Edite la fuente, no este archivo.

> [!NOTE]
> **Añadido por Claude — no procede de las clases**
>
> Los problemas se escribieron para esta bóveda al estilo de los problemarios clásicos (el problemario de ecuaciones diferenciales de A. F. Filíppov y otros parecidos); ninguno está copiado de un libro.
> Cada respuesta se comprueba con sympy sustituyéndola en la ecuación y en las condiciones iniciales (`python3 scripts/build_practice.py --check`).

Teoría: [Fórmula de Ostrogradski–Liouville](<../Conceptos/Fórmula de Ostrogradski–Liouville.md>), [Wronskiano](../Conceptos/Wronskiano.md).

## Problema 14.1

Halle el wronskiano de las soluciones de $`x^{2}y''+xy'-y=0`$ ($`x>0`$) por la fórmula de Liouville y compárelo con el SFS $`x`$, $`\dfrac1x`$.

**Respuesta:** $`W=\dfrac{C}{x}`$; para $`x`$, $`\dfrac1x`$ se obtiene $`C=-2`$.

<details>
<summary><b>Solución</b></summary>

1. Dividimos entre el coeficiente principal: $`y''+\dfrac1x\,y'-\dfrac{1}{x^{2}}\,y=0,\ p_1=\dfrac1x`$.
2. Por la fórmula de Liouville: $`W(x)=W(x_0)e^{-\int_{x_0}^{x}ds/s}=\dfrac{C}{x}`$.
3. El wronskiano: $`W\Bigl(x,\dfrac1x\Bigr)=-\dfrac{2}{x}`$.

</details>

## Problema 14.2

La ecuación $`y''-\dfrac{2}{x}y'+\dfrac{2}{x^{2}}y=0`$ ($`x>0`$) tiene la solución $`y_1=x`$. Halle una segunda solución y la solución general.

**Respuesta:** $`y=C_1x+C_2x^{2}`$

<details>
<summary><b>Solución</b></summary>

1. Por la fórmula de Liouville: $`W=Ce^{\int2\,dx/x}=Cx^{2}`$.
2. Como $`W=y_1y_2'-y_1'y_2=y_1^{2}(y_2/y_1)'`$, tenemos $`\Bigl(\dfrac{y_2}{x}\Bigr)'=C,\ y_2=x^{2}`$.
3. La solución general: $`y=C_1x+C_2x^{2}`$.

</details>

## Problema 14.3

Para el sistema $`\dot X=\mathbb{A}X`$, $`\mathbb{A}=\begin{pmatrix}1&2\\3&4\end{pmatrix}`$, halle $`\det\Phi(t)`$ para una matriz fundamental $`\Phi`$ sin resolver el sistema.

**Respuesta:** $`\det\Phi(t)=\det\Phi(0)\,e^{5t}`$

<details>
<summary><b>Solución</b></summary>

1. La traza de la matriz: $`\operatorname{Sp}\mathbb{A}=1+4=5`$.
2. Por la fórmula de Liouville: $`\det\Phi(t)=\det\Phi(0)\,e^{5t}`$.

</details>
