---
title: "Lecture 1"
lecture: 1
date: 2025-09-04
source: "[[Lec01.pdf]]"
pdf_pages: 20
printed_slides: 15
type: source-transcript
stage: 1
tags: [diffeq, lecture, source, part-1]
---

# Lecture 1 — Introduction: first-order ODEs, solution, Cauchy problem, Peano's theorem, uniqueness, direction field

> [!info] Source and numbering
> File `Источники/PDF/Lec01.pdf`, **20 PDF pages**. The numbering `## Slide N` and `^sN` follows the physical pages of the PDF; the same numbers are used in `#page=N`.
> The footer of the typeset slides shows “15” — this is a counter of typeset slides; the handwritten boards are inserted between them and have no numbering of their own, so the counter does not match the number of PDF pages (20).
> Date on the title slide: 2025-09-04. See also [[Source manifest|MANIFEST]] and [[Issues register]].

> [!warning] How to read the formulas
> The text layer of the PDF uses Computer Modern fonts, so mathematical symbols are extracted with distortions. All formulas marked `⟦F-…⟧` were restored from the visual rendering of the page and need to be checked against the embedded PDF. The handwritten boards were transcribed by hand.

---

## Slide 1 — Differential equations ^s1

![[Lec01.pdf#page=1&height=400]]

*Page type: Typeset slide.*

lecture 1 September 4, 2025

---

## Slide 2 — Quote of the day: ^s2

![[Lec01.pdf#page=2&height=400]]

*Section: Chapter 1. First-order ODEs. Page type: Typeset slide.*

“The first lecture always begins with a session of ritual intimidation. Hello, I am Baba Yaga from the fairy tale Professor A., and I will be lecturing you on this subject. Tremble, for the hour of reckoning is near.

If you skip K lectures, you will be considered a malicious truant. If you skip M lectures, your portrait will appear on the dean's office door with the caption "Wanted, and if N, then you never existed. And so on. This part of the lecture is always listened to attentively: the students may not be interested in the subject at all, but everyone wants to survive until the next semester $...$ ” (tchainka, LiveJournal)

---

## Slide 3 — Goal of the lecture: ^s3

![[Lec01.pdf#page=3&height=400]]

*Section: Chapter 1. First-order ODEs. Page type: Typeset slide.*

We introduce the notions of an ordinary differential equation and its solution. We define the Cauchy problem. We state and prove a number of statements on the existence and uniqueness of a solution of the Cauchy problem. We define the direction field and the integral curve.

---

## Slide 4 — What is an equation? (handwritten diagram) ^s4

![[Lec01.pdf#page=4&height=400]]

*Page type: Handwritten board (no text layer).*

**What is an equation?** $F(\dots\text{object}\dots)=0$.

Equations (a “tree” diagram): trigonometric ($\sin x=\cos 3x$, $\operatorname{tg} x=1$), algebraic ($x^3-10=0$, $Ax=b$), equations of the algebra of sets ($(A\cap B)\cup (X\setminus C)=\varnothing$ ⟦A-L01P04⟧), functional ($f(x)=f(3x)(1-f(x))$), equations of vector algebra ($\vec a+\vec x=[\vec b\times\vec c]$), integral equations ($\int_\Omega (\Delta u\,\nabla\eta-f\eta)dx=0$, $\forall\eta\in C_0^\infty$), difference equations (only dashes on the slide).

A red arrow from the centre of the diagram points down — to differential equations.

> [!warning] The label at the “equations of the algebra of sets” is handwritten illegibly; the symbol between $A$ and $B$ is read as $\cap$, between $X$ and $C$ as $\setminus$.

---

## Slide 5 — Differential equations: ODEs and PDEs ^s5

![[Lec01.pdf#page=5&height=400]]

*Page type: Handwritten board (no text layer).*

**Differential equations** split into two branches (diagram).

*Ordinary differential equations (ODEs):*
$$F(x,u(x),u'(x),\dots,u^{(k)}(x))=0,\qquad x\in\mathbb{R},\quad u=u(x),\quad u:\mathbb{R}\mapsto\mathbb{R}.$$

*Partial differential equations (PDEs), or equations of mathematical physics:*
$$F\bigl(x_1,\dots,x_d,\;u,\;\nabla u,\;\tfrac{\partial^{|\alpha|}u(x_1,\dots,x_d)}{\partial^{\alpha_1}x_1\cdots\partial^{\alpha_d}x_d}\bigr)=0,\qquad x\in\mathbb{R}^d,\quad u:\mathbb{R}^d\mapsto\mathbb{R}.$$

> [!warning] ⟦A-L01P05⟧ In the green block the order of the partial derivative is handwritten and hard to read; it is restored as the multi-index notation $\partial^{|\alpha|}$, which is the most likely but not a guaranteed reading.

---

## Slide 6 — Ordinary differential equation (ODE) ^s6

![[Lec01.pdf#page=6&height=400]]

*Page type: Handwritten board (no text layer).*

**Ordinary differential equation (ODE):**
$$F(x,y,y',y'',\dots,y^{(n)})=0$$
— an ODE of order $n$.

$x\in D\subset\mathbb{R}$; $y:D\to\mathbb{R}$; $y=y(x)$ is the unknown function, i.e. we look for $y$ and study its properties.

**Example:** $m\dfrac{d^2y}{dt^2}=F(t,y,y')$ is a second-order ODE; an arrow “Newton's second law”: $m\vec a=\vec F$. Below: $F(x,y)=0$, $y=y(x)$.

---

## Slide 7 — §1. First-order ODE solved for the derivative ^s7

![[Lec01.pdf#page=7&height=400]]

*Section: Chapter 1. First-order ODEs / §1. First-order ODE solved for the derivative. Page type: Typeset slide.*

Let a domain $G\subset\mathbb{R}^2$ be given (handwritten note on the word “domain”: “an open connected set”). Consider $f:G\to\mathbb{R}$.

**Definition 1.1.1.** By a first-order ordinary differential equation (ODE) solved for the derivative we mean an expression of the form

$$
\frac{dy}{dx}=f(x,y) \qquad (1.1.1)
$$

**Remark.** Giving an ODE essentially means giving $G$ and $f$.

---

## Slide 8 — Solution of an ODE on an interval (a, b) ^s8

![[Lec01.pdf#page=8&height=400]]

*Section: Chapter 1. First-order ODEs / §1. First-order ODE solved for the derivative. Page type: Typeset slide.*

Handwritten next to the title: $\dfrac{dy}{dx}=f(x,y)$ (1.1.1) and a sketch of the domain $G$.

**Definition 1.1.2.** A function $y(x)$ is called a solution of equation (1.1.1) on the interval $(a,b)$ if

1. $\exists\,y'(x)\quad\forall x\in(a,b)$ (differentiability),
2. $(x,y(x))\in G\quad\forall x\in(a,b)$,
3. $y'(x)\equiv f(x,y)\quad\forall x\in(a,b)$.

---

## Slide 9 — Integral curve ^s9

![[Lec01.pdf#page=9&height=400]]

*Section: Chapter 1. First-order ODEs / §1. First-order ODE solved for the derivative. Page type: Typeset slide.*

Handwritten next to the title: $\dfrac{dy}{dx}=f(x,y)$ (1.1.1); the figure shows two integral curves in the domain $G$.

**Definition 1.1.3.** If $y(x)$ is a solution of equation (1.1.1) on the interval $(a,b)$, then the graph of this solution $(x,y(x))$ is called an integral curve of equation (1.1.1).

Handwritten example: $y'=2$, $f(x,y)=2$, $y=y(x)$ $\Rightarrow$ $y=2x+c$, $c\in\mathbb{R}$; $y(0)=4$ — add the condition $\Rightarrow$ $c=4$ $\Rightarrow$ $y=2x+4$.

---

## Slide 10 — Cauchy problem ^s10

![[Lec01.pdf#page=10&height=400]]

*Section: Chapter 1. First-order ODEs / §1. First-order ODE solved for the derivative. Page type: Typeset slide.*

One usually poses the problem of finding a solution of the ODE with certain properties.

**Definition 1.1.4.** Let $\dfrac{dy}{dx}=f(x,y)$ in a domain $G$. Fix a point $(x_0,y_0)\in G$.

A function $y(x)$ is called a solution of the Cauchy problem with initial data $(x_0,y_0)$ if

1. $y(x)$ is a solution of equation (1.1.1) on $(a,b)\ni x_0$;
2. $y(x_0)=y_0$.

---

## Slide 11 — Peano's theorem ^s11

![[Lec01.pdf#page=11&height=400]]

*Section: Chapter 1. First-order ODEs / §1. First-order ODE solved for the derivative. Page type: Typeset slide.*

**Theorem 1.1.1 (Peano).** Let there be given

$$
\frac{dy}{dx}=f(x,y),\qquad f\in C(G).
$$

Then for every point $(x_0,y_0)\in G$ there exists a solution of the Cauchy problem with initial data $(x_0,y_0)$.

Geometric meaning of Peano's theorem: whatever point of the set $G$ we choose, an integral curve passes through it.

I.e. the whole domain $G$ is covered by integral curves.

Figure on the slide: the domain $G$, the point $(x_0,y_0)$ and two curves $y=y(x)$ and $\tilde y=\tilde y(x)$ passing through it over the interval $(a,b)\ni x_0$.

---

## Slide 12 — Uniqueness ^s12

![[Lec01.pdf#page=12&height=400]]

*Section: Chapter 1. First-order ODEs / §1. First-order ODE solved for the derivative. Page type: Typeset slide.*

**Definition 1.1.5.** A point $(x_0,y_0)$ is called a uniqueness point for equation (1.1.1) if for any two solutions $y_1(x)$ and $y_2(x)$ of the Cauchy problem with initial data $(x_0,y_0)$ there is an interval $(\alpha,\beta)\ni x_0$ such that

$$
y_1(x)\equiv y_2(x)\quad\text{on}\quad(\alpha,\beta).
$$

**Theorem 1.1.2 (uniqueness).** Let $y'=f(x,y)$. If $f,\ \dfrac{\partial f}{\partial y}\in C(G)$, then $\forall(x_0,y_0)\in G$ is a uniqueness point.

Uniqueness disappears where $\dfrac{\partial f}{\partial y}$ stops being continuous.

Figure on the slide: the intervals $(a_1,b_1)$, $(a_2,b_2)$ and $(\alpha,\beta)\ni x_0$ inside their intersection.

---

## Slide 13 — Example: failure of uniqueness ^s13

![[Lec01.pdf#page=13&height=400]]

*Page type: Handwritten board (no text layer).*

**Example.** $f(x,y)=2\sqrt{y}$, $y'=2\sqrt{y}$, $f\in C(\mathbb{R}^2_x\times\mathbb{R}^2_{\ge 0,y})$ ⟦A-L01P13⟧.

$$y_1(x)=0,\ x\in\mathbb{R};\qquad y_2(x)=(x-c)^2,\ x\in(c,+\infty);$$
$$y_3(x)=\begin{cases}0,&x\le 0,\\ x^2,&x>0.\end{cases}$$

$(x^0,y^0)=(0,0)$ **is not a uniqueness point**. The figure shows $y_1(x)$ (yellow horizontal line), $y_2(x)$ (green parabola from the point $c$), $y_3(x)$ (red: zero on the left, a parabola on the right).

$f(x,y)=2\sqrt{y}\Rightarrow \dfrac{\partial f}{\partial y}=\dfrac{1}{\sqrt{y}}$ is discontinuous at $y=0$!

> [!warning] The exponents of $\mathbb{R}$ in the continuity condition are handwritten; read as $\mathbb{R}^2_x\times\mathbb{R}^2_{\ge0,y}$.

---

## Slide 14 — Other kinds of solutions ^s14

![[Lec01.pdf#page=14&height=400]]

*Section: Chapter 1. First-order ODEs / §1. First-order ODE solved for the derivative. Page type: Typeset slide.*

**Definition 1.1.6.** A solution $y(x)$ on $(a,b)$ is called a singular solution if for $\forall x\in(a,b)$ the point $(x,y(x))$ is not a uniqueness point.

**Definition 1.1.7.** $\Phi(x,c)$ is called a general solution in $G$ if

1. for every fixed $c$, $\Phi(x,c)$ is a solution;
2. $\forall(x_0,y_0)\in G$ there exists $c_0$ such that $\Phi(x,c_0)$ is a solution of the Cauchy problem with initial data $(x_0,y_0)$.

If there is a general solution, then $\Phi(x,c_0)$ is a particular solution.

---

## Slide 15 — Direction field ^s15

![[Lec01.pdf#page=15&height=400]]

*Section: Chapter 1. First-order ODEs / §1. First-order ODE solved for the derivative. Page type: Typeset slide.*

Consider a first-order ODE

$$
\frac{dy}{dx}=f(x,y),\qquad f:G\to\mathbb{R},\qquad G\subset\mathbb{R}^2.
$$

- If $y=y(x)$ is a solution of the equation, then the corresponding integral curve (the graph of the solution $y=y(x)$) has at each of its points $(x,y(x))$ a tangent with slope $k=\dfrac{dy}{dx}=f(x,y(x))$.
- Through each point $(x,y)$ of the domain $G\subset\mathbb{R}^2$ one can draw a short segment with slope $k$.

---

## Slide 16 — Direction field (figure) ^s16

![[Lec01.pdf#page=16&height=400]]

*Page type: Handwritten board (no text layer).*

**Figure (extracted):** ![[Lec01_с16_поле_направлений.png]]

Figure: the domain $G$ (a closed green contour), inside it the integral curve $y=y(x)$ (yellow) and short pink segments — the line elements of the direction field.

$$y'=f(x,y),\qquad f\in C(G),\qquad y'(x_0)=f(x_0,y_0)=k.$$

$k$ is the $\operatorname{tg}$ of the angle of inclination of the tangent. The point $(x_0,y_0)$ is marked with dashed lines to the axes.

---

## Slide 17 — Direction field ^s17

![[Lec01.pdf#page=17&height=400]]

*Section: Chapter 1. First-order ODEs / §1. First-order ODE solved for the derivative. Page type: Typeset slide.*

Through each point $(x, y)$ of the domain $G \subset \mathbb{R}^{2}$ one can draw a short segment with slope $k $.

Doing this for all nodes of some rectangular grid in the domain $G \subset \mathbb{R}^{2}$, we obtain a picture of the direction field.

If the grid nodes are “dense enough”, the direction field gives a complete picture of the behaviour of the integral curves.

---

## Slide 18 — Example ^s18

![[Lec01.pdf#page=18&height=400]]

*Section: Chapter 1. First-order ODEs / §1. First-order ODE solved for the derivative. Page type: Typeset slide.*

**Figure (extracted):** ![[Lec01_с18_рис.png]]

$$
\frac{dy}{dx}=\frac{x^2}{y^2}
$$

Fig.: direction field of the equation.

Handwritten computations on the slide: $x=5,\ y=0\Rightarrow k=f(5,0)=\dfrac{5^2}{0^2}=+\infty$; $x=1,\ y=1\Rightarrow k=\dfrac11=1$; $x=1,\ y=5\Rightarrow k=\dfrac1{25}$.

---

## Slide 19 — Example ^s19

![[Lec01.pdf#page=19&height=400]]

*Section: Chapter 1. First-order ODEs / §1. First-order ODE solved for the derivative. Page type: Typeset slide.*

**Figure (extracted):** ![[Lec01_с19_рис.png]]

Fig.: direction field with several integral curves. The figure shows that at the points where they cross the abscissa axis $y = 0 $ the tangents to the integral curves are perpendicular to the 0y axis. This means, in particular, that at these points the rate of change of the solution grows to infinity.

---

## Slide 20 — Example ^s20

![[Lec01.pdf#page=20&height=400]]

*Section: Chapter 1. First-order ODEs / §1. First-order ODE solved for the derivative. Page type: Typeset slide.*

The figure also shows that as the point $(x, y(x))$ moves away ( $x \to \infty $, $y(x) \to \infty $) the rate of change of the solution stabilizes.

In this case there are grounds to assume that the integral curves have an oblique asymptote.

---
