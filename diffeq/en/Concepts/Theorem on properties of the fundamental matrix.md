---
id: fundamental-matrix-equation
type: theorem
aliases: [Theorem 4.2.6, "dΦ/dt = P(t)Φ"]
tags: [ode/linear-systems]
sources: ["[[Lec15.pdf#page=23]]", "[[Lec15-en#^s23]]", "[[Lec16.pdf#page=5]]", "[[Lec16-en#^s5]]"]
prereqs: ["[[Fundamental matrix]]"]
used_in: ["[[Lagrange's method for linear systems]]"]
status: verified
---
# Theorem on properties of the fundamental matrix

Handwritten insertion: $\dfrac{dx}{dt}=\mathbb{P}(t)x$, $x=x(t)\in\mathbb{R}^n$. ([[Lec15.pdf#page=23|L15, sl. 23]])

> [!theorem] Theorem 4.2.6
> $\Phi$ is a fundamental matrix $\quad\Rightarrow\quad\dfrac{d\Phi}{dt}=\mathbb{P}(t)\Phi$. ([[Lec15.pdf#page=23|L15, sl. 23]])

^thm

> [!proof]- Proof (handwritten, on the slide)
> Let $\Phi=(\varphi_1,\varphi_2,\dots,\varphi_n)$:
> $$
> \frac{d\Phi}{dt}=\Bigl(\frac{d\varphi_1}{dt}\ \ \frac{d\varphi_2}{dt}\ \dots\ \frac{d\varphi_n}{dt}\Bigr)=(\mathbb{P}(t)\varphi_1\ \ \mathbb{P}(t)\varphi_2\ \dots\ \mathbb{P}(t)\varphi_n)=\mathbb{P}(t)\Phi.\ ∎
> $$
> ([[Lec15.pdf#page=23|L15, sl. 23]])

^proof

One more property of the fundamental matrix is [[Ostrogradsky–Liouville formula]] for $W(t)=\det\Phi(t)$ (§5, lecture 16). ([[Lec16.pdf#page=5|L16, sl. 5]])
