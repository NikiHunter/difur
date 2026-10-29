---
type: exam-question
id: Q27
number: 27
original: "Лемма о свойствах пикаровских приближений."
topic: "[[Lema de las propiedades de las iteraciones de Picard]]"
tags: [exam, ode/picard]
sources: ["[[Lec08.pdf#page=7]]", "[[Lec08-es#^s7]]", "[[Lec08.pdf#page=8]]", "[[Lec08-es#^s8]]", "[[Lec08.pdf#page=9]]", "[[Lec08-es#^s9]]", "[[Lec08.pdf#page=10]]", "[[Lec08-es#^s10]]", "[[Lec08.pdf#page=12]]", "[[Lec08-es#^s12]]"]
prereqs: ["[[Iteraciones de Picard]]", "[[Lema de las propiedades de las iteraciones de Picard]]"]
status: draft
confidence: high
time_to_answer: "5 min"
---
# Q27. Lema sobre las propiedades de las aproximaciones de Picard.

> [!abstract] Respuesta en 30 segundos
> Lema 2.4.2: todas las aproximaciones de Picard $\varphi_m$ están definidas y son continuas en $[t_0,t_0+h]$, y $(t,\varphi_m(t))\in R$ ([[Lec08.pdf#page=8|L8, diap. 8]]). Inducción sobre $m$: $\varphi_0\equiv x_0$; si $(s,\varphi_m(s))\in R$, entonces $f(s,\varphi_m(s))$ está definida y es continua, la integral es continua ([[Lec08.pdf#page=9|L8, diap. 9]]) y $|\varphi_{m+1}(t)-x_0|\le M|t-t_0|\le Mh\le b$ ([[Lec08.pdf#page=10|L8, diap. 10]]).

## Respuesta detallada

### Definiciones

![[Iteraciones de Picard#^def]]

### Teorema

![[Lema de las propiedades de las iteraciones de Picard#^thm]]

### Demostración

![[Lema de las propiedades de las iteraciones de Picard#^proof]]

## Esquema de la respuesta (qué decir, por orden)

1. El enunciado del lema 2.4.2.
2. Base: $\varphi_0\equiv x_0$.
3. Paso: $\varphi_{m+1}$ está definida y es continua.
4. Paso: $(t,\varphi_{m+1}(t))\in R$, la estimación $|\varphi_{m+1}-x_0|\le Mh\le b$.

## Qué más pueden preguntar

- Para qué sirve el lema: sin $(t,\varphi_m(t))\in R$ no se puede aplicar $|f|\le M$ ni la condición de Lipschitz en un compacto ([[Lec08.pdf#page=12|L8, diap. 12]]).

## Errores típicos

- La desigualdad clave $Mh\le b$, por la elección de $h=\min\{a,\frac bM\}$ ([[Lec08.pdf#page=10|L8, diap. 10]]).
- Se comprueban las dos condiciones: $|t-t_0|\le h\le a$ y $|x-x_0|\le b$ ([[Lec08.pdf#page=10|L8, diap. 10]]).

## Preguntas relacionadas

- [[Q26 Teorema de Picard e inicio de su demostración]] — Teorema de Picard y comienzo de su demostración.
- [[Q28 Lema de la estimación de las iteraciones de Picard]] — Lema de la estimación de las aproximaciones de Picard.

## Tarjetas

#flashcards/ode

¿Lema 2.4.2 de las aproximaciones de Picard?::Todas las $\varphi_m$ están definidas y son continuas en $[t_0,t_0+h]$, y $(t,\varphi_m(t))\in R$ ([[Lec08.pdf#page=8|L8, diap. 8]])

## Fuentes

- [[Lec08.pdf#page=7|L8, diap. 7]] · [[Lec08-es#^s7|transcripción Lec08, diapositiva 7]]
- [[Lec08.pdf#page=8|L8, diap. 8]] · [[Lec08-es#^s8|transcripción Lec08, diapositiva 8]]
- [[Lec08.pdf#page=9|L8, diap. 9]] · [[Lec08-es#^s9|transcripción Lec08, diapositiva 9]]
- [[Lec08.pdf#page=10|L8, diap. 10]] · [[Lec08-es#^s10|transcripción Lec08, diapositiva 10]]
- [[Lec08.pdf#page=12|L8, diap. 12]] · [[Lec08-es#^s12|transcripción Lec08, diapositiva 12]]

Notas: [[Iteraciones de Picard]], [[Lema de las propiedades de las iteraciones de Picard]]
