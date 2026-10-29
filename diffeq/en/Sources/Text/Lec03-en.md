---
title: "Lecture 3"
lecture: 3
date: 2025-09-18
source: "[[Lec03.pdf]]"
pdf_pages: 20
printed_slides: 12
type: source-transcript
stage: 1
tags: [diffeq, lecture, source, part-1]
---

# Lecture 3 — Integrable types: separated and separable variables, exact equations, integrating factor

> [!info] Source and numbering
> File `Источники/PDF/Lec03.pdf`, **20 PDF pages**. The numbering `## Slide N` and `^sN` follows the physical pages of the PDF; the same numbers are used in `#page=N`.
> The footer of the typeset slides shows “12” — this is a counter of typeset slides; the handwritten boards are inserted between them and have no numbering of their own, so the counter does not match the number of PDF pages (20).
> [!warning] ⟦S-L03P00⟧ The footer counter is 12, but there are actually 11 typeset slides (20 pages minus 9 boards). The discrepancy is recorded in [[Issues register]].
> Date on the title slide: 2025-09-18. See also [[Source manifest|MANIFEST]] and [[Issues register]].

> [!warning] How to read the formulas
> The text layer of the PDF uses Computer Modern fonts, so mathematical symbols are extracted with distortions. All formulas marked `⟦F-…⟧` were restored from the visual rendering of the page and need to be checked against the embedded PDF. The handwritten boards were transcribed by hand.

---

## Slide 1 — Differential equations ^s1

![[Lec03.pdf#page=1&height=400]]

*Page type: Typeset slide.*

lecture 3 September 18, 2025

---

## Slide 2 — Quote of the day: ^s2

![[Lec03.pdf#page=2&height=400]]

*Section: Chapter 1. First-order ODEs. Page type: Typeset slide.*

Several scientists were asked to prove that all odd integers greater than 2 are prime.

Mathematician: 3 is prime, 5 is prime, 7 is prime, and by induction every odd integer greater than 2 is prime.

Physicist: 3 is prime, 5 is prime, 7 is prime, 9 is an experimental error, 11 is prime. To make sure, let us check a few randomly chosen numbers: 17 is prime, 23 is prime.

Engineer: 3 is prime, 5 is prime, 7 is prime, 9 is an approximation to a prime, 11 is prime.

---

## Slide 3 — Goal of the lecture: ^s3

![[Lec03.pdf#page=3&height=400]]

*Section: Chapter 1. First-order ODEs. Page type: Typeset slide.*

Let us talk about the integrable types of first-order DEs.

---

## Slide 4 — §3. Integrable types of first-order DEs ^s4

![[Lec03.pdf#page=4&height=400]]

*Section: Chapter 1. First-order ODEs / §3. Integrable types of first-order DEs. Page type: Typeset slide.*

1 Equations with separated variables 2 Separable equations 3 Exact equations 4 Integrating factor

---

## Slide 5 — Equations with separated variables ^s5

![[Lec03.pdf#page=5&height=400]]

*Section: Chapter 1. First-order ODEs / §3. Integrable types of first-order DEs. Page type: Typeset slide.*

$$G=(a,b)\times(\alpha,\beta)\subset\mathbb{R}^2,\quad m\in C(a,b),\; n\in C(\alpha,\beta),\quad (x_0,y_0)\in G,\quad m^2(x_0)+n^2(y_0)\neq0.$$

Equation with separated variables: $m(x)dx+n(y)dy=0$.

**Theorem 1.3.1.** The expression
$$U(x,y)=\int_{x_0}^{x}m(s)ds+\int_{y_0}^{y}n(t)dt$$
is a smooth integral.

---

## Slide 6 — Proof of Theorem 1.3.1 (board) ^s6

![[Lec03.pdf#page=6&height=400]]

*Page type: Handwritten board (no text layer).*

**Proof (Theorem 1.3.1).** $U(x,y)=\displaystyle\int_{x_0}^{x}m(s)ds+\int_{y_0}^{y}n(t)dt\in C^1(G)$, since $m,n\in C(G)$.

Refresher: $\int f(t)dt=F(t)+C$, $F'(t)=f(t)$; $\int_a^x f(t)dt=F(x)-F(a)\Rightarrow\dfrac{d}{dx}(F(x)-F(a))=F'(x)=f(x)$.

$\Rightarrow\dfrac{\partial u}{\partial x}=m(x)$, $\dfrac{\partial u}{\partial y}=n(y)$ $\Rightarrow$ $\begin{vmatrix}\partial u/\partial x & \partial u/\partial y\\ m & n\end{vmatrix}=\begin{vmatrix}m & n\\ m & n\end{vmatrix}=0$.

$\left|\dfrac{\partial u}{\partial x}\right|+\left|\dfrac{\partial u}{\partial y}\right|=|m(x)|+|n(y)|\ne0$ by assumption, since $m^2+n^2\ne0$.

**Remark.** $\displaystyle\int_{x_0}^{x}m(s)ds+\int_{y_0}^{y}n(t)dt=C$ is the general integral; this is the standard form of the integral of an equation with separated variables.

> [!warning] ⟦F-L03P06⟧ The mathematical notation on this page was restored from the garbled text layer and may contain errors; check it against the embedded PDF.

---

## Slide 7 — Separable equations ^s7

![[Lec03.pdf#page=7&height=400]]

*Section: Chapter 1. First-order ODEs / §3. Integrable types of first-order DEs. Page type: Typeset slide.*

$$G=(a,b)\times(\alpha,\beta)\subset\mathbb{R}^2,\quad m_1,m_2\in C(a,b),\quad n_1,n_2\in C(\alpha,\beta).$$

The original equation: $m_1(x)n_1(y)dx+m_2(x)n_2(y)dy=0$.

Consider the equation
$$\frac{m_1(x)}{m_2(x)}dx+\frac{n_2(y)}{n_1(y)}dy=0$$
on the set $G\setminus\{(x,y):m_2(x)n_1(y)=0\}$.

When dividing by $m_2(x)n_1(y)$ we could have lost solutions. Therefore we check separately two “candidates” for solutions: $m_2(x)\equiv0$ and $n_1(y)\equiv0$.

---

## Slide 8 — Exact equations ^s8

![[Lec03.pdf#page=8&height=400]]

*Section: Chapter 1. First-order ODEs / §3. Integrable types of first-order DEs. Page type: Typeset slide.*

$$
m(x,y)dx+n(x,y)dy=0,\qquad m,n\in C(G) \qquad (1.3.1)
$$

**Definition 1.3.1.** Equation (1.3.1) is called an exact equation if $\exists$ a function $u(x,y)\in C^1(G)$ such that

$$
\frac{\partial u}{\partial x}=m,\qquad\frac{\partial u}{\partial y}=n.
$$

**Theorem 1.3.2.** A function $u(x,y)\in C^1(G)$ such that $\dfrac{\partial u}{\partial x}=m$ and $\dfrac{\partial u}{\partial y}=n$ is an integral of the exact equation (1.3.1).

---

## Slide 9 — Proof of Theorem 1.3.2 (board) ^s9

![[Lec03.pdf#page=9&height=400]]

*Page type: Handwritten board (no text layer).*

**Proof (Theorem 1.3.2).** $\begin{vmatrix}\partial u/\partial x & \partial u/\partial y\\ m & n\end{vmatrix}=\begin{vmatrix}m & n\\ m & n\end{vmatrix}\equiv0$ on $G$.

**Remark.** $du=\dfrac{\partial u}{\partial x}dx+\dfrac{\partial u}{\partial y}dy$ is the total differential of the function $u$.

---

## Slide 10 — Exact equations ^s10

![[Lec03.pdf#page=10&height=400]]

*Section: Chapter 1. First-order ODEs / §3. Integrable types of first-order DEs. Page type: Typeset slide.*

**Theorem 1.3.3.** Let $G=(a,b)\times(\alpha,\beta)\subset\mathbb{R}^2$ and let $m,n\in C^1(G)$. Then

$$
m(x,y)dx+n(x,y)dy=0\ \text{is an exact equation}\quad\Updownarrow\quad\frac{\partial m}{\partial y}=\frac{\partial n}{\partial x}\quad\text{in}\quad G.
$$

---

## Slide 11 — Proof of Theorem 1.3.3, necessity (board) ^s11

![[Lec03.pdf#page=11&height=400]]

*Page type: Handwritten board (no text layer).*

**Proof (Theorem 1.3.3).** Ⓝ Our equation is an exact equation $\Rightarrow\exists\,u\in C^1(G)$: $\dfrac{\partial u}{\partial x}=m$ and $\dfrac{\partial u}{\partial y}=n$.

$\dfrac{\partial m}{\partial y}=\dfrac{\partial}{\partial y}\left(\dfrac{\partial u}{\partial x}\right)=\dfrac{\partial^2u}{\partial x\partial y}\in C(G)$, since $m\in C^1$; $\dfrac{\partial n}{\partial x}=\dfrac{\partial}{\partial x}\left(\dfrac{\partial u}{\partial y}\right)=\dfrac{\partial^2u}{\partial y\partial x}\in C(G)$, since $n\in C^1$ $\Rightarrow\dfrac{\partial m}{\partial y}=\dfrac{\partial n}{\partial x}$ ✓.

Ⓢ $\dfrac{\partial m}{\partial y}=\dfrac{\partial n}{\partial x}$; we need to construct $u$. Suppose first that $\dfrac{\partial u}{\partial x}=m$ holds: $u(x,y)=\displaystyle\int_{x_0}^{x}m(s,y)ds+\varphi(y)$ $\Rightarrow$ $\dfrac{\partial u}{\partial y}(x,y)=\dfrac{\partial}{\partial y}\left(\displaystyle\int_{x_0}^{x}m(s,y)ds\right)+\varphi'(y)$. Figure: the rectangle $[a,b]\times[\alpha,\beta]$ with the point $x_0$.

---

## Slide 12 — Proof of Theorem 1.3.3, sufficiency (board) ^s12

![[Lec03.pdf#page=12&height=400]]

*Page type: Handwritten board (no text layer).*

Refresher: $\displaystyle\int_c^d f(x,y)dx$, $f\in C$, $\dfrac{\partial f}{\partial y}\in C$ $\Rightarrow\dfrac{\partial}{\partial y}\left(\displaystyle\int_c^d f(x,y)dx\right)=\displaystyle\int_c^d\dfrac{\partial f}{\partial y}(x,y)dx$.

$\displaystyle\int_{x_0}^{x}\dfrac{\partial}{\partial y}m(s,y)ds+\varphi'(y)=\int_{x_0}^{x}\dfrac{\partial n}{\partial x}(s,y)ds+\varphi'(y)=n(x,y)-n(x_0,y)+\varphi'(y)$.

So, to get $\dfrac{\partial u}{\partial y}=n(x,y)$ we need $\varphi'(y)=n(x_0,y)$ $\Rightarrow$ $\varphi(y)=\displaystyle\int_{y_0}^{y}n(x_0,t)dt$, $y_0\in(\alpha,\beta)$.

$\Rightarrow U(x,y)\equiv\displaystyle\int_{x_0}^{x}m(s,y)ds+\int_{y_0}^{y}n(x_0,t)dt$, $x_0\in(a,b)$, $y_0\in(\alpha,\beta)$.

---

## Slide 13 — An alternative formula for the integral (board) ^s13

![[Lec03.pdf#page=13&height=400]]

*Page type: Handwritten board (no text layer).*

If we had started with the vertical line, then
$$U(x,y)=\int_{x_0}^{x}m(s,y_0)ds+\int_{y_0}^{y}n(x,t)dt.$$

---

## Slide 14 — Exact equations ^s14

![[Lec03.pdf#page=14&height=400]]

*Section: Chapter 1. First-order ODEs / §3. Integrable types of first-order DEs. Page type: Typeset slide.*

The solution of the Cauchy problem with initial data $(x_0,y_0)\in G$ for equation (1.3.1) is found by the formulas
$$u(x,y)=\int_{x_0}^{x}m(s,y)ds+\int_{y_0}^{y}n(x_0,t)dt$$
or
$$u(x,y)=\int_{x_0}^{x}m(s,y_0)ds+\int_{y_0}^{y}n(x,t)dt,$$
where $x_0\in(a,b)$, $y_0\in(\alpha,\beta)$.

---

## Slide 15 — Integrating factor ^s15

![[Lec03.pdf#page=15&height=400]]

*Section: Chapter 1. First-order ODEs / §3. Integrable types of first-order DEs. Page type: Typeset slide.*

$$
m(x,y)dx+n(x,y)dy=0,\qquad m,n\in C^1(G) \qquad (1.3.1)
$$

(typeset $C(G)$, the superscript $1$ is added by hand)

**Definition 1.3.2.** A function $\mu(x,y)$ is called an integrating factor if $\mu\in C^1(G)$, $\mu\neq0$ and

$$
\mu m\,dx+\mu n\,dy=0
$$

is an exact equation.

---

## Slide 16 — Existence of an integrating factor ^s16

![[Lec03.pdf#page=16&height=400]]

*Section: Chapter 1. First-order ODEs / §3. Integrable types of first-order DEs. Page type: Typeset slide.*

Consider a special case. Let the function $w\in C^1(G)$.

**Theorem 1.3.4.** There exists an integrating factor $\mu(w(x,y))$ $\Updownarrow$ the function
$$\frac{m\,\partial w/\partial y-n\,\partial w/\partial x}{\partial n/\partial x-\partial m/\partial y}$$
depends only on $w$.

---

## Slide 17 — Proof of Theorem 1.3.4, necessity (board) ^s17

![[Lec03.pdf#page=17&height=400]]

*Page type: Handwritten board (no text layer).*

**Proof (Theorem 1.3.4).** Ⓝ Let $\exists\,\mu(w)$ be an integrating factor; $\mu m\,dx+\mu n\,dy=0$ is an exact equation $\Rightarrow$
$$\frac{\partial(\mu m)}{\partial y}=\frac{\partial(\mu n)}{\partial x}$$
$$\Rightarrow\;\mu\frac{\partial m}{\partial y}+m\frac{\partial\mu}{\partial w}\frac{\partial w}{\partial y}=\mu\frac{\partial n}{\partial x}+n\frac{\partial\mu}{\partial w}\frac{\partial w}{\partial x}\quad(w=w(x,y)),$$
where $\dfrac{\partial\mu}{\partial y}=\dfrac{\partial\mu}{\partial w}\cdot\dfrac{\partial w}{\partial y}=:\mu'(w)w_y$ and $\dfrac{\partial\mu}{\partial x}=\dfrac{\partial\mu}{\partial w}\cdot\dfrac{\partial w}{\partial x}=:\mu'(w)w_x$.

$\Rightarrow\dfrac{\mu'(w)}{\mu(w)}=\dfrac{\partial n/\partial x-\partial m/\partial y}{m\,\partial w/\partial y-n\,\partial w/\partial x}$ is a function of $w$ only.

> [!warning] ⟦U-L03P17⟧ The page is upside down in the PDF; the transcription was made from the inverted rendering and the statement of Theorem 1.3.4. Some derivative indices need checking.

---

## Slide 18 — Proof of Theorem 1.3.4, sufficiency (board) ^s18

![[Lec03.pdf#page=18&height=400]]

*Page type: Handwritten board (no text layer).*

Ⓢ Let $\dfrac{m\,\partial w/\partial y-n\,\partial w/\partial x}{\partial n/\partial x-\partial m/\partial y}=f(w)$ be a function that depends only on $w$. We claim that $\mu(w)=e^{\int f(w)dw}$ is an integrating factor.

Check that $\mu(w)\ne0$ (since we defined $\mu(w)=e^{\int f(w)dw}$) ✓.

$\mu(w)\in C^1(G)$, since $m,n\in C^1(G)$, $w\in C^1(G)$ $\Rightarrow f(w)\in C(G)$ $\Rightarrow\mu(w)\in C^1(G)$ ✓.

It only remains to check that $\dfrac{\partial(\mu m)}{\partial y}=\dfrac{\partial(\mu n)}{\partial x}$. Since $\mu'(w)=e^{\int f(w)dw}f(w)=\mu(w)f(w)$, we get $\mu' m+\mu m_y-\mu' n-\mu n_x=\mu\left[f(w)\left(m\dfrac{\partial w}{\partial y}-n\dfrac{\partial w}{\partial x}\right)-\left(\dfrac{\partial n}{\partial x}-\dfrac{\partial m}{\partial y}\right)\right]=0$ ✓.

> [!warning] ⟦U-L03P18⟧ The page is upside down in the PDF; the content was restored from the inverted rendering; the terms crossed out on the board are omitted.

---

## Slide 19 — Proof of Theorem 1.3.4, continued (board) ^s19

![[Lec03.pdf#page=19&height=400]]

*Page type: Handwritten board (no text layer).*

Continuation of the exactness check: substituting $\mu'(w)=\mu(w)f(w)$ and $f(w)=\dfrac{m w_y-n w_x}{n_x-m_y}$ into $\dfrac{\partial(\mu m)}{\partial y}-\dfrac{\partial(\mu n)}{\partial x}$ we get identically zero; the circled factor $\dfrac{1}{\mu}\dfrac{d\mu}{dw}=f(w)$ is a function of $w$ only.

Check that $\mu(w)$ is an integrating factor: $\mu(w)\ne0$ ✓ (since $\mu(w)=e^{\int f(w)dw}$).

> [!warning] ⟦U-L03P19⟧ The page is upside down in the PDF; the intermediate computations were restored from the meaning and need checking against the original PDF.

---

## Slide 20 — Special cases of Theorem 1.3.4 (board) ^s20

![[Lec03.pdf#page=20&height=400]]

*Page type: Handwritten board (no text layer).*

**In special cases Theorem 1.3.4 takes a working form:**

1) $w=x$ $\Rightarrow f(x)=\dfrac{\partial m/\partial y-\partial n/\partial x}{-n}=\dfrac{\partial n/\partial x-\partial m/\partial y}{n}$ $\Rightarrow\mu=\mu(x)=e^{\int f(x)dx}$.

2) $w=y$ $\Rightarrow f(y)=\dfrac{m}{\partial n/\partial x-\partial m/\partial y}$ $\Rightarrow\mu=\mu(y)=e^{\int f(y)dy}$.

> [!warning] ⟦U-L03P20⟧ The page is upside down in the PDF; the signs in the denominators were restored from the inverted rendering and need checking.

---
