---
id: inhomogeneous-general-solution
type: theorem
aliases: [Theorem 3.4.1, general solution of an inhomogeneous equation of order n]
tags: [ode/linear-inhomogeneous]
sources: ["[[Lec14.pdf#page=5]]", "[[Lec14-en#^s5]]", "[[Lec14.pdf#page=6]]", "[[Lec14-en#^s6]]"]
prereqs: ["[[Inhomogeneous linear equation of order n]]", "[[Theorem on the general solution of an HLDE-n]]"]
used_in: ["[[Lagrange's method]]"]
status: verified
---
# Theorem on the general solution of an ILDE-n

> [!theorem] Theorem 3.4.1
> Let $y_1,\dots,y_n$ be an FSS of the homogeneous linear equation (3.4.2), and let $\psi(t)$ be some particular solution of equation (3.4.1).
>
> Then for every solution $x(t)$ of equation (3.4.1) there is a unique set of constants $c_1,\dots,c_n$ such that
> $$
> x(t)=\psi(t)+c_1y_1(t)+\dots+c_ny_n(t).
> $$
> ([[Lec14.pdf#page=5|L14, sl. 5]])

^thm

> [!proof]- Proof (board)
> $\psi$ is a particular solution, i.e.
> $$
> \psi^{(n)}+p_1\psi^{(n-1)}+\dots+p_n\psi=q\qquad(*)
> $$
> Consider one more solution $x=x(t)$:
> $$
> x^{(n)}+p_1x^{(n-1)}+\dots+p_nx=q\qquad(**)
> $$
> $$
> (**)-(*)=(x-\psi)^{(n)}+p_1(x-\psi)^{(n-1)}+\dots+p_n(x-\psi)=0
> $$
> $\Rightarrow$ $(x-\psi)$ is a solution of the homogeneous equation (3.4.2). By the [[Theorem on the general solution of an HLDE-n|theorem on the general solution of an HLDE-$n$]] $\Rightarrow$ $\exists$ a unique set $c_1,c_2,\dots,c_n$:
> $$
> x-\psi\equiv c_1y_1+c_2y_2+\dots+c_ny_n.\ ∎
> $$
> ([[Lec14.pdf#page=6|L14, sl. 6]])

^proof
