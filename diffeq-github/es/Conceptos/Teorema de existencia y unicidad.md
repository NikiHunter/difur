---
id: existence-uniqueness-theorem
type: theorem
status: verified
tags:
- ode/uniqueness
---
# Teorema de existencia y unicidad

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Teorema de existencia y unicidad.md`](<../../../diffeq/es/Conceptos/Teorema de existencia y unicidad.md>). Edite la fuente, no este archivo.

<a id="thm"></a>

> **Teorema 2.5.2**
>
> Sea dado un sistema normal
> ```math
> \frac{dx}{dt}=f(t,x),\qquad G\subset\mathbb{R}^{n+1}_{t,x}
> ```
> tal que $`f\in C(G)`$ y $`\dfrac{\partial f}{\partial x}\in C(G)`$.
>
> Entonces para $`\forall(t_0,x_0)\in G`$ existe una solución del problema de Cauchy con datos iniciales $`(t_0,x_0)`$, y $`G`$ es un dominio de unicidad. ([L10, diap. 8](../Fuentes/Texto/Lec10-es.md#s8))

> [!IMPORTANT]
> **Las diapositivas no dan la demostración del teorema 2.5.2**
>
> Solo se da el enunciado.

> [!NOTE]
> **Complemento fuera del material de las clases**
>
> El teorema suele deducirse así: de $`\frac{\partial f}{\partial x}\in C(G)`$, por el [teorema 2.3.1](<Criterio de lipschitzianidad local.md>), se sigue $`f\in\mathrm{Lip}_{x,loc}(G)`$; después el [teorema de Picard](<Teorema de Picard.md>) da la existencia y el [teorema 2.5.1](<Teorema de unicidad.md>), la unicidad.
> Estado: needs-check; esto no aparece en las diapositivas.
