---
type: exam-question
id: Q29
number: 29
original: "Лемма о равномерной сходимости пикаровских приближений."
topic: "[[Lema de la convergencia uniforme de las iteraciones de Picard]]"
tags: [exam, ode/picard]
sources: ["[[Lec09.pdf#page=5]]", "[[Lec09-es#^s5]]", "[[Lec09.pdf#page=6]]", "[[Lec09-es#^s6]]", "[[Lec09.pdf#page=7]]", "[[Lec09-es#^s7]]", "[[Lec09.pdf#page=8]]", "[[Lec09-es#^s8]]"]
prereqs: ["[[Lema de la convergencia uniforme de las iteraciones de Picard]]"]
status: draft
confidence: high
time_to_answer: "5 min"
---
# Q29. Lema de la convergencia uniforme de las aproximaciones de Picard.

> [!abstract] Respuesta en 30 segundos
> Lema 2.4.4: $\varphi_m\rightrightarrows\varphi$ en $[t_0,t_0+h]$ ([[Lec09.pdf#page=5|L9, diap. 5]]). Las sumas parciales de la serie $\varphi_0+\sum(\varphi_m-\varphi_{m-1})$ son $\varphi_k$; por el lema 2.4.3 los términos de la serie están mayorados por los números $a_m=\frac ML\frac{(Lh)^m}{m!}$ ([[Lec09.pdf#page=6|L9, diap. 6]]), y $\sum a_m\le\frac MLe^{Lh}$ converge: por el criterio de Weierstrass la serie, y con ella la sucesión, convergen uniformemente ([[Lec09.pdf#page=7|L9, diap. 7]]).

## Respuesta detallada

### Teorema

![[Lema de la convergencia uniforme de las iteraciones de Picard#^thm]]

### Demostración

![[Lema de la convergencia uniforme de las iteraciones de Picard#^proof]]

## Esquema de la respuesta (qué decir, por orden)

1. La serie $\varphi_0+\sum(\varphi_m-\varphi_{m-1})$ y sus sumas parciales.
2. El criterio de Weierstrass.
3. El mayorante $a_m$ del lema 2.4.3 y la convergencia de $\sum a_m$.
4. Conclusión: convergencia uniforme de $\varphi_m$.

## Qué más pueden preguntar

- El criterio de Weierstrass: un recordatorio en la pizarra ([[Lec09.pdf#page=6|L9, diap. 6]]).
- Lo que sigue: lema 2.4.5, Q30 ([[Lec09.pdf#page=8|L9, diap. 8]]).

## Errores típicos

- La uniformidad la da precisamente el criterio de Weierstrass: el mayorante $a_m$ no depende de $t$ ([[Lec09.pdf#page=6|L9, diap. 6]], [[Lec09.pdf#page=7|diap. 7]]).

## Preguntas relacionadas

- [[Q28 Lema de la estimación de las iteraciones de Picard]] — Lema de la estimación de las aproximaciones de Picard.
- [[Q30 Conclusión de la demostración del teorema de Picard]] — Final de la demostración del teorema de Picard.

## Tarjetas

#flashcards/ode

¿Mayorante de la serie en el lema 2.4.4?::$a_m=\frac ML\frac{(Lh)^m}{m!}$, $\sum a_m\le\frac MLe^{Lh}$ ([[Lec09.pdf#page=7|L9, diap. 7]])

## Fuentes

- [[Lec09.pdf#page=5|L9, diap. 5]] · [[Lec09-es#^s5|transcripción Lec09, diapositiva 5]]
- [[Lec09.pdf#page=6|L9, diap. 6]] · [[Lec09-es#^s6|transcripción Lec09, diapositiva 6]]
- [[Lec09.pdf#page=7|L9, diap. 7]] · [[Lec09-es#^s7|transcripción Lec09, diapositiva 7]]
- [[Lec09.pdf#page=8|L9, diap. 8]] · [[Lec09-es#^s8|transcripción Lec09, diapositiva 8]]

Notas: [[Lema de la convergencia uniforme de las iteraciones de Picard]]
