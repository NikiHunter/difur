---
id: homogeneous-general-solution
type: theorem
status: verified
tags:
- ode/linear-homogeneous
---
# Teorema de la solución general de una EDLH-n

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Teorema de la solución general de una EDLH-n.md`](<../../../diffeq/es/Conceptos/Teorema de la solución general de una EDLH-n.md>). Edite la fuente, no este archivo.

<a id="thm"></a>

> **Teorema 3.2.4**
>
> Sea $`\varphi_1,\dots,\varphi_n`$ un sistema fundamental de soluciones de la EDLH-$`n`$.
>
> Entonces para toda solución $`x(t)`$ de la EDLH-$`n`$ existe un *único* conjunto de constantes $`c_1,\dots,c_n`$ tal que
> ```math
> x(t)=c_1\varphi_1(t)+\dots+c_n\varphi_n(t).
> ```
> ([L13, diap. 4](../Fuentes/Texto/Lec13-es.md#s4))

<a id="cor"></a>

> **Corolario 3.2.3**
>
> Un SFS es una base del espacio lineal de soluciones de la EDLH-$`n`$.
>
> **Conclusión:** para hallar todas las soluciones de la EDLH-$`n`$ basta con hallar un SFS. ([L13, diap. 4](../Fuentes/Texto/Lec13-es.md#s4))

<a id="proof"></a>

<details>
<summary><b>Demostración (pizarras)</b></summary>

Consideremos $`x(t)`$, una solución arbitraria de la EDLH-$`n`$, y tomemos un punto arbitrario $`t_0\in(a,b)`$. Planteamos el sistema algebraico lineal con incógnitas $`c_1,\dots,c_n`$:
```math
\begin{cases}c_1\varphi_1(t_0)+\dots+c_n\varphi_n(t_0)=x(t_0)\\ c_1\varphi_1'(t_0)+\dots+c_n\varphi_n'(t_0)=x'(t_0)\\ \dots\dots\dots\\ c_1\varphi_1^{(n-1)}(t_0)+\dots+c_n\varphi_n^{(n-1)}(t_0)=x^{(n-1)}(t_0)\end{cases}
```
$`\Rightarrow`$ el determinante de la matriz de coeficientes de este sistema
```math
\begin{vmatrix}\varphi_1(t_0)&\dots&\varphi_n(t_0)\\ \varphi_1'(t_0)&\dots&\varphi_n'(t_0)\\ \dots&\dots&\dots\\ \varphi_1^{(n-1)}(t_0)&\dots&\varphi_n^{(n-1)}(t_0)\end{vmatrix}\neq0\ \Rightarrow
```
([L13, diap. 5](../Fuentes/Texto/Lec13-es.md#s5))

$`\Rightarrow`$ $`\exists`$ un único conjunto $`\tilde c_1,\dots,\tilde c_n`$, y $`\tilde x(t)=\tilde c_1\varphi_1(t)+\dots+\tilde c_n\varphi_n(t)`$ es solución de la EDLH-$`n`$ por ser combinación lineal de soluciones;
```math
\left.\begin{array}{l}\tilde x(t_0)=\tilde c_1\varphi_1(t_0)+\dots+\tilde c_n\varphi_n(t_0)=x(t_0)\\ \tilde x'(t_0)=x'(t_0)\\ \dots\dots\\ \tilde x^{(n-1)}(t_0)=x^{(n-1)}(t_0)\end{array}\right\}\Rightarrow\ \text{por el teorema de unicidad}\ \tilde x(t)\equiv x(t)
```
$`\Rightarrow`$ $`x(t)=\tilde c_1\varphi_1(t)+\dots+\tilde c_n\varphi_n(t)`$. Demostremos ahora que tal descomposición es única. ([L13, diap. 6](../Fuentes/Texto/Lec13-es.md#s6))

Supongamos que existen $`x(t)=c_1\varphi_1(t)+\dots+c_n\varphi_n(t)`$ y $`x(t)=\tilde c_1\varphi_1(t)+\dots+\tilde c_n\varphi_n(t)`$ $`\Rightarrow`$ $`0=(c_1-\tilde c_1)\varphi_1(t)+\dots+(c_n-\tilde c_n)\varphi_n(t)`$; $`\varphi_1,\dots,\varphi_n`$ son linealmente independientes $`\Rightarrow`$ $`c_1-\tilde c_1=0`$, …, $`c_n-\tilde c_n=0`$ $`\Rightarrow`$ la descomposición según $`(\varphi_1,\dots,\varphi_n)`$ es única. ∎ ([L13, diap. 7](../Fuentes/Texto/Lec13-es.md#s7))

</details>
