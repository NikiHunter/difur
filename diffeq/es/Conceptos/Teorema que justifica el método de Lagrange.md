---
id: lagrange-theorem
type: theorem
aliases: [teorema 3.4.2, variación de las constantes arbitrarias (justificación)]
tags: [ode/linear-inhomogeneous]
sources: ["[[Lec14.pdf#page=7]]", "[[Lec14-es#^s7]]", "[[Lec14.pdf#page=8]]", "[[Lec14-es#^s8]]", "[[Lec14.pdf#page=9]]", "[[Lec14-es#^s9]]"]
prereqs: ["[[Ecuación lineal no homogénea de orden n]]", "[[Sistema fundamental de soluciones]]"]
used_in: ["[[Método de Lagrange]]"]
status: verified
---
# Teorema que justifica el método de Lagrange

Sea $y_1,\dots,y_n$ un SFS de la ecuación lineal homogénea (3.4.2). ([[Lec14.pdf#page=7|L14, diap. 7]])

> [!theorem] Teorema 3.4.2
> Supongamos que las funciones $\alpha_1(t),\dots,\alpha_n(t)\in C^1(a,b)$ satisfacen el sistema de ecuaciones
> $$
> \begin{cases}\alpha_1'y_1+\dots+\alpha_n'(t)y_n=0\\ \alpha_1'y_1'+\dots+\alpha_n'(t)y_n'=0\\ \dots\dots\dots\dots\dots\dots\dots\dots\\ \alpha_1'y_1^{(n-2)}+\dots+\alpha_n'(t)y_n^{(n-2)}=0\\ \alpha_1'y_1^{(n-1)}+\dots+\alpha_n'(t)y_n^{(n-1)}=q\end{cases}
> $$
> (anotación manuscrita: $\alpha_1'=\alpha_1'(t)$).
>
> Entonces la función $\psi=\alpha_1y_1+\dots+\alpha_ny_n$ es solución de la ecuación (3.4.1). ([[Lec14.pdf#page=7|L14, diap. 7]])

^thm

> [!proof]- Demostración (pizarras)
> Mostremos que $\psi=\alpha_1(t)y_1(t)+\dots+\alpha_n(t)y_n(t)$ es solución de (3.4.1):
> $$
> \psi'=\alpha_1y_1'+\dots+\alpha_ny_n'+\underbrace{\alpha_1'y_1+\dots+\alpha_n'y_n}_{=0\ \text{por la hipótesis del teorema 3.4.2}},
> $$
> $$
> \psi''=\alpha_1y_1''+\dots+\alpha_ny_n''+\underbrace{\alpha_1'y_1'+\dots+\alpha_n'y_n'}_{=0},\qquad\dots\dots,
> $$
> $$
> \psi^{(n)}=\alpha_1y_1^{(n)}+\dots+\alpha_ny_n^{(n)}+\underbrace{\alpha_1'y_1^{(n-1)}+\dots+\alpha_n'y_n^{(n-1)}}_{=q(t)}.
> $$
> Sustituimos $\psi$ en la ecuación: $\psi^{(n)}+p_1(t)\psi^{(n-1)}+\dots+p_n(t)\psi=$ ([[Lec14.pdf#page=8|L14, diap. 8]])
> $$
> =\alpha_1\underbrace{\bigl(y_1^{(n)}+p_1(t)y_1^{(n-1)}+\dots+p_n(t)y_1\bigr)}_{=0}+\alpha_2\underbrace{(\dots\dots)}_{=0}+\dots+\alpha_n\underbrace{(\dots\dots)}_{=0}+q(t)=q(t).\ ∎
> $$
> ([[Lec14.pdf#page=9|L14, diap. 9]])

^proof
