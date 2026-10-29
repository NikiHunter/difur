---
type: exam-question
id: Q40
number: 40
original: "Теорема существования и единственности для ЛДУ-n."
topic: "[[Teorema de existencia y unicidad para EDL-n]]"
tags: [exam, ode/linear-n]
sources: ["[[Lec06.pdf#page=8]]", "[[Lec06-es#^s8]]", "[[Lec08.pdf#page=6]]", "[[Lec08-es#^s6]]", "[[Lec11b.pdf#page=7]]", "[[Lec11b-es#^s7]]", "[[Lec11b.pdf#page=8]]", "[[Lec11b-es#^s8]]", "[[Lec11b.pdf#page=9]]", "[[Lec11b-es#^s9]]", "[[Lec11b.pdf#page=10]]", "[[Lec11b-es#^s10]]", "[[Lec11b.pdf#page=11]]", "[[Lec11b-es#^s11]]", "[[Lec12.pdf#page=12]]", "[[Lec12-es#^s12]]"]
prereqs: ["[[Problema de Cauchy para una EDL-n]]", "[[Teorema de existencia y unicidad para EDL-n]]"]
status: draft
confidence: medium
time_to_answer: "7 min"
---
# Q40. Teorema de existencia y unicidad para una EDL-n.

> [!abstract] Respuesta en 30 segundos
> Teorema 3.1.1: para cualesquiera datos iniciales $(t_0,x_0,\dots,x_0^{(n-1)})\in(a,b)\times\mathbb{R}^n$ el problema de Cauchy tiene solución en $(a,b)$, y dos soluciones con los mismos datos iniciales coinciden ([[Lec11b.pdf#page=8|L11b, diap. 8]]). Demostración: con el cambio $y=(x,x',\dots,x^{(n-1)})^T$ la ecuación equivale al sistema $y'=\mathbb{P}(t)y+\mathbb{Q}(t)$ ([[Lec11b.pdf#page=9|L11b, diap. 9]], [[Lec11b.pdf#page=10|diap. 10]]); $f=\mathbb{P}y+\mathbb{Q}$ es continua y $\frac{\partial f}{\partial y}=\mathbb{P}\in C$, así que se cumplen las condiciones del teorema de Picard y del teorema de unicidad ([[Lec11b.pdf#page=11|L11b, diap. 11]]).

## Respuesta detallada

### Definiciones

![[Problema de Cauchy para una EDL-n#^def]]

### Teorema

![[Teorema de existencia y unicidad para EDL-n#^thm]]

### Demostración

![[Teorema de existencia y unicidad para EDL-n#^proof]]

> [!gap] Existencia en todo $(a,b)$
> La demostración remite al teorema de Picard, que da una solución solo en $[t_0-h,t_0+h]$; el paso a todo $(a,b)$ no se justifica en las diapositivas ([[Lec11b.pdf#page=11|L11b, diap. 11]], [[Lec08.pdf#page=6|L8, diap. 6]]).

## Esquema de la respuesta (qué decir, por orden)

1. El enunciado del teorema 3.1.1 (dos puntos).
2. Reducción a un sistema: $y_k=x^{(k-1)}$, la matriz $\mathbb{P}(t)$, la columna $\mathbb{Q}(t)$.
3. Equivalencia de la ecuación y del sistema.
4. Comprobación de las condiciones de Picard y de unicidad: $f$ y $\partial f/\partial y=\mathbb{P}$ son continuas.
5. Salvedad: la existencia global en $(a,b)$ no se demuestra en las diapositivas.

## Qué más pueden preguntar

- Reducción de una ED de orden $m$ a un sistema: proposición 2.1.1 ([[Lec06.pdf#page=8|L6, diap. 8]]).
- Dónde se usa la unicidad: en la demostración del teorema 3.2.2 ([[Lec12.pdf#page=12|L12, diap. 12]]).

## Errores típicos

- En la última ecuación del sistema la pizarra tiene $-p_n(t)y_n$; lo correcto es $-p_1(t)y_n$ ⟦T-L11bP09⟧ ([[Lec11b.pdf#page=9|L11b, diap. 9]]).
- La última fila de la matriz $\mathbb{P}$: $(-p_n,-p_{n-1},\dots,-p_1)$ ([[Lec11b.pdf#page=9|L11b, diap. 9]]).

## Preguntas relacionadas

- [[Q39 EDO lineales de orden superior, definiciones básicas]] — ED lineales de orden superior. Definiciones básicas.
- [[Q34 Teorema de existencia y unicidad]] — Teorema de existencia y unicidad.
- [[Q52 Existencia y unicidad de soluciones de un sistema lineal]] — Existencia y unicidad de soluciones de un sistema lineal de ecuaciones diferenciales.

## Tarjetas

#flashcards/ode

¿Cómo se reduce una EDL-$n$ a un sistema?::$y=(x,x',\dots,x^{(n-1)})^T$: $y'=\mathbb{P}(t)y+\mathbb{Q}(t)$, la última fila de $\mathbb{P}$ es $(-p_n,\dots,-p_1)$ ([[Lec11b.pdf#page=9|L11b, diap. 9]])

## Fuentes

- [[Lec06.pdf#page=8|L6, diap. 8]] · [[Lec06-es#^s8|transcripción Lec06, diapositiva 8]]
- [[Lec08.pdf#page=6|L8, diap. 6]] · [[Lec08-es#^s6|transcripción Lec08, diapositiva 6]]
- [[Lec11b.pdf#page=7|L11b, diap. 7]] · [[Lec11b-es#^s7|transcripción Lec11b, diapositiva 7]]
- [[Lec11b.pdf#page=8|L11b, diap. 8]] · [[Lec11b-es#^s8|transcripción Lec11b, diapositiva 8]]
- [[Lec11b.pdf#page=9|L11b, diap. 9]] · [[Lec11b-es#^s9|transcripción Lec11b, diapositiva 9]]
- [[Lec11b.pdf#page=10|L11b, diap. 10]] · [[Lec11b-es#^s10|transcripción Lec11b, diapositiva 10]]
- [[Lec11b.pdf#page=11|L11b, diap. 11]] · [[Lec11b-es#^s11|transcripción Lec11b, diapositiva 11]]
- [[Lec12.pdf#page=12|L12, diap. 12]] · [[Lec12-es#^s12|transcripción Lec12, diapositiva 12]]

Notas: [[Problema de Cauchy para una EDL-n]], [[Teorema de existencia y unicidad para EDL-n]]
