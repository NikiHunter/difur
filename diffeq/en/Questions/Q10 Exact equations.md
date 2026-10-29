---
type: exam-question
id: Q10
number: 10
original: "Уравнения в полных дифференциалах."
topic: "[[Exact equation]]"
tags: [exam, ode/first-order-methods]
sources: ["[[Lec03.pdf#page=8]]", "[[Lec03-en#^s8]]", "[[Lec03.pdf#page=9]]", "[[Lec03-en#^s9]]", "[[Lec03.pdf#page=10]]", "[[Lec03-en#^s10]]", "[[Lec03.pdf#page=11]]", "[[Lec03-en#^s11]]", "[[Lec03.pdf#page=12]]", "[[Lec03-en#^s12]]", "[[Lec03.pdf#page=13]]", "[[Lec03-en#^s13]]", "[[Lec03.pdf#page=14]]", "[[Lec03-en#^s14]]", "[[Lec03.pdf#page=15]]", "[[Lec03-en#^s15]]"]
prereqs: ["[[Exact equation]]", "[[Theorem on the integral of an exact equation]]", "[[Criterion for an exact equation]]", "[[Solving an exact equation]]"]
status: draft
confidence: high
time_to_answer: "10 min"
---
# Q10. Exact equations.

> [!abstract] Answer in 30 seconds
> The equation $m\,dx+n\,dy=0$ ($m,n\in C(G)$) is exact if $\exists u\in C^1(G)$: $u_x=m$, $u_y=n$; such $u$ is an integral (Theorem 1.3.2) ([[Lec03.pdf#page=8|L3, sl. 8]]). In a rectangle $G$ with $m,n\in C^1(G)$ the criterion is $\frac{\partial m}{\partial y}=\frac{\partial n}{\partial x}$ (Theorem 1.3.3) ([[Lec03.pdf#page=10|L3, sl. 10]]); $u$ is found by the formula $u=\int_{x_0}^xm(s,y)ds+\int_{y_0}^yn(x_0,t)dt$ ([[Lec03.pdf#page=14|L3, sl. 14]]).

## Detailed answer

### Definitions

![[Exact equation#^def]]

### Theorem

![[Theorem on the integral of an exact equation#^thm]]

![[Criterion for an exact equation#^thm]]

### Proof

![[Theorem on the integral of an exact equation#^proof]]

![[Criterion for an exact equation#^proof]]

### Method

![[Solving an exact equation#^algo]]

## Answer outline (what to say, in order)

1. Definition 1.3.1 and the total differential $du$.
2. Theorem 1.3.2: $u$ is an integral.
3. Theorem 1.3.3: necessity via the equality of mixed derivatives.
4. Sufficiency: we build $u$ by integrating in $x$ and choose $\varphi(y)$.
5. The final formulas for $u$ (two of them).

## What else they may ask

- The second formula — “if we had started with the vertical line” ([[Lec03.pdf#page=13|L3, sl. 13]]).
- Differentiating an integral with respect to a parameter — a refresher on the board ([[Lec03.pdf#page=12|L3, sl. 12]]).
- If the test fails — the integrating factor, Q11 ([[Lec03.pdf#page=15|L3, sl. 15]]).

## Typical mistakes

- Theorem 1.3.3 is proved for a rectangle $G=(a,b)\times(\alpha,\beta)$ and $m,n\in C^1(G)$ ([[Lec03.pdf#page=10|L3, sl. 10]]).
- In the second term of the formula $x$ is fixed: $n(x_0,t)$ ([[Lec03.pdf#page=14|L3, sl. 14]]).

## Related questions

- [[Q07 Integral and smooth integral]] — The notions of an integral and a smooth integral for an equation in symmetric form.
- [[Q11 Integrating factor]] — Integrating factor. The theorem on the existence of an integrating factor.
- [[Q08 Equations with separated variables]] — Equations with separated variables.

## Flashcards

#flashcards/ode

Criterion for an exact equation (Theorem 1.3.3)?::In $G=(a,b)\times(\alpha,\beta)$, $m,n\in C^1(G)$: the equation is exact ⇔ $\partial m/\partial y=\partial n/\partial x$ ([[Lec03.pdf#page=10|L3, sl. 10]])
Formula for $u$ in an exact equation?::$u=\int_{x_0}^xm(s,y)ds+\int_{y_0}^yn(x_0,t)dt$ or $\int_{x_0}^xm(s,y_0)ds+\int_{y_0}^yn(x,t)dt$ ([[Lec03.pdf#page=14|L3, sl. 14]])

## Sources

- [[Lec03.pdf#page=8|L3, sl. 8]] · [[Lec03-en#^s8|transcript Lec03, slide 8]]
- [[Lec03.pdf#page=9|L3, sl. 9]] · [[Lec03-en#^s9|transcript Lec03, slide 9]]
- [[Lec03.pdf#page=10|L3, sl. 10]] · [[Lec03-en#^s10|transcript Lec03, slide 10]]
- [[Lec03.pdf#page=11|L3, sl. 11]] · [[Lec03-en#^s11|transcript Lec03, slide 11]]
- [[Lec03.pdf#page=12|L3, sl. 12]] · [[Lec03-en#^s12|transcript Lec03, slide 12]]
- [[Lec03.pdf#page=13|L3, sl. 13]] · [[Lec03-en#^s13|transcript Lec03, slide 13]]
- [[Lec03.pdf#page=14|L3, sl. 14]] · [[Lec03-en#^s14|transcript Lec03, slide 14]]
- [[Lec03.pdf#page=15|L3, sl. 15]] · [[Lec03-en#^s15|transcript Lec03, slide 15]]

Notes: [[Exact equation]], [[Theorem on the integral of an exact equation]], [[Criterion for an exact equation]], [[Solving an exact equation]]
