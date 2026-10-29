---
id: gronwall-lemma
type: lemma
status: verified
tags:
- ode/uniqueness
---
# Lema de Gronwall

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Lema de Gronwall.md`](<../../../diffeq/es/Conceptos/Lema de Gronwall.md>). Edite la fuente, no este archivo.

<a id="thm"></a>

> **Lema 2.5.1 (de Gronwall)**
>
> Sea una función $`u(t)`$ continua en $`(a,b)`$ y supongamos que existen $`t_0\in(a,b)`$ y constantes $`\lambda,\mu\geqslant0`$ tales que
> ```math
> 0\leqslant u(t)\leqslant\lambda+\mu\Bigl|\int_{t_0}^{t}u(s)ds\Bigr|.
> ```
> Entonces se cumple la estimación
> ```math
> u(t)\leqslant\lambda e^{\mu|t-t_0|}.
> ```
> ([L9, diap. 12](../Fuentes/Texto/Lec09-es.md#s12))

<a id="proof"></a>

<details>
<summary><b>Demostración (pizarras)</b></summary>

Para no lidiar con los módulos, consideremos $`t\ge t_0`$ $`\Rightarrow`$ $`t\in[t_0,b)`$:
```math
0\le u(t)\le\boxed{\lambda+\mu\int_{t_0}^{t}u(s)ds}=:\mathcal F(t)\qquad\Bigl(\int_{t_0}^tu(s)ds=U(t)-U(t_0),\ U'(t)=u(t)\Bigr).
```
$`\mathcal F\in C^1`$ (continuamente derivable);
```math
\mathcal F'(t)=\mu\cdot\Bigl(\int_{t_0}^{t}u(s)ds\Bigr)'_t=\mu\cdot u(t)\le\mu\cdot\mathcal F(t)\ \Rightarrow\ \mathcal F'(t)-\mu\mathcal F(t)\le0\ \Big|\cdot e^{-\mu(t-t_0)}
```
```math
\underbrace{e^{-\mu(t-t_0)}\bigl(\mathcal F'(t)-\mu\mathcal F(t)\bigr)}_{\frac{d}{dt}\left(e^{-\mu(t-t_0)}\mathcal F(t)\right)}\le0
```
$`\Rightarrow`$ Una conclusión profunda $`\Rightarrow`$ ¡la función $`e^{-\mu(t-t_0)}\mathcal F(t)`$ no crece! ([L9, diap. 13](../Fuentes/Texto/Lec09-es.md#s13))

Como $`t\ge t_0`$, por no ser creciente $`e^{-\mu(t-t_0)}\mathcal F(t)\le e^{-\mu(t_0-t_0)}\mathcal F(t_0)=\mathcal F(t_0)`$;
```math
e^{-\mu(t-t_0)}\mathcal F(t)\le\mathcal F(t_0)\ \Big|\,e^{\mu(t-t_0)}\ \Rightarrow\ \mathcal F(t)\le e^{\mu(t-t_0)}\cdot\mathcal F(t_0),\quad\mathcal F(t_0)=\lambda\ \text{(por definición)}\ \Rightarrow\ \mathcal F(t)\le\lambda e^{\mu(t-t_0)}.
```
Recordemos que $`0\le u(t)\le\mathcal F(t)\le\lambda e^{\mu(t-t_0)}`$. El caso $`t\le t_0`$ se trata de forma análoga. ∎ ([L9, diap. 14](../Fuentes/Texto/Lec09-es.md#s14))

</details>

<a id="cor"></a>

> **Corolario**
>
> $`\lambda\equiv0`$, $`0\le u(t)\le\mu\Bigl|\displaystyle\int_{t_0}^{t}u(s)ds\Bigr|`$ $`\Rightarrow`$ $`u(t)\equiv0`$. ([L9, diap. 14](../Fuentes/Texto/Lec09-es.md#s14))
