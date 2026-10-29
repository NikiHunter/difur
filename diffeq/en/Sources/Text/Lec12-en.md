---
title: "Lecture 12"
lecture: 12
date: 2025-11-20
source: "[[Lec12.pdf]]"
pdf_pages: 14
printed_slides: 8
type: source-transcript
stage: 1
tags: [diffeq, lecture, source, part-2]
---

# Lecture 12 — Homogeneous linear equation of order n: the operator L, the Wronskian, the FSS

> [!info] Source and numbering
> File `Источники/PDF/Lec12.pdf` (original name `ode25_26_lecture_12_notes.pdf`), **14 PDF pages**. The numbering `## Slide N` and `^sN` follows the physical pages of the PDF; the same numbers are used in `#page=N`.
> 8 typeset slides (counter `k / 8`), 6 handwritten boards (pages 6, 9–12, 14).
> Date on the title slide: November 20, 2025. In the header of slides 4–8 the subsection title overlaps the top edge and cannot be read; only “(ОЛДУ-$n$)”, i.e. (HLDE-n), is visible — ⟦S-L12P04⟧. See also [[Source manifest|MANIFEST]] and [[Issues register]].

> [!note] Notation
> The slides use both abbreviations, “ОЛДУ-$n$” and “ОДЛУ-$n$”; both mean a homogeneous linear DE of order $n$ — ⟦S-L12P05⟧. The Russian transcription keeps them as on the slides; this translation renders both as HLDE-n.

---

## Slide 1 — Differential equations ^s1

![[Lec12.pdf#page=1&height=400]]

*Page type: Typeset slide (title), 1 / 8.*

Differential equations. Lecture 12. November 20, 2025. © D. E. Apushkinskaya (RUDN).

---

## Slide 2 — Quote of the day: ^s2

![[Lec12.pdf#page=2&height=400]]

*Page type: Typeset slide, 2 / 8.*

“Arnold's principle: if a notion bears a personal name, then it is not the name of its discoverer.” (V. I. Arnold)

---

## Slide 3 — Goal of the lecture: ^s3

![[Lec12.pdf#page=3&height=400]]

*Page type: Typeset slide, 3 / 8.*

We discuss the properties of the operator that generates homogeneous linear equations of order $n$. We introduce the notion of the Wronski determinant.

We prove the theorem on linear dependence of solutions of homogeneous linear equations of order $n$.

We introduce the notion of a fundamental system of solutions and prove the theorem on the existence of an FSS.

---

## Slide 4 — §2. Homogeneous linear equation of order n ^s4

![[Lec12.pdf#page=4&height=400]]

*Section: Ch. 3. Linear DEs of higher orders / (HLDE-$n$). Page type: Typeset slide, 4 / 8.*

$$
x^{(n)} + p_1(t)x^{(n-1)} + \dots + p_n(t)x = 0,
$$

$$
p_1, \dots, p_n \in C((a, b))
$$

Consider the operator $L : C^n((a, b)) \to C((a, b))$,

$$
L(x) := x^{(n)} + p_1(t)x^{(n-1)} + \dots + p_n(t)x
$$

$$
x \in C^n((a, b))
$$

$$
x(t) - \text{solution of the HLDE} - n \quad \Leftrightarrow \quad L(x(t)) \equiv 0
$$

---

## Slide 5 — Properties of the operator L ^s5

![[Lec12.pdf#page=5&height=400]]

*Section: Ch. 3 / (HLDE-$n$). Page type: Typeset slide, 5 / 8, with a handwritten insertion.*

**Theorem 3.2.1** $L$ is a linear operator.

*Handwritten insertion next to the theorem:*
$x_1 = x_1(t) \in C^n(a,b)$, $x_2 = x_2(t) \in C^n(a,b)$, $\alpha \in \mathbb{R}$

$$
\begin{cases} L(x_1+x_2) = L(x_1) + L(x_2)\\ L(\alpha x_1) = \alpha L(x_1) \end{cases}
$$

**Corollary 3.2.1** The set of solutions of an HLDE-n is a linear space.

**Remark** Let $x_1, \dots, x_l$ be solutions of the HLDE-$n$, $c_1, \dots, c_l \in \mathbb{R}$. Then $c_1x_1 + \dots + c_lx_l$ is also a solution of the HLDE-$n$.

---

## Slide 6 — Linear independence and linear dependence ^s6

![[Lec12.pdf#page=6&height=400]]

*Page type: Handwritten board.*

**Linear independence** $x_1(t), x_2(t), \dots, x_n(t)$ on $(a,b)$

$\Updownarrow$

$c_1x_1(t) + c_2x_2(t) + \dots + c_nx_n(t) \equiv 0$ on $(a,b)$ $\Rightarrow c_1 = c_2 = \dots = c_n = 0$

---

**Linear dependence** of $x_1(t), \dots, x_n(t)$ on $(a,b)$ if $\exists\, c_1, \dots, c_n$ such that

$$
|c_1| + |c_2| + \dots + |c_n| \neq 0 \quad \text{and}
$$

$$
c_1x_1(t) + c_2x_2(t) + \dots + c_nx_n(t) \equiv 0 \quad \text{on } (a,b)
$$

---

## Slide 7 — The Wronski determinant ^s7

![[Lec12.pdf#page=7&height=400]]

*Section: Ch. 3 / (HLDE-$n$). Page type: Typeset slide, 6 / 8.*

Consider $n$ solutions of the HLDE-n $x_1(t), \dots, x_n(t)$.

**Definition 3.2.1** The scalar function

$$
\mathcal{W}(t) := \begin{vmatrix} x_1(t) & \dots & x_n(t)\\ x_1'(t) & \dots & x_n'(t)\\ \vdots & \vdots & \vdots\\ x_1^{(n-1)}(t) & \dots & x_n^{(n-1)}(t) \end{vmatrix}
$$

is called the *Wronski determinant* or *Wronskian* of our system of equations.

---

## Slide 8 — Theorem 3.2.2 and Corollary 3.2.2 ^s8

![[Lec12.pdf#page=8&height=400]]

*Section: Ch. 3 / (HLDE-$n$). Page type: Typeset slide, 7 / 8.*

**Theorem 3.2.2** The following three statements are equivalent:

1. $x_1(t), \dots, x_n(t)$ are linearly dependent $(a, b)$.
2. $\mathcal{W}(t) \equiv 0$ $\forall t \in (a, b)$.
3. $\exists\, t_0 \in (a, b) :\ \mathcal{W}(t_0) = 0$.

**Corollary 3.2.2** The following three statements are equivalent:

1. $x_1(t), \dots, x_n(t)$ are linearly independent $(a, b)$.
2. $\exists\, t_0 \in (a, b) :\ \mathcal{W}(t_0) \neq 0$.
3. $\mathcal{W}(t) \neq 0$ $\forall t \in (a, b)$.

---

## Slide 9 — Proof of Theorem 3.2.2: ①⇒② ^s9

![[Lec12.pdf#page=9&height=400]]

*Page type: Handwritten board.*

Proof (Theorem 3.2.2)

*Diagram in the upper right corner: ① ⇒ ② ⇒ ③ ⇒ ①; the arrow ② ⇒ ③ is labelled “obvious”.*

① $\Rightarrow$ ②

$x_1(t), x_2(t), \dots, x_n(t)$ are linearly dependent on $(a,b)$
$\Rightarrow \exists\, C_1, C_2, \dots, C_n \in \mathbb{R}$ such that $|C_1| + |C_2| + \dots + |C_n| \neq 0$

$$
(*)\quad
\begin{cases}
C_1x_1(t) + C_2x_2(t) + \dots + C_nx_n(t) = 0 \qquad \forall t \in (a,b)\\
c_1x_1'(t) + c_2x_2'(t) + \dots + c_nx_n'(t) = 0\\
\dots\dots\dots\dots\dots\dots\dots\dots\dots\dots\\
c_1x_1^{(n-1)}(t) + c_2x_2^{(n-1)}(t) + \dots + c_nx_n^{(n-1)}(t) = 0
\end{cases}
$$

---

## Slide 10 — Proof of Theorem 3.2.2: ①⇒② (end), ③⇒① (beginning) ^s10

![[Lec12.pdf#page=10&height=400]]

*Page type: Handwritten board.*

Regard the system $(*)$ as a system of homogeneous linear algebraic equations in the unknowns $C_1, \dots, C_n$.

We know: $c_1, c_2, \dots, c_n$ exist and at the same time $\neq 0$ (since $|C_1| + \dots + |C_n| \geq 0$)

> [!warning] ⟦T-L12P10⟧ The parenthesis says “$|C_1| + \dots + |C_n| \geq 0$”; the meaning (and [[Lec12-en#^s9|slide 9]]) gives $\neq 0$. Written as on the board.

$\Rightarrow$ The determinant of the matrix of coefficients of $c_1, c_2, \dots, c_n$ equals $0$ $\Rightarrow$

$$
\Rightarrow \quad \mathcal{W}(t) = 0 \qquad \forall t \in (a,b)
$$

③ $\Rightarrow$ ① Consider the algebraic system

$$
(**)\quad
\begin{cases}
C_1x_1(t_0) + C_2x_2(t_0) + \dots + C_nx_n(t_0) = 0\\
C_1x_1'(t_0) + C_2x_2'(t_0) + \dots + C_nx_n'(t_0) = 0\\
\dots\dots\dots\dots\dots\dots\dots\dots\dots\dots\\
C_1x_1^{(n-1)}(t_0) + \dots + C_nx_n^{(n-1)}(t_0) = 0
\end{cases}
$$

---

## Slide 11 — Proof of Theorem 3.2.2: ③⇒① (continued) ^s11

![[Lec12.pdf#page=11&height=400]]

*Page type: Handwritten board.*

It is known that $\mathcal{W}(t_0) = 0$ $\Rightarrow$
$\Rightarrow \exists\, \tilde C_1, \tilde C_2, \dots, \tilde C_n :\ |\tilde C_1| + |\tilde C_2| + \dots + |\tilde C_n| \neq 0$
which form a solution of the system of algebraic equations $(**)$

Consider $x(t) = \tilde C_1x_1(t) + \tilde C_2x_2(t) + \dots + \tilde C_nx_n(t)$

1. $x(t)$ is a solution of the HLDE-$n$.
2. $x(t_0) = \tilde C_1x_1(t_0) + \dots + \tilde C_nx_n(t_0) = 0$ by ③
   $x'(t_0) = 0$
   $\vdots$
   $x^{(n-1)}(t_0) = 0$

But on the other hand $x^*(t) \equiv 0$ is a solution of the HLDE-$n$

Now compare $x(t) = \tilde C_1x_1(t) + \dots + \tilde C_nx_n(t)$ and $x^*(t)$

---

## Slide 12 — Proof of Theorem 3.2.2 (end) and of Corollary 3.2.2 ^s12

![[Lec12.pdf#page=12&height=400]]

*Page type: Handwritten board.*

Note that

$$
\left.\begin{array}{l} x^*(t_0) = 0\\ (x^*)'(t_0) = 0\\ \quad\vdots\\ (x^*)^{(n-1)}(t_0) = 0 \end{array}\right\}
\Rightarrow \text{by the uniqueness theorem for the Cauchy problem with initial data } (t_0, 0, \dots, 0) \Rightarrow x(t) \equiv x^*(t) = 0
$$

$\Rightarrow x(t) = \tilde C_1x_1(t) + \dots + \tilde C_nx_n(t) \equiv 0$ on $(a,b)$, $\quad |\tilde C_1| + \dots + |\tilde C_n| \neq 0$

$\Rightarrow x_1(t), x_2(t), \dots, x_n(t)$ are linearly dependent ∎

**Proof (Corollary 3.2.2)** Follows because the negations of equivalent statements are also equivalent. ∎

---

## Slide 13 — Fundamental system of solutions (FSS) ^s13

![[Lec12.pdf#page=13&height=400]]

*Section: Ch. 3 / (HLDE-$n$). Page type: Typeset slide, 8 / 8.*

**Definition 3.2.2** A set of $n$ linearly independent solutions of an HLDE-n is called a *fundamental system of solutions*.

**Theorem 3.2.3** Every HLDE-n has a fundamental system of solutions.

---

## Slide 14 — Proof of Theorem 3.2.3 ^s14

![[Lec12.pdf#page=14&height=400]]

*Page type: Handwritten board.*

Proof (Theorem 3.2.3) Consider an arbitrary HLDE-$n$ on $(a,b)$.

For this equation we pose the following Cauchy problems

| $t_0 \in (a,b)$ | $t_0$ | … | $t_0$ |
|---|---|---|---|
| $x_0 = 1$, $x_0' = 0$, …, $x_0^{(n-1)} = 0$ — column $(1,0,\dots,0)^T$ | $x_0 = 0$, $x_0' = 1$, …, $x_0^{(n-1)} = 0$ — column $(0,1,0,\dots,0)^T$ | … | $x_0 = 0$, $x_0' = 0$, …, $x_0^{(n-1)} = 1$ — column $(0,\dots,0,1)^T$ |
| $\Downarrow$ $\exists\,\varphi_1(t)$ is a solution of the Cauchy problem | $\Downarrow$ $\exists\,\varphi_2(t)$ is a solution of the Cauchy problem | … | $\Downarrow$ $\exists\,\varphi_n(t)$ is a solution of the Cauchy problem |

$$
\mathcal{W}(t_0) = \begin{vmatrix} 1 & 0 & \dots & 0\\ 0 & 1 & & 0\\ \vdots & 0 & \ddots & \\ 0 & 0 & & 1 \end{vmatrix} = 1 \neq 0 \Rightarrow \varphi_1, \varphi_2, \dots \varphi_n \text{ are linearly independent}
$$

$\Rightarrow$ FSS ∎
