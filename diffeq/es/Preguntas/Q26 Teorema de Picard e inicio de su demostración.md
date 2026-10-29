---
type: exam-question
id: Q26
number: 26
original: "Теорема Пикара и начало ее доказательства."
topic: "[[Teorema de Picard]]"
tags: [exam, ode/picard]
sources: ["[[Lec05.pdf#page=5]]", "[[Lec05-es#^s5]]", "[[Lec08.pdf#page=4]]", "[[Lec08-es#^s4]]", "[[Lec08.pdf#page=5]]", "[[Lec08-es#^s5]]", "[[Lec08.pdf#page=6]]", "[[Lec08-es#^s6]]", "[[Lec08.pdf#page=7]]", "[[Lec08-es#^s7]]", "[[Lec08.pdf#page=8]]", "[[Lec08-es#^s8]]", "[[Lec08.pdf#page=11]]", "[[Lec08-es#^s11]]", "[[Lec09.pdf#page=4]]", "[[Lec09-es#^s4]]", "[[Lec09.pdf#page=5]]", "[[Lec09-es#^s5]]", "[[Lec09.pdf#page=8]]", "[[Lec09-es#^s8]]", "[[Lec09.pdf#page=10]]", "[[Lec09-es#^s10]]"]
prereqs: ["[[Iteraciones de Picard]]", "[[Teorema de Picard]]", "[[Lema de las ecuaciones integrales equivalentes para sistemas]]"]
status: draft
confidence: medium
time_to_answer: "6 min"
---
# Q26. Teorema de Picard y comienzo de su demostración.

> [!abstract] Respuesta en 30 segundos
> Teorema de Picard 2.4.1: si $f\in C(G)$ y $f\in\mathrm{Lip}_{x,\mathrm{loc}}(G)$, entonces para todo $(t_0,x_0)\in G$ el problema de Cauchy para el sistema normal $\frac{dx}{dt}=f(t,x)$ tiene solución ([[Lec08.pdf#page=4|L8, diap. 4]]). El problema equivale a una ecuación integral (lema 2.4.1) ([[Lec08.pdf#page=5|L8, diap. 5]]); construimos el compacto $R\subset G$, $M\ge\max_R|f|$, $h=\min\{a,\frac bM\}$ y trabajamos en $[t_0,t_0+h]$ ([[Lec08.pdf#page=6|L8, diap. 6]]); aproximaciones de Picard: $\varphi_0\equiv x_0$, $\varphi_{m+1}(t)=x_0+\int_{t_0}^tf(s,\varphi_m(s))ds$ ([[Lec08.pdf#page=7|L8, diap. 7]]).

## Respuesta detallada

### Definiciones

![[Iteraciones de Picard#^def]]

### Teorema

![[Teorema de Picard#^thm]]

![[Lema de las ecuaciones integrales equivalentes para sistemas#^thm]]

### Demostración

![[Teorema de Picard#^proof-start]]

![[Teorema de Picard#^proof-end]]

> [!gap] Demostración del lema 2.4.1
> Para sistemas el lema se da sin demostración (para una ecuación escalar es el lema 1.4.1) ([[Lec08.pdf#page=5|L8, diap. 5]]).

> [!gap] El segmento $[t_0-h,t_0]$
> «Más exactamente, trabajaremos con $[t_0,t_0+h]$»: la segunda mitad del intervalo no se trata ([[Lec08.pdf#page=6|L8, diap. 6]]).

## Esquema de la respuesta (qué decir, por orden)

1. El enunciado del teorema de Picard.
2. Lema 2.4.1: paso a la ecuación integral.
3. $R$, $M$, $h$, como en el teorema de Peano («el intervalo de Peano»).
4. La definición de las aproximaciones de Picard.
5. Plan: lemas 2.4.2–2.4.5.

## Qué más pueden preguntar

- Comparación con Peano: el mismo esquema con la ecuación integral, pero con aproximaciones de Picard en lugar de poligonales de Euler ([[Lec05.pdf#page=5|L5, diap. 5]], [[Lec08.pdf#page=7|L8, diap. 7]]).
- En la pizarra $[t_0-h,t_0+h]$ se llama «intervalo de Peano» ([[Lec08.pdf#page=6|L8, diap. 6]]).

## Errores típicos

- La hipótesis del teorema de Picard no es solo la continuidad, sino también la lipschitzianidad local ([[Lec08.pdf#page=4|L8, diap. 4]]).
- $R$ es un rectángulo cerrado (desigualdades no estrictas); si no, no hay compacidad ([[Lec08.pdf#page=6|L8, diap. 6]]).

## Preguntas relacionadas

- [[Q27 Lema de las propiedades de las iteraciones de Picard]] — Lema sobre las propiedades de las aproximaciones de Picard.
- [[Q28 Lema de la estimación de las iteraciones de Picard]] — Lema de la estimación de las aproximaciones de Picard.
- [[Q29 Lema de la convergencia uniforme de las iteraciones de Picard]] — Lema de la convergencia uniforme de las aproximaciones de Picard.
- [[Q30 Conclusión de la demostración del teorema de Picard]] — Final de la demostración del teorema de Picard.
- [[Q13 Teorema de Peano y lema de la ecuación integral equivalente]] — Teorema de Peano. Lema de la ecuación integral equivalente.

## Tarjetas

#flashcards/ode

¿Teorema de Picard (2.4.1)?::$f\in C(G)$, $f\in\mathrm{Lip}_{x,loc}(G)$ ⇒ $\forall(t_0,x_0)\in G$ el problema de Cauchy para $x'=f(t,x)$ tiene solución ([[Lec08.pdf#page=4|L8, diap. 4]])
¿Aproximaciones de Picard?::$\varphi_0\equiv x_0$, $\varphi_{m+1}(t)=x_0+\int_{t_0}^tf(s,\varphi_m(s))ds$ en $[t_0,t_0+h]$ ([[Lec08.pdf#page=7|L8, diap. 7]])

## Fuentes

- [[Lec05.pdf#page=5|L5, diap. 5]] · [[Lec05-es#^s5|transcripción Lec05, diapositiva 5]]
- [[Lec08.pdf#page=4|L8, diap. 4]] · [[Lec08-es#^s4|transcripción Lec08, diapositiva 4]]
- [[Lec08.pdf#page=5|L8, diap. 5]] · [[Lec08-es#^s5|transcripción Lec08, diapositiva 5]]
- [[Lec08.pdf#page=6|L8, diap. 6]] · [[Lec08-es#^s6|transcripción Lec08, diapositiva 6]]
- [[Lec08.pdf#page=7|L8, diap. 7]] · [[Lec08-es#^s7|transcripción Lec08, diapositiva 7]]
- [[Lec08.pdf#page=8|L8, diap. 8]] · [[Lec08-es#^s8|transcripción Lec08, diapositiva 8]]
- [[Lec08.pdf#page=11|L8, diap. 11]] · [[Lec08-es#^s11|transcripción Lec08, diapositiva 11]]
- [[Lec09.pdf#page=4|L9, diap. 4]] · [[Lec09-es#^s4|transcripción Lec09, diapositiva 4]]
- [[Lec09.pdf#page=5|L9, diap. 5]] · [[Lec09-es#^s5|transcripción Lec09, diapositiva 5]]
- [[Lec09.pdf#page=8|L9, diap. 8]] · [[Lec09-es#^s8|transcripción Lec09, diapositiva 8]]
- [[Lec09.pdf#page=10|L9, diap. 10]] · [[Lec09-es#^s10|transcripción Lec09, diapositiva 10]]

Notas: [[Iteraciones de Picard]], [[Teorema de Picard]], [[Lema de las ecuaciones integrales equivalentes para sistemas]]
