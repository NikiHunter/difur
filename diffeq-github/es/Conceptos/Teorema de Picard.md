---
id: picard-theorem
type: theorem
status: verified
tags:
- ode/picard
---
# Teorema de Picard

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Teorema de Picard.md`](<../../../diffeq/es/Conceptos/Teorema de Picard.md>). Edite la fuente, no este archivo.

```math
\frac{dx}{dt}=f(t,x),\qquad f:G\subset\mathbb{R}^{n+1}_{t,x}\to\mathbb{R}^n
```
([L8, diap. 4](../Fuentes/Texto/Lec08-es.md#s4))

<a id="thm"></a>

> **Teorema 2.4.1 (de Picard)**
>
> Sean $`f\in C(G)`$, $`f\in\mathrm{Lip}_{x,\mathrm{loc}}(G)`$.
>
> Entonces para $`\forall(t_0,x_0)\in G`$ existe una solución del problema de Cauchy para el sistema normal $`\dfrac{dx}{dt}=f(t,x)`$ con datos iniciales $`(t_0,x_0)`$. ([L8, diap. 4](../Fuentes/Texto/Lec08-es.md#s4), [L9, diap. 4](../Fuentes/Texto/Lec09-es.md#s4))

<a id="proof-start"></a>

<details>
<summary><b>Comienzo de la demostración (pizarras)</b></summary>

Por el [lema 2.4.1](<Lema de las ecuaciones integrales equivalentes para sistemas.md>) el problema de Cauchy equivale a la ecuación integral $`\varphi(t)=x_0+\int_{t_0}^tf(s,\varphi(s))ds`$. ([L8, diap. 5](../Fuentes/Texto/Lec08-es.md#s5))

$`G`$ es un conjunto abierto $`\Rightarrow`$ $`\exists\,a,b>0`$: $`R=\{(t,x):|t-t_0|\le a,\ |x-x_0|\le b\}\subset G`$. Por construcción $`R`$ es cerrado y acotado $`\Rightarrow`$ $`R`$ es compacto. $`f\in C(G)`$ (por hipótesis) $`\Rightarrow`$ $`\exists M>0`$: $`\max\limits_{(t,x)\in R}|f(t,x)|\le M`$
```math
\Downarrow\qquad\exists h:=\min\Bigl\{a,\frac bM\Bigr\}\ \Rightarrow\ [t_0-h,t_0+h]\ \text{es un intervalo de Peano.}
```
Más exactamente, trabajaremos con $`[t_0,t_0+h]`$. ([L8, diap. 6](../Fuentes/Texto/Lec08-es.md#s6))

Construimos la sucesión de [aproximaciones de Picard](<Iteraciones de Picard.md>) $`\varphi_0(t),\varphi_1(t),\dots`$: $`\varphi_0(t)\equiv x_0`$, $`\varphi_{m+1}(t):=x_0+\int_{t_0}^tf(s,\varphi_m(s))ds`$. ([L8, diap. 7](../Fuentes/Texto/Lec08-es.md#s7))

</details>

<a id="proof-end"></a>

<details>
<summary><b>Esquema de los pasos siguientes</b></summary>

1. [Lema 2.4.2](<Lema de las propiedades de las iteraciones de Picard.md>): todas las $`\varphi_m`$ están definidas y son continuas en $`[t_0,t_0+h]`$, y $`(t,\varphi_m(t))\in R`$. ([L8, diap. 8](../Fuentes/Texto/Lec08-es.md#s8))
2. [Lema 2.4.3](<Lema de la estimación de las iteraciones de Picard.md>): $`|\varphi_{m+1}(t)-\varphi_m(t)|\leqslant\dfrac ML\dfrac{[L(t-t_0)]^{m+1}}{(m+1)!}`$. ([L8, diap. 11](../Fuentes/Texto/Lec08-es.md#s11))
3. [Lema 2.4.4](<Lema de la convergencia uniforme de las iteraciones de Picard.md>): $`\varphi_m(t)\rightrightarrows\varphi(t)`$ en $`[t_0,t_0+h]`$. ([L9, diap. 5](../Fuentes/Texto/Lec09-es.md#s5))
4. [Lema 2.4.5](<Lema del límite de las iteraciones de Picard.md>): $`\varphi(t)`$ es solución de la ecuación integral. «¡Y el teorema de Picard queda demostrado!» ([L9, diap. 8](../Fuentes/Texto/Lec09-es.md#s8), [diap. 10](../Fuentes/Texto/Lec09-es.md#s10))

</details>

> [!IMPORTANT]
> **Lo que las diapositivas no demuestran**
>
> La solución se construye solo en $`[t_0,t_0+h]`$ («Más exactamente, trabajaremos con $`[t_0,t_0+h]`$», [L8, diap. 6](../Fuentes/Texto/Lec08-es.md#s6)); el segmento $`[t_0-h,t_0]`$ no se trata.
