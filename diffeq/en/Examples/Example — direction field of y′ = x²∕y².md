---
id: example-direction-field-x2-y2
type: example
aliases: ["dy/dx = x^2/y^2", example of a direction field]
tags: [ode/first-order]
sources: ["[[Lec01.pdf#page=18]]", "[[Lec01-en#^s18]]", "[[Lec01.pdf#page=19]]", "[[Lec01-en#^s19]]", "[[Lec01.pdf#page=20]]", "[[Lec01-en#^s20]]"]
prereqs: ["[[Direction field]]"]
used_in: []
status: verified
---
# Example — direction field of y′ = x²∕y²

> [!example] Example (the “Example” slides)
> $$
> \frac{dy}{dx}=\frac{x^2}{y^2}
> $$
> Handwritten computation of the slope $k=f(x,y)$ at individual points:
> - $x=5,\ y=0\ \Rightarrow\ k=f(5,0)=\dfrac{5^2}{0^2}=+\infty$;
> - $x=1,\ y=1\ \Rightarrow\ k=\dfrac11=1$;
> - $x=1,\ y=5\ \Rightarrow\ k=\dfrac{1}{25}$.
>
> Fig.: direction field of the equation (with several integral curves drawn by hand). ([[Lec01.pdf#page=18|L1, sl. 18]])

^example

- The figure shows that where the integral curves cross the abscissa axis $y=0$ their tangents are perpendicular to the axis $0y$. In particular, at these points the rate of change of the solution grows to infinity. ([[Lec01.pdf#page=19|L1, sl. 19]])
- The figure also shows that as the point $(x,y(x))$ moves away ($x\to\infty$, $y(x)\to\infty$) the rate of change of the solution stabilizes. ([[Lec01.pdf#page=20|L1, sl. 20]])
- In this case there are grounds to expect that the integral curves have an oblique asymptote. ([[Lec01.pdf#page=20|L1, sl. 20]])

> [!warning] ⟦T-L01P19⟧ Probable slip: “axis $0y$” instead of “axis $0x$” (fix adopted, marked)
> On the slide: at $y=0$ the tangents are “perpendicular to the axis $0y$”. But at $y=0$ the slope is $k=+\infty$ ([[Lec01.pdf#page=18|L1, sl. 18]]), i.e. the tangent is vertical — **perpendicular to the axis $0x$** (parallel to the axis $0y$); the curves in the figure look exactly like that. ([[Lec01.pdf#page=19|L1, sl. 19]])
