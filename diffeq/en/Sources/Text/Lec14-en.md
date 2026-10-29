---
title: "Lecture 14"
lecture: 14
date: 2025-12-11
source: "[[Lec14.pdf]]"
pdf_pages: 9
printed_slides: 6
type: source-transcript
stage: 1
tags: [diffeq, lecture, source, part-2]
---

# Lecture 14 — Inhomogeneous linear equations of order n: general solution, Lagrange's method

> [!info] Source and numbering
> File `Источники/PDF/Lec14.pdf` (original name `ode25_26_lecture_14_notes.pdf`), **9 PDF pages**. The numbering `## Slide N` and `^sN` follows the physical pages of the PDF; the same numbers are used in `#page=N`.
> 6 typeset slides (counter `k / 6`), 3 handwritten boards (pages 6, 8, 9).
> Date on the title slide: December 11, 2025. See also [[Source manifest|MANIFEST]] and [[Issues register]].

---

## Slide 1 — Differential equations ^s1

![[Lec14.pdf#page=1&height=400]]

*Page type: Typeset slide (title), 1 / 6.*

Differential equations. Lecture 14. December 11, 2025. © D. E. Apushkinskaya (RUDN).

---

## Slide 2 — Quote of the day: ^s2

![[Lec14.pdf#page=2&height=400]]

*Page type: Typeset slide, 2 / 6. The quote is given as a picture (a cat having tea) — decorative, not extracted; the text in the picture:*

“Our life is interesting but nerve-racking. That's why we are cheerful but angry.”

---

## Slide 3 — Goal of the lecture: ^s3

![[Lec14.pdf#page=3&height=400]]

*Page type: Typeset slide, 3 / 6.*

- We will get acquainted with the method of variation of arbitrary constants for obtaining a solution of an inhomogeneous linear equation of order $n$ with constant coefficients.

> [!warning] ⟦A-L14P03⟧ The lecture goal says “with constant coefficients”, but in equation (3.4.1) and in Theorem 3.4.2 ([[Lec14-en#^s4|slide 4]], [[Lec14-en#^s7|slide 7]]) the coefficients $p_i(t)$ are variable. Written as on the slide.

---

## Slide 4 — §4. Inhomogeneous linear differential equations of order n (ILDE-n) ^s4

![[Lec14.pdf#page=4&height=400]]

*Section: Ch. 3. Linear DEs of higher orders / §4. ILDE-n. Page type: Typeset slide, 4 / 6.*

$$
x^{(n)} + p_1(t)x^{(n-1)} + \dots + p_n(t)x = q(t), \qquad (3.4.1)
$$

$$
p_1, \dots, p_n, q \in C(a, b)
$$

Consider the corresponding HLDE-n

$$
x^{(n)} + p_1(t)x^{(n-1)} + \dots + p_n(t)x = 0. \qquad (3.4.2)
$$

---

## Slide 5 — General solution of an ILDE-n ^s5

![[Lec14.pdf#page=5&height=400]]

*Section: Ch. 3 / §4. ILDE-n. Page type: Typeset slide, 5 / 6.*

**Theorem 3.4.1** Let $y_1, \dots, y_n$ be an FSS of the homogeneous linear equation (3.4.2), and let $\psi(t)$ be some particular solution of equation (3.4.1).

Then for every solution $x(t)$ of equation (3.4.1) there is a unique set of constants $c_1, \dots, c_n$ such that

$$
x(t) = \psi(t) + c_1y_1(t) + \dots + c_ny_n(t).
$$

---

## Slide 6 — Proof of Theorem 3.4.1 ^s6

![[Lec14.pdf#page=6&height=400]]

*Page type: Handwritten board.*

Proof (Theorem 3.4.1):

$\psi$ is a particular solution, i.e.

$$
\psi^{(n)} + p_1\psi^{(n-1)} + \dots + p_n\psi = q \qquad (*)
$$

Consider one more solution $x = x(t)$

$$
x^{(n)} + p_1x^{(n-1)} + \dots + p_nx = q \qquad (**)
$$

$$
(**) - (*) = (x-\psi)^{(n)} + p_1(x-\psi)^{(n-1)} + \dots + p_n(x-\psi) = 0
$$

$\Rightarrow (x-\psi)$ is a solution of the homogeneous equation (3.4.2)

By the theorem on the general solution of an HLDE-$n$ $\Rightarrow$

$\Rightarrow \exists$ a unique set $c_1, c_2, \dots, c_n$:

$$
x - \psi \equiv c_1y_1 + c_2y_2 + \dots + c_ny_n \qquad ∎
$$

---

## Slide 7 — Lagrange's method (method of variation of arbitrary constants) ^s7

![[Lec14.pdf#page=7&height=400]]

*Section: Ch. 3 / §4. ILDE-n. Page type: Typeset slide, 6 / 6, with a handwritten note “$\alpha_1' = \alpha_1'(t)$” (an arrow to the first equation of the system).*

Let $y_1, \dots, y_n$ be an FSS of the homogeneous linear equation (3.4.2).

**Theorem 3.4.2** Let the functions $\alpha_1(t), \dots, \alpha_n(t) \in C^1(a, b)$ satisfy the system of equations

$$
\begin{cases}
\alpha_1'y_1 + \dots + \alpha_n'(t)y_n = 0\\
\alpha_1'y_1' + \dots + \alpha_n'(t)y_n' = 0\\
\dots\dots\dots\dots\dots\dots\dots\dots\\
\alpha_1'y_1^{(n-2)} + \dots + \alpha_n'(t)y_n^{(n-2)} = 0\\
\alpha_1'y_1^{(n-1)} + \dots + \alpha_n'(t)y_n^{(n-1)} = q
\end{cases}
$$

Then the function $\psi = \alpha_1y_1 + \dots + \alpha_ny_n$ is a solution of equation (3.4.1).

---

## Slide 8 — Proof of Theorem 3.4.2 (beginning) ^s8

![[Lec14.pdf#page=8&height=400]]

*Page type: Handwritten board.*

Proof (Theorem 3.4.2):

We show that $\psi = \alpha_1(t)y_1(t) + \dots + \alpha_n(t)y_n(t)$ is a solution of (3.4.1)

$$
\psi' = \alpha_1y_1' + \dots + \alpha_ny_n' + \underbrace{\alpha_1'y_1 + \dots + \alpha_n'y_n}_{\overset{\shortparallel}{0}\ \text{by the hypothesis of Theorem 3.4.2}}
$$

$$
\psi'' = \alpha_1y_1'' + \dots + \alpha_ny_n'' + \underbrace{\alpha_1'y_1' + \dots + \alpha_n'y_n'}_{\overset{\shortparallel}{0}}
$$

$$
\dots\dots\dots\dots\dots\dots\dots
$$

$$
\psi^{(n)} = \alpha_1y_1^{(n)} + \dots + \alpha_ny_n^{(n)} + \underbrace{\alpha_1'y_1^{(n-1)} + \dots + \alpha_n'y_n^{(n-1)}}_{\overset{\shortparallel}{q(t)}}
$$

Substitute $\psi$ into the equation

$$
\psi^{(n)} + p_1(t)\psi^{(n-1)} + \dots + p_n(t)\psi =
$$

---

## Slide 9 — Proof of Theorem 3.4.2 (end); an example for n = 2 ^s9

![[Lec14.pdf#page=9&height=400]]

*Page type: Handwritten board.*

$$
= \alpha_1\underbrace{\bigl(y_1^{(n)} + p_1(t)y_1^{(n-1)} + \dots + p_n(t)y_1\bigr)}_{\overset{\shortparallel}{0}} +
$$

$$
+ \alpha_2\underbrace{(\dots\dots)}_{=0} + \dots + \alpha_n\underbrace{(\dots\dots)}_{=0} + q(t) = q(t) \qquad ∎
$$

**Example:** $x'' + p_1(t)x' + p_2(t)x = f(t)$

$$
\begin{cases} x_1\alpha_1' + x_2\alpha_2' = 0\\ x_1'\alpha_1' + x_2'\alpha_2' = f(t) \end{cases}
\Rightarrow\quad
\alpha_1'(t) = -\frac{x_2f(t)}{W[x_1x_2]}, \qquad \alpha_2'(t) = -\frac{x_1f(t)}{W[x_1x_2]}
$$

$$
\Rightarrow \quad \alpha_1(t) = -\int\frac{x_2f(t)}{W[x_1,x_2]}\,dt + C_1
$$

$$
\alpha_2(t) = -\int\frac{x_1f(t)}{W[x_1,x_2]}\,dt + C_2
$$

> [!warning] ⟦M-L14P09⟧ A likely sign error: for $W[x_1,x_2] = x_1x_2' - x_2x_1'$ Cramer's rule applied to this system gives $\alpha_1' = -\dfrac{x_2f}{W}$, but $\alpha_2' = +\dfrac{x_1f}{W}$. On the board $\alpha_2'$ and $\alpha_2$ carry the sign “$-$”. The definition of $W[x_1,x_2]$ is not given on the board. Written as on the board; not corrected.
