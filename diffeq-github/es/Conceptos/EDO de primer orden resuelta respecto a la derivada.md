---
id: ode-first-order-explicit
type: definition
status: verified
tags:
- ode/first-order
---
# EDO de primer orden resuelta respecto a la derivada

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/EDO de primer orden resuelta respecto a la derivada.md`](<../../../diffeq/es/Conceptos/EDO de primer orden resuelta respecto a la derivada.md>). Edite la fuente, no este archivo.

<a id="def"></a>

> **Definición 1.1.1**
>
> Sea $`G\subset\mathbb{R}^2`$ un dominio (anotación manuscrita en la diapositiva: «un conjunto abierto y conexo»). Consideremos $`f:G\to\mathbb{R}`$.
>
> Llamaremos **ecuación diferencial ordinaria (EDO) de primer orden resuelta respecto a la derivada** a una expresión de la forma
> ```math
> \frac{dy}{dx}=f(x,y). \qquad (1.1.1)
> ```
> ([L1, diap. 7](../Fuentes/Texto/Lec01-es.md#s7))

> [!TIP]
> **Observación de la diapositiva**
>
> Dar una EDO equivale, de hecho, a dar $`G`$ y $`f`$. ([L1, diap. 7](../Fuentes/Texto/Lec01-es.md#s7))

La ecuación $`y'=f(x,y)=\dfrac{dy}{dx}`$ puede reescribirse como $`dy-f(x,y)dx=0`$ — un caso particular de una [ecuación en forma simétrica](<Ecuación en forma simétrica.md>) (anotación manuscrita). ([L2, diap. 6](../Fuentes/Texto/Lec02-es.md#s6))
