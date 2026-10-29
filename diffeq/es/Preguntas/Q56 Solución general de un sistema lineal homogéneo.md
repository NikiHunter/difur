---
type: exam-question
id: Q56
number: 56
original: "Общее решение линейной однородной системы."
topic: "[[Teorema de la solución general de un sistema lineal homogéneo]]"
tags: [exam, ode/linear-systems]
sources: ["[[Lec13.pdf#page=4]]", "[[Lec13-es#^s4]]", "[[Lec15.pdf#page=8]]", "[[Lec15-es#^s8]]", "[[Lec15.pdf#page=16]]", "[[Lec15-es#^s16]]", "[[Lec15.pdf#page=18]]", "[[Lec15-es#^s18]]", "[[Lec15.pdf#page=19]]", "[[Lec15-es#^s19]]", "[[Lec15.pdf#page=20]]", "[[Lec15-es#^s20]]"]
prereqs: ["[[Matriz fundamental]]", "[[Teorema de la solución general de un sistema lineal homogéneo]]"]
status: draft
confidence: high
time_to_answer: "4 min"
---
# Q56. Solución general de un sistema lineal homogéneo.

> [!abstract] Respuesta en 30 segundos
> Teorema 4.2.4: si $\Phi(t)$ es una matriz fundamental, para toda solución $x(t)$ del sistema homogéneo existe un único $c\in\mathbb{R}^n$ con $x(t)=\Phi(t)c$ ([[Lec15.pdf#page=18|L15, diap. 18]]). Demostración: el sistema $\Phi(t_0)C=x(t_0)$ tiene solución única porque $\det\Phi(t_0)=W(t_0)\neq0$; $\varphi=\Phi C^*$ es una solución con el mismo valor en $t_0$, así que por la unicidad $\varphi\equiv x$ ([[Lec15.pdf#page=19|L15, diap. 19]]).

## Respuesta detallada

### Definiciones

![[Matriz fundamental#^def]]

### Teorema

![[Teorema de la solución general de un sistema lineal homogéneo#^thm]]

### Demostración

![[Teorema de la solución general de un sistema lineal homogéneo#^proof]]

## Esquema de la respuesta (qué decir, por orden)

1. El enunciado del teorema 4.2.4.
2. El sistema algebraico en $t_0$, $\det\Phi(t_0)\neq0$.
3. $\varphi=\Phi C^*$ es solución; coincidencia en $t_0$.
4. Unicidad ⇒ $\varphi\equiv x$.

## Qué más pueden preguntar

- El análogo para una EDLH-$n$ es el teorema 3.2.4 ([[Lec13.pdf#page=4|L13, diap. 4]]).
- La forma general de una matriz fundamental — Q57 ([[Lec15.pdf#page=20|L15, diap. 20]]).

## Errores típicos

- $\Phi c$ es combinación lineal de soluciones y, por tanto, también es solución (teorema 4.2.1) ([[Lec15.pdf#page=8|L15, diap. 8]]).

## Preguntas relacionadas

- [[Q55 Existencia de una matriz fundamental]] — Existencia de una matriz fundamental.
- [[Q57 Forma general de una matriz fundamental]] — Forma general de una matriz fundamental.
- [[Q59 Solución general de un sistema lineal no homogéneo]] — Solución general de un sistema lineal no homogéneo.
- [[Q45 Teorema de la solución general de una EDLH-n]] — Teorema de la solución general de una EDLH-n.

## Tarjetas

#flashcards/ode

¿Solución general de un sistema lineal homogéneo?::$x(t)=\Phi(t)c$, con $c\in\mathbb{R}^n$ único para cada solución ([[Lec15.pdf#page=18|L15, diap. 18]])

## Fuentes

- [[Lec13.pdf#page=4|L13, diap. 4]] · [[Lec13-es#^s4|transcripción Lec13, diapositiva 4]]
- [[Lec15.pdf#page=8|L15, diap. 8]] · [[Lec15-es#^s8|transcripción Lec15, diapositiva 8]]
- [[Lec15.pdf#page=16|L15, diap. 16]] · [[Lec15-es#^s16|transcripción Lec15, diapositiva 16]]
- [[Lec15.pdf#page=18|L15, diap. 18]] · [[Lec15-es#^s18|transcripción Lec15, diapositiva 18]]
- [[Lec15.pdf#page=19|L15, diap. 19]] · [[Lec15-es#^s19|transcripción Lec15, diapositiva 19]]
- [[Lec15.pdf#page=20|L15, diap. 20]] · [[Lec15-es#^s20|transcripción Lec15, diapositiva 20]]

Notas: [[Matriz fundamental]], [[Teorema de la solución general de un sistema lineal homogéneo]]
