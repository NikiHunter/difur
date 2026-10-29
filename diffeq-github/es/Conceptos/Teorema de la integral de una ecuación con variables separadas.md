---
id: separated-variables-integral-theorem
type: theorem
status: verified
tags:
- ode/first-order-methods
---
# Teorema de la integral de una ecuación con variables separadas

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Teorema de la integral de una ecuación con variables separadas.md`](<../../../diffeq/es/Conceptos/Teorema de la integral de una ecuación con variables separadas.md>). Edite la fuente, no este archivo.

<a id="thm"></a>

> **Teorema 1.3.1**
>
> (Bajo las hipótesis: $`G=(a,b)\times(\alpha,\beta)`$, $`m\in C(a,b)`$, $`n\in C(\alpha,\beta)`$, $`(x_0,y_0)\in G`$, $`m^2(x_0)+n^2(y_0)\neq0`$, la ecuación $`m(x)dx+n(y)dy=0`$.)
>
> La expresión
> ```math
> U(x,y)=\int_{x_0}^{x}m(s)ds+\int_{y_0}^{y}n(t)dt
> ```
> es una integral suave. ([L3, diap. 5](../Fuentes/Texto/Lec03-es.md#s5))

<a id="proof"></a>

<details>
<summary><b>Demostración (pizarra)</b></summary>

$`U(x,y)=\displaystyle\int_{x_0}^{x}m(s)ds+\int_{y_0}^{y}n(t)dt\in C^1(G)`$, pues $`m,n\in C(G)`$.

Recordatorio: $`\int f(t)dt=F(t)+C`$ y $`F'(t)=f(t)`$; $`\displaystyle\int_a^x f(t)dt=F(x)-F(a)`$ $`\Rightarrow`$ $`\dfrac{d}{dx}(F(x)-F(a))=F'(x)=f(x)`$.
```math
\Rightarrow\ \begin{cases}\dfrac{\partial u}{\partial x}=m(x)\\[2mm] \dfrac{\partial u}{\partial y}=n(y)\end{cases}
\Rightarrow\ \begin{vmatrix}\dfrac{\partial u}{\partial x}&\dfrac{\partial u}{\partial y}\\ m&n\end{vmatrix}=\begin{vmatrix}m&n\\ m&n\end{vmatrix}\equiv0;
```
```math
\left|\frac{\partial u}{\partial x}\right|+\left|\frac{\partial u}{\partial y}\right|=|m(x)|+|n(y)|\neq0,\ \text{pues}\ m^2+n^2\neq0\ \text{por hipótesis}. \ ∎
```
([L3, diap. 6](../Fuentes/Texto/Lec03-es.md#s6))

</details>

Observación en la misma pizarra: $`\displaystyle\int_{x_0}^{x}m(s)ds+\int_{y_0}^{y}n(t)dt=C`$ es la integral general (véase [Ecuación con variables separadas](<Ecuación con variables separadas.md>)). ([L3, diap. 6](../Fuentes/Texto/Lec03-es.md#s6))
