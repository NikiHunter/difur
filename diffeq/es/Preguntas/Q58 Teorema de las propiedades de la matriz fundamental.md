---
type: exam-question
id: Q58
number: 58
original: "Теорема о свойствах фундаментальной матрицы."
topic: "[[Teorema de las propiedades de la matriz fundamental]]"
tags: [exam, ode/linear-systems]
sources: ["[[Lec15.pdf#page=15]]", "[[Lec15-es#^s15]]", "[[Lec15.pdf#page=16]]", "[[Lec15-es#^s16]]", "[[Lec15.pdf#page=23]]", "[[Lec15-es#^s23]]", "[[Lec15.pdf#page=26]]", "[[Lec15-es#^s26]]", "[[Lec16.pdf#page=5]]", "[[Lec16-es#^s5]]"]
prereqs: ["[[Matriz fundamental]]", "[[Teorema de las propiedades de la matriz fundamental]]", "[[Teorema de las propiedades de las soluciones de un sistema lineal homogéneo]]"]
status: draft
confidence: medium
time_to_answer: "3 min"
---
# Q58. Teorema de las propiedades de la matriz fundamental.

> [!abstract] Respuesta en 30 segundos
> Teorema 4.2.6: si $\Phi$ es una matriz fundamental del sistema $\frac{dx}{dt}=\mathbb{P}(t)x$, entonces $\frac{d\Phi}{dt}=\mathbb{P}(t)\Phi$; la demostración es columna a columna: $\frac{d\varphi_i}{dt}=\mathbb{P}\varphi_i$ ([[Lec15.pdf#page=23|L15, diap. 23]]). Además, $\det\Phi(t)=W(t)\neq0$ para todo $t$ (corolario del teorema 4.2.2) ([[Lec15.pdf#page=15|L15, diap. 15]]).

## Respuesta detallada

### Definiciones

![[Matriz fundamental#^def]]

### Teorema

![[Teorema de las propiedades de la matriz fundamental#^thm]]

![[Teorema de las propiedades de las soluciones de un sistema lineal homogéneo#^cor]]

### Demostración

![[Teorema de las propiedades de la matriz fundamental#^proof]]

## Esquema de la respuesta (qué decir, por orden)

1. La definición de matriz fundamental.
2. Teorema 4.2.6: la ecuación matricial.
3. La demostración columna a columna.
4. No degeneración de $\Phi(t)$.

## Qué más pueden preguntar

- Se usa en el método de Lagrange para sistemas ([[Lec15.pdf#page=26|L15, diap. 26]]).
- La fórmula de Ostrogradski–Liouville para $\det\Phi$ ([[Lec16.pdf#page=5|L16, diap. 5]]).

## Errores típicos

- Las «propiedades de la matriz fundamental» en las diapositivas son el teorema 4.2.6 de la ecuación matricial; la no degeneración procede del corolario del teorema 4.2.2 ([[Lec15.pdf#page=23|L15, diap. 23]], [[Lec15.pdf#page=15|diap. 15]]).

## Preguntas relacionadas

- [[Q57 Forma general de una matriz fundamental]] — Forma general de una matriz fundamental.
- [[Q60 Justificación del método de Lagrange para sistemas lineales]] — Justificación del método de Lagrange para sistemas lineales (método de variación de la constante arbitraria).
- [[Q63 Fórmula de Ostrogradski–Liouville]] — La fórmula de Ostrogradski–Liouville.

## Tarjetas

#flashcards/ode

¿Teorema 4.2.6?::$\Phi$ es una matriz fundamental ⇒ $\frac{d\Phi}{dt}=\mathbb{P}(t)\Phi$ ([[Lec15.pdf#page=23|L15, diap. 23]])

## Fuentes

- [[Lec15.pdf#page=15|L15, diap. 15]] · [[Lec15-es#^s15|transcripción Lec15, diapositiva 15]]
- [[Lec15.pdf#page=16|L15, diap. 16]] · [[Lec15-es#^s16|transcripción Lec15, diapositiva 16]]
- [[Lec15.pdf#page=23|L15, diap. 23]] · [[Lec15-es#^s23|transcripción Lec15, diapositiva 23]]
- [[Lec15.pdf#page=26|L15, diap. 26]] · [[Lec15-es#^s26|transcripción Lec15, diapositiva 26]]
- [[Lec16.pdf#page=5|L16, diap. 5]] · [[Lec16-es#^s5|transcripción Lec16, diapositiva 5]]

Notas: [[Matriz fundamental]], [[Teorema de las propiedades de la matriz fundamental]], [[Teorema de las propiedades de las soluciones de un sistema lineal homogéneo]]
