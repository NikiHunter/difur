---
id: lipschitz-condition
type: definition
status: verified
tags:
- ode/lipschitz
---
# Condición de Lipschitz

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Condición de Lipschitz.md`](<../../../diffeq/es/Conceptos/Condición de Lipschitz.md>). Edite la fuente, no este archivo.

Consideremos $`f:G\subset\mathbb{R}^{m+1}_{t,x}\to\mathbb{R}^m`$. Sea $`H\subset G`$. ([L7, diap. 4](../Fuentes/Texto/Lec07-es.md#s4))

<a id="def"></a>

> **Definición 2.3.1**
>
> Diremos que una función $`f`$ satisface la **condición de Lipschitz respecto a la variable $`x`$ en $`H`$**
> ```math
> f\in\mathrm{Lip}_x(H),
> ```
> si $`\exists L>0`$ $`\forall(t,x^1),(t,x^2)\in H`$
> ```math
> |f(t,x^1)-f(t,x^2)|\leqslant L|x^1-x^2|.
> ```
> ([L7, diap. 4](../Fuentes/Texto/Lec07-es.md#s4))

En la figura de la diapositiva: el conjunto $`H`$ y dos puntos $`(t,x_1)`$, $`(t,x_2)`$ sobre una misma vertical $`t=\mathrm{const}`$ — se comparan los valores para el mismo $`t`$. ([L7, diap. 4](../Fuentes/Texto/Lec07-es.md#s4))
