---
id: example-lagrange-n2
type: example
status: verified
tags:
- ode/linear-inhomogeneous
---
# Ejemplo — método de Lagrange para n = 2

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Ejemplos/Ejemplo — método de Lagrange para n = 2.md`](<../../../diffeq/es/Ejemplos/Ejemplo — método de Lagrange para n = 2.md>). Edite la fuente, no este archivo.

<a id="example"></a>

> **Ejemplo (pizarra)**
>
> $`x''+p_1(t)x'+p_2(t)x=f(t)`$; $`x_1,x_2`$ es un SFS de la ecuación homogénea.
> ```math
> \begin{cases}x_1\alpha_1'+x_2\alpha_2'=0\\ x_1'\alpha_1'+x_2'\alpha_2'=f(t)\end{cases}
> \ \Rightarrow\ \alpha_1'(t)=-\frac{x_2f(t)}{W[x_1x_2]},\qquad\alpha_2'(t)=+\frac{x_1f(t)}{W[x_1x_2]}
> ```
> (el signo de $`\alpha_2'`$ y $`\alpha_2`$ está corregido — ⟦M-L14P09⟧)
> ```math
> \Rightarrow\ \alpha_1(t)=-\int\frac{x_2f(t)}{W[x_1,x_2]}dt+C_1,\qquad\alpha_2(t)=+\int\frac{x_1f(t)}{W[x_1,x_2]}dt+C_2.
> ```
> ([L14, diap. 9](../Fuentes/Texto/Lec14-es.md#s9))

> [!WARNING]
> **⟦M-L14P09⟧ Signo de $`\alpha_2'`$ (corrección aceptada, marcada)**
>
> En la pizarra: $`\alpha_2'(t)=-\dfrac{x_1f(t)}{W[x_1x_2]}`$ y $`\alpha_2(t)=-\displaystyle\int\frac{x_1f(t)}{W[x_1,x_2]}dt+C_2`$. Por la regla de Cramer con $`W[x_1,x_2]=x_1x_2'-x_2x_1'`$ (el wronskiano de la [definición 3.2.1](../Conceptos/Wronskiano.md) desarrollado) se obtiene $`\alpha_1'=-\dfrac{x_2f}{W}`$, $`\alpha_2'=+\dfrac{x_1f}{W}`$; arriba está escrito el signo corregido. ([L14, diap. 9](../Fuentes/Texto/Lec14-es.md#s9), [L12, diap. 7](../Fuentes/Texto/Lec12-es.md#s7))
