---
type: exam-question
id: Q09
number: 9
original: "Уравнения с разделяющимися переменными."
topic: "[[Ecuación de variables separables]]"
tags: [exam, ode/first-order-methods]
sources: ["[[Lec02.pdf#page=6]]", "[[Lec02-es#^s6]]", "[[Lec03.pdf#page=5]]", "[[Lec03-es#^s5]]", "[[Lec03.pdf#page=6]]", "[[Lec03-es#^s6]]", "[[Lec03.pdf#page=7]]", "[[Lec03-es#^s7]]"]
prereqs: ["[[Ecuación de variables separables]]", "[[Teorema de la integral de una ecuación con variables separadas]]", "[[Separación de variables]]"]
status: draft
confidence: high
time_to_answer: "5 min"
---
# Q09. Ecuaciones de variables separables.

> [!abstract] Respuesta en 30 segundos
> La ecuación $m_1(x)n_1(y)dx+m_2(x)n_2(y)dy=0$, $m_1,m_2\in C(a,b)$, $n_1,n_2\in C(\alpha,\beta)$, $G=(a,b)\times(\alpha,\beta)$ ([[Lec03.pdf#page=7|L3, diap. 7]]). Dividiendo entre $m_2(x)n_1(y)$, en $G\setminus\{m_2(x)n_1(y)=0\}$ obtenemos una ecuación con variables separadas $\frac{m_1}{m_2}dx+\frac{n_2}{n_1}dy=0$; al dividir pueden perderse soluciones, por eso se comprueban aparte $m_2(x)\equiv0$ y $n_1(y)\equiv0$ ([[Lec03.pdf#page=7|L3, diap. 7]]).

## Respuesta detallada

### Definiciones

![[Ecuación de variables separables#^def]]

### Teorema

![[Teorema de la integral de una ecuación con variables separadas#^thm]]

### Método

![[Separación de variables#^algo]]

## Esquema de la respuesta (qué decir, por orden)

1. La forma de la ecuación y las condiciones sobre las funciones.
2. División entre $m_2(x)n_1(y)$ fuera del conjunto de ceros.
3. La ecuación con variables separadas obtenida y su integral general.
4. Comprobación de las soluciones perdidas $m_2\equiv0$, $n_1\equiv0$.

## Qué más pueden preguntar

- Por qué $\int m+\int n$ es una integral suave — Q8 ([[Lec03.pdf#page=6|L3, diap. 6]]).
- La relación con una ecuación en forma simétrica ([[Lec02.pdf#page=6|L2, diap. 6]]).

## Errores típicos

- Olvidar las «candidatas» $m_2(x)\equiv0$ y $n_1(y)\equiv0$ ([[Lec03.pdf#page=7|L3, diap. 7]]).
- Solo se puede dividir fuera del conjunto $\{(x,y):m_2(x)n_1(y)=0\}$ ([[Lec03.pdf#page=7|L3, diap. 7]]).

## Preguntas relacionadas

- [[Q08 Ecuaciones con variables separadas]] — Ecuaciones con variables separadas.
- [[Q10 Ecuaciones exactas]] — Ecuaciones exactas.
- [[Q12 Ecuación lineal de primer orden]] — Ecuación lineal de primer orden.

## Tarjetas

#flashcards/ode

¿Qué hay que comprobar aparte tras dividir entre $m_2(x)n_1(y)$?::Las candidatas a solución $m_2(x)\equiv0$ y $n_1(y)\equiv0$: pueden haberse perdido al dividir ([[Lec03.pdf#page=7|L3, diap. 7]])

## Fuentes

- [[Lec02.pdf#page=6|L2, diap. 6]] · [[Lec02-es#^s6|transcripción Lec02, diapositiva 6]]
- [[Lec03.pdf#page=5|L3, diap. 5]] · [[Lec03-es#^s5|transcripción Lec03, diapositiva 5]]
- [[Lec03.pdf#page=6|L3, diap. 6]] · [[Lec03-es#^s6|transcripción Lec03, diapositiva 6]]
- [[Lec03.pdf#page=7|L3, diap. 7]] · [[Lec03-es#^s7|transcripción Lec03, diapositiva 7]]

Notas: [[Ecuación de variables separables]], [[Teorema de la integral de una ecuación con variables separadas]], [[Separación de variables]]
