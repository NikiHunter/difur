---
id: characteristic-polynomial
type: definition
aliases: [Definition 3.3.1, Lemma 3.3.1, "p_n(λ)", roots of the characteristic polynomial]
tags: [ode/constant-coefficients]
sources: ["[[Lec13.pdf#page=8]]", "[[Lec13-en#^s8]]", "[[Lec13.pdf#page=12]]", "[[Lec13-en#^s12]]", "[[Lec13.pdf#page=15]]", "[[Lec13-en#^s15]]"]
prereqs: ["[[Homogeneous linear equation with constant coefficients]]"]
used_in: ["[[Quasi-monomial]]", "[[Lemma on a multiple root of the characteristic polynomial]]", "[[Euler's method]]", "[[Real fundamental system of solutions]]"]
status: verified
---
# Characteristic polynomial

$$
L(e^{\lambda t})=\lambda^ne^{\lambda t}+a_1\lambda^{n-1}e^{\lambda t}+\dots+a_ne^{\lambda t}=e^{\lambda t}p_n(\lambda)
$$
([[Lec13.pdf#page=8|L13, sl. 8]])

> [!definition] Definition 3.3.1
> $p_n(\lambda)=\lambda^n+a_1\lambda^{n-1}+\dots+a_n$ is called the **characteristic polynomial**. ([[Lec13.pdf#page=8|L13, sl. 8]])

^def

> [!theorem] Lemma 3.3.1
> $$
> x(t)=e^{\lambda t}\ \text{is a solution of the HLDE-}n\quad\Leftrightarrow\quad p_n(\lambda)=0.
> $$
> ([[Lec13.pdf#page=8|L13, sl. 8]])

^thm

> [!gap] There is no separate proof of Lemma 3.3.1
> Above the lemma the slide only writes out the identity $L(e^{\lambda t})=e^{\lambda t}p_n(\lambda)$.

> [!tip] Roots of $p_n(\lambda)$: four cases (board)
> 1. All roots $\in\mathbb{R}$, $\lambda_i\neq\lambda_j$ if $i\neq j$, and they are simple.
> 2. All roots $\in\mathbb{R}$, but some of them are multiple.
> 3. There are roots $\in\mathbb{C}$: $\lambda_1=\alpha+i\beta$, $\lambda_2=\alpha-i\beta$, but they are not multiple.
> 4. There are roots $\in\mathbb{C}$ and some of them are multiple.
>
> ([[Lec13.pdf#page=15|L13, sl. 15]])

^cases

Remark (handwritten): the roots of $p_n(\lambda)$ can be complex $\Rightarrow$ $\lambda\in\mathbb{C}$ $\Rightarrow$ the statements of Lemmas 3.3.1–3.3.3 remain valid. ([[Lec13.pdf#page=12|L13, sl. 12]])
