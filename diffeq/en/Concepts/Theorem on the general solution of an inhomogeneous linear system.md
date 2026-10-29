---
id: inhomogeneous-system-general-solution
type: theorem
aliases: [Theorem 4.3.1, "x(t) = Φ(t)c + φ(t)"]
tags: [ode/linear-systems]
sources: ["[[Lec15.pdf#page=18]]", "[[Lec15-en#^s18]]", "[[Lec15.pdf#page=24]]", "[[Lec15-en#^s24]]", "[[Lec15.pdf#page=25]]", "[[Lec15-en#^s25]]"]
prereqs: ["[[Inhomogeneous linear system]]", "[[Theorem on the general solution of a homogeneous linear system]]"]
used_in: ["[[Lagrange's method for linear systems]]"]
status: verified
---
# Theorem on the general solution of an inhomogeneous linear system

> [!theorem] Theorem 4.3.1
> Let $\varphi(t)$ be a solution of system (4.3.1), and let $\Phi(t)$ be a fundamental matrix of the homogeneous system (4.3.2).
>
> Then for every solution $x(t)$ of system (4.3.1) *there is a unique* vector $c\in\mathbb{R}^n$ such that
> $$
> x(t)=\Phi(t)c+\varphi(t).
> $$
> ([[Lec15.pdf#page=24|L15, sl. 24]])

^thm

> [!proof]- Proof (board)
> Let $x(t)$ be an arbitrary solution of the inhomogeneous linear system $\dfrac{dx}{dt}=\mathbb{P}(t)x+Q(t)$, and let $\varphi(t)$ be a particular solution of the inhomogeneous linear system $\dfrac{dx}{dt}=\mathbb{P}(t)x+Q(t)$:
> $$
> \left.\begin{array}{l}\dfrac{dx}{dt}=\mathbb{P}(t)x+Q(t)\\[2mm] \dfrac{d\varphi}{dt}=\mathbb{P}(t)\varphi+Q(t)\end{array}\right\}\Rightarrow\ \frac{d(x-\varphi)}{dt}=\mathbb{P}(t)\cdot(x-\varphi)
> \ \Rightarrow\ \exists!\,c\in\mathbb{R}^n:\ x-\varphi=\Phi(t)c.\ ∎
> $$
> ([[Lec15.pdf#page=25|L15, sl. 25]])

^proof

> [!tip] What the last step relies on
> The last implication applies [[Theorem on the general solution of a homogeneous linear system|Theorem 4.2.4]] to the solution $x-\varphi$ of the homogeneous system (the board does not cite it). ([[Lec15.pdf#page=25|L15, sl. 25]], [[Lec15.pdf#page=18|sl. 18]])
