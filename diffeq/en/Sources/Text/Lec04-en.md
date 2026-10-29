---
title: "Lecture 4"
lecture: 4
date: 2025-09-25
source: "[[Lec04.pdf]]"
pdf_pages: 11
printed_slides: 7
type: source-transcript
stage: 1
tags: [diffeq, lecture, source, part-1]
---

# Lecture 4 — First-order linear equations, the equivalent integral equation, Peano's theorem

> [!info] Source and numbering
> File `Источники/PDF/Lec04.pdf`, **11 PDF pages**. The numbering `## Slide N` and `^sN` follows the physical pages of the PDF; the same numbers are used in `#page=N`.
> The footer of the typeset slides shows “7” — this is a counter of typeset slides; the handwritten boards are inserted between them and have no numbering of their own, so the counter does not match the number of PDF pages (11).
> Date on the title slide: 2025-09-25. See also [[Source manifest|MANIFEST]] and [[Issues register]].

> [!warning] How to read the formulas
> The text layer of the PDF uses Computer Modern fonts, so mathematical symbols are extracted with distortions. All formulas marked `⟦F-…⟧` were restored from the visual rendering of the page and need to be checked against the embedded PDF. The handwritten boards were transcribed by hand.

---

## Slide 1 — Differential equations ^s1

![[Lec04.pdf#page=1&height=400]]

*Page type: Typeset slide.*

lecture 4 September 25, 2025

---

## Slide 2 — Quote of the day: ^s2

![[Lec04.pdf#page=2&height=400]]

*Section: Chapter 1. First-order ODEs. Page type: Typeset slide.*

Everything happens for the best. Just not always for yours.

---

## Slide 3 — Goal of the lecture: ^s3

![[Lec04.pdf#page=3&height=400]]

*Section: Chapter 1. First-order ODEs. Page type: Typeset slide.*

We continue the discussion of the integrable types of first-order DEs.

We state Peano's theorem and begin to prove it.

---

## Slide 4 — Linear equation ^s4

![[Lec04.pdf#page=4&height=400]]

*Section: Chapter 1. First-order ODEs / §3. Integrable types of first-order DEs. Page type: Typeset slide.*

$$G=(a,b)\times\mathbb{R},\qquad p,q\in C(a,b),\qquad y'=p(x)y+q(x).$$

The general solution of the linear equation is given by the formula
$$y=e^{\int p(x)dx}\left(C+\int e^{-\int p(x)dx}q(x)dx\right).$$

The solution of the Cauchy problem with initial data $(x_0,y_0)$ for the linear equation is given by the formula
$$y=e^{\int_{x_0}^{x}p(t)dt}\left(y_0+\int_{x_0}^{x}e^{-\int_{x_0}^{s}p(t)dt}q(s)ds\right).$$

---

## Slide 5 — Method of variation of the constant, step 1 (board) ^s5

![[Lec04.pdf#page=5&height=400]]

*Page type: Handwritten board (no text layer).*

$y'=p(x)y+q(x)$. Set $y(x)=u(x)\cdot v(x)$:
$$u'v+v'u=p(x)uv+q(x),\qquad u'v+u\,(v'-p\,v)=q.$$

Choose $v$ so that $v'-pv=0$: $v'-pv=\dfrac{dv}{dx}-p\,v=0$ $\Rightarrow$ $\dfrac{dv}{v}=p(x)dx$ $\Rightarrow$ $\ln|v|=\int p(x)dx+C\quad(*)$.

We need at least one such function $v$, so we set $C=0$ in $(*)$:
$$\boxed{v(x)=e^{\int p(x)dx}}$$
$\Rightarrow u'\cdot v=q(x)$, and the function $v$ is known to us.

---

## Slide 6 — Method of variation of the constant, step 2 (board) ^s6

![[Lec04.pdf#page=6&height=400]]

*Page type: Handwritten board (no text layer).*

$\Rightarrow\dfrac{du}{dx}\cdot v=q(x)$ $\Rightarrow$ $du=v^{-1}(x)q(x)dx$ $\Rightarrow$ $\boxed{u(x)=\displaystyle\int\frac{q(x)}{v(x)}dx+C}$.

Thus $y=u\cdot v$, $v(x)=e^{\int p(x)dx}$ $\Rightarrow$ $\dfrac{1}{v(x)}=e^{-\int p(x)dx}$, $u(x)=\displaystyle\int e^{-\int p(x)dx}q(x)dx+C$.

$$\boxed{y=e^{\int p(x)dx}\left[C+\int e^{-\int p(x)dx}q(x)dx\right]}$$

---

## Slide 7 — §4. Peano's theorem ^s7

![[Lec04.pdf#page=7&height=400]]

*Section: Chapter 1. First-order ODEs / §4. Peano's theorem. Page type: Typeset slide.*

$$
\frac{dx}{dt}=f(t,x),\qquad f\in C(G),\qquad G\subset\mathbb{R}^2_{t,x} \qquad (1.4.1)
$$

**Theorem 1.4.1 (Peano's theorem).** Let $f\in C(G)$. Then $\forall(t_0,x_0)\in G$ there exists a solution of the Cauchy problem with initial data $(t_0,x_0)$.

---

## Slide 8 — Integral equation ^s8

![[Lec04.pdf#page=8&height=400]]

*Section: Chapter 1. First-order ODEs / §4. Peano's theorem. Page type: Typeset slide.*

$$\varphi(t)=x_0+\int_{t_0}^{t}f(s,\varphi(s))ds\tag{1.4.2}$$

**Definition 1.4.1.** A function $\varphi=\varphi(t)$ is called a solution of the integral equation (1.4.2) on $(a,b)$ if $\varphi\in C(a,b)$; $(t,\varphi(t))\in G$ for $t\in(a,b)$; $\forall t\in(a,b)$ equality (1.4.2) holds.

> [!warning] ⟦F-L04P08⟧ Text extraction produced $f(x,\varphi(s))$ instead of $f(s,\varphi(s))$. The standard notation from Lemma 1.4.1 and the handwritten boards is restored here; checking against the PDF is required.

---

## Slide 9 — The equivalent integral equation ^s9

![[Lec04.pdf#page=9&height=400]]

*Section: Chapter 1. First-order ODEs / §4. Peano's theorem. Page type: Typeset slide.*

**Lemma 1.4.1 (on the equivalent integral equation).** $\varphi(t)$ is a solution of the Cauchy problem for equation (1.4.1) with initial data $(t_0,x_0)$ $\Longleftrightarrow$ $\varphi(t)$ is a solution of the integral equation (1.4.2).

---

## Slide 10 — Proof of Lemma 1.4.1, necessity (board) ^s10

![[Lec04.pdf#page=10&height=400]]

*Page type: Handwritten board (no text layer).*

**Proof (Lemma 1.4.1).** Ⓝ $\varphi(t)$ is a solution of the equation $\dfrac{dx}{dt}=f(t,x)$ on $(a,b)$ $\Rightarrow$ 1) $\exists\,\varphi'$ $\forall t\in(a,b)$; 2) $(t,\varphi(t))\in G$ $\forall t\in(a,b)$; 3) $\varphi'(t)=f(t,\varphi(t))$ $\forall t\in(a,b)$.

$$\int_{t_0}^{t}\varphi'(s)ds=\int_{t_0}^{t}f(s,\varphi(s))ds,\qquad\underbrace{\int_{t_0}^{t}\varphi'(s)ds}_{\varphi(t)-\varphi(t_0)}\Rightarrow\;\varphi(t)=\varphi(t_0)+\int_{t_0}^{t}f(s,\varphi(s))ds.$$

---

## Slide 11 — Proof of Lemma 1.4.1, sufficiency (board) ^s11

![[Lec04.pdf#page=11&height=400]]

*Page type: Handwritten board (no text layer).*

Ⓢ $\varphi(t)$ is a solution of the integral equation $\varphi(t)=x_0+\displaystyle\int_{t_0}^{t}f(s,\varphi(s))ds$ $\Rightarrow$

1) $f\in C(G)$, $\varphi\in C^1(G)$ $\Rightarrow\exists\,\varphi'$; 2) $(t,\varphi(t))\in G$;

3) $\varphi(t)=x_0+\displaystyle\int_{t_0}^{t}f(s,\varphi(s))ds\;\Big|\;\dfrac{d}{dt}$ $\Rightarrow$ $\varphi'(t)=f(t,\varphi(t))$.

> [!warning] ⟦F-L04P11⟧ In handwritten item 1 the smoothness class $\varphi$ is read as $C^1(G)$; the superscript is written illegibly.

---
