---
title: "Lecture 13"
lecture: 13
date: 2025-12-04
source: "[[Lec13.pdf]]"
pdf_pages: 17
printed_slides: 8
type: source-transcript
stage: 1
tags: [diffeq, lecture, source, part-2]
---

# Lecture 13 — General solution of an HLDE-n, Euler's method: the characteristic polynomial, quasi-monomials, passing to a real FSS

> [!info] Source and numbering
> File `Источники/PDF/Lec13.pdf` (original name `ode25_26_lecture_13_notes.pdf`), **17 PDF pages**. The numbering `## Slide N` and `^sN` follows the physical pages of the PDF; the same numbers are used in `#page=N`.
> 8 typeset slides (counter `k / 8`), 9 handwritten boards (pages 5–7, 9, 10, 13–15, 17).
> Date on the title slide: December 4, 2025. See also [[Source manifest|MANIFEST]] and [[Issues register]].

---

## Slide 1 — Differential equations ^s1

![[Lec13.pdf#page=1&height=400]]

*Page type: Typeset slide (title), 1 / 8.*

Differential equations. Lecture 13. December 4, 2025. © D. E. Apushkinskaya (RUDN).

---

## Slide 2 — Quote of the day: ^s2

![[Lec13.pdf#page=2&height=400]]

*Page type: Typeset slide, 2 / 8. The two illustrations to the quote (a dragon in glasses at a laptop; a film still) are decorative and were not extracted.*

- How do I know he [~~scientific advisor~~ dragon] has chosen me?
- He will try to kill you.

(Avatar)

---

## Slide 3 — Goal of the lecture: ^s3

![[Lec13.pdf#page=3&height=400]]

*Page type: Typeset slide, 3 / 8.*

- We prove the theorem on the general solution of homogeneous linear equations of order $n$.
- We give a number of statements justifying Euler's method for solving a homogeneous linear equation of order $n$ with constant coefficients.

---

## Slide 4 — General solution of an HLDE-n ^s4

![[Lec13.pdf#page=4&height=400]]

*Section: Ch. 3. Linear DEs of higher orders / (HLDE-$n$). Page type: Typeset slide, 4 / 8.*

**Theorem 3.2.4** Let $\varphi_1, \dots, \varphi_n$ be a fundamental system of solutions of the HLDE-n.

Then for every solution $x(t)$ of the HLDE-n there exists a *unique* set of constants $c_1, \dots, c_n$ such that

$$
x(t) = c_1\varphi_1(t) + \dots + c_n\varphi_n(t).
$$

**Corollary 3.2.3** An FSS is a basis of the linear space of solutions of the HLDE-n.

**Conclusion:** To find all solutions of the HLDE-n it is enough to find an FSS.

---

## Slide 5 — Proof of Theorem 3.2.4 (beginning) ^s5

![[Lec13.pdf#page=5&height=400]]

*Page type: Handwritten board.*

Proof (Theorem 3.2.4)

Consider $x(t)$, an arbitrary solution of the HLDE-$n$, and take an arbitrary point $t_0 \in (a,b)$

Set up the linear algebraic system with unknowns $c_1, \dots, c_n$

$$
\begin{cases}
c_1\varphi_1(t_0) + \dots + c_n\varphi_n(t_0) = x(t_0)\\
c_1\varphi_1'(t_0) + \dots + c_n\varphi_n'(t_0) = x'(t_0)\\
\dots\dots\dots\dots\dots\dots\dots\dots\\
c_1\varphi_1^{(n-1)}(t_0) + \dots + c_n\varphi_n^{(n-1)}(t_0) = x^{(n-1)}(t_0)
\end{cases}
$$

$\Rightarrow$ The determinant of the coefficient matrix of this system

$$
\begin{vmatrix} \varphi_1(t_0) & \dots & \varphi_n(t_0)\\ \varphi_1'(t_0) & \dots & \varphi_n'(t_0)\\ \dots & \dots & \dots\\ \varphi_1^{(n-1)}(t_0) & \dots & \varphi_n^{(n-1)}(t_0) \end{vmatrix} \neq 0 \;\Rightarrow
$$

---

## Slide 6 — Proof of Theorem 3.2.4 (continued) ^s6

![[Lec13.pdf#page=6&height=400]]

*Page type: Handwritten board.*

$\Rightarrow \exists$ a unique set $\tilde c_1, \tilde c_2, \dots, \tilde c_n$ and

$\tilde x(t) = \tilde c_1\varphi_1(t) + \dots + \tilde c_n\varphi_n(t)$ is a solution of the HLDE-$n$ as a linear combination of solutions

$$
\left.\begin{array}{l}
\tilde x(t_0) = \tilde c_1\varphi_1(t_0) + \dots + \tilde c_n\varphi_n(t_0) = x(t_0)\\
\tilde x'(t_0) = x'(t_0)\\
\dots\dots\dots\dots\\
\tilde x^{(n-1)}(t_0) = x^{(n-1)}(t_0)
\end{array}\right\}
\Rightarrow \text{by the uniqueness theorem} \;\Downarrow\; \tilde x(t) \equiv x(t)
$$

$\Rightarrow x(t) = \tilde c_1\varphi_1(t) + \dots + \tilde c_n\varphi_n(t)$

We now prove that such an expansion is unique.

Suppose there exist

---

## Slide 7 — Proof of Theorem 3.2.4 (end) ^s7

![[Lec13.pdf#page=7&height=400]]

*Page type: Handwritten board.*

$$
\left.\begin{array}{l}
x(t) = c_1\varphi_1(t) + \dots + c_n\varphi_n(t)\\
x(t) = \tilde c_1\varphi_1(t) + \dots + \tilde c_n\varphi_n(t)
\end{array}\right\} \Rightarrow
$$

$$
\left.\begin{array}{l}
\Rightarrow 0 = (c_1 - \tilde c_1)\varphi_1(t) + \dots + (c_n - \tilde c_n)\varphi_n(t)\\
\varphi_1, \varphi_2, \dots, \varphi_n \text{ are linearly independent}
\end{array}\right\} \Rightarrow
$$

$$
\Rightarrow \left.\begin{array}{l} c_1 - \tilde c_1 = 0\\ c_2 - \tilde c_2 = 0\\ \quad\vdots\\ c_n - \tilde c_n = 0 \end{array}\right\}
\Rightarrow \text{the expansion in } (\varphi_1, \dots, \varphi_n) \text{ is unique} \;∎
$$

---

## Slide 8 — §3. Euler's method ^s8

![[Lec13.pdf#page=8&height=400]]

*Section: Ch. 3 / §3. Euler's method. Page type: Typeset slide, 5 / 8.*

$$
L(x) := x^{(n)} + a_1x^{(n-1)} + \dots + a_nx
$$

$$
L(e^{\lambda t}) = \lambda^n e^{\lambda t} + a_1\lambda^{n-1}e^{\lambda t} + \dots + a_ne^{\lambda t} = e^{\lambda t}p_n(\lambda)
$$

**Definition 3.3.1** $p_n(\lambda) = \lambda^n + a_1\lambda^{n-1} + \dots + a_n$ is called the *characteristic polynomial*.

**Lemma 3.3.1**

$$
x(t) = e^{\lambda t} - \text{solution of the HLDE-n} \quad \Leftrightarrow \quad p_n(\lambda) = 0
$$

**Lemma 3.3.2** $\lambda_0$ is a root of $p_n(\lambda)$ of multiplicity $m > 1$ $\quad\Rightarrow\quad$ $e^{\lambda t}, te^{\lambda t}, \dots, t^{m-1}e^{\lambda t}$ are solutions of the HLDE-n.

> [!warning] ⟦A-L13P08⟧ In Lemma 3.3.2 the root is denoted $\lambda_0$, while the functions contain $\lambda$ (without an index). The slide does not say explicitly that $a_1,\dots,a_n$ are constants; this follows only from the [[Lec13-en#^s3|goal of the lecture]] (“with constant coefficients”). Written as on the slide.

---

## Slide 9 — Proof of Lemma 3.3.2 (beginning) ^s9

![[Lec13.pdf#page=9&height=400]]

*Page type: Handwritten board.*

Proof (Lemma 3.3.2):

$$
\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k} = t^ke^{\lambda t}
$$

$$
L(t^ke^{\lambda t}) = L\left(\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k}\right) =
$$

$$
= \frac{d^n}{dt^n}\left(\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k}\right) + a_1\frac{d^{(n-1)}}{dt^{n-1}}\left(\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k}\right) + \dots + a_n\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k} =
$$

$$
= \frac{\partial^k}{\partial\lambda^k}\left(\frac{d^n(e^{\lambda t})}{dt^n}\right) + a_1\frac{\partial^k}{\partial\lambda^k}\left(\frac{d^{(n-1)}(e^{\lambda t})}{dt^{n-1}}\right) + \dots + a_n\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k} =
$$

*(the coefficients $a_1$ and $a_n$ are circled, and arrows show them being moved under the $\partial^k/\partial\lambda^k$ sign)*

$$
= \frac{\partial^k}{\partial\lambda^k}\bigl[L(e^{\lambda t})\bigr] = \frac{\partial^k}{\partial\lambda^k}\bigl(e^{\lambda t}\cdot p_n(\lambda)\bigr)
$$

Recall the Leibniz formula for the $k$-th derivative of a product of two functions

$$
(u\cdot v)^{(k)} = \sum_{i=0}^{k} C_k^i\, u^{(i)}v^{(k-i)} = \sum_{i=0}^{k} \frac{k!}{i!(k-i)!}\, u^{(i)}v^{(k-i)}
$$

---

## Slide 10 — Proof of Lemma 3.3.2 (end) ^s10

![[Lec13.pdf#page=10&height=400]]

*Page type: Handwritten board.*

Example: $k = 1$ $\quad (u\cdot v)' = \sum\limits_{i=0}^{1} C_1^i\, u^{(i)}v^{(1-i)} =$

$$
= C_1^0\, u\cdot v' + C_1^1\, u'\cdot v = \frac{1!}{0!\,1!}\, u\cdot v' + \frac{1!}{1!\,0!}\, u'v = uv' + u'v
$$

$$
L(t^ke^{\lambda t}) = \sum_{i=0}^{k} C_k^i\,(p_n(\lambda))^{(i)}\cdot\frac{\partial^{(k-i)}}{\partial\lambda^{(k-i)}}(e^{\lambda t})
$$

$$
p_n(\lambda) = \lambda^n + a_1\lambda^{n-1} + \dots + a_n
$$

By assumption $\lambda_0$ is a root of $p_n(\lambda)$ of multiplicity $m > 1$

$\Rightarrow$ if $k \le m-1$ and $\lambda = \lambda_0$

$$
p_n(\lambda_0) = p_n'(\lambda_0) = \dots = p_n^{(m-1)}(\lambda_0) = 0
$$

$\Rightarrow$ for $k \le m-1$ $\quad L(t^ke^{\lambda t}) = 0$ ∎

---

## Slide 11 — Quasi-monomials and their linear independence ^s11

![[Lec13.pdf#page=11&height=400]]

*Section: Ch. 3 / §3. Euler's method. Page type: Typeset slide, 6 / 8, with handwritten insertions.*

*Handwritten insertion (blue):* $\lambda_1$ is a root of $p_n(\lambda)$ of multiplicity $k_1$ $\Rightarrow (\lambda_1, k_1)$ $\Rightarrow e^{\lambda_1 t}, te^{\lambda_1 t}, \dots, t^{k_1-1}e^{\lambda_1 t}$

*Handwritten insertion (red):* $\lambda_2$ is a root of $p_n(\lambda)$ of multiplicity $k_2$ $\Rightarrow (\lambda_2, k_2)$ $\Rightarrow e^{\lambda_2 t}, te^{\lambda_2 t}, \dots, t^{k_2-1}e^{\lambda_2 t}$

**Definition 3.3.2** A function $t^ke^{\lambda t}$ is called a *quasi-monomial*.

**Lemma 3.3.3** Let there be given a set of distinct pairs $(k_1, \lambda_1), \dots, (k_m, \lambda_m)$, where $k_i \geqslant 0$.

Then the functions $t^{k_1}e^{\lambda_1 t}, \dots, t^{k_m}e^{\lambda_m t}$ are linearly independent on $\mathbb{R}$.

*Handwritten insertion (below the lemma):* **Idea of the proof:** induction on the number $S$, which equals the number of distinct values $\lambda$ in the set.

> [!note] The text layer of the PDF gives “$k_i > 0$”, while the image of the slide shows $k_i \geqslant 0$. Written from the image.

---

## Slide 12 — Passing to a real FSS ^s12

![[Lec13.pdf#page=12&height=400]]

*Section: Ch. 3 / §3. Euler's method. Page type: Typeset slide, 7 / 8, with handwritten insertions.*

*Handwritten insertion (above the lemma):* **Remark** the roots of $p_n(\lambda)$ can be complex $\Rightarrow \lambda \in \mathbb{C} \Rightarrow$ the statements of Lemmas 3.3.1–3.3.3 remain valid

**Lemma 3.3.4** Let $y_1, \dots, y_n$ form a fundamental system of solutions of the HLDE-n. Let also $y_1 = \overline{y}_2$. Set

$$
\psi_1 = \frac{y_1 + y_2}{2}, \qquad \psi_2 = \frac{y_1 - y_2}{2i}.
$$

Then $\psi_1, \psi_2, y_3, \dots, y_n$ is also a fundamental system of solutions.

*Handwritten insertion (below the lemma):*

$$
\left.\begin{array}{l} y_1(t) = a(t) + ib(t)\\ y_2(t) = a(t) - ib(t) \end{array}\right\} \Rightarrow y_1 = \overline{y_2}
$$

---

## Slide 13 — Proof of Lemma 3.3.4 (beginning) ^s13

![[Lec13.pdf#page=13&height=400]]

*Page type: Handwritten board.*

Proof (Lemma 3.3.4):

① $\psi_1, \psi_2$ are solutions of the HLDE-$n$, since they are linear combinations of solutions

② Consider the Wronskians

$$
\Phi = \begin{pmatrix} y_1 & y_2 & \dots & y_n\\ y_1' & y_2' & \dots & y_n'\\ \dots & \dots & \dots & \dots\\ y_1^{(n-1)} & y_2^{(n-1)} & \dots & y_n^{(n-1)} \end{pmatrix}
\qquad
\Psi = \begin{pmatrix} \psi_1 & \psi_2 & y_3 & \dots & y_n\\ \psi_1' & \psi_2' & y_3' & \dots & y_n'\\ \dots & \dots & \dots & \dots & \dots\\ \psi_1^{(n-1)} & \psi_2^{(n-1)} & y_3^{(n-1)} & \dots & y_n^{(n-1)} \end{pmatrix}
$$

$y_1, \dots, y_n$ is an FSS $\Rightarrow \det\Phi \neq 0$ $\qquad$ *(boxed)* We show that $\det\Psi \neq 0$

Introduce the matrix

$$
K = \begin{pmatrix} \frac12 & \frac{1}{2i} & \\ \frac12 & -\frac{1}{2i} & \mathbb{O} \\ & & \\ \mathbb{O} & & \begin{matrix} 1 & & \mathbb{O}\\ & \ddots & \\ \mathbb{O} & & 1 \end{matrix} \end{pmatrix}_{n\times n}
$$

> [!note] The abbreviation “ЛОДУ-$n$” on this board means the same as ОЛДУ-$n$/ОДЛУ-$n$ on the slides (⟦S-L12P05⟧); this translation renders all of them as HLDE.

---

## Slide 14 — Proof of Lemma 3.3.4 (end) ^s14

![[Lec13.pdf#page=14&height=400]]

*Page type: Handwritten board.*

$$
\det K = \det\begin{pmatrix} \frac12 & \frac{1}{2i}\\ \frac12 & -\frac{1}{2i} \end{pmatrix}\cdot 1 = -\frac{1}{4i} - \frac{1}{4i} = -\frac{1}{2i} \neq 0
$$

$$
\det\Psi = \underbrace{\det\Phi}_{\neq 0}\cdot\underbrace{\det K}_{\neq 0} \neq 0
$$

I.e. $\psi_1, \psi_2, y_3, \dots, y_n$ are solutions of the HLDE-$n$ and their Wronskian $\neq 0$

$\Rightarrow \psi_1, \psi_2, y_3, \dots, y_n$ are linearly independent

$\Rightarrow \psi_1, \psi_2, y_3, \dots, y_n$ form an FSS ∎

> [!note] The equality $\Psi = \Phi K$ is not written explicitly on the board; only $\det\Psi = \det\Phi\cdot\det K$ is used.

---

## Slide 15 — Roots of the characteristic polynomial: four cases ^s15

![[Lec13.pdf#page=15&height=400]]

*Page type: Handwritten board.*

$$
L(x) = x^{(n)} + a_1x^{(n-1)} + \dots + a_nx = 0
$$

$$
p_n(\lambda) = \lambda^n + a_1\lambda^{n-1} + \dots + a_n
$$

**Roots of $p_n(\lambda)$**

1. All roots $\in \mathbb{R}$, $\lambda_i \neq \lambda_j$ if $i \neq j$, and simple
2. All roots $\in \mathbb{R}$, but some of them are multiple
3. There are roots $\in \mathbb{C}$, $\begin{cases}\lambda_1 = \alpha + i\beta\\ \lambda_2 = \alpha - i\beta\end{cases}$ but they are not multiple
4. There are roots $\in \mathbb{C}$ and some of them are multiple

---

## Slide 16 — Justification of Euler's method ^s16

![[Lec13.pdf#page=16&height=400]]

*Section: Ch. 3 / §3. Euler's method. Page type: Typeset slide, 8 / 8.*

1. Find all roots of the characteristic polynomial $p_n(\lambda)$;
2. $\forall i$ $\lambda_i \in \mathbb{R}$ and $\lambda_1 \neq \lambda_2 \neq \dots \neq \lambda_n$.
   Then the functions $e^{\lambda_1 t}, \dots, e^{\lambda_n t}$ form an FSS.
3. $\forall i$ $\lambda_i \in \mathbb{R}$ and $\lambda_0$ is a root of multiplicity $m > 1$.
   Then the $m$ functions $e^{\lambda_0 t}, te^{\lambda_0 t}, t^2e^{\lambda_0 t}, \dots, t^{m-1}e^{\lambda_0 t}$ are linearly independent solutions of the equation.
4. $\lambda_0 = \alpha \pm \beta i$ is a pair of complex roots of $p_n(\lambda)$.
   Then the functions $e^{\alpha t}\cos(\beta t)$ and $e^{\alpha t}\sin(\beta t)$ are linearly independent solutions of the equation.
5. $\lambda_0 = \alpha \pm \beta i$ is a pair of complex roots of $p_n(\lambda)$ of multiplicity $m > 1$.
   Then the $2m$ functions $e^{\alpha t}\cos(\beta t), e^{\alpha t}\sin(\beta t), te^{\alpha t}\cos(\beta t), te^{\alpha t}\sin(\beta t), \dots, t^{m-1}e^{\alpha t}\cos(\beta t), t^{m-1}e^{\alpha t}\sin(\beta t)$ are linearly independent solutions of the equation.

---

## Slide 17 — A pair of complex roots: real solutions ^s17

![[Lec13.pdf#page=17&height=400]]

*Page type: Handwritten board.*

$$
\begin{aligned}
\lambda_1 &= \alpha + i\beta & \qquad e^{\lambda_1 t} &= e^{(\alpha+i\beta)t} = e^{\alpha t}(\cos\beta t + i\sin\beta t)\\
\lambda_2 &= \alpha - i\beta & \qquad e^{\lambda_2 t} &= e^{(\alpha-i\beta)t} = e^{\alpha t}(\cos\beta t - i\sin\beta t)
\end{aligned}
$$

$$
\left.\begin{array}{l} y_1 = e^{\alpha t}\cos\beta t + ie^{\alpha t}\sin\beta t\\ y_2 = e^{\alpha t}\cos\beta t - ie^{\alpha t}\sin\beta t \end{array}\right\} \Rightarrow
$$

$$
\Rightarrow \quad \psi_1 = \frac{y_1 + y_2}{2} = e^{\alpha t}\cos\beta t, \qquad \psi_2 = \frac{y_1 - y_2}{2i} = e^{\alpha t}\sin\beta t
$$
