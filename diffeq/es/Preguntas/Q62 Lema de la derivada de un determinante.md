---
type: exam-question
id: Q62
number: 62
original: "Лемма о дифференцировании определителя."
topic: "[[Lema de la derivada de un determinante]]"
tags: [exam, ode/liouville]
sources: ["[[Lec16.pdf#page=6]]", "[[Lec16-es#^s6]]", "[[Lec16.pdf#page=7]]", "[[Lec16-es#^s7]]", "[[Lec16.pdf#page=8]]", "[[Lec16-es#^s8]]"]
prereqs: ["[[Lema de la derivada de un determinante]]"]
status: draft
confidence: medium
time_to_answer: "3 min"
---
# Q62. Lema de la derivada de un determinante.

> [!abstract] Respuesta en 30 segundos
> Lema 4.5.1: la derivada del determinante $\Delta(t)=\det(a_{ij}(t))$ es la suma de $n$ determinantes, en el $k$-ésimo de los cuales se deriva la fila $k$-ésima ([[Lec16.pdf#page=6|L16, diap. 6]]). Demostración: $\Delta=\sum(-1)^{\sigma}a_{1i_1}\cdots a_{ni_n}$, y la derivada de cada producto es una suma de $n$ términos, en cada uno de los cuales se deriva un factor ([[Lec16.pdf#page=7|L16, diap. 7]]).

## Respuesta detallada

### Teorema

![[Lema de la derivada de un determinante#^thm]]

### Demostración

![[Lema de la derivada de un determinante#^proof]]

> [!gap] El último paso
> La pizarra no dice explícitamente que los grupos de términos son los desarrollos de determinantes con una fila derivada ([[Lec16.pdf#page=7|L16, diap. 7]]).

## Esquema de la respuesta (qué decir, por orden)

1. Un determinante $\Delta(t)$ con elementos funcionales.
2. El enunciado del lema 4.5.1.
3. Desarrollo por permutaciones y derivación de productos.
4. Reagrupación de los términos.

## Qué más pueden preguntar

- Aplicación: la demostración de la fórmula de Ostrogradski–Liouville ([[Lec16.pdf#page=8|L16, diap. 8]]).

## Errores típicos

- En cada término se deriva una fila, no todo el determinante a la vez ([[Lec16.pdf#page=6|L16, diap. 6]]).

## Preguntas relacionadas

- [[Q63 Fórmula de Ostrogradski–Liouville]] — La fórmula de Ostrogradski–Liouville.
- [[Q58 Teorema de las propiedades de la matriz fundamental]] — Teorema de las propiedades de la matriz fundamental.

## Tarjetas

#flashcards/ode

¿Lema 4.5.1 de la derivada de un determinante?::$\Delta'(t)$ = la suma de $n$ determinantes, en el $k$-ésimo de los cuales se deriva la fila $k$-ésima ([[Lec16.pdf#page=6|L16, diap. 6]])

## Fuentes

- [[Lec16.pdf#page=6|L16, diap. 6]] · [[Lec16-es#^s6|transcripción Lec16, diapositiva 6]]
- [[Lec16.pdf#page=7|L16, diap. 7]] · [[Lec16-es#^s7|transcripción Lec16, diapositiva 7]]
- [[Lec16.pdf#page=8|L16, diap. 8]] · [[Lec16-es#^s8|transcripción Lec16, diapositiva 8]]

Notas: [[Lema de la derivada de un determinante]]
