---
id: system-wronskian
type: definition
aliases: [Definition 4.2.2, "W(t) = det(x1(t), ..., xn(t))", Wronskian of a system]
tags: [ode/linear-systems]
sources: ["[[Lec15.pdf#page=11]]", "[[Lec15-en#^s11]]", "[[Lec15.pdf#page=12]]", "[[Lec15-en#^s12]]"]
prereqs: ["[[Homogeneous linear system]]", "[[Wronskian]]"]
used_in: ["[[Theorem on properties of solutions of a homogeneous linear system]]", "[[Ostrogradsky–Liouville formula]]"]
status: verified
---
# Determinant of solutions of a homogeneous linear system

> [!definition] Definition 4.2.2
> Let $x_1(t),\dots,x_n(t)$ be solutions of a homogeneous linear system in $\mathbb{R}^n$.
> $$
> W(t):=\det(x_1(t),\dots,x_n(t)).
> $$
> ([[Lec15.pdf#page=11|L15, sl. 11]])

^def

> [!warning] Remark on the board: “Do not confuse!!!”
> - For the equation $x^{(n)}+p_1(t)x^{(n-1)}+\dots+p_n(t)x=0$ — the **Wronskian** $\mathcal W(t)=\begin{vmatrix}x_1(t)&\dots&x_n(t)\\ x_1'(t)&\dots&x_n'(t)\\ \dots&\dots&\dots\\ x_1^{(n-1)}(t)&\dots&x_n^{(n-1)}(t)\end{vmatrix}$.
> - For the system $\dfrac{dx}{dt}=\mathbb{P}(t)x$, $x=x(t)\in\mathbb{R}^n$: $W(t)=|x_1(t)\ x_2(t)\ \dots\ x_n(t)|$ — the determinant of the solution columns $x_i(t)=(x_{i1}(t),\dots,x_{in}(t))^T$.
>
> ([[Lec15.pdf#page=12|L15, sl. 12]])
