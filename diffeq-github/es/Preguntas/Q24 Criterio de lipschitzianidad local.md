---
id: Q24
type: exam-question
number: 24
original: Критерий локальной липшицевости для функций.
status: draft
confidence: high
time_to_answer: 7 min
tags:
- exam
- ode/lipschitz
---
# Q24. Criterio de lipschitzianidad local para funciones.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q24 Criterio de lipschitzianidad local.md`](<../../../diffeq/es/Preguntas/Q24 Criterio de lipschitzianidad local.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Teorema 2.3.1: si $`\frac{\partial f}{\partial x}\in C(G)`$ (todos los elementos de la matriz jacobiana son continuos), entonces $`f\in\mathrm{Lip}_{x,loc}(G)`$; corolario: en un $`G`$ convexo con $`\|\frac{\partial f}{\partial x}\|\le M`$ $`f\in\mathrm{Lip}_x(G)`$ con $`L=mM`$ ([L7, diap. 7](../Fuentes/Texto/Lec07-es.md#s7)). Demostración: en un entorno cerrado $`\overline U`$ las derivadas parciales están acotadas por $`M`$; para $`g(s)=f_i(t,\bar x+s(\bar{\bar x}-\bar x))`$ la fórmula de Lagrange da $`|f_i(t,\bar x)-f_i(t,\bar{\bar x})|=|g'(\theta)|\le nM|\bar{\bar x}-\bar x|`$ ([L7, diap. 8](../Fuentes/Texto/Lec07-es.md#s8), [diap. 10](../Fuentes/Texto/Lec07-es.md#s10)).

## Respuesta detallada

### Definiciones

> **Recordatorio (pizarra)**
>
> $`f:G\subset\mathbb{R}^{m+1}_{t,x}\mapsto\mathbb{R}^m`$, $`f=\begin{pmatrix}f_1\\ \vdots\\ f_m\end{pmatrix}`$;
> ```math
> \frac{\partial f_1}{\partial x_1}=\lim_{h\to0}\frac{f_1(t,x_1+h,x_2,\dots,x_m)-f_1(t,x_1,x_2,\dots,x_m)}{h},\qquad
> \frac{\partial f}{\partial x_1}=\begin{pmatrix}\dfrac{\partial f_1}{\partial x_1}\\ \vdots\\ \dfrac{\partial f_m}{\partial x_1}\end{pmatrix};
> ```
> ```math
> \frac{\partial f}{\partial x}=\begin{pmatrix}\dfrac{\partial f_1}{\partial x_1}&\dots&\dfrac{\partial f_1}{\partial x_m}\\ \dots&\dots&\dots\\ \dfrac{\partial f_m}{\partial x_1}&\dots&\dfrac{\partial f_m}{\partial x_m}\end{pmatrix}\ \text{— matriz jacobiana (jacobiano).}
> ```
> $`\dfrac{\partial f}{\partial x}\in C(G)`$ si $`\forall`$ elemento de la matriz $`\dfrac{\partial f}{\partial x}`$ es continuo. ([L7, diap. 6](../Fuentes/Texto/Lec07-es.md#s6))
>
> *Bloque de: [Matriz jacobiana](<../Conceptos/Matriz jacobiana.md#def>)*

> **Definición 2.3.2**
>
> Diremos que una función $`f`$ satisface **la condición de Lipschitz localmente en la variable $`x`$ en $`H`$**
> ```math
> f\in\mathrm{Lip}_{x,loc}(H),
> ```
> si $`\forall(t^0,x^0)\in H`$ existe un entorno $`U=U(t^0,x^0)`$ tal que $`f\in\mathrm{Lip}_x(U)`$. ([L7, diap. 5](../Fuentes/Texto/Lec07-es.md#s5))
>
> *Bloque de: [Condición de Lipschitz local](<../Conceptos/Condición de Lipschitz local.md#def>)*

### Teorema

> **Teorema 2.3.1**
>
> Sean $`G\subset\mathbb{R}^{m+1}_{t,x}`$, $`f:G\to\mathbb{R}^m`$. Entonces
> ```math
> \frac{\partial f}{\partial x}\in C(G)\ \Rightarrow\ f\in\mathrm{Lip}_{x,loc}(G).
> ```
> ([L7, diap. 7](../Fuentes/Texto/Lec07-es.md#s7))
>
> *Bloque de: [Criterio de lipschitzianidad local](<../Conceptos/Criterio de lipschitzianidad local.md#thm>)*

> **Corolario**
>
> Sea $`G`$ convexo y sea $`\bigl\|\frac{\partial f}{\partial x}\bigr\|\leqslant M`$ en $`G`$. Entonces $`f\in\mathrm{Lip}_x(G)`$ con constante de Lipschitz $`L=mM`$. ([L7, diap. 7](../Fuentes/Texto/Lec07-es.md#s7))
>
> *Bloque de: [Criterio de lipschitzianidad local](<../Conceptos/Criterio de lipschitzianidad local.md#cor>)*

### Demostración

<details>
<summary><b>Demostración (pizarras)</b></summary>

Tomemos $`(t_0,x_0)\in G`$, $`\overline U\subset G`$ (figura: un entorno $`U`$ del punto $`(t_0,x_0)`$ en $`G`$).
```math
\frac{\partial f}{\partial x}\in C(G)\ \Rightarrow\ \Bigl\|\frac{\partial f}{\partial x}\Bigr\|\le M\ \text{en}\ \overline U\ \Rightarrow\ \Bigl|\frac{\partial f_i}{\partial x_j}(t,x)\Bigr|\le M\quad\forall(t,x)\in\overline U.
```
Mostremos que $`U`$ puede tomarse como el entorno buscado y $`L=n\cdot M`$ (en las pizarras la dimensión se denota $`n`$). ([L7, diap. 8](../Fuentes/Texto/Lec07-es.md#s8))

Consideremos $`(t,\bar x)`$ y $`(t,\bar{\bar x})\in U`$. Comprobemos que $`|f(t,\bar x)-f(t,\bar{\bar x})|\le nM|\bar x-\bar{\bar x}|`$, es decir, mostremos que $`\forall i=1,\dots,n`$: $`|f_i(t,\bar x)-f_i(t,\bar{\bar x})|\le nM|\bar x-\bar{\bar x}|`$.

Consideremos la función escalar del argumento escalar $`s`$: $`g(s):=f_i(t,\bar x+s(\bar{\bar x}-\bar x))`$, $`s\in[0,1]`$. Es claro que $`g(0)=f_i(t,\bar x)`$, $`g(1)=f_i(t,\bar{\bar x})`$. ([L7, diap. 9](../Fuentes/Texto/Lec07-es.md#s9))
```math
|f_i(t,\bar x)-f_i(t,\bar{\bar x})|=|g(0)-g(1)|=|g(1)-g(0)|\overset{\text{fórmula de Lagrange}}{=}|g'(\theta)(1-0)|=|g'(\theta)|;
```
```math
g(s)=f_i\Bigl(t,\begin{pmatrix}\bar x_1\\ \vdots\\ \bar x_m\end{pmatrix}+s\begin{pmatrix}\bar{\bar x}_1-\bar x_1\\ \vdots\\ \bar{\bar x}_m-\bar x_m\end{pmatrix}\Bigr),\qquad
g'(s)=\sum_{j=1}^{n}\frac{\partial f_i}{\partial x_j}(\bar{\bar x}_j-\bar x_j)
```
```math
\Rightarrow\ |g'(s)|\le n\cdot M|\bar{\bar x}-\bar x|\ \Rightarrow\ |g(1)-g(0)|\le nM|\bar{\bar x}-\bar x|.\ ∎
```
([L7, diap. 10](../Fuentes/Texto/Lec07-es.md#s10))

*Bloque de: [Criterio de lipschitzianidad local](<../Conceptos/Criterio de lipschitzianidad local.md#proof>)*

</details>

## Esquema de la respuesta (qué decir, por orden)

1. La matriz jacobiana y su continuidad.
2. El enunciado del teorema 2.3.1 y el corolario.
3. El entorno $`\overline U\subset G`$, la cota $`M`$ de las derivadas.
4. La función auxiliar $`g(s)`$ en un segmento, la fórmula de Lagrange.
5. La estimación $`|g'(s)|\le nM|\bar{\bar x}-\bar x|`$ ⇒ la constante $`L=nM`$.

## Qué más pueden preguntar

- Un recordatorio sobre la matriz jacobiana ([L7, diap. 6](../Fuentes/Texto/Lec07-es.md#s6)).
- Esta condición aparece en el teorema de existencia y unicidad 2.5.2 ([L10, diap. 8](../Fuentes/Texto/Lec10-es.md#s8)).

## Errores típicos

- Pese al título de la diapositiva, el teorema 2.3.1 es solo una condición suficiente («⇒») ⟦S-L07P07⟧ ([L7, diap. 7](../Fuentes/Texto/Lec07-es.md#s7)).
- La diapositiva pone $`L=mM`$ y las pizarras $`L=nM`$: es la misma dimensión denotada con letras distintas ([L7, diap. 8](../Fuentes/Texto/Lec07-es.md#s8)).

## Preguntas relacionadas

- [Q23 Condición de Lipschitz y condición de Lipschitz local](<Q23 Condición de Lipschitz y condición de Lipschitz local.md>) — La condición de Lipschitz. La condición de Lipschitz local.
- [Q25 Teorema de las funciones lipschitzianas en compactos](<Q25 Teorema de las funciones lipschitzianas en compactos.md>) — Teorema de las funciones lipschitzianas en compactos.
- [Q34 Teorema de existencia y unicidad](<Q34 Teorema de existencia y unicidad.md>) — Teorema de existencia y unicidad.

## Tarjetas

#flashcards/ode

- **¿Teorema 2.3.1 de lipschitzianidad local?** — $`\frac{\partial f}{\partial x}\in C(G)`$ ⇒ $`f\in\mathrm{Lip}_{x,loc}(G)`$ ([L7, diap. 7](../Fuentes/Texto/Lec07-es.md#s7))
- **¿Constante de Lipschitz en el corolario del teorema 2.3.1?** — $`L=mM`$ para $`G`$ convexo y $`\|\partial f/\partial x\|\le M`$ ([L7, diap. 7](../Fuentes/Texto/Lec07-es.md#s7))

## Fuentes

- [L7, diap. 5](../Fuentes/Texto/Lec07-es.md#s5) · [transcripción Lec07, diapositiva 5](../Fuentes/Texto/Lec07-es.md#s5)
- [L7, diap. 6](../Fuentes/Texto/Lec07-es.md#s6) · [transcripción Lec07, diapositiva 6](../Fuentes/Texto/Lec07-es.md#s6)
- [L7, diap. 7](../Fuentes/Texto/Lec07-es.md#s7) · [transcripción Lec07, diapositiva 7](../Fuentes/Texto/Lec07-es.md#s7)
- [L7, diap. 8](../Fuentes/Texto/Lec07-es.md#s8) · [transcripción Lec07, diapositiva 8](../Fuentes/Texto/Lec07-es.md#s8)
- [L7, diap. 9](../Fuentes/Texto/Lec07-es.md#s9) · [transcripción Lec07, diapositiva 9](../Fuentes/Texto/Lec07-es.md#s9)
- [L7, diap. 10](../Fuentes/Texto/Lec07-es.md#s10) · [transcripción Lec07, diapositiva 10](../Fuentes/Texto/Lec07-es.md#s10)
- [L10, diap. 8](../Fuentes/Texto/Lec10-es.md#s8) · [transcripción Lec10, diapositiva 8](../Fuentes/Texto/Lec10-es.md#s8)

Notas: [Matriz jacobiana](<../Conceptos/Matriz jacobiana.md>), [Condición de Lipschitz local](<../Conceptos/Condición de Lipschitz local.md>), [Criterio de lipschitzianidad local](<../Conceptos/Criterio de lipschitzianidad local.md>)
