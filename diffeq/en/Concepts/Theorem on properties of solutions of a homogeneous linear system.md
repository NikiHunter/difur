---
id: homogeneous-system-wronskian-theorem
type: theorem
aliases: [Theorem 4.2.2, corollary of Theorem 4.2.2, linear dependence of solutions of a system]
tags: [ode/linear-systems]
sources: ["[[Lec12.pdf#page=12]]", "[[Lec12-en#^s12]]", "[[Lec15.pdf#page=7]]", "[[Lec15-en#^s7]]", "[[Lec15.pdf#page=11]]", "[[Lec15-en#^s11]]", "[[Lec15.pdf#page=13]]", "[[Lec15-en#^s13]]", "[[Lec15.pdf#page=14]]", "[[Lec15-en#^s14]]", "[[Lec15.pdf#page=15]]", "[[Lec15-en#^s15]]"]
prereqs: ["[[Determinant of solutions of a homogeneous linear system]]", "[[Linear dependence of vector functions]]", "[[Existence and uniqueness theorem for linear systems]]", "[[Theorem on the solution set of a homogeneous linear system]]"]
used_in: ["[[Lagrange's method for linear systems]]", "[[Euler's method for linear systems]]", "[[Theorem on existence of a fundamental matrix]]", "[[Theorem on the general solution of a homogeneous linear system]]"]
status: verified
---
# Theorem on properties of solutions of a homogeneous linear system

> [!theorem] Theorem 4.2.2
> The following three statements are equivalent.
> 1. $x_1(t),\dots,x_n(t)$ are linearly dependent on $(a,b)$;
> 2. $W(t)\equiv0$ $\forall t\in(a,b)$;
> 3. $\exists\,t_0\in(a,b)$ such that $W(t_0)=0$.
>
> ([[Lec15.pdf#page=11|L15, sl. 11]])

^thm

> [!theorem] Corollary
> The following three statements are equivalent.
> 1. $x_1(t),\dots,x_n(t)$ are linearly independent on $(a,b)$;
> 2. $W(t)\neq0$ $\forall t\in(a,b)$;
> 3. $\exists\,t_0\in(a,b)$ such that $W(t_0)\neq0$.
>
> ([[Lec15.pdf#page=15|L15, sl. 15]])

^cor

> [!proof]- Proof (boards): ① ⇒ ② ⇒ ③ ⇒ ①, “② ⇒ ③ is obvious”
> Denote by $X(t)=(x_1(t)\ \dots\ x_n(t))$ the matrix with columns $x_i(t)$ (on the board it is denoted $x(t)$ and written as a column — ⟦A-L15P13⟧).
>
> **① ⇒ ②.** $x_1(t),\dots,x_n(t)$ are linearly dependent $\Rightarrow$ $\exists\,C_1,\dots,C_n$: $|C_1|+\dots+|C_n|\neq0$,
> $$
> c_1x_1(t)+\dots+c_nx_n(t)=0\ \Updownarrow\ X(t)\cdot C=0,\quad C=\begin{pmatrix}c_1\\ \vdots\\ c_n\end{pmatrix}\ \Rightarrow\ \det X(t)=W(t)=0.
> $$
> **③ ⇒ ①.** $\exists\,t_0\in(a,b)$: $W(t_0)=0$ $\Downarrow$ ([[Lec15.pdf#page=13|L15, sl. 13]]) consider $X(t_0)\cdot C=0$, $C\in\mathbb{R}^n$:
> $$
> \det X(t_0)=W(t_0)=0\ \Rightarrow\ \exists\,C^*=\begin{pmatrix}c_1^*\\ \vdots\\ c_n^*\end{pmatrix}\neq0:\ X(t_0)\cdot C^*=0.
> $$
> But! $X(t_0)\cdot C^*=c_1^*x_1(t_0)+c_2^*x_2(t_0)+\dots+c_n^*x_n(t_0)=0$, $C^*\neq0$.
>
> *Step skipped on the board* ⟦M-L15P14⟧: $y(t):=c_1^*x_1(t)+\dots+c_n^*x_n(t)$ is a solution of the homogeneous system ([[Theorem on the solution set of a homogeneous linear system|Theorem 4.2.1]]), and $y(t_0)=0$; the zero function is also a solution with the same value at $t_0$; by the corollary of [[Existence and uniqueness theorem for linear systems|Theorem 4.1.1]] $y(t)\equiv0$ on $(a,b)$.
>
> $\Rightarrow$ $x_1(t),x_2(t),\dots,x_n(t)$ are linearly dependent. ∎ ([[Lec15.pdf#page=14|L15, sl. 14]], [[Lec15.pdf#page=7|sl. 7]])

^proof

> [!warning] ⟦A-L15P13⟧ The matrix is denoted as a column vector (fix adopted, marked)
> On boards 13–14 the matrix with columns $x_1(t),\dots,x_n(t)$ is written with the same letter $x(t)$ and as a column $(x_1,\dots,x_n)^T$; since $\det x(t)=W(t)$ is taken, it is a matrix $(x_1(t)\ \dots\ x_n(t))$. Above it is denoted $X(t)$. ([[Lec15.pdf#page=13|L15, sl. 13]])

> [!warning] ⟦M-L15P14⟧ Missing step “equality at a point ⇒ identity” (fix adopted, marked)
> On the board the linear dependence on $(a,b)$ is concluded directly from $c_1^*x_1(t_0)+\dots+c_n^*x_n(t_0)=0$. The missing step is set in italics above and relies only on statements from the slides (Theorem 4.2.1 and the corollary of Theorem 4.1.1); the proof for equations of order $n$ is organised the same way ([[Lec12.pdf#page=12|L12, sl. 12]]). ([[Lec15.pdf#page=14|L15, sl. 14]])
