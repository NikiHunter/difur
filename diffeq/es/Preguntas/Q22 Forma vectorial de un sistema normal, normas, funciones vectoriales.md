---
type: exam-question
id: Q22
number: 22
original: "Векторная запись нормальной системы. Векторные и матричные нормы. Непрерывность, дифференцируемость и интегрируемость вектор-функций."
topic: "[[Forma vectorial de un sistema normal]]"
tags: [exam, ode/normal-systems]
sources: ["[[Lec06.pdf#page=10]]", "[[Lec06-es#^s10]]", "[[Lec06.pdf#page=11]]", "[[Lec06-es#^s11]]", "[[Lec06.pdf#page=12]]", "[[Lec06-es#^s12]]", "[[Lec06.pdf#page=13]]", "[[Lec06-es#^s13]]", "[[Lec06.pdf#page=14]]", "[[Lec06-es#^s14]]", "[[Lec06.pdf#page=15]]", "[[Lec06-es#^s15]]", "[[Lec06.pdf#page=16]]", "[[Lec06-es#^s16]]", "[[Lec07.pdf#page=4]]", "[[Lec07-es#^s4]]", "[[Lec07.pdf#page=8]]", "[[Lec07-es#^s8]]"]
prereqs: ["[[Forma vectorial de un sistema normal]]", "[[Normas vectoriales]]", "[[Norma matricial]]", "[[Continuidad, derivabilidad e integrabilidad de funciones vectoriales]]", "[[Solución de un sistema normal]]", "[[Problema de Cauchy para un sistema normal]]"]
status: draft
confidence: high
time_to_answer: "8 min"
---
# Q22. Forma vectorial de un sistema normal. Normas vectoriales y matriciales. Continuidad, derivabilidad e integrabilidad de funciones vectoriales.

> [!abstract] Respuesta en 30 segundos
> Para $x=(x_1,\dots,x_m)^T$ y $f=(f_1,\dots,f_m)^T:G\to\mathbb{R}^m$ el sistema normal se escribe como $\frac{dx}{dt}=f(t,x)$ ([[Lec06.pdf#page=14|L6, diap. 14]]). Normas: $\|x\|=\sqrt{\sum x_i^2}$, $|x|=\max|x_i|$, $\frac1{\sqrt m}\|x\|\le|x|\le\|x\|$ ([[Lec06.pdf#page=10|L6, diap. 10]]); para matrices $\|\mathbb{A}\|=\max|a_{ij}|$, y para $\mathbb{C}=\mathbb{AB}$ se cumple la estimación $|c_{ij}|\le n\|\mathbb{A}\|\|\mathbb{B}\|$ ([[Lec06.pdf#page=12|L6, diap. 12]]). Una función vectorial es continua (derivable) si lo son todas sus componentes; la derivada y la integral se toman por componentes ([[Lec06.pdf#page=13|L6, diap. 13]]).

## Respuesta detallada

### Definiciones

![[Forma vectorial de un sistema normal#^def]]

![[Normas vectoriales#^def]]

![[Norma matricial#^def]]

![[Continuidad, derivabilidad e integrabilidad de funciones vectoriales#^def]]

![[Solución de un sistema normal#^def2]]

![[Problema de Cauchy para un sistema normal#^def]]

### Teorema

![[Normas vectoriales#^thm]]

![[Norma matricial#^thm]]

### Demostración

![[Normas vectoriales#^proof]]

## Esquema de la respuesta (qué decir, por orden)

1. Los vectores $x$, $f$ y la forma $x'=f(t,x)$.
2. Dos normas de un vector y la desigualdad entre ellas (con demostración).
3. La norma de una matriz y la estimación de los elementos de un producto.
4. Continuidad, derivada e integral por componentes.
5. Solución y problema de Cauchy en forma vectorial.

## Qué más pueden preguntar

- Dónde se usan las normas: la condición de Lipschitz $|f(t,x^1)-f(t,x^2)|\le L|x^1-x^2|$ ([[Lec07.pdf#page=4|L7, diap. 4]]).
- La norma de la matriz jacobiana en el teorema 2.3.1 ([[Lec07.pdf#page=8|L7, diap. 8]]).

## Errores típicos

- No confundir los miembros de la desigualdad: $|x|$ no es mayor que la norma euclídea, $\|x\|\le\sqrt m|x|$ ([[Lec06.pdf#page=11|L6, diap. 11]]).
- El factor $n$ de la estimación $|c_{ij}|$ es el número de sumandos, el tamaño común de $\mathbb{A}_{m\times n}$ y $\mathbb{B}_{n\times k}$ ([[Lec06.pdf#page=12|L6, diap. 12]]).

## Preguntas relacionadas

- [[Q20 Sistemas normales y su relación con las EDO de orden m]] — Sistemas normales. Definiciones básicas. Relación entre una EDO de orden m y un sistema normal.
- [[Q23 Condición de Lipschitz y condición de Lipschitz local]] — La condición de Lipschitz. La condición de Lipschitz local.

## Tarjetas

#flashcards/ode

¿Desigualdad entre las normas de un vector?::$\frac1{\sqrt m}\|x\|\le|x|\le\|x\|$, donde $|x|=\max|x_i|$ ([[Lec06.pdf#page=10|L6, diap. 10]])
¿Norma de una matriz y estimación de los elementos de un producto?::$\|\mathbb{A}\|=\max|a_{ij}|$; $|c_{ij}|\le n\|\mathbb{A}\|\|\mathbb{B}\|$ ([[Lec06.pdf#page=12|L6, diap. 12]])

## Fuentes

- [[Lec06.pdf#page=10|L6, diap. 10]] · [[Lec06-es#^s10|transcripción Lec06, diapositiva 10]]
- [[Lec06.pdf#page=11|L6, diap. 11]] · [[Lec06-es#^s11|transcripción Lec06, diapositiva 11]]
- [[Lec06.pdf#page=12|L6, diap. 12]] · [[Lec06-es#^s12|transcripción Lec06, diapositiva 12]]
- [[Lec06.pdf#page=13|L6, diap. 13]] · [[Lec06-es#^s13|transcripción Lec06, diapositiva 13]]
- [[Lec06.pdf#page=14|L6, diap. 14]] · [[Lec06-es#^s14|transcripción Lec06, diapositiva 14]]
- [[Lec06.pdf#page=15|L6, diap. 15]] · [[Lec06-es#^s15|transcripción Lec06, diapositiva 15]]
- [[Lec06.pdf#page=16|L6, diap. 16]] · [[Lec06-es#^s16|transcripción Lec06, diapositiva 16]]
- [[Lec07.pdf#page=4|L7, diap. 4]] · [[Lec07-es#^s4|transcripción Lec07, diapositiva 4]]
- [[Lec07.pdf#page=8|L7, diap. 8]] · [[Lec07-es#^s8|transcripción Lec07, diapositiva 8]]

Notas: [[Forma vectorial de un sistema normal]], [[Normas vectoriales]], [[Norma matricial]], [[Continuidad, derivabilidad e integrabilidad de funciones vectoriales]], [[Solución de un sistema normal]], [[Problema de Cauchy para un sistema normal]]
