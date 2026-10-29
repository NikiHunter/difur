---
id: lagrange-theorem
type: theorem
aliases: [Theorem 3.4.2, variation of arbitrary constants (justification)]
tags: [ode/linear-inhomogeneous]
sources: ["[[Lec14.pdf#page=7]]", "[[Lec14-en#^s7]]", "[[Lec14.pdf#page=8]]", "[[Lec14-en#^s8]]", "[[Lec14.pdf#page=9]]", "[[Lec14-en#^s9]]"]
prereqs: ["[[Inhomogeneous linear equation of order n]]", "[[Fundamental system of solutions]]"]
used_in: ["[[Lagrange's method]]"]
status: verified
---
# Theorem justifying Lagrange's method

Let $y_1,\dots,y_n$ be an FSS of the homogeneous linear equation (3.4.2). ([[Lec14.pdf#page=7|L14, sl. 7]])

> [!theorem] Theorem 3.4.2
> Let the functions $\alpha_1(t),\dots,\alpha_n(t)\in C^1(a,b)$ satisfy the system of equations
> $$
> \begin{cases}\alpha_1'y_1+\dots+\alpha_n'(t)y_n=0\\ \alpha_1'y_1'+\dots+\alpha_n'(t)y_n'=0\\ \dots\dots\dots\dots\dots\dots\dots\dots\\ \alpha_1'y_1^{(n-2)}+\dots+\alpha_n'(t)y_n^{(n-2)}=0\\ \alpha_1'y_1^{(n-1)}+\dots+\alpha_n'(t)y_n^{(n-1)}=q\end{cases}
> $$
> (handwritten note: $\alpha_1'=\alpha_1'(t)$).
>
> Then the function $\psi=\alpha_1y_1+\dots+\alpha_ny_n$ is a solution of equation (3.4.1). ([[Lec14.pdf#page=7|L14, sl. 7]])

^thm

> [!proof]- Proof (boards)
> We show that $\psi=\alpha_1(t)y_1(t)+\dots+\alpha_n(t)y_n(t)$ is a solution of (3.4.1):
> $$
> \psi'=\alpha_1y_1'+\dots+\alpha_ny_n'+\underbrace{\alpha_1'y_1+\dots+\alpha_n'y_n}_{=0\ \text{by the hypothesis of Theorem 3.4.2}},
> $$
> $$
> \psi''=\alpha_1y_1''+\dots+\alpha_ny_n''+\underbrace{\alpha_1'y_1'+\dots+\alpha_n'y_n'}_{=0},\qquad\dots\dots,
> $$
> $$
> \psi^{(n)}=\alpha_1y_1^{(n)}+\dots+\alpha_ny_n^{(n)}+\underbrace{\alpha_1'y_1^{(n-1)}+\dots+\alpha_n'y_n^{(n-1)}}_{=q(t)}.
> $$
> Substitute $\psi$ into the equation: $\psi^{(n)}+p_1(t)\psi^{(n-1)}+\dots+p_n(t)\psi=$ ([[Lec14.pdf#page=8|L14, sl. 8]])
> $$
> =\alpha_1\underbrace{\bigl(y_1^{(n)}+p_1(t)y_1^{(n-1)}+\dots+p_n(t)y_1\bigr)}_{=0}+\alpha_2\underbrace{(\dots\dots)}_{=0}+\dots+\alpha_n\underbrace{(\dots\dots)}_{=0}+q(t)=q(t).\ ∎
> $$
> ([[Lec14.pdf#page=9|L14, sl. 9]])

^proof
