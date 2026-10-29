---
title: "Lecture 11 (part 1)"
lecture: 11
lecture_part: 1
date: 2025-11-13
source: "[[Lec11a.pdf]]"
pdf_pages: 7
printed_slides: 5
type: source-transcript
stage: 1
tags: [diffeq, lecture, source, part-2]
---

# Lecture 11 (part 1) — Complete solution, complete solution and a compact set

> [!info] Source and numbering
> File `Источники/PDF/Lec11a.pdf` (original name `ode25_26_lecture_11_part1_notes.pdf`), **7 PDF pages**. The numbering `## Slide N` and `^sN` follows the physical pages of the PDF; the same numbers are used in `#page=N`.
> 5 typeset slides (counter `k / 5`), 2 handwritten boards (pages 5–6). The second part of lecture 11 is a separate file [[Lec11b-en]].
> Date on the title slide: November 13, 2025. See also [[Source manifest|MANIFEST]] and [[Issues register]].

---

## Slide 1 — Differential equations ^s1

![[Lec11a.pdf#page=1&height=400]]

*Page type: Typeset slide (title), 1 / 5.*

Differential equations. Lecture 11 (part 1). November 13, 2025. © D. E. Apushkinskaya (RUDN).

---

## Slide 2 — Quote of the day: ^s2

![[Lec11a.pdf#page=2&height=400]]

*Page type: Typeset slide, 2 / 5.*

TYPICAL METHODS OF PROOF - 3

Proof by lullaby: A detailed justification will be given in Chapter 7 after the relevant theory has been developed . . . Chapter 7: for simplicity, assume that $z = 0$ (the general case is treated in Appendix 2) . . . Appendix 2: A formal proof is beyond the scope of this monograph . . .

Proof of the ancient Hindus: a picture and the caption “LOOK!”

Proof in the style of Terence Tao: Theorem 3.3.8. Proof: see Exercise 3.4.2. Exercise 3.4.2: Prove Theorem 3.3.8.

---

## Slide 3 — Goal of the lecture: ^s3

![[Lec11a.pdf#page=3&height=400]]

*Page type: Typeset slide, 3 / 5.*

We prove the theorem on the existence of a complete solution. We discuss the theorem on a complete solution and a compact set.

---

## Slide 4 — Complete solution ^s4

![[Lec11a.pdf#page=4&height=400]]

*Section: Chapter 2. Systems of DEs / §6. Extension of solutions. Page type: Typeset slide, 4 / 5.*

**Definition 2.6.2** A solution $\varphi(t)$ of a normal system on $(a, b)$ is called a *complete (non-extendable)* solution if $\varphi(t)$ can be extended neither to the right beyond $b$ nor to the left beyond $a$.

**Theorem 2.6.2** For every point $(t_0, x_0) \in G$ there exists a unique complete solution of the Cauchy problem with initial data $(t_0, x_0)$.

---

## Slide 5 — Proof of Theorem 2.6.2 (beginning) ^s5

![[Lec11a.pdf#page=5&height=400]]

*Page type: Handwritten board.*

Proof (Theorem 2.6.2):

Consider an arbitrary point $(t_0,x_0) \in G$
$\Rightarrow$ by Picard's theorem on $[t_0-h, t_0+h]$
$\exists$ a solution of the Cauchy problem with initial data $(t_0,x_0)$

Extend this solution to the right and to the left as long as possible
$\Rightarrow$ a complete solution $\exists$

Now we prove uniqueness: (by contradiction)

Let $\varphi(t)$ be a complete solution on $(a,b) \ni t_0$, $\varphi(t_0) = x_0$

$\tilde\varphi(t)$ a complete solution on $(\tilde a,\tilde b) \ni t_0$, $\tilde\varphi(t_0) = x_0$

Suppose that $\tilde b > b$

*(sketch: the points $t_0 < b < \tilde b$ on the axis, the segment $[t_0,b)$ highlighted in red)*

---

## Slide 6 — Proof of Theorem 2.6.2 (end) ^s6

![[Lec11a.pdf#page=6&height=400]]

*Page type: Handwritten board.*

Both solutions $\varphi$ and $\tilde\varphi$ are defined on $[t_0,b)$

$G$ is a uniqueness domain $\Rightarrow \varphi = \tilde\varphi$ on $[t_0,b)$

$\Rightarrow \tilde\varphi$ is an extension of $\varphi$ to the right beyond the point $b$

But $\varphi$ is a complete solution! $\Rightarrow \tilde b = b$

$\Rightarrow \tilde\varphi = \varphi$ $t \in [t_0,b)$, since $G$ is a uniqueness domain

Extension to the left is similar ∎

---

## Slide 7 — Complete solution and a compact set ^s7

![[Lec11a.pdf#page=7&height=400]]

*Section: Chapter 2. Systems of DEs / §6. Extension of solutions. Page type: Typeset slide, 5 / 5, with handwritten notes.*

*Handwritten note at the word “compact”: “a closed bounded set”. Handwritten sketch: the interval $(a,b)$, with $(a,a+\delta)$ and $(b-\delta,b)$ shaded at the ends.*

**Theorem 2.6.3** Let $K$ be a compact set, $K \subset G$, and let $\varphi(t)$ be a complete solution on $(a, b)$. Then $\exists \delta > 0$ such that

$$
(t, \varphi(t)) \notin K \qquad \forall t \in (a, a + \delta) \cup (b - \delta, b).
$$

**Remark** The statement of Theorem 2.6.3 means that a complete solution leaves every compact set as one approaches the ends of the interval.
