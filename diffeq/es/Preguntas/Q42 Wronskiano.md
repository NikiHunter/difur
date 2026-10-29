---
type: exam-question
id: Q42
number: 42
original: "Определитель Вронского."
topic: "[[Wronskiano]]"
tags: [exam, ode/linear-homogeneous]
sources: ["[[Lec12.pdf#page=6]]", "[[Lec12-es#^s6]]", "[[Lec12.pdf#page=7]]", "[[Lec12-es#^s7]]", "[[Lec12.pdf#page=8]]", "[[Lec12-es#^s8]]", "[[Lec15.pdf#page=12]]", "[[Lec15-es#^s12]]", "[[Lec16.pdf#page=13]]", "[[Lec16-es#^s13]]"]
prereqs: ["[[Dependencia lineal de funciones]]", "[[Wronskiano]]"]
status: draft
confidence: high
time_to_answer: "3 min"
---
# Q42. El determinante de Wronski.

> [!abstract] Respuesta en 30 segundos
> Para $n$ soluciones $x_1,\dots,x_n$ de una EDLH-$n$, el wronskiano es la función escalar $\mathcal W(t)$, el determinante de la matriz cuya primera fila es $x_1(t),\dots,x_n(t)$ y cuyas filas siguientes son sus derivadas hasta el orden $n-1$ ([[Lec12.pdf#page=7|L12, diap. 7]]). El wronskiano sirve para comprobar la dependencia lineal de las soluciones (teorema 3.2.2) ([[Lec12.pdf#page=8|L12, diap. 8]]).

## Respuesta detallada

### Definiciones

![[Dependencia lineal de funciones#^def]]

![[Wronskiano#^def]]

## Esquema de la respuesta (qué decir, por orden)

1. Dependencia e independencia lineal de funciones en $(a,b)$.
2. La definición 3.2.1 del wronskiano.
3. Para qué: el criterio de dependencia lineal de soluciones (teorema 3.2.2).

## Qué más pueden preguntar

- No confundirlo con el determinante $W(t)$ de un sistema de soluciones de un sistema lineal: «¡¡¡No confundir!!!» ([[Lec15.pdf#page=12|L15, diap. 12]]).
- La fórmula de Liouville para el wronskiano de una EDLH-$n$ ([[Lec16.pdf#page=13|L16, diap. 13]]).

## Errores típicos

- Las filas del wronskiano contienen derivadas hasta el orden $(n-1)$, no hasta el orden $n$ ([[Lec12.pdf#page=7|L12, diap. 7]]).
- La dependencia lineal es la existencia de un conjunto $c_i$ con $|c_1|+\dots+|c_n|\neq0$ ([[Lec12.pdf#page=6|L12, diap. 6]]).

## Preguntas relacionadas

- [[Q43 Teorema de las propiedades del wronskiano]] — Teorema de las propiedades del determinante de Wronski.
- [[Q44 Sistema fundamental de soluciones y el teorema de su existencia]] — Sistema fundamental de soluciones. Teorema de existencia de un SFS.
- [[Q63 Fórmula de Ostrogradski–Liouville]] — La fórmula de Ostrogradski–Liouville.

## Tarjetas

#flashcards/ode

¿Determinante de Wronski de $n$ soluciones de una EDLH-$n$?::$\mathcal W(t)=\det$ de la matriz con filas $(x_1,\dots,x_n)$, $(x_1',\dots,x_n')$, …, $(x_1^{(n-1)},\dots,x_n^{(n-1)})$ ([[Lec12.pdf#page=7|L12, diap. 7]])

## Fuentes

- [[Lec12.pdf#page=6|L12, diap. 6]] · [[Lec12-es#^s6|transcripción Lec12, diapositiva 6]]
- [[Lec12.pdf#page=7|L12, diap. 7]] · [[Lec12-es#^s7|transcripción Lec12, diapositiva 7]]
- [[Lec12.pdf#page=8|L12, diap. 8]] · [[Lec12-es#^s8|transcripción Lec12, diapositiva 8]]
- [[Lec15.pdf#page=12|L15, diap. 12]] · [[Lec15-es#^s12|transcripción Lec15, diapositiva 12]]
- [[Lec16.pdf#page=13|L16, diap. 13]] · [[Lec16-es#^s13|transcripción Lec16, diapositiva 13]]

Notas: [[Dependencia lineal de funciones]], [[Wronskiano]]
