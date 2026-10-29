---
id: Q42
type: exam-question
number: 42
original: Определитель Вронского.
status: draft
confidence: high
time_to_answer: 3 min
tags:
- exam
- ode/linear-homogeneous
---
# Q42. El determinante de Wronski.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q42 Wronskiano.md`](<../../../diffeq/es/Preguntas/Q42 Wronskiano.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Para $`n`$ soluciones $`x_1,\dots,x_n`$ de una EDLH-$`n`$, el wronskiano es la función escalar $`\mathcal W(t)`$, el determinante de la matriz cuya primera fila es $`x_1(t),\dots,x_n(t)`$ y cuyas filas siguientes son sus derivadas hasta el orden $`n-1`$ ([L12, diap. 7](../Fuentes/Texto/Lec12-es.md#s7)). El wronskiano sirve para comprobar la dependencia lineal de las soluciones (teorema 3.2.2) ([L12, diap. 8](../Fuentes/Texto/Lec12-es.md#s8)).

## Respuesta detallada

### Definiciones

> **Independencia y dependencia lineal (pizarra)**
>
> **Independencia lineal** de $`x_1(t),x_2(t),\dots,x_n(t)`$ en $`(a,b)`$:
> ```math
> c_1x_1(t)+c_2x_2(t)+\dots+c_nx_n(t)\equiv0\ \text{en}\ (a,b)\ \Rightarrow\ c_1=c_2=\dots=c_n=0.
> ```
> **Dependencia lineal** de $`x_1(t),\dots,x_n(t)`$ en $`(a,b)`$ si $`\exists\,c_1,\dots,c_n`$ tales que
> ```math
> |c_1|+|c_2|+\dots+|c_n|\neq0\quad\text{y}\quad c_1x_1(t)+c_2x_2(t)+\dots+c_nx_n(t)\equiv0\ \text{en}\ (a,b).
> ```
> ([L12, diap. 6](../Fuentes/Texto/Lec12-es.md#s6))
>
> *Bloque de: [Dependencia lineal de funciones](<../Conceptos/Dependencia lineal de funciones.md#def>)*

> **Definición 3.2.1**
>
> La función escalar
> ```math
> \mathcal{W}(t):=\begin{vmatrix}x_1(t)&\dots&x_n(t)\\ x_1'(t)&\dots&x_n'(t)\\ \vdots&\vdots&\vdots\\ x_1^{(n-1)}(t)&\dots&x_n^{(n-1)}(t)\end{vmatrix}
> ```
> se llama **determinante de Wronski** o **wronskiano** de nuestro sistema de ecuaciones. ([L12, diap. 7](../Fuentes/Texto/Lec12-es.md#s7))
>
> *Bloque de: [Wronskiano](../Conceptos/Wronskiano.md#def)*

## Esquema de la respuesta (qué decir, por orden)

1. Dependencia e independencia lineal de funciones en $`(a,b)`$.
2. La definición 3.2.1 del wronskiano.
3. Para qué: el criterio de dependencia lineal de soluciones (teorema 3.2.2).

## Qué más pueden preguntar

- No confundirlo con el determinante $`W(t)`$ de un sistema de soluciones de un sistema lineal: «¡¡¡No confundir!!!» ([L15, diap. 12](../Fuentes/Texto/Lec15-es.md#s12)).
- La fórmula de Liouville para el wronskiano de una EDLH-$`n`$ ([L16, diap. 13](../Fuentes/Texto/Lec16-es.md#s13)).

## Errores típicos

- Las filas del wronskiano contienen derivadas hasta el orden $`(n-1)`$, no hasta el orden $`n`$ ([L12, diap. 7](../Fuentes/Texto/Lec12-es.md#s7)).
- La dependencia lineal es la existencia de un conjunto $`c_i`$ con $`|c_1|+\dots+|c_n|\neq0`$ ([L12, diap. 6](../Fuentes/Texto/Lec12-es.md#s6)).

## Preguntas relacionadas

- [Q43 Teorema de las propiedades del wronskiano](<Q43 Teorema de las propiedades del wronskiano.md>) — Teorema de las propiedades del determinante de Wronski.
- [Q44 Sistema fundamental de soluciones y el teorema de su existencia](<Q44 Sistema fundamental de soluciones y el teorema de su existencia.md>) — Sistema fundamental de soluciones. Teorema de existencia de un SFS.
- [Q63 Fórmula de Ostrogradski–Liouville](<Q63 Fórmula de Ostrogradski–Liouville.md>) — La fórmula de Ostrogradski–Liouville.

## Tarjetas

#flashcards/ode

- **¿Determinante de Wronski de $`n`$ soluciones de una EDLH-$`n`$?** — $`\mathcal W(t)=\det`$ de la matriz con filas $`(x_1,\dots,x_n)`$, $`(x_1',\dots,x_n')`$, …, $`(x_1^{(n-1)},\dots,x_n^{(n-1)})`$ ([L12, diap. 7](../Fuentes/Texto/Lec12-es.md#s7))

## Fuentes

- [L12, diap. 6](../Fuentes/Texto/Lec12-es.md#s6) · [transcripción Lec12, diapositiva 6](../Fuentes/Texto/Lec12-es.md#s6)
- [L12, diap. 7](../Fuentes/Texto/Lec12-es.md#s7) · [transcripción Lec12, diapositiva 7](../Fuentes/Texto/Lec12-es.md#s7)
- [L12, diap. 8](../Fuentes/Texto/Lec12-es.md#s8) · [transcripción Lec12, diapositiva 8](../Fuentes/Texto/Lec12-es.md#s8)
- [L15, diap. 12](../Fuentes/Texto/Lec15-es.md#s12) · [transcripción Lec15, diapositiva 12](../Fuentes/Texto/Lec15-es.md#s12)
- [L16, diap. 13](../Fuentes/Texto/Lec16-es.md#s13) · [transcripción Lec16, diapositiva 13](../Fuentes/Texto/Lec16-es.md#s13)

Notas: [Dependencia lineal de funciones](<../Conceptos/Dependencia lineal de funciones.md>), [Wronskiano](../Conceptos/Wronskiano.md)
