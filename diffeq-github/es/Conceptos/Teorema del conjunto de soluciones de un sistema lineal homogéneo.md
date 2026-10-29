---
id: homogeneous-system-solution-space
type: theorem
status: verified
tags:
- ode/linear-systems
---
# Teorema del conjunto de soluciones de un sistema lineal homogéneo

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Teorema del conjunto de soluciones de un sistema lineal homogéneo.md`](<../../../diffeq/es/Conceptos/Teorema del conjunto de soluciones de un sistema lineal homogéneo.md>). Edite la fuente, no este archivo.

<a id="thm"></a>

> **Teorema 4.2.1**
>
> El conjunto de soluciones de un sistema lineal homogéneo es un espacio lineal. ([L15, diap. 8](../Fuentes/Texto/Lec15-es.md#s8))

<a id="proof"></a>

<details>
<summary><b>Demostración (pizarra)</b></summary>

**①** $`x(t)`$ es solución del sistema lineal homogéneo $`\dfrac{dx}{dt}=\mathbb{P}(t)x`$, $`x=(x_1,\dots,x_n)^T`$, $`\alpha\in\mathbb{R}^1`$:
```math
\frac{d(\alpha x)}{dt}=\alpha\frac{dx}{dt}=\alpha(\mathbb{P}(t)x)=\mathbb{P}(t)(\alpha x)\ \Rightarrow\ (\alpha x)\ \text{es solución.}
```
**②** $`x_1,x_2`$ son soluciones del sistema lineal homogéneo, es decir, $`\dfrac{dx_1}{dt}=\mathbb{P}(t)x_1`$, $`\dfrac{dx_2}{dt}=\mathbb{P}(t)x_2`$
```math
\Rightarrow\ \frac{d(x_1+x_2)}{dt}=\frac{dx_1}{dt}+\frac{dx_2}{dt}=\mathbb{P}(t)x_1+\mathbb{P}(t)x_2=\mathbb{P}(t)[x_1+x_2]\ \Rightarrow\ (x_1+x_2)\ \text{es solución.}\ ∎
```
([L15, diap. 9](../Fuentes/Texto/Lec15-es.md#s9))

</details>
