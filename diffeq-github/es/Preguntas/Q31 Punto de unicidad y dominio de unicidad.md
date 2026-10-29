---
id: Q31
type: exam-question
number: 31
original: Точка единственности и область единственности.
status: draft
confidence: high
time_to_answer: 3 min
tags:
- exam
- ode/uniqueness
---
# Q31. Punto de unicidad y dominio de unicidad.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q31 Punto de unicidad y dominio de unicidad.md`](<../../../diffeq/es/Preguntas/Q31 Punto de unicidad y dominio de unicidad.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Para un sistema normal $`\frac{dx}{dt}=f(t,x)`$, un punto $`(t_0,x_0)`$ es un punto de unicidad si dos soluciones cualesquiera del problema de Cauchy con estos datos iniciales coinciden en algún intervalo $`(\alpha,\beta)\ni t_0`$; $`G`$ es un dominio de unicidad si cada uno de sus puntos es un punto de unicidad ([L9, diap. 11](../Fuentes/Texto/Lec09-es.md#s11)). Para la ecuación (1.1.1), la definición 1.1.5 se construye del mismo modo ([L1, diap. 12](../Fuentes/Texto/Lec01-es.md#s12)).

## Respuesta detallada

### Definiciones

> **Definición 2.5.1 (para un sistema normal)**
>
> Consideremos un sistema normal $`\dfrac{dx}{dt}=f(t,x)`$, $`G\subset\mathbb{R}^{n+1}_{t,x}`$. Un punto $`(t_0,x_0)`$ es un **punto de unicidad** si para cualesquiera $`\varphi_1(t)`$, $`\varphi_2(t)`$, soluciones del problema de Cauchy con datos iniciales $`(t_0,x_0)`$, existe un intervalo $`(\alpha,\beta)\ni t_0`$ tal que
> ```math
> \varphi_1(t)\equiv\varphi_2(t)\qquad\forall t\in(\alpha,\beta).
> ```
> ([L9, diap. 11](../Fuentes/Texto/Lec09-es.md#s11))
>
> *Bloque de: [Punto de unicidad](<../Conceptos/Punto de unicidad.md#def-system>)*

> **Definición 2.5.2**
>
> $`G`$ se llama **dominio de unicidad** si $`\forall(t_0,x_0)\in G`$ es un punto de unicidad. ([L9, diap. 11](../Fuentes/Texto/Lec09-es.md#s11))
>
> *Bloque de: [Dominio de unicidad](<../Conceptos/Dominio de unicidad.md#def>)*

> **Definición 1.1.5**
>
> Un punto $`(x_0,y_0)`$ se llama **punto de unicidad** de la ecuación (1.1.1) si para cualesquiera dos soluciones $`y_1(x)`$ y $`y_2(x)`$ del problema de Cauchy con datos iniciales $`(x_0,y_0)`$ existe un intervalo $`(\alpha,\beta)\ni x_0`$ tal que
> ```math
> y_1(x)\equiv y_2(x)\quad\text{en}\quad(\alpha,\beta).
> ```
> ([L1, diap. 12](../Fuentes/Texto/Lec01-es.md#s12))
>
> *Bloque de: [Punto de unicidad](<../Conceptos/Punto de unicidad.md#def>)*

## Esquema de la respuesta (qué decir, por orden)

1. Definición 2.5.1 (figura: dos soluciones coinciden en $`(\alpha,\beta)`$).
2. Definición 2.5.2.
3. Comparación con la definición 1.1.5.
4. Una condición suficiente: el teorema 2.5.1.

## Qué más pueden preguntar

- Una condición suficiente: el teorema 2.5.1 ($`f\in C`$, $`f\in\mathrm{Lip}_{x,loc}`$) ([L10, diap. 4](../Fuentes/Texto/Lec10-es.md#s4)).
- Un ejemplo de punto que no es de unicidad: $`(0,0)`$ para $`y'=2\sqrt y`$ ([L1, diap. 13](../Fuentes/Texto/Lec01-es.md#s13)).

## Errores típicos

- La coincidencia solo se exige en algún intervalo que contenga $`t_0`$, no en todo el dominio de definición de las soluciones ([L9, diap. 11](../Fuentes/Texto/Lec09-es.md#s11)).

## Preguntas relacionadas

- [Q32 Lema de Gronwall](<Q32 Lema de Gronwall.md>) — Lema de Gronwall.
- [Q33 Teorema de unicidad](<Q33 Teorema de unicidad.md>) — Teorema de unicidad.
- [Q02 Teoremas de existencia y unicidad, soluciones singulares, generales y particulares](<Q02 Teoremas de existencia y unicidad, soluciones singulares, generales y particulares.md>) — Teoremas de existencia y unicidad (enunciados). Soluciones singulares, generales y particulares.

## Tarjetas

#flashcards/ode

- **¿Punto de unicidad (def. 2.5.1)?** — Dos soluciones cualesquiera del problema de Cauchy con datos iniciales $`(t_0,x_0)`$ coinciden en algún $`(\alpha,\beta)\ni t_0`$ ([L9, diap. 11](../Fuentes/Texto/Lec09-es.md#s11))
- **¿Dominio de unicidad?** — $`G`$ cada uno de cuyos puntos es un punto de unicidad ([L9, diap. 11](../Fuentes/Texto/Lec09-es.md#s11))

## Fuentes

- [L1, diap. 12](../Fuentes/Texto/Lec01-es.md#s12) · [transcripción Lec01, diapositiva 12](../Fuentes/Texto/Lec01-es.md#s12)
- [L1, diap. 13](../Fuentes/Texto/Lec01-es.md#s13) · [transcripción Lec01, diapositiva 13](../Fuentes/Texto/Lec01-es.md#s13)
- [L9, diap. 11](../Fuentes/Texto/Lec09-es.md#s11) · [transcripción Lec09, diapositiva 11](../Fuentes/Texto/Lec09-es.md#s11)
- [L10, diap. 4](../Fuentes/Texto/Lec10-es.md#s4) · [transcripción Lec10, diapositiva 4](../Fuentes/Texto/Lec10-es.md#s4)

Notas: [Punto de unicidad](<../Conceptos/Punto de unicidad.md>), [Dominio de unicidad](<../Conceptos/Dominio de unicidad.md>)
