---
id: separated-variables
type: definition
aliases: [equations with separated variables, "m(x)dx + n(y)dy = 0"]
tags: [ode/first-order-methods]
sources: ["[[Lec03.pdf#page=4]]", "[[Lec03-en#^s4]]", "[[Lec03.pdf#page=5]]", "[[Lec03-en#^s5]]", "[[Lec03.pdf#page=6]]", "[[Lec03-en#^s6]]"]
prereqs: ["[[Equation in symmetric form]]"]
used_in: ["[[Separation of variables]]", "[[Theorem on the integral of a separated equation]]"]
status: verified
---
# Equation with separated variables

> [!definition] Equation with separated variables (from the slide)
> $$
> G=(a,b)\times(\alpha,\beta)\subset\mathbb{R}^2,\qquad m\in C(a,b),\qquad n\in C(\alpha,\beta),
> $$
> $$
> (x_0,y_0)\in G,\qquad m^2(x_0)+n^2(y_0)\neq0,
> $$
> $$
> \boxed{m(x)dx+n(y)dy=0}
> $$
> ([[Lec03.pdf#page=5|L3, sl. 5]])

^def

This is the first of four integrable types of first-order DEs: equations with separated variables, separable equations, exact equations, and the integrating factor. ([[Lec03.pdf#page=4|L3, sl. 4]])

> [!tip] General integral (remark on the board)
> $$
> \int_{x_0}^{x}m(s)ds+\int_{y_0}^{y}n(t)dt=C
> $$
> — the general integral; “the standard form of the general integral for separable equations” ⟦A-L03P06⟧. ([[Lec03.pdf#page=6|L3, sl. 6]])

^algo

> [!warning] ⟦A-L03P06⟧ “Separable” or “separated”?
> The remark is in the proof of Theorem 1.3.1 about the equation with **separated** variables, but the caption on the board reads “for separ-able equa-tions”. Perhaps it means that the same form is used after separating the variables as well. Written as on the board. ([[Lec03.pdf#page=6|L3, sl. 6]])

See the main result: [[Theorem on the integral of a separated equation]].
