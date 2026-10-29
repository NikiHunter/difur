---
id: equivalent-integral-equation-lemma
type: lemma
status: verified
tags:
- ode/peano
---
# Lema de la ecuación integral equivalente

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Lema de la ecuación integral equivalente.md`](<../../../diffeq/es/Conceptos/Lema de la ecuación integral equivalente.md>). Edite la fuente, no este archivo.

La ecuación $`\dfrac{dx}{dt}=f(t,x)`$, $`f\in C(G)`$, $`G\subset\mathbb{R}^2_{t,x}`$ (1.4.1). ([L4, diap. 7](../Fuentes/Texto/Lec04-es.md#s7))

<a id="thm"></a>

> **Lema 1.4.1 (de la ecuación integral equivalente)**
>
> $`\varphi(t)`$ es solución del problema de Cauchy para la ecuación (1.4.1) con datos iniciales $`(t_0,x_0)`$
> ```math
> \Leftrightarrow
> ```
> $`\varphi(t)`$ es solución de la ecuación integral (1.4.2). ([L4, diap. 9](../Fuentes/Texto/Lec04-es.md#s9))

<a id="proof"></a>

<details>
<summary><b>Demostración (pizarras)</b></summary>

**(N)** $`\varphi(t)`$ es solución de la ecuación $`\dfrac{dx}{dt}=f(t,x)`$ en $`(a,b)`$ $`\Rightarrow`$
1. $`\exists\,\varphi'`$ $`\forall t\in(a,b)`$;
2. $`(t,\varphi(t))\in G`$ $`\forall t\in(a,b)`$;
3. $`\varphi'(t)=f(t,\varphi(t))`$ $`\forall t\in(a,b)`$
```math
\Downarrow\qquad\underbrace{\int_{t_0}^{t}\varphi'(s)ds}_{\varphi(t)-\varphi(t_0)}=\int_{t_0}^{t}f(s,\varphi(s))ds\ \Rightarrow\ \varphi(t)=\varphi(t_0)+\int_{t_0}^{t}f(s,\varphi(s))ds.
```
([L4, diap. 10](../Fuentes/Texto/Lec04-es.md#s10))

**(S)** $`\varphi(t)`$ es solución de la ecuación integral $`\varphi(t)=x_0+\displaystyle\int_{t_0}^{t}f(s,\varphi(s))ds`$ $`\Downarrow`$
1. $`f\in C(G)`$ $`\Rightarrow`$ $`\varphi\in C^1(G)`$ $`\Rightarrow`$ $`\exists\,\varphi'`$ ⟦F-L04P11⟧;
2. $`(t,\varphi(t))\in G`$;
3. $`\varphi(t)=x_0+\displaystyle\int_{t_0}^{t}f(s,\varphi(s))ds\ \Big|\ \dfrac{d}{dt}`$ $`\Rightarrow`$ $`\varphi'(t)=f(t,\varphi(t))`$. ∎

([L4, diap. 11](../Fuentes/Texto/Lec04-es.md#s11))

</details>

> [!WARNING]
> **⟦F-L04P11⟧ Clase de regularidad en el punto 1**
>
> En la pizarra está escrito claramente $`\varphi\in C^1(G)`$ (así se lee en la imagen). Como $`\varphi`$ es función de $`t`$, se refiere a la regularidad en el intervalo $`(a,b)`$. Se transcribe como en la pizarra. ([L4, diap. 11](../Fuentes/Texto/Lec04-es.md#s11))

El lema reduce el [teorema de Peano](<Teorema de Peano.md>) a la existencia de una solución de la ecuación integral. ([L5, diap. 5](../Fuentes/Texto/Lec05-es.md#s5))
