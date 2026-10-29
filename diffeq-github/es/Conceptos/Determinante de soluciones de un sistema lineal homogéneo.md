---
id: system-wronskian
type: definition
status: verified
tags:
- ode/linear-systems
---
# Determinante de soluciones de un sistema lineal homogéneo

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Determinante de soluciones de un sistema lineal homogéneo.md`](<../../../diffeq/es/Conceptos/Determinante de soluciones de un sistema lineal homogéneo.md>). Edite la fuente, no este archivo.

<a id="def"></a>

> **Definición 4.2.2**
>
> Sean $`x_1(t),\dots,x_n(t)`$ soluciones de un sistema lineal homogéneo en $`\mathbb{R}^n`$.
> ```math
> W(t):=\det(x_1(t),\dots,x_n(t)).
> ```
> ([L15, diap. 11](../Fuentes/Texto/Lec15-es.md#s11))

> [!WARNING]
> **Observación en la pizarra: «¡¡¡No confundir!!!»**
>
> - Para la ecuación $`x^{(n)}+p_1(t)x^{(n-1)}+\dots+p_n(t)x=0`$ — el **wronskiano** $`\mathcal W(t)=\begin{vmatrix}x_1(t)&\dots&x_n(t)\\ x_1'(t)&\dots&x_n'(t)\\ \dots&\dots&\dots\\ x_1^{(n-1)}(t)&\dots&x_n^{(n-1)}(t)\end{vmatrix}`$.
> - Para el sistema $`\dfrac{dx}{dt}=\mathbb{P}(t)x`$, $`x=x(t)\in\mathbb{R}^n`$: $`W(t)=|x_1(t)\ x_2(t)\ \dots\ x_n(t)|`$ — el determinante formado por las columnas solución $`x_i(t)=(x_{i1}(t),\dots,x_{in}(t))^T`$.
>
> ([L15, diap. 12](../Fuentes/Texto/Lec15-es.md#s12))
