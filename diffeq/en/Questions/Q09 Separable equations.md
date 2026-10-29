---
type: exam-question
id: Q09
number: 9
original: "Уравнения с разделяющимися переменными."
topic: "[[Separable equation]]"
tags: [exam, ode/first-order-methods]
sources: ["[[Lec02.pdf#page=6]]", "[[Lec02-en#^s6]]", "[[Lec03.pdf#page=5]]", "[[Lec03-en#^s5]]", "[[Lec03.pdf#page=6]]", "[[Lec03-en#^s6]]", "[[Lec03.pdf#page=7]]", "[[Lec03-en#^s7]]"]
prereqs: ["[[Separable equation]]", "[[Theorem on the integral of a separated equation]]", "[[Separation of variables]]"]
status: draft
confidence: high
time_to_answer: "5 min"
---
# Q09. Separable equations.

> [!abstract] Answer in 30 seconds
> The equation $m_1(x)n_1(y)dx+m_2(x)n_2(y)dy=0$, $m_1,m_2\in C(a,b)$, $n_1,n_2\in C(\alpha,\beta)$, $G=(a,b)\times(\alpha,\beta)$ ([[Lec03.pdf#page=7|L3, sl. 7]]). Dividing by $m_2(x)n_1(y)$, on $G\setminus\{m_2(x)n_1(y)=0\}$ we get an equation with separated variables $\frac{m_1}{m_2}dx+\frac{n_2}{n_1}dy=0$; the division may have lost solutions, so $m_2(x)\equiv0$ and $n_1(y)\equiv0$ are checked separately ([[Lec03.pdf#page=7|L3, sl. 7]]).

## Detailed answer

### Definitions

![[Separable equation#^def]]

### Theorem

![[Theorem on the integral of a separated equation#^thm]]

### Method

![[Separation of variables#^algo]]

## Answer outline (what to say, in order)

1. The form of the equation and the conditions on the functions.
2. Division by $m_2(x)n_1(y)$ off the set of zeros.
3. The resulting equation with separated variables and its general integral.
4. Checking for lost solutions $m_2\equiv0$, $n_1\equiv0$.

## What else they may ask

- Why $\int m+\int n$ is a smooth integral — Q8 ([[Lec03.pdf#page=6|L3, sl. 6]]).
- The link with an equation in symmetric form ([[Lec02.pdf#page=6|L2, sl. 6]]).

## Typical mistakes

- Forgetting the “candidates” $m_2(x)\equiv0$ and $n_1(y)\equiv0$ ([[Lec03.pdf#page=7|L3, sl. 7]]).
- One may divide only off the set $\{(x,y):m_2(x)n_1(y)=0\}$ ([[Lec03.pdf#page=7|L3, sl. 7]]).

## Related questions

- [[Q08 Equations with separated variables]] — Equations with separated variables.
- [[Q10 Exact equations]] — Exact equations.
- [[Q12 First-order linear equation]] — First-order linear equation.

## Flashcards

#flashcards/ode

What must be checked separately after dividing by $m_2(x)n_1(y)$?::The candidate solutions $m_2(x)\equiv0$ and $n_1(y)\equiv0$ — they may have been lost in the division ([[Lec03.pdf#page=7|L3, sl. 7]])

## Sources

- [[Lec02.pdf#page=6|L2, sl. 6]] · [[Lec02-en#^s6|transcript Lec02, slide 6]]
- [[Lec03.pdf#page=5|L3, sl. 5]] · [[Lec03-en#^s5|transcript Lec03, slide 5]]
- [[Lec03.pdf#page=6|L3, sl. 6]] · [[Lec03-en#^s6|transcript Lec03, slide 6]]
- [[Lec03.pdf#page=7|L3, sl. 7]] · [[Lec03-en#^s7|transcript Lec03, slide 7]]

Notes: [[Separable equation]], [[Theorem on the integral of a separated equation]], [[Separation of variables]]
