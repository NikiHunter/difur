---
type: exam-question
id: Q08
number: 8
original: "Уравнения с разделенными переменными."
topic: "[[Ecuación con variables separadas]]"
tags: [exam, ode/first-order-methods]
sources: ["[[Lec02.pdf#page=19]]", "[[Lec02-es#^s19]]", "[[Lec03.pdf#page=5]]", "[[Lec03-es#^s5]]", "[[Lec03.pdf#page=6]]", "[[Lec03-es#^s6]]", "[[Lec03.pdf#page=7]]", "[[Lec03-es#^s7]]"]
prereqs: ["[[Ecuación con variables separadas]]", "[[Teorema de la integral de una ecuación con variables separadas]]"]
status: draft
confidence: high
time_to_answer: "5 min"
---
# Q08. Ecuaciones con variables separadas.

> [!abstract] Respuesta en 30 segundos
> La ecuación $m(x)dx+n(y)dy=0$, $m\in C(a,b)$, $n\in C(\alpha,\beta)$, $G=(a,b)\times(\alpha,\beta)$, $m^2(x_0)+n^2(y_0)\neq0$ ([[Lec03.pdf#page=5|L3, diap. 5]]). Por el teorema 1.3.1, $U(x,y)=\int_{x_0}^xm(s)ds+\int_{y_0}^yn(t)dt$ es una integral suave y $U=C$ es la integral general ([[Lec03.pdf#page=6|L3, diap. 6]]).

## Respuesta detallada

### Definiciones

![[Ecuación con variables separadas#^def]]

### Teorema

![[Teorema de la integral de una ecuación con variables separadas#^thm]]

### Demostración

![[Teorema de la integral de una ecuación con variables separadas#^proof]]

### Método

![[Ecuación con variables separadas#^algo]]

## Esquema de la respuesta (qué decir, por orden)

1. Las condiciones sobre $G$, $m$, $n$ y el punto $(x_0,y_0)$.
2. La fórmula $U(x,y)$.
3. Comprobación: $U\in C^1$, el determinante $\begin{vmatrix}m&n\\ m&n\end{vmatrix}=0$, $|m|+|n|\neq0$.
4. La integral general $U=C$.

## Qué más pueden preguntar

- Definiciones de integral e integral suave — Q7 ([[Lec02.pdf#page=19|L2, diap. 19]]).
- Reducción de una ecuación de variables separables a esta forma — Q9 ([[Lec03.pdf#page=7|L3, diap. 7]]).

## Errores típicos

- La suavidad de la integral se deduce de $|m(x)|+|n(y)|\neq0$, es decir, de la condición $m^2+n^2\neq0$ ([[Lec03.pdf#page=6|L3, diap. 6]]).
- El rótulo «…para ecuaciones de variables separables» de la pizarra ⟦A-L03P06⟧ se refiere a la misma fórmula ([[Lec03.pdf#page=6|L3, diap. 6]]).

## Preguntas relacionadas

- [[Q07 Integral e integral suave]] — Los conceptos de integral e integral suave para una ecuación en forma simétrica.
- [[Q09 Ecuaciones de variables separables]] — Ecuaciones de variables separables.
- [[Q10 Ecuaciones exactas]] — Ecuaciones exactas.

## Tarjetas

#flashcards/ode

¿Integral suave de la ecuación $m(x)dx+n(y)dy=0$ (teorema 1.3.1)?::$U(x,y)=\int_{x_0}^xm(s)ds+\int_{y_0}^yn(t)dt$ ([[Lec03.pdf#page=5|L3, diap. 5]])

## Fuentes

- [[Lec02.pdf#page=19|L2, diap. 19]] · [[Lec02-es#^s19|transcripción Lec02, diapositiva 19]]
- [[Lec03.pdf#page=5|L3, diap. 5]] · [[Lec03-es#^s5|transcripción Lec03, diapositiva 5]]
- [[Lec03.pdf#page=6|L3, diap. 6]] · [[Lec03-es#^s6|transcripción Lec03, diapositiva 6]]
- [[Lec03.pdf#page=7|L3, diap. 7]] · [[Lec03-es#^s7|transcripción Lec03, diapositiva 7]]

Notas: [[Ecuación con variables separadas]], [[Teorema de la integral de una ecuación con variables separadas]]
