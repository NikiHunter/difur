---
id: wronskian-theorem
type: theorem
status: verified
tags:
- ode/linear-homogeneous
---
# Teorema de las propiedades del wronskiano

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Teorema de las propiedades del wronskiano.md`](<../../../diffeq/es/Conceptos/Teorema de las propiedades del wronskiano.md>). Edite la fuente, no este archivo.

<a id="thm"></a>

> **Teorema 3.2.2**
>
> Los tres enunciados siguientes son equivalentes:
> 1. $`x_1(t),\dots,x_n(t)`$ son linealmente dependientes $`(a,b)`$.
> 2. $`\mathcal{W}(t)\equiv0`$ $`\forall t\in(a,b)`$.
> 3. $`\exists\,t_0\in(a,b)`$: $`\mathcal{W}(t_0)=0`$.
>
> ([L12, diap. 8](../Fuentes/Texto/Lec12-es.md#s8))

<a id="cor"></a>

> **Corolario 3.2.2**
>
> Los tres enunciados siguientes son equivalentes:
> 1. $`x_1(t),\dots,x_n(t)`$ son linealmente independientes $`(a,b)`$.
> 2. $`\exists\,t_0\in(a,b)`$: $`\mathcal{W}(t_0)\neq0`$.
> 3. $`\mathcal{W}(t)\neq0`$ $`\forall t\in(a,b)`$.
>
> ([L12, diap. 8](../Fuentes/Texto/Lec12-es.md#s8))

<a id="proof"></a>

<details>
<summary><b>Demostración (pizarras): ① ⇒ ② ⇒ ③ ⇒ ①, «② ⇒ ③ es evidente»</b></summary>

**① ⇒ ②.** $`x_1(t),\dots,x_n(t)`$ son linealmente dependientes en $`(a,b)`$ $`\Rightarrow`$ $`\exists\,C_1,\dots,C_n\in\mathbb{R}`$ tales que $`|C_1|+\dots+|C_n|\neq0`$ y
```math
(*)\quad\begin{cases}C_1x_1(t)+C_2x_2(t)+\dots+C_nx_n(t)=0\quad\forall t\in(a,b)\\ C_1x_1'(t)+C_2x_2'(t)+\dots+C_nx_n'(t)=0\\ \dots\dots\dots\\ C_1x_1^{(n-1)}(t)+\dots+C_nx_n^{(n-1)}(t)=0\end{cases}
```
([L12, diap. 9](../Fuentes/Texto/Lec12-es.md#s9))

Consideremos el sistema $`(*)`$ como un sistema de ecuaciones algebraicas lineales homogéneas con incógnitas $`C_1,\dots,C_n`$. Sabemos: $`C_1,\dots,C_n`$ existen y a la vez $`\neq0`$ (pues $`|C_1|+\dots+|C_n|\neq0`$ ⟦T-L12P10⟧) $`\Rightarrow`$ el determinante de la matriz de los coeficientes de $`C_1,\dots,C_n`$ es igual a $`0`$ $`\Rightarrow`$ $`\mathcal{W}(t)=0`$ $`\forall t\in(a,b)`$.

**③ ⇒ ①.** Consideremos el sistema algebraico
```math
(**)\quad\begin{cases}C_1x_1(t_0)+\dots+C_nx_n(t_0)=0\\ C_1x_1'(t_0)+\dots+C_nx_n'(t_0)=0\\ \dots\dots\dots\\ C_1x_1^{(n-1)}(t_0)+\dots+C_nx_n^{(n-1)}(t_0)=0\end{cases}
```
([L12, diap. 10](../Fuentes/Texto/Lec12-es.md#s10))

Se sabe que $`\mathcal{W}(t_0)=0`$ $`\Rightarrow`$ $`\exists\,\tilde C_1,\dots,\tilde C_n`$: $`|\tilde C_1|+\dots+|\tilde C_n|\neq0`$, que forman una solución del sistema $`(**)`$. Consideremos $`x(t)=\tilde C_1x_1(t)+\dots+\tilde C_nx_n(t)`$:
1. $`x(t)`$ es solución de la EDLH-$`n`$;
2. $`x(t_0)=\tilde C_1x_1(t_0)+\dots+\tilde C_nx_n(t_0)=0`$ según ③, $`x'(t_0)=0`$, …, $`x^{(n-1)}(t_0)=0`$.

Pero, por otro lado, $`x^*(t)\equiv0`$ es solución de la EDLH-$`n`$. Comparemos $`x(t)`$ y $`x^*(t)`$. ([L12, diap. 11](../Fuentes/Texto/Lec12-es.md#s11))

Observemos que $`x^*(t_0)=0`$, $`(x^*)'(t_0)=0`$, …, $`(x^*)^{(n-1)}(t_0)=0`$ $`\Rightarrow`$ por el teorema de unicidad del problema de Cauchy con datos iniciales $`(t_0,0,\dots,0)`$ $`\Rightarrow`$ $`x(t)\equiv x^*(t)=0`$ $`\Rightarrow`$ $`\tilde C_1x_1(t)+\dots+\tilde C_nx_n(t)\equiv0`$ en $`(a,b)`$, $`|\tilde C_1|+\dots+|\tilde C_n|\neq0`$ $`\Rightarrow`$ $`x_1(t),\dots,x_n(t)`$ son linealmente dependientes. ∎

**El corolario 3.2.2** se sigue de que las negaciones de enunciados equivalentes también son equivalentes. ∎ ([L12, diap. 12](../Fuentes/Texto/Lec12-es.md#s12))

</details>

> [!WARNING]
> **⟦T-L12P10⟧ «$`\geq0`$» en lugar de «$`\neq0`$» (corrección aceptada, marcada)**
>
> En el paréntesis de la pizarra: «pues $`|C_1|+\dots+|C_n|\geq0`$»; en la pizarra anterior la misma condición está escrita como $`\neq0`$ ([L12, diap. 9](../Fuentes/Texto/Lec12-es.md#s9)) — arriba se escribe $`\neq0`$. ([L12, diap. 10](../Fuentes/Texto/Lec12-es.md#s10))
