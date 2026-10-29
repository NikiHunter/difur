---
id: linear-system-existence-uniqueness
type: theorem
status: verified
tags:
- ode/linear-systems
---
# Teorema de existencia y unicidad para sistemas lineales

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Teorema de existencia y unicidad para sistemas lineales.md`](<../../../diffeq/es/Conceptos/Teorema de existencia y unicidad para sistemas lineales.md>). Edite la fuente, no este archivo.

<a id="thm"></a>

> **Teorema 4.1.1**
>
> Sea $`\mathbb{P}(t),Q(t)\in C[a,b]`$. Entonces
> 1. $`\forall(t_0,x_0)\in(a,b)\times\mathbb{R}^n`$ existe una solución del problema de Cauchy.
> 2. $`G=(a,b)\times\mathbb{R}^n`$ es un dominio de unicidad.
> 3. Toda solución completa está definida en $`(a,b)`$.
>
> ([L15, diap. 7](../Fuentes/Texto/Lec15-es.md#s7))

<a id="cor"></a>

> **Corolario**
>
> Sean $`\varphi_1`$, $`\varphi_2`$ soluciones de un sistema lineal en $`(a,b)`$ y supongamos que existe $`t_0\in(a,b)`$ tal que $`\varphi_1(t_0)=\varphi_2(t_0)`$. Entonces $`\varphi_1\equiv\varphi_2`$ en $`(a,b)`$. ([L15, diap. 7](../Fuentes/Texto/Lec15-es.md#s7))

> [!IMPORTANT]
> **Las diapositivas no dan la demostración del teorema 4.1.1 ni de su corolario**
>
> Solo se dan los enunciados.

> [!NOTE]
> **Complemento fuera del material de las clases**
>
> Los puntos 1–2 suelen deducirse como en el [teorema 3.1.1](<Teorema de existencia y unicidad para EDL-n.md>): $`f(t,x)=\mathbb{P}(t)x+Q(t)`$ es continua y $`\frac{\partial f}{\partial x}=\mathbb{P}(t)`$ es continua; después se aplican el [teorema de Picard](<Teorema de Picard.md>) y el [teorema 2.5.2](<Teorema de existencia y unicidad.md>); el punto 3 requiere una estimación aparte del crecimiento de la solución (por ejemplo, mediante el [lema de Gronwall](<Lema de Gronwall.md>)).
> Estado: needs-check; esto no aparece en las diapositivas.
