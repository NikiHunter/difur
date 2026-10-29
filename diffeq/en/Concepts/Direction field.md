---
id: direction-field
type: definition
aliases: [line element of a direction field, direction field of an equation]
tags: [ode/first-order]
sources: ["[[Lec01.pdf#page=15]]", "[[Lec01-en#^s15]]", "[[Lec01.pdf#page=16]]", "[[Lec01-en#^s16]]", "[[Lec01.pdf#page=17]]", "[[Lec01-en#^s17]]"]
prereqs: ["[[Integral curve]]"]
used_in: ["[[Method of isoclines]]", "[[Example — direction field of y′ = x²∕y²]]", "[[Theorem on direction field elements and integral curves]]"]
status: verified
---
# Direction field

> [!definition] Direction field (from the slides)
> Consider a first-order ODE $\dfrac{dy}{dx}=f(x,y)$, $f:G\to\mathbb{R}$, $G\subset\mathbb{R}^2$.
> - If $y=y(x)$ is a solution of the equation, then the corresponding integral curve (the graph of the solution $y=y(x)$) has at each of its points $(x,y(x))$ a tangent with slope $k=\dfrac{dy}{dx}=f(x,y(x))$. ([[Lec01.pdf#page=15|L1, sl. 15]])
> - Through each point $(x,y)$ of the domain $G\subset\mathbb{R}^2$ one can draw a short segment with slope $k$. ([[Lec01.pdf#page=15|L1, sl. 15]], [[Lec01.pdf#page=17|sl. 17]])
> - Doing this for all nodes of some rectangular grid in the domain $G\subset\mathbb{R}^2$, we obtain a picture of the **direction field**. ([[Lec01.pdf#page=17|L1, sl. 17]])
> - If the grid nodes are “dense enough”, the direction field gives a complete picture of the behaviour of the integral curves. ([[Lec01.pdf#page=17|L1, sl. 17]])

^def

On the board: $y'=f(x,y)$, $f\in C(G)$, $\boxed{y'(x_0)=f(x_0,y_0)=k}$, where $k$ is the $\operatorname{tg}$ of the angle of inclination of the tangent; the figure shows the integral curve $y=y(x)$ and short segments of the field at points of the domain $G$. ([[Lec01.pdf#page=16|L1, sl. 16]])

![[Lec01_с16_поле_направлений.png]]

Example from the slides: [[Example — direction field of y′ = x²∕y²]].
