---
id: Q09
type: exam-question
number: 9
original: Уравнения с разделяющимися переменными.
status: draft
confidence: high
time_to_answer: 5 min
tags:
- exam
- ode/first-order-methods
---
# Q09. Ecuaciones de variables separables.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q09 Ecuaciones de variables separables.md`](<../../../diffeq/es/Preguntas/Q09 Ecuaciones de variables separables.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> La ecuación $`m_1(x)n_1(y)dx+m_2(x)n_2(y)dy=0`$, $`m_1,m_2\in C(a,b)`$, $`n_1,n_2\in C(\alpha,\beta)`$, $`G=(a,b)\times(\alpha,\beta)`$ ([L3, diap. 7](../Fuentes/Texto/Lec03-es.md#s7)). Dividiendo entre $`m_2(x)n_1(y)`$, en $`G\setminus\{m_2(x)n_1(y)=0\}`$ obtenemos una ecuación con variables separadas $`\frac{m_1}{m_2}dx+\frac{n_2}{n_1}dy=0`$; al dividir pueden perderse soluciones, por eso se comprueban aparte $`m_2(x)\equiv0`$ y $`n_1(y)\equiv0`$ ([L3, diap. 7](../Fuentes/Texto/Lec03-es.md#s7)).

## Respuesta detallada

### Definiciones

> **Ecuación de variables separables (según la diapositiva)**
>
> ```math
> G=(a,b)\times(\alpha,\beta)\subset\mathbb{R}^2,\qquad m_1,m_2\in C(a,b),\qquad n_1,n_2\in C(\alpha,\beta),
> ```
> ```math
> \boxed{m_1(x)n_1(y)dx+m_2(x)n_2(y)dy=0}
> ```
> ([L3, diap. 7](../Fuentes/Texto/Lec03-es.md#s7))
>
> *Bloque de: [Ecuación de variables separables](<../Conceptos/Ecuación de variables separables.md#def>)*

### Teorema

> **Teorema 1.3.1**
>
> (Bajo las hipótesis: $`G=(a,b)\times(\alpha,\beta)`$, $`m\in C(a,b)`$, $`n\in C(\alpha,\beta)`$, $`(x_0,y_0)\in G`$, $`m^2(x_0)+n^2(y_0)\neq0`$, la ecuación $`m(x)dx+n(y)dy=0`$.)
>
> La expresión
> ```math
> U(x,y)=\int_{x_0}^{x}m(s)ds+\int_{y_0}^{y}n(t)dt
> ```
> es una integral suave. ([L3, diap. 5](../Fuentes/Texto/Lec03-es.md#s5))
>
> *Bloque de: [Teorema de la integral de una ecuación con variables separadas](<../Conceptos/Teorema de la integral de una ecuación con variables separadas.md#thm>)*

### Método

> [!TIP]
> **Algoritmo (según la diapositiva)**
>
> 1. Dividimos la ecuación entre $`m_2(x)n_1(y)`$ (anotación manuscrita «$`:\,m_2(x)n_1(y)`$»).
> 2. Consideremos la ecuación
> ```math
> \frac{m_1(x)}{m_2(x)}dx+\frac{n_2(y)}{n_1(y)}dy=0\quad\text{en el conjunto}\quad G\setminus\{(x,y):m_2(x)n_1(y)=0\}
> ```
> — es una ecuación con variables separadas; su integral general es $`\displaystyle\int_{x_0}^{x}m(s)ds+\int_{y_0}^{y}n(t)dt=C`$ (véase el [teorema 1.3.1](<../Conceptos/Teorema de la integral de una ecuación con variables separadas.md>)).
> 3. Al dividir entre $`m_2(x)n_1(y)`$ podríamos haber perdido soluciones. Por eso comprobamos por separado dos «candidatas» a solución:
> ```math
> m_2(x)\equiv0\quad\text{y}\quad n_1(y)\equiv0.
> ```
> ([L3, diap. 7](../Fuentes/Texto/Lec03-es.md#s7), integral general — [L3, diap. 6](../Fuentes/Texto/Lec03-es.md#s6))
>
> *Bloque de: [Separación de variables](<../Conceptos/Separación de variables.md#algo>)*

## Esquema de la respuesta (qué decir, por orden)

1. La forma de la ecuación y las condiciones sobre las funciones.
2. División entre $`m_2(x)n_1(y)`$ fuera del conjunto de ceros.
3. La ecuación con variables separadas obtenida y su integral general.
4. Comprobación de las soluciones perdidas $`m_2\equiv0`$, $`n_1\equiv0`$.

## Qué más pueden preguntar

- Por qué $`\int m+\int n`$ es una integral suave — Q8 ([L3, diap. 6](../Fuentes/Texto/Lec03-es.md#s6)).
- La relación con una ecuación en forma simétrica ([L2, diap. 6](../Fuentes/Texto/Lec02-es.md#s6)).

## Errores típicos

- Olvidar las «candidatas» $`m_2(x)\equiv0`$ y $`n_1(y)\equiv0`$ ([L3, diap. 7](../Fuentes/Texto/Lec03-es.md#s7)).
- Solo se puede dividir fuera del conjunto $`\{(x,y):m_2(x)n_1(y)=0\}`$ ([L3, diap. 7](../Fuentes/Texto/Lec03-es.md#s7)).

## Preguntas relacionadas

- [Q08 Ecuaciones con variables separadas](<Q08 Ecuaciones con variables separadas.md>) — Ecuaciones con variables separadas.
- [Q10 Ecuaciones exactas](<Q10 Ecuaciones exactas.md>) — Ecuaciones exactas.
- [Q12 Ecuación lineal de primer orden](<Q12 Ecuación lineal de primer orden.md>) — Ecuación lineal de primer orden.

## Tarjetas

#flashcards/ode

- **¿Qué hay que comprobar aparte tras dividir entre $`m_2(x)n_1(y)`$?** — Las candidatas a solución $`m_2(x)\equiv0`$ y $`n_1(y)\equiv0`$: pueden haberse perdido al dividir ([L3, diap. 7](../Fuentes/Texto/Lec03-es.md#s7))

## Fuentes

- [L2, diap. 6](../Fuentes/Texto/Lec02-es.md#s6) · [transcripción Lec02, diapositiva 6](../Fuentes/Texto/Lec02-es.md#s6)
- [L3, diap. 5](../Fuentes/Texto/Lec03-es.md#s5) · [transcripción Lec03, diapositiva 5](../Fuentes/Texto/Lec03-es.md#s5)
- [L3, diap. 6](../Fuentes/Texto/Lec03-es.md#s6) · [transcripción Lec03, diapositiva 6](../Fuentes/Texto/Lec03-es.md#s6)
- [L3, diap. 7](../Fuentes/Texto/Lec03-es.md#s7) · [transcripción Lec03, diapositiva 7](../Fuentes/Texto/Lec03-es.md#s7)

Notas: [Ecuación de variables separables](<../Conceptos/Ecuación de variables separables.md>), [Teorema de la integral de una ecuación con variables separadas](<../Conceptos/Teorema de la integral de una ecuación con variables separadas.md>), [Separación de variables](<../Conceptos/Separación de variables.md>)
