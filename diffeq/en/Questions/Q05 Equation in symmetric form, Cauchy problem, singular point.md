---
type: exam-question
id: Q05
number: 5
original: "ДУ 1-го порядка в симметричной форме. Решение задачи Коши. Особая точка."
topic: "[[Equation in symmetric form]]"
tags: [exam, ode/symmetric-form]
sources: ["[[Lec02.pdf#page=6]]", "[[Lec02-en#^s6]]", "[[Lec02.pdf#page=7]]", "[[Lec02-en#^s7]]", "[[Lec02.pdf#page=8]]", "[[Lec02-en#^s8]]", "[[Lec02.pdf#page=9]]", "[[Lec02-en#^s9]]", "[[Lec02.pdf#page=10]]", "[[Lec02-en#^s10]]", "[[Lec02.pdf#page=15]]", "[[Lec02-en#^s15]]", "[[Lec02.pdf#page=19]]", "[[Lec02-en#^s19]]"]
prereqs: ["[[Equation in symmetric form]]", "[[Cauchy problem for an equation in symmetric form]]", "[[Singular point of an equation in symmetric form]]"]
status: draft
confidence: high
time_to_answer: "5 min"
---
# Q05. First-order DE in symmetric form. Solution of the Cauchy problem. Singular point.

> [!abstract] Answer in 30 seconds
> A DE in symmetric form is $m(x,y)dx+n(x,y)dy=0$, $m,n:G\to\mathbb{R}$ (1.2.1) ([[Lec02.pdf#page=6|L2, sl. 6]]); it splits into $\frac{dy}{dx}=-\frac mn$ and $\frac{dx}{dy}=-\frac nm$ ([[Lec02.pdf#page=7|L2, sl. 7]]). A solution of the Cauchy problem with initial data $(x_0,y_0)$ is either a solution $y(x)$ of problem (1.2.2) with $y(x_0)=y_0$, or a solution $x(y)$ of problem (1.2.3) with $x(y_0)=x_0$ ([[Lec02.pdf#page=8|L2, sl. 8]]). A singular point is a point where $m(x_0,y_0)=n(x_0,y_0)=0$ ([[Lec02.pdf#page=9|L2, sl. 9]]).

## Detailed answer

### Definitions

![[Equation in symmetric form#^def]]

![[Cauchy problem for an equation in symmetric form#^def]]

![[Singular point of an equation in symmetric form#^def]]

![[Singular point of an equation in symmetric form#^def2]]

## Answer outline (what to say, in order)

1. Definition 1.2.1 and the link with $y'=f(x,y)$: $dy-f\,dx=0$.
2. The two equations (1.2.2) and (1.2.3) and what their solution means.
3. Definition 1.2.2 of a solution of the Cauchy problem (“either … or”).
4. Singular and non-singular points.

## What else they may ask

- Existence theorem 1.2.1 at a non-singular point — Q6 ([[Lec02.pdf#page=10|L2, sl. 10]]).
- A uniqueness point for (1.2.1) is one for both (1.2.2) and (1.2.3) ([[Lec02.pdf#page=15|L2, sl. 15]]).
- The integral of an equation in symmetric form — Q7 ([[Lec02.pdf#page=19|L2, sl. 19]]).

## Typical mistakes

- Numbering of the equations: on the board (1.2.1.a)/(1.2.1.b), on the slides (1.2.2)/(1.2.3) ⟦S-L02P07⟧ ([[Lec02.pdf#page=7|L2, sl. 7]]).
- A non-singular point is $[m(x_0,y_0)]^2+[n(x_0,y_0)]^2\neq0$, not $m\cdot n\neq0$ ([[Lec02.pdf#page=10|L2, sl. 10]]).

## Related questions

- [[Q06 Existence and uniqueness for equations in symmetric form]] — Existence and uniqueness theorems for the solution of the Cauchy problem for a first-order DE in symmetric form.
- [[Q07 Integral and smooth integral]] — The notions of an integral and a smooth integral for an equation in symmetric form.
- [[Q01 First-order ODE, solution, integral curve, Cauchy problem]] — First-order ODE solved for the derivative. The notion of a solution. Integral curve, the Cauchy problem.

## Flashcards

#flashcards/ode

What is a solution of the Cauchy problem for $m\,dx+n\,dy=0$?::Either $y(x)$ is a solution of $\frac{dy}{dx}=-\frac mn$, $y(x_0)=y_0$; or $x(y)$ is a solution of $\frac{dx}{dy}=-\frac nm$, $x(y_0)=x_0$ ([[Lec02.pdf#page=8|L2, sl. 8]])
A singular point of equation (1.2.1)?::A point where $m(x_0,y_0)=n(x_0,y_0)=0$ ([[Lec02.pdf#page=9|L2, sl. 9]])

## Sources

- [[Lec02.pdf#page=6|L2, sl. 6]] · [[Lec02-en#^s6|transcript Lec02, slide 6]]
- [[Lec02.pdf#page=7|L2, sl. 7]] · [[Lec02-en#^s7|transcript Lec02, slide 7]]
- [[Lec02.pdf#page=8|L2, sl. 8]] · [[Lec02-en#^s8|transcript Lec02, slide 8]]
- [[Lec02.pdf#page=9|L2, sl. 9]] · [[Lec02-en#^s9|transcript Lec02, slide 9]]
- [[Lec02.pdf#page=10|L2, sl. 10]] · [[Lec02-en#^s10|transcript Lec02, slide 10]]
- [[Lec02.pdf#page=15|L2, sl. 15]] · [[Lec02-en#^s15|transcript Lec02, slide 15]]
- [[Lec02.pdf#page=19|L2, sl. 19]] · [[Lec02-en#^s19|transcript Lec02, slide 19]]

Notes: [[Equation in symmetric form]], [[Cauchy problem for an equation in symmetric form]], [[Singular point of an equation in symmetric form]]
