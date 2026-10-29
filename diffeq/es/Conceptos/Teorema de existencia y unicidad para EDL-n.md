---
id: linear-ode-n-existence-uniqueness
type: theorem
aliases: [teorema 3.1.1, reducción de una EDL-n a un sistema]
tags: [ode/linear-n]
sources: ["[[Lec08.pdf#page=6]]", "[[Lec08-es#^s6]]", "[[Lec11b.pdf#page=8]]", "[[Lec11b-es#^s8]]", "[[Lec11b.pdf#page=9]]", "[[Lec11b-es#^s9]]", "[[Lec11b.pdf#page=10]]", "[[Lec11b-es#^s10]]", "[[Lec11b.pdf#page=11]]", "[[Lec11b-es#^s11]]"]
prereqs: ["[[Problema de Cauchy para una EDL-n]]", "[[Reducción de una EDO de orden m a un sistema normal]]", "[[Teorema de Picard]]", "[[Teorema de existencia y unicidad]]"]
used_in: ["[[Teorema de las propiedades del wronskiano]]", "[[Teorema de existencia de un sistema fundamental]]", "[[Teorema de la solución general de una EDLH-n]]", "[[Fórmula de Ostrogradski–Liouville]]"]
status: verified
---
# Teorema de existencia y unicidad para EDL-n

> [!theorem] Teorema 3.1.1
> 1. $\forall(t_0,x_0,x_0',\dots,x_0^{(n-1)})\in(a,b)\times\mathbb{R}^n$ existe una solución del problema de Cauchy definida en $(a,b)$;
> 2. Dos soluciones del problema de Cauchy con los mismos datos iniciales coinciden.
>
> ([[Lec11b.pdf#page=8|L11b, diap. 8]])

^thm

> [!proof]- Demostración (pizarras)
> **①** $x^{(n)}+p_1(t)x^{(n-1)}+\dots+p_n(t)x=q(t)$ $(*)$;
> $$
> y=\begin{pmatrix}y_1\\ \vdots\\ y_n\end{pmatrix},\qquad
> \begin{cases}\dfrac{dy_1}{dt}=y_2\\ \dfrac{dy_2}{dt}=y_3\\ \quad\vdots\\ \dfrac{dy_{n-1}}{dt}=y_n\\ \dfrac{dy_n}{dt}=-p_n(t)y_1-\dots-p_1(t)y_n+q(t)\end{cases}
> $$
> (en la última ecuación la pizarra tiene $-p_n(t)y_n$ ⟦T-L11bP09⟧);
> $$
> (**)\quad\frac{dy}{dt}=\mathbb{P}(t)y+\mathbb{Q}(t),\qquad
> \mathbb{P}(t)=\begin{pmatrix}0&1&0&\dots&0\\ 0&0&1&&\\ \vdots&\vdots&&\ddots&\\ 0&&&&1\\ -p_n&-p_{n-1}&&\dots&-p_1\end{pmatrix},\qquad
> \mathbb{Q}(t)=\begin{pmatrix}0\\ \vdots\\ 0\\ q(t)\end{pmatrix}.
> $$
> ([[Lec11b.pdf#page=9|L11b, diap. 9]])
>
> **②** $x(t)$ es solución de la ecuación $(*)$ $\Rightarrow$ $y(t)=(x(t),x'(t),\dots,x^{(n-1)}(t))^T$ es solución del sistema $(**)$; $Y(t)=(y_1(t),\dots,y_n(t))^T$ es solución del sistema $(**)$ $\Rightarrow$ $x(t)=y_1(t)$, $x'(t)=y_2(t)$, …, $x^{(n-1)}(t)=y_n(t)$ $\Downarrow$ $x(t)=y_1(t)$ es solución de la ecuación $(*)$. ([[Lec11b.pdf#page=10|L11b, diap. 10]])
>
> **③** Comprobemos que el sistema $(**)$ cumple las condiciones del teorema de Picard y del teorema de unicidad para sistemas: $\dfrac{dy}{dt}=\mathbb{P}(t)\cdot y+\mathbb{Q}(t)$; $\mathbb{P},\mathbb{Q}\in C((a,b))$ $\Rightarrow$ $f(t,y)=\mathbb{P}(t)y+\mathbb{Q}(t)$ $\Rightarrow$ $f(t,y)\in C((a,b)\times\mathbb{R}^n)$;
> $\dfrac{dy}{dt}=f(t,y)$, $f\in C(G)$ $\Rightarrow$ $\exists$ una solución del problema de Cauchy; $\dfrac{\partial f}{\partial y}=\mathbb{P}(t)\in C(G)$ $\Rightarrow$ se cumple la condición del teorema de unicidad para sistemas. ∎ ([[Lec11b.pdf#page=11|L11b, diap. 11]])

^proof

> [!warning] ⟦T-L11bP09⟧ El coeficiente de $y_n$ (corrección aceptada, marcada)
> En la pizarra: $\dfrac{dy_n}{dt}=-p_n(t)y_1-\dots-p_n(t)y_n+q(t)$; según la última fila de la matriz $\mathbb{P}(t)$ en la misma pizarra ($-p_n,-p_{n-1},\dots,-p_1$), es $-p_1(t)y_n$. ([[Lec11b.pdf#page=9|L11b, diap. 9]])

> [!gap] La existencia precisamente en $(a,b)$ no se demuestra en las diapositivas
> El punto 1 del teorema afirma la existencia de solución en todo $(a,b)$, mientras que la demostración remite al teorema de Picard, que da una solución solo en el intervalo $[t_0-h,t_0+h]$ ([[Lec08.pdf#page=6|L8, diap. 6]]). El paso a todo el intervalo $(a,b)$ no se justifica en las diapositivas.
