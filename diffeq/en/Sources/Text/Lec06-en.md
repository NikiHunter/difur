---
title: "Lecture 6"
lecture: 6
date: 2025-10-02
source: "[[Lec06.pdf]]"
pdf_pages: 16
printed_slides: 14
type: source-transcript
stage: 1
tags: [diffeq, lecture, source, part-1]
---

# Lecture 6 — Systems of DEs: a DE of order m and a normal system, vector and matrix norms, vector functions, the Cauchy problem

> [!info] Source and numbering
> File `Источники/PDF/Lec06.pdf`, **16 PDF pages**. The numbering `## Slide N` and `^sN` follows the physical pages of the PDF; the same numbers are used in `#page=N`.
> The footer of the typeset slides shows “14” — this is a counter of typeset slides; the handwritten boards are inserted between them and have no numbering of their own, so the counter does not match the number of PDF pages (16).
> Date on the title slide: 2025-10-02. See also [[Source manifest|MANIFEST]] and [[Issues register]].

> [!warning] How to read the formulas
> The text layer of the PDF uses Computer Modern fonts, so mathematical symbols are extracted with distortions. All formulas marked `⟦F-…⟧` were restored from the visual rendering of the page and need to be checked against the embedded PDF. The handwritten boards were transcribed by hand.

---

## Slide 1 — Differential equations ^s1

![[Lec06.pdf#page=1&height=400]]

*Page type: Typeset slide.*

lecture 6 October 2, 2025

---

## Slide 2 — Quote of the day: ^s2

![[Lec06.pdf#page=2&height=400]]

*Page type: Typeset slide.*

Anything can be explained, but not to everyone

---

## Slide 3 — Goal of the lecture: ^s3

![[Lec06.pdf#page=3&height=400]]

*Page type: Typeset slide.*

We discuss the vector form of a normal system.

---

## Slide 4 — Chapter 2. Systems of differential equations ^s4

![[Lec06.pdf#page=4&height=400]]

*Section: Chapter 2. Systems of DEs. Page type: Typeset slide.*

> [!gap] ⟦G-L06P04⟧ No text was found on the page (an empty or purely graphical page); its content is available only in the embedded PDF.

---

## Slide 5 — §1. Basic definitions ^s5

![[Lec06.pdf#page=5&height=400]]

*Section: Chapter 2. Systems of DEs / §1. Basic definitions. Page type: Typeset slide.*

**Definition 2.1.1.** By a DE of order $m$ we mean an expression

$$
\frac{d^mx}{dt^m}=f\Bigl(t,x,\frac{dx}{dt},\dots,\frac{d^{m-1}x}{dt^{m-1}}\Bigr).
$$

**Definition 2.1.2.** We call a normal system of DEs of order

$$
\begin{cases}\dfrac{dx_1}{dt}=f_1(t,x_1,\dots,x_m),\\ \dots\dots\dots\qquad\dots\dots\\ \dfrac{dx_m}{dt}=f_m(t,x_1,\dots,x_m),\end{cases}\qquad(2.1.1)
$$

where $G\subset\mathbb{R}^{m+1}_{t,x_1,\dots,x_m}$, and $f_1,f_2,\dots,f_m:G\to\mathbb{R}$.

---

## Slide 6 — Basic definitions ^s6

![[Lec06.pdf#page=6&height=400]]

*Section: Chapter 2. Systems of DEs / §1. Basic definitions. Page type: Typeset slide.*

**Definition 2.1.3.** A solution of the normal system (2.1.1) on $(a,b)$ is a collection of functions $x_1(t),\dots,x_m(t)$ such that

1. $x_1(t),\dots,x_m(t)$ are differentiable;
2. $(t,x_1(t),\dots,x_m(t))\in G$, $\forall t\in(a,b)$;
3. $\dfrac{dx_i}{dt}=f_i(t,x_1(t),\dots,x_m(t))$, $\forall t\in(a,b)$, $\forall i=1,\dots,m$.

---

## Slide 7 — Relation between a DE of order m and a normal system ^s7

![[Lec06.pdf#page=7&height=400]]

*Section: Chapter 2. Systems of DEs / §1. Basic definitions. Page type: Typeset slide.*

Proposition 2.1.1 Every DE of order $m $ reduces to a normal system of DEs of a special form.

---

## Slide 8 — Proof of Proposition 2.1.1 — reducing a DE of order m to a system (board) ^s8

![[Lec06.pdf#page=8&height=400]]

*Page type: Handwritten board (no text layer).*

**Proof (Prop. 2.1.1).** Consider the normal system of DEs of the following form:
$$\begin{cases}\dfrac{dy_1}{dt}=y_2,\\ \dfrac{dy_2}{dt}=y_3,\\ \cdots\cdots\cdots\\ \dfrac{dy_{m-1}}{dt}=y_m,\\ \dfrac{dy_m}{dt}=f(t,y_1,y_2,\dots,y_{m-1})\end{cases}\iff\frac{d^mx}{dt^m}=f\left(t,x,\frac{dx}{dt},\dots,\frac{d^{m-1}x}{dt^{m-1}}\right).$$

Let $x(t)$ be a solution of the DE of order $m$ $\Rightarrow$ the collection $y_1(t)=x(t)$, $y_2(t)=\dfrac{dx}{dt}$, …, $y_m(t)=\dfrac{d^{m-1}x}{dt^{m-1}}$ is a solution of the system.

---

## Slide 9 — Mechanical interpretation of a normal system ^s9

![[Lec06.pdf#page=9&height=400]]

*Section: Chapter 2. Systems of DEs / §1. Basic definitions. Page type: Typeset slide.*

Let a mechanical object be described by the functions $x_1(t),\dots,x_m(t)$ (for example, the coordinates of a material point in $\mathbb{R}^m$).

$$
\frac{dx_i}{dt}=f_i(t,x_1,\dots,x_m),\qquad i=1,\dots,m
$$

the dependence of the velocity components of the object on time $t$ and on the state of the system $x_1(t),\dots,x_m(t)$.

---

## Slide 10 — §2. Vector form of a normal system ^s10

![[Lec06.pdf#page=10&height=400]]

*Section: Chapter 2. Systems of DEs / §2. Vector form of a normal system. Page type: Typeset slide.*

$$x=(x_1,\dots,x_m)^T\in\mathbb{R}^m.$$

$\|x\|=\sqrt{x_1^2+x_2^2+\dots+x_m^2}$ is the Euclidean norm of a vector; $|x|=\max\limits_{1\leqslant i\leqslant m}|x_i|$.

$$\frac{1}{\sqrt m}\,\|x\|\leqslant|x|\leqslant\|x\|.$$

---

## Slide 11 — Equivalence of norms — the second inequality (board) ^s11

![[Lec06.pdf#page=11&height=400]]

*Page type: Handwritten board (no text layer).*

$|x|^2=\max\limits_{1\le i\le n}|x_i|^2\le x_1^2+x_2^2+\dots+x_n^2$ $\Rightarrow$ $|x|\le\|x\|$.

On the other hand, $\underbrace{x_1^2+x_2^2+\dots+x_n^2}_{\|x\|^2}\le n\cdot\underbrace{\max\limits_{1\le i\le n}|x_i|^2}_{|x|^2}$ $\Rightarrow$ $\|x\|\le\sqrt{n}\,|x|$.

So $|x|\le\|x\|$ and $\|x\|\le\sqrt{n}\,|x|$ $\Rightarrow$ $\boxed{\dfrac{1}{\sqrt n}\|x\|\le|x|\le\|x\|}$.

---

## Slide 12 — Matrix norms ^s12

![[Lec06.pdf#page=12&height=400]]

*Section: Chapter 2. Systems of DEs / §2. Vector form of a normal system. Page type: Typeset slide.*

$\mathbb{A}$ is a matrix of size $m\times n$, $\mathbb{B}$ is a matrix of size $n\times k$, $\mathbb{C}=\mathbb{A}\cdot\mathbb{B}$ is a matrix of size $m\times k$:

$$\mathbb{A}=\begin{pmatrix}a_{11}&\dots&a_{1n}\\ \dots&\dots&\dots\\ a_{m1}&\dots&a_{mn}\end{pmatrix},\quad \mathbb{B}=\begin{pmatrix}b_{11}&\dots&b_{1k}\\ \dots&\dots&\dots\\ b_{n1}&\dots&b_{nk}\end{pmatrix},\quad \mathbb{C}=\begin{pmatrix}c_{11}&\dots&c_{1k}\\ \dots&\dots&\dots\\ c_{m1}&\dots&c_{mk}\end{pmatrix}.$$

$$\|\mathbb{A}\|=\max_{i,j}|a_{ij}|,\qquad c_{ij}=\sum_{p=1}^{n}a_{ip}\cdot b_{pj}.$$

$$|c_{ij}|=\left|\sum_{p=1}^{n}a_{ip}b_{pj}\right|\leqslant\sum_{p=1}^{n}|a_{ip}|\,|b_{pj}|\leqslant\sum_{p=1}^{n}\|\mathbb{A}\|\,\|\mathbb{B}\|=n\|\mathbb{A}\|\,\|\mathbb{B}\|.$$

---

## Slide 13 — Continuity and differentiability of vector functions ^s13

![[Lec06.pdf#page=13&height=400]]

*Section: Chapter 2. Systems of DEs / §2. Vector form of a normal system. Page type: Typeset slide.*

**Definition 2.2.1.** Let $x_i:\mathbb{R}\to\mathbb{R}$,

$$
x(t)=\begin{pmatrix}x_1(t)\\ \vdots\\ x_m(t)\end{pmatrix},\qquad\frac{dx}{dt}=\begin{pmatrix}\dfrac{dx_1}{dt}\\ \vdots\\ \dfrac{dx_m}{dt}\end{pmatrix},\qquad\int_a^bx(t)dt=\begin{pmatrix}\int_a^bx_1(t)dt\\ \vdots\\ \int_a^bx_m(t)dt\end{pmatrix}.
$$

$x(t)$ is continuous if $\forall i=1,\dots,m$ the functions $x_i(t)$ are continuous. $x(t)$ is differentiable if $\forall i=1,\dots,m$ the functions $x_i(t)$ are differentiable.

---

## Slide 14 — Vector form of a normal system ^s14

![[Lec06.pdf#page=14&height=400]]

*Section: Chapter 2. Systems of DEs / §2. Vector form of a normal system. Page type: Typeset slide.*

Let $G\subset\mathbb{R}^{m+1}_{t,x_1,\dots,x_m}$ and let $f_i:G\to\mathbb{R}$, $i=1,\dots,m$.

Consider the normal system

$$
\begin{cases}\dfrac{dx_1}{dt}=f_1(t,x_1,\dots,x_m)\\ \qquad\vdots\\ \dfrac{dx_m}{dt}=f_m(t,x_1,\dots,x_m)\end{cases}
$$

and the vector functions $x(t)=\begin{pmatrix}x_1(t)\\ \vdots\\ x_m(t)\end{pmatrix}\in\mathbb{R}^m$ and $f=\begin{pmatrix}f_1\\ \vdots\\ f_m\end{pmatrix}:G\to\mathbb{R}^m$.

Then

$$
\frac{dx}{dt}=f(t,x)
$$

- the vector form of a normal system.

---

## Slide 15 — Solution of a normal system ^s15

![[Lec06.pdf#page=15&height=400]]

*Section: Chapter 2. Systems of DEs / §2. Vector form of a normal system. Page type: Typeset slide.*

**Definition 2.2.2.** A solution of the normal system

$$
\frac{dx}{dt}=f(t,x)
$$

is a vector function $x:(a,b)\to\mathbb{R}^m$ such that

1. $x(t)$ is differentiable on $(a,b)$,
2. $(t,x(t))\in G$,
3. $\dfrac{dx}{dt}=f(t,x)\quad\forall t\in(a,b)$.

---

## Slide 16 — Solution of the Cauchy problem ^s16

![[Lec06.pdf#page=16&height=400]]

*Section: Chapter 2. Systems of DEs / §2. Vector form of a normal system. Page type: Typeset slide.*

**Definition 2.2.3.** A solution of the Cauchy problem with initial data $(t^0,x^0)$, $x^0=\begin{pmatrix}x^0_1\\ \vdots\\ x^0_n\end{pmatrix}$, is a solution of the normal system

$$
\frac{dx}{dt}=f(t,x)
$$

such that $x(t^0)=x^0$.

---
