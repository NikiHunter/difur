---
id: fundamental-matrix-general-form
type: theorem
status: verified
tags:
- ode/linear-systems
---
# Teorema de la forma general de una matriz fundamental

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Teorema de la forma general de una matriz fundamental.md`](<../../../diffeq/es/Conceptos/Teorema de la forma general de una matriz fundamental.md>). Edite la fuente, no este archivo.

<a id="thm"></a>

> **Teorema 4.2.5**
>
> Sea $`\Phi(t)`$ una matriz fundamental. El conjunto de todas las matrices fundamentales coincide con el conjunto de las matrices de la forma
> ```math
> \{\Phi(t)\mathbb{A}:\ \mathbb{A}\ \text{es una matriz constante de tamaño}\ (n\times n),\ \det\mathbb{A}\neq0\}.
> ```
> ([L15, diap. 20](../Fuentes/Texto/Lec15-es.md#s20))

<a id="proof"></a>

<details>
<summary><b>Demostración (pizarras)</b></summary>

**①** Sea $`\Phi_1(t)`$ otra matriz fundamental, $`\Phi_1(t)=(\varphi_1\ \varphi_2\ \dots\ \varphi_n)`$ (las columnas $`\Phi_1`$ son soluciones del sistema). Por el [teorema 4.2.4](<Teorema de la solución general de un sistema lineal homogéneo.md>) $`\exists\,c_1,\dots,c_n\in\mathbb{R}^n`$ tales que $`\varphi_1=\Phi c_1`$, $`\varphi_2=\Phi c_2`$, …, $`\varphi_n=\Phi c_n`$. Pero entonces
```math
\Phi_1=(\Phi c_1\ \ \Phi c_2\ \dots\ \Phi c_n)=\Phi\cdot\tilde C,\qquad\underbrace{\det\Phi_1}_{\neq0}=\underbrace{\det\Phi}_{\neq0}\cdot\det\tilde C\ \Rightarrow\ \det\tilde C\neq0.
```
([L15, diap. 21](../Fuentes/Texto/Lec15-es.md#s21))

$`\Rightarrow`$ obtenemos que toda matriz fundamental $`\Phi_1`$ puede escribirse como $`\Phi_1=\Phi\cdot\tilde C`$.

**②** Recíprocamente: consideremos la matriz $`\Phi(t)\cdot\mathbb{A}`$, donde $`\det\mathbb{A}\neq0`$, $`\mathbb{A}`$ es una matriz constante $`(n\times n)`$ $`\Rightarrow`$ cada columna de $`\Phi(t)\cdot\mathbb{A}`$ es combinación lineal de soluciones;
```math
\det(\Phi\mathbb{A})=\underbrace{\det\Phi}_{\neq0}\cdot\underbrace{\det\mathbb{A}}_{\neq0}\ \Rightarrow\ \det(\Phi\mathbb{A})\neq0\ \Rightarrow\ \Phi\mathbb{A}\ \text{es una matriz fundamental.}\ ∎
```
([L15, diap. 22](../Fuentes/Texto/Lec15-es.md#s22))

</details>
