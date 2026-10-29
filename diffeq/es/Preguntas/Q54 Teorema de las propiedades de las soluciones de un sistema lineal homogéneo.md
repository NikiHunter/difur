---
type: exam-question
id: Q54
number: 54
original: "Теорема о свойствах решений линейной однородной системы."
topic: "[[Teorema de las propiedades de las soluciones de un sistema lineal homogéneo]]"
tags: [exam, ode/linear-systems]
sources: ["[[Lec12.pdf#page=8]]", "[[Lec12-es#^s8]]", "[[Lec15.pdf#page=7]]", "[[Lec15-es#^s7]]", "[[Lec15.pdf#page=10]]", "[[Lec15-es#^s10]]", "[[Lec15.pdf#page=11]]", "[[Lec15-es#^s11]]", "[[Lec15.pdf#page=12]]", "[[Lec15-es#^s12]]", "[[Lec15.pdf#page=13]]", "[[Lec15-es#^s13]]", "[[Lec15.pdf#page=14]]", "[[Lec15-es#^s14]]", "[[Lec15.pdf#page=15]]", "[[Lec15-es#^s15]]"]
prereqs: ["[[Dependencia lineal de funciones vectoriales]]", "[[Determinante de soluciones de un sistema lineal homogéneo]]", "[[Teorema de las propiedades de las soluciones de un sistema lineal homogéneo]]"]
status: draft
confidence: high
time_to_answer: "8 min"
---
# Q54. Teorema de las propiedades de las soluciones de un sistema lineal homogéneo.

> [!abstract] Respuesta en 30 segundos
> Para soluciones $x_1,\dots,x_n$ de un sistema homogéneo en $\mathbb{R}^n$ $W(t)=\det(x_1(t),\dots,x_n(t))$; teorema 4.2.2: son equivalentes la dependencia lineal en $(a,b)$, $W\equiv0$ y $W(t_0)=0$ en un punto ([[Lec15.pdf#page=11|L15, diap. 11]]); el corolario dice lo mismo para la independencia y $W\neq0$ ([[Lec15.pdf#page=15|L15, diap. 15]]). (3)⇒(1): de $W(t_0)=0$ se obtiene $C^*\neq0$ con $\sum c_i^*x_i(t_0)=0$, y una solución que se anula en $t_0$ es idénticamente nula por la unicidad ⟦M-L15P14⟧ ([[Lec15.pdf#page=14|L15, diap. 14]], [[Lec15.pdf#page=7|diap. 7]]).

## Respuesta detallada

### Definiciones

![[Dependencia lineal de funciones vectoriales#^def]]

![[Determinante de soluciones de un sistema lineal homogéneo#^def]]

### Teorema

![[Teorema de las propiedades de las soluciones de un sistema lineal homogéneo#^thm]]

![[Teorema de las propiedades de las soluciones de un sistema lineal homogéneo#^cor]]

### Demostración

![[Teorema de las propiedades de las soluciones de un sistema lineal homogéneo#^proof]]

## Esquema de la respuesta (qué decir, por orden)

1. Las definiciones 4.2.1 y 4.2.2.
2. El enunciado del teorema 4.2.2; el esquema ① ⇒ ② ⇒ ③ ⇒ ①.
3. ① ⇒ ②: $X(t)C=0$ con $C\neq0$ ⇒ $\det X=0$.
4. ③ ⇒ ①: $C^*\neq0$ en el punto $t_0$ y la unicidad (el paso omitido en la pizarra).
5. El corolario.

## Qué más pueden preguntar

- No confundir el $W$ de un sistema con el wronskiano $\mathcal W$ de una ecuación: «¡¡¡No confundir!!!» ([[Lec15.pdf#page=12|L15, diap. 12]]).
- El análogo para una EDLH-$n$ es el teorema 3.2.2 ([[Lec12.pdf#page=8|L12, diap. 8]]).

## Errores típicos

- En la pizarra la matriz $(x_1\ \dots\ x_n)$ se escribe como una columna con la misma letra $x(t)$ ⟦A-L15P13⟧ ([[Lec15.pdf#page=13|L15, diap. 13]]).
- El paso «igualdad en un punto ⇒ identidad» se omite en la pizarra: en la respuesta hay que remitir al corolario del teorema 4.1.1 ⟦M-L15P14⟧ ([[Lec15.pdf#page=14|L15, diap. 14]]).

## Preguntas relacionadas

- [[Q53 Teorema del conjunto de soluciones de un sistema lineal homogéneo]] — Teorema del conjunto de soluciones de un sistema lineal homogéneo.
- [[Q55 Existencia de una matriz fundamental]] — Existencia de una matriz fundamental.
- [[Q43 Teorema de las propiedades del wronskiano]] — Teorema de las propiedades del determinante de Wronski.

## Tarjetas

#flashcards/ode

¿Teorema 4.2.2 para soluciones de un sistema homogéneo?::Linealmente dependientes ⇔ $W\equiv0$ ⇔ $W(t_0)=0$ en un punto, $W=\det(x_1,\dots,x_n)$ ([[Lec15.pdf#page=11|L15, diap. 11]])

## Fuentes

- [[Lec12.pdf#page=8|L12, diap. 8]] · [[Lec12-es#^s8|transcripción Lec12, diapositiva 8]]
- [[Lec15.pdf#page=7|L15, diap. 7]] · [[Lec15-es#^s7|transcripción Lec15, diapositiva 7]]
- [[Lec15.pdf#page=10|L15, diap. 10]] · [[Lec15-es#^s10|transcripción Lec15, diapositiva 10]]
- [[Lec15.pdf#page=11|L15, diap. 11]] · [[Lec15-es#^s11|transcripción Lec15, diapositiva 11]]
- [[Lec15.pdf#page=12|L15, diap. 12]] · [[Lec15-es#^s12|transcripción Lec15, diapositiva 12]]
- [[Lec15.pdf#page=13|L15, diap. 13]] · [[Lec15-es#^s13|transcripción Lec15, diapositiva 13]]
- [[Lec15.pdf#page=14|L15, diap. 14]] · [[Lec15-es#^s14|transcripción Lec15, diapositiva 14]]
- [[Lec15.pdf#page=15|L15, diap. 15]] · [[Lec15-es#^s15|transcripción Lec15, diapositiva 15]]

Notas: [[Dependencia lineal de funciones vectoriales]], [[Determinante de soluciones de un sistema lineal homogéneo]], [[Teorema de las propiedades de las soluciones de un sistema lineal homogéneo]]
