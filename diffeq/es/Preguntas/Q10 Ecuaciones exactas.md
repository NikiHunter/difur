---
type: exam-question
id: Q10
number: 10
original: "Уравнения в полных дифференциалах."
topic: "[[Ecuación exacta]]"
tags: [exam, ode/first-order-methods]
sources: ["[[Lec03.pdf#page=8]]", "[[Lec03-es#^s8]]", "[[Lec03.pdf#page=9]]", "[[Lec03-es#^s9]]", "[[Lec03.pdf#page=10]]", "[[Lec03-es#^s10]]", "[[Lec03.pdf#page=11]]", "[[Lec03-es#^s11]]", "[[Lec03.pdf#page=12]]", "[[Lec03-es#^s12]]", "[[Lec03.pdf#page=13]]", "[[Lec03-es#^s13]]", "[[Lec03.pdf#page=14]]", "[[Lec03-es#^s14]]", "[[Lec03.pdf#page=15]]", "[[Lec03-es#^s15]]"]
prereqs: ["[[Ecuación exacta]]", "[[Teorema de la integral de una ecuación exacta]]", "[[Criterio de ecuación exacta]]", "[[Resolución de la ecuación exacta]]"]
status: draft
confidence: high
time_to_answer: "10 min"
---
# Q10. Ecuaciones exactas.

> [!abstract] Respuesta en 30 segundos
> La ecuación $m\,dx+n\,dy=0$ ($m,n\in C(G)$) es exacta si $\exists u\in C^1(G)$: $u_x=m$, $u_y=n$; tal $u$ es una integral (teorema 1.3.2) ([[Lec03.pdf#page=8|L3, diap. 8]]). En un rectángulo $G$ con $m,n\in C^1(G)$ el criterio es $\frac{\partial m}{\partial y}=\frac{\partial n}{\partial x}$ (teorema 1.3.3) ([[Lec03.pdf#page=10|L3, diap. 10]]); $u$ se halla con la fórmula $u=\int_{x_0}^xm(s,y)ds+\int_{y_0}^yn(x_0,t)dt$ ([[Lec03.pdf#page=14|L3, diap. 14]]).

## Respuesta detallada

### Definiciones

![[Ecuación exacta#^def]]

### Teorema

![[Teorema de la integral de una ecuación exacta#^thm]]

![[Criterio de ecuación exacta#^thm]]

### Demostración

![[Teorema de la integral de una ecuación exacta#^proof]]

![[Criterio de ecuación exacta#^proof]]

### Método

![[Resolución de la ecuación exacta#^algo]]

## Esquema de la respuesta (qué decir, por orden)

1. La definición 1.3.1 y la diferencial total $du$.
2. Teorema 1.3.2: $u$ es una integral.
3. Teorema 1.3.3: la necesidad mediante la igualdad de las derivadas cruzadas.
4. Suficiencia: construimos $u$ integrando respecto a $x$ y elegimos $\varphi(y)$.
5. Las fórmulas finales para $u$ (dos).

## Qué más pueden preguntar

- La segunda fórmula: «si hubiéramos empezado por la recta vertical» ([[Lec03.pdf#page=13|L3, diap. 13]]).
- Derivación de una integral respecto a un parámetro: un recordatorio en la pizarra ([[Lec03.pdf#page=12|L3, diap. 12]]).
- Si el criterio no se cumple: el factor integrante, Q11 ([[Lec03.pdf#page=15|L3, diap. 15]]).

## Errores típicos

- El teorema 1.3.3 se demuestra para un rectángulo $G=(a,b)\times(\alpha,\beta)$ y $m,n\in C^1(G)$ ([[Lec03.pdf#page=10|L3, diap. 10]]).
- En el segundo término de la fórmula $x$ está fijo: $n(x_0,t)$ ([[Lec03.pdf#page=14|L3, diap. 14]]).

## Preguntas relacionadas

- [[Q07 Integral e integral suave]] — Los conceptos de integral e integral suave para una ecuación en forma simétrica.
- [[Q11 Factor integrante]] — Factor integrante. Teorema de existencia de un factor integrante.
- [[Q08 Ecuaciones con variables separadas]] — Ecuaciones con variables separadas.

## Tarjetas

#flashcards/ode

¿Criterio de ecuación exacta (teorema 1.3.3)?::En $G=(a,b)\times(\alpha,\beta)$, $m,n\in C^1(G)$: la ecuación es exacta ⇔ $\partial m/\partial y=\partial n/\partial x$ ([[Lec03.pdf#page=10|L3, diap. 10]])
¿Fórmula de $u$ en una ecuación exacta?::$u=\int_{x_0}^xm(s,y)ds+\int_{y_0}^yn(x_0,t)dt$ o $\int_{x_0}^xm(s,y_0)ds+\int_{y_0}^yn(x,t)dt$ ([[Lec03.pdf#page=14|L3, diap. 14]])

## Fuentes

- [[Lec03.pdf#page=8|L3, diap. 8]] · [[Lec03-es#^s8|transcripción Lec03, diapositiva 8]]
- [[Lec03.pdf#page=9|L3, diap. 9]] · [[Lec03-es#^s9|transcripción Lec03, diapositiva 9]]
- [[Lec03.pdf#page=10|L3, diap. 10]] · [[Lec03-es#^s10|transcripción Lec03, diapositiva 10]]
- [[Lec03.pdf#page=11|L3, diap. 11]] · [[Lec03-es#^s11|transcripción Lec03, diapositiva 11]]
- [[Lec03.pdf#page=12|L3, diap. 12]] · [[Lec03-es#^s12|transcripción Lec03, diapositiva 12]]
- [[Lec03.pdf#page=13|L3, diap. 13]] · [[Lec03-es#^s13|transcripción Lec03, diapositiva 13]]
- [[Lec03.pdf#page=14|L3, diap. 14]] · [[Lec03-es#^s14|transcripción Lec03, diapositiva 14]]
- [[Lec03.pdf#page=15|L3, diap. 15]] · [[Lec03-es#^s15|transcripción Lec03, diapositiva 15]]

Notas: [[Ecuación exacta]], [[Teorema de la integral de una ecuación exacta]], [[Criterio de ecuación exacta]], [[Resolución de la ecuación exacta]]
