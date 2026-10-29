---
type: exam-question
id: Q13
number: 13
original: "Теорема Пеано. Лемма об эквивалентном интегральном уравнении."
topic: "[[Teorema de Peano]]"
tags: [exam, ode/peano]
sources: ["[[Lec04.pdf#page=7]]", "[[Lec04-es#^s7]]", "[[Lec04.pdf#page=8]]", "[[Lec04-es#^s8]]", "[[Lec04.pdf#page=9]]", "[[Lec04-es#^s9]]", "[[Lec04.pdf#page=10]]", "[[Lec04-es#^s10]]", "[[Lec04.pdf#page=11]]", "[[Lec04-es#^s11]]", "[[Lec05.pdf#page=4]]", "[[Lec05-es#^s4]]", "[[Lec05.pdf#page=5]]", "[[Lec05-es#^s5]]", "[[Lec08.pdf#page=5]]", "[[Lec08-es#^s5]]"]
prereqs: ["[[Solución de la ecuación integral]]", "[[Teorema de Peano]]", "[[Lema de la ecuación integral equivalente]]"]
status: draft
confidence: high
time_to_answer: "7 min"
---
# Q13. Teorema de Peano. Lema de la ecuación integral equivalente.

> [!abstract] Respuesta en 30 segundos
> Teorema de Peano 1.4.1: para $\frac{dx}{dt}=f(t,x)$, $f\in C(G)$, $G\subset\mathbb{R}^2_{t,x}$, para todo $(t_0,x_0)\in G$ el problema de Cauchy tiene solución ([[Lec04.pdf#page=7|L4, diap. 7]]). Lema 1.4.1: $\varphi$ es solución del problema de Cauchy con datos iniciales $(t_0,x_0)$ $\Leftrightarrow$ $\varphi$ es solución de la ecuación integral $\varphi(t)=x_0+\int_{t_0}^tf(s,\varphi(s))ds$ ([[Lec04.pdf#page=9|L4, diap. 9]]); (N) integrando la identidad $\varphi'=f(t,\varphi)$, (S) derivando la identidad integral ([[Lec04.pdf#page=10|L4, diap. 10]], [[Lec04.pdf#page=11|diap. 11]]).

## Respuesta detallada

### Definiciones

![[Solución de la ecuación integral#^def]]

### Teorema

![[Teorema de Peano#^thm2]]

![[Lema de la ecuación integral equivalente#^thm]]

### Demostración

![[Lema de la ecuación integral equivalente#^proof]]

## Esquema de la respuesta (qué decir, por orden)

1. El enunciado del teorema de Peano 1.4.1.
2. La ecuación integral (1.4.2) y la definición de su solución.
3. Lema 1.4.1: el enunciado.
4. (N): integramos $\varphi'(s)=f(s,\varphi(s))$ desde $t_0$ hasta $t$.
5. (S): por la continuidad del integrando $\varphi\in C^1$, derivamos.
6. Conclusión: el teorema de Peano se reduce a la existencia de una solución de la ecuación integral.

## Qué más pueden preguntar

- Para qué sirve el lema: «Ahora nos basta con demostrar que ∃ una solución de la ecuación integral» ([[Lec05.pdf#page=5|L5, diap. 5]]).
- El análogo para sistemas es el lema 2.4.1 ([[Lec08.pdf#page=5|L8, diap. 5]]).

## Errores típicos

- En la diapositiva 8 aparece impreso $f(x,\varphi(s))$ en (1.4.2); lo correcto es $f(s,\varphi(s))$ ⟦F-L04P08⟧ ([[Lec04.pdf#page=8|L4, diap. 8]]).
- La definición de solución de la ecuación integral solo exige la continuidad de $\varphi$; la derivabilidad se deduce de la ecuación ([[Lec04.pdf#page=8|L4, diap. 8]], [[Lec04.pdf#page=11|diap. 11]]).

## Preguntas relacionadas

- [[Q02 Teoremas de existencia y unicidad, soluciones singulares, generales y particulares]] — Teoremas de existencia y unicidad (enunciados). Soluciones singulares, generales y particulares.
- [[Q14 Inicio de la demostración del teorema de Peano]] — Comienzo de la demostración del teorema de Peano.
- [[Q19 Conclusión de la demostración del teorema de Peano]] — Final de la demostración del teorema de Peano.
- [[Q26 Teorema de Picard e inicio de su demostración]] — Teorema de Picard y comienzo de su demostración.

## Tarjetas

#flashcards/ode

¿Lema 1.4.1 de la ecuación integral equivalente?::$\varphi$ es solución del problema de Cauchy para $x'=f(t,x)$ con datos iniciales $(t_0,x_0)$ ⇔ $\varphi(t)=x_0+\int_{t_0}^tf(s,\varphi(s))ds$ ([[Lec04.pdf#page=9|L4, diap. 9]])
¿Qué significa «solución de la ecuación integral en $(a,b)$»?::$\varphi\in C(a,b)$, $(t,\varphi(t))\in G$ y la igualdad (1.4.2) para todo $t\in(a,b)$ ([[Lec04.pdf#page=8|L4, diap. 8]])

## Fuentes

- [[Lec04.pdf#page=7|L4, diap. 7]] · [[Lec04-es#^s7|transcripción Lec04, diapositiva 7]]
- [[Lec04.pdf#page=8|L4, diap. 8]] · [[Lec04-es#^s8|transcripción Lec04, diapositiva 8]]
- [[Lec04.pdf#page=9|L4, diap. 9]] · [[Lec04-es#^s9|transcripción Lec04, diapositiva 9]]
- [[Lec04.pdf#page=10|L4, diap. 10]] · [[Lec04-es#^s10|transcripción Lec04, diapositiva 10]]
- [[Lec04.pdf#page=11|L4, diap. 11]] · [[Lec04-es#^s11|transcripción Lec04, diapositiva 11]]
- [[Lec05.pdf#page=4|L5, diap. 4]] · [[Lec05-es#^s4|transcripción Lec05, diapositiva 4]]
- [[Lec05.pdf#page=5|L5, diap. 5]] · [[Lec05-es#^s5|transcripción Lec05, diapositiva 5]]
- [[Lec08.pdf#page=5|L8, diap. 5]] · [[Lec08-es#^s5|transcripción Lec08, diapositiva 5]]

Notas: [[Solución de la ecuación integral]], [[Teorema de Peano]], [[Lema de la ecuación integral equivalente]]
