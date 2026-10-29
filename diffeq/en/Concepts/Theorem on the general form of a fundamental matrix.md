---
id: fundamental-matrix-general-form
type: theorem
aliases: [Theorem 4.2.5, "Φ(t)A"]
tags: [ode/linear-systems]
sources: ["[[Lec15.pdf#page=20]]", "[[Lec15-en#^s20]]", "[[Lec15.pdf#page=21]]", "[[Lec15-en#^s21]]", "[[Lec15.pdf#page=22]]", "[[Lec15-en#^s22]]"]
prereqs: ["[[Fundamental matrix]]", "[[Theorem on the general solution of a homogeneous linear system]]"]
used_in: ["[[Euler's method for linear systems]]"]
status: verified
---
# Theorem on the general form of a fundamental matrix

> [!theorem] Theorem 4.2.5
> Let $\Phi(t)$ be a fundamental matrix. The set of all fundamental matrices coincides with the set of matrices of the form
> $$
> \{\Phi(t)\mathbb{A}:\ \mathbb{A}\ \text{is a constant matrix of size}\ (n\times n),\ \det\mathbb{A}\neq0\}.
> $$
> ([[Lec15.pdf#page=20|L15, sl. 20]])

^thm

> [!proof]- Proof (boards)
> **①** Let $\Phi_1(t)$ be another fundamental matrix, $\Phi_1(t)=(\varphi_1\ \varphi_2\ \dots\ \varphi_n)$ (the columns $\Phi_1$ are solutions of the system). By [[Theorem on the general solution of a homogeneous linear system|Theorem 4.2.4]] $\exists\,c_1,\dots,c_n\in\mathbb{R}^n$ such that $\varphi_1=\Phi c_1$, $\varphi_2=\Phi c_2$, …, $\varphi_n=\Phi c_n$. But then
> $$
> \Phi_1=(\Phi c_1\ \ \Phi c_2\ \dots\ \Phi c_n)=\Phi\cdot\tilde C,\qquad\underbrace{\det\Phi_1}_{\neq0}=\underbrace{\det\Phi}_{\neq0}\cdot\det\tilde C\ \Rightarrow\ \det\tilde C\neq0.
> $$
> ([[Lec15.pdf#page=21|L15, sl. 21]])
>
> $\Rightarrow$ we get that every fundamental matrix $\Phi_1$ can be written as $\Phi_1=\Phi\cdot\tilde C$.
>
> **②** Conversely: consider the matrix $\Phi(t)\cdot\mathbb{A}$, where $\det\mathbb{A}\neq0$, $\mathbb{A}$ is a constant $(n\times n)$ matrix $\Rightarrow$ each column of $\Phi(t)\cdot\mathbb{A}$ is a linear combination of solutions;
> $$
> \det(\Phi\mathbb{A})=\underbrace{\det\Phi}_{\neq0}\cdot\underbrace{\det\mathbb{A}}_{\neq0}\ \Rightarrow\ \det(\Phi\mathbb{A})\neq0\ \Rightarrow\ \Phi\mathbb{A}\ \text{is a fundamental matrix.}\ ∎
> $$
> ([[Lec15.pdf#page=22|L15, sl. 22]])

^proof
