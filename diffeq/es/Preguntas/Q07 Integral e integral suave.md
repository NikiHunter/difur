---
type: exam-question
id: Q07
number: 7
original: "Понятия интеграла и гладкого интеграла для уравнения в симметричной форме."
topic: "[[Integral de una ecuación en forma simétrica]]"
tags: [exam, ode/symmetric-form]
sources: ["[[Lec02.pdf#page=19]]", "[[Lec02-es#^s19]]", "[[Lec02.pdf#page=20]]", "[[Lec02-es#^s20]]", "[[Lec02.pdf#page=21]]", "[[Lec02-es#^s21]]", "[[Lec02.pdf#page=22]]", "[[Lec02-es#^s22]]", "[[Lec02.pdf#page=23]]", "[[Lec02-es#^s23]]", "[[Lec02.pdf#page=24]]", "[[Lec02-es#^s24]]", "[[Lec03.pdf#page=5]]", "[[Lec03-es#^s5]]", "[[Lec03.pdf#page=8]]", "[[Lec03-es#^s8]]"]
prereqs: ["[[Integral de una ecuación en forma simétrica]]", "[[Integral general]]", "[[Teorema de la integral suave]]"]
status: draft
confidence: high
time_to_answer: "8 min"
---
# Q07. Los conceptos de integral e integral suave para una ecuación en forma simétrica.

> [!abstract] Respuesta en 30 segundos
> Una integral de la ecuación $m\,dx+n\,dy=0$ es una función $u\in C^1(G)$ para la que $\begin{vmatrix}u_x&u_y\\ m&n\end{vmatrix}\equiv0$ en $G$; la integral es suave si $|u_x|+|u_y|\neq0$ en $G$ ([[Lec02.pdf#page=19|L2, diap. 19]]). Para una integral suave y un punto no singular, la ecuación $u(x,y)=u(x_0,y_0)$ tiene solución y da una solución del problema de Cauchy (teorema 1.2.4) ([[Lec02.pdf#page=20|L2, diap. 20]]); $u(x,y)=c$ es la integral general, y a lo largo de una solución $u(x,\varphi(x))=const$ (teorema 1.2.5) ([[Lec02.pdf#page=24|L2, diap. 24]]).

## Respuesta detallada

### Definiciones

![[Integral de una ecuación en forma simétrica#^def]]

![[Integral de una ecuación en forma simétrica#^def2]]

![[Integral general#^def]]

### Teorema

![[Teorema de la integral suave#^thm]]

![[Integral general#^thm]]

### Demostración

![[Teorema de la integral suave#^proof]]

> [!gap] La demostración del teorema 1.2.5 no aparece en las diapositivas
> Solo se da el enunciado ([[Lec02.pdf#page=24|L2, diap. 24]]).

## Esquema de la respuesta (qué decir, por orden)

1. Definición 1.2.5: $u\in C^1(G)$ y el determinante ≡ 0.
2. Definición 1.2.6: integral suave.
3. El teorema 1.2.4 y su demostración mediante el teorema de la función implícita.
4. La integral general y el teorema 1.2.5 (sin demostración en las diapositivas).

## Qué más pueden preguntar

- La integral de una ecuación con variables separadas es suave (teorema 1.3.1) ([[Lec03.pdf#page=5|L3, diap. 5]]).
- La integral de una ecuación exacta (teorema 1.3.2) ([[Lec03.pdf#page=8|L3, diap. 8]]).

## Errores típicos

- La suavidad significa $|u_x|+|u_y|\neq0$, no solo $u\in C^1$ ([[Lec02.pdf#page=19|L2, diap. 19]]).
- La demostración del teorema 1.2.4 en las pizarras tiene dos lapsus — ⟦T-L02P21⟧ (la condición $\neq0$) y ⟦T-L02P23⟧ (un signo menos sobrante) ([[Lec02.pdf#page=21|L2, diap. 21]], [[Lec02.pdf#page=23|diap. 23]]).

## Preguntas relacionadas

- [[Q05 Ecuación en forma simétrica, problema de Cauchy, punto singular]] — ED de primer orden en forma simétrica. Solución del problema de Cauchy. Punto singular.
- [[Q06 Existencia y unicidad para ecuaciones en forma simétrica]] — Teoremas de existencia y unicidad de la solución del problema de Cauchy para una ED de primer orden en forma simétrica.
- [[Q08 Ecuaciones con variables separadas]] — Ecuaciones con variables separadas.
- [[Q10 Ecuaciones exactas]] — Ecuaciones exactas.

## Tarjetas

#flashcards/ode

¿Qué se llama integral de la ecuación $m\,dx+n\,dy=0$?::$u\in C^1(G)$ y $\begin{vmatrix}u_x&u_y\\ m&n\end{vmatrix}\equiv0$ en $G$ ([[Lec02.pdf#page=19|L2, diap. 19]])
¿Cuándo se dice que una integral es suave?::Si $|u_x|+|u_y|\neq0$ en $G$ ([[Lec02.pdf#page=19|L2, diap. 19]])
¿Qué afirma el teorema 1.2.4?::Para una integral suave y un $(x_0,y_0)$ no singular, la ecuación $u(x,y)=u(x_0,y_0)$ tiene solución: $y=\varphi(x)$ o $x=\psi(y)$ es solución del problema de Cauchy ([[Lec02.pdf#page=20|L2, diap. 20]])

## Fuentes

- [[Lec02.pdf#page=19|L2, diap. 19]] · [[Lec02-es#^s19|transcripción Lec02, diapositiva 19]]
- [[Lec02.pdf#page=20|L2, diap. 20]] · [[Lec02-es#^s20|transcripción Lec02, diapositiva 20]]
- [[Lec02.pdf#page=21|L2, diap. 21]] · [[Lec02-es#^s21|transcripción Lec02, diapositiva 21]]
- [[Lec02.pdf#page=22|L2, diap. 22]] · [[Lec02-es#^s22|transcripción Lec02, diapositiva 22]]
- [[Lec02.pdf#page=23|L2, diap. 23]] · [[Lec02-es#^s23|transcripción Lec02, diapositiva 23]]
- [[Lec02.pdf#page=24|L2, diap. 24]] · [[Lec02-es#^s24|transcripción Lec02, diapositiva 24]]
- [[Lec03.pdf#page=5|L3, diap. 5]] · [[Lec03-es#^s5|transcripción Lec03, diapositiva 5]]
- [[Lec03.pdf#page=8|L3, diap. 8]] · [[Lec03-es#^s8|transcripción Lec03, diapositiva 8]]

Notas: [[Integral de una ecuación en forma simétrica]], [[Integral general]], [[Teorema de la integral suave]]
