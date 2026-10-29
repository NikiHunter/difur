---
type: exam-question
id: Q31
number: 31
original: "Точка единственности и область единственности."
topic: "[[Punto de unicidad]]"
tags: [exam, ode/uniqueness]
sources: ["[[Lec01.pdf#page=12]]", "[[Lec01-es#^s12]]", "[[Lec01.pdf#page=13]]", "[[Lec01-es#^s13]]", "[[Lec09.pdf#page=11]]", "[[Lec09-es#^s11]]", "[[Lec10.pdf#page=4]]", "[[Lec10-es#^s4]]"]
prereqs: ["[[Punto de unicidad]]", "[[Dominio de unicidad]]"]
status: draft
confidence: high
time_to_answer: "3 min"
---
# Q31. Punto de unicidad y dominio de unicidad.

> [!abstract] Respuesta en 30 segundos
> Para un sistema normal $\frac{dx}{dt}=f(t,x)$, un punto $(t_0,x_0)$ es un punto de unicidad si dos soluciones cualesquiera del problema de Cauchy con estos datos iniciales coinciden en algún intervalo $(\alpha,\beta)\ni t_0$; $G$ es un dominio de unicidad si cada uno de sus puntos es un punto de unicidad ([[Lec09.pdf#page=11|L9, diap. 11]]). Para la ecuación (1.1.1), la definición 1.1.5 se construye del mismo modo ([[Lec01.pdf#page=12|L1, diap. 12]]).

## Respuesta detallada

### Definiciones

![[Punto de unicidad#^def-system]]

![[Dominio de unicidad#^def]]

![[Punto de unicidad#^def]]

## Esquema de la respuesta (qué decir, por orden)

1. Definición 2.5.1 (figura: dos soluciones coinciden en $(\alpha,\beta)$).
2. Definición 2.5.2.
3. Comparación con la definición 1.1.5.
4. Una condición suficiente: el teorema 2.5.1.

## Qué más pueden preguntar

- Una condición suficiente: el teorema 2.5.1 ($f\in C$, $f\in\mathrm{Lip}_{x,loc}$) ([[Lec10.pdf#page=4|L10, diap. 4]]).
- Un ejemplo de punto que no es de unicidad: $(0,0)$ para $y'=2\sqrt y$ ([[Lec01.pdf#page=13|L1, diap. 13]]).

## Errores típicos

- La coincidencia solo se exige en algún intervalo que contenga $t_0$, no en todo el dominio de definición de las soluciones ([[Lec09.pdf#page=11|L9, diap. 11]]).

## Preguntas relacionadas

- [[Q32 Lema de Gronwall]] — Lema de Gronwall.
- [[Q33 Teorema de unicidad]] — Teorema de unicidad.
- [[Q02 Teoremas de existencia y unicidad, soluciones singulares, generales y particulares]] — Teoremas de existencia y unicidad (enunciados). Soluciones singulares, generales y particulares.

## Tarjetas

#flashcards/ode

¿Punto de unicidad (def. 2.5.1)?::Dos soluciones cualesquiera del problema de Cauchy con datos iniciales $(t_0,x_0)$ coinciden en algún $(\alpha,\beta)\ni t_0$ ([[Lec09.pdf#page=11|L9, diap. 11]])
¿Dominio de unicidad?::$G$ cada uno de cuyos puntos es un punto de unicidad ([[Lec09.pdf#page=11|L9, diap. 11]])

## Fuentes

- [[Lec01.pdf#page=12|L1, diap. 12]] · [[Lec01-es#^s12|transcripción Lec01, diapositiva 12]]
- [[Lec01.pdf#page=13|L1, diap. 13]] · [[Lec01-es#^s13|transcripción Lec01, diapositiva 13]]
- [[Lec09.pdf#page=11|L9, diap. 11]] · [[Lec09-es#^s11|transcripción Lec09, diapositiva 11]]
- [[Lec10.pdf#page=4|L10, diap. 4]] · [[Lec10-es#^s4|transcripción Lec10, diapositiva 4]]

Notas: [[Punto de unicidad]], [[Dominio de unicidad]]
