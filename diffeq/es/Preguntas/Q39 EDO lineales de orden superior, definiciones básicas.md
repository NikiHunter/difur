---
type: exam-question
id: Q39
number: 39
original: "Линейные ДУ высших порядков. Основные определения."
topic: "[[EDO lineal de orden n]]"
tags: [exam, ode/linear-n]
sources: ["[[Lec11b.pdf#page=5]]", "[[Lec11b-es#^s5]]", "[[Lec11b.pdf#page=6]]", "[[Lec11b-es#^s6]]", "[[Lec11b.pdf#page=7]]", "[[Lec11b-es#^s7]]", "[[Lec11b.pdf#page=8]]", "[[Lec11b-es#^s8]]", "[[Lec12.pdf#page=4]]", "[[Lec12-es#^s4]]", "[[Lec14.pdf#page=4]]", "[[Lec14-es#^s4]]"]
prereqs: ["[[EDO lineal de orden n]]", "[[Problema de Cauchy para una EDL-n]]", "[[Ecuación lineal homogénea de orden n]]", "[[Ecuación lineal no homogénea de orden n]]", "[[Ejemplo — EDL-3]]"]
status: draft
confidence: high
time_to_answer: "4 min"
---
# Q39. ED lineales de orden superior. Definiciones básicas.

> [!abstract] Respuesta en 30 segundos
> Una EDL-$n$ es $x^{(n)}+p_1(t)x^{(n-1)}+\dots+p_n(t)x=q(t)$ con $p_i$ dadas; una solución en $(\alpha,\beta)$ es una función $\varphi\in C^n$ que convierte la ecuación en una identidad, con $(t,\varphi(t))\in G=(\alpha,\beta)\times\mathbb{R}$ ([[Lec11b.pdf#page=5|L11b, diap. 5]]). Problema de Cauchy: fijamos $t_0\in(a,b)$ y $n$ números $x_0,x_0',\dots,x_0^{(n-1)}$ y exigimos $\varphi^{(k)}(t_0)=x_0^{(k)}$, $k=0,\dots,n-1$ ([[Lec11b.pdf#page=7|L11b, diap. 7]]). Para $q\equiv0$ la ecuación es homogénea (EDLH-$n$) ([[Lec12.pdf#page=4|L12, diap. 4]]).

## Respuesta detallada

### Definiciones

![[EDO lineal de orden n#^def]]

![[EDO lineal de orden n#^def2]]

![[Problema de Cauchy para una EDL-n#^def]]

![[Ecuación lineal homogénea de orden n#^def]]

![[Ecuación lineal no homogénea de orden n#^def]]

### Ejemplo

![[Ejemplo — EDL-3#^example]]

## Esquema de la respuesta (qué decir, por orden)

1. La definición 3.1.1 de EDL-$n$.
2. La definición 3.1.2 de solución; $G$ es una franja vertical.
3. La definición 3.1.3 del problema de Cauchy ($n$ números iniciales).
4. Ecuaciones homogéneas y no homogéneas, el operador $L$.
5. Un ejemplo de EDL-3.

## Qué más pueden preguntar

- El teorema de existencia y unicidad 3.1.1 — Q40 ([[Lec11b.pdf#page=8|L11b, diap. 8]]).
- La diferencia con una EDO general: $G=(\alpha,\beta)\times\mathbb{R}$, no un dominio arbitrario ([[Lec11b.pdf#page=6|L11b, diap. 6]]).

## Errores típicos

- En la diapositiva los intervalos $[a,b]$, $(\alpha,\beta)$, $(a,b)$ no concuerdan, y no se dice nada de la continuidad de $q$ ⟦M-L11bP05⟧ ([[Lec11b.pdf#page=5|L11b, diap. 5]]).
- En el problema de Cauchy hay $n$ números iniciales (resaltado con «!» en la diapositiva); la errata $x_0^{(n_1)}$ en lugar de $x_0^{(n-1)}$ ⟦T-L11bP07⟧ ([[Lec11b.pdf#page=7|L11b, diap. 7]]).

## Preguntas relacionadas

- [[Q40 Teorema de existencia y unicidad para EDL-n]] — Teorema de existencia y unicidad para una EDL-n.
- [[Q41 Propiedades del operador L]] — Propiedades del operador que genera las ecuaciones lineales homogéneas de orden n.
- [[Q50 Solución general de una EDLNH-n]] — Solución general de una ecuación diferencial lineal no homogénea de orden n.

## Tarjetas

#flashcards/ode

¿Solución de una EDL-$n$ en $(\alpha,\beta)$ (def. 3.1.2)?::$\varphi\in C^n((\alpha,\beta))$, la identidad $\varphi^{(n)}+p_1\varphi^{(n-1)}+\dots+p_n\varphi\equiv q$, $(t,\varphi(t))\in(\alpha,\beta)\times\mathbb{R}$ ([[Lec11b.pdf#page=5|L11b, diap. 5]])
¿Datos iniciales del problema de Cauchy para una EDL-$n$?::$t_0\in(a,b)$ y $n$ números $x_0,\dots,x_0^{(n-1)}$: $\varphi^{(k)}(t_0)=x_0^{(k)}$ ([[Lec11b.pdf#page=7|L11b, diap. 7]])

## Fuentes

- [[Lec11b.pdf#page=5|L11b, diap. 5]] · [[Lec11b-es#^s5|transcripción Lec11b, diapositiva 5]]
- [[Lec11b.pdf#page=6|L11b, diap. 6]] · [[Lec11b-es#^s6|transcripción Lec11b, diapositiva 6]]
- [[Lec11b.pdf#page=7|L11b, diap. 7]] · [[Lec11b-es#^s7|transcripción Lec11b, diapositiva 7]]
- [[Lec11b.pdf#page=8|L11b, diap. 8]] · [[Lec11b-es#^s8|transcripción Lec11b, diapositiva 8]]
- [[Lec12.pdf#page=4|L12, diap. 4]] · [[Lec12-es#^s4|transcripción Lec12, diapositiva 4]]
- [[Lec14.pdf#page=4|L14, diap. 4]] · [[Lec14-es#^s4|transcripción Lec14, diapositiva 4]]

Notas: [[EDO lineal de orden n]], [[Problema de Cauchy para una EDL-n]], [[Ecuación lineal homogénea de orden n]], [[Ecuación lineal no homogénea de orden n]], [[Ejemplo — EDL-3]]
