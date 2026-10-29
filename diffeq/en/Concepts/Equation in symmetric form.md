---
id: symmetric-form
type: definition
aliases: [DE in symmetric form, equation (1.2.1), "m dx + n dy = 0"]
tags: [ode/symmetric-form]
sources: ["[[Lec02.pdf#page=6]]", "[[Lec02-en#^s6]]", "[[Lec02.pdf#page=7]]", "[[Lec02-en#^s7]]", "[[Lec02.pdf#page=8]]", "[[Lec02-en#^s8]]"]
prereqs: ["[[First-order ODE solved for the derivative]]"]
used_in: ["[[Integral of an equation in symmetric form]]", "[[Integrating factor method]]", "[[Singular point of an equation in symmetric form]]", "[[Cauchy problem for an equation in symmetric form]]", "[[Exact equation]]", "[[Separable equation]]", "[[Equation with separated variables]]"]
status: verified
---
# Equation in symmetric form

> [!definition] Definition 1.2.1
> Let a domain $G\subset\mathbb{R}^2$ be given. Consider $m,n:G\to\mathbb{R}$. The equation
> $$
> m(x,y)dx+n(x,y)dy=0 \qquad (1.2.1)
> $$
> is called a **DE in symmetric form**. ([[Lec02.pdf#page=6|L2, sl. 6]])

^def

Handwritten link with the equation solved for the derivative: $y'=f(x,y)=\dfrac{dy}{dx}$, $dy-f(x,y)dx=0$. ([[Lec02.pdf#page=6|L2, sl. 6]])

> [!tip] Two equations instead of one (board)
> $$
> m(x,y)dx+n(x,y)dy=0\quad\Updownarrow\quad
> \begin{cases}\dfrac{dy}{dx}=-\dfrac{m(x,y)}{n(x,y)} & (1.2.1.a)\\[2mm] \dfrac{dx}{dy}=-\dfrac{n(x,y)}{m(x,y)} & (1.2.1.b)\end{cases}
> $$
> - $(1.2.1.a)\iff y=y(x)$ on $(a,b)$, $\exists\,y'=\dfrac{dy}{dx}$ on $(a,b)$, $(x,y(x))\in G$; $y'=-\dfrac{m(x,y)}{n(x,y)}$.
> - $(1.2.1.b)$: $x=x(y)$ on $(\alpha,\beta)$, $\exists\,x'=\dfrac{dx}{dy}$ on $(\alpha,\beta)$, $(x(y),y)\in G$; $x'=-\dfrac{n(x,y)}{m(x,y)}$.
>
> ([[Lec02.pdf#page=7|L2, sl. 7]])

> [!warning] ⟦S-L02P07⟧ Numbering
> On the board these equations are labelled $(1.2.1.a)/(1.2.1.b)$, on the typeset slides $(1.2.2)/(1.2.3)$ ([[Lec02.pdf#page=8|L2, sl. 8]]). From here on the notes use the typeset numbering (1.2.2)/(1.2.3).
