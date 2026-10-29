---
id: fundamental-matrix-equation
type: theorem
status: verified
tags:
- ode/linear-systems
---
# Teorema de las propiedades de la matriz fundamental

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Teorema de las propiedades de la matriz fundamental.md`](<../../../diffeq/es/Conceptos/Teorema de las propiedades de la matriz fundamental.md>). Edite la fuente, no este archivo.

Anotación manuscrita: $`\dfrac{dx}{dt}=\mathbb{P}(t)x`$, $`x=x(t)\in\mathbb{R}^n`$. ([L15, diap. 23](../Fuentes/Texto/Lec15-es.md#s23))

<a id="thm"></a>

> **Teorema 4.2.6**
>
> $`\Phi`$ es una matriz fundamental $`\quad\Rightarrow\quad\dfrac{d\Phi}{dt}=\mathbb{P}(t)\Phi`$. ([L15, diap. 23](../Fuentes/Texto/Lec15-es.md#s23))

<a id="proof"></a>

<details>
<summary><b>Demostración (manuscrita, en la diapositiva)</b></summary>

Sea $`\Phi=(\varphi_1,\varphi_2,\dots,\varphi_n)`$:
```math
\frac{d\Phi}{dt}=\Bigl(\frac{d\varphi_1}{dt}\ \ \frac{d\varphi_2}{dt}\ \dots\ \frac{d\varphi_n}{dt}\Bigr)=(\mathbb{P}(t)\varphi_1\ \ \mathbb{P}(t)\varphi_2\ \dots\ \mathbb{P}(t)\varphi_n)=\mathbb{P}(t)\Phi.\ ∎
```
([L15, diap. 23](../Fuentes/Texto/Lec15-es.md#s23))

</details>

Otra propiedad de la matriz fundamental es [Fórmula de Ostrogradski–Liouville](<Fórmula de Ostrogradski–Liouville.md>) para $`W(t)=\det\Phi(t)`$ (§5, lección 16). ([L16, diap. 5](../Fuentes/Texto/Lec16-es.md#s5))
