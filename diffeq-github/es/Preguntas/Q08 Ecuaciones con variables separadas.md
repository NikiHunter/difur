---
id: Q08
type: exam-question
number: 8
original: Уравнения с разделенными переменными.
status: draft
confidence: high
time_to_answer: 5 min
tags:
- exam
- ode/first-order-methods
---
# Q08. Ecuaciones con variables separadas.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q08 Ecuaciones con variables separadas.md`](<../../../diffeq/es/Preguntas/Q08 Ecuaciones con variables separadas.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> La ecuación $`m(x)dx+n(y)dy=0`$, $`m\in C(a,b)`$, $`n\in C(\alpha,\beta)`$, $`G=(a,b)\times(\alpha,\beta)`$, $`m^2(x_0)+n^2(y_0)\neq0`$ ([L3, diap. 5](../Fuentes/Texto/Lec03-es.md#s5)). Por el teorema 1.3.1, $`U(x,y)=\int_{x_0}^xm(s)ds+\int_{y_0}^yn(t)dt`$ es una integral suave y $`U=C`$ es la integral general ([L3, diap. 6](../Fuentes/Texto/Lec03-es.md#s6)).

## Respuesta detallada

### Definiciones

> **Ecuación con variables separadas (según la diapositiva)**
>
> ```math
> G=(a,b)\times(\alpha,\beta)\subset\mathbb{R}^2,\qquad m\in C(a,b),\qquad n\in C(\alpha,\beta),
> ```
> ```math
> (x_0,y_0)\in G,\qquad m^2(x_0)+n^2(y_0)\neq0,
> ```
> ```math
> \boxed{m(x)dx+n(y)dy=0}
> ```
> ([L3, diap. 5](../Fuentes/Texto/Lec03-es.md#s5))
>
> *Bloque de: [Ecuación con variables separadas](<../Conceptos/Ecuación con variables separadas.md#def>)*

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

### Demostración

<details>
<summary><b>Demostración (pizarra)</b></summary>

$`U(x,y)=\displaystyle\int_{x_0}^{x}m(s)ds+\int_{y_0}^{y}n(t)dt\in C^1(G)`$, pues $`m,n\in C(G)`$.

Recordatorio: $`\int f(t)dt=F(t)+C`$ y $`F'(t)=f(t)`$; $`\displaystyle\int_a^x f(t)dt=F(x)-F(a)`$ $`\Rightarrow`$ $`\dfrac{d}{dx}(F(x)-F(a))=F'(x)=f(x)`$.
```math
\Rightarrow\ \begin{cases}\dfrac{\partial u}{\partial x}=m(x)\\[2mm] \dfrac{\partial u}{\partial y}=n(y)\end{cases}
\Rightarrow\ \begin{vmatrix}\dfrac{\partial u}{\partial x}&\dfrac{\partial u}{\partial y}\\ m&n\end{vmatrix}=\begin{vmatrix}m&n\\ m&n\end{vmatrix}\equiv0;
```
```math
\left|\frac{\partial u}{\partial x}\right|+\left|\frac{\partial u}{\partial y}\right|=|m(x)|+|n(y)|\neq0,\ \text{pues}\ m^2+n^2\neq0\ \text{por hipótesis}. \ ∎
```
([L3, diap. 6](../Fuentes/Texto/Lec03-es.md#s6))

*Bloque de: [Teorema de la integral de una ecuación con variables separadas](<../Conceptos/Teorema de la integral de una ecuación con variables separadas.md#proof>)*

</details>

### Método

> [!TIP]
> **Integral general (observación en la pizarra)**
>
> ```math
> \int_{x_0}^{x}m(s)ds+\int_{y_0}^{y}n(t)dt=C
> ```
> — la integral general; «la forma estándar de la integral general para ecuaciones de variables separables» ⟦A-L03P06⟧. ([L3, diap. 6](../Fuentes/Texto/Lec03-es.md#s6))
>
> *Bloque de: [Ecuación con variables separadas](<../Conceptos/Ecuación con variables separadas.md#algo>)*

## Esquema de la respuesta (qué decir, por orden)

1. Las condiciones sobre $`G`$, $`m`$, $`n`$ y el punto $`(x_0,y_0)`$.
2. La fórmula $`U(x,y)`$.
3. Comprobación: $`U\in C^1`$, el determinante $`\begin{vmatrix}m&n\\ m&n\end{vmatrix}=0`$, $`|m|+|n|\neq0`$.
4. La integral general $`U=C`$.

## Qué más pueden preguntar

- Definiciones de integral e integral suave — Q7 ([L2, diap. 19](../Fuentes/Texto/Lec02-es.md#s19)).
- Reducción de una ecuación de variables separables a esta forma — Q9 ([L3, diap. 7](../Fuentes/Texto/Lec03-es.md#s7)).

## Errores típicos

- La suavidad de la integral se deduce de $`|m(x)|+|n(y)|\neq0`$, es decir, de la condición $`m^2+n^2\neq0`$ ([L3, diap. 6](../Fuentes/Texto/Lec03-es.md#s6)).
- El rótulo «…para ecuaciones de variables separables» de la pizarra ⟦A-L03P06⟧ se refiere a la misma fórmula ([L3, diap. 6](../Fuentes/Texto/Lec03-es.md#s6)).

## Preguntas relacionadas

- [Q07 Integral e integral suave](<Q07 Integral e integral suave.md>) — Los conceptos de integral e integral suave para una ecuación en forma simétrica.
- [Q09 Ecuaciones de variables separables](<Q09 Ecuaciones de variables separables.md>) — Ecuaciones de variables separables.
- [Q10 Ecuaciones exactas](<Q10 Ecuaciones exactas.md>) — Ecuaciones exactas.

## Tarjetas

#flashcards/ode

- **¿Integral suave de la ecuación $`m(x)dx+n(y)dy=0`$ (teorema 1.3.1)?** — $`U(x,y)=\int_{x_0}^xm(s)ds+\int_{y_0}^yn(t)dt`$ ([L3, diap. 5](../Fuentes/Texto/Lec03-es.md#s5))

## Fuentes

- [L2, diap. 19](../Fuentes/Texto/Lec02-es.md#s19) · [transcripción Lec02, diapositiva 19](../Fuentes/Texto/Lec02-es.md#s19)
- [L3, diap. 5](../Fuentes/Texto/Lec03-es.md#s5) · [transcripción Lec03, diapositiva 5](../Fuentes/Texto/Lec03-es.md#s5)
- [L3, diap. 6](../Fuentes/Texto/Lec03-es.md#s6) · [transcripción Lec03, diapositiva 6](../Fuentes/Texto/Lec03-es.md#s6)
- [L3, diap. 7](../Fuentes/Texto/Lec03-es.md#s7) · [transcripción Lec03, diapositiva 7](../Fuentes/Texto/Lec03-es.md#s7)

Notas: [Ecuación con variables separadas](<../Conceptos/Ecuación con variables separadas.md>), [Teorema de la integral de una ecuación con variables separadas](<../Conceptos/Teorema de la integral de una ecuación con variables separadas.md>)
