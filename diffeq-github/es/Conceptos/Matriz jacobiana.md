---
id: jacobian-matrix
type: definition
status: verified
tags:
- ode/lipschitz
---
# Matriz jacobiana

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Matriz jacobiana.md`](<../../../diffeq/es/Conceptos/Matriz jacobiana.md>). Edite la fuente, no este archivo.

<a id="def"></a>

> **Recordatorio (pizarra)**
>
> $`f:G\subset\mathbb{R}^{m+1}_{t,x}\mapsto\mathbb{R}^m`$, $`f=\begin{pmatrix}f_1\\ \vdots\\ f_m\end{pmatrix}`$;
> ```math
> \frac{\partial f_1}{\partial x_1}=\lim_{h\to0}\frac{f_1(t,x_1+h,x_2,\dots,x_m)-f_1(t,x_1,x_2,\dots,x_m)}{h},\qquad
> \frac{\partial f}{\partial x_1}=\begin{pmatrix}\dfrac{\partial f_1}{\partial x_1}\\ \vdots\\ \dfrac{\partial f_m}{\partial x_1}\end{pmatrix};
> ```
> ```math
> \frac{\partial f}{\partial x}=\begin{pmatrix}\dfrac{\partial f_1}{\partial x_1}&\dots&\dfrac{\partial f_1}{\partial x_m}\\ \dots&\dots&\dots\\ \dfrac{\partial f_m}{\partial x_1}&\dots&\dfrac{\partial f_m}{\partial x_m}\end{pmatrix}\ \text{— matriz jacobiana (jacobiano).}
> ```
> $`\dfrac{\partial f}{\partial x}\in C(G)`$ si $`\forall`$ elemento de la matriz $`\dfrac{\partial f}{\partial x}`$ es continuo. ([L7, diap. 6](../Fuentes/Texto/Lec07-es.md#s6))

> [!WARNING]
> **⟦U-L07P06⟧ Orientación de la página**
>
> En la parte 1 la página figura como invertida. En la revisión de la etapa 2 se mostró en orientación normal; lo anterior está cotejado con la imagen. ([L7, diap. 6](../Fuentes/Texto/Lec07-es.md#s6))
