---
type: exam-question
id: Q44
number: 44
original: "Фундаментальная система решений. Теорема о существовании ФСР."
topic: "[[Sistema fundamental de soluciones]]"
tags: [exam, ode/linear-homogeneous]
sources: ["[[Lec11b.pdf#page=8]]", "[[Lec11b-es#^s8]]", "[[Lec12.pdf#page=8]]", "[[Lec12-es#^s8]]", "[[Lec12.pdf#page=13]]", "[[Lec12-es#^s13]]", "[[Lec12.pdf#page=14]]", "[[Lec12-es#^s14]]", "[[Lec13.pdf#page=4]]", "[[Lec13-es#^s4]]"]
prereqs: ["[[Sistema fundamental de soluciones]]", "[[Teorema de existencia de un sistema fundamental]]"]
status: draft
confidence: high
time_to_answer: "5 min"
---
# Q44. Sistema fundamental de soluciones. Teorema de existencia de un SFS.

> [!abstract] Respuesta en 30 segundos
> Un SFS es un conjunto de $n$ soluciones linealmente independientes de una EDLH-$n$ ([[Lec12.pdf#page=13|L12, diap. 13]]). Teorema 3.2.3: toda EDLH-$n$ tiene un SFS; demostración: las soluciones $\varphi_k$ de los problemas de Cauchy en el punto $t_0$ cuyos datos iniciales son la $k$-ésima columna unidad; su wronskiano es $\mathcal W(t_0)=\det E=1\neq0$, luego son linealmente independientes ([[Lec12.pdf#page=14|L12, diap. 14]]).

## Respuesta detallada

### Definiciones

![[Sistema fundamental de soluciones#^def]]

### Teorema

![[Teorema de existencia de un sistema fundamental#^thm]]

### Demostración

![[Teorema de existencia de un sistema fundamental#^proof]]

## Esquema de la respuesta (qué decir, por orden)

1. Definición 3.2.2.
2. Teorema 3.2.3.
3. $n$ problemas de Cauchy con columnas unidad como datos iniciales (existencia: teorema 3.1.1).
4. $\mathcal W(t_0)=1\neq0$ ⇒ independencia (corolario 3.2.2).

## Qué más pueden preguntar

- Por qué basta $\mathcal W(t_0)\neq0$: corolario 3.2.2 ([[Lec12.pdf#page=8|L12, diap. 8]]).
- Un SFS es una base del espacio de soluciones, Q45 ([[Lec13.pdf#page=4|L13, diap. 4]]).
- Existencia de soluciones de los problemas de Cauchy: teorema 3.1.1 ([[Lec11b.pdf#page=8|L11b, diap. 8]]).

## Errores típicos

- Un SFS consta exactamente de $n$ soluciones; $n$ es el orden de la ecuación ([[Lec12.pdf#page=13|L12, diap. 13]]).

## Preguntas relacionadas

- [[Q43 Teorema de las propiedades del wronskiano]] — Teorema de las propiedades del determinante de Wronski.
- [[Q45 Teorema de la solución general de una EDLH-n]] — Teorema de la solución general de una EDLH-n.
- [[Q55 Existencia de una matriz fundamental]] — Existencia de una matriz fundamental.

## Tarjetas

#flashcards/ode

¿Qué es un SFS?::Un conjunto de $n$ soluciones linealmente independientes de una EDLH-$n$ ([[Lec12.pdf#page=13|L12, diap. 13]])
¿Cómo se construye el SFS en el teorema 3.2.3?::Soluciones de los problemas de Cauchy en $t_0$ con datos iniciales $e_1,\dots,e_n$; $\mathcal W(t_0)=\det E=1$ ([[Lec12.pdf#page=14|L12, diap. 14]])

## Fuentes

- [[Lec11b.pdf#page=8|L11b, diap. 8]] · [[Lec11b-es#^s8|transcripción Lec11b, diapositiva 8]]
- [[Lec12.pdf#page=8|L12, diap. 8]] · [[Lec12-es#^s8|transcripción Lec12, diapositiva 8]]
- [[Lec12.pdf#page=13|L12, diap. 13]] · [[Lec12-es#^s13|transcripción Lec12, diapositiva 13]]
- [[Lec12.pdf#page=14|L12, diap. 14]] · [[Lec12-es#^s14|transcripción Lec12, diapositiva 14]]
- [[Lec13.pdf#page=4|L13, diap. 4]] · [[Lec13-es#^s4|transcripción Lec13, diapositiva 4]]

Notas: [[Sistema fundamental de soluciones]], [[Teorema de existencia de un sistema fundamental]]
