---
type: exam-question
id: Q55
number: 55
original: "Существование фундаментальной матрицы."
topic: "[[Teorema de existencia de una matriz fundamental]]"
tags: [exam, ode/linear-systems]
sources: ["[[Lec12.pdf#page=14]]", "[[Lec12-es#^s14]]", "[[Lec15.pdf#page=7]]", "[[Lec15-es#^s7]]", "[[Lec15.pdf#page=15]]", "[[Lec15-es#^s15]]", "[[Lec15.pdf#page=16]]", "[[Lec15-es#^s16]]", "[[Lec15.pdf#page=17]]", "[[Lec15-es#^s17]]"]
prereqs: ["[[Matriz fundamental]]", "[[Teorema de existencia de una matriz fundamental]]"]
status: draft
confidence: high
time_to_answer: "4 min"
---
# Q55. Existencia de una matriz fundamental.

> [!abstract] Respuesta en 30 segundos
> Una matriz fundamental es la $\Phi(t)=(x_1(t)\ \dots\ x_n(t))$ de $n$ soluciones linealmente independientes de un sistema homogéneo ([[Lec15.pdf#page=16|L15, diap. 16]]). Teorema 4.2.3: existe; se toman las soluciones $x_i$ de los problemas de Cauchy con $x_i(t_0)=e_i$; $\det\Phi(t_0)=\det E=1\neq0$, luego las soluciones son independientes ([[Lec15.pdf#page=16|L15, diap. 16]], [[Lec15.pdf#page=17|diap. 17]]).

## Respuesta detallada

### Definiciones

![[Matriz fundamental#^def]]

### Teorema

![[Teorema de existencia de una matriz fundamental#^thm]]

### Demostración

![[Teorema de existencia de una matriz fundamental#^proof]]

## Esquema de la respuesta (qué decir, por orden)

1. Definición 4.2.3.
2. Teorema 4.2.3.
3. Problemas de Cauchy con datos iniciales $(t_0,e_i)$.
4. $W(t_0)=\det E=1$ ⇒ independencia (corolario del teorema 4.2.2).

## Qué más pueden preguntar

- Por qué basta $W(t_0)\neq0$: corolario del teorema 4.2.2 ([[Lec15.pdf#page=15|L15, diap. 15]]).
- El análogo para una EDLH-$n$ es el teorema 3.2.3 ([[Lec12.pdf#page=14|L12, diap. 14]]).

## Errores típicos

- Existencia de soluciones de los problemas de Cauchy con datos iniciales $(t_0,e_i)$: por el teorema 4.1.1 ([[Lec15.pdf#page=7|L15, diap. 7]], [[Lec15.pdf#page=17|diap. 17]]).

## Preguntas relacionadas

- [[Q54 Teorema de las propiedades de las soluciones de un sistema lineal homogéneo]] — Teorema de las propiedades de las soluciones de un sistema lineal homogéneo.
- [[Q56 Solución general de un sistema lineal homogéneo]] — Solución general de un sistema lineal homogéneo.
- [[Q44 Sistema fundamental de soluciones y el teorema de su existencia]] — Sistema fundamental de soluciones. Teorema de existencia de un SFS.

## Tarjetas

#flashcards/ode

¿Cómo se construye la matriz fundamental en el teorema 4.2.3?::Soluciones $x_i$ con $x_i(t_0)=e_i$; $\det\Phi(t_0)=\det E=1\neq0$ ([[Lec15.pdf#page=17|L15, diap. 17]])

## Fuentes

- [[Lec12.pdf#page=14|L12, diap. 14]] · [[Lec12-es#^s14|transcripción Lec12, diapositiva 14]]
- [[Lec15.pdf#page=7|L15, diap. 7]] · [[Lec15-es#^s7|transcripción Lec15, diapositiva 7]]
- [[Lec15.pdf#page=15|L15, diap. 15]] · [[Lec15-es#^s15|transcripción Lec15, diapositiva 15]]
- [[Lec15.pdf#page=16|L15, diap. 16]] · [[Lec15-es#^s16|transcripción Lec15, diapositiva 16]]
- [[Lec15.pdf#page=17|L15, diap. 17]] · [[Lec15-es#^s17|transcripción Lec15, diapositiva 17]]

Notas: [[Matriz fundamental]], [[Teorema de existencia de una matriz fundamental]]
