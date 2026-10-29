---
id: local-lipschitz-criterion
type: theorem
status: verified
tags:
- ode/lipschitz
---
# Criterio de lipschitzianidad local

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Criterio de lipschitzianidad local.md`](<../../../diffeq/es/Conceptos/Criterio de lipschitzianidad local.md>). Edite la fuente, no este archivo.

<a id="thm"></a>

> **Teorema 2.3.1**
>
> Sean $`G\subset\mathbb{R}^{m+1}_{t,x}`$, $`f:G\to\mathbb{R}^m`$. Entonces
> ```math
> \frac{\partial f}{\partial x}\in C(G)\ \Rightarrow\ f\in\mathrm{Lip}_{x,loc}(G).
> ```
> ([L7, diap. 7](../Fuentes/Texto/Lec07-es.md#s7))

<a id="cor"></a>

> **Corolario**
>
> Sea $`G`$ convexo y sea $`\bigl\|\frac{\partial f}{\partial x}\bigr\|\leqslant M`$ en $`G`$. Entonces $`f\in\mathrm{Lip}_x(G)`$ con constante de Lipschitz $`L=mM`$. ([L7, diap. 7](../Fuentes/Texto/Lec07-es.md#s7))

> [!WARNING]
> **⟦S-L07P07⟧ El «criterio» de la diapositiva es solo una condición suficiente**
>
> La diapositiva se titula «Criterio de lipschitzianidad (local) para funciones», pero el teorema 2.3.1 afirma solo la implicación «$`\Rightarrow`$»; el recíproco no está en las diapositivas. ([L7, diap. 7](../Fuentes/Texto/Lec07-es.md#s7))

<a id="proof"></a>

<details>
<summary><b>Demostración (pizarras)</b></summary>

Tomemos $`(t_0,x_0)\in G`$, $`\overline U\subset G`$ (figura: un entorno $`U`$ del punto $`(t_0,x_0)`$ en $`G`$).
```math
\frac{\partial f}{\partial x}\in C(G)\ \Rightarrow\ \Bigl\|\frac{\partial f}{\partial x}\Bigr\|\le M\ \text{en}\ \overline U\ \Rightarrow\ \Bigl|\frac{\partial f_i}{\partial x_j}(t,x)\Bigr|\le M\quad\forall(t,x)\in\overline U.
```
Mostremos que $`U`$ puede tomarse como el entorno buscado y $`L=n\cdot M`$ (en las pizarras la dimensión se denota $`n`$). ([L7, diap. 8](../Fuentes/Texto/Lec07-es.md#s8))

Consideremos $`(t,\bar x)`$ y $`(t,\bar{\bar x})\in U`$. Comprobemos que $`|f(t,\bar x)-f(t,\bar{\bar x})|\le nM|\bar x-\bar{\bar x}|`$, es decir, mostremos que $`\forall i=1,\dots,n`$: $`|f_i(t,\bar x)-f_i(t,\bar{\bar x})|\le nM|\bar x-\bar{\bar x}|`$.

Consideremos la función escalar del argumento escalar $`s`$: $`g(s):=f_i(t,\bar x+s(\bar{\bar x}-\bar x))`$, $`s\in[0,1]`$. Es claro que $`g(0)=f_i(t,\bar x)`$, $`g(1)=f_i(t,\bar{\bar x})`$. ([L7, diap. 9](../Fuentes/Texto/Lec07-es.md#s9))
```math
|f_i(t,\bar x)-f_i(t,\bar{\bar x})|=|g(0)-g(1)|=|g(1)-g(0)|\overset{\text{fórmula de Lagrange}}{=}|g'(\theta)(1-0)|=|g'(\theta)|;
```
```math
g(s)=f_i\Bigl(t,\begin{pmatrix}\bar x_1\\ \vdots\\ \bar x_m\end{pmatrix}+s\begin{pmatrix}\bar{\bar x}_1-\bar x_1\\ \vdots\\ \bar{\bar x}_m-\bar x_m\end{pmatrix}\Bigr),\qquad
g'(s)=\sum_{j=1}^{n}\frac{\partial f_i}{\partial x_j}(\bar{\bar x}_j-\bar x_j)
```
```math
\Rightarrow\ |g'(s)|\le n\cdot M|\bar{\bar x}-\bar x|\ \Rightarrow\ |g(1)-g(0)|\le nM|\bar{\bar x}-\bar x|.\ ∎
```
([L7, diap. 10](../Fuentes/Texto/Lec07-es.md#s10))

</details>

![Lec07_с08_область_U.png](../../../diffeq/Источники/Рисунки/Lec07_с08_область_U.png)
