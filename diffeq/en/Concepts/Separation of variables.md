---
id: separation-of-variables
type: method
aliases: [separating the variables]
tags: [ode/first-order-methods]
sources: ["[[Lec03.pdf#page=6]]", "[[Lec03-en#^s6]]", "[[Lec03.pdf#page=7]]", "[[Lec03-en#^s7]]"]
prereqs: ["[[Separable equation]]", "[[Equation with separated variables]]"]
used_in: ["[[Solving a first-order linear equation]]"]
status: verified
---
# Separation of variables

Applies to a [[Separable equation|separable equation]] $m_1(x)n_1(y)dx+m_2(x)n_2(y)dy=0$. ([[Lec03.pdf#page=7|L3, sl. 7]])

> [!tip] Algorithm (from the slide)
> 1. Divide the equation by $m_2(x)n_1(y)$ (handwritten note “$:\,m_2(x)n_1(y)$”).
> 2. Consider the equation
> $$
> \frac{m_1(x)}{m_2(x)}dx+\frac{n_2(y)}{n_1(y)}dy=0\quad\text{on the set}\quad G\setminus\{(x,y):m_2(x)n_1(y)=0\}
> $$
> — this is an equation with separated variables; its general integral is $\displaystyle\int_{x_0}^{x}m(s)ds+\int_{y_0}^{y}n(t)dt=C$ (see [[Theorem on the integral of a separated equation|Theorem 1.3.1]]).
> 3. When dividing by $m_2(x)n_1(y)$ we could have lost solutions. Therefore we check separately two “candidates” for solutions:
> $$
> m_2(x)\equiv0\quad\text{and}\quad n_1(y)\equiv0.
> $$
> ([[Lec03.pdf#page=7|L3, sl. 7]], general integral — [[Lec03.pdf#page=6|L3, sl. 6]])

^algo
