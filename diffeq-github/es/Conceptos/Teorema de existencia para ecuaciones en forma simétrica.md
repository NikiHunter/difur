---
id: symmetric-form-existence
type: theorem
status: verified
tags:
- ode/symmetric-form
---
# Teorema de existencia para ecuaciones en forma simétrica

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Teorema de existencia para ecuaciones en forma simétrica.md`](<../../../diffeq/es/Conceptos/Teorema de existencia para ecuaciones en forma simétrica.md>). Edite la fuente, no este archivo.

<a id="thm"></a>

> **Teorema 1.2.1**
>
> Sea el punto $`(x_0,y_0)\in G`$ un punto no singular de la ecuación (1.2.1) y sea $`m,n\in C(G)`$.
> ```math
> \Downarrow
> ```
> Existe una solución del problema de Cauchy con datos iniciales $`(x_0,y_0)`$. ([L2, diap. 10](../Fuentes/Texto/Lec02-es.md#s10))

<a id="proof"></a>

<details>
<summary><b>Demostración (pizarra)</b></summary>

Supongamos (para fijar ideas) que $`n(x_0,y_0)\neq0`$.

$`n\in C(G)`$, $`n(x_0,y_0)\neq0`$ $`\Rightarrow`$ por el teorema de conservación del signo de una función continua podemos afirmar que $`\exists\,U(x_0,y_0)\subset G`$: $`n(x,y)\neq0`$ $`\forall(x,y)\in U(x_0,y_0)`$.

Además, $`y'=\dfrac{dy}{dx}=-\dfrac{m(x,y)}{n(x,y)}=:f(x,y)`$; $`f(x,y)`$ está definida en $`U(x_0,y_0)`$ y es continua en $`U(x_0,y_0)`$, pues $`m,n\in C(G)`$ y $`n\neq0`$.

$`\Rightarrow`$ por el [teorema de Peano](<Teorema de Peano.md>) $`\Rightarrow`$ $`\exists`$ una solución $`y=y(x)`$ en algún intervalo $`(a,b)\ni x_0`$: $`y(x_0)=y_0`$. ∎ ([L2, diap. 11](../Fuentes/Texto/Lec02-es.md#s11))

</details>

![Lec02_с11_окрестность.png](../../../diffeq/Источники/Рисунки/Lec02_с11_окрестность.png)
