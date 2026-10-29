---
id: homogeneous-system-general-solution
type: theorem
status: verified
tags:
- ode/linear-systems
---
# Teorema de la solución general de un sistema lineal homogéneo

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Teorema de la solución general de un sistema lineal homogéneo.md`](<../../../diffeq/es/Conceptos/Teorema de la solución general de un sistema lineal homogéneo.md>). Edite la fuente, no este archivo.

<a id="thm"></a>

> **Teorema 4.2.4**
>
> Sea $`\Phi(t)`$ una matriz fundamental. Para toda solución $`x(t)`$ del sistema lineal homogéneo $`\exists`$ un único vector $`c\in\mathbb{R}^n`$ tal que
> ```math
> x(t)=\Phi(t)\cdot c.
> ```
> ([L15, diap. 18](../Fuentes/Texto/Lec15-es.md#s18))

<a id="proof"></a>

<details>
<summary><b>Demostración (pizarra)</b></summary>

Sea $`x(t)`$ una solución del sistema lineal homogéneo y sea $`t_0\in(a,b)`$. Consideremos el sistema algebraico lineal $`\Phi(t_0)\cdot C=x(t_0)`$. $`\det\Phi(t_0)=W(t_0)\neq0`$ $`\Rightarrow`$ $`\exists!`$ una solución $`C^*\in\mathbb{R}^n`$: $`\Phi(t_0)\cdot C^*=x(t_0)`$. Consideremos $`\varphi(t)=\Phi(t)\cdot C^*`$:
```math
\left.\begin{array}{l}\varphi(t_0)=\Phi(t_0)\cdot C^*=x(t_0)\\ \varphi(t)\ \text{es solución del sistema lineal homogéneo}\end{array}\right\}\Rightarrow\ \text{por la unicidad}\ \varphi(t)\equiv x(t)\ \forall t.\ ∎
```
([L15, diap. 19](../Fuentes/Texto/Lec15-es.md#s19))

</details>
