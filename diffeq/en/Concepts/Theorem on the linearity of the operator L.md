---
id: operator-l-linearity
type: theorem
aliases: [Theorem 3.2.1, Corollary 3.2.1, properties of the operator L, the solutions of an HLDE-n form a linear space]
tags: [ode/linear-homogeneous]
sources: ["[[Lec12.pdf#page=5]]", "[[Lec12-en#^s5]]"]
prereqs: ["[[Homogeneous linear equation of order n]]"]
used_in: ["[[Theorem on properties of the Wronskian]]", "[[Theorem on the general solution of an HLDE-n]]"]
status: verified
---
# Theorem on the linearity of the operator L

> [!theorem] Theorem 3.2.1
> $L$ is a linear operator.
>
> Handwritten insertion: $x_1=x_1(t)\in C^n(a,b)$, $x_2=x_2(t)\in C^n(a,b)$, $\alpha\in\mathbb{R}$:
> $$
> \begin{cases}L(x_1+x_2)=L(x_1)+L(x_2)\\ L(\alpha x_1)=\alpha L(x_1)\end{cases}
> $$
> ([[Lec12.pdf#page=5|L12, sl. 5]])

^thm

> [!theorem] Corollary 3.2.1
> The set of solutions of an HLDE-$n$ is a linear space. ([[Lec12.pdf#page=5|L12, sl. 5]])

^cor

> [!tip] Remark (slide)
> Let $x_1,\dots,x_l$ be solutions of the HLDE-$n$, $c_1,\dots,c_l\in\mathbb{R}$. Then $c_1x_1+\dots+c_lx_l$ is also a solution of the HLDE-$n$. ([[Lec12.pdf#page=5|L12, sl. 5]])

> [!gap] The slides do not give a proof of Theorem 3.2.1
> The handwritten insertion only spells out what “linear operator” means.
