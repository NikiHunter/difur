---
id: uniqueness-point
type: definition
status: verified
tags:
- ode/first-order
- ode/uniqueness
---
# Punto de unicidad

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Punto de unicidad.md`](<../../../diffeq/es/Conceptos/Punto de unicidad.md>). Edite la fuente, no este archivo.

<a id="def"></a>

> **Definición 1.1.5**
>
> Un punto $`(x_0,y_0)`$ se llama **punto de unicidad** de la ecuación (1.1.1) si para cualesquiera dos soluciones $`y_1(x)`$ y $`y_2(x)`$ del problema de Cauchy con datos iniciales $`(x_0,y_0)`$ existe un intervalo $`(\alpha,\beta)\ni x_0`$ tal que
> ```math
> y_1(x)\equiv y_2(x)\quad\text{en}\quad(\alpha,\beta).
> ```
> ([L1, diap. 12](../Fuentes/Texto/Lec01-es.md#s12))

En la figura de la diapositiva: los intervalos $`(a_1,b_1)`$ y $`(a_2,b_2)`$ de las dos soluciones y el intervalo $`(\alpha,\beta)\ni x_0`$ dentro de su intersección. ([L1, diap. 12](../Fuentes/Texto/Lec01-es.md#s12))

Ejemplo: [Ejemplo — falta de unicidad para y′ = 2√y](<../Ejemplos/Ejemplo — falta de unicidad para y′ = 2√y.md>) — allí el punto $`(0,0)`$ no es un punto de unicidad. ([L1, diap. 13](../Fuentes/Texto/Lec01-es.md#s13))

<a id="def-system"></a>

> **Definición 2.5.1 (para un sistema normal)**
>
> Consideremos un sistema normal $`\dfrac{dx}{dt}=f(t,x)`$, $`G\subset\mathbb{R}^{n+1}_{t,x}`$. Un punto $`(t_0,x_0)`$ es un **punto de unicidad** si para cualesquiera $`\varphi_1(t)`$, $`\varphi_2(t)`$, soluciones del problema de Cauchy con datos iniciales $`(t_0,x_0)`$, existe un intervalo $`(\alpha,\beta)\ni t_0`$ tal que
> ```math
> \varphi_1(t)\equiv\varphi_2(t)\qquad\forall t\in(\alpha,\beta).
> ```
> ([L9, diap. 11](../Fuentes/Texto/Lec09-es.md#s11))

En la figura de la definición 2.5.1: dos soluciones en $`(a_1,b_1)`$ y $`(a_2,b_2)`$ que coinciden en $`(\alpha,\beta)\ni t_0`$. ([L9, diap. 11](../Fuentes/Texto/Lec09-es.md#s11))

Véase también [Dominio de unicidad](<Dominio de unicidad.md>).
