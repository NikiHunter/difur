---
type: exam-question
id: Q08
number: 8
original: "Уравнения с разделенными переменными."
topic: "[[Equation with separated variables]]"
tags: [exam, ode/first-order-methods]
sources: ["[[Lec02.pdf#page=19]]", "[[Lec02-en#^s19]]", "[[Lec03.pdf#page=5]]", "[[Lec03-en#^s5]]", "[[Lec03.pdf#page=6]]", "[[Lec03-en#^s6]]", "[[Lec03.pdf#page=7]]", "[[Lec03-en#^s7]]"]
prereqs: ["[[Equation with separated variables]]", "[[Theorem on the integral of a separated equation]]"]
status: draft
confidence: high
time_to_answer: "5 min"
---
# Q08. Equations with separated variables.

> [!abstract] Answer in 30 seconds
> The equation $m(x)dx+n(y)dy=0$, $m\in C(a,b)$, $n\in C(\alpha,\beta)$, $G=(a,b)\times(\alpha,\beta)$, $m^2(x_0)+n^2(y_0)\neq0$ ([[Lec03.pdf#page=5|L3, sl. 5]]). By Theorem 1.3.1, $U(x,y)=\int_{x_0}^xm(s)ds+\int_{y_0}^yn(t)dt$ is a smooth integral and $U=C$ is the general integral ([[Lec03.pdf#page=6|L3, sl. 6]]).

## Detailed answer

### Definitions

![[Equation with separated variables#^def]]

### Theorem

![[Theorem on the integral of a separated equation#^thm]]

### Proof

![[Theorem on the integral of a separated equation#^proof]]

### Method

![[Equation with separated variables#^algo]]

## Answer outline (what to say, in order)

1. The conditions on $G$, $m$, $n$ and the point $(x_0,y_0)$.
2. The formula $U(x,y)$.
3. Check: $U\in C^1$, the determinant $\begin{vmatrix}m&n\\ m&n\end{vmatrix}=0$, $|m|+|n|\neq0$.
4. The general integral $U=C$.

## What else they may ask

- Definitions of an integral and a smooth integral — Q7 ([[Lec02.pdf#page=19|L2, sl. 19]]).
- Reducing a separable equation to this form — Q9 ([[Lec03.pdf#page=7|L3, sl. 7]]).

## Typical mistakes

- The smoothness of the integral follows from $|m(x)|+|n(y)|\neq0$, i.e. from the condition $m^2+n^2\neq0$ ([[Lec03.pdf#page=6|L3, sl. 6]]).
- The caption “…for separable equations” on the board ⟦A-L03P06⟧ refers to the same formula ([[Lec03.pdf#page=6|L3, sl. 6]]).

## Related questions

- [[Q07 Integral and smooth integral]] — The notions of an integral and a smooth integral for an equation in symmetric form.
- [[Q09 Separable equations]] — Separable equations.
- [[Q10 Exact equations]] — Exact equations.

## Flashcards

#flashcards/ode

The smooth integral of the equation $m(x)dx+n(y)dy=0$ (Theorem 1.3.1)?::$U(x,y)=\int_{x_0}^xm(s)ds+\int_{y_0}^yn(t)dt$ ([[Lec03.pdf#page=5|L3, sl. 5]])

## Sources

- [[Lec02.pdf#page=19|L2, sl. 19]] · [[Lec02-en#^s19|transcript Lec02, slide 19]]
- [[Lec03.pdf#page=5|L3, sl. 5]] · [[Lec03-en#^s5|transcript Lec03, slide 5]]
- [[Lec03.pdf#page=6|L3, sl. 6]] · [[Lec03-en#^s6|transcript Lec03, slide 6]]
- [[Lec03.pdf#page=7|L3, sl. 7]] · [[Lec03-en#^s7|transcript Lec03, slide 7]]

Notes: [[Equation with separated variables]], [[Theorem on the integral of a separated equation]]
