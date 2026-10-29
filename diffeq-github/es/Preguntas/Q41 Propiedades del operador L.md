---
id: Q41
type: exam-question
number: 41
original: Свойства оператора, порождающего однородные линейные уравнения порядка n.
status: draft
confidence: medium
time_to_answer: 3 min
tags:
- exam
- ode/linear-homogeneous
---
# Q41. Propiedades del operador que genera las ecuaciones lineales homogéneas de orden n.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q41 Propiedades del operador L.md`](<../../../diffeq/es/Preguntas/Q41 Propiedades del operador L.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> El operador $`L:C^n((a,b))\to C((a,b))`$, $`L(x)=x^{(n)}+p_1(t)x^{(n-1)}+\dots+p_n(t)x`$; $`x`$ es solución de la EDLH-$`n`$ $`\Leftrightarrow`$ $`L(x)\equiv0`$ ([L12, diap. 4](../Fuentes/Texto/Lec12-es.md#s4)). Teorema 3.2.1: $`L`$ es un operador lineal: $`L(x_1+x_2)=L(x_1)+L(x_2)`$, $`L(\alpha x_1)=\alpha L(x_1)`$; corolario 3.2.1: el conjunto de soluciones de una EDLH-$`n`$ es un espacio lineal, y toda combinación lineal de soluciones es solución ([L12, diap. 5](../Fuentes/Texto/Lec12-es.md#s5)).

## Respuesta detallada

### Definiciones

> **EDLH-$`n`$ y el operador $`L`$ (diapositiva «§2. Ecuación lineal homogénea de orden $`n`$»)**
>
> ```math
> x^{(n)}+p_1(t)x^{(n-1)}+\dots+p_n(t)x=0,\qquad p_1,\dots,p_n\in C((a,b)).
> ```
> Consideremos el operador $`L:C^n((a,b))\to C((a,b))`$,
> ```math
> L(x):=x^{(n)}+p_1(t)x^{(n-1)}+\dots+p_n(t)x,\qquad x\in C^n((a,b));
> ```
> ```math
> x(t)\ \text{es solución de la EDLH-}n\ \Leftrightarrow\ L(x(t))\equiv0.
> ```
> ([L12, diap. 4](../Fuentes/Texto/Lec12-es.md#s4))
>
> *Bloque de: [Ecuación lineal homogénea de orden n](<../Conceptos/Ecuación lineal homogénea de orden n.md#def>)*

### Teorema

> **Teorema 3.2.1**
>
> $`L`$ es un operador lineal.
>
> Anotación manuscrita: $`x_1=x_1(t)\in C^n(a,b)`$, $`x_2=x_2(t)\in C^n(a,b)`$, $`\alpha\in\mathbb{R}`$:
> ```math
> \begin{cases}L(x_1+x_2)=L(x_1)+L(x_2)\\ L(\alpha x_1)=\alpha L(x_1)\end{cases}
> ```
> ([L12, diap. 5](../Fuentes/Texto/Lec12-es.md#s5))
>
> *Bloque de: [Teorema de la linealidad del operador L](<../Conceptos/Teorema de la linealidad del operador L.md#thm>)*

> **Corolario 3.2.1**
>
> El conjunto de soluciones de una EDLH-$`n`$ es un espacio lineal. ([L12, diap. 5](../Fuentes/Texto/Lec12-es.md#s5))
>
> *Bloque de: [Teorema de la linealidad del operador L](<../Conceptos/Teorema de la linealidad del operador L.md#cor>)*

> [!IMPORTANT]
> **Demostración del teorema 3.2.1**
>
> La anotación manuscrita solo explica qué significa «operador lineal»; no hay demostración ([L12, diap. 5](../Fuentes/Texto/Lec12-es.md#s5)).

## Esquema de la respuesta (qué decir, por orden)

1. La definición del operador $`L`$ y su relación con la EDLH-$`n`$.
2. Teorema 3.2.1: las dos propiedades de linealidad.
3. El corolario 3.2.1 y la observación sobre combinaciones lineales.

## Qué más pueden preguntar

- Dependencia lineal de funciones ([L12, diap. 6](../Fuentes/Texto/Lec12-es.md#s6)).
- Una base del espacio de soluciones es un SFS, Q44–Q45 ([L13, diap. 4](../Fuentes/Texto/Lec13-es.md#s4)).

## Errores típicos

- ОЛДУ-$`n`$ / ОДЛУ-$`n`$ / ЛОДУ-$`n`$ de las diapositivas son una misma ecuación, la EDLH ⟦S-L12P05⟧ ([L12, diap. 4](../Fuentes/Texto/Lec12-es.md#s4)).
- El operador actúa de $`C^n((a,b))`$ en $`C((a,b))`$ ([L12, diap. 4](../Fuentes/Texto/Lec12-es.md#s4)).

## Preguntas relacionadas

- [Q42 Wronskiano](<Q42 Wronskiano.md>) — El determinante de Wronski.
- [Q44 Sistema fundamental de soluciones y el teorema de su existencia](<Q44 Sistema fundamental de soluciones y el teorema de su existencia.md>) — Sistema fundamental de soluciones. Teorema de existencia de un SFS.
- [Q45 Teorema de la solución general de una EDLH-n](<Q45 Teorema de la solución general de una EDLH-n.md>) — Teorema de la solución general de una EDLH-n.
- [Q53 Teorema del conjunto de soluciones de un sistema lineal homogéneo](<Q53 Teorema del conjunto de soluciones de un sistema lineal homogéneo.md>) — Teorema del conjunto de soluciones de un sistema lineal homogéneo.

## Tarjetas

#flashcards/ode

- **¿Consecuencia de la linealidad del operador $`L`$?** — El conjunto de soluciones de una EDLH-$`n`$ es un espacio lineal ([L12, diap. 5](../Fuentes/Texto/Lec12-es.md#s5))

## Fuentes

- [L12, diap. 4](../Fuentes/Texto/Lec12-es.md#s4) · [transcripción Lec12, diapositiva 4](../Fuentes/Texto/Lec12-es.md#s4)
- [L12, diap. 5](../Fuentes/Texto/Lec12-es.md#s5) · [transcripción Lec12, diapositiva 5](../Fuentes/Texto/Lec12-es.md#s5)
- [L12, diap. 6](../Fuentes/Texto/Lec12-es.md#s6) · [transcripción Lec12, diapositiva 6](../Fuentes/Texto/Lec12-es.md#s6)
- [L13, diap. 4](../Fuentes/Texto/Lec13-es.md#s4) · [transcripción Lec13, diapositiva 4](../Fuentes/Texto/Lec13-es.md#s4)

Notas: [Ecuación lineal homogénea de orden n](<../Conceptos/Ecuación lineal homogénea de orden n.md>), [Teorema de la linealidad del operador L](<../Conceptos/Teorema de la linealidad del operador L.md>)
