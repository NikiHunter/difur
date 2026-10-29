---
type: exam-question
id: Q41
number: 41
original: "Свойства оператора, порождающего однородные линейные уравнения порядка n."
topic: "[[Teorema de la linealidad del operador L]]"
tags: [exam, ode/linear-homogeneous]
sources: ["[[Lec12.pdf#page=4]]", "[[Lec12-es#^s4]]", "[[Lec12.pdf#page=5]]", "[[Lec12-es#^s5]]", "[[Lec12.pdf#page=6]]", "[[Lec12-es#^s6]]", "[[Lec13.pdf#page=4]]", "[[Lec13-es#^s4]]"]
prereqs: ["[[Ecuación lineal homogénea de orden n]]", "[[Teorema de la linealidad del operador L]]"]
status: draft
confidence: medium
time_to_answer: "3 min"
---
# Q41. Propiedades del operador que genera las ecuaciones lineales homogéneas de orden n.

> [!abstract] Respuesta en 30 segundos
> El operador $L:C^n((a,b))\to C((a,b))$, $L(x)=x^{(n)}+p_1(t)x^{(n-1)}+\dots+p_n(t)x$; $x$ es solución de la EDLH-$n$ $\Leftrightarrow$ $L(x)\equiv0$ ([[Lec12.pdf#page=4|L12, diap. 4]]). Teorema 3.2.1: $L$ es un operador lineal: $L(x_1+x_2)=L(x_1)+L(x_2)$, $L(\alpha x_1)=\alpha L(x_1)$; corolario 3.2.1: el conjunto de soluciones de una EDLH-$n$ es un espacio lineal, y toda combinación lineal de soluciones es solución ([[Lec12.pdf#page=5|L12, diap. 5]]).

## Respuesta detallada

### Definiciones

![[Ecuación lineal homogénea de orden n#^def]]

### Teorema

![[Teorema de la linealidad del operador L#^thm]]

![[Teorema de la linealidad del operador L#^cor]]

> [!gap] Demostración del teorema 3.2.1
> La anotación manuscrita solo explica qué significa «operador lineal»; no hay demostración ([[Lec12.pdf#page=5|L12, diap. 5]]).

## Esquema de la respuesta (qué decir, por orden)

1. La definición del operador $L$ y su relación con la EDLH-$n$.
2. Teorema 3.2.1: las dos propiedades de linealidad.
3. El corolario 3.2.1 y la observación sobre combinaciones lineales.

## Qué más pueden preguntar

- Dependencia lineal de funciones ([[Lec12.pdf#page=6|L12, diap. 6]]).
- Una base del espacio de soluciones es un SFS, Q44–Q45 ([[Lec13.pdf#page=4|L13, diap. 4]]).

## Errores típicos

- ОЛДУ-$n$ / ОДЛУ-$n$ / ЛОДУ-$n$ de las diapositivas son una misma ecuación, la EDLH ⟦S-L12P05⟧ ([[Lec12.pdf#page=4|L12, diap. 4]]).
- El operador actúa de $C^n((a,b))$ en $C((a,b))$ ([[Lec12.pdf#page=4|L12, diap. 4]]).

## Preguntas relacionadas

- [[Q42 Wronskiano]] — El determinante de Wronski.
- [[Q44 Sistema fundamental de soluciones y el teorema de su existencia]] — Sistema fundamental de soluciones. Teorema de existencia de un SFS.
- [[Q45 Teorema de la solución general de una EDLH-n]] — Teorema de la solución general de una EDLH-n.
- [[Q53 Teorema del conjunto de soluciones de un sistema lineal homogéneo]] — Teorema del conjunto de soluciones de un sistema lineal homogéneo.

## Tarjetas

#flashcards/ode

¿Consecuencia de la linealidad del operador $L$?::El conjunto de soluciones de una EDLH-$n$ es un espacio lineal ([[Lec12.pdf#page=5|L12, diap. 5]])

## Fuentes

- [[Lec12.pdf#page=4|L12, diap. 4]] · [[Lec12-es#^s4|transcripción Lec12, diapositiva 4]]
- [[Lec12.pdf#page=5|L12, diap. 5]] · [[Lec12-es#^s5|transcripción Lec12, diapositiva 5]]
- [[Lec12.pdf#page=6|L12, diap. 6]] · [[Lec12-es#^s6|transcripción Lec12, diapositiva 6]]
- [[Lec13.pdf#page=4|L13, diap. 4]] · [[Lec13-es#^s4|transcripción Lec13, diapositiva 4]]

Notas: [[Ecuación lineal homogénea de orden n]], [[Teorema de la linealidad del operador L]]
