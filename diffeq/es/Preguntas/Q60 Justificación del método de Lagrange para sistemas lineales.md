---
type: exam-question
id: Q60
number: 60
original: "Обоснование метода Лагранжа для линейных систем (метод вариации произвольной постоянной)."
topic: "[[Método de Lagrange para sistemas lineales]]"
tags: [exam, ode/linear-systems]
sources: ["[[Lec14.pdf#page=7]]", "[[Lec14-es#^s7]]", "[[Lec15.pdf#page=23]]", "[[Lec15-es#^s23]]", "[[Lec15.pdf#page=26]]", "[[Lec15-es#^s26]]", "[[Lec15.pdf#page=27]]", "[[Lec15-es#^s27]]", "[[Lec15.pdf#page=28]]", "[[Lec15-es#^s28]]", "[[Lec16.pdf#page=14]]", "[[Lec16-es#^s14]]", "[[Lec16.pdf#page=15]]", "[[Lec16-es#^s15]]", "[[Lec16.pdf#page=16]]", "[[Lec16-es#^s16]]"]
prereqs: ["[[Teorema de las propiedades de la matriz fundamental]]", "[[Método de Lagrange para sistemas lineales]]", "[[Ejemplo — método de Lagrange para un sistema con n = 1]]", "[[Ejemplo — sistema con matriz ((1, 2), (2, 1)) y término independiente (eᵗ, 0)]]"]
status: draft
confidence: high
time_to_answer: "6 min"
---
# Q60. Justificación del método de Lagrange para sistemas lineales (método de variación de la constante arbitraria).

> [!abstract] Respuesta en 30 segundos
> Buscamos una solución particular del sistema (4.3.1) de la forma $\varphi=\Phi(t)\alpha(t)$, donde $\Phi$ es una matriz fundamental de (4.3.2), $\alpha\in C^1$; la sustitución con $\frac{d\Phi}{dt}=\mathbb{P}\Phi$ da $\Phi\frac{d\alpha}{dt}=Q$; como $\det\Phi\neq0$, $\frac{d\alpha}{dt}=\Phi^{-1}Q$ y $\varphi=\Phi\int\Phi^{-1}Q\,dt$ ([[Lec15.pdf#page=26|L15, diap. 26]]). Para $n=1$ se obtiene la fórmula de la ecuación lineal de primer orden ([[Lec15.pdf#page=27|L15, diap. 27]], [[Lec15.pdf#page=28|diap. 28]]).

## Respuesta detallada

### Teorema

![[Teorema de las propiedades de la matriz fundamental#^thm]]

### Método

![[Método de Lagrange para sistemas lineales#^algo]]

### Ejemplo

![[Ejemplo — método de Lagrange para un sistema con n = 1#^example]]

![[Ejemplo — sistema con matriz ((1, 2), (2, 1)) y término independiente (eᵗ, 0)#^example]]

## Esquema de la respuesta (qué decir, por orden)

1. La forma de la solución particular $\varphi=\Phi\alpha$.
2. Sustitución y teorema 4.2.6: $\Phi\alpha'=Q$.
3. Invertibilidad de $\Phi$ ⇒ $\alpha'=\Phi^{-1}Q$.
4. La fórmula $\varphi=\Phi\int\Phi^{-1}Q\,dt$ y la solución general $\Phi c+\varphi$.
5. Ejemplo $n=1$.

## Qué más pueden preguntar

- Un ejemplo con $\mathbb{A}=\begin{pmatrix}1&2\\ 2&1\end{pmatrix}$, $Q=(e^t,0)^T$ ([[Lec16.pdf#page=14|L16, diap. 14]], [[Lec16.pdf#page=16|diap. 16]]).
- El método de Lagrange para una EDLNH-$n$ — Q51 ([[Lec14.pdf#page=7|L14, diap. 7]]).

## Errores típicos

- La solución general se obtiene como $\Phi c+\varphi$ (teorema 4.3.1), como en el ejemplo $n=1$ ([[Lec15.pdf#page=28|L15, diap. 28]]).
- La invertibilidad de $\Phi(t)$ procede de $\det\Phi(t)\neq0$ ([[Lec15.pdf#page=26|L15, diap. 26]]).

## Preguntas relacionadas

- [[Q59 Solución general de un sistema lineal no homogéneo]] — Solución general de un sistema lineal no homogéneo.
- [[Q51 Justificación del método de Lagrange]] — Justificación del método de Lagrange (método de variación de las constantes arbitrarias).
- [[Q12 Ecuación lineal de primer orden]] — Ecuación lineal de primer orden.
- [[Q58 Teorema de las propiedades de la matriz fundamental]] — Teorema de las propiedades de la matriz fundamental.

## Tarjetas

#flashcards/ode

¿Fórmula de la solución particular en el método de Lagrange para sistemas?::$\varphi=\Phi\int\Phi^{-1}Q\,dt$ ([[Lec15.pdf#page=26|L15, diap. 26]])

## Fuentes

- [[Lec14.pdf#page=7|L14, diap. 7]] · [[Lec14-es#^s7|transcripción Lec14, diapositiva 7]]
- [[Lec15.pdf#page=23|L15, diap. 23]] · [[Lec15-es#^s23|transcripción Lec15, diapositiva 23]]
- [[Lec15.pdf#page=26|L15, diap. 26]] · [[Lec15-es#^s26|transcripción Lec15, diapositiva 26]]
- [[Lec15.pdf#page=27|L15, diap. 27]] · [[Lec15-es#^s27|transcripción Lec15, diapositiva 27]]
- [[Lec15.pdf#page=28|L15, diap. 28]] · [[Lec15-es#^s28|transcripción Lec15, diapositiva 28]]
- [[Lec16.pdf#page=14|L16, diap. 14]] · [[Lec16-es#^s14|transcripción Lec16, diapositiva 14]]
- [[Lec16.pdf#page=15|L16, diap. 15]] · [[Lec16-es#^s15|transcripción Lec16, diapositiva 15]]
- [[Lec16.pdf#page=16|L16, diap. 16]] · [[Lec16-es#^s16|transcripción Lec16, diapositiva 16]]

Notas: [[Teorema de las propiedades de la matriz fundamental]], [[Método de Lagrange para sistemas lineales]], [[Ejemplo — método de Lagrange para un sistema con n = 1]], [[Ejemplo — sistema con matriz ((1, 2), (2, 1)) y término independiente (eᵗ, 0)]]
