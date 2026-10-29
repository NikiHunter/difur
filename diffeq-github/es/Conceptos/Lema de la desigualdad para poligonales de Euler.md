---
id: euler-polygon-inequality-lemma
type: lemma
status: verified
tags:
- ode/peano
---
# Lema de la desigualdad para poligonales de Euler

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Lema de la desigualdad para poligonales de Euler.md`](<../../../diffeq/es/Conceptos/Lema de la desigualdad para poligonales de Euler.md>). Edite la fuente, no este archivo.

<a id="thm"></a>

> **Lema 1.4.3**
>
> Sea $`\forall\varepsilon>0`$ $`\exists\delta>0`$ tal que para la partición
> ```math
> t_0<t_1<\dots<t_k=t_0+h
> ```
> se cumple la desigualdad
> ```math
> \max|t_{m+1}-t_m|<\delta,\qquad m=0,\dots,k-1.
> ```
> Entonces para la poligonal de Euler construida sobre esta partición se cumple la desigualdad
> ```math
> |g'(t)-f(t,g(t))|<\varepsilon,\qquad t\in[t_0,t_0+h].
> ```
> ([L5, diap. 11](../Fuentes/Texto/Lec05-es.md#s11))

<a id="proof"></a>

<details>
<summary><b>Demostración (pizarra)</b></summary>

$`f\in C(R)`$, $`R\subset G`$, $`R`$ es un conjunto cerrado y acotado $`\Rightarrow`$ $`f`$ es uniformemente continua en $`R`$
```math
\Rightarrow\ \forall\varepsilon>0\ \exists\Delta>0:\ \forall(t,x)\in R,\ (t',x')\in R\quad
\begin{cases}|t-t'|<\Delta\\ |x-x'|<\Delta\end{cases}\Rightarrow\ |f(t,x)-f(t',x')|<\varepsilon.
```
Consideremos ahora $`\delta=\min\Bigl\{\Delta,\dfrac{\Delta}{M}\Bigr\}`$; $`t\in[t_0,t_0+h]`$ $`\Rightarrow`$ $`t\in[t_m,t_{m+1})`$; $`g'(t)=f(t_m,g(t_m))`$;
```math
|g'(t)-f(t,g(t))|=|f(t_m,g(t_m))-f(t,g(t))|;
```
$`|t-t_m|<\delta\le\Delta`$ por la hipótesis del lema;
```math
|g(t)-g(t_m)|=|\underbrace{f(t_m,g(t_m))}_{(t_m,g(t_m))\in R}|\cdot|t-t_m|\le M\cdot\delta\le M\cdot\frac{\Delta}{M}=\Delta
```
$`\Rightarrow`$ $`|g'(t)-f(t,g(t))|=|f(t_m,g(t_m))-f(t,g(t))|<\varepsilon`$ ⟦T-L05P12⟧. ∎ ([L5, diap. 12](../Fuentes/Texto/Lec05-es.md#s12))

</details>

> [!WARNING]
> **⟦T-L05P12⟧ Índice en la última línea (corrección aceptada, marcada)**
>
> En la pizarra la última línea empieza por $`|g'(t_m)-f(t,g(t))|`$; según las líneas anteriores ($`g'(t)=f(t_m,g(t_m))`$ para $`t\in[t_m,t_{m+1})`$) lo que se estima es $`|g'(t)-f(t,g(t))|`$. ([L5, diap. 12](../Fuentes/Texto/Lec05-es.md#s12))
