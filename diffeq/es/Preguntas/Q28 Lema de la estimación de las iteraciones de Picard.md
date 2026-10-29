---
type: exam-question
id: Q28
number: 28
original: "Лемма об оценке пикаровских приближений."
topic: "[[Lema de la estimación de las iteraciones de Picard]]"
tags: [exam, ode/picard]
sources: ["[[Lec07.pdf#page=11]]", "[[Lec07-es#^s11]]", "[[Lec08.pdf#page=11]]", "[[Lec08-es#^s11]]", "[[Lec08.pdf#page=12]]", "[[Lec08-es#^s12]]", "[[Lec08.pdf#page=13]]", "[[Lec08-es#^s13]]", "[[Lec09.pdf#page=6]]", "[[Lec09-es#^s6]]"]
prereqs: ["[[Lema de la estimación de las iteraciones de Picard]]"]
status: draft
confidence: high
time_to_answer: "6 min"
---
# Q28. Lema de la estimación de las aproximaciones de Picard.

> [!abstract] Respuesta en 30 segundos
> Lema 2.4.3: $|\varphi_{m+1}(t)-\varphi_m(t)|\le\frac ML\frac{[L(t-t_0)]^{m+1}}{(m+1)!}$ en $[t_0,t_0+h]$ ([[Lec08.pdf#page=11|L8, diap. 11]]). Base: $|\varphi_1-\varphi_0|\le M(t-t_0)$; paso: por el teorema 2.3.2, $f$ es lipschitziana en el compacto $R$ con constante $L$, así que $|\varphi_{m+1}-\varphi_m|\le\int_{t_0}^tL|\varphi_m-\varphi_{m-1}|ds$, y sustituyendo la hipótesis de inducción se obtiene la estimación factorial ([[Lec08.pdf#page=12|L8, diap. 12]], [[Lec08.pdf#page=13|diap. 13]]).

## Respuesta detallada

### Teorema

![[Lema de la estimación de las iteraciones de Picard#^thm]]

### Demostración

![[Lema de la estimación de las iteraciones de Picard#^proof]]

## Esquema de la respuesta (qué decir, por orden)

1. El enunciado del lema 2.4.3.
2. Base $m=0$: $M(t-t_0)=\frac{M}{L}\frac{L(t-t_0)}{1!}$.
3. Paso: la diferencia de las integrales y la lipschitzianidad en el compacto $R$.
4. La integral de $(s-t_0)^m$: la estimación factorial.

## Qué más pueden preguntar

- Cómo se usa: como mayorante de la serie en el lema 2.4.4 ([[Lec09.pdf#page=6|L9, diap. 6]]).
- Lipschitzianidad en un compacto: teorema 2.3.2 ([[Lec07.pdf#page=11|L7, diap. 11]]).

## Errores típicos

- $L$ es la constante de Lipschitz en el compacto $R$ (teorema 2.3.2), no la constante de la condición local ([[Lec08.pdf#page=12|L8, diap. 12]]).
- El paso usa la hipótesis para $m-1$: $|\varphi_m-\varphi_{m-1}|\le\frac ML\frac{[L(s-t_0)]^m}{m!}$ ([[Lec08.pdf#page=13|L8, diap. 13]]).

## Preguntas relacionadas

- [[Q27 Lema de las propiedades de las iteraciones de Picard]] — Lema sobre las propiedades de las aproximaciones de Picard.
- [[Q29 Lema de la convergencia uniforme de las iteraciones de Picard]] — Lema de la convergencia uniforme de las aproximaciones de Picard.
- [[Q25 Teorema de las funciones lipschitzianas en compactos]] — Teorema de las funciones lipschitzianas en compactos.

## Tarjetas

#flashcards/ode

¿Estimación factorial de las aproximaciones de Picard?::$|\varphi_{m+1}-\varphi_m|\le\frac ML\frac{[L(t-t_0)]^{m+1}}{(m+1)!}$ ([[Lec08.pdf#page=11|L8, diap. 11]])

## Fuentes

- [[Lec07.pdf#page=11|L7, diap. 11]] · [[Lec07-es#^s11|transcripción Lec07, diapositiva 11]]
- [[Lec08.pdf#page=11|L8, diap. 11]] · [[Lec08-es#^s11|transcripción Lec08, diapositiva 11]]
- [[Lec08.pdf#page=12|L8, diap. 12]] · [[Lec08-es#^s12|transcripción Lec08, diapositiva 12]]
- [[Lec08.pdf#page=13|L8, diap. 13]] · [[Lec08-es#^s13|transcripción Lec08, diapositiva 13]]
- [[Lec09.pdf#page=6|L9, diap. 6]] · [[Lec09-es#^s6|transcripción Lec09, diapositiva 6]]

Notas: [[Lema de la estimación de las iteraciones de Picard]]
