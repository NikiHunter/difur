---
type: exam-question
id: Q24
number: 24
original: "Критерий локальной липшицевости для функций."
topic: "[[Criterio de lipschitzianidad local]]"
tags: [exam, ode/lipschitz]
sources: ["[[Lec07.pdf#page=5]]", "[[Lec07-es#^s5]]", "[[Lec07.pdf#page=6]]", "[[Lec07-es#^s6]]", "[[Lec07.pdf#page=7]]", "[[Lec07-es#^s7]]", "[[Lec07.pdf#page=8]]", "[[Lec07-es#^s8]]", "[[Lec07.pdf#page=9]]", "[[Lec07-es#^s9]]", "[[Lec07.pdf#page=10]]", "[[Lec07-es#^s10]]", "[[Lec10.pdf#page=8]]", "[[Lec10-es#^s8]]"]
prereqs: ["[[Matriz jacobiana]]", "[[Condición de Lipschitz local]]", "[[Criterio de lipschitzianidad local]]"]
status: draft
confidence: high
time_to_answer: "7 min"
---
# Q24. Criterio de lipschitzianidad local para funciones.

> [!abstract] Respuesta en 30 segundos
> Teorema 2.3.1: si $\frac{\partial f}{\partial x}\in C(G)$ (todos los elementos de la matriz jacobiana son continuos), entonces $f\in\mathrm{Lip}_{x,loc}(G)$; corolario: en un $G$ convexo con $\|\frac{\partial f}{\partial x}\|\le M$ $f\in\mathrm{Lip}_x(G)$ con $L=mM$ ([[Lec07.pdf#page=7|L7, diap. 7]]). Demostración: en un entorno cerrado $\overline U$ las derivadas parciales están acotadas por $M$; para $g(s)=f_i(t,\bar x+s(\bar{\bar x}-\bar x))$ la fórmula de Lagrange da $|f_i(t,\bar x)-f_i(t,\bar{\bar x})|=|g'(\theta)|\le nM|\bar{\bar x}-\bar x|$ ([[Lec07.pdf#page=8|L7, diap. 8]], [[Lec07.pdf#page=10|diap. 10]]).

## Respuesta detallada

### Definiciones

![[Matriz jacobiana#^def]]

![[Condición de Lipschitz local#^def]]

### Teorema

![[Criterio de lipschitzianidad local#^thm]]

![[Criterio de lipschitzianidad local#^cor]]

### Demostración

![[Criterio de lipschitzianidad local#^proof]]

## Esquema de la respuesta (qué decir, por orden)

1. La matriz jacobiana y su continuidad.
2. El enunciado del teorema 2.3.1 y el corolario.
3. El entorno $\overline U\subset G$, la cota $M$ de las derivadas.
4. La función auxiliar $g(s)$ en un segmento, la fórmula de Lagrange.
5. La estimación $|g'(s)|\le nM|\bar{\bar x}-\bar x|$ ⇒ la constante $L=nM$.

## Qué más pueden preguntar

- Un recordatorio sobre la matriz jacobiana ([[Lec07.pdf#page=6|L7, diap. 6]]).
- Esta condición aparece en el teorema de existencia y unicidad 2.5.2 ([[Lec10.pdf#page=8|L10, diap. 8]]).

## Errores típicos

- Pese al título de la diapositiva, el teorema 2.3.1 es solo una condición suficiente («⇒») ⟦S-L07P07⟧ ([[Lec07.pdf#page=7|L7, diap. 7]]).
- La diapositiva pone $L=mM$ y las pizarras $L=nM$: es la misma dimensión denotada con letras distintas ([[Lec07.pdf#page=8|L7, diap. 8]]).

## Preguntas relacionadas

- [[Q23 Condición de Lipschitz y condición de Lipschitz local]] — La condición de Lipschitz. La condición de Lipschitz local.
- [[Q25 Teorema de las funciones lipschitzianas en compactos]] — Teorema de las funciones lipschitzianas en compactos.
- [[Q34 Teorema de existencia y unicidad]] — Teorema de existencia y unicidad.

## Tarjetas

#flashcards/ode

¿Teorema 2.3.1 de lipschitzianidad local?::$\frac{\partial f}{\partial x}\in C(G)$ ⇒ $f\in\mathrm{Lip}_{x,loc}(G)$ ([[Lec07.pdf#page=7|L7, diap. 7]])
¿Constante de Lipschitz en el corolario del teorema 2.3.1?::$L=mM$ para $G$ convexo y $\|\partial f/\partial x\|\le M$ ([[Lec07.pdf#page=7|L7, diap. 7]])

## Fuentes

- [[Lec07.pdf#page=5|L7, diap. 5]] · [[Lec07-es#^s5|transcripción Lec07, diapositiva 5]]
- [[Lec07.pdf#page=6|L7, diap. 6]] · [[Lec07-es#^s6|transcripción Lec07, diapositiva 6]]
- [[Lec07.pdf#page=7|L7, diap. 7]] · [[Lec07-es#^s7|transcripción Lec07, diapositiva 7]]
- [[Lec07.pdf#page=8|L7, diap. 8]] · [[Lec07-es#^s8|transcripción Lec07, diapositiva 8]]
- [[Lec07.pdf#page=9|L7, diap. 9]] · [[Lec07-es#^s9|transcripción Lec07, diapositiva 9]]
- [[Lec07.pdf#page=10|L7, diap. 10]] · [[Lec07-es#^s10|transcripción Lec07, diapositiva 10]]
- [[Lec10.pdf#page=8|L10, diap. 8]] · [[Lec10-es#^s8|transcripción Lec10, diapositiva 8]]

Notas: [[Matriz jacobiana]], [[Condición de Lipschitz local]], [[Criterio de lipschitzianidad local]]
