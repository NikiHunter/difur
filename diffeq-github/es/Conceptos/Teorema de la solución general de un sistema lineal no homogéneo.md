---
id: inhomogeneous-system-general-solution
type: theorem
status: verified
tags:
- ode/linear-systems
---
# Teorema de la solución general de un sistema lineal no homogéneo

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Teorema de la solución general de un sistema lineal no homogéneo.md`](<../../../diffeq/es/Conceptos/Teorema de la solución general de un sistema lineal no homogéneo.md>). Edite la fuente, no este archivo.

<a id="thm"></a>

> **Teorema 4.3.1**
>
> Sea $`\varphi(t)`$ una solución del sistema (4.3.1) y sea $`\Phi(t)`$ una matriz fundamental del sistema homogéneo (4.3.2).
>
> Entonces para toda solución $`x(t)`$ del sistema (4.3.1) *existe un único* vector $`c\in\mathbb{R}^n`$ tal que
> ```math
> x(t)=\Phi(t)c+\varphi(t).
> ```
> ([L15, diap. 24](../Fuentes/Texto/Lec15-es.md#s24))

<a id="proof"></a>

<details>
<summary><b>Demostración (pizarra)</b></summary>

Sea $`x(t)`$ una solución arbitraria del sistema lineal no homogéneo $`\dfrac{dx}{dt}=\mathbb{P}(t)x+Q(t)`$, y sea $`\varphi(t)`$ una solución particular del sistema lineal no homogéneo $`\dfrac{dx}{dt}=\mathbb{P}(t)x+Q(t)`$:
```math
\left.\begin{array}{l}\dfrac{dx}{dt}=\mathbb{P}(t)x+Q(t)\\[2mm] \dfrac{d\varphi}{dt}=\mathbb{P}(t)\varphi+Q(t)\end{array}\right\}\Rightarrow\ \frac{d(x-\varphi)}{dt}=\mathbb{P}(t)\cdot(x-\varphi)
\ \Rightarrow\ \exists!\,c\in\mathbb{R}^n:\ x-\varphi=\Phi(t)c.\ ∎
```
([L15, diap. 25](../Fuentes/Texto/Lec15-es.md#s25))

</details>

> [!TIP]
> **En qué se apoya el último paso**
>
> La última implicación aplica el [teorema 4.2.4](<Teorema de la solución general de un sistema lineal homogéneo.md>) a la solución $`x-\varphi`$ del sistema homogéneo (la pizarra no cita la referencia). ([L15, diap. 25](../Fuentes/Texto/Lec15-es.md#s25), [diap. 18](../Fuentes/Texto/Lec15-es.md#s18))
