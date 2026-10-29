---
id: linear-first-order
type: definition
status: verified
tags:
- ode/first-order-methods
---
# Ecuación lineal de primer orden

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Ecuación lineal de primer orden.md`](<../../../diffeq/es/Conceptos/Ecuación lineal de primer orden.md>). Edite la fuente, no este archivo.

<a id="def"></a>

> **Ecuación lineal (según la diapositiva)**
>
> ```math
> G=(a,b)\times\mathbb{R},\qquad p,q\in C(a,b),\qquad \boxed{y'=p(x)y+q(x)}
> ```
> (en la figura $`G`$ es la franja vertical $`a<x<b`$). ([L4, diap. 4](../Fuentes/Texto/Lec04-es.md#s4))

<a id="thm"></a>

> **Fórmulas de la solución (según la diapositiva)**
>
> La solución general de la ecuación lineal viene dada por la fórmula
> ```math
> y=e^{\int p(x)dx}\Bigl(C+\int e^{-\int p(x)dx}q(x)dx\Bigr).
> ```
> La solución del problema de Cauchy con datos iniciales $`(x_0,y_0)`$ para la ecuación lineal viene dada por la fórmula
> ```math
> y=e^{\int_{x_0}^{x}p(t)dt}\Bigl(y_0+\int_{x_0}^{x}e^{-\int_{x_0}^{s}p(t)dt}q(s)ds\Bigr).
> ```
> ([L4, diap. 4](../Fuentes/Texto/Lec04-es.md#s4))

Véase la deducción de la fórmula de la solución general: [Resolución de la ecuación lineal de primer orden](<Resolución de la ecuación lineal de primer orden.md>).

> [!IMPORTANT]
> **La fórmula del problema de Cauchy no se deduce en las diapositivas**
>
> En las pizarras solo se deduce la fórmula de la solución general; la fórmula del problema de Cauchy se da sin deducción.
