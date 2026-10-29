---
type: exam-question
id: Q01
number: 1
original: "ОДУ 1-го порядка, разрешенное относительно производной. Понятие решения. Интегральная кривая, Задача Коши."
topic: "[[EDO de primer orden resuelta respecto a la derivada]]"
tags: [exam, ode/first-order]
sources: ["[[Lec01.pdf#page=6]]", "[[Lec01-es#^s6]]", "[[Lec01.pdf#page=7]]", "[[Lec01-es#^s7]]", "[[Lec01.pdf#page=8]]", "[[Lec01-es#^s8]]", "[[Lec01.pdf#page=9]]", "[[Lec01-es#^s9]]", "[[Lec01.pdf#page=10]]", "[[Lec01-es#^s10]]", "[[Lec01.pdf#page=11]]", "[[Lec01-es#^s11]]"]
prereqs: ["[[EDO de primer orden resuelta respecto a la derivada]]", "[[Solución de una EDO en un intervalo]]", "[[Curva integral]]", "[[Problema de Cauchy]]", "[[Ejemplo — problema de Cauchy para y′ = 2]]"]
status: draft
confidence: high
time_to_answer: "5 min"
---
# Q01. EDO de primer orden resuelta respecto a la derivada. Concepto de solución. Curva integral, problema de Cauchy.

> [!abstract] Respuesta en 30 segundos
> Una EDO de primer orden resuelta respecto a la derivada es una expresión $\frac{dy}{dx}=f(x,y)$, donde $f:G\to\mathbb{R}$ y $G\subset\mathbb{R}^2$ es un dominio ([[Lec01.pdf#page=7|L1, diap. 7]]). Una solución en $(a,b)$ es una función $y(x)$ con $\exists y'$, $(x,y(x))\in G$ y $y'\equiv f(x,y)$ en $(a,b)$ ([[Lec01.pdf#page=8|L1, diap. 8]]); la gráfica de una solución es una curva integral ([[Lec01.pdf#page=9|L1, diap. 9]]). Una solución del problema de Cauchy con datos iniciales $(x_0,y_0)\in G$ es una solución en $(a,b)\ni x_0$ con $y(x_0)=y_0$ ([[Lec01.pdf#page=10|L1, diap. 10]]).

## Respuesta detallada

### Definiciones

![[EDO de primer orden resuelta respecto a la derivada#^def]]

![[Solución de una EDO en un intervalo#^def]]

![[Curva integral#^def]]

![[Problema de Cauchy#^def]]

### Ejemplo

![[Ejemplo — problema de Cauchy para y′ = 2#^example]]

## Esquema de la respuesta (qué decir, por orden)

1. El dominio $G$ (un conjunto abierto y conexo), $f:G\to\mathbb{R}$, la ecuación (1.1.1).
2. Las tres condiciones de solución en $(a,b)$: derivabilidad, $(x,y(x))\in G$, la identidad $y'\equiv f$.
3. Una curva integral es la gráfica de una solución.
4. Problema de Cauchy: una solución en un intervalo que contiene $x_0$, y $y(x_0)=y_0$.
5. Ejemplo $y'=2$: $y=2x+c$; la condición $y(0)=4$ da $c=4$.

## Qué más pueden preguntar

- Observación: dar una EDO es dar $G$ y $f$ ([[Lec01.pdf#page=7|L1, diap. 7]]).
- EDO de orden $n$: $F(x,y,y',\dots,y^{(n)})=0$ ([[Lec01.pdf#page=6|L1, diap. 6]]).
- ¿Existe solución del problema de Cauchy? Teorema de Peano para $f\in C(G)$ ([[Lec01.pdf#page=11|L1, diap. 11]]).

## Errores típicos

- Olvidar la condición $(x,y(x))\in G$ en la definición de solución ([[Lec01.pdf#page=8|L1, diap. 8]]).
- En el problema de Cauchy el intervalo de la solución debe contener $x_0$ ([[Lec01.pdf#page=10|L1, diap. 10]]).

## Preguntas relacionadas

- [[Q02 Teoremas de existencia y unicidad, soluciones singulares, generales y particulares]] — Teoremas de existencia y unicidad (enunciados). Soluciones singulares, generales y particulares.
- [[Q03 Campo de direcciones]] — Campo de direcciones.
- [[Q05 Ecuación en forma simétrica, problema de Cauchy, punto singular]] — ED de primer orden en forma simétrica. Solución del problema de Cauchy. Punto singular.

## Tarjetas

#flashcards/ode

¿Qué se llama solución de la ecuación $y'=f(x,y)$ en $(a,b)$?::Una función $y(x)$: $\exists y'$ en $(a,b)$, $(x,y(x))\in G$, $y'(x)\equiv f(x,y)$ en $(a,b)$ ([[Lec01.pdf#page=8|L1, diap. 8]])
¿Qué es una curva integral?::La gráfica de una solución $(x,y(x))$ de la ecuación (1.1.1) en $(a,b)$ ([[Lec01.pdf#page=9|L1, diap. 9]])
¿Qué es una solución del problema de Cauchy con datos iniciales $(x_0,y_0)$?::Una solución en $(a,b)\ni x_0$ para la que $y(x_0)=y_0$ ([[Lec01.pdf#page=10|L1, diap. 10]])

## Fuentes

- [[Lec01.pdf#page=6|L1, diap. 6]] · [[Lec01-es#^s6|transcripción Lec01, diapositiva 6]]
- [[Lec01.pdf#page=7|L1, diap. 7]] · [[Lec01-es#^s7|transcripción Lec01, diapositiva 7]]
- [[Lec01.pdf#page=8|L1, diap. 8]] · [[Lec01-es#^s8|transcripción Lec01, diapositiva 8]]
- [[Lec01.pdf#page=9|L1, diap. 9]] · [[Lec01-es#^s9|transcripción Lec01, diapositiva 9]]
- [[Lec01.pdf#page=10|L1, diap. 10]] · [[Lec01-es#^s10|transcripción Lec01, diapositiva 10]]
- [[Lec01.pdf#page=11|L1, diap. 11]] · [[Lec01-es#^s11|transcripción Lec01, diapositiva 11]]

Notas: [[EDO de primer orden resuelta respecto a la derivada]], [[Solución de una EDO en un intervalo]], [[Curva integral]], [[Problema de Cauchy]], [[Ejemplo — problema de Cauchy para y′ = 2]]
