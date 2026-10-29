---
type: exam-question
id: Q23
number: 23
original: "Условие Липшица. Локальное условие Липшица."
topic: "[[Condición de Lipschitz]]"
tags: [exam, ode/lipschitz]
sources: ["[[Lec07.pdf#page=4]]", "[[Lec07-es#^s4]]", "[[Lec07.pdf#page=5]]", "[[Lec07-es#^s5]]", "[[Lec07.pdf#page=7]]", "[[Lec07-es#^s7]]", "[[Lec07.pdf#page=11]]", "[[Lec07-es#^s11]]", "[[Lec08.pdf#page=4]]", "[[Lec08-es#^s4]]", "[[Lec10.pdf#page=4]]", "[[Lec10-es#^s4]]"]
prereqs: ["[[Condición de Lipschitz]]", "[[Condición de Lipschitz local]]"]
status: draft
confidence: high
time_to_answer: "3 min"
---
# Q23. La condición de Lipschitz. La condición de Lipschitz local.

> [!abstract] Respuesta en 30 segundos
> $f\in\mathrm{Lip}_x(H)$ si $\exists L>0$: $|f(t,x^1)-f(t,x^2)|\le L|x^1-x^2|$ para todos los $(t,x^1),(t,x^2)\in H$, puntos con el mismo $t$ ([[Lec07.pdf#page=4|L7, diap. 4]]). $f\in\mathrm{Lip}_{x,loc}(H)$ si todo punto $(t^0,x^0)\in H$ tiene un entorno $U$ con $f\in\mathrm{Lip}_x(U)$ ([[Lec07.pdf#page=5|L7, diap. 5]]).

## Respuesta detallada

### Definiciones

![[Condición de Lipschitz#^def]]

![[Condición de Lipschitz local#^def]]

## Esquema de la respuesta (qué decir, por orden)

1. $f:G\subset\mathbb{R}^{m+1}_{t,x}\to\mathbb{R}^m$, $H\subset G$.
2. La condición de Lipschitz global respecto a $x$ en $H$.
3. La local: un entorno de cada punto, cada uno con su propia constante.
4. Dónde se usa: Picard, unicidad.

## Qué más pueden preguntar

- Una condición suficiente de lipschitzianidad local es la continuidad de $\frac{\partial f}{\partial x}$, Q24 ([[Lec07.pdf#page=7|L7, diap. 7]]).
- La local implica la global en compactos, Q25 ([[Lec07.pdf#page=11|L7, diap. 11]]).
- La condición en el teorema de Picard y en el teorema de unicidad ([[Lec08.pdf#page=4|L8, diap. 4]], [[Lec10.pdf#page=4|L10, diap. 4]]).

## Errores típicos

- Se comparan los valores para el mismo $t$ ([[Lec07.pdf#page=4|L7, diap. 4]]).
- En la condición local cada entorno tiene su propia constante ([[Lec07.pdf#page=5|L7, diap. 5]]).

## Preguntas relacionadas

- [[Q24 Criterio de lipschitzianidad local]] — Criterio de lipschitzianidad local para funciones.
- [[Q25 Teorema de las funciones lipschitzianas en compactos]] — Teorema de las funciones lipschitzianas en compactos.
- [[Q26 Teorema de Picard e inicio de su demostración]] — Teorema de Picard y comienzo de su demostración.

## Tarjetas

#flashcards/ode

¿Condición de Lipschitz respecto a $x$ en $H$?::$\exists L>0$: $|f(t,x^1)-f(t,x^2)|\le L|x^1-x^2|$ para todos los $(t,x^1),(t,x^2)\in H$ ([[Lec07.pdf#page=4|L7, diap. 4]])
¿Condición de Lipschitz local?::Todo $(t^0,x^0)\in H$ tiene un entorno $U$ con $f\in\mathrm{Lip}_x(U)$ ([[Lec07.pdf#page=5|L7, diap. 5]])

## Fuentes

- [[Lec07.pdf#page=4|L7, diap. 4]] · [[Lec07-es#^s4|transcripción Lec07, diapositiva 4]]
- [[Lec07.pdf#page=5|L7, diap. 5]] · [[Lec07-es#^s5|transcripción Lec07, diapositiva 5]]
- [[Lec07.pdf#page=7|L7, diap. 7]] · [[Lec07-es#^s7|transcripción Lec07, diapositiva 7]]
- [[Lec07.pdf#page=11|L7, diap. 11]] · [[Lec07-es#^s11|transcripción Lec07, diapositiva 11]]
- [[Lec08.pdf#page=4|L8, diap. 4]] · [[Lec08-es#^s4|transcripción Lec08, diapositiva 4]]
- [[Lec10.pdf#page=4|L10, diap. 4]] · [[Lec10-es#^s4|transcripción Lec10, diapositiva 4]]

Notas: [[Condición de Lipschitz]], [[Condición de Lipschitz local]]
