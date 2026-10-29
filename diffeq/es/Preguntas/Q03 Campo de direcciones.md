---
type: exam-question
id: Q03
number: 3
original: "Поле направлений."
topic: "[[Campo de direcciones]]"
tags: [exam, ode/first-order]
sources: ["[[Lec01.pdf#page=15]]", "[[Lec01-es#^s15]]", "[[Lec01.pdf#page=16]]", "[[Lec01-es#^s16]]", "[[Lec01.pdf#page=17]]", "[[Lec01-es#^s17]]", "[[Lec01.pdf#page=18]]", "[[Lec01-es#^s18]]", "[[Lec01.pdf#page=19]]", "[[Lec01-es#^s19]]", "[[Lec02.pdf#page=4]]", "[[Lec02-es#^s4]]", "[[Lec02.pdf#page=5]]", "[[Lec02-es#^s5]]"]
prereqs: ["[[Campo de direcciones]]", "[[Ejemplo — campo de direcciones de y′ = x²∕y²]]"]
status: draft
confidence: high
time_to_answer: "4 min"
---
# Q03. Campo de direcciones.

> [!abstract] Respuesta en 30 segundos
> Si $y=y(x)$ es solución de $y'=f(x,y)$, la curva integral tiene en cada punto $(x,y(x))$ una tangente de pendiente $k=f(x,y(x))$ ([[Lec01.pdf#page=15|L1, diap. 15]]). Trazando por los nodos de una malla rectangular en $G$ segmentos cortos de pendiente $k=f(x,y)$, obtenemos una imagen del campo de direcciones; con una malla densa da una imagen completa del comportamiento de las curvas integrales ([[Lec01.pdf#page=17|L1, diap. 17]]).

## Respuesta detallada

### Definiciones

![[Campo de direcciones#^def]]

### Ejemplo

![[Ejemplo — campo de direcciones de y′ = x²∕y²#^example]]

## Esquema de la respuesta (qué decir, por orden)

1. La tangente a una curva integral: $k=f(x,y(x))$.
2. Un segmento en cada punto $G$ con pendiente $k$ es un elemento del campo.
3. Una malla y la imagen del campo; una malla densa da la imagen de las curvas integrales.
4. El ejemplo $y'=x^2/y^2$: los valores de $k$ en puntos, tangentes verticales en $y=0$, una asíntota.

## Qué más pueden preguntar

- El enunciado 1.1.3 sobre los elementos del campo y las curvas integrales — Q4 ([[Lec02.pdf#page=4|L2, diap. 4]]).
- Las isoclinas $f(x,y)=c$ para una construcción aproximada — Q4 ([[Lec02.pdf#page=5|L2, diap. 5]]).

## Errores típicos

- Lapsus en la diapositiva 19: en $y=0$ las tangentes son verticales, es decir, perpendiculares al eje $0x$, no a $0y$ ⟦T-L01P19⟧ ([[Lec01.pdf#page=19|L1, diap. 19]]).
- La pendiente del elemento del campo en un punto es el valor de $f$ en ese punto: $y'(x_0)=f(x_0,y_0)=k$ ([[Lec01.pdf#page=16|L1, diap. 16]]).

## Preguntas relacionadas

- [[Q04 Elementos del campo de direcciones y curvas integrales, método de las isoclinas]] — El enunciado sobre los elementos del campo de direcciones y las curvas integrales. El método de las isoclinas.
- [[Q01 EDO de primer orden, solución, curva integral, problema de Cauchy]] — EDO de primer orden resuelta respecto a la derivada. Concepto de solución. Curva integral, problema de Cauchy.

## Tarjetas

#flashcards/ode

¿Cuál es la pendiente de la tangente a una curva integral en el punto $(x,y(x))$?::$k=\frac{dy}{dx}=f(x,y(x))$ ([[Lec01.pdf#page=15|L1, diap. 15]])
¿Cómo se obtiene una imagen del campo de direcciones?::Por los nodos de una malla rectangular en $G$ se trazan segmentos de pendiente $k=f(x,y)$ ([[Lec01.pdf#page=17|L1, diap. 17]])

## Fuentes

- [[Lec01.pdf#page=15|L1, diap. 15]] · [[Lec01-es#^s15|transcripción Lec01, diapositiva 15]]
- [[Lec01.pdf#page=16|L1, diap. 16]] · [[Lec01-es#^s16|transcripción Lec01, diapositiva 16]]
- [[Lec01.pdf#page=17|L1, diap. 17]] · [[Lec01-es#^s17|transcripción Lec01, diapositiva 17]]
- [[Lec01.pdf#page=18|L1, diap. 18]] · [[Lec01-es#^s18|transcripción Lec01, diapositiva 18]]
- [[Lec01.pdf#page=19|L1, diap. 19]] · [[Lec01-es#^s19|transcripción Lec01, diapositiva 19]]
- [[Lec02.pdf#page=4|L2, diap. 4]] · [[Lec02-es#^s4|transcripción Lec02, diapositiva 4]]
- [[Lec02.pdf#page=5|L2, diap. 5]] · [[Lec02-es#^s5|transcripción Lec02, diapositiva 5]]

Notas: [[Campo de direcciones]], [[Ejemplo — campo de direcciones de y′ = x²∕y²]]
