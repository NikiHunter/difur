---
id: Q05
type: exam-question
number: 5
original: ДУ 1-го порядка в симметричной форме. Решение задачи Коши. Особая точка.
status: draft
confidence: high
time_to_answer: 5 min
tags:
- exam
- ode/symmetric-form
---
# Q05. ED de primer orden en forma simétrica. Solución del problema de Cauchy. Punto singular.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q05 Ecuación en forma simétrica, problema de Cauchy, punto singular.md`](<../../../diffeq/es/Preguntas/Q05 Ecuación en forma simétrica, problema de Cauchy, punto singular.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Una ED en forma simétrica es $`m(x,y)dx+n(x,y)dy=0`$, $`m,n:G\to\mathbb{R}`$ (1.2.1) ([L2, diap. 6](../Fuentes/Texto/Lec02-es.md#s6)); se descompone en $`\frac{dy}{dx}=-\frac mn`$ y $`\frac{dx}{dy}=-\frac nm`$ ([L2, diap. 7](../Fuentes/Texto/Lec02-es.md#s7)). Una solución del problema de Cauchy con datos iniciales $`(x_0,y_0)`$ es o bien una solución $`y(x)`$ del problema (1.2.2) con $`y(x_0)=y_0`$, o bien una solución $`x(y)`$ del problema (1.2.3) con $`x(y_0)=x_0`$ ([L2, diap. 8](../Fuentes/Texto/Lec02-es.md#s8)). Un punto singular es un punto donde $`m(x_0,y_0)=n(x_0,y_0)=0`$ ([L2, diap. 9](../Fuentes/Texto/Lec02-es.md#s9)).

## Respuesta detallada

### Definiciones

> **Definición 1.2.1**
>
> Sea dado un dominio $`G\subset\mathbb{R}^2`$. Consideremos $`m,n:G\to\mathbb{R}`$. La ecuación
> ```math
> m(x,y)dx+n(x,y)dy=0 \qquad (1.2.1)
> ```
> se llama **ED en forma simétrica**. ([L2, diap. 6](../Fuentes/Texto/Lec02-es.md#s6))
>
> *Bloque de: [Ecuación en forma simétrica](<../Conceptos/Ecuación en forma simétrica.md#def>)*

> **Definición 1.2.2**
>
> Fijemos un punto $`(x_0,y_0)\in G`$. Se llama **solución del problema de Cauchy para la ecuación (1.2.1) con datos iniciales $`(x_0,y_0)`$**
> - o bien $`y(x)`$, una solución del problema de Cauchy
> ```math
> \frac{dy}{dx}=-\frac{m(x,y)}{n(x,y)},\qquad y(x_0)=y_0 \qquad (1.2.2)
> ```
> - o bien $`x(y)`$, una solución del problema de Cauchy
> ```math
> \frac{dx}{dy}=-\frac{n(x,y)}{m(x,y)},\qquad x(y_0)=x_0 \qquad (1.2.3)
> ```
>
> ([L2, diap. 8](../Fuentes/Texto/Lec02-es.md#s8))
>
> *Bloque de: [Problema de Cauchy para una ecuación en forma simétrica](<../Conceptos/Problema de Cauchy para una ecuación en forma simétrica.md#def>)*

> **Definición 1.2.3**
>
> Un punto $`(x_0,y_0)\in G`$ se llama **punto singular** de la ecuación (1.2.1) si
> ```math
> m(x_0,y_0)=n(x_0,y_0)=0.
> ```
> ([L2, diap. 9](../Fuentes/Texto/Lec02-es.md#s9))
>
> *Bloque de: [Punto singular de una ecuación en forma simétrica](<../Conceptos/Punto singular de una ecuación en forma simétrica.md#def>)*

> **Punto no singular (anotación manuscrita)**
>
> Punto no singular: $`[m(x_0,y_0)]^2+[n(x_0,y_0)]^2\neq0`$. ([L2, diap. 10](../Fuentes/Texto/Lec02-es.md#s10))
>
> *Bloque de: [Punto singular de una ecuación en forma simétrica](<../Conceptos/Punto singular de una ecuación en forma simétrica.md#def2>)*

## Esquema de la respuesta (qué decir, por orden)

1. La definición 1.2.1 y la relación con $`y'=f(x,y)`$: $`dy-f\,dx=0`$.
2. Las dos ecuaciones (1.2.2) y (1.2.3) y qué significa su solución.
3. La definición 1.2.2 de solución del problema de Cauchy («o bien … o bien»).
4. Puntos singulares y no singulares.

## Qué más pueden preguntar

- El teorema de existencia 1.2.1 en un punto no singular — Q6 ([L2, diap. 10](../Fuentes/Texto/Lec02-es.md#s10)).
- Un punto de unicidad de (1.2.1) lo es a la vez de (1.2.2) y de (1.2.3) ([L2, diap. 15](../Fuentes/Texto/Lec02-es.md#s15)).
- La integral de una ecuación en forma simétrica — Q7 ([L2, diap. 19](../Fuentes/Texto/Lec02-es.md#s19)).

## Errores típicos

- Numeración de las ecuaciones: en la pizarra (1.2.1.a)/(1.2.1.b), en las diapositivas (1.2.2)/(1.2.3) ⟦S-L02P07⟧ ([L2, diap. 7](../Fuentes/Texto/Lec02-es.md#s7)).
- Un punto no singular es $`[m(x_0,y_0)]^2+[n(x_0,y_0)]^2\neq0`$, no $`m\cdot n\neq0`$ ([L2, diap. 10](../Fuentes/Texto/Lec02-es.md#s10)).

## Preguntas relacionadas

- [Q06 Existencia y unicidad para ecuaciones en forma simétrica](<Q06 Existencia y unicidad para ecuaciones en forma simétrica.md>) — Teoremas de existencia y unicidad de la solución del problema de Cauchy para una ED de primer orden en forma simétrica.
- [Q07 Integral e integral suave](<Q07 Integral e integral suave.md>) — Los conceptos de integral e integral suave para una ecuación en forma simétrica.
- [Q01 EDO de primer orden, solución, curva integral, problema de Cauchy](<Q01 EDO de primer orden, solución, curva integral, problema de Cauchy.md>) — EDO de primer orden resuelta respecto a la derivada. Concepto de solución. Curva integral, problema de Cauchy.

## Tarjetas

#flashcards/ode

- **¿Qué es una solución del problema de Cauchy para $`m\,dx+n\,dy=0`$?** — O bien $`y(x)`$ es solución de $`\frac{dy}{dx}=-\frac mn`$, $`y(x_0)=y_0`$; o bien $`x(y)`$ es solución de $`\frac{dx}{dy}=-\frac nm`$, $`x(y_0)=x_0`$ ([L2, diap. 8](../Fuentes/Texto/Lec02-es.md#s8))
- **¿Punto singular de la ecuación (1.2.1)?** — Un punto donde $`m(x_0,y_0)=n(x_0,y_0)=0`$ ([L2, diap. 9](../Fuentes/Texto/Lec02-es.md#s9))

## Fuentes

- [L2, diap. 6](../Fuentes/Texto/Lec02-es.md#s6) · [transcripción Lec02, diapositiva 6](../Fuentes/Texto/Lec02-es.md#s6)
- [L2, diap. 7](../Fuentes/Texto/Lec02-es.md#s7) · [transcripción Lec02, diapositiva 7](../Fuentes/Texto/Lec02-es.md#s7)
- [L2, diap. 8](../Fuentes/Texto/Lec02-es.md#s8) · [transcripción Lec02, diapositiva 8](../Fuentes/Texto/Lec02-es.md#s8)
- [L2, diap. 9](../Fuentes/Texto/Lec02-es.md#s9) · [transcripción Lec02, diapositiva 9](../Fuentes/Texto/Lec02-es.md#s9)
- [L2, diap. 10](../Fuentes/Texto/Lec02-es.md#s10) · [transcripción Lec02, diapositiva 10](../Fuentes/Texto/Lec02-es.md#s10)
- [L2, diap. 15](../Fuentes/Texto/Lec02-es.md#s15) · [transcripción Lec02, diapositiva 15](../Fuentes/Texto/Lec02-es.md#s15)
- [L2, diap. 19](../Fuentes/Texto/Lec02-es.md#s19) · [transcripción Lec02, diapositiva 19](../Fuentes/Texto/Lec02-es.md#s19)

Notas: [Ecuación en forma simétrica](<../Conceptos/Ecuación en forma simétrica.md>), [Problema de Cauchy para una ecuación en forma simétrica](<../Conceptos/Problema de Cauchy para una ecuación en forma simétrica.md>), [Punto singular de una ecuación en forma simétrica](<../Conceptos/Punto singular de una ecuación en forma simétrica.md>)
