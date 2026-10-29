---
id: linear-ode-n-existence-uniqueness
type: theorem
status: verified
tags:
- ode/linear-n
---
# Teorema de existencia y unicidad para EDL-n

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Teorema de existencia y unicidad para EDL-n.md`](<../../../diffeq/es/Conceptos/Teorema de existencia y unicidad para EDL-n.md>). Edite la fuente, no este archivo.

<a id="thm"></a>

> **Teorema 3.1.1**
>
> 1. $`\forall(t_0,x_0,x_0',\dots,x_0^{(n-1)})\in(a,b)\times\mathbb{R}^n`$ existe una solución del problema de Cauchy definida en $`(a,b)`$;
> 2. Dos soluciones del problema de Cauchy con los mismos datos iniciales coinciden.
>
> ([L11b, diap. 8](../Fuentes/Texto/Lec11b-es.md#s8))

<a id="proof"></a>

<details>
<summary><b>Demostración (pizarras)</b></summary>

**①** $`x^{(n)}+p_1(t)x^{(n-1)}+\dots+p_n(t)x=q(t)`$ $`(*)`$;
```math
y=\begin{pmatrix}y_1\\ \vdots\\ y_n\end{pmatrix},\qquad
\begin{cases}\dfrac{dy_1}{dt}=y_2\\ \dfrac{dy_2}{dt}=y_3\\ \quad\vdots\\ \dfrac{dy_{n-1}}{dt}=y_n\\ \dfrac{dy_n}{dt}=-p_n(t)y_1-\dots-p_1(t)y_n+q(t)\end{cases}
```
(en la última ecuación la pizarra tiene $`-p_n(t)y_n`$ ⟦T-L11bP09⟧);
```math
(**)\quad\frac{dy}{dt}=\mathbb{P}(t)y+\mathbb{Q}(t),\qquad
\mathbb{P}(t)=\begin{pmatrix}0&1&0&\dots&0\\ 0&0&1&&\\ \vdots&\vdots&&\ddots&\\ 0&&&&1\\ -p_n&-p_{n-1}&&\dots&-p_1\end{pmatrix},\qquad
\mathbb{Q}(t)=\begin{pmatrix}0\\ \vdots\\ 0\\ q(t)\end{pmatrix}.
```
([L11b, diap. 9](../Fuentes/Texto/Lec11b-es.md#s9))

**②** $`x(t)`$ es solución de la ecuación $`(*)`$ $`\Rightarrow`$ $`y(t)=(x(t),x'(t),\dots,x^{(n-1)}(t))^T`$ es solución del sistema $`(**)`$; $`Y(t)=(y_1(t),\dots,y_n(t))^T`$ es solución del sistema $`(**)`$ $`\Rightarrow`$ $`x(t)=y_1(t)`$, $`x'(t)=y_2(t)`$, …, $`x^{(n-1)}(t)=y_n(t)`$ $`\Downarrow`$ $`x(t)=y_1(t)`$ es solución de la ecuación $`(*)`$. ([L11b, diap. 10](../Fuentes/Texto/Lec11b-es.md#s10))

**③** Comprobemos que el sistema $`(**)`$ cumple las condiciones del teorema de Picard y del teorema de unicidad para sistemas: $`\dfrac{dy}{dt}=\mathbb{P}(t)\cdot y+\mathbb{Q}(t)`$; $`\mathbb{P},\mathbb{Q}\in C((a,b))`$ $`\Rightarrow`$ $`f(t,y)=\mathbb{P}(t)y+\mathbb{Q}(t)`$ $`\Rightarrow`$ $`f(t,y)\in C((a,b)\times\mathbb{R}^n)`$;
$`\dfrac{dy}{dt}=f(t,y)`$, $`f\in C(G)`$ $`\Rightarrow`$ $`\exists`$ una solución del problema de Cauchy; $`\dfrac{\partial f}{\partial y}=\mathbb{P}(t)\in C(G)`$ $`\Rightarrow`$ se cumple la condición del teorema de unicidad para sistemas. ∎ ([L11b, diap. 11](../Fuentes/Texto/Lec11b-es.md#s11))

</details>

> [!WARNING]
> **⟦T-L11bP09⟧ El coeficiente de $`y_n`$ (corrección aceptada, marcada)**
>
> En la pizarra: $`\dfrac{dy_n}{dt}=-p_n(t)y_1-\dots-p_n(t)y_n+q(t)`$; según la última fila de la matriz $`\mathbb{P}(t)`$ en la misma pizarra ($`-p_n,-p_{n-1},\dots,-p_1`$), es $`-p_1(t)y_n`$. ([L11b, diap. 9](../Fuentes/Texto/Lec11b-es.md#s9))

> [!IMPORTANT]
> **La existencia precisamente en $`(a,b)`$ no se demuestra en las diapositivas**
>
> El punto 1 del teorema afirma la existencia de solución en todo $`(a,b)`$, mientras que la demostración remite al teorema de Picard, que da una solución solo en el intervalo $`[t_0-h,t_0+h]`$ ([L8, diap. 6](../Fuentes/Texto/Lec08-es.md#s6)). El paso a todo el intervalo $`(a,b)`$ no se justifica en las diapositivas.
