---
id: linear-ode-n-existence-uniqueness
type: theorem
aliases: [Theorem 3.1.1, reduction of an LDE-n to a system]
tags: [ode/linear-n]
sources: ["[[Lec08.pdf#page=6]]", "[[Lec08-en#^s6]]", "[[Lec11b.pdf#page=8]]", "[[Lec11b-en#^s8]]", "[[Lec11b.pdf#page=9]]", "[[Lec11b-en#^s9]]", "[[Lec11b.pdf#page=10]]", "[[Lec11b-en#^s10]]", "[[Lec11b.pdf#page=11]]", "[[Lec11b-en#^s11]]"]
prereqs: ["[[Cauchy problem for an LDE-n]]", "[[Reducing an ODE of order m to a normal system]]", "[[Picard's theorem]]", "[[Existence and uniqueness theorem]]"]
used_in: ["[[Theorem on properties of the Wronskian]]", "[[Theorem on existence of a fundamental system]]", "[[Theorem on the general solution of an HLDE-n]]", "[[Ostrogradsky–Liouville formula]]"]
status: verified
---
# Existence and uniqueness theorem for LDE-n

> [!theorem] Theorem 3.1.1
> 1. $\forall(t_0,x_0,x_0',\dots,x_0^{(n-1)})\in(a,b)\times\mathbb{R}^n$ there exists a solution of the Cauchy problem defined on $(a,b)$;
> 2. Two solutions of the Cauchy problem with the same initial data coincide.
>
> ([[Lec11b.pdf#page=8|L11b, sl. 8]])

^thm

> [!proof]- Proof (boards)
> **①** $x^{(n)}+p_1(t)x^{(n-1)}+\dots+p_n(t)x=q(t)$ $(*)$;
> $$
> y=\begin{pmatrix}y_1\\ \vdots\\ y_n\end{pmatrix},\qquad
> \begin{cases}\dfrac{dy_1}{dt}=y_2\\ \dfrac{dy_2}{dt}=y_3\\ \quad\vdots\\ \dfrac{dy_{n-1}}{dt}=y_n\\ \dfrac{dy_n}{dt}=-p_n(t)y_1-\dots-p_1(t)y_n+q(t)\end{cases}
> $$
> (in the last equation the board has $-p_n(t)y_n$ ⟦T-L11bP09⟧);
> $$
> (**)\quad\frac{dy}{dt}=\mathbb{P}(t)y+\mathbb{Q}(t),\qquad
> \mathbb{P}(t)=\begin{pmatrix}0&1&0&\dots&0\\ 0&0&1&&\\ \vdots&\vdots&&\ddots&\\ 0&&&&1\\ -p_n&-p_{n-1}&&\dots&-p_1\end{pmatrix},\qquad
> \mathbb{Q}(t)=\begin{pmatrix}0\\ \vdots\\ 0\\ q(t)\end{pmatrix}.
> $$
> ([[Lec11b.pdf#page=9|L11b, sl. 9]])
>
> **②** $x(t)$ is a solution of the equation $(*)$ $\Rightarrow$ $y(t)=(x(t),x'(t),\dots,x^{(n-1)}(t))^T$ is a solution of the system $(**)$; $Y(t)=(y_1(t),\dots,y_n(t))^T$ is a solution of the system $(**)$ $\Rightarrow$ $x(t)=y_1(t)$, $x'(t)=y_2(t)$, …, $x^{(n-1)}(t)=y_n(t)$ $\Downarrow$ $x(t)=y_1(t)$ is a solution of the equation $(*)$. ([[Lec11b.pdf#page=10|L11b, sl. 10]])
>
> **③** We check that the system $(**)$ satisfies the conditions of Picard's theorem and of the uniqueness theorem for systems: $\dfrac{dy}{dt}=\mathbb{P}(t)\cdot y+\mathbb{Q}(t)$; $\mathbb{P},\mathbb{Q}\in C((a,b))$ $\Rightarrow$ $f(t,y)=\mathbb{P}(t)y+\mathbb{Q}(t)$ $\Rightarrow$ $f(t,y)\in C((a,b)\times\mathbb{R}^n)$;
> $\dfrac{dy}{dt}=f(t,y)$, $f\in C(G)$ $\Rightarrow$ $\exists$ a solution of the Cauchy problem; $\dfrac{\partial f}{\partial y}=\mathbb{P}(t)\in C(G)$ $\Rightarrow$ the condition of the uniqueness theorem for systems holds. ∎ ([[Lec11b.pdf#page=11|L11b, sl. 11]])

^proof

> [!warning] ⟦T-L11bP09⟧ The coefficient of $y_n$ (fix adopted, marked)
> On the board: $\dfrac{dy_n}{dt}=-p_n(t)y_1-\dots-p_n(t)y_n+q(t)$; by the last row of the matrix $\mathbb{P}(t)$ on the same board ($-p_n,-p_{n-1},\dots,-p_1$) it is $-p_1(t)y_n$. ([[Lec11b.pdf#page=9|L11b, sl. 9]])

> [!gap] Existence on the whole of $(a,b)$ is not proved on the slides
> Item 1 of the theorem claims that a solution exists on the whole of $(a,b)$, while the proof refers to Picard's theorem, which gives a solution only on the interval $[t_0-h,t_0+h]$ ([[Lec08.pdf#page=6|L8, sl. 6]]). The passage to the whole interval $(a,b)$ is not justified on the slides.
