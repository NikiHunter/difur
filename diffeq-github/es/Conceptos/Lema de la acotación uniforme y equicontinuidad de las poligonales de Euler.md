---
id: euler-polygons-equicontinuity-lemma
type: lemma
status: verified
tags:
- ode/peano
---
# Lema de la acotación uniforme y equicontinuidad de las poligonales de Euler

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Lema de la acotación uniforme y equicontinuidad de las poligonales de Euler.md`](<../../../diffeq/es/Conceptos/Lema de la acotación uniforme y equicontinuidad de las poligonales de Euler.md>). Edite la fuente, no este archivo.

Ahora, para cada $`n\in\mathbb{N}`$, construimos en $`[t_0,t_0+h]`$ poligonales de Euler $`g_n(t)`$ tales que
```math
|g_n'(t)-f(t,g_n(t))|<\frac1n.
```
([L5, diap. 15](../Fuentes/Texto/Lec05-es.md#s15))

<a id="thm"></a>

> **Lema 1.4.5**
>
> La sucesión construida de poligonales de Euler $`\{g_n(t)\}`$ es uniformemente acotada y equicontinua en $`[t_0,t_0+h]`$. ([L5, diap. 15](../Fuentes/Texto/Lec05-es.md#s15))

<a id="proof"></a>

<details>
<summary><b>Demostración (pizarra)</b></summary>

$`\{g_n(t)\}`$ es una sucesión de poligonales de Euler.

**1)** $`(t,g_n(t))\in R`$ $`\Rightarrow`$ $`|g_n(t)-x_0|\le b`$, pues por construcción $`R=\{|t-t_0|\le a,\ |x-x_0|\le b\}`$ (figura: un rectángulo de lados $`2a`$, $`2b`$)
```math
\Downarrow\qquad |g_n(t)|\le|x_0|+b=:N
```
$`\Rightarrow`$ queda demostrada la acotación uniforme.

**2)** Fijemos $`\varepsilon>0`$ y consideremos $`\delta=\dfrac{\varepsilon}{M}`$. Tomemos $`t`$ y $`t'\in[t_0,t_0+h]`$ tales que $`|t-t'|<\delta`$:
```math
\begin{rcases}g_n(t)=x_0+\displaystyle\int_{t_0}^{t}g_n'(s)ds\\ g_n(t')=x_0+\displaystyle\int_{t_0}^{t'}g_n'(s)ds\end{rcases}
\Rightarrow\ |g_n(t)-g_n(t')|=\Bigl|\int_{t}^{t'}g_n'(s)ds\Bigr|\le M\cdot|t-t'|\le M\cdot\delta=\varepsilon
```
$`\Rightarrow`$ en la pizarra: «queda demostrada la acotación uniforme» — por el contenido del punto 2 lo que se demuestra es la **equicontinuidad** ⟦F-L05P16⟧. ∎ ([L5, diap. 16](../Fuentes/Texto/Lec05-es.md#s16))

</details>

> [!WARNING]
> **⟦F-L05P16⟧ La frase final de la pizarra (corrección aceptada, marcada)**
>
> En la parte 1 la palabra final de la pizarra se «leyó por el sentido» como «equicontinuidad». En la imagen, al final del punto 2, pone «queda demostrada la acotación uniforme» — es una errata: el punto 2 comprueba la definición 1.4.3 (equicontinuidad). ([L5, diap. 16](../Fuentes/Texto/Lec05-es.md#s16))

Después, por el [lema de Arzelà–Ascoli](<Lema de Arzelà–Ascoli.md>), la sucesión $`\{g_n(t)\}`$ tiene una subsucesión uniformemente convergente $`\{g_{n_p}(t)\}`$: $`g_{n_p}(t)\rightrightarrows\varphi(t)`$, $`n\to\infty`$, $`t\in[t_0,t_0+h]`$. ([L5, diap. 15](../Fuentes/Texto/Lec05-es.md#s15))
