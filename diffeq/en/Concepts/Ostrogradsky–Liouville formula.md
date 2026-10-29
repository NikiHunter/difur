---
id: liouville-formula
type: theorem
aliases: [Theorem 4.5.1, Liouville's formula, Abel–Liouville formula]
tags: [ode/liouville]
sources: ["[[Lec16.pdf#page=3]]", "[[Lec16-en#^s3]]", "[[Lec16.pdf#page=5]]", "[[Lec16-en#^s5]]", "[[Lec16.pdf#page=7]]", "[[Lec16-en#^s7]]", "[[Lec16.pdf#page=8]]", "[[Lec16-en#^s8]]", "[[Lec16.pdf#page=9]]", "[[Lec16-en#^s9]]", "[[Lec16.pdf#page=10]]", "[[Lec16-en#^s10]]", "[[Lec16.pdf#page=11]]", "[[Lec16-en#^s11]]", "[[Lec16.pdf#page=12]]", "[[Lec16-en#^s12]]", "[[Lec16.pdf#page=13]]", "[[Lec16-en#^s13]]", "[[Lec16.pdf#page=14]]", "[[Lec16-en#^s14]]"]
prereqs: ["[[Trace of a matrix]]", "[[Lemma on differentiating a determinant]]", "[[Determinant of solutions of a homogeneous linear system]]", "[[Wronskian]]", "[[Existence and uniqueness theorem for LDE-n]]"]
used_in: []
status: verified
---
# Ostrogradsky–Liouville formula

Goal of lecture 16: “We prove the Ostrogradsky–Liouville formula”. ([[Lec16.pdf#page=3|L16, sl. 3]])

> [!theorem] Theorem 4.5.1
> $$
> W(t)=W(t_0)e^{\int_{t_0}^{t}\mathrm{Tr}\,\mathbb{P}(\tau)d\tau},\qquad\forall t_0,t\in(a,b)
> $$
> (on the slide the upper limit of the integral is $t_1$ ⟦T-L16P05⟧). ([[Lec16.pdf#page=5|L16, sl. 5]])

^thm

> [!proof]- Proof (boards)
> From now on in the proof we omit the arguments. Consider $\varphi_1=(\varphi_{11},\varphi_{21},\dots,\varphi_{n1})^T$, …, $\varphi_n=(\varphi_{1n},\varphi_{2n},\dots,\varphi_{nn})^T$. ([[Lec16.pdf#page=7|L16, sl. 7]])
>
> $W(t)=\det(\varphi_1\ \dots\ \varphi_n)$; by [[Lemma on differentiating a determinant|Lemma 4.5.1]]
> $$
> \frac{dW}{dt}=\begin{vmatrix}\dot\varphi_{11}&\dots&\dot\varphi_{1n}\\ \varphi_{21}&\dots&\varphi_{2n}\\ \dots&\dots&\dots\\ \varphi_{n1}&\dots&\varphi_{nn}\end{vmatrix}+\begin{vmatrix}\varphi_{11}&\dots&\varphi_{1n}\\ \dot\varphi_{21}&\dots&\dot\varphi_{2n}\\ \dots&\dots&\dots\\ \varphi_{n1}&\dots&\varphi_{nn}\end{vmatrix}+\dots+\begin{vmatrix}\varphi_{11}&\dots&\varphi_{1n}\\ \varphi_{21}&\dots&\varphi_{2n}\\ \dots&\dots&\dots\\ \dot\varphi_{n1}&\dots&\dot\varphi_{nn}\end{vmatrix};
> $$
> $$
> \frac{d}{dt}\varphi_1=\mathbb{P}\cdot\varphi_1=\begin{pmatrix}p_{11}\varphi_{11}+p_{12}\varphi_{21}+\dots+p_{1n}\varphi_{n1}\\ p_{21}\varphi_{11}+p_{22}\varphi_{21}+\dots+p_{2n}\varphi_{n1}\\ \dots\dots\\ p_{n1}\varphi_{11}+p_{n2}\varphi_{21}+\dots+p_{nn}\varphi_{n1}\end{pmatrix}
> $$
> (likewise for $\frac{d}{dt}\varphi_2,\dots,\frac{d}{dt}\varphi_n$). ([[Lec16.pdf#page=8|L16, sl. 8]])
>
> In the first determinant the first row is $\dot\varphi_{1j}=p_{11}\varphi_{1j}+p_{12}\varphi_{2j}+\dots+p_{1n}\varphi_{nj}$. Multiply the 2nd row by $(-p_{12})$, …, the $n$-th row by $(-p_{1n})$ ⟦T-L16P09⟧ and add them all to the first row $\Rightarrow$ the determinant does not change! ([[Lec16.pdf#page=9|L16, sl. 9]])
> $$
> \Rightarrow\begin{vmatrix}p_{11}\varphi_{11}&p_{11}\varphi_{12}&\dots&p_{11}\varphi_{1n}\\ \varphi_{21}&\varphi_{22}&\dots&\varphi_{2n}\\ \vdots&&&\vdots\\ \varphi_{n1}&\varphi_{n2}&\dots&\varphi_{nn}\end{vmatrix}=p_{11}W(t).
> $$
> So the first determinant equals $p_{11}W(t)$. We treat the remaining determinants in the same way
> $$
> \Rightarrow\ \frac{dW}{dt}=p_{11}W+p_{22}W+\dots+p_{nn}W=(\mathrm{Sp}\,\mathbb{P}(t))W\ \Downarrow\ \frac{dW}{W}=\mathrm{Sp}\,\mathbb{P}\cdot dt\ \Rightarrow\ W(t)=Ce^{\int_{t_0}^{t}\mathrm{Sp}\,\mathbb{P}(\tau)d\tau}.
> $$
> ([[Lec16.pdf#page=10|L16, sl. 10]])
>
> Let $t=t_0$ $\Rightarrow$ $W(t_0)=C$ $\Rightarrow$ $W(t)=W(t_0)e^{\int_{t_0}^{t}\mathrm{Sp}\,\mathbb{P}(\tau)d\tau}$. ∎ ([[Lec16.pdf#page=11|L16, sl. 11]])

^proof

> [!tip] Remark (board)
> If $\varphi_1,\dots,\varphi_n$ are linearly dependent, then $\exists\,t_0$: $W(t_0)=0$ $\Leftrightarrow$ $W(t)=0$. ([[Lec16.pdf#page=11|L16, sl. 11]])

> [!theorem] Special case: the HLDE-$n$ (boards)
> For $x^{(n)}+p_1(t)x^{(n-1)}+\dots+p_n(t)x=0$, $x=x(t)\in\mathbb{R}$, $p_1(t),\dots,p_n(t)\in C(a,b)$ ([[Lec16.pdf#page=11|L16, sl. 11]]) we turn the HLDE-$n$ into a system
> $$
> \dot y_1=y_2,\ \dots,\ \dot y_{n-1}=y_n,\ \dot y_n=-p_1(t)y_n-\dots-p_n(t)y_1;\qquad x(t)\ \text{is a solution of the HLDE-}n\ \Leftrightarrow\ (y_1,\dots,y_n)=(x,\dot x,\dots,x^{(n-1)})\ \text{is a solution of the system}.
> $$
> ([[Lec16.pdf#page=12|L16, sl. 12]]) Let $\varphi_1,\dots,\varphi_n$ be solutions of the equation;
> $W_{\text{eq}}(t)=\det\begin{pmatrix}\varphi_1&\dots&\varphi_n\\ \dot\varphi_1&\dots&\dot\varphi_n\\ \dots&\dots&\dots\\ \varphi_1^{(n-1)}&\dots&\varphi_n^{(n-1)}\end{pmatrix}$; set $\tilde\varphi_i=(\varphi_i,\dot\varphi_i,\dots,\varphi_i^{(n-1)})^T$ $\Rightarrow$ $W_{\text{sys}}(t)=\det(\tilde\varphi_1\ \dots\ \tilde\varphi_n)$. By the Ostrogradsky–Liouville formula we get for the HLDE-$n$:
> $$
> W_{\text{eq}}(t)=W_{\text{eq}}(t_0)e^{-\int_{t_0}^{t}p_1(t)dt},
> $$
> since ([[Lec16.pdf#page=13|L16, sl. 13]]) for $y=(y_1,\dots,y_n)^T$, $\dfrac{dy}{dt}=\mathbb{P}(t)y$, $\mathbb{P}(t)=\begin{pmatrix}0&1&0&\dots&0\\ 0&0&1&\dots&0\\ \dots&\dots&\dots&\dots&\dots\\ 0&0&0&\dots&1\\ -p_n&-p_{n-1}&\dots&&-p_1\end{pmatrix}$ $\Rightarrow$ $\mathrm{Sp}\,\mathbb{P}(t)=-p_1$. ([[Lec16.pdf#page=14|L16, sl. 14]])

^cor

> [!warning] ⟦T-L16P05⟧ The upper limit $t_1$ on the slide (fix adopted, marked)
> On slide 5 the exponent has $\int_{t_0}^{t_1}$, although the left-hand side and the quantifier have $t$; in the final formula on the board the upper limit is $t$ ([[Lec16.pdf#page=11|L16, sl. 11]]). Above, $\int_{t_0}^{t}$ is written. ([[Lec16.pdf#page=5|L16, sl. 5]])

> [!warning] ⟦T-L16P09⟧ The factor of the $n$-th row (fix adopted, marked)
> The text on the board says “the $n$-th row by $(-p_n)$”, while to the right of the determinant the $n$-th row has the factor $(-p_{1n})$ — above, $(-p_{1n})$ is written. ([[Lec16.pdf#page=9|L16, sl. 9]])

> [!gap] Division by $W$
> The step $\dfrac{dW}{W}=\mathrm{Sp}\,\mathbb{P}\,dt$ assumes $W\neq0$; the case $W\equiv0$ is mentioned separately only in the remark. ([[Lec16.pdf#page=10|L16, sl. 10]])

Example: [[Example — system with matrix ((1, 2), (2, 1)) and right-hand side (eᵗ, 0)]].
