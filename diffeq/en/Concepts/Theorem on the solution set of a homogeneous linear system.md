---
id: homogeneous-system-solution-space
type: theorem
aliases: [Theorem 4.2.1, the solutions of a homogeneous system form a linear space]
tags: [ode/linear-systems]
sources: ["[[Lec15.pdf#page=8]]", "[[Lec15-en#^s8]]", "[[Lec15.pdf#page=9]]", "[[Lec15-en#^s9]]"]
prereqs: ["[[Homogeneous linear system]]"]
used_in: ["[[Theorem on properties of solutions of a homogeneous linear system]]"]
status: verified
---
# Theorem on the solution set of a homogeneous linear system

> [!theorem] Theorem 4.2.1
> The set of solutions of a homogeneous linear system is a linear space. ([[Lec15.pdf#page=8|L15, sl. 8]])

^thm

> [!proof]- Proof (board)
> **①** $x(t)$ is a solution of the homogeneous linear system $\dfrac{dx}{dt}=\mathbb{P}(t)x$, $x=(x_1,\dots,x_n)^T$, $\alpha\in\mathbb{R}^1$:
> $$
> \frac{d(\alpha x)}{dt}=\alpha\frac{dx}{dt}=\alpha(\mathbb{P}(t)x)=\mathbb{P}(t)(\alpha x)\ \Rightarrow\ (\alpha x)\ \text{is a solution.}
> $$
> **②** $x_1,x_2$ are solutions of the homogeneous linear system, i.e. $\dfrac{dx_1}{dt}=\mathbb{P}(t)x_1$, $\dfrac{dx_2}{dt}=\mathbb{P}(t)x_2$
> $$
> \Rightarrow\ \frac{d(x_1+x_2)}{dt}=\frac{dx_1}{dt}+\frac{dx_2}{dt}=\mathbb{P}(t)x_1+\mathbb{P}(t)x_2=\mathbb{P}(t)[x_1+x_2]\ \Rightarrow\ (x_1+x_2)\ \text{is a solution.}\ ∎
> $$
> ([[Lec15.pdf#page=9|L15, sl. 9]])

^proof
