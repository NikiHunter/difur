---
type: exam-question
id: Q20
number: 20
original: "Нормальные системы. Основные определения. Связь между ОДУ порядка m и нормальной системой."
topic: "[[Sistema normal]]"
tags: [exam, ode/normal-systems]
sources: ["[[Lec06.pdf#page=5]]", "[[Lec06-es#^s5]]", "[[Lec06.pdf#page=6]]", "[[Lec06-es#^s6]]", "[[Lec06.pdf#page=7]]", "[[Lec06-es#^s7]]", "[[Lec06.pdf#page=8]]", "[[Lec06-es#^s8]]", "[[Lec06.pdf#page=9]]", "[[Lec06-es#^s9]]", "[[Lec11b.pdf#page=9]]", "[[Lec11b-es#^s9]]"]
prereqs: ["[[EDO de orden m]]", "[[Sistema normal]]", "[[Solución de un sistema normal]]", "[[Reducción de una EDO de orden m a un sistema normal]]"]
status: draft
confidence: high
time_to_answer: "6 min"
---
# Q20. Sistemas normales. Definiciones básicas. Relación entre una EDO de orden m y un sistema normal.

> [!abstract] Respuesta en 30 segundos
> ED de orden $m$: $\frac{d^mx}{dt^m}=f(t,x,\frac{dx}{dt},\dots,\frac{d^{m-1}x}{dt^{m-1}})$; sistema normal (2.1.1): $\frac{dx_i}{dt}=f_i(t,x_1,\dots,x_m)$, $i=1,\dots,m$, $f_i:G\to\mathbb{R}$, $G\subset\mathbb{R}^{m+1}$ ([[Lec06.pdf#page=5|L6, diap. 5]]); una solución en $(a,b)$ es un conjunto de $x_i(t)$ derivables con $(t,x(t))\in G$ que satisfacen el sistema ([[Lec06.pdf#page=6|L6, diap. 6]]). Proposición 2.1.1: una ED de orden $m$ se reduce al sistema $y_1'=y_2,\dots,y_{m-1}'=y_m$, $y_m'=f(t,y_1,\dots,y_m)$ para $y_1=x,\dots,y_m=x^{(m-1)}$ ([[Lec06.pdf#page=7|L6, diap. 7]], [[Lec06.pdf#page=8|diap. 8]]).

## Respuesta detallada

### Definiciones

![[EDO de orden m#^def]]

![[Sistema normal#^def]]

![[Solución de un sistema normal#^def]]

### Teorema

![[Reducción de una EDO de orden m a un sistema normal#^thm]]

### Demostración

![[Reducción de una EDO de orden m a un sistema normal#^proof]]

> [!gap] La implicación recíproca en la proposición 2.1.1
> En la pizarra pone «⇔», pero solo se desarrolla que una solución de la ecuación da una solución del sistema ([[Lec06.pdf#page=8|L6, diap. 8]]).

## Esquema de la respuesta (qué decir, por orden)

1. La definición de ED de orden $m$.
2. La definición de sistema normal y de su solución.
3. Proposición 2.1.1: el cambio $y_k=x^{(k-1)}$.
4. El sistema de forma especial y la comprobación de que la colección $y_k$ es solución.

## Qué más pueden preguntar

- Interpretación mecánica — Q21 ([[Lec06.pdf#page=9|L6, diap. 9]]).
- La misma reducción para una EDL-$n$ en la demostración del teorema 3.1.1 ([[Lec11b.pdf#page=9|L11b, diap. 9]]).

## Errores típicos

- En la última ecuación la pizarra tiene $f(t,y_1,\dots,y_{m-1})$; lo correcto es $f(t,y_1,\dots,y_m)$ ⟦T-L06P08⟧ ([[Lec06.pdf#page=8|L6, diap. 8]]).
- En la definición 2.1.2 falta una palabra tras «de orden»: es una errata de la diapositiva, no un concepto especial ([[Lec06.pdf#page=5|L6, diap. 5]]).

## Preguntas relacionadas

- [[Q21 Interpretación mecánica de un sistema normal]] — Interpretación mecánica de un sistema normal.
- [[Q22 Forma vectorial de un sistema normal, normas, funciones vectoriales]] — Forma vectorial de un sistema normal. Normas vectoriales y matriciales. Continuidad, derivabilidad e integrabilidad de funciones vectoriales.
- [[Q40 Teorema de existencia y unicidad para EDL-n]] — Teorema de existencia y unicidad para una EDL-n.

## Tarjetas

#flashcards/ode

¿Cómo se reduce una ED de orden $m$ a un sistema normal?::$y_1=x,\ y_2=x',\dots,y_m=x^{(m-1)}$: $y_k'=y_{k+1}$, $y_m'=f(t,y_1,\dots,y_m)$ ([[Lec06.pdf#page=8|L6, diap. 8]])
¿Qué es una solución de un sistema normal en $(a,b)$?::$x_1(t),\dots,x_m(t)$ derivables, $(t,x(t))\in G$ y $\frac{dx_i}{dt}=f_i(t,x(t))$ ([[Lec06.pdf#page=6|L6, diap. 6]])

## Fuentes

- [[Lec06.pdf#page=5|L6, diap. 5]] · [[Lec06-es#^s5|transcripción Lec06, diapositiva 5]]
- [[Lec06.pdf#page=6|L6, diap. 6]] · [[Lec06-es#^s6|transcripción Lec06, diapositiva 6]]
- [[Lec06.pdf#page=7|L6, diap. 7]] · [[Lec06-es#^s7|transcripción Lec06, diapositiva 7]]
- [[Lec06.pdf#page=8|L6, diap. 8]] · [[Lec06-es#^s8|transcripción Lec06, diapositiva 8]]
- [[Lec06.pdf#page=9|L6, diap. 9]] · [[Lec06-es#^s9|transcripción Lec06, diapositiva 9]]
- [[Lec11b.pdf#page=9|L11b, diap. 9]] · [[Lec11b-es#^s9|transcripción Lec11b, diapositiva 9]]

Notas: [[EDO de orden m]], [[Sistema normal]], [[Solución de un sistema normal]], [[Reducción de una EDO de orden m a un sistema normal]]
