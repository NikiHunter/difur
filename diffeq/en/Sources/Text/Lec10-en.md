---
title: "Lecture 10"
lecture: 10
date: 2025-11-06
source: "[[Lec10.pdf]]"
pdf_pages: 14
printed_slides: 7
type: source-transcript
stage: 1
tags: [diffeq, lecture, source, part-2]
---

# Lecture 10 — Uniqueness theorems, extension of solutions

> [!info] Source and numbering
> File `Источники/PDF/Lec10.pdf` (original name `ode25_26_lecture_10_notes.pdf`), **14 PDF pages**. The numbering `## Slide N` and `^sN` follows the physical pages of the PDF; the same numbers are used in `#page=N`.
> 7 typeset slides (counter `k / 7` in the footer), 7 handwritten boards (pages 5–7, 11–14).
> Date on the title slide: November 6, 2025. The footer of all typeset slides reads “lecture 9” — ⟦T-L10P00⟧. See also [[Source manifest|MANIFEST]] and [[Issues register]].

---

## Slide 1 — Differential equations ^s1

![[Lec10.pdf#page=1&height=400]]

*Page type: Typeset slide (title), 1 / 7.*

Differential equations. Lecture 10. November 6, 2025. © D. E. Apushkinskaya (RUDN).

---

## Slide 2 — Quote of the day: ^s2

![[Lec10.pdf#page=2&height=400]]

*Page type: Typeset slide, 2 / 7.*

TYPICAL METHODS OF PROOF - 2

Proof by reference to the literature: Follows directly from the result given in [1].
[1] K. A. Koyto (ed.) Yugoslav Mathematical Society. Session II. 1925. Collection of manuscripts of non-sectional talks. P. 17.

Proof by reference to a page: The justification is on p. 478 in [2].
[2] Out Of Paper. Theory of numberings. Moscow: Counter, 1990. 396 pp.

Proof by reference to: The interested reader can find the proof of this result on the home page of L. User: Eror 404 Page not found

---

## Slide 3 — Goal of the lecture: ^s3

![[Lec10.pdf#page=3&height=400]]

*Page type: Typeset slide, 3 / 7.*

We discuss variants of the uniqueness theorems.

A theorem on necessary and sufficient conditions for extending a solution beyond a point.

---

## Slide 4 — Uniqueness theorem ^s4

![[Lec10.pdf#page=4&height=400]]

*Section: Chapter 2. Systems of DEs / §5. Uniqueness theorems. Page type: Typeset slide, 4 / 7.*

**Theorem 2.5.1** Let a normal system be given

$$
\frac{dx}{dt} = f(t, x), \qquad G \subset \mathbb{R}^{n+1}_{t,x}
$$

such that $f \in C(G)$ and $f \in \mathrm{Lip}_{x,\mathrm{loc}}(G)$.

Then $G$ is a uniqueness domain.

---

## Slide 5 — Proof of Theorem 2.5.1 (beginning) ^s5

![[Lec10.pdf#page=5&height=400]]

*Page type: Handwritten board.*

**Figure:** ![[Lec10_s05_fig1.png]]
*(the neighbourhood $U(t_0,x_0)$ with the point $(t_0,x_0)$; on the axis $t$ the intervals $(a_1,b_1)$ and $(a_2,b_2)$ containing $t_0$ are marked)*

Proof (Theorem 2.5.1) — “By contradiction”

Let $\varphi_1(t)$ and $\varphi_2(t)$ be solutions of the Cauchy problem with the same initial data $(t_0,x_0)$.
More precisely: $\varphi_1(t)$ is a solution of the Cauchy problem with initial data $(t_0,x_0)$ on $(a_1,b_1)$;
$\varphi_2(t)$ is a solution of the Cauchy problem with initial data $(t_0,x_0)$ on $(a_2,b_2)$.

$f \in \mathrm{Lip}_{x,\mathrm{loc}}(G) \Rightarrow \exists\, U(t_0,x_0)$, where $f \in \mathrm{Lip}_x(U(t_0,x_0))$ with constant $L$.

$$
\varphi_1(t) = x_0 + \int_{t_0}^{t} f(s,\varphi_1(s))\,ds
$$

$$
\varphi_2(t) = x_0 + \int_{t_0}^{t} f(s,\varphi(s))\,ds
$$

> [!warning] ⟦T-L10P05⟧ In the second formula the integrand is written as $\varphi(s)$ without an index; the meaning is $\varphi_2(s)$. Likewise, in the lines below $(t,\varphi(t))$ appears without an index. Written as on the board.

$t_0 \in (a_1,b_1)$, $(t,\varphi(t)) \in U(t_0,x_0)$ $\forall t \in (a_1,b_1)$

$t_0 \in (a_2,b_2)$, $(t,\varphi(t)) \in U(t_0,x_0)$ $\forall t \in (a_2,b_2)$

---

## Slide 6 — Proof of Theorem 2.5.1 (continued) ^s6

![[Lec10.pdf#page=6&height=400]]

*Page type: Handwritten board.*

Consider $(\alpha,\beta) = (a_1,b_1) \cap (a_2,b_2)$.
We show that $\varphi_1(t) \equiv \varphi_2(t)$ on $(\alpha,\beta)$.

$$
|\varphi_1(t) - \varphi_2(t)| = \left| \int_{t_0}^{t} f(s,\varphi_1(s))\,ds - \int_{t_0}^{t} f(s,\varphi_2(s))\,ds \right|
$$

The left-hand side is denoted $v(t)$ (circled, with an arrow “$\shortparallel$ $v(t)$”). Consider $v(t)$ on $(\alpha,\beta)$.

$$
0 \le v(t) \le \int_{t_0}^{t} \bigl| f(s,\varphi_1(s)) - f(s,\varphi_2(s)) \bigr|\,ds \;\le
$$

(written under the arguments: $(s,\varphi_1(s)) \in U(t_0,x_0)$, $(s,\varphi_2(s)) \in U(t_0,x_0)$; on the right: $|f(s,\varphi_1(s)) - f(s,\varphi_2(s))| \le L|\varphi_1(s)-\varphi_2(s)|$)

$$
\le \int_{t_0}^{t} L|\varphi_1(s)-\varphi_2(s)|\,ds \le \left| \int_{t_0}^{t} L\,v(s)\,ds \right|
$$

---

## Slide 7 — Proof of Theorem 2.5.1 (end) ^s7

![[Lec10.pdf#page=7&height=400]]

*Page type: Handwritten board.*

We are under the conditions of the corollary of Gronwall's lemma

$\Rightarrow v(t) \equiv 0$ on $(\alpha,\beta)$ $\Rightarrow \varphi_1(t) \equiv \varphi_2(t)$ on $(\alpha,\beta)$

$\Rightarrow G$ is a uniqueness domain. ∎

---

## Slide 8 — Existence and uniqueness theorem ^s8

![[Lec10.pdf#page=8&height=400]]

*Section: Chapter 2. Systems of DEs / §5. Uniqueness theorems. Page type: Typeset slide, 5 / 7.*

**Theorem 2.5.2** Let a normal system be given

$$
\frac{dx}{dt} = f(t, x), \qquad G \subset \mathbb{R}^{n+1}_{t,x}
$$

such that $f \in C(G)$ and $\dfrac{\partial f}{\partial x} \in C(G)$.

Then for $\forall (t_0, x_0) \in G$ there exists a solution of the Cauchy problem with initial data $(t_0, x_0)$, and $G$ is a uniqueness domain.

---

## Slide 9 — §6. Extension of solutions ^s9

![[Lec10.pdf#page=9&height=400]]

*Section: Chapter 2. Systems of DEs / §6. Extension of solutions. Page type: Typeset slide, 6 / 7.*

Let a normal system be given

$$
\frac{dx}{dt} = f(t, x), \qquad G \subset \mathbb{R}^{n+1}_{t,x}
$$

such that $f \in C(G)$ and $f \in \mathrm{Lip}_{x,\mathrm{loc}}(G)$. Let $\varphi(t)$ be a solution of the normal system on $(a, b)$.

**Definition 2.6.1** We say that a solution $\varphi(t)$ is *extendable to the right beyond the point* $b$ if $\exists\, \psi(t)$ is a solution on an interval $(a, b_1)$, $b_1 > b$ such that

$$
\varphi(t) = \psi(t) \qquad \forall t \in (a, b).
$$

The function $\psi(t)$ is called an *extension* of $\varphi(t)$ beyond the point $b$.

---

## Slide 10 — Necessary and sufficient conditions for extending a solution beyond a point ^s10

![[Lec10.pdf#page=10&height=400]]

*Section: Chapter 2. Systems of DEs / §6. Extension of solutions. Page type: Typeset slide, 7 / 7.*

**Theorem 2.6.1** A solution $\varphi(t)$ on $(a, b)$ can be extended to the right beyond the point $b$ if and only if

1. $\exists \lim\limits_{t \to b-0} \varphi(t) = \beta$
2. $(b, \beta) \in G$.

---

## Slide 11 — Proof of Theorem 2.6.1: necessity ^s11

![[Lec10.pdf#page=11&height=400]]

*Page type: Handwritten board.*

Proof (Theorem 2.6.1) Ⓝ ($\Rightarrow$)

Let $\varphi$ be extendable to the right $\Rightarrow \exists\, \psi$ a solution on $(a,b_1)$, $b_1 > b$.
$\psi \in C(a,b_1)$ since $\psi$ is a solution, and it is differentiable;
$(t,\psi(t)) \in G$ $\forall t \in (a,b_1)$.

*(sketch: the points $a < b < b_1$ are marked on the axis)*

Recall that at an interior point a continuous function has a limit

$$
\exists \lim_{t \to b-0} \psi(t) = \psi(b) = \lim_{t\to b-0} \varphi(t)
$$

since $(t,\psi(t)) \in G$ $\forall t \in (a,b)$ $\Rightarrow (b,\psi(b)) \in G$. Circled: $\beta = \psi(b)$.

> [!warning] ⟦A-L10P11⟧ The board says “$\forall t \in (a,b)$”, although deriving $(b,\psi(b))\in G$ requires $t\in(a,b_1)$ (the point $b$ lies inside $(a,b_1)$, not in $(a,b)$). Written as on the board; see line 3 of the same board.

Ⓢ ($\Leftarrow$) By Picard's theorem we can solve the Cauchy problem with initial data $(b,\beta) \in G$

---

## Slide 12 — Proof of Theorem 2.6.1: sufficiency ^s12

![[Lec10.pdf#page=12&height=400]]

*Page type: Handwritten board.*

$\Rightarrow \varphi_1(t)$ is a solution of the Cauchy problem with initial data $(b,\beta)$ on $(a,b_2) \ni b$

Consider

$$
\psi(t) = \begin{cases} \varphi(t), & t \in (a,b) \\ \varphi_1(t), & t \in [b,b_2) \end{cases}
$$

*(sketch: the red curve on $(a,b)$, the yellow one on $[b,b_2)$)*

By our definition $\varphi \equiv \psi$ $\forall t \in (a,b)$.
We have to show that $\psi$ is a solution of the system on $(a,b_2)$, i.e. we must check that $\psi \in C(a,b_2)$

$t \in (a,b)$, $t > t_0$:

$$
\varphi(t) = x_0 + \int_{t_0}^{t} f(s,\varphi(s))\,ds
$$

But on $(a,b)$ $\varphi \equiv \psi$! $\Rightarrow$

$$
\psi(t) = x_0 + \int_{t_0}^{t} f(s,\psi(s))\,ds \Rightarrow
$$

$\Rightarrow \psi$ satisfies the integral equation.

On the other hand $\left.\begin{array}{l}\psi \in C(a,b_2)\\ f \in C(a,b_2)\end{array}\right\} \Rightarrow f(s,\psi(s)) \in C(a,b_2) \Rightarrow$

$$
\Rightarrow \int_{t_0}^{t} f(s,\psi(s))\,ds \in C(a,b_2)
$$

> [!warning] ⟦A-L10P12⟧ The first line says “on $(a,b_2) \ni b$”; since $\varphi_1$ is constructed by Picard's theorem in a neighbourhood of the point $b$, perhaps $(a_1, b_2)$ or $(b-\delta, b_2)$ was meant. Also “$f \in C(a,b_2)$” is written instead of $f\in C(G)$. Written as on the board.

---

## Slide 13 — Proof of Theorem 2.6.1: end ^s13

![[Lec10.pdf#page=13&height=400]]

*Page type: Handwritten board.*

Pass to $\lim\limits_{t\to b}$

$$
\psi(b) = \beta = x_0 + \int_{t_0}^{b} f(s,\psi(s))\,ds
$$

It remains to check $(b,b_1)$.

On $(b,b_1)$ $\psi(t) \equiv \varphi_1(t)$, and $\varphi_1(t)$ is a solution of the Cauchy problem with initial data $(b,\beta)$

$$
\psi(t) = \varphi_1(t) = \beta + \int_{b}^{t} f(s,\varphi_1(s))\,ds = x_0 + \int_{t_0}^{b} f(s,\psi(s))\,ds + 
$$

$$
+ \int_{b}^{t} f(s,\psi(s))\,ds = x_0 + \int_{t_0}^{t} f(s,\psi(s))\,ds
$$

$\Rightarrow \psi$ is a solution ∎

> [!warning] ⟦T-L10P13⟧ “It remains to check $(b,b_1)$”, “On $(b,b_1)$”: on the previous board the extension $\psi$ was built on $[b,b_2)$; the meaning is $(b,b_2)$. Written as on the board.

---

## Slide 14 — Remark: when a solution cannot be extended ^s14

![[Lec10.pdf#page=14&height=400]]

*Page type: Handwritten board.*

Remark: A solution cannot be extended if

① $(b,\varphi(b))$ hits the boundary of the domain

**Figure:** ![[Lec10_s14_fig1.png]]
*(the domain $G$, with a red point $(b,\varphi(b))$ on its boundary)*

② Not $\exists$ a limit $\lim\limits_{t\to b-0} \varphi(t)$

**Figure:** ![[Lec10_s14_fig2.png]]
*(the domain $G$; a yellow curve starting near the level $x_0$ oscillates more and more often as it approaches $t=b$)*
