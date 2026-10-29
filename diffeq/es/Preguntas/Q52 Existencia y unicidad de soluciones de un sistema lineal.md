---
type: exam-question
id: Q52
number: 52
original: "Существование и единственность решений линейной системы дифференциальных уравнений."
topic: "[[Teorema de existencia y unicidad para sistemas lineales]]"
tags: [exam, ode/linear-systems]
sources: ["[[Lec11b.pdf#page=11]]", "[[Lec11b-es#^s11]]", "[[Lec15.pdf#page=5]]", "[[Lec15-es#^s5]]", "[[Lec15.pdf#page=6]]", "[[Lec15-es#^s6]]", "[[Lec15.pdf#page=7]]", "[[Lec15-es#^s7]]", "[[Lec15.pdf#page=14]]", "[[Lec15-es#^s14]]", "[[Lec15.pdf#page=19]]", "[[Lec15-es#^s19]]"]
prereqs: ["[[Sistema lineal de EDO]]", "[[Teorema de existencia y unicidad para sistemas lineales]]"]
status: draft
confidence: low
time_to_answer: "3 min"
---
# Q52. Existencia y unicidad de soluciones de un sistema lineal de ecuaciones diferenciales.

> [!abstract] Respuesta en 30 segundos
> Un sistema lineal $\frac{dx_i}{dt}=\sum_jp_{ij}(t)x_j+q_i(t)$ con $p_{ij},q_i\in C[a,b]$ dadas ([[Lec15.pdf#page=5|L15, diap. 5]]), en forma vectorial $\frac{dx}{dt}=\mathbb{P}(t)x+Q(t)$ ([[Lec15.pdf#page=6|L15, diap. 6]]). Teorema 4.1.1: para $\mathbb{P},Q\in C[a,b]$ el problema de Cauchy tiene solución para cualquier $(t_0,x_0)\in(a,b)\times\mathbb{R}^n$, $G=(a,b)\times\mathbb{R}^n$ es un dominio de unicidad, y toda solución completa está definida en $(a,b)$; corolario: las soluciones que coinciden en un punto coinciden en $(a,b)$ ([[Lec15.pdf#page=7|L15, diap. 7]]).

## Respuesta detallada

### Definiciones

![[Sistema lineal de EDO#^def]]

![[Sistema lineal de EDO#^def2]]

### Teorema

![[Teorema de existencia y unicidad para sistemas lineales#^thm]]

![[Teorema de existencia y unicidad para sistemas lineales#^cor]]

Una posible deducción a partir de los teoremas del capítulo 2: en el bloque «Complemento fuera del material de las clases» de la nota [[Teorema de existencia y unicidad para sistemas lineales]] ([[Lec15.pdf#page=7|L15, diap. 7]]).

> [!gap] Demostración del teorema 4.1.1
> La diapositiva solo da los enunciados del teorema y del corolario ([[Lec15.pdf#page=7|L15, diap. 7]]).

## Esquema de la respuesta (qué decir, por orden)

1. Un sistema lineal y su forma vectorial.
2. Teorema 4.1.1: tres puntos.
3. El corolario de la coincidencia de soluciones.
4. Dónde se usa: teoremas 4.2.2, 4.2.4.

## Qué más pueden preguntar

- La misma reducción para una EDL-$n$: teorema 3.1.1 ([[Lec11b.pdf#page=11|L11b, diap. 11]]).
- El corolario se usa en los teoremas 4.2.2 y 4.2.4 ([[Lec15.pdf#page=14|L15, diap. 14]], [[Lec15.pdf#page=19|diap. 19]]).

## Errores típicos

- «$x_1,\dots,x_n$ son funciones independientes» en la diapositiva: por el sentido, funciones incógnitas ⟦A-L15P05⟧ ([[Lec15.pdf#page=5|L15, diap. 5]]).
- El punto 3 es una particularidad de los sistemas lineales: la solución completa está definida en todo $(a,b)$ ([[Lec15.pdf#page=7|L15, diap. 7]]).

## Preguntas relacionadas

- [[Q40 Teorema de existencia y unicidad para EDL-n]] — Teorema de existencia y unicidad para una EDL-n.
- [[Q53 Teorema del conjunto de soluciones de un sistema lineal homogéneo]] — Teorema del conjunto de soluciones de un sistema lineal homogéneo.
- [[Q34 Teorema de existencia y unicidad]] — Teorema de existencia y unicidad.

## Tarjetas

#flashcards/ode

¿Teorema 4.1.1 sobre un sistema lineal?::$\mathbb{P},Q\in C[a,b]$ ⇒ el problema de Cauchy tiene solución, $G=(a,b)\times\mathbb{R}^n$ es un dominio de unicidad y las soluciones completas están definidas en $(a,b)$ ([[Lec15.pdf#page=7|L15, diap. 7]])

## Fuentes

- [[Lec11b.pdf#page=11|L11b, diap. 11]] · [[Lec11b-es#^s11|transcripción Lec11b, diapositiva 11]]
- [[Lec15.pdf#page=5|L15, diap. 5]] · [[Lec15-es#^s5|transcripción Lec15, diapositiva 5]]
- [[Lec15.pdf#page=6|L15, diap. 6]] · [[Lec15-es#^s6|transcripción Lec15, diapositiva 6]]
- [[Lec15.pdf#page=7|L15, diap. 7]] · [[Lec15-es#^s7|transcripción Lec15, diapositiva 7]]
- [[Lec15.pdf#page=14|L15, diap. 14]] · [[Lec15-es#^s14|transcripción Lec15, diapositiva 14]]
- [[Lec15.pdf#page=19|L15, diap. 19]] · [[Lec15-es#^s19|transcripción Lec15, diapositiva 19]]

Notas: [[Sistema lineal de EDO]], [[Teorema de existencia y unicidad para sistemas lineales]]
