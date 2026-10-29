---
type: exam-question
id: Q05
number: 5
original: "ДУ 1-го порядка в симметричной форме. Решение задачи Коши. Особая точка."
topic: "[[Ecuación en forma simétrica]]"
tags: [exam, ode/symmetric-form]
sources: ["[[Lec02.pdf#page=6]]", "[[Lec02-es#^s6]]", "[[Lec02.pdf#page=7]]", "[[Lec02-es#^s7]]", "[[Lec02.pdf#page=8]]", "[[Lec02-es#^s8]]", "[[Lec02.pdf#page=9]]", "[[Lec02-es#^s9]]", "[[Lec02.pdf#page=10]]", "[[Lec02-es#^s10]]", "[[Lec02.pdf#page=15]]", "[[Lec02-es#^s15]]", "[[Lec02.pdf#page=19]]", "[[Lec02-es#^s19]]"]
prereqs: ["[[Ecuación en forma simétrica]]", "[[Problema de Cauchy para una ecuación en forma simétrica]]", "[[Punto singular de una ecuación en forma simétrica]]"]
status: draft
confidence: high
time_to_answer: "5 min"
---
# Q05. ED de primer orden en forma simétrica. Solución del problema de Cauchy. Punto singular.

> [!abstract] Respuesta en 30 segundos
> Una ED en forma simétrica es $m(x,y)dx+n(x,y)dy=0$, $m,n:G\to\mathbb{R}$ (1.2.1) ([[Lec02.pdf#page=6|L2, diap. 6]]); se descompone en $\frac{dy}{dx}=-\frac mn$ y $\frac{dx}{dy}=-\frac nm$ ([[Lec02.pdf#page=7|L2, diap. 7]]). Una solución del problema de Cauchy con datos iniciales $(x_0,y_0)$ es o bien una solución $y(x)$ del problema (1.2.2) con $y(x_0)=y_0$, o bien una solución $x(y)$ del problema (1.2.3) con $x(y_0)=x_0$ ([[Lec02.pdf#page=8|L2, diap. 8]]). Un punto singular es un punto donde $m(x_0,y_0)=n(x_0,y_0)=0$ ([[Lec02.pdf#page=9|L2, diap. 9]]).

## Respuesta detallada

### Definiciones

![[Ecuación en forma simétrica#^def]]

![[Problema de Cauchy para una ecuación en forma simétrica#^def]]

![[Punto singular de una ecuación en forma simétrica#^def]]

![[Punto singular de una ecuación en forma simétrica#^def2]]

## Esquema de la respuesta (qué decir, por orden)

1. La definición 1.2.1 y la relación con $y'=f(x,y)$: $dy-f\,dx=0$.
2. Las dos ecuaciones (1.2.2) y (1.2.3) y qué significa su solución.
3. La definición 1.2.2 de solución del problema de Cauchy («o bien … o bien»).
4. Puntos singulares y no singulares.

## Qué más pueden preguntar

- El teorema de existencia 1.2.1 en un punto no singular — Q6 ([[Lec02.pdf#page=10|L2, diap. 10]]).
- Un punto de unicidad de (1.2.1) lo es a la vez de (1.2.2) y de (1.2.3) ([[Lec02.pdf#page=15|L2, diap. 15]]).
- La integral de una ecuación en forma simétrica — Q7 ([[Lec02.pdf#page=19|L2, diap. 19]]).

## Errores típicos

- Numeración de las ecuaciones: en la pizarra (1.2.1.a)/(1.2.1.b), en las diapositivas (1.2.2)/(1.2.3) ⟦S-L02P07⟧ ([[Lec02.pdf#page=7|L2, diap. 7]]).
- Un punto no singular es $[m(x_0,y_0)]^2+[n(x_0,y_0)]^2\neq0$, no $m\cdot n\neq0$ ([[Lec02.pdf#page=10|L2, diap. 10]]).

## Preguntas relacionadas

- [[Q06 Existencia y unicidad para ecuaciones en forma simétrica]] — Teoremas de existencia y unicidad de la solución del problema de Cauchy para una ED de primer orden en forma simétrica.
- [[Q07 Integral e integral suave]] — Los conceptos de integral e integral suave para una ecuación en forma simétrica.
- [[Q01 EDO de primer orden, solución, curva integral, problema de Cauchy]] — EDO de primer orden resuelta respecto a la derivada. Concepto de solución. Curva integral, problema de Cauchy.

## Tarjetas

#flashcards/ode

¿Qué es una solución del problema de Cauchy para $m\,dx+n\,dy=0$?::O bien $y(x)$ es solución de $\frac{dy}{dx}=-\frac mn$, $y(x_0)=y_0$; o bien $x(y)$ es solución de $\frac{dx}{dy}=-\frac nm$, $x(y_0)=x_0$ ([[Lec02.pdf#page=8|L2, diap. 8]])
¿Punto singular de la ecuación (1.2.1)?::Un punto donde $m(x_0,y_0)=n(x_0,y_0)=0$ ([[Lec02.pdf#page=9|L2, diap. 9]])

## Fuentes

- [[Lec02.pdf#page=6|L2, diap. 6]] · [[Lec02-es#^s6|transcripción Lec02, diapositiva 6]]
- [[Lec02.pdf#page=7|L2, diap. 7]] · [[Lec02-es#^s7|transcripción Lec02, diapositiva 7]]
- [[Lec02.pdf#page=8|L2, diap. 8]] · [[Lec02-es#^s8|transcripción Lec02, diapositiva 8]]
- [[Lec02.pdf#page=9|L2, diap. 9]] · [[Lec02-es#^s9|transcripción Lec02, diapositiva 9]]
- [[Lec02.pdf#page=10|L2, diap. 10]] · [[Lec02-es#^s10|transcripción Lec02, diapositiva 10]]
- [[Lec02.pdf#page=15|L2, diap. 15]] · [[Lec02-es#^s15|transcripción Lec02, diapositiva 15]]
- [[Lec02.pdf#page=19|L2, diap. 19]] · [[Lec02-es#^s19|transcripción Lec02, diapositiva 19]]

Notas: [[Ecuación en forma simétrica]], [[Problema de Cauchy para una ecuación en forma simétrica]], [[Punto singular de una ecuación en forma simétrica]]
