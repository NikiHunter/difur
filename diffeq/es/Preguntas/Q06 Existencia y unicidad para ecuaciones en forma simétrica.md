---
type: exam-question
id: Q06
number: 6
original: "Теоремы существования и единственности решения задачи Коши для ДУ 1-го порядка в симметричной форме."
topic: "[[Teorema de existencia para ecuaciones en forma simétrica]]"
tags: [exam, ode/symmetric-form]
sources: ["[[Lec01.pdf#page=11]]", "[[Lec01-es#^s11]]", "[[Lec01.pdf#page=12]]", "[[Lec01-es#^s12]]", "[[Lec02.pdf#page=9]]", "[[Lec02-es#^s9]]", "[[Lec02.pdf#page=10]]", "[[Lec02-es#^s10]]", "[[Lec02.pdf#page=11]]", "[[Lec02-es#^s11]]", "[[Lec02.pdf#page=12]]", "[[Lec02-es#^s12]]", "[[Lec02.pdf#page=13]]", "[[Lec02-es#^s13]]", "[[Lec02.pdf#page=14]]", "[[Lec02-es#^s14]]", "[[Lec02.pdf#page=15]]", "[[Lec02-es#^s15]]", "[[Lec02.pdf#page=16]]", "[[Lec02-es#^s16]]", "[[Lec02.pdf#page=17]]", "[[Lec02-es#^s17]]", "[[Lec02.pdf#page=18]]", "[[Lec02-es#^s18]]"]
prereqs: ["[[Punto de unicidad de una ecuación en forma simétrica]]", "[[Teorema de existencia para ecuaciones en forma simétrica]]", "[[Teorema de la función inversa para ecuaciones en forma simétrica]]", "[[Teorema de unicidad para ecuaciones en forma simétrica]]"]
status: draft
confidence: high
time_to_answer: "12 min"
---
# Q06. Teoremas de existencia y unicidad de la solución del problema de Cauchy para una ED de primer orden en forma simétrica.

> [!abstract] Respuesta en 30 segundos
> Teorema 1.2.1: si $(x_0,y_0)$ es un punto no singular y $m,n\in C(G)$, el problema de Cauchy tiene solución; demostración: en un entorno donde $n\neq0$, se aplica el teorema de Peano a $y'=-\frac mn$ ([[Lec02.pdf#page=10|L2, diap. 10]], [[Lec02.pdf#page=11|diap. 11]]). Teorema 1.2.2: para $m\cdot n\neq0$ en $(x_0,y_0)$ la función inversa $x=\varphi^{-1}(y)$ de una solución de (1.2.2) resuelve (1.2.3) ([[Lec02.pdf#page=12|L2, diap. 12]]). Teorema 1.2.3: para $m,n\in C^1(G)$ y $m\cdot n\neq0$ el punto $(x_0,y_0)$ es un punto de unicidad; corolario: por él pasa una única curva integral ([[Lec02.pdf#page=16|L2, diap. 16]], [[Lec02.pdf#page=18|diap. 18]]).

## Respuesta detallada

### Definiciones

![[Punto de unicidad de una ecuación en forma simétrica#^def]]

### Teorema

![[Teorema de existencia para ecuaciones en forma simétrica#^thm]]

![[Teorema de la función inversa para ecuaciones en forma simétrica#^thm]]

![[Teorema de unicidad para ecuaciones en forma simétrica#^thm]]

![[Teorema de unicidad para ecuaciones en forma simétrica#^cor]]

### Demostración

![[Teorema de existencia para ecuaciones en forma simétrica#^proof]]

![[Teorema de la función inversa para ecuaciones en forma simétrica#^proof]]

![[Teorema de unicidad para ecuaciones en forma simétrica#^proof]]

## Esquema de la respuesta (qué decir, por orden)

1. Punto no singular; el teorema 1.2.1 y su demostración mediante la conservación del signo y el teorema de Peano.
2. Teorema 1.2.2: monotonía de $\varphi$ y derivada de la función inversa.
3. La definición 1.2.4 de punto de unicidad de (1.2.1).
4. Teorema 1.2.3: $\partial f/\partial y$ es continua donde $m\cdot n\neq0$; remisión al teorema 1.1.2.
5. El corolario de la curva integral única.

## Qué más pueden preguntar

- Los enunciados del teorema de Peano ([[Lec01.pdf#page=11|L1, diap. 11]]) y del teorema de unicidad 1.1.2 ([[Lec01.pdf#page=12|L1, diap. 12]]).
- Puntos singulares y no singulares — Q5 ([[Lec02.pdf#page=9|L2, diap. 9]]).

## Errores típicos

- Lapsus en la pizarra del teorema 1.2.2: $x_0=\varphi^{-1}(x_0)$; lo correcto es $\varphi^{-1}(y_0)$ ⟦T-L02P14⟧ ([[Lec02.pdf#page=14|L2, diap. 14]]).
- El teorema 1.2.1 solo requiere $m,n\in C(G)$ y que el punto sea no singular, mientras que el 1.2.3 requiere $m,n\in C^1(G)$ y $m\cdot n\neq0$ ([[Lec02.pdf#page=10|L2, diap. 10]], [[Lec02.pdf#page=16|diap. 16]]).

## Preguntas relacionadas

- [[Q05 Ecuación en forma simétrica, problema de Cauchy, punto singular]] — ED de primer orden en forma simétrica. Solución del problema de Cauchy. Punto singular.
- [[Q02 Teoremas de existencia y unicidad, soluciones singulares, generales y particulares]] — Teoremas de existencia y unicidad (enunciados). Soluciones singulares, generales y particulares.
- [[Q07 Integral e integral suave]] — Los conceptos de integral e integral suave para una ecuación en forma simétrica.

## Tarjetas

#flashcards/ode

¿Condiciones del teorema de existencia 1.2.1?::$(x_0,y_0)$ es un punto no singular de (1.2.1), $m,n\in C(G)$ ([[Lec02.pdf#page=10|L2, diap. 10]])
¿Condiciones del teorema de unicidad 1.2.3?::$m,n\in C^1(G)$ y $m(x_0,y_0)\cdot n(x_0,y_0)\neq0$ ([[Lec02.pdf#page=16|L2, diap. 16]])

## Fuentes

- [[Lec01.pdf#page=11|L1, diap. 11]] · [[Lec01-es#^s11|transcripción Lec01, diapositiva 11]]
- [[Lec01.pdf#page=12|L1, diap. 12]] · [[Lec01-es#^s12|transcripción Lec01, diapositiva 12]]
- [[Lec02.pdf#page=9|L2, diap. 9]] · [[Lec02-es#^s9|transcripción Lec02, diapositiva 9]]
- [[Lec02.pdf#page=10|L2, diap. 10]] · [[Lec02-es#^s10|transcripción Lec02, diapositiva 10]]
- [[Lec02.pdf#page=11|L2, diap. 11]] · [[Lec02-es#^s11|transcripción Lec02, diapositiva 11]]
- [[Lec02.pdf#page=12|L2, diap. 12]] · [[Lec02-es#^s12|transcripción Lec02, diapositiva 12]]
- [[Lec02.pdf#page=13|L2, diap. 13]] · [[Lec02-es#^s13|transcripción Lec02, diapositiva 13]]
- [[Lec02.pdf#page=14|L2, diap. 14]] · [[Lec02-es#^s14|transcripción Lec02, diapositiva 14]]
- [[Lec02.pdf#page=15|L2, diap. 15]] · [[Lec02-es#^s15|transcripción Lec02, diapositiva 15]]
- [[Lec02.pdf#page=16|L2, diap. 16]] · [[Lec02-es#^s16|transcripción Lec02, diapositiva 16]]
- [[Lec02.pdf#page=17|L2, diap. 17]] · [[Lec02-es#^s17|transcripción Lec02, diapositiva 17]]
- [[Lec02.pdf#page=18|L2, diap. 18]] · [[Lec02-es#^s18|transcripción Lec02, diapositiva 18]]

Notas: [[Punto de unicidad de una ecuación en forma simétrica]], [[Teorema de existencia para ecuaciones en forma simétrica]], [[Teorema de la función inversa para ecuaciones en forma simétrica]], [[Teorema de unicidad para ecuaciones en forma simétrica]]
