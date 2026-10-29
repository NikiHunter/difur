---
id: uniqueness-theorem
type: theorem
status: verified
tags:
- ode/uniqueness
---
# Teorema de unicidad

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Teorema de unicidad.md`](<../../../diffeq/es/Conceptos/Teorema de unicidad.md>). Edite la fuente, no este archivo.

<a id="thm"></a>

> **Teorema 2.5.1**
>
> Sea dado un sistema normal
> ```math
> \frac{dx}{dt}=f(t,x),\qquad G\subset\mathbb{R}^{n+1}_{t,x}
> ```
> tal que $`f\in C(G)`$ y $`f\in\mathrm{Lip}_{x,\mathrm{loc}}(G)`$.
>
> Entonces $`G`$ es un dominio de unicidad. ([L10, diap. 4](../Fuentes/Texto/Lec10-es.md#s4))

<a id="proof"></a>

<details>
<summary><b>Demostración (pizarras) — «por reducción al absurdo»</b></summary>

Sean $`\varphi_1(t)`$ y $`\varphi_2(t)`$ soluciones del problema de Cauchy con los mismos datos iniciales $`(t_0,x_0)`$. Más exactamente: $`\varphi_1(t)`$ es solución del problema de Cauchy con datos iniciales $`(t_0,x_0)`$ en $`(a_1,b_1)`$; $`\varphi_2(t)`$ es solución del problema de Cauchy con datos iniciales $`(t_0,x_0)`$ en $`(a_2,b_2)`$.

$`f\in\mathrm{Lip}_{x,\mathrm{loc}}(G)`$ $`\Rightarrow`$ $`\exists\,U(t_0,x_0)`$, donde $`f\in\mathrm{Lip}_x(U(t_0,x_0))`$ con constante $`L`$.
```math
\varphi_1(t)=x_0+\int_{t_0}^{t}f(s,\varphi_1(s))ds,\qquad\varphi_2(t)=x_0+\int_{t_0}^{t}f(s,\varphi_2(s))ds
```
(índices restituidos — ⟦T-L10P05⟧)
$`t_0\in(a_1,b_1)`$, $`(t,\varphi_1(t))\in U(t_0,x_0)`$ $`\forall t\in(a_1,b_1)`$; $`t_0\in(a_2,b_2)`$, $`(t,\varphi_2(t))\in U(t_0,x_0)`$ $`\forall t\in(a_2,b_2)`$. ([L10, diap. 5](../Fuentes/Texto/Lec10-es.md#s5))

Consideremos $`(\alpha,\beta)=(a_1,b_1)\cap(a_2,b_2)`$. Mostremos que $`\varphi_1(t)\equiv\varphi_2(t)`$ en $`(\alpha,\beta)`$.
```math
\underbrace{|\varphi_1(t)-\varphi_2(t)|}_{v(t)}=\Bigl|\int_{t_0}^{t}f(s,\varphi_1(s))ds-\int_{t_0}^{t}f(s,\varphi_2(s))ds\Bigr|.
```
Consideremos $`v(t)`$ en $`(\alpha,\beta)`$ ($`(s,\varphi_1(s))\in U(t_0,x_0)`$, $`(s,\varphi_2(s))\in U(t_0,x_0)`$ $`\Rightarrow`$ $`|f(s,\varphi_1(s))-f(s,\varphi_2(s))|\le L|\varphi_1(s)-\varphi_2(s)|`$):
```math
0\le v(t)\le\int_{t_0}^{t}|f(s,\varphi_1(s))-f(s,\varphi_2(s))|ds\le\int_{t_0}^{t}L|\varphi_1(s)-\varphi_2(s)|ds\le\Bigl|\int_{t_0}^{t}L\,v(s)ds\Bigr|.
```
([L10, diap. 6](../Fuentes/Texto/Lec10-es.md#s6))

Estamos en las condiciones del corolario del [lema de Gronwall](<Lema de Gronwall.md>) $`\Rightarrow`$ $`v(t)\equiv0`$ en $`(\alpha,\beta)`$ $`\Rightarrow`$ $`\varphi_1(t)\equiv\varphi_2(t)`$ en $`(\alpha,\beta)`$ $`\Rightarrow`$ $`G`$ es un dominio de unicidad. ∎ ([L10, diap. 7](../Fuentes/Texto/Lec10-es.md#s7))

</details>

> [!WARNING]
> **⟦T-L10P05⟧ Índices omitidos (corrección aceptada, marcada)**
>
> En la pizarra, en la segunda fórmula el integrando es $`\varphi(s)`$ y en las condiciones de pertenencia $`U`$ aparece $`(t,\varphi(t))`$ sin índices; por el sentido debe ser $`\varphi_2(s)`$ y $`(t,\varphi_1(t))`$, $`(t,\varphi_2(t))`$. Arriba está escrito con índices. ([L10, diap. 5](../Fuentes/Texto/Lec10-es.md#s5))

![Lec10_s05_fig1.png](../../../diffeq/Источники/Рисунки/Lec10_s05_fig1.png)
