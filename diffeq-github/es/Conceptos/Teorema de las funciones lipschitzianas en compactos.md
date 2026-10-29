---
id: lipschitz-on-compacts
type: theorem
status: verified
tags:
- ode/lipschitz
---
# Teorema de las funciones lipschitzianas en compactos

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Teorema de las funciones lipschitzianas en compactos.md`](<../../../diffeq/es/Conceptos/Teorema de las funciones lipschitzianas en compactos.md>). Edite la fuente, no este archivo.

<a id="thm"></a>

> **Teorema 2.3.2 (pizarra «Funciones lipschitzianas en compactos»)**
>
> Sean $`G\subset\mathbb{R}^{m+1}_{t,x}`$, $`f:G\mapsto\mathbb{R}^m`$, $`f\in C(G)`$, $`f\in\mathrm{Lip}_{x,loc}(G)`$.
>
> Entonces en todo compacto $`K\subset G`$ la función $`f`$ satisface la condición de Lipschitz, es decir, $`f\in\mathrm{Lip}_x(K)`$. ([L7, diap. 11](../Fuentes/Texto/Lec07-es.md#s11))

<a id="proof"></a>

<details>
<summary><b>Demostración (pizarras)</b></summary>

Razonamos por reducción al absurdo: $`A\Rightarrow B\iff\neg B\Rightarrow\neg A`$.

$`\exists K\subset G`$: $`\forall L>0`$ $`\exists(t,x_1)`$ y $`(t,x_2)\in K`$ tales que $`|f(t,x_1)-f(t,x_2)|>L|x_1-x_2|`$.

Consideremos $`\{L_m\}`$: $`L_m>0`$, $`L_m\to+\infty`$ para $`m\to+\infty`$ $`\Rightarrow`$ existen $`\{(t_m,\bar x_m)\}`$, $`\{(t_m,\bar{\bar x}_m)\}`$ tales que
```math
|f(t_m,\bar x_m)-f(t_m,\bar{\bar x}_m)|>L_m|\bar x_m-\bar{\bar x}_m|\qquad(*)
```
$`\{(t_{m_k},\bar x_{m_k})\}\subset K`$ $`\Rightarrow`$ $`(t_{m_k},\bar x_{m_k})\xrightarrow[k\to\infty]{}(t_0,\bar x_0)\in K`$. De $`\{(t_m,\bar{\bar x}_m)\}`$ extraemos la subsucesión con los mismos índices $`m_k`$ que tenía $`\{(t_{m_k},\bar x_{m_k})\}`$. ([L7, diap. 12](../Fuentes/Texto/Lec07-es.md#s12))

De los índices seleccionados extraemos una subsucesión convergente $`\{(t_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})\}`$: $`(t_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})\xrightarrow[\ell\to\infty]{}(t_0,\bar{\bar x}_0)\in K`$.

**1.** $`\bar x_0=\bar{\bar x}_0=x_0`$ $`\Rightarrow`$ $`(t_0,x_0)\in K`$; $`f\in\mathrm{Lip}_{x,loc}(G)`$ $`\Rightarrow`$ $`\exists U\ni(t_0,x_0)`$ y $`\exists L_0>0`$: $`\forall(t,x_1),(t,x_2)\in U`$
```math
|f(t,x_1)-f(t,x_2)|\le L_0|x_1-x_2|\qquad(**)\ \text{(aquí se cumple)}.
```
([L7, diap. 13](../Fuentes/Texto/Lec07-es.md#s13))

Por otro lado: $`(t_{m_{k_\ell}},\bar x_{m_{k_\ell}})\to(t_0,x_0)`$, $`(t_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})\to(t_0,x_0)`$, $`\ell\to+\infty`$, es decir, para $`m`$ suficientemente grande los puntos $`(t_{m_{k_\ell}},\bar x_{m_{k_\ell}})`$ y $`(t_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})`$ caen en $`U`$. Pero entonces $`(*)`$ contradice $`(**)`$. ↯

**2.** $`\bar x_0\neq\bar{\bar x}_0`$. Consideremos $`\mathcal F(t,x,y)=\dfrac{|f(t,x)-f(t,y)|}{|x-y|}`$; $`\mathcal F`$ está definida para los puntos $`(t,x)\in G`$, $`(t,y)\in G`$, $`x\neq y`$; $`\mathcal F`$ es continua en algún entorno de $`V(t_0,\bar x_0,\bar{\bar x}_0)`$. ([L7, diap. 14](../Fuentes/Texto/Lec07-es.md#s14))

$`\Rightarrow`$ $`\exists\tilde L`$: $`\mathcal F\le\tilde L`$ en $`V`$ (en algún entorno). Pero para $`\ell`$ suficientemente grande $`(t_{m_{k_\ell}},\bar x_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})\in V`$, y entonces
```math
\mathcal F(t_{m_{k_\ell}},\bar x_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})=\frac{|f(t_{m_{k_\ell}},\bar x_{m_{k_\ell}})-f(t_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})|}{|\bar x_{m_{k_\ell}}-\bar{\bar x}_{m_{k_\ell}}|}\le\tilde L\qquad(***)
```
Y $`(***)`$ contradice $`(*)`$. ↯ ∎ ([L7, diap. 15](../Fuentes/Texto/Lec07-es.md#s15))

</details>

![Lec07_с11_компакт_K.png](../../../diffeq/Источники/Рисунки/Lec07_с11_компакт_K.png)
