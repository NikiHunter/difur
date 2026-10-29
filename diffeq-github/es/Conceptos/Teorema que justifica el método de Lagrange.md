---
id: lagrange-theorem
type: theorem
status: verified
tags:
- ode/linear-inhomogeneous
---
# Teorema que justifica el método de Lagrange

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Teorema que justifica el método de Lagrange.md`](<../../../diffeq/es/Conceptos/Teorema que justifica el método de Lagrange.md>). Edite la fuente, no este archivo.

Sea $`y_1,\dots,y_n`$ un SFS de la ecuación lineal homogénea (3.4.2). ([L14, diap. 7](../Fuentes/Texto/Lec14-es.md#s7))

<a id="thm"></a>

> **Teorema 3.4.2**
>
> Supongamos que las funciones $`\alpha_1(t),\dots,\alpha_n(t)\in C^1(a,b)`$ satisfacen el sistema de ecuaciones
> ```math
> \begin{cases}\alpha_1'y_1+\dots+\alpha_n'(t)y_n=0\\ \alpha_1'y_1'+\dots+\alpha_n'(t)y_n'=0\\ \dots\dots\dots\dots\dots\dots\dots\dots\\ \alpha_1'y_1^{(n-2)}+\dots+\alpha_n'(t)y_n^{(n-2)}=0\\ \alpha_1'y_1^{(n-1)}+\dots+\alpha_n'(t)y_n^{(n-1)}=q\end{cases}
> ```
> (anotación manuscrita: $`\alpha_1'=\alpha_1'(t)`$).
>
> Entonces la función $`\psi=\alpha_1y_1+\dots+\alpha_ny_n`$ es solución de la ecuación (3.4.1). ([L14, diap. 7](../Fuentes/Texto/Lec14-es.md#s7))

<a id="proof"></a>

<details>
<summary><b>Demostración (pizarras)</b></summary>

Mostremos que $`\psi=\alpha_1(t)y_1(t)+\dots+\alpha_n(t)y_n(t)`$ es solución de (3.4.1):
```math
\psi'=\alpha_1y_1'+\dots+\alpha_ny_n'+\underbrace{\alpha_1'y_1+\dots+\alpha_n'y_n}_{=0\ \text{por la hipótesis del teorema 3.4.2}},
```
```math
\psi''=\alpha_1y_1''+\dots+\alpha_ny_n''+\underbrace{\alpha_1'y_1'+\dots+\alpha_n'y_n'}_{=0},\qquad\dots\dots,
```
```math
\psi^{(n)}=\alpha_1y_1^{(n)}+\dots+\alpha_ny_n^{(n)}+\underbrace{\alpha_1'y_1^{(n-1)}+\dots+\alpha_n'y_n^{(n-1)}}_{=q(t)}.
```
Sustituimos $`\psi`$ en la ecuación: $`\psi^{(n)}+p_1(t)\psi^{(n-1)}+\dots+p_n(t)\psi=`$ ([L14, diap. 8](../Fuentes/Texto/Lec14-es.md#s8))
```math
=\alpha_1\underbrace{\bigl(y_1^{(n)}+p_1(t)y_1^{(n-1)}+\dots+p_n(t)y_1\bigr)}_{=0}+\alpha_2\underbrace{(\dots\dots)}_{=0}+\dots+\alpha_n\underbrace{(\dots\dots)}_{=0}+q(t)=q(t).\ ∎
```
([L14, diap. 9](../Fuentes/Texto/Lec14-es.md#s9))

</details>
