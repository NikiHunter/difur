---
id: inhomogeneous-general-solution
type: theorem
status: verified
tags:
- ode/linear-inhomogeneous
---
# Teorema de la solución general de una EDLNH-n

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Teorema de la solución general de una EDLNH-n.md`](<../../../diffeq/es/Conceptos/Teorema de la solución general de una EDLNH-n.md>). Edite la fuente, no este archivo.

<a id="thm"></a>

> **Teorema 3.4.1**
>
> Sea $`y_1,\dots,y_n`$ un SFS de la ecuación lineal homogénea (3.4.2), y sea $`\psi(t)`$ una solución particular de la ecuación (3.4.1).
>
> Entonces para toda solución $`x(t)`$ de la ecuación (3.4.1) existe un único conjunto de constantes $`c_1,\dots,c_n`$ tal que
> ```math
> x(t)=\psi(t)+c_1y_1(t)+\dots+c_ny_n(t).
> ```
> ([L14, diap. 5](../Fuentes/Texto/Lec14-es.md#s5))

<a id="proof"></a>

<details>
<summary><b>Demostración (pizarra)</b></summary>

$`\psi`$ es una solución particular, es decir,
```math
\psi^{(n)}+p_1\psi^{(n-1)}+\dots+p_n\psi=q\qquad(*)
```
Consideremos otra solución $`x=x(t)`$:
```math
x^{(n)}+p_1x^{(n-1)}+\dots+p_nx=q\qquad(**)
```
```math
(**)-(*)=(x-\psi)^{(n)}+p_1(x-\psi)^{(n-1)}+\dots+p_n(x-\psi)=0
```
$`\Rightarrow`$ $`(x-\psi)`$ es solución de la ecuación homogénea (3.4.2). Por el [[Teorema de la solución general de una EDLH-n|teorema sobre la solución general de una EDLH-$`n`$]] $`\Rightarrow`$ $`\exists`$ un único conjunto $`c_1,c_2,\dots,c_n`$:
```math
x-\psi\equiv c_1y_1+c_2y_2+\dots+c_ny_n.\ ∎
```
([L14, diap. 6](../Fuentes/Texto/Lec14-es.md#s6))

</details>
