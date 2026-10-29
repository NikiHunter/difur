---
title: "Lecture 2"
lecture: 2
date: 2025-09-11
source: "[[Lec02.pdf]]"
pdf_pages: 24
printed_slides: 16
type: source-transcript
stage: 1
tags: [diffeq, lecture, source, part-1]
---

# Lecture 2 — Direction field and isoclines, symmetric form, non-singular points, existence and uniqueness, integral of an equation

> [!info] Source and numbering
> File `Источники/PDF/Lec02.pdf`, **24 PDF pages**. The numbering `## Slide N` and `^sN` follows the physical pages of the PDF; the same numbers are used in `#page=N`.
> The footer of the typeset slides shows “16” — this is a counter of typeset slides; the handwritten boards are inserted between them and have no numbering of their own, so the counter does not match the number of PDF pages (24).
> Date on the title slide: 2025-09-11. See also [[Source manifest|MANIFEST]] and [[Issues register]].

> [!warning] How to read the formulas
> The text layer of the PDF uses Computer Modern fonts, so mathematical symbols are extracted with distortions. All formulas marked `⟦F-…⟧` were restored from the visual rendering of the page and need to be checked against the embedded PDF. The handwritten boards were transcribed by hand.

---

## Slide 1 — Differential equations ^s1

![[Lec02.pdf#page=1&height=400]]

*Page type: Typeset slide.*

lecture 2 September 11, 2025

---

## Slide 2 — Quote of the day: ^s2

![[Lec02.pdf#page=2&height=400]]

*Section: Chapter 1. First-order ODEs. Page type: Typeset slide.*

Do what you must, come what may. Marcus Aurelius

---

## Slide 3 — Goal of the lecture: ^s3

![[Lec02.pdf#page=3&height=400]]

*Section: Chapter 1. First-order ODEs. Page type: Typeset slide.*

We prove the statement about the line elements of the direction field and integral curves. We discuss the method of isoclines.

We discuss first-order DEs in symmetric form.

We prove existence and uniqueness theorems for the solution of the Cauchy problem.

We introduce the notion of an integral of an equation in symmetric form.

---

## Slide 4 — Direction field ^s4

![[Lec02.pdf#page=4&height=400]]

*Section: Chapter 1. First-order ODEs / §1. First-order ODE solved for the derivative. Page type: Typeset slide.*

**Theorem 1.1.3.** A smooth curve $y=\varphi(x)$ is an integral curve $\Updownarrow$ $\forall x$ the curve is tangent to the line element of the direction field at the point $(x,\varphi(x))$.

---

## Slide 5 — Method of isoclines ^s5

![[Lec02.pdf#page=5&height=400]]

*Section: Chapter 1. First-order ODEs / §1. First-order ODE solved for the derivative. Page type: Typeset slide.*

**Definition** 1.1.8 A curve at all points of which the direction of the field is the same is called an isocline.

Isoclines can be used for the approximate construction of integral curves.

The equation of an isocline is obtained by setting $y' = c $, i.e. $f(x, y) = c $.

---

## Slide 6 — §2. First-order DEs in symmetric form ^s6

![[Lec02.pdf#page=6&height=400]]

*Section: Chapter 1. First-order ODEs / §2. First-order DEs in symmetric form. Page type: Typeset slide.*

Handwritten below the title: $y'=f(x,y)=\dfrac{dy}{dx}$, $dy-f(x,y)dx=0$.

Let a domain $G\subset\mathbb{R}^2$ be given. Consider $m,n:G\to\mathbb{R}$.

**Definition 1.2.1.** The equation

$$
m(x,y)dx+n(x,y)dy=0 \qquad (1.2.1)
$$

is called a DE in symmetric form.

---

## Slide 7 — Symmetric form: two equations (board) ^s7

![[Lec02.pdf#page=7&height=400]]

*Page type: Handwritten board (no text layer).*

$$m(x,y)dx+n(x,y)dy=0$$

It splits into two equations (labels on the board $(1.2.1.a)$, $(1.2.1.b)$):
$$\frac{dy}{dx}=-\frac{m(x,y)}{n(x,y)}\qquad(1.2.1.a),\qquad\frac{dx}{dy}=-\frac{n(x,y)}{m(x,y)}\qquad(1.2.1.b).$$

$(1.2.1.a)\iff y=y(x)$ on $(a,b)$, $\exists\,y'=\dfrac{dy}{dx}$ on $(a,b)$, $(x,y(x))\in G$; green note: $y'=-\dfrac{m(x,y)}{n(x,y)}$.

$(1.2.1.b)\iff x=x(y)$ on $(\alpha,\beta)$, $\exists\,x'=\dfrac{dx}{dy}$ on $(\alpha,\beta)$, $(x(y),y)\in G$; red note: $x'=-\dfrac{n(x,y)}{m(x,y)}$.

> [!warning] ⟦S-L02P07⟧ On the board the equations are labelled $(1.2.1.a)/(1.2.1.b)$, while on the typeset slides of lecture 2 they are $(1.2.2)/(1.2.3)$. Both notations are shown, as in the source.

---

## Slide 8 — Solution of the Cauchy problem for an equation in symmetric form ^s8

![[Lec02.pdf#page=8&height=400]]

*Section: Chapter 1. First-order ODEs / §2. First-order DEs in symmetric form. Page type: Typeset slide.*

**Definition 1.2.2.** Fix a point $(x_0,y_0)\in G$. A solution of the Cauchy problem for equation (1.2.1) with initial data $(x_0,y_0)$ is

- either $y(x)$, a solution of the Cauchy problem $\dfrac{dy}{dx}=-\dfrac{m(x,y)}{n(x,y)}$, $y(x_0)=y_0$ (1.2.2);
- or $x(y)$, a solution of the Cauchy problem $\dfrac{dx}{dy}=-\dfrac{n(x,y)}{m(x,y)}$, $x(y_0)=x_0$ (1.2.3).

Figure on the slide: a curve in the domain $G$ passing through the point $(x_0,y_0)$.

---

## Slide 9 — Singular point ^s9

![[Lec02.pdf#page=9&height=400]]

*Section: Chapter 1. First-order ODEs / §2. First-order DEs in symmetric form. Page type: Typeset slide.*

**Definition** 1.2.3 A point $(x_{0}, y_{0} ) \in G $ is called a singular point of equation (1.2.1) if

$$m(x_{0} , y_{0} ) = n(x_{0} , y_{0} ) = 0.$$

---

## Slide 10 — Existence of a solution of the Cauchy problem for an equation in symmetric form ^s10

![[Lec02.pdf#page=10&height=400]]

*Section: Chapter 1. First-order ODEs / §2. First-order DEs in symmetric form. Page type: Typeset slide.*

**Theorem 1.2.1.** Let the point $(x_0,y_0)\in G$ be a non-singular point of equation (1.2.1) and let $m,n\in C(G)$. $\Downarrow$ There exists a solution of the Cauchy problem with initial data $(x_0,y_0)$.

---

## Slide 11 — Proof of Theorem 1.2.1 (board) ^s11

![[Lec02.pdf#page=11&height=400]]

*Page type: Handwritten board (no text layer).*

**Figure (extracted):** ![[Lec02_с11_окрестность.png]]

**Proof (Theorem 1.2.1).** Let (to be definite) $n(x_0,y_0)\ne 0$.

$n\in C(G)$, $n(x_0,y_0)\ne0$ $\Rightarrow$ by the sign-preservation theorem for a continuous function we can claim that $\exists\,U(x_0,y_0)\subset G$: $n(x,y)\ne0$ $\forall (x,y)\in U(x_0,y_0)$. Figure: the neighbourhood $U(x_0,y_0)$ inside the domain $G$.

Further: $y'=\dfrac{dy}{dx}=-\dfrac{m(x,y)}{n(x,y)}=:f(x,y)$.

$f(x,y)$ is defined in $U(x_0,y_0)$ and continuous there, since $m,n\in C(G)$ and $n\ne0$. Hence, by Peano's theorem $\exists$ a solution $y=y(x)$ on some interval $(\alpha,\beta)\ni x_0$: $y(x_0)=y_0$.

---

## Slide 12 — Existence of a solution of the Cauchy problem for an equation in symmetric form ^s12

![[Lec02.pdf#page=12&height=400]]

*Section: Chapter 1. First-order ODEs / §2. First-order DEs in symmetric form. Page type: Typeset slide.*

**Theorem 1.2.2.** Let $m,n\in C(G)$, let $(x_0,y_0)\in G$ and let $m(x_0,y_0)\cdot n(x_0,y_0)\neq0$. Suppose also that $y=\varphi(x)$ is a solution of the Cauchy problem with initial data $(x_0,y_0)$ for equation (1.2.2).

Then $x=\varphi^{-1}(y)$ is a solution of the Cauchy problem with initial data $(x_0,y_0)$ for equation (1.2.3) on some interval containing $y_0$.

---

## Slide 13 — Proof of Theorem 1.2.2, part 1 (board) ^s13

![[Lec02.pdf#page=13&height=400]]

*Page type: Handwritten board (no text layer).*

**Figure (extracted):** ![[Lec02_с13_график.png]]

**Proof (Theorem 1.2.2).** $m,n\in C(G)$, $m(x_0,y_0)\cdot n(x_0,y_0)\ne0$ $\Rightarrow$ by the sign-preservation theorem for a continuous function $\exists\,U(x_0,y_0)\subset G$: $m(x,y)\cdot n(x,y)\ne0$ $\forall(x,y)\in U(x_0,y_0)$.

By assumption $\varphi$ is a solution of the Cauchy problem with initial data $(x_0,y_0)$ for $(1.2.2)$, therefore:
$$\begin{cases}\varphi\text{ is defined on }(a,b)\ni x_0,\\ \exists\,\varphi'\text{ on }(a,b),\\ \dfrac{d\varphi}{dx}=-\dfrac{m(x,\varphi(x))}{n(x,\varphi(x))},\\ \varphi(x_0)=y_0.\end{cases}$$

Figure: the graph $y=\varphi(x)$ near $U(x_0,y_0)$, the point $(x_0,y_0)$, the interval $(a,b)$.

---

## Slide 14 — Proof of Theorem 1.2.2, part 2 (board) ^s14

![[Lec02.pdf#page=14&height=400]]

*Page type: Handwritten board (no text layer).*

Continuation. $m(x,y)\cdot n(x,y)\ne0$ $\forall(x,y)\in U(x_0,y_0)$ $\Rightarrow$ $-\dfrac{m(x,y)}{n(x,y)}\ne0$ $\forall(x,y)\in U(x_0,y_0)$.

$\Rightarrow\;\varphi'=\dfrac{d\varphi}{dx}=-\dfrac{m(x,y)}{n(x,y)}\ne0$ on some interval $(a,b)\ni x_0$.

$\varphi\in C([a,b])$ $\Rightarrow$ $\varphi$ is strictly monotone on $(a,b)\ni x_0$ $\Rightarrow$ $\exists\,\varphi^{-1}=\varphi^{-1}(y)$ on $(\alpha,\beta)\ni y_0$ $\Rightarrow$ $\varphi^{-1}\in C([\alpha,\beta])$.

$$\frac{d}{dy}\varphi^{-1}(y)=\frac{1}{\varphi'(x)}=\frac{1}{\varphi'(\varphi^{-1}(y))}=-\frac{n(\varphi^{-1}(y),y)}{m(\varphi^{-1}(y),y)}.$$

$\varphi(x_0)=\varphi(\varphi^{-1}(y_0))=y_0\Rightarrow x_0=\varphi^{-1}(y_0)$.

---

## Slide 15 — Uniqueness of the solution of the Cauchy problem for an equation in symmetric form ^s15

![[Lec02.pdf#page=15&height=400]]

*Section: Chapter 1. First-order ODEs / §2. First-order DEs in symmetric form. Page type: Typeset slide.*

**Definition** 1.2.4 A point $(x_{0}, y_{0} )$ is called a uniqueness point for equation (1.2.1) if it is simultaneously a uniqueness point for equations (1.2.2) and (1.2.3).

---

## Slide 16 — Uniqueness of the solution of the Cauchy problem for an equation in symmetric form ^s16

![[Lec02.pdf#page=16&height=400]]

*Section: Chapter 1. First-order ODEs / §2. First-order DEs in symmetric form. Page type: Typeset slide.*

**Theorem** 1.2.3 Let $m, n \in C^{1} (G)$, let $(x_{0}, y_{0} ) \in G $ and let

$$m(x_{0} , y_{0} ) \cdot n(x_{0} , y_{0} ) \neq 0.$$

Then $(x_{0}, y_{0} )$ is a uniqueness point for equation (1.2.1).

---

## Slide 17 — Proof of Theorem 1.2.3 (board) ^s17

![[Lec02.pdf#page=17&height=400]]

*Page type: Handwritten board (no text layer).*

**Proof (Theorem 1.2.3).** First we treat the case of the equation $(1.2.2)$: $y'=-\dfrac{m(x,y)}{n(x,y)}$ $\Rightarrow$ $-\dfrac{m(x,y)}{n(x,y)}\in C^1(G)$, denote it by $f(x,y)$.

$$\frac{\partial f}{\partial y}=-\frac{\partial}{\partial y}\left(\frac{m(x,y)}{n(x,y)}\right)=-\frac{m_y n-m n_y}{n^2}\in C(U(x_0,y_0)),$$

in which $m(x,y)\cdot n(x,y)\ne0$. Then by the uniqueness theorem for a first-order DE solved for the derivative, $(x_0,y_0)$ is a uniqueness point for $(1.2.2)$.

The case $(1.2.3)$ is treated similarly.

---

## Slide 18 — Uniqueness of the solution of the Cauchy problem for an equation in symmetric form ^s18

![[Lec02.pdf#page=18&height=400]]

*Section: Chapter 1. First-order ODEs / §2. First-order DEs in symmetric form. Page type: Typeset slide.*

**Corollary** Let $m, n \in C^{1} (G)$, let $(x_{0}, y_{0} ) \in G $ and let

$$m(x_{0} , y_{0} ) \cdot n(x_{0} , y_{0} ) \neq 0.$$

Then exactly one integral curve passes through the point $(x_{0}, y_{0} )$.

---

## Slide 19 — Integral of an equation in symmetric form ^s19

![[Lec02.pdf#page=19&height=400]]

*Section: Chapter 1. First-order ODEs / §2. First-order DEs in symmetric form. Page type: Typeset slide.*

$$m(x,y)\,dx+n(x,y)\,dy=0\tag{1.2.1}$$

**Definition 1.2.5.** A function $u(x,y)$ is called an integral of equation (1.2.1) if 1) $u\in C^1(G)$; 2) $\begin{vmatrix}\partial u/\partial x & \partial u/\partial y\\ m & n\end{vmatrix}\equiv0$ in $G$.

**Definition 1.2.6.** An integral is called smooth if $\left|\dfrac{\partial u}{\partial x}\right|+\left|\dfrac{\partial u}{\partial y}\right|\neq0$ in $G$.

---

## Slide 20 — Integral of an equation in symmetric form ^s20

![[Lec02.pdf#page=20&height=400]]

*Section: Chapter 1. First-order ODEs / §2. First-order DEs in symmetric form. Page type: Typeset slide.*

**Theorem 1.2.4.** Let $u$ be a smooth integral of equation (1.2.1), and let $(x_0,y_0)\in G$ be a non-singular point.

Then the equation

$$
u(x,y)=u(x_0,y_0)
$$

is solvable and its solution

- either can be written as $y=\varphi(x)$, where $\varphi$ is a solution of the Cauchy problem with initial data $(x_0,y_0)$ for equation (1.2.2);
- or can be written as $x=\psi(y)$, where $\psi$ is a solution of the Cauchy problem with initial data $(x_0,y_0)$ for equation (1.2.3).

---

## Slide 21 — Proof of Theorem 1.2.4, part 1 (board) ^s21

![[Lec02.pdf#page=21&height=400]]

*Page type: Handwritten board (no text layer).*

**Proof (Theorem 1.2.4).** Let (to be definite) $\dfrac{\partial u}{\partial y}(x_0,y_0)\ne0$. Consider $F(x,y)=u(x,y)-u(x_0,y_0)$.

**Implicit function theorem.** If 1) $F\in C^1(V(x_0,y_0))$, 2) $F(x_0,y_0)=0$, 3) $\dfrac{\partial F}{\partial y}(x_0,y_0)\ne0$, then $\exists$ a unique $\varphi(x)$: $\varphi\in C^1([a,b])$, $(a,b)\ni x_0$, $\varphi(x_0)=y_0$, $F(x,\varphi(x))=0$.

We check properties 1–3 for our function $F$: $u$ is a smooth integral $\Rightarrow u\in C^1(G)\Rightarrow F(x,y)\in C^1(V(x_0,y_0))$ $\Rightarrow$ 1 ✓; $F(x_0,y_0)=u(x_0,y_0)-u(x_0,y_0)=0$ $\Rightarrow$ 2 ✓; $\dfrac{\partial F}{\partial y}(x_0,y_0)=\dfrac{\partial u}{\partial y}(x_0,y_0)\ne0$ $\Rightarrow$ 3 ✓.

---

## Slide 22 — Proof of Theorem 1.2.4, part 2 (board) ^s22

![[Lec02.pdf#page=22&height=400]]

*Page type: Handwritten board (no text layer).*

Continuation: $\Rightarrow\exists\,\varphi(x)$: $\varphi(x_0)=y_0$, $\varphi\in C^1([a,b])$, $(a,b)\ni x_0$.

$$u(x,\varphi(x))-u(x_0,y_0)=0\;\Big|\;\frac{d}{dx}$$
$$\frac{\partial u}{\partial x}(x,\varphi(x))+\frac{\partial u}{\partial y}(x,\varphi(x))\cdot\frac{d\varphi}{dx}=0.$$

We have to check that $\dfrac{d\varphi}{dx}=-\dfrac{m(x,\varphi(x))}{n(x,\varphi(x))}$.

$U$ is an integral $\Rightarrow$ $\begin{vmatrix}\partial u/\partial x & \partial u/\partial y\\ m & n\end{vmatrix}=n\dfrac{\partial u}{\partial x}-m\dfrac{\partial u}{\partial y}\equiv0$.

> [!warning] ⟦U-L02P22⟧ The last line of the board is upside down in the PDF; it was read from the context and the determinant formula on the previous slide.

---

## Slide 23 — Proof of Theorem 1.2.4, part 3 (board) ^s23

![[Lec02.pdf#page=23&height=400]]

*Page type: Handwritten board (no text layer).*

End of the proof: from $\dfrac{d\varphi}{dx}=-\dfrac{m(x,\varphi(x))}{n(x,\varphi(x))}$ and the equality $\dfrac{\partial u}{\partial x}(x,\varphi(x))+\dfrac{\partial u}{\partial y}(x,\varphi(x))\cdot\dfrac{d\varphi}{dx}=0$ we get $\dfrac{\partial u}{\partial y}\left(\dfrac{d\varphi}{dx}+\dfrac{m}{n}\right)=0$; since $U$ is an integral, $\left\{\begin{matrix}\partial u/\partial y=n,\\ \partial u/\partial x=m,\end{matrix}\right.$ holds, whence $\dfrac{\partial u}{\partial y}\cdot\dfrac{d\varphi}{dx}+\dfrac{m}{n}\cdot\dfrac{\partial u}{\partial y}=0$ and $\dfrac{1}{n}\left(n\dfrac{\partial u}{\partial x}-m\dfrac{\partial u}{\partial y}\right)=0$.

> [!warning] ⟦U-L02P23⟧ **The whole page is rotated by 180° in the PDF.** The transcription was made from the rotated rendering `Lec02_p23_rot.png`; some handwritten symbols are hard to read, so the formulas were restored from the meaning of the proof and need checking.

---

## Slide 24 — Integral of an equation in symmetric form ^s24

![[Lec02.pdf#page=24&height=400]]

*Section: Chapter 1. First-order ODEs / §2. First-order DEs in symmetric form. Page type: Typeset slide.*

**Definition** 1.2.7 Let $u $ be an integral of equation (1.2.1). The expression

$$u(x, y) = c$$

is called the general integral.

**Theorem** 1.2.5 Let $u $ be an integral of equation (1.2.1) and let $y = \varphi (x)$ be a solution of equation (1.2.1) on $(a, b)$. Then

$$u(x, \varphi (x)) = const, x \in (a, b).$$

---
