---
id: integrating-factor-method
type: method
status: verified
tags:
- ode/first-order-methods
---
# Método del factor integrante

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Método del factor integrante.md`](<../../../diffeq/es/Conceptos/Método del factor integrante.md>). Edite la fuente, no este archivo.

Se aplica a una [ecuación en forma simétrica](<Ecuación en forma simétrica.md>) (1.3.1) $`m\,dx+n\,dy=0`$, $`m,n\in C^1(G)`$: por definición, al multiplicar por un [factor integrante](<Factor integrante.md>) $`\mu`$ se obtiene una ecuación exacta. ([L3, diap. 15](../Fuentes/Texto/Lec03-es.md#s15))

<a id="algo"></a>

> [!TIP]
> **Algoritmo: en casos particulares el teorema 1.3.4 tiene una forma práctica (pizarra)**
>
> 1. $`w=x`$:
> ```math
> \frac{\dfrac{\partial n}{\partial x}-\dfrac{\partial m}{\partial y}}{m\dfrac{\partial w}{\partial y}-n\dfrac{\partial w}{\partial x}}=\frac{\dfrac{\partial n}{\partial x}-\dfrac{\partial m}{\partial y}}{-n}=f(x)\ \Rightarrow\ \mu=\mu(x)=e^{\int f(x)dx}.
> ```
> 2. $`w=y`$:
> ```math
> \frac{\dfrac{\partial n}{\partial x}-\dfrac{\partial m}{\partial y}}{m\dfrac{\partial w}{\partial y}-n\dfrac{\partial w}{\partial x}}=\frac{\dfrac{\partial n}{\partial x}-\dfrac{\partial m}{\partial y}}{m}=f(y)\ \Rightarrow\ \mu=\mu(y)=e^{\int f(y)dy}.
> ```
> ([L3, diap. 20](../Fuentes/Texto/Lec03-es.md#s20))

> [!NOTE]
> **Complemento fuera del material de las clases**
>
> Una vez hallado $`\mu`$, la ecuación $`\mu m\,dx+\mu n\,dy=0`$ se resuelve con las fórmulas [de la ecuación exacta](<Resolución de la ecuación exacta.md>).
> Estado: needs-check; esto no aparece en las diapositivas.
