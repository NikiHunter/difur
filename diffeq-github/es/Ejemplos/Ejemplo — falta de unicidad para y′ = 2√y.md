---
id: example-nonuniqueness-sqrt
type: example
status: needs-check
tags:
- ode/first-order
---
# Ejemplo — falta de unicidad para y′ = 2√y

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Ejemplos/Ejemplo — falta de unicidad para y′ = 2√y.md`](<../../../diffeq/es/Ejemplos/Ejemplo — falta de unicidad para y′ = 2√y.md>). Edite la fuente, no este archivo.

<a id="example"></a>

> **Ejemplo (pizarra)**
>
> $`f(x,y)=2\sqrt{y}`$, $`y'=2\sqrt{y}`$, $`f\in C(\mathbb{R}^2_x\times\mathbb{R}^2_{\ge0,y})`$ ⟦A-L01P13⟧.
> ```math
> y_1(x)=0,\ x\in\mathbb{R};\qquad y_2(x)=(x-c)^2,\ x\in(c,+\infty);\qquad
> y_3(x)=\begin{cases}0,&x\le0,\\ x^2,&x>0.\end{cases}
> ```
> $`(x^0,y^0)=(0,0)`$ **no es un punto de unicidad**.
>
> $`f(x,y)=2\sqrt{y}\ \Rightarrow\ \dfrac{\partial f}{\partial y}=\dfrac{1}{\sqrt{y}}`$ es discontinua en $`y=0`$. ([L1, diap. 13](../Fuentes/Texto/Lec01-es.md#s13))

En la figura de la pizarra: $`y_1`$ es el eje $`Ox`$, $`y_2`$ es una parábola que sale del punto $`c`$, $`y_3`$ es cero a la izquierda de cero y una parábola a la derecha; las curvas $`y_1`$ y $`y_3`$ pasan ambas por $`(0,0)`$. ([L1, diap. 13](../Fuentes/Texto/Lec01-es.md#s13))

> [!WARNING]
> **⟦A-L01P13⟧ Los exponentes de $`\mathbb{R}`$ en la condición de continuidad de $`f`$ están escritos a mano y son ilegibles; se transcriben como en la parte 1. ([L1, diap. 13](../Fuentes/Texto/Lec01-es.md#s13))**
>
