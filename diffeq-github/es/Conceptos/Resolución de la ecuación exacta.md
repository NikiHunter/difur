---
id: exact-equation-method
type: method
status: verified
tags:
- ode/first-order-methods
---
# Resolución de la ecuación exacta

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Resolución de la ecuación exacta.md`](<../../../diffeq/es/Conceptos/Resolución de la ecuación exacta.md>). Edite la fuente, no este archivo.

Se aplica a una [ecuación exacta](<Ecuación exacta.md>) (1.3.1) $`m\,dx+n\,dy=0`$ en $`G=(a,b)\times(\alpha,\beta)`$. ([L3, diap. 14](../Fuentes/Texto/Lec03-es.md#s14))

<a id="algo"></a>

> [!TIP]
> **Algoritmo**
>
> 1. Comprobar el criterio $`\dfrac{\partial m}{\partial y}=\dfrac{\partial n}{\partial x}`$ en $`G`$ ([teorema 1.3.3](<Criterio de ecuación exacta.md>), $`m,n\in C^1(G)`$). ([L3, diap. 10](../Fuentes/Texto/Lec03-es.md#s10))
> 2. La solución del problema de Cauchy con datos iniciales $`(x_0,y_0)\in G`$ para la ecuación (1.3.1) se halla con las fórmulas
> ```math
> u(x,y)=\int_{x_0}^{x}m(s,y)ds+\int_{y_0}^{y}n(x_0,t)dt
> ```
> o
> ```math
> u(x,y)=\int_{x_0}^{x}m(s,y_0)ds+\int_{y_0}^{y}n(x,t)dt,
> ```
> donde $`x_0\in(a,b)`$, $`y_0\in(\alpha,\beta)`$. ([L3, diap. 14](../Fuentes/Texto/Lec03-es.md#s14))

> [!NOTE]
> **Complemento fuera del material de las clases**
>
> Para obtener la solución del problema de Cauchy en forma explícita se escribe $`u(x,y)=u(x_0,y_0)`$ (para estas fórmulas $`u(x_0,y_0)=0`$) y, si es posible, se despeja $`y`$ — compárese con el [teorema 1.2.4](<Teorema de la integral suave.md>).
> Estado: needs-check; esto no aparece en las diapositivas.
