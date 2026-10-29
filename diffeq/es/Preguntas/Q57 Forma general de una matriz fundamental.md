---
type: exam-question
id: Q57
number: 57
original: "Общий вид фундаментальной матрицы."
topic: "[[Teorema de la forma general de una matriz fundamental]]"
tags: [exam, ode/linear-systems]
sources: ["[[Lec15.pdf#page=20]]", "[[Lec15-es#^s20]]", "[[Lec15.pdf#page=21]]", "[[Lec15-es#^s21]]", "[[Lec15.pdf#page=22]]", "[[Lec15-es#^s22]]", "[[Lec15.pdf#page=34]]", "[[Lec15-es#^s34]]"]
prereqs: ["[[Teorema de la forma general de una matriz fundamental]]"]
status: draft
confidence: high
time_to_answer: "5 min"
---
# Q57. Forma general de una matriz fundamental.

> [!abstract] Respuesta en 30 segundos
> Teorema 4.2.5: todas las matrices fundamentales son $\Phi(t)\mathbb{A}$, donde $\mathbb{A}$ es una matriz constante $n\times n$ con $\det\mathbb{A}\neq0$ ([[Lec15.pdf#page=20|L15, diap. 20]]). ①: por el teorema 4.2.4 las columnas de otra matriz fundamental $\Phi_1$ son $\Phi c_i$, es decir, $\Phi_1=\Phi\tilde C$ y $\det\tilde C\neq0$ ([[Lec15.pdf#page=21|L15, diap. 21]]); ②: las columnas de $\Phi\mathbb{A}$ son combinaciones lineales de soluciones, y $\det(\Phi\mathbb{A})=\det\Phi\det\mathbb{A}\neq0$ ([[Lec15.pdf#page=22|L15, diap. 22]]).

## Respuesta detallada

### Teorema

![[Teorema de la forma general de una matriz fundamental#^thm]]

### Demostración

![[Teorema de la forma general de una matriz fundamental#^proof]]

## Esquema de la respuesta (qué decir, por orden)

1. El enunciado del teorema 4.2.5.
2. ① Toda $\Phi_1=\Phi\tilde C$ fundamental (teorema 4.2.4), $\det\tilde C\neq0$.
3. ② Toda $\Phi\mathbb{A}$ con $\det\mathbb{A}\neq0$ es fundamental.

## Qué más pueden preguntar

- Aplicación: la justificación de la matriz fundamental real ([[Lec15.pdf#page=34|L15, diap. 34]]).

## Errores típicos

- Hacen falta las dos inclusiones: toda matriz fundamental tiene la forma $\Phi\tilde C$, y toda $\Phi\mathbb{A}$ con $\det\mathbb{A}\neq0$ es fundamental ([[Lec15.pdf#page=21|L15, diap. 21]], [[Lec15.pdf#page=22|diap. 22]]).
- La matriz $\mathbb{A}$ es constante ([[Lec15.pdf#page=20|L15, diap. 20]]).

## Preguntas relacionadas

- [[Q56 Solución general de un sistema lineal homogéneo]] — Solución general de un sistema lineal homogéneo.
- [[Q58 Teorema de las propiedades de la matriz fundamental]] — Teorema de las propiedades de la matriz fundamental.
- [[Q61 Justificación del método de Euler para sistemas lineales]] — Justificación del método de Euler para sistemas lineales.

## Tarjetas

#flashcards/ode

¿Forma general de una matriz fundamental (teorema 4.2.5)?::$\Phi(t)\mathbb{A}$, $\mathbb{A}$ es una matriz constante $n\times n$, $\det\mathbb{A}\neq0$ ([[Lec15.pdf#page=20|L15, diap. 20]])

## Fuentes

- [[Lec15.pdf#page=20|L15, diap. 20]] · [[Lec15-es#^s20|transcripción Lec15, diapositiva 20]]
- [[Lec15.pdf#page=21|L15, diap. 21]] · [[Lec15-es#^s21|transcripción Lec15, diapositiva 21]]
- [[Lec15.pdf#page=22|L15, diap. 22]] · [[Lec15-es#^s22|transcripción Lec15, diapositiva 22]]
- [[Lec15.pdf#page=34|L15, diap. 34]] · [[Lec15-es#^s34|transcripción Lec15, diapositiva 34]]

Notas: [[Teorema de la forma general de una matriz fundamental]]
