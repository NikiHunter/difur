---
type: exam-question
id: Q48
number: 48
original: "Овеществление ФСР."
topic: "[[Sistema fundamental real de soluciones]]"
tags: [exam, ode/constant-coefficients]
sources: ["[[Lec13.pdf#page=12]]", "[[Lec13-es#^s12]]", "[[Lec13.pdf#page=13]]", "[[Lec13-es#^s13]]", "[[Lec13.pdf#page=14]]", "[[Lec13-es#^s14]]", "[[Lec13.pdf#page=16]]", "[[Lec13-es#^s16]]", "[[Lec13.pdf#page=17]]", "[[Lec13-es#^s17]]", "[[Lec15.pdf#page=33]]", "[[Lec15-es#^s33]]", "[[Lec15.pdf#page=34]]", "[[Lec15-es#^s34]]"]
prereqs: ["[[Sistema fundamental real de soluciones]]"]
status: draft
confidence: high
time_to_answer: "6 min"
---
# Q48. Paso a un SFS real.

> [!abstract] Respuesta en 30 segundos
> Lema 3.3.4: si $y_1,\dots,y_n$ es un SFS y $y_1=\bar y_2$, entonces $\psi_1=\frac{y_1+y_2}2$, $\psi_2=\frac{y_1-y_2}{2i}$, $y_3,\dots,y_n$ también es un SFS ([[Lec13.pdf#page=12|L13, diap. 12]]). $\psi_1,\psi_2$ son soluciones por ser combinaciones lineales; el wronskiano del nuevo sistema es $\det\Phi\cdot\det K$, donde $\det K=-\frac1{2i}\neq0$ ([[Lec13.pdf#page=13|L13, diap. 13]], [[Lec13.pdf#page=14|diap. 14]]). Para un par $\alpha\pm i\beta$ se obtienen las soluciones reales $e^{\alpha t}\cos\beta t$, $e^{\alpha t}\sin\beta t$ ([[Lec13.pdf#page=17|L13, diap. 17]]).

## Respuesta detallada

### Teorema

![[Sistema fundamental real de soluciones#^thm]]

### Demostración

![[Sistema fundamental real de soluciones#^proof]]

### Ejemplo

![[Sistema fundamental real de soluciones#^example]]

## Esquema de la respuesta (qué decir, por orden)

1. Raíces complejas y soluciones complejas.
2. El enunciado del lema 3.3.4.
3. ① $\psi_1,\psi_2$ son soluciones.
4. ② Las matrices $\Phi$, $\Psi$, $K$; $\det\Psi=\det\Phi\det K\neq0$.
5. Un ejemplo de par $\alpha\pm i\beta$.

## Qué más pueden preguntar

- El análogo para sistemas: la matriz fundamental real ([[Lec15.pdf#page=33|L15, diap. 33]], [[Lec15.pdf#page=34|diap. 34]]).
- El punto 4 de la justificación del método de Euler ([[Lec13.pdf#page=16|L13, diap. 16]]).

## Errores típicos

- La igualdad $\Psi=\Phi K$ no se escribe en la pizarra: solo se usa $\det\Psi=\det\Phi\cdot\det K$ ([[Lec13.pdf#page=14|L13, diap. 14]]).
- $\det K=-\frac1{4i}-\frac1{4i}=-\frac1{2i}$ ([[Lec13.pdf#page=14|L13, diap. 14]]).

## Preguntas relacionadas

- [[Q46 Polinomio característico y sus raíces]] — El polinomio característico y sus raíces.
- [[Q49 Justificación del método de Euler]] — Justificación del método de Euler.
- [[Q61 Justificación del método de Euler para sistemas lineales]] — Justificación del método de Euler para sistemas lineales.

## Tarjetas

#flashcards/ode

¿Lema 3.3.4 del paso a un SFS real?::$y_1=\bar y_2$ en un SFS ⇒ $\frac{y_1+y_2}2$, $\frac{y_1-y_2}{2i}$, $y_3,\dots,y_n$ también es un SFS ([[Lec13.pdf#page=12|L13, diap. 12]])
¿Soluciones reales para un par de raíces $\alpha\pm i\beta$?::$e^{\alpha t}\cos\beta t$ y $e^{\alpha t}\sin\beta t$ ([[Lec13.pdf#page=17|L13, diap. 17]])

## Fuentes

- [[Lec13.pdf#page=12|L13, diap. 12]] · [[Lec13-es#^s12|transcripción Lec13, diapositiva 12]]
- [[Lec13.pdf#page=13|L13, diap. 13]] · [[Lec13-es#^s13|transcripción Lec13, diapositiva 13]]
- [[Lec13.pdf#page=14|L13, diap. 14]] · [[Lec13-es#^s14|transcripción Lec13, diapositiva 14]]
- [[Lec13.pdf#page=16|L13, diap. 16]] · [[Lec13-es#^s16|transcripción Lec13, diapositiva 16]]
- [[Lec13.pdf#page=17|L13, diap. 17]] · [[Lec13-es#^s17|transcripción Lec13, diapositiva 17]]
- [[Lec15.pdf#page=33|L15, diap. 33]] · [[Lec15-es#^s33|transcripción Lec15, diapositiva 33]]
- [[Lec15.pdf#page=34|L15, diap. 34]] · [[Lec15-es#^s34|transcripción Lec15, diapositiva 34]]

Notas: [[Sistema fundamental real de soluciones]]
