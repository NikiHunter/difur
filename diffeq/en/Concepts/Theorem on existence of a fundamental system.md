---
id: fundamental-system-existence
type: theorem
aliases: [Theorem 3.2.3]
tags: [ode/linear-homogeneous]
sources: ["[[Lec12.pdf#page=13]]", "[[Lec12-en#^s13]]", "[[Lec12.pdf#page=14]]", "[[Lec12-en#^s14]]"]
prereqs: ["[[Fundamental system of solutions]]", "[[Theorem on properties of the Wronskian]]", "[[Existence and uniqueness theorem for LDE-n]]"]
used_in: []
status: verified
---
# Theorem on existence of a fundamental system

> [!theorem] Theorem 3.2.3
> Every HLDE-$n$ has a fundamental system of solutions. ([[Lec12.pdf#page=13|L12, sl. 13]])

^thm

> [!proof]- Proof (board)
> Consider an arbitrary HLDE-$n$ on $(a,b)$. For this equation we pose the following Cauchy problems (at the point $t_0\in(a,b)$):
>
> | Cauchy problem 1 | Cauchy problem 2 | … | Cauchy problem $n$ |
> |---|---|---|---|
> | $x_0=1$, $x_0'=0$, …, $x_0^{(n-1)}=0$ | $x_0=0$, $x_0'=1$, …, $x_0^{(n-1)}=0$ | … | $x_0=0$, $x_0'=0$, …, $x_0^{(n-1)}=1$ |
> | $\Downarrow$ $\exists\,\varphi_1(t)$ is a solution of the Cauchy problem | $\Downarrow$ $\exists\,\varphi_2(t)$ | … | $\Downarrow$ $\exists\,\varphi_n(t)$ |
>
> $$
> \mathcal{W}(t_0)=\begin{vmatrix}1&0&\dots&0\\ 0&1&&0\\ \vdots&0&\ddots&\\ 0&0&&1\end{vmatrix}=1\neq0\ \Rightarrow\ \varphi_1,\varphi_2,\dots,\varphi_n\ \text{are linearly independent}\ \Rightarrow\ \text{FSS}.\ ∎
> $$
> ([[Lec12.pdf#page=14|L12, sl. 14]])

^proof
