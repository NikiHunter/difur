---
id: real-fundamental-system
type: lemma
aliases: [Lemma 3.3.4, real FSS, pair of complex roots, realification]
tags: [ode/constant-coefficients]
sources: ["[[Lec13.pdf#page=12]]", "[[Lec13-en#^s12]]", "[[Lec13.pdf#page=13]]", "[[Lec13-en#^s13]]", "[[Lec13.pdf#page=14]]", "[[Lec13-en#^s14]]", "[[Lec13.pdf#page=17]]", "[[Lec13-en#^s17]]"]
prereqs: ["[[Fundamental system of solutions]]", "[[Wronskian]]", "[[Characteristic polynomial]]", "[[Theorem on properties of the Wronskian]]"]
used_in: ["[[Euler's method]]"]
status: verified
---
# Real fundamental system of solutions

Remark (handwritten above the lemma): the roots of $p_n(\lambda)$ can be complex $\Rightarrow$ $\lambda\in\mathbb{C}$ $\Rightarrow$ the statements of Lemmas 3.3.1–3.3.3 remain valid. ([[Lec13.pdf#page=12|L13, sl. 12]])

> [!theorem] Lemma 3.3.4
> Let $y_1,\dots,y_n$ form a fundamental system of solutions of the HLDE-$n$. Let also $y_1=\overline{y}_2$. Set
> $$
> \psi_1=\frac{y_1+y_2}{2},\qquad\psi_2=\frac{y_1-y_2}{2i}.
> $$
> Then $\psi_1,\psi_2,y_3,\dots,y_n$ is also a fundamental system of solutions.
>
> Handwritten insertion: $y_1(t)=a(t)+ib(t)$, $y_2(t)=a(t)-ib(t)$ $\Rightarrow$ $y_1=\overline{y_2}$. ([[Lec13.pdf#page=12|L13, sl. 12]])

^thm

> [!proof]- Proof (boards)
> **①** $\psi_1,\psi_2$ are solutions of the HLDE-$n$, since they are linear combinations of solutions.
>
> **②** Consider the Wronskians
> $$
> \Phi=\begin{pmatrix}y_1&y_2&\dots&y_n\\ y_1'&y_2'&\dots&y_n'\\ \dots&\dots&\dots&\dots\\ y_1^{(n-1)}&y_2^{(n-1)}&\dots&y_n^{(n-1)}\end{pmatrix},\qquad
> \Psi=\begin{pmatrix}\psi_1&\psi_2&y_3&\dots&y_n\\ \psi_1'&\psi_2'&y_3'&\dots&y_n'\\ \dots&\dots&\dots&\dots&\dots\\ \psi_1^{(n-1)}&\psi_2^{(n-1)}&y_3^{(n-1)}&\dots&y_n^{(n-1)}\end{pmatrix}.
> $$
> $y_1,\dots,y_n$ is an FSS $\Rightarrow$ $\det\Phi\neq0$. We show that $\det\Psi\neq0$. Introduce the matrix
> $$
> K=\begin{pmatrix}\frac12&\frac1{2i}&\\ \frac12&-\frac1{2i}&\mathbb{O}\\ \mathbb{O}&&\begin{matrix}1&&\mathbb{O}\\ &\ddots&\\ \mathbb{O}&&1\end{matrix}\end{pmatrix}_{n\times n}
> $$
> ([[Lec13.pdf#page=13|L13, sl. 13]])
> $$
> \det K=\det\begin{pmatrix}\frac12&\frac1{2i}\\ \frac12&-\frac1{2i}\end{pmatrix}\cdot1=-\frac1{4i}-\frac1{4i}=-\frac1{2i}\neq0,\qquad
> \det\Psi=\underbrace{\det\Phi}_{\neq0}\cdot\underbrace{\det K}_{\neq0}\neq0.
> $$
> I.e. $\psi_1,\psi_2,y_3,\dots,y_n$ are solutions of the HLDE-$n$ and their Wronskian $\neq0$ $\Rightarrow$ $\psi_1,\psi_2,y_3,\dots,y_n$ are linearly independent $\Rightarrow$ form an FSS. ∎ ([[Lec13.pdf#page=14|L13, sl. 14]])

^proof

> [!tip] What the board leaves out
> The equality $\Psi=\Phi K$ is not written explicitly on the board; only $\det\Psi=\det\Phi\cdot\det K$ is used. ([[Lec13.pdf#page=14|L13, sl. 14]])

> [!example] A pair of complex roots (board)
> $$
> \lambda_1=\alpha+i\beta:\ e^{\lambda_1t}=e^{(\alpha+i\beta)t}=e^{\alpha t}(\cos\beta t+i\sin\beta t);\qquad
> \lambda_2=\alpha-i\beta:\ e^{\lambda_2t}=e^{(\alpha-i\beta)t}=e^{\alpha t}(\cos\beta t-i\sin\beta t);
> $$
> $$
> \left.\begin{array}{l}y_1=e^{\alpha t}\cos\beta t+ie^{\alpha t}\sin\beta t\\ y_2=e^{\alpha t}\cos\beta t-ie^{\alpha t}\sin\beta t\end{array}\right\}\Rightarrow\
> \psi_1=\frac{y_1+y_2}{2}=e^{\alpha t}\cos\beta t,\qquad\psi_2=\frac{y_1-y_2}{2i}=e^{\alpha t}\sin\beta t.
> $$
> ([[Lec13.pdf#page=17|L13, sl. 17]])

^example
