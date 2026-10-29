---
title: "Lecture 15"
lecture: 15
date: 2025-12-11
source: "[[Lec15.pdf]]"
pdf_pages: 35
printed_slides: 23
type: source-transcript
stage: 1
tags: [diffeq, lecture, source, part-2]
---

# Lecture 15 — Linear systems of DEs: existence and uniqueness, homogeneous systems, the fundamental matrix, inhomogeneous systems, Lagrange's and Euler's methods

> [!info] Source and numbering
> File `Источники/PDF/Lec15.pdf` (original name `ode25_26_lecture_15_notes.pdf`), **35 PDF pages**. The numbering `## Slide N` and `^sN` follows the physical pages of the PDF; the same numbers are used in `#page=N`.
> 23 typeset slides (counter `k / 23`), 12 handwritten boards (pages 9, 12–14, 17, 19, 21, 22, 25, 27, 28, 34).
> Date on the title slide: December 11, 2025 — **the same as for lecture 14**; the quote of the day is also the same — ⟦S-L15P01⟧. See also [[Source manifest|MANIFEST]] and [[Issues register]].

---

## Slide 1 — Differential equations ^s1

![[Lec15.pdf#page=1&height=400]]

*Page type: Typeset slide (title), 1 / 23.*

Differential equations. Lecture 15. December 11, 2025. © D. E. Apushkinskaya (RUDN).

---

## Slide 2 — Quote of the day: ^s2

![[Lec15.pdf#page=2&height=400]]

*Page type: Typeset slide, 2 / 23. The same picture as on [[Lec14-en#^s2|Lec14, slide 2]] (decorative, not extracted):* “Our life is interesting but nerve-racking. That's why we are cheerful but angry.”

---

## Slide 3 — Goal of the lecture: ^s3

![[Lec15.pdf#page=3&height=400]]

*Page type: Typeset slide, 3 / 23.*

- We give a number of statements about a homogeneous linear system and the fundamental matrix.
- We prove the theorem on the general solution of a homogeneous linear system.
- We state the general form of a fundamental matrix.
- We prove the theorem on the general solution of an inhomogeneous linear system.
- We examine Lagrange's and Euler's methods for inhomogeneous linear systems.

---

## Slide 4 — Ch. 4. Linear systems of DEs ^s4

![[Lec15.pdf#page=4&height=400]]

*Page type: Typeset slide (chapter title), 4 / 23.*

Ch. 4. Linear systems of DEs

---

## Slide 5 — §1. Existence and uniqueness ^s5

![[Lec15.pdf#page=5&height=400]]

*Section: Ch. 4. Linear systems of DEs / §1. Existence and uniqueness. Page type: Typeset slide, 5 / 23.*

$$
\begin{aligned}
\frac{dx_1}{dt} &= p_{11}(t)x_1 + p_{12}(t)x_2 + \dots + p_{1n}(t)x_n + q_1(t)\\
\frac{dx_2}{dt} &= p_{21}(t)x_1 + p_{22}(t)x_2 + \dots + p_{2n}(t)x_n + q_2(t)\\
&\dots\dots\dots\dots\dots\dots\dots\dots\dots\dots\dots\dots\\
\frac{dx_n}{dt} &= p_{n1}(t)x_1 + p_{n2}(t)x_2 + \dots + p_{nn}(t)x_n + q_n(t)
\end{aligned}
$$

$x_1, \dots, x_n$ are independent functions
$p_{11}, \dots, p_{nn}, q_1, \dots, q_n \in C[a, b]$ are given functions.

This is a *linear system* of differential equations.

> [!warning] ⟦A-L15P05⟧ “$x_1,\dots,x_n$ are independent functions” — the meaning is probably “unknown functions” (as opposed to the “given” $p_{ij}, q_i$). Written as on the slide.

---

## Slide 6 — Vector form of a linear system ^s6

![[Lec15.pdf#page=6&height=400]]

*Section: Ch. 4 / §1. Page type: Typeset slide, 6 / 23.*

$$
\mathbb{P}(t) = \begin{pmatrix} p_{11}(t) & \dots & p_{1n}(t)\\ \dots & \dots & \dots\\ p_{n1}(t) & \dots & p_{nn}(t) \end{pmatrix}
$$

$$
Q(t) = \begin{pmatrix} q_1\\ \vdots\\ q_n \end{pmatrix}, \qquad x(t) = \begin{pmatrix} x_1\\ \vdots\\ x_n \end{pmatrix}
$$

$$
\frac{dx}{dt} = \mathbb{P}(t)x + Q(t) =: f(t, x)
$$

---

## Slide 7 — Existence and uniqueness theorem ^s7

![[Lec15.pdf#page=7&height=400]]

*Section: Ch. 4 / §1. Page type: Typeset slide, 7 / 23.*

**Theorem 4.1.1** Let $\mathbb{P}(t), Q(t) \in C[a, b]$. Then

1. $\forall (t_0, x_0) \in (a, b) \times \mathbb{R}^n$ there exists a solution of the Cauchy problem.
2. $G = (a, b) \times \mathbb{R}^n$ is a uniqueness domain.
3. Every complete solution is defined on $(a, b)$.

**Corollary** Let $\varphi_1$, $\varphi_2$ be solutions of a linear system on $(a, b)$, and let there exist $t_0 \in (a, b)$ such that $\varphi_1(t_0) = \varphi_2(t_0)$.
Then $\varphi_1 \equiv \varphi_2$ on $(a, b)$.

---

## Slide 8 — §2. Homogeneous linear systems ^s8

![[Lec15.pdf#page=8&height=400]]

*Section: Ch. 4 / §2. Homogeneous linear systems. Page type: Typeset slide, 8 / 23.*

Our system is homogeneous if $Q(t) \equiv 0$, i.e.

$$
\frac{dx}{dt} = \mathbb{P}(t)x, \qquad x \in \mathbb{R}^n, \quad \mathbb{P} \in C([a, b]).
$$

**Theorem 4.2.1** The set of solutions of a homogeneous linear system is a linear space.

---

## Slide 9 — Proof of Theorem 4.2.1 ^s9

![[Lec15.pdf#page=9&height=400]]

*Page type: Handwritten board.*

Proof (Theorem 4.2.1):

① $x(t)$ is a solution of the homogeneous linear system $\dfrac{dx}{dt} = \mathbb{P}(t)x$, $\quad x = \begin{pmatrix}x_1\\ \vdots\\ x_n\end{pmatrix}$, $\quad \alpha \in \mathbb{R}^1$

$$
\frac{d(\alpha x)}{dt} = \alpha\frac{dx}{dt} = \alpha(\mathbb{P}(t)x) = \mathbb{P}(t)(\alpha x) \Rightarrow
$$

$\Rightarrow (\alpha x)$ is a solution

② $x_1, x_2$ are solutions of the homogeneous linear system, i.e. $\dfrac{dx_1}{dt} = \mathbb{P}(t)x_1$, $\quad \dfrac{dx_2}{dt} = \mathbb{P}(t)x_2$

$$
\Rightarrow \frac{d(x_1+x_2)}{dt} = \frac{dx_1}{dt} + \frac{dx_2}{dt} = \mathbb{P}(t)x_1 + \mathbb{P}(t)x_2 =
$$

$$
= \mathbb{P}(t)[x_1 + x_2] \Rightarrow (x_1+x_2) \text{ is a solution} \qquad ∎
$$

---

## Slide 10 — Linear independence of solutions ^s10

![[Lec15.pdf#page=10&height=400]]

*Section: Ch. 4 / §2. Page type: Typeset slide, 9 / 23.*

**Definition 4.2.1** Vector functions $x_1(t), \dots, x_m(t)$ are called *linearly dependent* on $(a, b)$ if $\exists\, c_1, \dots, c_m \in \mathbb{R}$ such that

$$
c_1x_1(t) + \dots + c_mx_m(t) \equiv 0 \quad \forall t \in (a, b),
$$

$$
|c_1| + \dots + |c_m| \neq 0.
$$

Vector functions $x_1(t), \dots, x_m(t)$ are called *linearly independent* on $(a, b)$ if they are not linearly dependent.

---

## Slide 11 — The determinant W(t) and Theorem 4.2.2 ^s11

![[Lec15.pdf#page=11&height=400]]

*Section: Ch. 4 / §2. Page type: Typeset slide, 10 / 23.*

**Definition 4.2.2** Let $x_1(t), \dots, x_n(t)$ be solutions of a homogeneous linear system in $\mathbb{R}^n$.

$$
W(t) := \det(x_1(t), \dots, x_n(t)).
$$

**Theorem 4.2.2** The following three statements are equivalent.

1. $x_1(t), \dots, x_n(t)$ are linearly dependent on $(a, b)$;
2. $W(t) \equiv 0$ $\quad\forall t \in (a, b)$;
3. $\exists\, t_0 \in (a, b)$ such that $W(t_0) = 0$.

---

## Slide 12 — Remark: the Wronskian of an equation and the determinant of a system ^s12

![[Lec15.pdf#page=12&height=400]]

*Page type: Handwritten board (split into two halves by a vertical line).*

**Remark**

*Left:* $x^{(n)} + p_1(t)x^{(n-1)} + \dots + p_n(t)x = 0$

$$
\mathcal{W}(t) = \begin{vmatrix} x_1(t) & x_2(t) & \dots & x_n(t)\\ x_1'(t) & x_2'(t) & \dots & x_n'(t)\\ \dots & \dots & \dots & \dots\\ x_1^{(n-1)}(t) & x_2^{(n-1)}(t) & \dots & x_n^{(n-1)}(t) \end{vmatrix}
$$

Wronskian

*Right:* $\dfrac{dx}{dt} = \mathbb{P}(t)x$, $\quad x = x(t) \in \mathbb{R}^n$

$$
W(t) = |x_1(t)\ x_2(t) \dots x_n(t)| = \left| \begin{pmatrix} x_{11}(t)\\ x_{12}(t)\\ \vdots\\ x_{1n}(t) \end{pmatrix} \begin{pmatrix} x_{21}(t)\\ x_{22}(t)\\ \vdots\\ x_{2n}(t) \end{pmatrix} \dots \begin{pmatrix} x_{n1}(t)\\ x_{n2}(t)\\ \vdots\\ x_{nn}(t) \end{pmatrix} \right|
$$

*Below, in a red frame:* **Do not confuse!!!**

---

## Slide 13 — Proof of Theorem 4.2.2 (beginning) ^s13

![[Lec15.pdf#page=13&height=400]]

*Page type: Handwritten board.*

Proof (of Theorem 4.2.2)

*Diagram in the upper right corner: ① ⇒ ② ⇒ ③ ⇒ ①; the arrow ② ⇒ ③ is labelled “obvious”.*

① $\Rightarrow$ ②

$x_1(t), \dots, x_n(t)$ are linearly dependent $\Rightarrow$
$\Rightarrow \exists\, C_1, C_2, \dots, C_n :\ |C_1| + |C_2| + \dots + |C_n| \neq 0$

$$
c_1x_1(t) + \dots + c_nx_n(t) = 0
$$

$\Updownarrow$

$x(t)\cdot C = 0$, where $x(t) = \begin{pmatrix}x_1\\ x_2\\ \vdots\\ x_n\end{pmatrix}$, $\quad C = \begin{pmatrix}c_1\\ c_2\\ \vdots\\ c_n\end{pmatrix}$

$\Rightarrow \det x(t) = W(t) = 0$

③ $\Rightarrow$ ① $\quad \exists\, t_0 \in (a,b) :\ W(t_0) = 0$

$\Downarrow$

> [!warning] ⟦A-L15P13⟧ Here and on [[Lec15-en#^s14|slide 14]] the matrix with columns $x_1(t),\dots,x_n(t)$ is denoted by the same letter $x(t)$ and written as a column $(x_1,\dots,x_n)^T$; by the meaning (since $\det x(t)$ is taken) it is a matrix $(x_1(t)\ \dots\ x_n(t))$. Written as on the board.

---

## Slide 14 — Proof of Theorem 4.2.2 (end) ^s14

![[Lec15.pdf#page=14&height=400]]

*Page type: Handwritten board.*

consider $x(t_0)\cdot C = 0$, $\quad x(t_0) = \begin{pmatrix}x_1(t_0)\\ \vdots\\ x_n(t_0)\end{pmatrix}$, $\quad C = \begin{pmatrix}c_1\\ \vdots\\ c_n\end{pmatrix} \in \mathbb{R}^n$

$$
\det x(t_0) = W(t_0) = 0 \Rightarrow \exists\, C^* = \begin{pmatrix}c_1^*\\ \vdots\\ c_n^*\end{pmatrix} \neq 0 :
$$

$$
x(t_0)\cdot C^* = 0
$$

But! $\quad x(t_0)\cdot C^* = c_1^*\cdot x_1(t_0) + c_2^*x_2(t_0) + \dots + c_n^*x_n(t_0) = 0$, $\quad C^* \neq \begin{pmatrix}0\\ \vdots\\ 0\end{pmatrix}$

$\Rightarrow x_1(t), x_2(t), \dots, x_n(t)$ are linearly dependent ∎

> [!warning] ⟦M-L15P14⟧ The passage from $c_1^*x_1(t_0)+\dots+c_n^*x_n(t_0)=0$ (at one point $t_0$) to linear dependence on the whole of $(a,b)$ is not justified on the board: for the solution $c_1^*x_1(t)+\dots+c_n^*x_n(t)$ one has to refer to uniqueness (the corollary of Theorem 4.1.1, [[Lec15-en#^s7|slide 7]]), as is done for equations of order $n$ ([[Lec12-en#^s12|Lec12, slide 12]]). Written as on the board; see [[Gaps|Gaps]].

---

## Slide 15 — Corollary of Theorem 4.2.2 ^s15

![[Lec15.pdf#page=15&height=400]]

*Section: Ch. 4 / §2. Page type: Typeset slide, 11 / 23.*

**Corollary** The following three statements are equivalent.

1. $x_1(t), \dots, x_n(t)$ are linearly independent on $(a, b)$;
2. $W(t) \neq 0$ $\quad\forall t \in (a, b)$;
3. $\exists\, t_0 \in (a, b)$ such that $W(t_0) \neq 0$.

---

## Slide 16 — Fundamental matrix ^s16

![[Lec15.pdf#page=16&height=400]]

*Section: Ch. 4 / §2. Page type: Typeset slide, 12 / 23.*

**Definition 4.2.3** Let $x_1(t), \dots, x_n(t)$ be linearly independent solutions of a homogeneous linear system in $\mathbb{R}^n$. The matrix

$$
\Phi(t) = (x_1(t) \dots x_n(t))
$$

is called a *fundamental matrix*.

**Theorem 4.2.3** A fundamental matrix exists.

---

## Slide 17 — Proof of Theorem 4.2.3 ^s17

![[Lec15.pdf#page=17&height=400]]

*Page type: Handwritten board.*

Proof (Theorem 4.2.3)

Consider $e_i = \begin{pmatrix}0\\ \vdots\\ 1\\ \vdots\\ 0\end{pmatrix} \to i$, $\quad 1 \le i \le n$

fix $t_0 \in (a,b)$

By the existence theorem for the solution of the Cauchy problem with initial data $(t_0, e_i)$

$\Rightarrow \exists\, x_i(t) :\ x_i(t_0) = e_i$ *(circled)*

Form the matrix

$$
\Phi(t) = (x_1(t)\ x_2(t)\ \dots\ x_n(t))
$$

$$
\det\Phi(t_0) = W(t_0) = \det(e_1\ e_2 \dots e_n) = \det E = 1 \neq 0
$$

$\Rightarrow x_1(t), x_2(t), \dots, x_n(t)$ are linearly independent $\Rightarrow$
$\Rightarrow \Phi(t)$ is a fundamental matrix ∎

---

## Slide 18 — General solution of a homogeneous linear system ^s18

![[Lec15.pdf#page=18&height=400]]

*Section: Ch. 4 / §2. Page type: Typeset slide, 13 / 23.*

**Theorem 4.2.4** Let $\Phi(t)$ be a fundamental matrix.

For every solution $x(t)$ of the homogeneous linear system $\exists$ a unique vector $c \in \mathbb{R}^n$ such that

$$
x(t) = \Phi(t)\cdot c.
$$

---

## Slide 19 — Proof of Theorem 4.2.4 ^s19

![[Lec15.pdf#page=19&height=400]]

*Page type: Handwritten board.*

Proof (Theorem 4.2.4):

Let $x(t)$ be some solution of the homogeneous linear system and let $t_0 \in (a,b)$

Consider the linear algebraic system

$$
\Phi(t_0)\cdot C = x(t_0)
$$

$\det\Phi(t_0) = W(t_0) \neq 0 \Rightarrow \exists!$ a solution $C^* \in \mathbb{R}^n$:

$$
\Phi(t_0)\cdot C^* = x(t_0)
$$

Consider $\varphi(t) = \Phi(t)\cdot C^*$

$$
\left.\begin{array}{l} \varphi(t_0) = \Phi(t_0)\cdot C^* = x(t_0)\\ \varphi(t) \text{ is a solution of the homogeneous linear system} \end{array}\right\} \Rightarrow \text{By uniqueness } \varphi(t) \equiv x(t)\ \forall t \qquad ∎
$$

---

## Slide 20 — General form of a fundamental matrix ^s20

![[Lec15.pdf#page=20&height=400]]

*Section: Ch. 4 / §2. Page type: Typeset slide, 14 / 23.*

**Theorem 4.2.5** Let $\Phi(t)$ be a fundamental matrix.

The set of all fundamental matrices coincides with the set of matrices of the form

$$
\{\Phi(t)\mathbb{A} : \mathbb{A} - \text{a constant matrix of size} (n \times n), \det\mathbb{A} \neq 0\}
$$

---

## Slide 21 — Proof of Theorem 4.2.5 (beginning) ^s21

![[Lec15.pdf#page=21&height=400]]

*Page type: Handwritten board.*

Proof (Theorem 4.2.5):

① Let $\Phi_1(t)$ be another fundamental matrix

$$
\Phi_1(t) = (\varphi_1\ \varphi_2\ \dots\ \varphi_n)
$$

*(caption in red:)* the columns $\Phi_1$ are solutions of the system

By Theorem 4.2.4 $\exists\, c_1, c_2, \dots c_n \in \mathbb{R}^n$ such that

$$
\varphi_1 = \Phi c_1, \quad \varphi_2 = \Phi c_2, \quad \dots, \quad \varphi_n = \Phi c_n
$$

But then

$$
\Phi_1 = (\Phi c_1\ \ \Phi c_2\ \dots\ \Phi c_n) = \Phi\cdot\tilde C
$$

$$
\underbrace{\det\Phi_1}_{\neq 0} = \underbrace{\det\Phi}_{\neq 0}\cdot\det\tilde C \Rightarrow \det\tilde C \neq 0
$$

---

## Slide 22 — Proof of Theorem 4.2.5 (end) ^s22

![[Lec15.pdf#page=22&height=400]]

*Page type: Handwritten board.*

$\Rightarrow$ we get that every fundamental matrix $\Phi_1$ can be written as

$$
\Phi_1 = \Phi\cdot\tilde C
$$

② Conversely: consider the matrix $\Phi(t)\cdot\mathbb{A}$, where $\det\mathbb{A} \neq 0$, $\mathbb{A}$ is a constant $(n\times n)$ matrix

$\Rightarrow$ Each column of $\Phi(t)\cdot\mathbb{A}$ is a linear combination of solutions

$$
\det(\Phi\mathbb{A}) = \underbrace{\det\Phi}_{\neq 0}\cdot\underbrace{\det\mathbb{A}}_{\neq 0} \Rightarrow
$$

$\Rightarrow \det(\Phi\mathbb{A}) \neq 0 \Rightarrow \Phi\mathbb{A}$ is a fundamental matrix ∎

---

## Slide 23 — Theorem 4.2.6 (with a proof) ^s23

![[Lec15.pdf#page=23&height=400]]

*Section: Ch. 4 / §2. Page type: Typeset slide, 15 / 23, with handwritten insertions.*

*Handwritten insertion at the top:* $\dfrac{dx}{dt} = \mathbb{P}(t)x$, $\quad x = x(t) \in \mathbb{R}^n$

**Theorem 4.2.6** $\Phi$ is a fundamental matrix $\quad\Rightarrow\quad \dfrac{d\Phi}{dt} = \mathbb{P}(t)\Phi$

*Handwritten proof on the slide:*

**Proof** Let $\Phi = (\varphi_1, \varphi_2, \dots, \varphi_n)$

$$
\frac{d\Phi}{dt} = \left(\frac{d\varphi_1}{dt}\ \ \frac{d\varphi_2}{dt}\ \dots\ \frac{d\varphi_n}{dt}\right) =
$$

$$
= (\mathbb{P}(t)\varphi_1\ \ \mathbb{P}(t)\varphi_2\ \dots\ \mathbb{P}(t)\varphi_n) = \mathbb{P}(t)\Phi \qquad ∎
$$

---

## Slide 24 — §3. Inhomogeneous linear systems ^s24

![[Lec15.pdf#page=24&height=400]]

*Section: Ch. 4 / §3. Inhomogeneous linear systems. Page type: Typeset slide, 16 / 23.*

$$
\frac{dx}{dt} = \mathbb{P}(t)x + Q(t), \quad Q(t) \in \mathbb{R}^n, \qquad (4.3.1)
$$

$$
\frac{dx}{dt} = \mathbb{P}(t)x \qquad (4.3.2)
$$

**Theorem 4.3.1** Let $\varphi(t)$ be a solution of system (4.3.1), and let $\Phi(t)$ be a fundamental matrix of the homogeneous system (4.3.2).

Then for every solution $x(t)$ of system (4.3.1) *there is a unique* vector $c \in \mathbb{R}^n$ such that

$$
x(t) = \Phi(t)c + \varphi(t).
$$

---

## Slide 25 — Proof of Theorem 4.3.1 ^s25

![[Lec15.pdf#page=25&height=400]]

*Page type: Handwritten board.*

Proof (Theorem 4.3.1)

Let $x(t)$ be an arbitrary solution of the inhomogeneous linear system $\dfrac{dx}{dt} = \mathbb{P}(t)x + Q(t)$

and let $\varphi(t)$ be a particular solution of the inhomogeneous linear system $\dfrac{dx}{dt} = \mathbb{P}(t)x + Q(t)$

$$
\left.\begin{array}{l} \dfrac{dx}{dt} = \mathbb{P}(t)x + Q(t)\\[2mm] \dfrac{d\varphi}{dt} = \mathbb{P}(t)\varphi + Q(t) \end{array}\right\} \Rightarrow \frac{d(x-\varphi)}{dt} = \mathbb{P}(t)\cdot(x-\varphi)
$$

$$
\Rightarrow \exists!\, c \in \mathbb{R}^n :\quad x - \varphi = \Phi(t)c \qquad ∎
$$

---

## Slide 26 — Lagrange's method (method of variation of an arbitrary constant) ^s26

![[Lec15.pdf#page=26&height=400]]

*Section: Ch. 4 / §3. Page type: Typeset slide, 17 / 23, with a handwritten insertion (in a green frame).*

We look for a particular solution of system (4.3.1) in the form

$$
\varphi(t) = \Phi(t)\cdot\alpha(t), \qquad \alpha \in C^1([a, b]) - \text{a vector function},
$$

and $\Phi(t)$ is a fundamental matrix of system (4.3.2).

$$
\mathbb{P}\varphi + Q = \frac{d\varphi}{dt} = \frac{d\Phi}{dt}\alpha + \Phi\frac{d\alpha}{dt} = \mathbb{P}\Phi\alpha + \Phi\frac{d\alpha}{dt} = \mathbb{P}\varphi + \Phi\frac{d\alpha}{dt}
$$

$$
\Phi\frac{d\alpha}{dt} = Q \qquad \text{\it (handwritten, boxed:)}\ \Phi^{-1}\Bigl(\Phi\frac{d\alpha}{dt}\Bigr) = \Phi^{-1}Q
$$

$$
\det\Phi(t) \neq 0 \quad\Rightarrow\quad \exists\,\Phi^{-1}(t) \in C([a, b]) \quad\Rightarrow\quad \frac{d\alpha}{dt} = \Phi^{-1}Q
$$

$$
\alpha = \int\Phi^{-1}Q\,dt \quad\Rightarrow\quad \varphi = \Phi\int\Phi^{-1}Q\,dt
$$

---

## Slide 27 — Example: a first-order linear DE (n = 1) ^s27

![[Lec15.pdf#page=27&height=400]]

*Page type: Handwritten board.*

**Example** Consider a first-order linear DE $(n = 1)$

$$
\begin{cases} \dfrac{dx}{dt} = p(t)x + q(t), \quad t \in (a,b), \quad x \in \mathbb{R}\\[2mm] \dfrac{dx}{dt} = p(t)x \end{cases}
$$

$$
\frac{dx}{dt} = p(t)x \Rightarrow \frac{dx}{x} = p(t)dt \Rightarrow \ln|x| = \int p(t)dt \Rightarrow
$$

$$
\Rightarrow x = e^{\int p(t)dt}
$$

$$
\Rightarrow \Phi(t) = e^{\int p(t)dt} - \text{“fundamental matrix”}
$$

(caption: this solution is non-zero)

$$
\underset{\text{particular solution}}{\varphi(t)} = \Bigl[\Phi\int\Phi^{-1}Q\,dt\Bigr] = \underbrace{e^{\int p(t)dt}}_{\Phi}\Bigl(\int\underbrace{e^{-\int p(t)dt}}_{\Phi^{-1}}\cdot\underbrace{q(t)}_{Q}dt\Bigr)
$$

---

## Slide 28 — Example (end) ^s28

![[Lec15.pdf#page=28&height=400]]

*Page type: Handwritten board.*

$$
\Rightarrow x(t) = \bigl[\Phi(t)\cdot c + \varphi(t)\bigr] =
$$

$$
= e^{\int p(t)dt}\cdot c + e^{\int p(t)dt}\Bigl(\int e^{-\int p(t)dt}\cdot q(t)\,dt\Bigr) =
$$

$$
= e^{\int p(t)dt}\Bigl[c + \int e^{-\int p(t)dt}\cdot q(t)\,dt\Bigr]
$$

---

## Slide 29 — §4. Euler's method ^s29

![[Lec15.pdf#page=29&height=400]]

*Section: Ch. 4 / §4. Euler's method. Page type: Typeset slide, 18 / 23, with a handwritten note “$\dfrac{dx}{dt} = \mathbb{A}\cdot x$” and $x(t) = \gamma e^{\lambda t}$ highlighted.*

Euler's method is a method for constructing $\Phi(t)$ when $\mathbb{P}(t) = \mathbb{A} = (a_{ij})$, $a_{ij} \in \mathbb{R}$, is a constant matrix of size $(n \times n)$.

Consider a vector $\gamma \in \mathbb{R}^n$, a number $\lambda \in \mathbb{C}$ and the function $x(t) = \gamma e^{\lambda t}$.

The question arises: for which values of $\gamma$ and $\lambda$ is the function $x(t)$ a solution of the system?

$$
\frac{d}{dt}\left(\gamma e^{\lambda t}\right) = \gamma\frac{d}{dt}e^{\lambda t} = \lambda\gamma e^{\lambda t} = \mathbb{A}\gamma e^{\lambda t}
$$

$$
\gamma e^{\lambda t} - \text{solution} \;\Leftrightarrow\; \mathbb{A}\gamma = \lambda\gamma
$$

We are interested in nonzero solutions, i.e. $\gamma \neq 0$.

- $\lambda$ is an eigenvalue of the matrix $\mathbb{A}$,
- $\gamma$ is an eigenvector corresponding to $\lambda$

> [!warning] ⟦M-L15P29⟧ Here $\gamma \in \mathbb{R}^n$, although $\lambda \in \mathbb{C}$; on [[Lec15-en#^s32|slide 32]] for a complex $\lambda$ the conjugate vector $\bar\gamma$ is taken, i.e. $\gamma$ is in fact complex. Written as on the slide.

---

## Slide 30 — The equation for the eigenvalues of A ^s30

![[Lec15.pdf#page=30&height=400]]

*Section: Ch. 4 / §4. Page type: Typeset slide, 19 / 23.*

$$
\mathbb{A}\gamma = \lambda\gamma = \lambda\mathbb{E}\gamma
$$

$$
\Updownarrow
$$

$$
(\mathbb{A} - \lambda\mathbb{E})\,\gamma = 0, \text{ since } \gamma \neq 0
$$

$$
\Updownarrow
$$

$$
\det(\mathbb{A} - \lambda\mathbb{E}) = 0
$$

- $n$ roots counted with multiplicity.
- The roots can be real or complex.
- A complex root always comes together with its complex conjugate.

---

## Slide 31 — 1. All eigenvalues of the matrix A are real and simple ^s31

![[Lec15.pdf#page=31&height=400]]

*Section: Ch. 4 / §4. Page type: Typeset slide, 20 / 23.*

$\lambda_1, \dots, \lambda_n$ are the eigenvalues of the matrix $\mathbb{A}$, $\forall i, j$ $\lambda_i \in \mathbb{R}$, $\lambda_i \neq \lambda_j$, $i \neq j$.

Find the corresponding eigenvectors $\gamma_1, \dots, \gamma_n$.

Then

$$
\Phi(t) = \left(\gamma_1e^{\lambda_1t} \dots \gamma_ne^{\lambda_nt}\right)
$$

fundamental matrix.

---

## Slide 32 — 2. The matrix A has simple complex eigenvalues ^s32

![[Lec15.pdf#page=32&height=400]]

*Section: Ch. 4 / §4. Page type: Typeset slide, 21 / 23.*

$\lambda = a + bi$ and let $\gamma$ be an eigenvector corresponding to $\lambda$

$\exists\ \bar\lambda = a - bi$ and $\bar\gamma$ is an eigenvector corresponding to $\bar\lambda$

$$
\mathbb{A}\gamma = \lambda\gamma \quad\Rightarrow\quad \overline{\mathbb{A}\gamma} = \overline{\lambda\gamma} \quad\Rightarrow\quad \mathbb{A}\bar\gamma = \bar\lambda\bar\gamma
$$

Consider the complex solutions $\varphi(t) = \gamma e^{\lambda t}$ and $\overline{\varphi}(t) = \bar\gamma e^{\bar\lambda t}$

Introduce the functions:

$$
\psi_1 = \frac{\varphi + \bar\varphi}{2} = \operatorname{Re}\varphi, \qquad \psi_2 = \frac{\varphi - \bar\varphi}{2i} = \operatorname{Im}\varphi
$$

---

## Slide 33 — 2. Simple complex eigenvalues (continued) ^s33

![[Lec15.pdf#page=33&height=400]]

*Section: Ch. 4 / §4. Page type: Typeset slide, 22 / 23.*

$\psi_1$ and $\psi_2$ are real solutions

$$
\Phi(t) = (\varphi\ \bar\varphi\ \varphi_3\ \dots\ \varphi_n) - \text{fundamental matrix}
$$

Then

$$
\Psi(t) = (\psi_1\ \psi_2\ \varphi_3\ \dots\ \varphi_n)
$$

real fundamental matrix.

We can proceed in this way with all complex-conjugate solutions.

---

## Slide 34 — Justification of the real fundamental matrix ^s34

![[Lec15.pdf#page=34&height=400]]

*Page type: Handwritten board.*

$$
\Psi(t) = (\psi_1\ \psi_2\ \varphi_3 \dots \varphi_n), \qquad \Phi(t) = (\varphi\ \bar\varphi\ \varphi_3 \dots \varphi_n)
$$

$$
\Psi(t) = \Phi(t)\underbrace{\begin{pmatrix} \frac12 & \frac{1}{2i} & \\ \frac12 & -\frac{1}{2i} & \mathbb{O}\\ & & \\ \mathbb{O} & & \begin{matrix}1 & & \mathbb{O}\\ & \ddots & \\ \mathbb{O} & & 1\end{matrix} \end{pmatrix}}_{C}
$$

$$
\psi_1 = \frac{\varphi + \bar\varphi}{2} \qquad \psi_2 = \frac{\varphi - \bar\varphi}{2i}
$$

$$
\det C = \begin{vmatrix} \frac12 & \frac{1}{2i}\\ \frac12 & -\frac{1}{2i} \end{vmatrix} = -\frac{1}{2i} \neq 0
$$

---

## Slide 35 — 3. The matrix A has eigenvalues of multiplicity k > 1 ^s35

![[Lec15.pdf#page=35&height=400]]

*Section: Ch. 4 / §4. Page type: Typeset slide, 23 / 23, with a handwritten insertion (in green).*

*Handwritten insertion:* $\lambda_1$ is an eigenvalue of multiplicity 3; $\gamma_1(t)$ is an eigenvector; $\gamma_2(t) = t\gamma_1(t)$; $\gamma_3(t) = t^2\gamma_1(t)$

We look for a solution of the form:

$$
x(t) = \begin{pmatrix} \gamma_1(t)\\ \vdots\\ \gamma_n(t) \end{pmatrix} e^{\lambda t}, \qquad \gamma_m(t) = \sum_{i=0}^{k-1} a_{im}t^i
$$

Substitute the solution into our system and equate the coefficients of equal powers. We get an (algebraic) system of $nk$ equations in $nk$ unknowns.

The rank of the coefficient matrix of the resulting algebraic system is $= nk - k$.

This means that $k$ unknowns can be chosen arbitrarily, and the others are determined uniquely.

> [!warning] ⟦A-L15P35⟧ In the typeset formula $\gamma_1(t),\dots,\gamma_n(t)$ are the components of one solution vector (polynomials of degree $\le k-1$), while in the handwritten insertion $\gamma_1,\gamma_2,\gamma_3$ are different vectors ($\gamma_2 = t\gamma_1$, $\gamma_3 = t^2\gamma_1$). The notations on the slide disagree; the claim about the rank $nk-k$ is not proved on the slides. Written as on the slide.
