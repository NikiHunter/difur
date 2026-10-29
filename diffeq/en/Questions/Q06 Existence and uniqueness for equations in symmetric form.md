---
type: exam-question
id: Q06
number: 6
original: "Теоремы существования и единственности решения задачи Коши для ДУ 1-го порядка в симметричной форме."
topic: "[[Existence theorem for equations in symmetric form]]"
tags: [exam, ode/symmetric-form]
sources: ["[[Lec01.pdf#page=11]]", "[[Lec01-en#^s11]]", "[[Lec01.pdf#page=12]]", "[[Lec01-en#^s12]]", "[[Lec02.pdf#page=9]]", "[[Lec02-en#^s9]]", "[[Lec02.pdf#page=10]]", "[[Lec02-en#^s10]]", "[[Lec02.pdf#page=11]]", "[[Lec02-en#^s11]]", "[[Lec02.pdf#page=12]]", "[[Lec02-en#^s12]]", "[[Lec02.pdf#page=13]]", "[[Lec02-en#^s13]]", "[[Lec02.pdf#page=14]]", "[[Lec02-en#^s14]]", "[[Lec02.pdf#page=15]]", "[[Lec02-en#^s15]]", "[[Lec02.pdf#page=16]]", "[[Lec02-en#^s16]]", "[[Lec02.pdf#page=17]]", "[[Lec02-en#^s17]]", "[[Lec02.pdf#page=18]]", "[[Lec02-en#^s18]]"]
prereqs: ["[[Uniqueness point of an equation in symmetric form]]", "[[Existence theorem for equations in symmetric form]]", "[[Inverse function theorem for equations in symmetric form]]", "[[Uniqueness theorem for equations in symmetric form]]"]
status: draft
confidence: high
time_to_answer: "12 min"
---
# Q06. Existence and uniqueness theorems for the solution of the Cauchy problem for a first-order DE in symmetric form.

> [!abstract] Answer in 30 seconds
> Theorem 1.2.1: if $(x_0,y_0)$ is a non-singular point and $m,n\in C(G)$, then the Cauchy problem has a solution; proof: in a neighbourhood where $n\neq0$, Peano's theorem is applied to $y'=-\frac mn$ ([[Lec02.pdf#page=10|L2, sl. 10]], [[Lec02.pdf#page=11|sl. 11]]). Theorem 1.2.2: for $m\cdot n\neq0$ in $(x_0,y_0)$ the inverse function $x=\varphi^{-1}(y)$ of a solution of (1.2.2) solves (1.2.3) ([[Lec02.pdf#page=12|L2, sl. 12]]). Theorem 1.2.3: for $m,n\in C^1(G)$ and $m\cdot n\neq0$ the point $(x_0,y_0)$ is a uniqueness point; corollary — a unique integral curve passes through it ([[Lec02.pdf#page=16|L2, sl. 16]], [[Lec02.pdf#page=18|sl. 18]]).

## Detailed answer

### Definitions

![[Uniqueness point of an equation in symmetric form#^def]]

### Theorem

![[Existence theorem for equations in symmetric form#^thm]]

![[Inverse function theorem for equations in symmetric form#^thm]]

![[Uniqueness theorem for equations in symmetric form#^thm]]

![[Uniqueness theorem for equations in symmetric form#^cor]]

### Proof

![[Existence theorem for equations in symmetric form#^proof]]

![[Inverse function theorem for equations in symmetric form#^proof]]

![[Uniqueness theorem for equations in symmetric form#^proof]]

## Answer outline (what to say, in order)

1. A non-singular point; Theorem 1.2.1 and its proof via sign preservation and Peano's theorem.
2. Theorem 1.2.2: monotonicity of $\varphi$ and the derivative of the inverse function.
3. Definition 1.2.4 of a uniqueness point for (1.2.1).
4. Theorem 1.2.3: $\partial f/\partial y$ is continuous where $m\cdot n\neq0$; a reference to Theorem 1.1.2.
5. The corollary on the unique integral curve.

## What else they may ask

- The statements of Peano's theorem ([[Lec01.pdf#page=11|L1, sl. 11]]) and of uniqueness theorem 1.1.2 ([[Lec01.pdf#page=12|L1, sl. 12]]).
- Singular and non-singular points — Q5 ([[Lec02.pdf#page=9|L2, sl. 9]]).

## Typical mistakes

- A slip on the board for Theorem 1.2.2: $x_0=\varphi^{-1}(x_0)$ — the correct form is $\varphi^{-1}(y_0)$ ⟦T-L02P14⟧ ([[Lec02.pdf#page=14|L2, sl. 14]]).
- Theorem 1.2.1 needs only $m,n\in C(G)$ and non-singularity, while 1.2.3 needs $m,n\in C^1(G)$ and $m\cdot n\neq0$ ([[Lec02.pdf#page=10|L2, sl. 10]], [[Lec02.pdf#page=16|sl. 16]]).

## Related questions

- [[Q05 Equation in symmetric form, Cauchy problem, singular point]] — First-order DE in symmetric form. Solution of the Cauchy problem. Singular point.
- [[Q02 Existence and uniqueness theorems, singular, general and particular solutions]] — Existence and uniqueness theorems (statements). Singular, general and particular solutions.
- [[Q07 Integral and smooth integral]] — The notions of an integral and a smooth integral for an equation in symmetric form.

## Flashcards

#flashcards/ode

Conditions of existence theorem 1.2.1?::$(x_0,y_0)$ is a non-singular point of (1.2.1), $m,n\in C(G)$ ([[Lec02.pdf#page=10|L2, sl. 10]])
Conditions of uniqueness theorem 1.2.3?::$m,n\in C^1(G)$ and $m(x_0,y_0)\cdot n(x_0,y_0)\neq0$ ([[Lec02.pdf#page=16|L2, sl. 16]])

## Sources

- [[Lec01.pdf#page=11|L1, sl. 11]] · [[Lec01-en#^s11|transcript Lec01, slide 11]]
- [[Lec01.pdf#page=12|L1, sl. 12]] · [[Lec01-en#^s12|transcript Lec01, slide 12]]
- [[Lec02.pdf#page=9|L2, sl. 9]] · [[Lec02-en#^s9|transcript Lec02, slide 9]]
- [[Lec02.pdf#page=10|L2, sl. 10]] · [[Lec02-en#^s10|transcript Lec02, slide 10]]
- [[Lec02.pdf#page=11|L2, sl. 11]] · [[Lec02-en#^s11|transcript Lec02, slide 11]]
- [[Lec02.pdf#page=12|L2, sl. 12]] · [[Lec02-en#^s12|transcript Lec02, slide 12]]
- [[Lec02.pdf#page=13|L2, sl. 13]] · [[Lec02-en#^s13|transcript Lec02, slide 13]]
- [[Lec02.pdf#page=14|L2, sl. 14]] · [[Lec02-en#^s14|transcript Lec02, slide 14]]
- [[Lec02.pdf#page=15|L2, sl. 15]] · [[Lec02-en#^s15|transcript Lec02, slide 15]]
- [[Lec02.pdf#page=16|L2, sl. 16]] · [[Lec02-en#^s16|transcript Lec02, slide 16]]
- [[Lec02.pdf#page=17|L2, sl. 17]] · [[Lec02-en#^s17|transcript Lec02, slide 17]]
- [[Lec02.pdf#page=18|L2, sl. 18]] · [[Lec02-en#^s18|transcript Lec02, slide 18]]

Notes: [[Uniqueness point of an equation in symmetric form]], [[Existence theorem for equations in symmetric form]], [[Inverse function theorem for equations in symmetric form]], [[Uniqueness theorem for equations in symmetric form]]
