---
id: picard-iterations-properties
type: lemma
status: verified
tags:
- ode/picard
---
# Lema de las propiedades de las iteraciones de Picard

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Lema de las propiedades de las iteraciones de Picard.md`](<../../../diffeq/es/Conceptos/Lema de las propiedades de las iteraciones de Picard.md>). Edite la fuente, no este archivo.

<a id="thm"></a>

> **Lema 2.4.2**
>
> Todas las iteraciones de Picard $`\varphi_m`$ están definidas y son continuas en $`[t_0,t_0+h]`$ y
> ```math
> (t,\varphi_m(t))\in R,\qquad\forall m\geqslant0,\qquad\forall t\in[t_0,t_0+h].
> ```
> ([L8, diap. 8](../Fuentes/Texto/Lec08-es.md#s8))

<a id="proof"></a>

<details>
<summary><b>Demostración (pizarras) — inducción sobre $`m`$</b></summary>

**Base:** $`m=0`$. $`\varphi_0(t)\equiv x_0`$ es una función constante, continua y definida en todo $`R`$; $`(t_0,\varphi(t_0))=(t_0,x_0)\in R`$ ✓.

**Hipótesis de inducción:** el enunciado del lema se cumple para $`\varphi_0,\varphi_1,\varphi_2,\dots,\varphi_m`$.

**Paso de inducción:** $`m\mapsto m+1`$: $`\varphi_{m+1}(t)=x_0+\displaystyle\int_{t_0}^{t}f(s,\varphi_m(s))ds`$.
$`(s,\varphi_m(s))\in R\subset G`$ $`\Rightarrow`$ $`f(s,\varphi_m(s))`$ está definida; $`\varphi_m`$, $`f`$ son continuas $`\Rightarrow`$ $`f(s,\varphi_m(s))`$ es continua $`\Rightarrow`$ $`\int_{t_0}^tf(s,\varphi_m(s))ds`$ está definida y es continua $`\Rightarrow`$ $`\varphi_{m+1}`$ está definida y es continua.
```math
(t,\varphi_{m+1}(t))\overset{?}{\in}R=\{(t,x)\in G:|t-t_0|\le a,\ |x-x_0|\le b\}
```
([L8, diap. 9](../Fuentes/Texto/Lec08-es.md#s9))

$`t\in[t_0,t_0+h]`$ $`\Rightarrow`$ $`|t-t_0|\le h\le a`$;
```math
|\varphi_{m+1}(t)-x_0|=\Bigl|\int_{t_0}^{t}f(s,\varphi_m(s))ds\Bigr|\le\int_{t_0}^{t}\underbrace{|f(s,\varphi_m(s))|}_{\le M}ds\le\int_{t_0}^{t}M\,ds=M|t-t_0|\le M\cdot h\le b
```
(pues $`t\in[t_0,t_0+h]`$; la última desigualdad, por la elección de $`h`$). ∎ ([L8, diap. 10](../Fuentes/Texto/Lec08-es.md#s10))

</details>
