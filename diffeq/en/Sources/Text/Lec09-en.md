---
title: "Lecture 9"
lecture: 9
date: 2025-10-30
source: "[[Lec09.pdf]]"
pdf_pages: 14
printed_slides: 8
type: source-transcript
stage: 1
tags: [diffeq, lecture, source, part-1]
---

# Lecture 9 — Uniform convergence of Picard approximations, solution of the integral equation, uniqueness points and domains, Gronwall's lemma

> [!info] Source and numbering
> File `Источники/PDF/Lec09.pdf`, **14 PDF pages**. The numbering `## Slide N` and `^sN` follows the physical pages of the PDF; the same numbers are used in `#page=N`.
> The footer of the typeset slides shows “8” — this is a counter of typeset slides; the handwritten boards are inserted between them and have no numbering of their own, so the counter does not match the number of PDF pages (14).
> Date on the title slide: 2025-10-30. See also [[Source manifest|MANIFEST]] and [[Issues register]].

> [!warning] How to read the formulas
> The text layer of the PDF uses Computer Modern fonts, so mathematical symbols are extracted with distortions. All formulas marked `⟦F-…⟧` were restored from the visual rendering of the page and need to be checked against the embedded PDF. The handwritten boards were transcribed by hand.

---

## Slide 1 — Differential equations ^s1

![[Lec09.pdf#page=1&height=400]]

*Page type: Typeset slide.*

lecture 9 October 30, 2025

---

## Slide 2 — Quote of the day: ^s2

![[Lec09.pdf#page=2&height=400]]

*Page type: Typeset slide.*

Question: what do you get if you divide the circumference of a jack-o'-lantern by its diameter? Answer: pumpkin Pi!

---

## Slide 3 — Goal of the lecture: ^s3

![[Lec09.pdf#page=3&height=400]]

*Page type: Typeset slide.*

Let us finish torturing Picard's theorem. We define a uniqueness point and a uniqueness domain.

We prove Gronwall's lemma.

---

## Slide 4 — §4. Picard's theorem ^s4

![[Lec09.pdf#page=4&height=400]]

*Section: Chapter 2. Systems of DEs / §4. Picard's theorem. Page type: Typeset slide.*

$$
\frac{dx}{dt}=f(t,x),\qquad f:G\subset\mathbb{R}^{n+1}_{t,x}\to\mathbb{R}^n
$$

**Theorem 2.4.1 (Picard).** Let $f\in C(G)$, $f\in\mathrm{Lip}_{x,\mathrm{loc}}(G)$.

Then for $\forall(t_0,x_0)\in G$ there exists a solution of the Cauchy problem for the normal system

$$
\frac{dx}{dt}=f(t,x)
$$

with initial data $(t_0,x_0)$.

---

## Slide 5 — Properties of Picard approximations-3 ^s5

![[Lec09.pdf#page=5&height=400]]

*Section: Chapter 2. Systems of DEs / §4. Picard's theorem. Page type: Typeset slide.*

**Lemma 2.4.4.** The sequence $\{\varphi_m(t)\}$ converges uniformly on $[t_0,t_0+h]$. In other words, $\exists\varphi(t)$ such that $\forall t\in[t_0,t_0+h]$

$$
\varphi_m(t)\rightrightarrows\varphi(t)\quad\text{as}\quad m\to\infty.
$$

---

## Slide 6 — Proof of Lemma 2.4.4 — the function series (board) ^s6

![[Lec09.pdf#page=6&height=400]]

*Page type: Handwritten board (no text layer).*

**Proof (Lemma 2.4.4).** Consider the function series $\varphi_0(t)+\displaystyle\sum_{m=1}^{\infty}[\varphi_m(t)-\varphi_{m-1}(t)]$.

Note that the partial sum of the series has the form $\Sigma_k=\varphi_0(t)+(\varphi_1-\varphi_0)+(\varphi_2-\varphi_1)+\dots+(\varphi_k-\varphi_{k-1})=\varphi_k$. The series converges $\iff$ the sequence of partial sums converges $\iff$ $\{\varphi_k\}$ converges.

We apply the Weierstrass test: if $\sum\limits_{k=0}^{\infty}g_k(t)$, $|g_k(t)|\le a_k$ and $\sum\limits_{k=0}^{\infty}a_k$ converges, then $\sum\limits_{k=0}^{\infty}g_k(t)$ converges.

$$|g_m(t)|=|\varphi_m(t)-\varphi_{m-1}(t)|\le\frac{M}{L}\frac{[L(t-t_0)]^m}{m!}\le\frac{M}{L}\frac{(Lh)^m}{m!}=:a_m,\quad t\in[t_0,t_0+h]$$

(Lemma 2.4.3).

---

## Slide 7 — Proof of Lemma 2.4.4 — uniform convergence (board) ^s7

![[Lec09.pdf#page=7&height=400]]

*Page type: Handwritten board (no text layer).*

$$\sum_{m=1}^{\infty}a_m=\sum_{m=1}^{\infty}\frac{M}{L}\frac{(Lh)^m}{m!}=\frac{M}{L}\sum_{m=1}^{\infty}\frac{(Lh)^m}{m!}<\frac{M}{L}\sum_{m=0}^{\infty}\frac{(Lh)^m}{m!}=\frac{M}{L}e^{Lh}\;\text{— converges.}$$

$\Rightarrow\sum\limits_{m=1}^{\infty}(\varphi_m(t)-\varphi_{m-1}(t))$ converges $\Rightarrow$ $\varphi_0(t)+\sum\limits_{m=1}^{\infty}(\varphi_m(t)-\varphi_{m-1}(t))$ converges $\Rightarrow$ $\{\varphi_m\}$ converges.

**And all the convergences are uniform!**

---

## Slide 8 — Slide 8 ^s8

![[Lec09.pdf#page=8&height=400]]

*Section: Chapter 2. Systems of DEs / §4. Picard's theorem. Page type: Typeset slide.*

Handwritten above the lemma: $\{\varphi_m\}$ converges uniformly on $[t_0,t_0+h]$ $\Rightarrow$ $\exists\varphi(t)$: $\varphi_m(t)\rightrightarrows\varphi(t)$ on $[t_0,t_0+h]$, $m\mapsto\infty$.

**Lemma 2.4.5.** The function $\varphi(t)$ is a solution of the integral equation.

---

## Slide 9 — Proof of Lemma 2.4.5, items 1–3 (board) ^s9

![[Lec09.pdf#page=9&height=400]]

*Page type: Handwritten board (no text layer).*

**Proof (Lemma 2.4.5).** 1) $\varphi_m$ are continuous, $\varphi$ is the uniform limit $\Rightarrow$ $\varphi$ is continuous ✓.

2) Consider $t\in[t_0,t_0+h]$: $(t,\varphi_m(t))\in R$, as $m\to\infty$ we get $(t,\varphi(t))$; $R$ is closed $\Rightarrow$ $(t,\varphi(t))\in R\subset G$ ✓.

3) $\varphi_{m+1}(t)=x_0+\displaystyle\int_{t_0}^{t}f(s,\varphi_m(s))ds$; as $m\to\infty$: $\varphi(t)=x_0+?$ We prove that $\displaystyle\int_{t_0}^{t}f(s,\varphi_m(s))ds\to\int_{t_0}^{t}f(s,\varphi(s))ds$ as $m\to\infty$.

---

## Slide 10 — End of the proof of Picard's theorem (board) ^s10

![[Lec09.pdf#page=10&height=400]]

*Page type: Handwritten board (no text layer).*

Consider the difference
$$\left|\int_{t_0}^{t}f(s,\varphi_m(s))ds-\int_{t_0}^{t}f(s,\varphi(s))ds\right|\le\int_{t_0}^{t}\bigl|f(s,\varphi_m(s))-f(s,\varphi(s))\bigr|ds\le\int_{t_0}^{t}L|\varphi_m(s)-\varphi(s)|ds.$$

Here $f\in\mathrm{Lip}_{x,\mathrm{loc}}(G)$, $(s,\varphi_m(s))\in R\subset G$, $(s,\varphi(s))\in R\subset G$, $R$ is compact $\Rightarrow$ $|f(s,\varphi_m(s))-f(s,\varphi(s))|\le L|\varphi_m(s)-\varphi(s)|$.

$\le L\max\limits_{t\in[t_0,t_0+h]}|\varphi_m(t)-\varphi(t)|\cdot(t-t_0)\le Lh\max|\varphi_m-\varphi|\to0$ as $m\to\infty$, since $\varphi_m\rightrightarrows\varphi$.

**And Picard's theorem is proved!** ☺

> [!warning] ⟦F-L09P10⟧ The mathematical notation on this page was restored from the garbled text layer and may contain errors; check it against the embedded PDF.

---

## Slide 11 — §5. Uniqueness theorems ^s11

![[Lec09.pdf#page=11&height=400]]

*Section: Chapter 2. Systems of DEs / §5. Uniqueness theorems. Page type: Typeset slide.*

Consider the normal system

$$
\frac{dx}{dt}=f(t,x),\qquad G\subset\mathbb{R}^{n+1}_{t,x}
$$

**Definition 2.5.1.** A point $(t_0,x_0)$ is a uniqueness point if for any $\varphi_1(t)$, $\varphi_2(t)$, solutions of the Cauchy problem with initial data $(t_0,x_0)$, there exists an interval $(\alpha,\beta)\ni t_0$ such that

$$
\varphi_1(t)\equiv\varphi_2(t)\qquad\forall t\in(\alpha,\beta).
$$

**Definition 2.5.2.** $G$ is called a uniqueness domain if $\forall(t_0,x_0)\in G$ is a uniqueness point.

Figure on the slide: two solutions on $(a_1,b_1)$ and $(a_2,b_2)$ that coincide on $(\alpha,\beta)\ni t_0$.

---

## Slide 12 — Gronwall's lemma ^s12

![[Lec09.pdf#page=12&height=400]]

*Section: Chapter 2. Systems of DEs / §5. Uniqueness theorems. Page type: Typeset slide.*

**Lemma 2.5.1 (Gronwall).** Let a function $u(t)$ be continuous on $(a,b)$, and let there exist $t_0\in(a,b)$ and constants $\lambda,\mu\geqslant0$ such that
$$0\leqslant u(t)\leqslant\lambda+\mu\left|\int_{t_0}^{t}u(s)ds\right|.$$

Then the estimate holds
$$u(t)\leqslant\lambda e^{\mu|t-t_0|}.$$

---

## Slide 13 — Proof of Gronwall's Lemma 2.5.1, the case t ≥ t0 (board) ^s13

![[Lec09.pdf#page=13&height=400]]

*Page type: Handwritten board (no text layer).*

**Proof (Lemma 2.5.1).** To avoid fiddling with absolute values, consider $t\ge t_0$, i.e. $t\in[t_0,b)$:
$$0\le u(t)\le\lambda+\mu\int_{t_0}^{t}u(s)ds=:\mathcal{F}(t).$$

$\displaystyle\int_{t_0}^{t}u(s)ds=U(t)-U(t_0)$, $U'(t)=u(t)$; $\mathcal{F}\in C^1$ (continuously differentiable).

$\mathcal{F}'(t)=\mu\left(\displaystyle\int_{t_0}^{t}u(s)ds\right)'=\mu\,u(t)\le\mu\,\mathcal{F}(t)$ $\Rightarrow$ $\mathcal{F}'(t)-\mu\mathcal{F}(t)\le0$ $\big|\cdot e^{-\mu(t-t_0)}$:
$$e^{-\mu(t-t_0)}\bigl(\mathcal{F}'(t)-\mu\mathcal{F}(t)\bigr)=\frac{d}{dt}\left(e^{-\mu(t-t_0)}\mathcal{F}(t)\right)\le0.$$

A profound conclusion: the function $e^{-\mu(t-t_0)}\mathcal{F}(t)$ is non-increasing!

---

## Slide 14 — End of the proof of Gronwall's lemma and a corollary (board) ^s14

![[Lec09.pdf#page=14&height=400]]

*Page type: Handwritten board (no text layer).*

Since $t\ge t_0$, by the non-increase of $e^{-\mu(t-t_0)}\mathcal{F}(t)\le e^{-\mu(t_0-t_0)}\mathcal{F}(t_0)=\mathcal{F}(t_0)$ $\Rightarrow$ $\mathcal{F}(t)\le e^{\mu(t-t_0)}\mathcal{F}(t_0)$; $\mathcal{F}(t_0)=\lambda$ by the definition of $\Rightarrow$ $\mathcal{F}(t)\le\lambda e^{\mu(t-t_0)}$.

Recall that $0\le u(t)\le\mathcal{F}(t)\le\lambda e^{\mu(t-t_0)}$.

The case $t\le t_0$ is treated similarly.

**Corollary.** $\lambda=0$, $0\le u(t)\le\mu\left|\displaystyle\int_{t_0}^{t}u(s)ds\right|$ $\Rightarrow$ $u(t)\equiv0$.

> [!warning] ⟦F-L09P14⟧ The mathematical notation on this page was restored from the garbled text layer and may contain errors; check it against the embedded PDF.

---
