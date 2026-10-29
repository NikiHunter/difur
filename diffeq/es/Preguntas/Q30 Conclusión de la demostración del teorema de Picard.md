---
type: exam-question
id: Q30
number: 30
original: "Завершение доказательства теоремы Пикара."
topic: "[[Lema del límite de las iteraciones de Picard]]"
tags: [exam, ode/picard]
sources: ["[[Lec08.pdf#page=5]]", "[[Lec08-es#^s5]]", "[[Lec08.pdf#page=6]]", "[[Lec08-es#^s6]]", "[[Lec08.pdf#page=8]]", "[[Lec08-es#^s8]]", "[[Lec08.pdf#page=11]]", "[[Lec08-es#^s11]]", "[[Lec09.pdf#page=5]]", "[[Lec09-es#^s5]]", "[[Lec09.pdf#page=8]]", "[[Lec09-es#^s8]]", "[[Lec09.pdf#page=9]]", "[[Lec09-es#^s9]]", "[[Lec09.pdf#page=10]]", "[[Lec09-es#^s10]]"]
prereqs: ["[[Lema del límite de las iteraciones de Picard]]", "[[Teorema de Picard]]"]
status: draft
confidence: medium
time_to_answer: "5 min"
---
# Q30. Final de la demostración del teorema de Picard.

> [!abstract] Respuesta en 30 segundos
> Lema 2.4.5: el límite $\varphi$ de las aproximaciones de Picard es solución de la ecuación integral ([[Lec09.pdf#page=8|L9, diap. 8]]). $\varphi$ es continua por ser límite uniforme, $(t,\varphi(t))\in R$ por ser cerrado $R$; pasamos al límite en $\varphi_{m+1}=x_0+\int_{t_0}^tf(s,\varphi_m(s))ds$ ([[Lec09.pdf#page=9|L9, diap. 9]]): $|\int f(s,\varphi_m)ds-\int f(s,\varphi)ds|\le Lh\max|\varphi_m-\varphi|\to0$ — «¡Y el teorema de Picard queda demostrado!» ([[Lec09.pdf#page=10|L9, diap. 10]]).

## Respuesta detallada

### Teorema

![[Lema del límite de las iteraciones de Picard#^thm]]

### Demostración

![[Lema del límite de las iteraciones de Picard#^proof]]

![[Teorema de Picard#^proof-end]]

> [!gap] El segmento $[t_0-h,t_0]$
> La solución se construye en $[t_0,t_0+h]$ ([[Lec08.pdf#page=6|L8, diap. 6]]).

## Esquema de la respuesta (qué decir, por orden)

1. El enunciado del lema 2.4.5.
2. 1) Continuidad del límite.
3. 2) $(t,\varphi(t))\in R$.
4. 3) Paso al límite bajo la integral mediante la condición de Lipschitz en un compacto.
5. Conclusión: solución de la ecuación integral ⇒ solución del problema de Cauchy (lema 2.4.1).

## Qué más pueden preguntar

- Por qué una solución de la ecuación integral es solución del problema de Cauchy: lema 2.4.1 ([[Lec08.pdf#page=5|L8, diap. 5]]).

## Errores típicos

- Para estimar la diferencia de las integrales hace falta la lipschitzianidad en el compacto $R$, no solo la continuidad de $f$ ([[Lec09.pdf#page=10|L9, diap. 10]]).

## Preguntas relacionadas

- [[Q29 Lema de la convergencia uniforme de las iteraciones de Picard]] — Lema de la convergencia uniforme de las aproximaciones de Picard.
- [[Q26 Teorema de Picard e inicio de su demostración]] — Teorema de Picard y comienzo de su demostración.
- [[Q33 Teorema de unicidad]] — Teorema de unicidad.

## Tarjetas

#flashcards/ode

¿Cómo se estima la diferencia de las integrales en el lema 2.4.5?::$\le L\max_{[t_0,t_0+h]}|\varphi_m-\varphi|\cdot(t-t_0)\le Lh\max|\varphi_m-\varphi|\to0$ ([[Lec09.pdf#page=10|L9, diap. 10]])

## Fuentes

- [[Lec08.pdf#page=5|L8, diap. 5]] · [[Lec08-es#^s5|transcripción Lec08, diapositiva 5]]
- [[Lec08.pdf#page=6|L8, diap. 6]] · [[Lec08-es#^s6|transcripción Lec08, diapositiva 6]]
- [[Lec08.pdf#page=8|L8, diap. 8]] · [[Lec08-es#^s8|transcripción Lec08, diapositiva 8]]
- [[Lec08.pdf#page=11|L8, diap. 11]] · [[Lec08-es#^s11|transcripción Lec08, diapositiva 11]]
- [[Lec09.pdf#page=5|L9, diap. 5]] · [[Lec09-es#^s5|transcripción Lec09, diapositiva 5]]
- [[Lec09.pdf#page=8|L9, diap. 8]] · [[Lec09-es#^s8|transcripción Lec09, diapositiva 8]]
- [[Lec09.pdf#page=9|L9, diap. 9]] · [[Lec09-es#^s9|transcripción Lec09, diapositiva 9]]
- [[Lec09.pdf#page=10|L9, diap. 10]] · [[Lec09-es#^s10|transcripción Lec09, diapositiva 10]]

Notas: [[Lema del límite de las iteraciones de Picard]], [[Teorema de Picard]]
