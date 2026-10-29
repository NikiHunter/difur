---
title: "Lecture 11 (part 2)"
lecture: 11
lecture_part: 2
date: 2025-11-13
source: "[[Lec11b.pdf]]"
pdf_pages: 11
printed_slides: 7
type: source-transcript
stage: 1
tags: [diffeq, lecture, source, part-2]
---

# Lecture 11 (part 2) — Linear DEs of higher orders: definitions, the existence and uniqueness theorem

> [!info] Source and numbering
> File `Источники/PDF/Lec11b.pdf` (original name `ode25_26_lecture_11_part2_notes.pdf`), **11 PDF pages**. The numbering `## Slide N` and `^sN` follows the physical pages of the PDF; the same numbers are used in `#page=N`.
> 7 typeset slides (counter `k / 7`), 4 handwritten boards (pages 6, 9–11). The first part of lecture 11 is [[Lec11a-en]].
> Date on the title slide: November 13, 2025. See also [[Source manifest|MANIFEST]] and [[Issues register]].

---

## Slide 1 — Differential equations ^s1

![[Lec11b.pdf#page=1&height=400]]

*Page type: Typeset slide (title), 1 / 7.*

Differential equations. Lecture 11 (part 2). November 13, 2025. © D. E. Apushkinskaya (RUDN).

---

## Slide 2 — Quote of the day: ^s2

![[Lec11b.pdf#page=2&height=400]]

*Page type: Typeset slide, 2 / 7.*

The same text as on [[Lec11a-en#^s2|Lec11a, slide 2]]: TYPICAL METHODS OF PROOF - 3 (proof by lullaby; proof of the ancient Hindus: a picture and the caption “LOOK!”; proof in the style of Terence Tao: “Theorem 3.3.8. Proof: see Exercise 3.4.2. Exercise 3.4.2: Prove Theorem 3.3.8.”).

---

## Slide 3 — Goal of the lecture: ^s3

![[Lec11b.pdf#page=3&height=400]]

*Page type: Typeset slide, 3 / 7.*

We prove the existence and uniqueness theorem for an LDE-$n$.

---

## Slide 4 — Ch. 3. Linear DEs of higher orders ^s4

![[Lec11b.pdf#page=4&height=400]]

*Page type: Typeset slide (chapter title), 4 / 7.*

Ch. 3. Linear DEs of higher orders

---

## Slide 5 — §1. Existence and uniqueness theorem. The LDE-n and its solution ^s5

![[Lec11b.pdf#page=5&height=400]]

*Section: Ch. 3. Linear DEs of higher orders / §1. Existence and uniqueness theorem. Page type: Typeset slide, 5 / 7.*

**Definition 3.1.1** A linear DE of order $n$ (LDE-$n$) is an expression

$$
x^{(n)}(t) + p_1(t)x^{(n-1)}(t) + \dots + p_n(t)x(t) = q(t),
$$

where $p_1(t), \dots, p_n(t) \in C([a, b])$ are given functions.

**Definition 3.1.2** A function $\varphi(t)$ is called a solution of the LDE-$n$ on $(\alpha, \beta)$ if

1. $\varphi \in C^n((\alpha, \beta))$,
2. $\varphi^{(n)}(t) + p_1(t)\varphi^{(n-1)}(t) + \dots + p_n(t)\varphi(t) \equiv q(t)$, $\quad \forall t \in (\alpha, \beta)$,
3. $(t, \varphi(t)) \in G = (\alpha, \beta) \times \mathbb{R}$.

> [!warning] ⟦M-L11bP05⟧ The coefficients are given on the segment $[a,b]$ and the solution on $(\alpha,\beta)$, while Theorem 3.1.1 ([[Lec11b-en#^s8|slide 8]]) and the board ([[Lec11b-en#^s11|slide 11]]) use the interval $(a,b)$; the definition says nothing about the continuity of $q(t)$, although [[Lec11b-en#^s11|slide 11]] uses $Q \in C((a,b))$. Written as on the slide.

---

## Slide 6 — Example and a remark on the domain G ^s6

![[Lec11b.pdf#page=6&height=400]]

*Page type: Handwritten board.*

**Example** $x''' + (t^2+1)\,x' = 2\sin t \;\Rightarrow\;$ LDE-3
$q(t) = 2\sin t$
$p_1(t) = 0$, $p_2(t) = t^2+1$, $p_3(t) = 0$

**Rem.**

ODE: $(t,\varphi(t)) \in G \subset \mathbb{R}^2$

LDE-$n$: $G = (\alpha,\beta)\times\mathbb{R} \subset \mathbb{R}^2$

**Figure:** ![[Lec11b_s06_fig1.png]]
*(left: an arbitrary domain $G$ in the plane $(t, x(t))$; right: a shaded vertical strip $G$ between $t=\alpha$ and $t=\beta$)*

---

## Slide 7 — Solution of the Cauchy problem for an LDE-n ^s7

![[Lec11b.pdf#page=7&height=400]]

*Section: Ch. 3 / §1. Existence and uniqueness theorem. Page type: Typeset slide, 6 / 7, with a handwritten note (the words “$n$ numbers” are circled in red, with “!” above them).*

Fix $t_0 \in (a, b)$ and $n$ numbers $x_0, x_0', \dots, x_0^{(n-1)}$.

**Definition 3.1.3** A solution of the Cauchy problem for the LDE-$n$ with initial data $(t_0, x_0, x_0', \dots, x_0^{(n-1)})$ is a solution $\varphi(t)$ such that

$$
\begin{aligned}
\varphi(t_0) &= x_0,\\
\varphi'(t_0) &= x_0',\\
&\ \,\vdots\\
\varphi^{(n-1)}(t_0) &= x_0^{(n_1)}.
\end{aligned}
$$

> [!warning] ⟦T-L11bP07⟧ The last line of the slide has $x_0^{(n_1)}$; the meaning (and the first line of the slide) gives $x_0^{(n-1)}$. Written as on the slide.

---

## Slide 8 — Existence and uniqueness theorem for an LDE-n ^s8

![[Lec11b.pdf#page=8&height=400]]

*Section: Ch. 3 / §1. Existence and uniqueness theorem. Page type: Typeset slide, 7 / 7.*

**Theorem 3.1.1**

1. $\forall (t_0, x_0, x_0', \dots, x_0^{(n-1)}) \in (a, b) \times \mathbb{R}^n$ there exists a solution of the Cauchy problem defined on $(a, b)$;
2. Two solutions of the Cauchy problem with the same initial data coincide.

---

## Slide 9 — Proof of Theorem 3.1.1: reduction to a system ^s9

![[Lec11b.pdf#page=9&height=400]]

*Page type: Handwritten board.*

Proof: ① $\quad x^{(n)} + p_1(t)x^{(n-1)} + \dots + p_n(t)x = q(t) \quad (*)$

$$
y = \begin{pmatrix} y_1 \\ \vdots \\ y_n \end{pmatrix}
\qquad
\begin{cases}
\dfrac{dy_1}{dt} = y_2\\[2mm]
\dfrac{dy_2}{dt} = y_3\\
\quad\vdots\\
\dfrac{dy_{n-1}}{dt} = y_n\\[2mm]
\dfrac{dy_n}{dt} = -p_n(t)\,y_1 - \dots - p_n(t)\,y_n + q(t)
\end{cases}
$$

> [!warning] ⟦T-L11bP09⟧ In the last equation of the system the coefficient of $y_n$ is written as $p_n(t)$; by the last row of the matrix $\mathbb{P}(t)$ below ($-p_n,\ -p_{n-1},\ \dots,\ -p_1$) it should be $-p_1(t)\,y_n$. Written as on the board.

$(**)\quad \dfrac{dy}{dt} = \mathbb{P}(t)\,y + \mathbb{Q}(t)$, where

$$
\mathbb{P}(t) = \begin{pmatrix} 0 & 1 & 0 & \dots & 0\\ 0 & 0 & 1 & & \\ \vdots & \vdots & & \ddots & \\ 0 & & & & 1\\ -p_n & -p_{n-1} & & \dots & -p_1 \end{pmatrix}
\qquad
\mathbb{Q}(t) = \begin{pmatrix} 0\\ \vdots\\ 0\\ q(t) \end{pmatrix}
$$

---

## Slide 10 — Proof of Theorem 3.1.1: equivalence and the conditions of the theorems ^s10

![[Lec11b.pdf#page=10&height=400]]

*Page type: Handwritten board.*

② $x(t)$ is a solution of the equation $(*)$ $\Rightarrow$ $y(t) = \begin{pmatrix} x(t)\\ x'(t)\\ \vdots\\ x^{(n-1)}(t)\end{pmatrix}$ is a solution of the system $(**)$

$Y(t) = \begin{pmatrix} y_1(t)\\ \vdots\\ y_n(t)\end{pmatrix}$ is a solution of the system $(**)$ $\Rightarrow$ $\begin{aligned} x(t) &= y_1(t)\\ x'(t) &= y_2(t)\\ &\ \,\vdots\\ x^{(n-1)}(t) &= y_n(t)\end{aligned}$

$\Downarrow$

$x(t) = y_1(t)$ is a solution of the equation $(*)$

---

## Slide 11 — Proof of Theorem 3.1.1: checking the conditions ^s11

![[Lec11b.pdf#page=11&height=400]]

*Page type: Handwritten board.*

③ We check that the system $(**)$ satisfies the conditions of Picard's theorem and of the uniqueness theorem for systems

$$
\frac{dy}{dt} = \mathbb{P}(t)\cdot y + \mathbb{Q}(t)
$$

$\mathbb{P}, \mathbb{Q} \in C((a,b)) \Rightarrow f(t,y) = \mathbb{P}(t)\,y + \mathbb{Q}(t) \Rightarrow$
$\Rightarrow f(t,y) \in C((a,b)\times\mathbb{R}^n)$

$\left.\begin{array}{l}\dfrac{dy}{dt} = f(t,y)\\ f\in C(G)\end{array}\right\} \Rightarrow \exists$ a solution of the Cauchy problem

$\dfrac{\partial f}{\partial y} = \mathbb{P}(t) \in C(G) \Rightarrow$ the condition of the uniqueness theorem for systems holds ∎
