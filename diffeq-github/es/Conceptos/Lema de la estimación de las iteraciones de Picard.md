---
id: picard-iterations-estimate
type: lemma
status: verified
tags:
- ode/picard
---
# Lema de la estimación de las iteraciones de Picard

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Lema de la estimación de las iteraciones de Picard.md`](<../../../diffeq/es/Conceptos/Lema de la estimación de las iteraciones de Picard.md>). Edite la fuente, no este archivo.

<a id="thm"></a>

> **Lema 2.4.3**
>
> Para todo $`m=0,1,\dots`$ se cumple la estimación
> ```math
> |\varphi_{m+1}(t)-\varphi_m(t)|\leqslant\frac ML\frac{[L(t-t_0)]^{m+1}}{(m+1)!}\qquad\forall t\in[t_0,t_0+h].
> ```
> ([L8, diap. 11](../Fuentes/Texto/Lec08-es.md#s11))

<a id="proof"></a>

<details>
<summary><b>Demostración (pizarras) — inducción sobre $`m`$</b></summary>

**Base** $`m=0`$: $`\varphi_0(t)\equiv x_0`$, $`\varphi_1(t)=x_0+\displaystyle\int_{t_0}^tf(s,\varphi_0(s))ds`$;
```math
|\varphi_1(t)-\varphi_0(t)|=\Bigl|\int_{t_0}^{t}f(s,\varphi_0(s))ds\Bigr|\le M(t-t_0)=\frac{M\cdot L(t-t_0)}{L\cdot1!}\ ✓
```
**Hipótesis de inducción:** la estimación se cumple para $`0,1,\dots,m-1`$. **Paso de inducción:** $`m-1\mapsto m`$:
```math
|\varphi_{m+1}(t)-\varphi_m(t)|=\Bigl|\int_{t_0}^{t}f(s,\varphi_m(s))ds-\int_{t_0}^{t}f(s,\varphi_{m-1}(s))ds\Bigr|\le\int_{t_0}^{t}|f(s,\varphi_m(s))-f(s,\varphi_{m-1}(s))|ds\ \le
```
$`f\in\mathrm{Lip}_{x,loc}(G)`$, $`(s,\varphi_m(s))\in R\subset G`$, $`(s,\varphi_{m-1}(s))\in R\subset G`$, $`R`$ es compacto $`\Rightarrow`$ $`f\in\mathrm{Lip}_x(K)`$ ([teorema 2.3.2](<Teorema de las funciones lipschitzianas en compactos.md>)) $`\Rightarrow`$ $`|f(s,\varphi_m(s))-f(s,\varphi_{m-1}(s))|\le L|\varphi_m(s)-\varphi_{m-1}(s)|`$. ([L8, diap. 12](../Fuentes/Texto/Lec08-es.md#s12))
```math
\le\int_{t_0}^{t}L|\varphi_m(s)-\varphi_{m-1}(s)|ds\ \le
```
Por la hipótesis de inducción $`|\varphi_m(s)-\varphi_{m-1}(s)|\le\dfrac ML\dfrac{[L(s-t_0)]^m}{m!}`$:
```math
\le\int_{t_0}^{t}L\cdot\frac ML\frac{[L(s-t_0)]^m}{m!}ds=\frac ML\frac{L^{m+1}}{m!}\int_{t_0}^{t}(s-t_0)^mds=\frac ML\frac{L^{m+1}}{m!}\frac{(s-t_0)^{m+1}}{m+1}\Bigg|_{t_0}^{t}=\frac ML\frac{L^{m+1}(t-t_0)^{m+1}}{(m+1)!}.\ ∎
```
([L8, diap. 13](../Fuentes/Texto/Lec08-es.md#s13))

</details>
