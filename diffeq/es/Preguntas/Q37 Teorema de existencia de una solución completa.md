---
type: exam-question
id: Q37
number: 37
original: "Теорема о существовании полного решения."
topic: "[[Teorema de existencia de una solución completa]]"
tags: [exam, ode/extension]
sources: ["[[Lec10.pdf#page=4]]", "[[Lec10-es#^s4]]", "[[Lec11a.pdf#page=4]]", "[[Lec11a-es#^s4]]", "[[Lec11a.pdf#page=5]]", "[[Lec11a-es#^s5]]", "[[Lec11a.pdf#page=6]]", "[[Lec11a-es#^s6]]", "[[Lec11a.pdf#page=7]]", "[[Lec11a-es#^s7]]"]
prereqs: ["[[Solución completa]]", "[[Teorema de existencia de una solución completa]]"]
status: draft
confidence: medium
time_to_answer: "5 min"
---
# Q37. Teorema de existencia de una solución completa.

> [!abstract] Respuesta en 30 segundos
> Teorema 2.6.2: para todo $(t_0,x_0)\in G$ existe una única solución completa del problema de Cauchy ([[Lec11a.pdf#page=4|L11a, diap. 4]]). Existencia: por el teorema de Picard hay una solución en $[t_0-h,t_0+h]$; la prolongamos a la derecha y a la izquierda mientras sea posible ([[Lec11a.pdf#page=5|L11a, diap. 5]]). Unicidad: si $\tilde b>b$, por la unicidad $\tilde\varphi=\varphi$ en $[t_0,b)$, y $\tilde\varphi$ prolonga la $\varphi$ completa: contradicción; luego $\tilde b=b$ y $\tilde\varphi=\varphi$ ([[Lec11a.pdf#page=6|L11a, diap. 6]]).

## Respuesta detallada

### Definiciones

![[Solución completa#^def]]

### Teorema

![[Teorema de existencia de una solución completa#^thm]]

### Demostración

![[Teorema de existencia de una solución completa#^proof]]

> [!gap] El proceso de prolongación
> El paso «prolonguemos esta solución a la derecha y a la izquierda mientras sea posible» no se justifica; las condiciones sobre $f$ no se repiten en el enunciado ([[Lec11a.pdf#page=5|L11a, diap. 5]]).

## Esquema de la respuesta (qué decir, por orden)

1. La definición de solución completa.
2. El enunciado del teorema 2.6.2.
3. Existencia: Picard + prolongación.
4. Unicidad por reducción al absurdo: $\tilde b>b$ ⇒ una prolongación de una solución completa.

## Qué más pueden preguntar

- Solución completa y compacto — Q38 ([[Lec11a.pdf#page=7|L11a, diap. 7]]).
- El teorema de unicidad 2.5.1 ([[Lec10.pdf#page=4|L10, diap. 4]]).

## Errores típicos

- La unicidad se apoya en que $G$ es un dominio de unicidad ([[Lec11a.pdf#page=6|L11a, diap. 6]]).

## Preguntas relacionadas

- [[Q35 Prolongación de soluciones]] — Prolongación de soluciones.
- [[Q36 Condiciones para prolongar una solución más allá de un punto]] — Condiciones necesarias y suficientes para prolongar una solución más allá de un punto.
- [[Q38 Teorema de la solución completa y un compacto]] — Teorema de la solución completa y un compacto.

## Tarjetas

#flashcards/ode

¿Teorema 2.6.2?::Para todo $(t_0,x_0)\in G$ existe una única solución completa del problema de Cauchy ([[Lec11a.pdf#page=4|L11a, diap. 4]])

## Fuentes

- [[Lec10.pdf#page=4|L10, diap. 4]] · [[Lec10-es#^s4|transcripción Lec10, diapositiva 4]]
- [[Lec11a.pdf#page=4|L11a, diap. 4]] · [[Lec11a-es#^s4|transcripción Lec11a, diapositiva 4]]
- [[Lec11a.pdf#page=5|L11a, diap. 5]] · [[Lec11a-es#^s5|transcripción Lec11a, diapositiva 5]]
- [[Lec11a.pdf#page=6|L11a, diap. 6]] · [[Lec11a-es#^s6|transcripción Lec11a, diapositiva 6]]
- [[Lec11a.pdf#page=7|L11a, diap. 7]] · [[Lec11a-es#^s7|transcripción Lec11a, diapositiva 7]]

Notas: [[Solución completa]], [[Teorema de existencia de una solución completa]]
