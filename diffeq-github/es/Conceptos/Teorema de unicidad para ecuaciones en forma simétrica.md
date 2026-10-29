---
id: symmetric-form-uniqueness
type: theorem
status: verified
tags:
- ode/symmetric-form
---
# Teorema de unicidad para ecuaciones en forma simétrica

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Teorema de unicidad para ecuaciones en forma simétrica.md`](<../../../diffeq/es/Conceptos/Teorema de unicidad para ecuaciones en forma simétrica.md>). Edite la fuente, no este archivo.

<a id="thm"></a>

> **Teorema 1.2.3**
>
> Sea $`m,n\in C^1(G)`$, sea $`(x_0,y_0)\in G`$ y sea
> ```math
> m(x_0,y_0)\cdot n(x_0,y_0)\neq0.
> ```
> Entonces $`(x_0,y_0)`$ es un punto de unicidad de la ecuación (1.2.1). ([L2, diap. 16](../Fuentes/Texto/Lec02-es.md#s16))

Anotación manuscrita en la diapositiva (las condiciones del teorema de unicidad 1.1.2): $`y'=f(x,y)`$ $`\Rightarrow`$ $`f\in C(G)`$, $`\dfrac{\partial f}{\partial y}\in C(G)`$; la figura muestra dos curvas tangentes en el punto $`(x_0,y_0)`$. ([L2, diap. 16](../Fuentes/Texto/Lec02-es.md#s16))

<a id="proof"></a>

<details>
<summary><b>Demostración (pizarra)</b></summary>

Primero nos ocupamos de la ecuación (1.2.2): $`y'=-\dfrac{m(x,y)}{n(x,y)}`$ $`\Rightarrow`$ $`-\dfrac{m(x,y)}{n(x,y)}\in C^1(G)`$ $`=:f(x,y)`$;
```math
\frac{\partial f}{\partial y}=-\frac{\partial}{\partial y}\left(\frac{m(x,y)}{n(x,y)}\right)=-\frac{m_y\cdot n-m\cdot n_y}{n^2}\in C(U(x_0,y_0)),
```
en la que $`m(x,y)\cdot n(x,y)\neq0`$.

$`\Rightarrow`$ por el teorema de unicidad para una ED de primer orden resuelta respecto a la derivada, $`\Rightarrow`$ $`(x^0,y^0)`$ es un punto de unicidad de (1.2.2).

El caso (1.2.3) se trata de manera análoga. ∎ ([L2, diap. 17](../Fuentes/Texto/Lec02-es.md#s17))

</details>

<a id="cor"></a>

> **Corolario**
>
> Sea $`m,n\in C^1(G)`$, sea $`(x_0,y_0)\in G`$ y sea $`m(x_0,y_0)\cdot n(x_0,y_0)\neq0`$.
>
> Entonces por el punto $`(x_0,y_0)`$ pasa una única curva integral. ([L2, diap. 18](../Fuentes/Texto/Lec02-es.md#s18))
