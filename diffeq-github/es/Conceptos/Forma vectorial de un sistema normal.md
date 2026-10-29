---
id: normal-system-vector-form
type: definition
status: verified
tags:
- ode/normal-systems
---
# Forma vectorial de un sistema normal

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Forma vectorial de un sistema normal.md`](<../../../diffeq/es/Conceptos/Forma vectorial de un sistema normal.md>). Edite la fuente, no este archivo.

<a id="def"></a>

> **Forma vectorial (diapositiva)**
>
> Sean $`G\subset\mathbb{R}^{m+1}_{t,x_1,\dots,x_m}`$ y $`f_i:G\to\mathbb{R}`$, $`i=1,\dots,m`$. Consideremos el sistema normal
> ```math
> \begin{cases}\dfrac{dx_1}{dt}=f_1(t,x_1,\dots,x_m)\\ \qquad\vdots\\ \dfrac{dx_m}{dt}=f_m(t,x_1,\dots,x_m)\end{cases}
> ```
> y las funciones vectoriales $`x(t)=\begin{pmatrix}x_1(t)\\ \vdots\\ x_m(t)\end{pmatrix}\in\mathbb{R}^m`$ y $`f=\begin{pmatrix}f_1\\ \vdots\\ f_m\end{pmatrix}:G\to\mathbb{R}^m`$. Entonces
> ```math
> \boxed{\frac{dx}{dt}=f(t,x)}
> ```
> es la forma vectorial del sistema normal. ([L6, diap. 14](../Fuentes/Texto/Lec06-es.md#s14))

Vectores: $`x=\begin{pmatrix}x_1\\ \vdots\\ x_m\end{pmatrix}\in\mathbb{R}^m`$ (inicio del §2 «Forma vectorial del sistema normal»; normas — [Normas vectoriales](<Normas vectoriales.md>), [Norma matricial](<Norma matricial.md>)). ([L6, diap. 10](../Fuentes/Texto/Lec06-es.md#s10))
