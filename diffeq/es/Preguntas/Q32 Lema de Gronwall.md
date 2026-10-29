---
type: exam-question
id: Q32
number: 32
original: "Лемма Гронуолла."
topic: "[[Lema de Gronwall]]"
tags: [exam, ode/uniqueness]
sources: ["[[Lec09.pdf#page=12]]", "[[Lec09-es#^s12]]", "[[Lec09.pdf#page=13]]", "[[Lec09-es#^s13]]", "[[Lec09.pdf#page=14]]", "[[Lec09-es#^s14]]", "[[Lec10.pdf#page=7]]", "[[Lec10-es#^s7]]"]
prereqs: ["[[Lema de Gronwall]]"]
status: draft
confidence: high
time_to_answer: "6 min"
---
# Q32. Lema de Gronwall.

> [!abstract] Respuesta en 30 segundos
> Lema 2.5.1: si $u$ es continua en $(a,b)$ y $0\le u(t)\le\lambda+\mu|\int_{t_0}^tu(s)ds|$ con $\lambda,\mu\ge0$, entonces $u(t)\le\lambda e^{\mu|t-t_0|}$ ([[Lec09.pdf#page=12|L9, diap. 12]]). Para $t\ge t_0$: $\mathcal F(t)=\lambda+\mu\int_{t_0}^tu$, $\mathcal F'=\mu u\le\mu\mathcal F$, así que $e^{-\mu(t-t_0)}\mathcal F(t)$ es no creciente ([[Lec09.pdf#page=13|L9, diap. 13]]), de donde $u\le\mathcal F\le\lambda e^{\mu(t-t_0)}$; corolario: para $\lambda=0$ $u\equiv0$ ([[Lec09.pdf#page=14|L9, diap. 14]]).

## Respuesta detallada

### Teorema

![[Lema de Gronwall#^thm]]

![[Lema de Gronwall#^cor]]

### Demostración

![[Lema de Gronwall#^proof]]

> [!gap] El caso $t\le t_0$
> En la pizarra: «El caso $t\le t_0$ se trata de manera análoga» ([[Lec09.pdf#page=14|L9, diap. 14]]).

## Esquema de la respuesta (qué decir, por orden)

1. El enunciado del lema 2.5.1.
2. El caso $t\ge t_0$: la función $\mathcal F$ y su derivada.
3. Multiplicando por $e^{-\mu(t-t_0)}$: la derivada es no positiva.
4. No crecimiento ⇒ $\mathcal F(t)\le\lambda e^{\mu(t-t_0)}$.
5. El corolario para $\lambda=0$.

## Qué más pueden preguntar

- Aplicación: la demostración del teorema de unicidad 2.5.1 ([[Lec10.pdf#page=7|L10, diap. 7]]).

## Errores típicos

- El paso clave es multiplicar la desigualdad $\mathcal F'-\mu\mathcal F\le0$ por $e^{-\mu(t-t_0)}$ ([[Lec09.pdf#page=13|L9, diap. 13]]).
- El corolario se cumple para $\lambda=0$ ([[Lec09.pdf#page=14|L9, diap. 14]]).

## Preguntas relacionadas

- [[Q33 Teorema de unicidad]] — Teorema de unicidad.
- [[Q31 Punto de unicidad y dominio de unicidad]] — Punto de unicidad y dominio de unicidad.

## Tarjetas

#flashcards/ode

¿Lema de Gronwall (2.5.1)?::$0\le u\le\lambda+\mu|\int_{t_0}^tu|$, $\lambda,\mu\ge0$ ⇒ $u(t)\le\lambda e^{\mu|t-t_0|}$ ([[Lec09.pdf#page=12|L9, diap. 12]])
¿Corolario del lema de Gronwall?::$\lambda=0$, $0\le u\le\mu|\int_{t_0}^tu|$ ⇒ $u\equiv0$ ([[Lec09.pdf#page=14|L9, diap. 14]])

## Fuentes

- [[Lec09.pdf#page=12|L9, diap. 12]] · [[Lec09-es#^s12|transcripción Lec09, diapositiva 12]]
- [[Lec09.pdf#page=13|L9, diap. 13]] · [[Lec09-es#^s13|transcripción Lec09, diapositiva 13]]
- [[Lec09.pdf#page=14|L9, diap. 14]] · [[Lec09-es#^s14|transcripción Lec09, diapositiva 14]]
- [[Lec10.pdf#page=7|L10, diap. 7]] · [[Lec10-es#^s7|transcripción Lec10, diapositiva 7]]

Notas: [[Lema de Gronwall]]
