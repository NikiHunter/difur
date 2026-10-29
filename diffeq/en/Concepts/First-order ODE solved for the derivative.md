---
id: ode-first-order-explicit
type: definition
aliases: [first-order ODE, equation (1.1.1), "dy/dx = f(x,y)"]
tags: [ode/first-order]
sources: ["[[Lec01.pdf#page=7]]", "[[Lec01-en#^s7]]", "[[Lec02.pdf#page=6]]", "[[Lec02-en#^s6]]"]
prereqs: ["[[Ordinary differential equation]]"]
used_in: ["[[First-order linear equation]]", "[[Euler polygon]]", "[[Method of isoclines]]", "[[Normal system]]", "[[Solution of an ODE on an interval]]", "[[Equation in symmetric form]]"]
status: verified
---
# First-order ODE solved for the derivative

> [!definition] Definition 1.1.1
> Let $G\subset\mathbb{R}^2$ be a domain (handwritten note on the slide: “an open connected set”). Consider $f:G\to\mathbb{R}$.
>
> By a **first-order ordinary differential equation (ODE) solved for the derivative** we mean an expression of the form
> $$
> \frac{dy}{dx}=f(x,y). \qquad (1.1.1)
> $$
> ([[Lec01.pdf#page=7|L1, sl. 7]])

^def

> [!tip] Remark from the slide
> Giving an ODE essentially means giving $G$ and $f$. ([[Lec01.pdf#page=7|L1, sl. 7]])

The equation $y'=f(x,y)=\dfrac{dy}{dx}$ can be rewritten as $dy-f(x,y)dx=0$ — a special case of an [[Equation in symmetric form|equation in symmetric form]] (handwritten note). ([[Lec02.pdf#page=6|L2, sl. 6]])
