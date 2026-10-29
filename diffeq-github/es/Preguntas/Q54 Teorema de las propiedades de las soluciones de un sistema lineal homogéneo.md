---
id: Q54
type: exam-question
number: 54
original: Теорема о свойствах решений линейной однородной системы.
status: draft
confidence: high
time_to_answer: 8 min
tags:
- exam
- ode/linear-systems
---
# Q54. Teorema de las propiedades de las soluciones de un sistema lineal homogéneo.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q54 Teorema de las propiedades de las soluciones de un sistema lineal homogéneo.md`](<../../../diffeq/es/Preguntas/Q54 Teorema de las propiedades de las soluciones de un sistema lineal homogéneo.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Para soluciones $`x_1,\dots,x_n`$ de un sistema homogéneo en $`\mathbb{R}^n`$ $`W(t)=\det(x_1(t),\dots,x_n(t))`$; teorema 4.2.2: son equivalentes la dependencia lineal en $`(a,b)`$, $`W\equiv0`$ y $`W(t_0)=0`$ en un punto ([L15, diap. 11](../Fuentes/Texto/Lec15-es.md#s11)); el corolario dice lo mismo para la independencia y $`W\neq0`$ ([L15, diap. 15](../Fuentes/Texto/Lec15-es.md#s15)). (3)⇒(1): de $`W(t_0)=0`$ se obtiene $`C^*\neq0`$ con $`\sum c_i^*x_i(t_0)=0`$, y una solución que se anula en $`t_0`$ es idénticamente nula por la unicidad ⟦M-L15P14⟧ ([L15, diap. 14](../Fuentes/Texto/Lec15-es.md#s14), [diap. 7](../Fuentes/Texto/Lec15-es.md#s7)).

## Respuesta detallada

### Definiciones

> **Definición 4.2.1**
>
> Las funciones vectoriales $`x_1(t),\dots,x_m(t)`$ se llaman **linealmente dependientes** en $`(a,b)`$ si $`\exists\,c_1,\dots,c_m\in\mathbb{R}`$ tales que
> ```math
> c_1x_1(t)+\dots+c_mx_m(t)\equiv0\quad\forall t\in(a,b),\qquad|c_1|+\dots+|c_m|\neq0.
> ```
> Las funciones vectoriales $`x_1(t),\dots,x_m(t)`$ se llaman **linealmente independientes** en $`(a,b)`$ si no son linealmente dependientes. ([L15, diap. 10](../Fuentes/Texto/Lec15-es.md#s10))
>
> *Bloque de: [Dependencia lineal de funciones vectoriales](<../Conceptos/Dependencia lineal de funciones vectoriales.md#def>)*

> **Definición 4.2.2**
>
> Sean $`x_1(t),\dots,x_n(t)`$ soluciones de un sistema lineal homogéneo en $`\mathbb{R}^n`$.
> ```math
> W(t):=\det(x_1(t),\dots,x_n(t)).
> ```
> ([L15, diap. 11](../Fuentes/Texto/Lec15-es.md#s11))
>
> *Bloque de: [Determinante de soluciones de un sistema lineal homogéneo](<../Conceptos/Determinante de soluciones de un sistema lineal homogéneo.md#def>)*

### Teorema

> **Teorema 4.2.2**
>
> Los tres enunciados siguientes son equivalentes.
> 1. $`x_1(t),\dots,x_n(t)`$ son linealmente dependientes en $`(a,b)`$;
> 2. $`W(t)\equiv0`$ $`\forall t\in(a,b)`$;
> 3. $`\exists\,t_0\in(a,b)`$ tal que $`W(t_0)=0`$.
>
> ([L15, diap. 11](../Fuentes/Texto/Lec15-es.md#s11))
>
> *Bloque de: [Teorema de las propiedades de las soluciones de un sistema lineal homogéneo](<../Conceptos/Teorema de las propiedades de las soluciones de un sistema lineal homogéneo.md#thm>)*

> **Corolario**
>
> Los tres enunciados siguientes son equivalentes.
> 1. $`x_1(t),\dots,x_n(t)`$ son linealmente independientes en $`(a,b)`$;
> 2. $`W(t)\neq0`$ $`\forall t\in(a,b)`$;
> 3. $`\exists\,t_0\in(a,b)`$ tal que $`W(t_0)\neq0`$.
>
> ([L15, diap. 15](../Fuentes/Texto/Lec15-es.md#s15))
>
> *Bloque de: [Teorema de las propiedades de las soluciones de un sistema lineal homogéneo](<../Conceptos/Teorema de las propiedades de las soluciones de un sistema lineal homogéneo.md#cor>)*

### Demostración

<details>
<summary><b>Demostración (pizarras): ① ⇒ ② ⇒ ③ ⇒ ①, «② ⇒ ③ es evidente»</b></summary>

Denotemos por $`X(t)=(x_1(t)\ \dots\ x_n(t))`$ la matriz de columnas $`x_i(t)`$ (en la pizarra se denota $`x(t)`$ y se escribe como una columna — ⟦A-L15P13⟧).

**① ⇒ ②.** $`x_1(t),\dots,x_n(t)`$ son linealmente dependientes $`\Rightarrow`$ $`\exists\,C_1,\dots,C_n`$: $`|C_1|+\dots+|C_n|\neq0`$,
```math
c_1x_1(t)+\dots+c_nx_n(t)=0\ \Updownarrow\ X(t)\cdot C=0,\quad C=\begin{pmatrix}c_1\\ \vdots\\ c_n\end{pmatrix}\ \Rightarrow\ \det X(t)=W(t)=0.
```
**③ ⇒ ①.** $`\exists\,t_0\in(a,b)`$: $`W(t_0)=0`$ $`\Downarrow`$ ([L15, diap. 13](../Fuentes/Texto/Lec15-es.md#s13)) consideremos $`X(t_0)\cdot C=0`$, $`C\in\mathbb{R}^n`$:
```math
\det X(t_0)=W(t_0)=0\ \Rightarrow\ \exists\,C^*=\begin{pmatrix}c_1^*\\ \vdots\\ c_n^*\end{pmatrix}\neq0:\ X(t_0)\cdot C^*=0.
```
¡Pero! $`X(t_0)\cdot C^*=c_1^*x_1(t_0)+c_2^*x_2(t_0)+\dots+c_n^*x_n(t_0)=0`$, $`C^*\neq0`$.

*Paso omitido en la pizarra* ⟦M-L15P14⟧: $`y(t):=c_1^*x_1(t)+\dots+c_n^*x_n(t)`$ es solución del sistema homogéneo ([teorema 4.2.1](<../Conceptos/Teorema del conjunto de soluciones de un sistema lineal homogéneo.md>)), y $`y(t_0)=0`$; la función nula también es solución con el mismo valor en $`t_0`$; por el corolario del [teorema 4.1.1](<../Conceptos/Teorema de existencia y unicidad para sistemas lineales.md>) $`y(t)\equiv0`$ en $`(a,b)`$.

$`\Rightarrow`$ $`x_1(t),x_2(t),\dots,x_n(t)`$ son linealmente dependientes. ∎ ([L15, diap. 14](../Fuentes/Texto/Lec15-es.md#s14), [diap. 7](../Fuentes/Texto/Lec15-es.md#s7))

*Bloque de: [Teorema de las propiedades de las soluciones de un sistema lineal homogéneo](<../Conceptos/Teorema de las propiedades de las soluciones de un sistema lineal homogéneo.md#proof>)*

</details>

## Esquema de la respuesta (qué decir, por orden)

1. Las definiciones 4.2.1 y 4.2.2.
2. El enunciado del teorema 4.2.2; el esquema ① ⇒ ② ⇒ ③ ⇒ ①.
3. ① ⇒ ②: $`X(t)C=0`$ con $`C\neq0`$ ⇒ $`\det X=0`$.
4. ③ ⇒ ①: $`C^*\neq0`$ en el punto $`t_0`$ y la unicidad (el paso omitido en la pizarra).
5. El corolario.

## Qué más pueden preguntar

- No confundir el $`W`$ de un sistema con el wronskiano $`\mathcal W`$ de una ecuación: «¡¡¡No confundir!!!» ([L15, diap. 12](../Fuentes/Texto/Lec15-es.md#s12)).
- El análogo para una EDLH-$`n`$ es el teorema 3.2.2 ([L12, diap. 8](../Fuentes/Texto/Lec12-es.md#s8)).

## Errores típicos

- En la pizarra la matriz $`(x_1\ \dots\ x_n)`$ se escribe como una columna con la misma letra $`x(t)`$ ⟦A-L15P13⟧ ([L15, diap. 13](../Fuentes/Texto/Lec15-es.md#s13)).
- El paso «igualdad en un punto ⇒ identidad» se omite en la pizarra: en la respuesta hay que remitir al corolario del teorema 4.1.1 ⟦M-L15P14⟧ ([L15, diap. 14](../Fuentes/Texto/Lec15-es.md#s14)).

## Preguntas relacionadas

- [Q53 Teorema del conjunto de soluciones de un sistema lineal homogéneo](<Q53 Teorema del conjunto de soluciones de un sistema lineal homogéneo.md>) — Teorema del conjunto de soluciones de un sistema lineal homogéneo.
- [Q55 Existencia de una matriz fundamental](<Q55 Existencia de una matriz fundamental.md>) — Existencia de una matriz fundamental.
- [Q43 Teorema de las propiedades del wronskiano](<Q43 Teorema de las propiedades del wronskiano.md>) — Teorema de las propiedades del determinante de Wronski.

## Tarjetas

#flashcards/ode

- **¿Teorema 4.2.2 para soluciones de un sistema homogéneo?** — Linealmente dependientes ⇔ $`W\equiv0`$ ⇔ $`W(t_0)=0`$ en un punto, $`W=\det(x_1,\dots,x_n)`$ ([L15, diap. 11](../Fuentes/Texto/Lec15-es.md#s11))

## Fuentes

- [L12, diap. 8](../Fuentes/Texto/Lec12-es.md#s8) · [transcripción Lec12, diapositiva 8](../Fuentes/Texto/Lec12-es.md#s8)
- [L15, diap. 7](../Fuentes/Texto/Lec15-es.md#s7) · [transcripción Lec15, diapositiva 7](../Fuentes/Texto/Lec15-es.md#s7)
- [L15, diap. 10](../Fuentes/Texto/Lec15-es.md#s10) · [transcripción Lec15, diapositiva 10](../Fuentes/Texto/Lec15-es.md#s10)
- [L15, diap. 11](../Fuentes/Texto/Lec15-es.md#s11) · [transcripción Lec15, diapositiva 11](../Fuentes/Texto/Lec15-es.md#s11)
- [L15, diap. 12](../Fuentes/Texto/Lec15-es.md#s12) · [transcripción Lec15, diapositiva 12](../Fuentes/Texto/Lec15-es.md#s12)
- [L15, diap. 13](../Fuentes/Texto/Lec15-es.md#s13) · [transcripción Lec15, diapositiva 13](../Fuentes/Texto/Lec15-es.md#s13)
- [L15, diap. 14](../Fuentes/Texto/Lec15-es.md#s14) · [transcripción Lec15, diapositiva 14](../Fuentes/Texto/Lec15-es.md#s14)
- [L15, diap. 15](../Fuentes/Texto/Lec15-es.md#s15) · [transcripción Lec15, diapositiva 15](../Fuentes/Texto/Lec15-es.md#s15)

Notas: [Dependencia lineal de funciones vectoriales](<../Conceptos/Dependencia lineal de funciones vectoriales.md>), [Determinante de soluciones de un sistema lineal homogéneo](<../Conceptos/Determinante de soluciones de un sistema lineal homogéneo.md>), [Teorema de las propiedades de las soluciones de un sistema lineal homogéneo](<../Conceptos/Teorema de las propiedades de las soluciones de un sistema lineal homogéneo.md>)
