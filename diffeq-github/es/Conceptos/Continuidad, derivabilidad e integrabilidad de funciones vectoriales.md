---
id: vector-functions
type: definition
status: verified
tags:
- ode/normal-systems
---
# Continuidad, derivabilidad e integrabilidad de funciones vectoriales

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Continuidad, derivabilidad e integrabilidad de funciones vectoriales.md`](<../../../diffeq/es/Conceptos/Continuidad, derivabilidad e integrabilidad de funciones vectoriales.md>). Edite la fuente, no este archivo.

<a id="def"></a>

> **Definición 2.2.1**
>
> Sea $`x_i:\mathbb{R}\to\mathbb{R}`$,
> ```math
> x(t)=\begin{pmatrix}x_1(t)\\ \vdots\\ x_m(t)\end{pmatrix},\qquad
> \frac{dx}{dt}=\begin{pmatrix}\dfrac{dx_1}{dt}\\ \vdots\\ \dfrac{dx_m}{dt}\end{pmatrix},\qquad
> \int_a^bx(t)dt=\begin{pmatrix}\int_a^bx_1(t)dt\\ \vdots\\ \int_a^bx_m(t)dt\end{pmatrix}.
> ```
> $`x(t)`$ es continua si para $`\forall i=1,\dots,m`$ las funciones $`x_i(t)`$ son continuas. $`x(t)`$ es derivable si para $`\forall i=1,\dots,m`$ las funciones $`x_i(t)`$ son derivables. ([L6, diap. 13](../Fuentes/Texto/Lec06-es.md#s13))

La integral por componentes de una función vectorial aparece también en el lema 2.4.1 (anotación manuscrita: $`\int_{t_0}^tf\,ds=\Bigl(\int_{t_0}^tf_1ds,\dots,\int_{t_0}^tf_nds\Bigr)^T`$). ([L8, diap. 5](../Fuentes/Texto/Lec08-es.md#s5))
