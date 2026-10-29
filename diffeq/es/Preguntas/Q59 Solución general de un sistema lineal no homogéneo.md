---
type: exam-question
id: Q59
number: 59
original: "Общее решение линейной неоднородной системы."
topic: "[[Teorema de la solución general de un sistema lineal no homogéneo]]"
tags: [exam, ode/linear-systems]
sources: ["[[Lec14.pdf#page=5]]", "[[Lec14-es#^s5]]", "[[Lec15.pdf#page=24]]", "[[Lec15-es#^s24]]", "[[Lec15.pdf#page=25]]", "[[Lec15-es#^s25]]", "[[Lec15.pdf#page=26]]", "[[Lec15-es#^s26]]", "[[Lec16.pdf#page=16]]", "[[Lec16-es#^s16]]"]
prereqs: ["[[Sistema lineal no homogéneo]]", "[[Teorema de la solución general de un sistema lineal no homogéneo]]"]
status: draft
confidence: high
time_to_answer: "4 min"
---
# Q59. Solución general de un sistema lineal no homogéneo.

> [!abstract] Respuesta en 30 segundos
> Para el sistema (4.3.1) $\frac{dx}{dt}=\mathbb{P}x+Q$ y el homogéneo (4.3.2) $\frac{dx}{dt}=\mathbb{P}x$: si $\varphi$ es solución de (4.3.1) y $\Phi$ es una matriz fundamental de (4.3.2), toda solución de (4.3.1) se escribe de forma única como $x=\Phi(t)c+\varphi(t)$ (teorema 4.3.1) ([[Lec15.pdf#page=24|L15, diap. 24]]). Demostración: $x-\varphi$ resuelve el sistema homogéneo; después se aplica el teorema 4.2.4 ([[Lec15.pdf#page=25|L15, diap. 25]]).

## Respuesta detallada

### Definiciones

![[Sistema lineal no homogéneo#^def]]

### Teorema

![[Teorema de la solución general de un sistema lineal no homogéneo#^thm]]

### Demostración

![[Teorema de la solución general de un sistema lineal no homogéneo#^proof]]

## Esquema de la respuesta (qué decir, por orden)

1. Los sistemas (4.3.1) y (4.3.2).
2. El enunciado del teorema 4.3.1.
3. $x-\varphi$ es solución del sistema homogéneo.
4. Teorema 4.2.4 ⇒ un único $c$.

## Qué más pueden preguntar

- Cómo hallar una solución particular: método de Lagrange para sistemas, Q60 ([[Lec15.pdf#page=26|L15, diap. 26]]).
- Un ejemplo con $\mathbb{A}=\begin{pmatrix}1&2\\ 2&1\end{pmatrix}$ ([[Lec16.pdf#page=16|L16, diap. 16]]).
- El análogo para una EDLNH-$n$ es el teorema 3.4.1 ([[Lec14.pdf#page=5|L14, diap. 5]]).

## Errores típicos

- El último paso de la pizarra se apoya en el teorema 4.2.4 sin citarlo explícitamente ([[Lec15.pdf#page=25|L15, diap. 25]]).

## Preguntas relacionadas

- [[Q56 Solución general de un sistema lineal homogéneo]] — Solución general de un sistema lineal homogéneo.
- [[Q60 Justificación del método de Lagrange para sistemas lineales]] — Justificación del método de Lagrange para sistemas lineales (método de variación de la constante arbitraria).
- [[Q50 Solución general de una EDLNH-n]] — Solución general de una ecuación diferencial lineal no homogénea de orden n.

## Tarjetas

#flashcards/ode

¿Solución general de un sistema lineal no homogéneo?::$x=\Phi(t)c+\varphi(t)$, donde $\varphi$ es una solución particular y $\Phi$ es una matriz fundamental del homogéneo ([[Lec15.pdf#page=24|L15, diap. 24]])

## Fuentes

- [[Lec14.pdf#page=5|L14, diap. 5]] · [[Lec14-es#^s5|transcripción Lec14, diapositiva 5]]
- [[Lec15.pdf#page=24|L15, diap. 24]] · [[Lec15-es#^s24|transcripción Lec15, diapositiva 24]]
- [[Lec15.pdf#page=25|L15, diap. 25]] · [[Lec15-es#^s25|transcripción Lec15, diapositiva 25]]
- [[Lec15.pdf#page=26|L15, diap. 26]] · [[Lec15-es#^s26|transcripción Lec15, diapositiva 26]]
- [[Lec16.pdf#page=16|L16, diap. 16]] · [[Lec16-es#^s16|transcripción Lec16, diapositiva 16]]

Notas: [[Sistema lineal no homogéneo]], [[Teorema de la solución general de un sistema lineal no homogéneo]]
