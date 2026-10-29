---
type: exam-question
id: Q43
number: 43
original: "Теорема о свойствах определителя Вронского."
topic: "[[Teorema de las propiedades del wronskiano]]"
tags: [exam, ode/linear-homogeneous]
sources: ["[[Lec12.pdf#page=7]]", "[[Lec12-es#^s7]]", "[[Lec12.pdf#page=8]]", "[[Lec12-es#^s8]]", "[[Lec12.pdf#page=9]]", "[[Lec12-es#^s9]]", "[[Lec12.pdf#page=10]]", "[[Lec12-es#^s10]]", "[[Lec12.pdf#page=11]]", "[[Lec12-es#^s11]]", "[[Lec12.pdf#page=12]]", "[[Lec12-es#^s12]]", "[[Lec12.pdf#page=14]]", "[[Lec12-es#^s14]]", "[[Lec15.pdf#page=11]]", "[[Lec15-es#^s11]]"]
prereqs: ["[[Wronskiano]]", "[[Teorema de las propiedades del wronskiano]]"]
status: draft
confidence: high
time_to_answer: "10 min"
---
# Q43. Teorema de las propiedades del determinante de Wronski.

> [!abstract] Respuesta en 30 segundos
> Teorema 3.2.2: para soluciones $x_1,\dots,x_n$ de una EDLH-$n$ son equivalentes: (1) la dependencia lineal en $(a,b)$, (2) $\mathcal W\equiv0$ en $(a,b)$, (3) $\mathcal W(t_0)=0$ en un punto; el corolario 3.2.2 dice lo mismo para la independencia y $\mathcal W\neq0$ ([[Lec12.pdf#page=8|L12, diap. 8]]). (1)⇒(2): una solución no trivial de un sistema algebraico homogéneo ⇒ su determinante es 0 ([[Lec12.pdf#page=9|L12, diap. 9]], [[Lec12.pdf#page=10|diap. 10]]); (3)⇒(1): unos $\tilde C_i$ no triviales del sistema en $t_0$ dan una solución con datos iniciales nulos, que por el teorema de unicidad es $\equiv0$ ([[Lec12.pdf#page=11|L12, diap. 11]], [[Lec12.pdf#page=12|diap. 12]]).

## Respuesta detallada

### Definiciones

![[Wronskiano#^def]]

### Teorema

![[Teorema de las propiedades del wronskiano#^thm]]

![[Teorema de las propiedades del wronskiano#^cor]]

### Demostración

![[Teorema de las propiedades del wronskiano#^proof]]

## Esquema de la respuesta (qué decir, por orden)

1. Enunciado: tres enunciados equivalentes; el esquema ① ⇒ ② ⇒ ③ ⇒ ①.
2. ① ⇒ ②: el sistema algebraico para $C_i$ en cada punto.
3. ② ⇒ ③ es evidente.
4. ③ ⇒ ①: la solución $x=\sum\tilde C_ix_i$ con datos iniciales nulos, comparación con $x^*\equiv0$, unicidad.
5. Corolario 3.2.2: las negaciones.

## Qué más pueden preguntar

- El análogo para sistemas es el teorema 4.2.2 ([[Lec15.pdf#page=11|L15, diap. 11]]).
- Aplicación: un SFS mediante $\mathcal W(t_0)=1$ ([[Lec12.pdf#page=14|L12, diap. 14]]).

## Errores típicos

- El paso clave es ③ ⇒ ① con el teorema de unicidad ([[Lec12.pdf#page=12|L12, diap. 12]]).
- Lapsus en la pizarra $|C_1|+\dots+|C_n|\ge0$: debería ser $\neq0$ ⟦T-L12P10⟧ ([[Lec12.pdf#page=10|L12, diap. 10]]).
- El teorema trata de soluciones de una EDLH-$n$: la definición 3.2.1 introduce el wronskiano para soluciones ([[Lec12.pdf#page=7|L12, diap. 7]]).

## Preguntas relacionadas

- [[Q42 Wronskiano]] — El determinante de Wronski.
- [[Q44 Sistema fundamental de soluciones y el teorema de su existencia]] — Sistema fundamental de soluciones. Teorema de existencia de un SFS.
- [[Q54 Teorema de las propiedades de las soluciones de un sistema lineal homogéneo]] — Teorema de las propiedades de las soluciones de un sistema lineal homogéneo.

## Tarjetas

#flashcards/ode

¿Teorema 3.2.2 (el wronskiano)?::Para soluciones de una EDLH-$n$: linealmente dependientes ⇔ $\mathcal W\equiv0$ ⇔ $\mathcal W(t_0)=0$ en un punto ([[Lec12.pdf#page=8|L12, diap. 8]])
¿Cómo se demuestra ③ ⇒ ① en el teorema 3.2.2?::La solución $\sum\tilde C_ix_i$ con datos iniciales nulos en $t_0$ coincide con $x^*\equiv0$ por el teorema de unicidad ([[Lec12.pdf#page=12|L12, diap. 12]])

## Fuentes

- [[Lec12.pdf#page=7|L12, diap. 7]] · [[Lec12-es#^s7|transcripción Lec12, diapositiva 7]]
- [[Lec12.pdf#page=8|L12, diap. 8]] · [[Lec12-es#^s8|transcripción Lec12, diapositiva 8]]
- [[Lec12.pdf#page=9|L12, diap. 9]] · [[Lec12-es#^s9|transcripción Lec12, diapositiva 9]]
- [[Lec12.pdf#page=10|L12, diap. 10]] · [[Lec12-es#^s10|transcripción Lec12, diapositiva 10]]
- [[Lec12.pdf#page=11|L12, diap. 11]] · [[Lec12-es#^s11|transcripción Lec12, diapositiva 11]]
- [[Lec12.pdf#page=12|L12, diap. 12]] · [[Lec12-es#^s12|transcripción Lec12, diapositiva 12]]
- [[Lec12.pdf#page=14|L12, diap. 14]] · [[Lec12-es#^s14|transcripción Lec12, diapositiva 14]]
- [[Lec15.pdf#page=11|L15, diap. 11]] · [[Lec15-es#^s11|transcripción Lec15, diapositiva 11]]

Notas: [[Wronskiano]], [[Teorema de las propiedades del wronskiano]]
