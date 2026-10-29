---
id: multiple-root-lemma
type: lemma
status: needs-check
tags:
- ode/constant-coefficients
---
# Lema de la raíz múltiple del polinomio característico

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Lema de la raíz múltiple del polinomio característico.md`](<../../../diffeq/es/Conceptos/Lema de la raíz múltiple del polinomio característico.md>). Edite la fuente, no este archivo.

<a id="thm"></a>

> **Lema 3.3.2**
>
> $`\lambda_0`$ es raíz de $`p_n(\lambda)`$ de multiplicidad $`m>1`$ $`\quad\Rightarrow\quad`$ $`e^{\lambda t},te^{\lambda t},\dots,t^{m-1}e^{\lambda t}`$ son soluciones de la EDLH-$`n`$ ⟦A-L13P08⟧. ([L13, diap. 8](../Fuentes/Texto/Lec13-es.md#s8))

<a id="proof"></a>

<details>
<summary><b>Demostración (pizarras)</b></summary>

```math
\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k}=t^ke^{\lambda t};\qquad
L(t^ke^{\lambda t})=L\Bigl(\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k}\Bigr)=
\frac{d^n}{dt^n}\Bigl(\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k}\Bigr)+a_1\frac{d^{n-1}}{dt^{n-1}}\Bigl(\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k}\Bigr)+\dots+a_n\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k}=
```
```math
=\frac{\partial^k}{\partial\lambda^k}\Bigl(\frac{d^n(e^{\lambda t})}{dt^n}\Bigr)+a_1\frac{\partial^k}{\partial\lambda^k}\Bigl(\frac{d^{n-1}(e^{\lambda t})}{dt^{n-1}}\Bigr)+\dots+a_n\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k}
=\frac{\partial^k}{\partial\lambda^k}\bigl[L(e^{\lambda t})\bigr]=\frac{\partial^k}{\partial\lambda^k}\bigl(e^{\lambda t}\cdot p_n(\lambda)\bigr)
```
(los coeficientes $`a_1,\dots,a_n`$ se introducen bajo el signo $`\partial^k/\partial\lambda^k`$). Recordemos la fórmula de Leibniz para la derivada $`k`$-ésima del producto de dos funciones:
```math
(u\cdot v)^{(k)}=\sum_{i=0}^{k}C_k^iu^{(i)}v^{(k-i)}=\sum_{i=0}^{k}\frac{k!}{i!(k-i)!}u^{(i)}v^{(k-i)}.
```
([L13, diap. 9](../Fuentes/Texto/Lec13-es.md#s9))

Ejemplo: $`k=1`$: $`(u\cdot v)'=\sum_{i=0}^{1}C_1^iu^{(i)}v^{(1-i)}=C_1^0u\cdot v'+C_1^1u'\cdot v=uv'+u'v`$.
```math
L(t^ke^{\lambda t})=\sum_{i=0}^{k}C_k^i\,(p_n(\lambda))^{(i)}\cdot\frac{\partial^{(k-i)}}{\partial\lambda^{(k-i)}}(e^{\lambda t}),\qquad p_n(\lambda)=\lambda^n+a_1\lambda^{n-1}+\dots+a_n.
```
Por hipótesis $`\lambda_0`$ es raíz de $`p_n(\lambda)`$ de multiplicidad $`m>1`$ $`\Rightarrow`$ si $`k\le m-1`$ y $`\lambda=\lambda_0`$: $`p_n(\lambda_0)=p_n'(\lambda_0)=\dots=p_n^{(m-1)}(\lambda_0)=0`$ $`\Rightarrow`$ para $`k\le m-1`$ $`L(t^ke^{\lambda t})=0`$. ∎ ([L13, diap. 10](../Fuentes/Texto/Lec13-es.md#s10))

</details>

> [!WARNING]
> **⟦A-L13P08⟧ Índice de la raíz (abierto)**
>
> En el enunciado la raíz es $`\lambda_0`$, pero las funciones están escritas con $`\lambda`$; según la demostración (última línea: $`\lambda=\lambda_0`$) se trata de $`e^{\lambda_0t},\dots,t^{m-1}e^{\lambda_0t}`$. ([L13, diap. 8](../Fuentes/Texto/Lec13-es.md#s8), [diap. 10](../Fuentes/Texto/Lec13-es.md#s10))
