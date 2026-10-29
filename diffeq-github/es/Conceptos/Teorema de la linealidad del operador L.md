---
id: operator-l-linearity
type: theorem
status: verified
tags:
- ode/linear-homogeneous
---
# Teorema de la linealidad del operador L

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Teorema de la linealidad del operador L.md`](<../../../diffeq/es/Conceptos/Teorema de la linealidad del operador L.md>). Edite la fuente, no este archivo.

<a id="thm"></a>

> **Teorema 3.2.1**
>
> $`L`$ es un operador lineal.
>
> Anotación manuscrita: $`x_1=x_1(t)\in C^n(a,b)`$, $`x_2=x_2(t)\in C^n(a,b)`$, $`\alpha\in\mathbb{R}`$:
> ```math
> \begin{cases}L(x_1+x_2)=L(x_1)+L(x_2)\\ L(\alpha x_1)=\alpha L(x_1)\end{cases}
> ```
> ([L12, diap. 5](../Fuentes/Texto/Lec12-es.md#s5))

<a id="cor"></a>

> **Corolario 3.2.1**
>
> El conjunto de soluciones de una EDLH-$`n`$ es un espacio lineal. ([L12, diap. 5](../Fuentes/Texto/Lec12-es.md#s5))

> [!TIP]
> **Observación (diapositiva)**
>
> Sean $`x_1,\dots,x_l`$ soluciones de la EDLH-$`n`$, $`c_1,\dots,c_l\in\mathbb{R}`$. Entonces $`c_1x_1+\dots+c_lx_l`$ también es solución de la EDLH-$`n`$. ([L12, diap. 5](../Fuentes/Texto/Lec12-es.md#s5))

> [!IMPORTANT]
> **Las diapositivas no dan la demostración del teorema 3.2.1**
>
> La anotación manuscrita solo explica qué significa «operador lineal».
