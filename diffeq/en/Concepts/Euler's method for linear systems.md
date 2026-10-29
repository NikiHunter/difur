---
id: euler-method-systems
type: method
aliases: [justification of Euler's method for linear systems, eigenvalues and eigenvectors, real fundamental matrix]
tags: [ode/linear-systems]
sources: ["[[Lec15.pdf#page=29]]", "[[Lec15-en#^s29]]", "[[Lec15.pdf#page=30]]", "[[Lec15-en#^s30]]", "[[Lec15.pdf#page=31]]", "[[Lec15-en#^s31]]", "[[Lec15.pdf#page=32]]", "[[Lec15-en#^s32]]", "[[Lec15.pdf#page=33]]", "[[Lec15-en#^s33]]", "[[Lec15.pdf#page=34]]", "[[Lec15-en#^s34]]", "[[Lec15.pdf#page=35]]", "[[Lec15-en#^s35]]"]
prereqs: ["[[Homogeneous linear system with a constant matrix]]", "[[Fundamental matrix]]", "[[Theorem on the general form of a fundamental matrix]]", "[[Theorem on properties of solutions of a homogeneous linear system]]"]
used_in: ["[[Example — system with matrix ((1, 2), (2, 1)) and right-hand side (eᵗ, 0)]]"]
status: needs-check
---
# Euler's method for linear systems

Euler's method is a method for constructing $\Phi(t)$ when $\mathbb{P}(t)=\mathbb{A}=(a_{ij})$, $a_{ij}\in\mathbb{R}$, is a constant matrix of size $(n\times n)$ ([[Homogeneous linear system with a constant matrix]]). ([[Lec15.pdf#page=29|L15, sl. 29]])

> [!tip] Solutions of the form $\gamma e^{\lambda t}$ (slides)
> Consider a vector $\gamma\in\mathbb{R}^n$ ⟦M-L15P29⟧, a number $\lambda\in\mathbb{C}$ and the function $x(t)=\gamma e^{\lambda t}$. For which values of $\gamma$ and $\lambda$ is the function $x(t)$ a solution of the system?
> $$
> \frac{d}{dt}\bigl(\gamma e^{\lambda t}\bigr)=\gamma\frac{d}{dt}e^{\lambda t}=\lambda\gamma e^{\lambda t}=\mathbb{A}\gamma e^{\lambda t};\qquad\gamma e^{\lambda t}\ \text{is a solution}\ \Leftrightarrow\ \mathbb{A}\gamma=\lambda\gamma.
> $$
> We are interested in nonzero solutions, i.e. $\gamma\neq0$: $\lambda$ is an eigenvalue of the matrix $\mathbb{A}$, $\gamma$ is an eigenvector corresponding to $\lambda$. ([[Lec15.pdf#page=29|L15, sl. 29]])
> $$
> \mathbb{A}\gamma=\lambda\gamma=\lambda\mathbb{E}\gamma\ \Updownarrow\ (\mathbb{A}-\lambda\mathbb{E})\gamma=0,\ \text{since}\ \gamma\neq0\ \Updownarrow\ \det(\mathbb{A}-\lambda\mathbb{E})=0.
> $$
> - $n$ roots counted with multiplicity.
> - The roots can be real or complex.
> - A complex root always comes together with its complex conjugate.
>
> ([[Lec15.pdf#page=30|L15, sl. 30]])

^idea

> [!tip] Algorithm: three cases (slides)
> **1. All eigenvalues of the matrix $\mathbb{A}$ are real and simple.** $\lambda_1,\dots,\lambda_n$ are the eigenvalues, $\lambda_i\in\mathbb{R}$, $\lambda_i\neq\lambda_j$, $i\neq j$. Find the corresponding eigenvectors $\gamma_1,\dots,\gamma_n$. Then $\Phi(t)=(\gamma_1e^{\lambda_1t}\ \dots\ \gamma_ne^{\lambda_nt})$ is a fundamental matrix. ([[Lec15.pdf#page=31|L15, sl. 31]])
>
> **2. The matrix $\mathbb{A}$ has simple complex eigenvalues.** $\lambda=a+bi$, $\gamma$ is an eigenvector corresponding to $\lambda$; $\exists\,\bar\lambda=a-bi$ and $\bar\gamma$ is an eigenvector corresponding to $\bar\lambda$: $\mathbb{A}\gamma=\lambda\gamma\Rightarrow\overline{\mathbb{A}\gamma}=\overline{\lambda\gamma}\Rightarrow\mathbb{A}\bar\gamma=\bar\lambda\bar\gamma$. Consider the complex solutions $\varphi(t)=\gamma e^{\lambda t}$ and $\bar\varphi(t)=\bar\gamma e^{\bar\lambda t}$; introduce
> $$
> \psi_1=\frac{\varphi+\bar\varphi}{2}=\mathrm{Re}\,\varphi,\qquad\psi_2=\frac{\varphi-\bar\varphi}{2i}=\mathrm{Im}\,\varphi.
> $$
> ([[Lec15.pdf#page=32|L15, sl. 32]]) $\psi_1$ and $\psi_2$ are real solutions; $\Phi(t)=(\varphi\ \bar\varphi\ \varphi_3\ \dots\ \varphi_n)$ is a fundamental matrix. Then $\Psi(t)=(\psi_1\ \psi_2\ \varphi_3\ \dots\ \varphi_n)$ is the real fundamental matrix. We can do this with all complex-conjugate solutions. ([[Lec15.pdf#page=33|L15, sl. 33]])
>
> **3. The matrix $\mathbb{A}$ has eigenvalues of multiplicity $k>1$.** We look for a solution of the form
> $$
> x(t)=\begin{pmatrix}\gamma_1(t)\\ \vdots\\ \gamma_n(t)\end{pmatrix}e^{\lambda t},\qquad\gamma_m(t)=\sum_{i=0}^{k-1}a_{im}t^i.
> $$
> Substitute the solution into the system and equate the coefficients of equal powers. We get an (algebraic) system of $nk$ equations in $nk$ unknowns. The rank of the coefficient matrix of this algebraic system is $=nk-k$. This means that $k$ unknowns can be chosen arbitrarily and the others are determined uniquely. Handwritten insertion: $\lambda_1$ is an eigenvalue of multiplicity 3; $\gamma_1(t)$ is an eigenvector; $\gamma_2(t)=t\gamma_1(t)$; $\gamma_3(t)=t^2\gamma_1(t)$ ⟦A-L15P35⟧. ([[Lec15.pdf#page=35|L15, sl. 35]])

^algo

> [!proof]- Justification of the real fundamental matrix (board)
> $$
> \Psi(t)=(\psi_1\ \psi_2\ \varphi_3\ \dots\ \varphi_n),\quad\Phi(t)=(\varphi\ \bar\varphi\ \varphi_3\ \dots\ \varphi_n),\quad
> \Psi(t)=\Phi(t)\underbrace{\begin{pmatrix}\frac12&\frac1{2i}&\\ \frac12&-\frac1{2i}&\mathbb{O}\\ \mathbb{O}&&\begin{matrix}1&&\mathbb{O}\\ &\ddots&\\ \mathbb{O}&&1\end{matrix}\end{pmatrix}}_{C};
> $$
> $$
> \psi_1=\frac{\varphi+\bar\varphi}{2},\quad\psi_2=\frac{\varphi-\bar\varphi}{2i},\qquad\det C=\begin{vmatrix}\frac12&\frac1{2i}\\ \frac12&-\frac1{2i}\end{vmatrix}=-\frac1{2i}\neq0.
> $$
> ([[Lec15.pdf#page=34|L15, sl. 34]])

^proof

> [!warning] ⟦M-L15P29⟧ $\gamma\in\mathbb{R}^n$ with $\lambda\in\mathbb{C}$ (open)
> On slide 29 $\gamma\in\mathbb{R}^n$, although $\lambda\in\mathbb{C}$; in case 2, for a complex $\lambda$ the conjugate vector $\bar\gamma$ is taken, i.e. $\gamma$ is in fact complex ($\gamma\in\mathbb{C}^n$). Written as on the slide. ([[Lec15.pdf#page=29|L15, sl. 29]], [[Lec15.pdf#page=32|sl. 32]])

> [!warning] ⟦A-L15P35⟧ Notation in the case of multiple eigenvalues (open)
> In the typeset formula $\gamma_1(t),\dots,\gamma_n(t)$ are the components of one solution vector (polynomials of degree $\le k-1$), while in the handwritten insertion $\gamma_1,\gamma_2,\gamma_3$ are different vectors ($\gamma_2=t\gamma_1$, $\gamma_3=t^2\gamma_1$). ([[Lec15.pdf#page=35|L15, sl. 35]])

> [!gap] What is not proved in Euler's method for systems
> - Case 1: the linear independence of the columns $\gamma_ie^{\lambda_it}$ (i.e. that $\Phi(t)$ is a fundamental matrix) is not proved.
> - Case 2: that $\psi_1,\psi_2$ are solutions and that $\Psi$ is a fundamental matrix follows from board 34 and [[Theorem on the general form of a fundamental matrix|Theorem 4.2.5]], but the slides do not make this reference.
> - Case 3: the claim “rank $=nk-k$” is given without proof.
