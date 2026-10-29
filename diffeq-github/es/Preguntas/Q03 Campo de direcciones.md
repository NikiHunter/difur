---
id: Q03
type: exam-question
number: 3
original: Поле направлений.
status: draft
confidence: high
time_to_answer: 4 min
tags:
- exam
- ode/first-order
---
# Q03. Campo de direcciones.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q03 Campo de direcciones.md`](<../../../diffeq/es/Preguntas/Q03 Campo de direcciones.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Si $`y=y(x)`$ es solución de $`y'=f(x,y)`$, la curva integral tiene en cada punto $`(x,y(x))`$ una tangente de pendiente $`k=f(x,y(x))`$ ([L1, diap. 15](../Fuentes/Texto/Lec01-es.md#s15)). Trazando por los nodos de una malla rectangular en $`G`$ segmentos cortos de pendiente $`k=f(x,y)`$, obtenemos una imagen del campo de direcciones; con una malla densa da una imagen completa del comportamiento de las curvas integrales ([L1, diap. 17](../Fuentes/Texto/Lec01-es.md#s17)).

## Respuesta detallada

### Definiciones

> **Campo de direcciones (según las diapositivas)**
>
> Consideremos una EDO de primer orden $`\dfrac{dy}{dx}=f(x,y)`$, $`f:G\to\mathbb{R}`$, $`G\subset\mathbb{R}^2`$.
> - Si $`y=y(x)`$ es solución de la ecuación, entonces la curva integral correspondiente (la gráfica de la solución $`y=y(x)`$) tiene en cada uno de sus puntos $`(x,y(x))`$ una tangente de pendiente $`k=\dfrac{dy}{dx}=f(x,y(x))`$. ([L1, diap. 15](../Fuentes/Texto/Lec01-es.md#s15))
> - Por cada punto $`(x,y)`$ del dominio $`G\subset\mathbb{R}^2`$ se puede trazar un segmento corto de pendiente $`k`$. ([L1, diap. 15](../Fuentes/Texto/Lec01-es.md#s15), [diap. 17](../Fuentes/Texto/Lec01-es.md#s17))
> - Haciendo esta construcción en todos los nodos de una malla rectangular del dominio $`G\subset\mathbb{R}^2`$, obtenemos una imagen del **campo de direcciones**. ([L1, diap. 17](../Fuentes/Texto/Lec01-es.md#s17))
> - Si los nodos de la malla están «suficientemente próximos», el campo de direcciones da una imagen completa del comportamiento de las curvas integrales. ([L1, diap. 17](../Fuentes/Texto/Lec01-es.md#s17))
>
> *Bloque de: [Campo de direcciones](<../Conceptos/Campo de direcciones.md#def>)*

### Ejemplo

> **Ejemplo (diapositivas «Ejemplo»)**
>
> ```math
> \frac{dy}{dx}=\frac{x^2}{y^2}
> ```
> Cálculo manuscrito de la pendiente $`k=f(x,y)`$ en algunos puntos:
> - $`x=5,\ y=0\ \Rightarrow\ k=f(5,0)=\dfrac{5^2}{0^2}=+\infty`$;
> - $`x=1,\ y=1\ \Rightarrow\ k=\dfrac11=1`$;
> - $`x=1,\ y=5\ \Rightarrow\ k=\dfrac{1}{25}`$.
>
> Fig.: campo de direcciones de la ecuación (con varias curvas integrales dibujadas a mano). ([L1, diap. 18](../Fuentes/Texto/Lec01-es.md#s18))
>
> *Bloque de: [Ejemplo — campo de direcciones de y′ = x²∕y²](<../Ejemplos/Ejemplo — campo de direcciones de y′ = x²∕y².md#example>)*

## Esquema de la respuesta (qué decir, por orden)

1. La tangente a una curva integral: $`k=f(x,y(x))`$.
2. Un segmento en cada punto $`G`$ con pendiente $`k`$ es un elemento del campo.
3. Una malla y la imagen del campo; una malla densa da la imagen de las curvas integrales.
4. El ejemplo $`y'=x^2/y^2`$: los valores de $`k`$ en puntos, tangentes verticales en $`y=0`$, una asíntota.

## Qué más pueden preguntar

- El enunciado 1.1.3 sobre los elementos del campo y las curvas integrales — Q4 ([L2, diap. 4](../Fuentes/Texto/Lec02-es.md#s4)).
- Las isoclinas $`f(x,y)=c`$ para una construcción aproximada — Q4 ([L2, diap. 5](../Fuentes/Texto/Lec02-es.md#s5)).

## Errores típicos

- Lapsus en la diapositiva 19: en $`y=0`$ las tangentes son verticales, es decir, perpendiculares al eje $`0x`$, no a $`0y`$ ⟦T-L01P19⟧ ([L1, diap. 19](../Fuentes/Texto/Lec01-es.md#s19)).
- La pendiente del elemento del campo en un punto es el valor de $`f`$ en ese punto: $`y'(x_0)=f(x_0,y_0)=k`$ ([L1, diap. 16](../Fuentes/Texto/Lec01-es.md#s16)).

## Preguntas relacionadas

- [Q04 Elementos del campo de direcciones y curvas integrales, método de las isoclinas](<Q04 Elementos del campo de direcciones y curvas integrales, método de las isoclinas.md>) — El enunciado sobre los elementos del campo de direcciones y las curvas integrales. El método de las isoclinas.
- [Q01 EDO de primer orden, solución, curva integral, problema de Cauchy](<Q01 EDO de primer orden, solución, curva integral, problema de Cauchy.md>) — EDO de primer orden resuelta respecto a la derivada. Concepto de solución. Curva integral, problema de Cauchy.

## Tarjetas

#flashcards/ode

- **¿Cuál es la pendiente de la tangente a una curva integral en el punto $`(x,y(x))`$?** — $`k=\frac{dy}{dx}=f(x,y(x))`$ ([L1, diap. 15](../Fuentes/Texto/Lec01-es.md#s15))
- **¿Cómo se obtiene una imagen del campo de direcciones?** — Por los nodos de una malla rectangular en $`G`$ se trazan segmentos de pendiente $`k=f(x,y)`$ ([L1, diap. 17](../Fuentes/Texto/Lec01-es.md#s17))

## Fuentes

- [L1, diap. 15](../Fuentes/Texto/Lec01-es.md#s15) · [transcripción Lec01, diapositiva 15](../Fuentes/Texto/Lec01-es.md#s15)
- [L1, diap. 16](../Fuentes/Texto/Lec01-es.md#s16) · [transcripción Lec01, diapositiva 16](../Fuentes/Texto/Lec01-es.md#s16)
- [L1, diap. 17](../Fuentes/Texto/Lec01-es.md#s17) · [transcripción Lec01, diapositiva 17](../Fuentes/Texto/Lec01-es.md#s17)
- [L1, diap. 18](../Fuentes/Texto/Lec01-es.md#s18) · [transcripción Lec01, diapositiva 18](../Fuentes/Texto/Lec01-es.md#s18)
- [L1, diap. 19](../Fuentes/Texto/Lec01-es.md#s19) · [transcripción Lec01, diapositiva 19](../Fuentes/Texto/Lec01-es.md#s19)
- [L2, diap. 4](../Fuentes/Texto/Lec02-es.md#s4) · [transcripción Lec02, diapositiva 4](../Fuentes/Texto/Lec02-es.md#s4)
- [L2, diap. 5](../Fuentes/Texto/Lec02-es.md#s5) · [transcripción Lec02, diapositiva 5](../Fuentes/Texto/Lec02-es.md#s5)

Notas: [Campo de direcciones](<../Conceptos/Campo de direcciones.md>), [Ejemplo — campo de direcciones de y′ = x²∕y²](<../Ejemplos/Ejemplo — campo de direcciones de y′ = x²∕y².md>)
