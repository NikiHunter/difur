---
type: exam-question
id: Q02
number: 2
original: "Теоремы существования и единственности (формулировки). Особые, общие и частные решения."
topic: "[[Teorema de Peano]]"
tags: [exam, ode/first-order, ode/peano]
sources: ["[[Lec01.pdf#page=11]]", "[[Lec01-es#^s11]]", "[[Lec01.pdf#page=12]]", "[[Lec01-es#^s12]]", "[[Lec01.pdf#page=13]]", "[[Lec01-es#^s13]]", "[[Lec01.pdf#page=14]]", "[[Lec01-es#^s14]]", "[[Lec04.pdf#page=7]]", "[[Lec04-es#^s7]]"]
prereqs: ["[[Punto de unicidad]]", "[[Solución singular]]", "[[Solución general]]", "[[Teorema de Peano]]", "[[Teorema de unicidad para EDO de primer orden]]", "[[Ejemplo — falta de unicidad para y′ = 2√y]]"]
status: draft
confidence: high
time_to_answer: "5 min"
---
# Q02. Teoremas de existencia y unicidad (enunciados). Soluciones singulares, generales y particulares.

> [!abstract] Respuesta en 30 segundos
> Existencia: por el teorema de Peano, para $f\in C(G)$ el problema de Cauchy tiene solución para todo punto $(x_0,y_0)\in G$ ([[Lec01.pdf#page=11|L1, diap. 11]]). Unicidad: para $f,\frac{\partial f}{\partial y}\in C(G)$ todo punto $G$ es un punto de unicidad (teorema 1.1.2) ([[Lec01.pdf#page=12|L1, diap. 12]]). Una solución singular es una solución ninguno de cuyos puntos de la gráfica es un punto de unicidad; una solución general $\Phi(x,c)$ es una familia de soluciones de la que se puede extraer la solución de cualquier problema de Cauchy; $\Phi(x,c_0)$ es una solución particular ([[Lec01.pdf#page=14|L1, diap. 14]]).

## Respuesta detallada

### Definiciones

![[Punto de unicidad#^def]]

![[Solución singular#^def]]

![[Solución general#^def]]

![[Solución general#^def2]]

### Teorema

![[Teorema de Peano#^thm]]

![[Teorema de unicidad para EDO de primer orden#^thm]]

### Ejemplo

![[Ejemplo — falta de unicidad para y′ = 2√y#^example]]

## Esquema de la respuesta (qué decir, por orden)

1. El enunciado del teorema de Peano y su sentido geométrico.
2. La definición de punto de unicidad.
3. Teorema de unicidad 1.1.2: las condiciones $f,\ \partial f/\partial y\in C(G)$.
4. El ejemplo $y'=2\sqrt y$: dónde falla la unicidad y por qué.
5. Las definiciones de solución singular, general y particular.

## Qué más pueden preguntar

- El sentido geométrico del teorema de Peano: todo el dominio $G$ está cubierto por curvas integrales ([[Lec01.pdf#page=11|L1, diap. 11]]).
- El teorema de Peano en la forma 1.4.1 para $\frac{dx}{dt}=f(t,x)$ y su demostración — Q13–Q19 ([[Lec04.pdf#page=7|L4, diap. 7]]).
- Por qué no hay unicidad en el ejemplo: $\frac{\partial f}{\partial y}=\frac1{\sqrt y}$ es discontinua en $y=0$ ([[Lec01.pdf#page=13|L1, diap. 13]]).

## Errores típicos

- Para la unicidad hace falta la continuidad tanto de $f$ como de $\frac{\partial f}{\partial y}$ ([[Lec01.pdf#page=12|L1, diap. 12]]).
- La solución particular solo está definida cuando hay una general ([[Lec01.pdf#page=14|L1, diap. 14]]).

## Preguntas relacionadas

- [[Q01 EDO de primer orden, solución, curva integral, problema de Cauchy]] — EDO de primer orden resuelta respecto a la derivada. Concepto de solución. Curva integral, problema de Cauchy.
- [[Q13 Teorema de Peano y lema de la ecuación integral equivalente]] — Teorema de Peano. Lema de la ecuación integral equivalente.
- [[Q33 Teorema de unicidad]] — Teorema de unicidad.
- [[Q34 Teorema de existencia y unicidad]] — Teorema de existencia y unicidad.

## Tarjetas

#flashcards/ode

¿Enunciado del teorema de Peano (1.1.1)?::$y'=f(x,y)$, $f\in C(G)$ ⇒ para todo $(x_0,y_0)\in G$ el problema de Cauchy tiene solución ([[Lec01.pdf#page=11|L1, diap. 11]])
¿Teorema de unicidad 1.1.2?::Si $f,\ \partial f/\partial y\in C(G)$, entonces todo punto $G$ es un punto de unicidad ([[Lec01.pdf#page=12|L1, diap. 12]])
¿Qué es una solución singular?::Una solución en $(a,b)$ ninguno de cuyos puntos $(x,y(x))$ es un punto de unicidad ([[Lec01.pdf#page=14|L1, diap. 14]])

## Fuentes

- [[Lec01.pdf#page=11|L1, diap. 11]] · [[Lec01-es#^s11|transcripción Lec01, diapositiva 11]]
- [[Lec01.pdf#page=12|L1, diap. 12]] · [[Lec01-es#^s12|transcripción Lec01, diapositiva 12]]
- [[Lec01.pdf#page=13|L1, diap. 13]] · [[Lec01-es#^s13|transcripción Lec01, diapositiva 13]]
- [[Lec01.pdf#page=14|L1, diap. 14]] · [[Lec01-es#^s14|transcripción Lec01, diapositiva 14]]
- [[Lec04.pdf#page=7|L4, diap. 7]] · [[Lec04-es#^s7|transcripción Lec04, diapositiva 7]]

Notas: [[Punto de unicidad]], [[Solución singular]], [[Solución general]], [[Teorema de Peano]], [[Teorema de unicidad para EDO de primer orden]], [[Ejemplo — falta de unicidad para y′ = 2√y]]
