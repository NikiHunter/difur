---
type: exam-question
id: Q12
number: 12
original: "Линейное уравнение первого порядка."
topic: "[[Ecuación lineal de primer orden]]"
tags: [exam, ode/first-order-methods]
sources: ["[[Lec04.pdf#page=4]]", "[[Lec04-es#^s4]]", "[[Lec04.pdf#page=5]]", "[[Lec04-es#^s5]]", "[[Lec04.pdf#page=6]]", "[[Lec04-es#^s6]]", "[[Lec15.pdf#page=27]]", "[[Lec15-es#^s27]]"]
prereqs: ["[[Ecuación lineal de primer orden]]", "[[Resolución de la ecuación lineal de primer orden]]"]
status: draft
confidence: high
time_to_answer: "7 min"
---
# Q12. Ecuación lineal de primer orden.

> [!abstract] Respuesta en 30 segundos
> La ecuación lineal $y'=p(x)y+q(x)$, $p,q\in C(a,b)$, $G=(a,b)\times\mathbb{R}$; la solución general es $y=e^{\int p\,dx}\bigl(C+\int e^{-\int p\,dx}q\,dx\bigr)$ y la solución del problema de Cauchy es $y=e^{\int_{x_0}^xp(t)dt}\bigl(y_0+\int_{x_0}^xe^{-\int_{x_0}^sp(t)dt}q(s)ds\bigr)$ ([[Lec04.pdf#page=4|L4, diap. 4]]). La fórmula de la solución general se deduce con la sustitución $y=u\cdot v$: $v$ se elige a partir de $v'-pv=0$ y luego $u'v=q$ ([[Lec04.pdf#page=5|L4, diap. 5]], [[Lec04.pdf#page=6|diap. 6]]).

## Respuesta detallada

### Definiciones

![[Ecuación lineal de primer orden#^def]]

### Teorema

![[Ecuación lineal de primer orden#^thm]]

### Método

![[Resolución de la ecuación lineal de primer orden#^algo]]

> [!gap] La fórmula del problema de Cauchy sin deducción
> En las pizarras solo se deduce la fórmula de la solución general; la del problema de Cauchy se da sin deducción ([[Lec04.pdf#page=4|L4, diap. 4]]).

## Esquema de la respuesta (qué decir, por orden)

1. La forma de la ecuación; $G$ es una franja vertical.
2. La sustitución $y=uv$ y la elección $v=e^{\int p\,dx}$ (la constante $C=0$).
3. Cálculo de $u=\int q/v\,dx+C$.
4. La fórmula final de la solución general; la fórmula del problema de Cauchy.

## Qué más pueden preguntar

- La misma fórmula se obtiene por el método de Lagrange para sistemas con $n=1$ ([[Lec15.pdf#page=27|L15, diap. 27]]).
- Por qué basta con una función $v$ ($C=0$ en $(*)$) ([[Lec04.pdf#page=5|L4, diap. 5]]).

## Errores típicos

- En la integral interior de la fórmula del problema de Cauchy el límite superior es $s$ ([[Lec04.pdf#page=4|L4, diap. 4]]).
- Las pizarras no dan nombre al método: es la sustitución $y=u\cdot v$ ([[Lec04.pdf#page=5|L4, diap. 5]]).

## Preguntas relacionadas

- [[Q09 Ecuaciones de variables separables]] — Ecuaciones de variables separables.
- [[Q60 Justificación del método de Lagrange para sistemas lineales]] — Justificación del método de Lagrange para sistemas lineales (método de variación de la constante arbitraria).

## Tarjetas

#flashcards/ode

¿Solución general de la ecuación $y'=p(x)y+q(x)$?::$y=e^{\int p\,dx}\bigl(C+\int e^{-\int p\,dx}q\,dx\bigr)$ ([[Lec04.pdf#page=4|L4, diap. 4]])
¿Cómo se elige $v$ en la sustitución $y=uv$?::A partir de $v'-pv=0$ con $C=0$: $v=e^{\int p(x)dx}$ ([[Lec04.pdf#page=5|L4, diap. 5]])

## Fuentes

- [[Lec04.pdf#page=4|L4, diap. 4]] · [[Lec04-es#^s4|transcripción Lec04, diapositiva 4]]
- [[Lec04.pdf#page=5|L4, diap. 5]] · [[Lec04-es#^s5|transcripción Lec04, diapositiva 5]]
- [[Lec04.pdf#page=6|L4, diap. 6]] · [[Lec04-es#^s6|transcripción Lec04, diapositiva 6]]
- [[Lec15.pdf#page=27|L15, diap. 27]] · [[Lec15-es#^s27|transcripción Lec15, diapositiva 27]]

Notas: [[Ecuación lineal de primer orden]], [[Resolución de la ecuación lineal de primer orden]]
