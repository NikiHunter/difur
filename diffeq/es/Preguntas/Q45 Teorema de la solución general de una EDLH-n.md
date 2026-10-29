---
type: exam-question
id: Q45
number: 45
original: "Теорема об общем решении ОДЛУ-n."
topic: "[[Teorema de la solución general de una EDLH-n]]"
tags: [exam, ode/linear-homogeneous]
sources: ["[[Lec13.pdf#page=4]]", "[[Lec13-es#^s4]]", "[[Lec13.pdf#page=5]]", "[[Lec13-es#^s5]]", "[[Lec13.pdf#page=6]]", "[[Lec13-es#^s6]]", "[[Lec13.pdf#page=7]]", "[[Lec13-es#^s7]]", "[[Lec13.pdf#page=16]]", "[[Lec13-es#^s16]]", "[[Lec15.pdf#page=18]]", "[[Lec15-es#^s18]]"]
prereqs: ["[[Teorema de la solución general de una EDLH-n]]"]
status: draft
confidence: high
time_to_answer: "7 min"
---
# Q45. Teorema de la solución general de una EDLH-n.

> [!abstract] Respuesta en 30 segundos
> Teorema 3.2.4: si $\varphi_1,\dots,\varphi_n$ es un SFS de una EDLH-$n$, toda solución se escribe de forma única como $x=c_1\varphi_1+\dots+c_n\varphi_n$; corolario 3.2.3: un SFS es una base del espacio de soluciones, y para hallar todas las soluciones basta con hallar un SFS ([[Lec13.pdf#page=4|L13, diap. 4]]). Existencia de los coeficientes: por el sistema algebraico en el punto $t_0$ con wronskiano no nulo y el teorema de unicidad ([[Lec13.pdf#page=5|L13, diap. 5]], [[Lec13.pdf#page=6|diap. 6]]); unicidad: por la independencia lineal del SFS ([[Lec13.pdf#page=7|L13, diap. 7]]).

## Respuesta detallada

### Teorema

![[Teorema de la solución general de una EDLH-n#^thm]]

![[Teorema de la solución general de una EDLH-n#^cor]]

### Demostración

![[Teorema de la solución general de una EDLH-n#^proof]]

## Esquema de la respuesta (qué decir, por orden)

1. El enunciado del teorema 3.2.4.
2. El sistema para $c_i$ en el punto $t_0$; su determinante es el wronskiano del SFS ($\neq0$).
3. La función $\tilde x=\sum\tilde c_i\varphi_i$ y el teorema de unicidad.
4. Unicidad de la descomposición mediante la independencia.
5. Corolario: una base; la conclusión sobre el SFS.

## Qué más pueden preguntar

- Cómo hallar un SFS con coeficientes constantes: método de Euler, Q49 ([[Lec13.pdf#page=16|L13, diap. 16]]).
- El análogo para sistemas es el teorema 4.2.4 ([[Lec15.pdf#page=18|L15, diap. 18]]).

## Errores típicos

- El determinante del sistema en $t_0$ es el wronskiano del SFS; es $\neq0$ por el corolario 3.2.2 ([[Lec13.pdf#page=5|L13, diap. 5]]).
- Hay que demostrar tanto la existencia como la unicidad de la descomposición ([[Lec13.pdf#page=6|L13, diap. 6]]).

## Preguntas relacionadas

- [[Q44 Sistema fundamental de soluciones y el teorema de su existencia]] — Sistema fundamental de soluciones. Teorema de existencia de un SFS.
- [[Q50 Solución general de una EDLNH-n]] — Solución general de una ecuación diferencial lineal no homogénea de orden n.
- [[Q56 Solución general de un sistema lineal homogéneo]] — Solución general de un sistema lineal homogéneo.

## Tarjetas

#flashcards/ode

¿Teorema 3.2.4 de la solución general de una EDLH-$n$?::Toda solución es $x=c_1\varphi_1+\dots+c_n\varphi_n$ con un único conjunto $c_i$, donde $\varphi_i$ es un SFS ([[Lec13.pdf#page=4|L13, diap. 4]])

## Fuentes

- [[Lec13.pdf#page=4|L13, diap. 4]] · [[Lec13-es#^s4|transcripción Lec13, diapositiva 4]]
- [[Lec13.pdf#page=5|L13, diap. 5]] · [[Lec13-es#^s5|transcripción Lec13, diapositiva 5]]
- [[Lec13.pdf#page=6|L13, diap. 6]] · [[Lec13-es#^s6|transcripción Lec13, diapositiva 6]]
- [[Lec13.pdf#page=7|L13, diap. 7]] · [[Lec13-es#^s7|transcripción Lec13, diapositiva 7]]
- [[Lec13.pdf#page=16|L13, diap. 16]] · [[Lec13-es#^s16|transcripción Lec13, diapositiva 16]]
- [[Lec15.pdf#page=18|L15, diap. 18]] · [[Lec15-es#^s18|transcripción Lec15, diapositiva 18]]

Notas: [[Teorema de la solución general de una EDLH-n]]
