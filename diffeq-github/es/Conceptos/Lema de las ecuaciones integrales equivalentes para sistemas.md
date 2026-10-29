---
id: equivalent-integral-equations-systems
type: lemma
status: verified
tags:
- ode/picard
---
# Lema de las ecuaciones integrales equivalentes para sistemas

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Lema de las ecuaciones integrales equivalentes para sistemas.md`](<../../../diffeq/es/Conceptos/Lema de las ecuaciones integrales equivalentes para sistemas.md>). Edite la fuente, no este archivo.

<a id="thm"></a>

> **Lema 2.4.1 (de las ecuaciones integrales equivalentes)**
>
> $`\varphi(t)`$ es solución del problema de Cauchy para el sistema normal $`\dfrac{dx}{dt}=f(t,x)`$ con datos iniciales $`(t_0,x_0)`$
> ```math
> \Leftrightarrow
> ```
> $`\varphi(t)`$ es solución de la ecuación integral
> ```math
> \varphi(t)=x_0+\int_{t_0}^{t}f(s,\varphi(s))ds.
> ```
> Anotación manuscrita: $`f(t,x_1,\dots,x_n)=(f_1,\dots,f_n)^T`$, $`\int_{t_0}^tf\,ds=\bigl(\int_{t_0}^tf_1ds,\dots,\int_{t_0}^tf_nds\bigr)^T`$. ([L8, diap. 5](../Fuentes/Texto/Lec08-es.md#s5))

> [!IMPORTANT]
> **La demostración del lema 2.4.1 no se da en las diapositivas**
>
> Para una ecuación escalar el mismo enunciado se demuestra en el [lema 1.4.1](<Lema de la ecuación integral equivalente.md>); para sistemas las diapositivas no dan una demostración aparte.
