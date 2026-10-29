---
id: picard-iterations
type: definition
status: verified
tags:
- ode/picard
---
# Iteraciones de Picard

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Iteraciones de Picard.md`](<../../../diffeq/es/Conceptos/Iteraciones de Picard.md>). Edite la fuente, no este archivo.

<a id="def"></a>

> **Aproximaciones de Picard (pizarra)**
>
> Construimos la sucesión de aproximaciones de Picard $`\varphi_0(t),\varphi_1(t),\varphi_2(t),\dots,\varphi_m(t),\dots`$:
> ```math
> \varphi_0(t)\equiv x_0,\qquad\varphi_{m+1}(t):=x_0+\int_{t_0}^{t}f(s,\varphi_m(s))ds\qquad\forall m\ge0,\quad\forall t\in[t_0,t_0+h]
> ```
> $`\Rightarrow`$ $`\exists\{\varphi_m(t)\}`$, $`m\ge0`$. ([L8, diap. 7](../Fuentes/Texto/Lec08-es.md#s7))

Aquí $`R=\{(t,x):|t-t_0|\le a,\ |x-x_0|\le b\}\subset G`$, $`M\ge\max_R|f|`$, $`h=\min\{a,\frac bM\}`$ proceden del comienzo de la demostración del [teorema de Picard](<Teorema de Picard.md>). ([L8, diap. 6](../Fuentes/Texto/Lec08-es.md#s6))
