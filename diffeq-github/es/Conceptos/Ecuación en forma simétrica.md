---
id: symmetric-form
type: definition
status: verified
tags:
- ode/symmetric-form
---
# Ecuación en forma simétrica

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Ecuación en forma simétrica.md`](<../../../diffeq/es/Conceptos/Ecuación en forma simétrica.md>). Edite la fuente, no este archivo.

<a id="def"></a>

> **Definición 1.2.1**
>
> Sea dado un dominio $`G\subset\mathbb{R}^2`$. Consideremos $`m,n:G\to\mathbb{R}`$. La ecuación
> ```math
> m(x,y)dx+n(x,y)dy=0 \qquad (1.2.1)
> ```
> se llama **ED en forma simétrica**. ([L2, diap. 6](../Fuentes/Texto/Lec02-es.md#s6))

Relación manuscrita con la ecuación resuelta respecto a la derivada: $`y'=f(x,y)=\dfrac{dy}{dx}`$, $`dy-f(x,y)dx=0`$. ([L2, diap. 6](../Fuentes/Texto/Lec02-es.md#s6))

> [!TIP]
> **Dos ecuaciones en lugar de una (pizarra)**
>
> ```math
> m(x,y)dx+n(x,y)dy=0\quad\Updownarrow\quad
> \begin{cases}\dfrac{dy}{dx}=-\dfrac{m(x,y)}{n(x,y)} & (1.2.1.a)\\[2mm] \dfrac{dx}{dy}=-\dfrac{n(x,y)}{m(x,y)} & (1.2.1.b)\end{cases}
> ```
> - $`(1.2.1.a)\iff y=y(x)`$ en $`(a,b)`$, $`\exists\,y'=\dfrac{dy}{dx}`$ en $`(a,b)`$, $`(x,y(x))\in G`$; $`y'=-\dfrac{m(x,y)}{n(x,y)}`$.
> - $`(1.2.1.b)`$: $`x=x(y)`$ en $`(\alpha,\beta)`$, $`\exists\,x'=\dfrac{dx}{dy}`$ en $`(\alpha,\beta)`$, $`(x(y),y)\in G`$; $`x'=-\dfrac{n(x,y)}{m(x,y)}`$.
>
> ([L2, diap. 7](../Fuentes/Texto/Lec02-es.md#s7))

> [!WARNING]
> **⟦S-L02P07⟧ Numeración**
>
> En la pizarra estas ecuaciones llevan la etiqueta $`(1.2.1.a)/(1.2.1.b)`$ y en las diapositivas impresas $`(1.2.2)/(1.2.3)`$ ([L2, diap. 8](../Fuentes/Texto/Lec02-es.md#s8)). En adelante las notas usan la numeración impresa (1.2.2)/(1.2.3).
