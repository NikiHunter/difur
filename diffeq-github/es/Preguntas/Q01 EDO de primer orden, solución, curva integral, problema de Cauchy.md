---
id: Q01
type: exam-question
number: 1
original: ОДУ 1-го порядка, разрешенное относительно производной. Понятие решения. Интегральная кривая, Задача Коши.
status: draft
confidence: high
time_to_answer: 5 min
tags:
- exam
- ode/first-order
---
# Q01. EDO de primer orden resuelta respecto a la derivada. Concepto de solución. Curva integral, problema de Cauchy.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q01 EDO de primer orden, solución, curva integral, problema de Cauchy.md`](<../../../diffeq/es/Preguntas/Q01 EDO de primer orden, solución, curva integral, problema de Cauchy.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Una EDO de primer orden resuelta respecto a la derivada es una expresión $`\frac{dy}{dx}=f(x,y)`$, donde $`f:G\to\mathbb{R}`$ y $`G\subset\mathbb{R}^2`$ es un dominio ([L1, diap. 7](../Fuentes/Texto/Lec01-es.md#s7)). Una solución en $`(a,b)`$ es una función $`y(x)`$ con $`\exists y'`$, $`(x,y(x))\in G`$ y $`y'\equiv f(x,y)`$ en $`(a,b)`$ ([L1, diap. 8](../Fuentes/Texto/Lec01-es.md#s8)); la gráfica de una solución es una curva integral ([L1, diap. 9](../Fuentes/Texto/Lec01-es.md#s9)). Una solución del problema de Cauchy con datos iniciales $`(x_0,y_0)\in G`$ es una solución en $`(a,b)\ni x_0`$ con $`y(x_0)=y_0`$ ([L1, diap. 10](../Fuentes/Texto/Lec01-es.md#s10)).

## Respuesta detallada

### Definiciones

> **Definición 1.1.1**
>
> Sea $`G\subset\mathbb{R}^2`$ un dominio (anotación manuscrita en la diapositiva: «un conjunto abierto y conexo»). Consideremos $`f:G\to\mathbb{R}`$.
>
> Llamaremos **ecuación diferencial ordinaria (EDO) de primer orden resuelta respecto a la derivada** a una expresión de la forma
> ```math
> \frac{dy}{dx}=f(x,y). \qquad (1.1.1)
> ```
> ([L1, diap. 7](../Fuentes/Texto/Lec01-es.md#s7))
>
> *Bloque de: [EDO de primer orden resuelta respecto a la derivada](<../Conceptos/EDO de primer orden resuelta respecto a la derivada.md#def>)*

> **Definición 1.1.2**
>
> Una función $`y(x)`$ se llama **solución de la ecuación (1.1.1) en el intervalo $`(a,b)`$** si
> 1. $`\exists\,y'(x)\quad\forall x\in(a,b)`$ (derivabilidad),
> 2. $`(x,y(x))\in G\quad\forall x\in(a,b)`$,
> 3. $`y'(x)\equiv f(x,y)\quad\forall x\in(a,b)`$.
>
> ([L1, diap. 8](../Fuentes/Texto/Lec01-es.md#s8))
>
> *Bloque de: [Solución de una EDO en un intervalo](<../Conceptos/Solución de una EDO en un intervalo.md#def>)*

> **Definición 1.1.3**
>
> Si $`y(x)`$ es solución de la ecuación (1.1.1) en un intervalo $`(a,b)`$, la gráfica $`(x,y(x))`$ de esta solución se llama **curva integral** de la ecuación (1.1.1). ([L1, diap. 9](../Fuentes/Texto/Lec01-es.md#s9))
>
> *Bloque de: [Curva integral](<../Conceptos/Curva integral.md#def>)*

> **Definición 1.1.4**
>
> Sea $`\dfrac{dy}{dx}=f(x,y)`$ en un dominio $`G`$. Fijemos un punto $`(x_0,y_0)\in G`$.
>
> Una función $`y(x)`$ se llama **solución del problema de Cauchy con datos iniciales $`(x_0,y_0)`$** si
> 1. $`y(x)`$ es solución de la ecuación (1.1.1) en $`(a,b)\ni x_0`$;
> 2. $`y(x_0)=y_0`$.
>
> ([L1, diap. 10](../Fuentes/Texto/Lec01-es.md#s10))
>
> *Bloque de: [Problema de Cauchy](<../Conceptos/Problema de Cauchy.md#def>)*

### Ejemplo

> **Ejemplo (manuscrito, en la diapositiva «Curva integral»)**
>
> $`y'=2`$, $`f(x,y)=2`$, $`y=y(x)`$ $`\Rightarrow`$ $`y=2x+c`$, $`c\in\mathbb{R}`$.
>
> $`y(0)=4`$ — añadamos la condición $`\Rightarrow`$ $`\boxed{c=4}`$ $`\Rightarrow`$ $`y=2x+4`$. ([L1, diap. 9](../Fuentes/Texto/Lec01-es.md#s9))
>
> *Bloque de: [Ejemplo — problema de Cauchy para y′ = 2](<../Ejemplos/Ejemplo — problema de Cauchy para y′ = 2.md#example>)*

## Esquema de la respuesta (qué decir, por orden)

1. El dominio $`G`$ (un conjunto abierto y conexo), $`f:G\to\mathbb{R}`$, la ecuación (1.1.1).
2. Las tres condiciones de solución en $`(a,b)`$: derivabilidad, $`(x,y(x))\in G`$, la identidad $`y'\equiv f`$.
3. Una curva integral es la gráfica de una solución.
4. Problema de Cauchy: una solución en un intervalo que contiene $`x_0`$, y $`y(x_0)=y_0`$.
5. Ejemplo $`y'=2`$: $`y=2x+c`$; la condición $`y(0)=4`$ da $`c=4`$.

## Qué más pueden preguntar

- Observación: dar una EDO es dar $`G`$ y $`f`$ ([L1, diap. 7](../Fuentes/Texto/Lec01-es.md#s7)).
- EDO de orden $`n`$: $`F(x,y,y',\dots,y^{(n)})=0`$ ([L1, diap. 6](../Fuentes/Texto/Lec01-es.md#s6)).
- ¿Existe solución del problema de Cauchy? Teorema de Peano para $`f\in C(G)`$ ([L1, diap. 11](../Fuentes/Texto/Lec01-es.md#s11)).

## Errores típicos

- Olvidar la condición $`(x,y(x))\in G`$ en la definición de solución ([L1, diap. 8](../Fuentes/Texto/Lec01-es.md#s8)).
- En el problema de Cauchy el intervalo de la solución debe contener $`x_0`$ ([L1, diap. 10](../Fuentes/Texto/Lec01-es.md#s10)).

## Preguntas relacionadas

- [Q02 Teoremas de existencia y unicidad, soluciones singulares, generales y particulares](<Q02 Teoremas de existencia y unicidad, soluciones singulares, generales y particulares.md>) — Teoremas de existencia y unicidad (enunciados). Soluciones singulares, generales y particulares.
- [Q03 Campo de direcciones](<Q03 Campo de direcciones.md>) — Campo de direcciones.
- [Q05 Ecuación en forma simétrica, problema de Cauchy, punto singular](<Q05 Ecuación en forma simétrica, problema de Cauchy, punto singular.md>) — ED de primer orden en forma simétrica. Solución del problema de Cauchy. Punto singular.

## Tarjetas

#flashcards/ode

- **¿Qué se llama solución de la ecuación $`y'=f(x,y)`$ en $`(a,b)`$?** — Una función $`y(x)`$: $`\exists y'`$ en $`(a,b)`$, $`(x,y(x))\in G`$, $`y'(x)\equiv f(x,y)`$ en $`(a,b)`$ ([L1, diap. 8](../Fuentes/Texto/Lec01-es.md#s8))
- **¿Qué es una curva integral?** — La gráfica de una solución $`(x,y(x))`$ de la ecuación (1.1.1) en $`(a,b)`$ ([L1, diap. 9](../Fuentes/Texto/Lec01-es.md#s9))
- **¿Qué es una solución del problema de Cauchy con datos iniciales $`(x_0,y_0)`$?** — Una solución en $`(a,b)\ni x_0`$ para la que $`y(x_0)=y_0`$ ([L1, diap. 10](../Fuentes/Texto/Lec01-es.md#s10))

## Fuentes

- [L1, diap. 6](../Fuentes/Texto/Lec01-es.md#s6) · [transcripción Lec01, diapositiva 6](../Fuentes/Texto/Lec01-es.md#s6)
- [L1, diap. 7](../Fuentes/Texto/Lec01-es.md#s7) · [transcripción Lec01, diapositiva 7](../Fuentes/Texto/Lec01-es.md#s7)
- [L1, diap. 8](../Fuentes/Texto/Lec01-es.md#s8) · [transcripción Lec01, diapositiva 8](../Fuentes/Texto/Lec01-es.md#s8)
- [L1, diap. 9](../Fuentes/Texto/Lec01-es.md#s9) · [transcripción Lec01, diapositiva 9](../Fuentes/Texto/Lec01-es.md#s9)
- [L1, diap. 10](../Fuentes/Texto/Lec01-es.md#s10) · [transcripción Lec01, diapositiva 10](../Fuentes/Texto/Lec01-es.md#s10)
- [L1, diap. 11](../Fuentes/Texto/Lec01-es.md#s11) · [transcripción Lec01, diapositiva 11](../Fuentes/Texto/Lec01-es.md#s11)

Notas: [EDO de primer orden resuelta respecto a la derivada](<../Conceptos/EDO de primer orden resuelta respecto a la derivada.md>), [Solución de una EDO en un intervalo](<../Conceptos/Solución de una EDO en un intervalo.md>), [Curva integral](<../Conceptos/Curva integral.md>), [Problema de Cauchy](<../Conceptos/Problema de Cauchy.md>), [Ejemplo — problema de Cauchy para y′ = 2](<../Ejemplos/Ejemplo — problema de Cauchy para y′ = 2.md>)
