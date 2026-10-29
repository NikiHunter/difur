---
type: exam-question
id: Q12
number: 12
original: "Линейное уравнение первого порядка."
topic: "[[First-order linear equation]]"
tags: [exam, ode/first-order-methods]
sources: ["[[Lec04.pdf#page=4]]", "[[Lec04-en#^s4]]", "[[Lec04.pdf#page=5]]", "[[Lec04-en#^s5]]", "[[Lec04.pdf#page=6]]", "[[Lec04-en#^s6]]", "[[Lec15.pdf#page=27]]", "[[Lec15-en#^s27]]"]
prereqs: ["[[First-order linear equation]]", "[[Solving a first-order linear equation]]"]
status: draft
confidence: high
time_to_answer: "7 min"
---
# Q12. First-order linear equation.

> [!abstract] Answer in 30 seconds
> The linear equation $y'=p(x)y+q(x)$, $p,q\in C(a,b)$, $G=(a,b)\times\mathbb{R}$; the general solution is $y=e^{\int p\,dx}\bigl(C+\int e^{-\int p\,dx}q\,dx\bigr)$, the solution of the Cauchy problem is $y=e^{\int_{x_0}^xp(t)dt}\bigl(y_0+\int_{x_0}^xe^{-\int_{x_0}^sp(t)dt}q(s)ds\bigr)$ ([[Lec04.pdf#page=4|L4, sl. 4]]). The general-solution formula is derived by the substitution $y=u\cdot v$: $v$ is chosen from $v'-pv=0$, then $u'v=q$ ([[Lec04.pdf#page=5|L4, sl. 5]], [[Lec04.pdf#page=6|sl. 6]]).

## Detailed answer

### Definitions

![[First-order linear equation#^def]]

### Theorem

![[First-order linear equation#^thm]]

### Method

![[Solving a first-order linear equation#^algo]]

> [!gap] The formula for the Cauchy problem without a derivation
> Only the general-solution formula is derived on the boards; the formula for the Cauchy problem is given without a derivation ([[Lec04.pdf#page=4|L4, sl. 4]]).

## Answer outline (what to say, in order)

1. The form of the equation; $G$ is a vertical strip.
2. The substitution $y=uv$ and the choice $v=e^{\int p\,dx}$ (the constant $C=0$).
3. Finding $u=\int q/v\,dx+C$.
4. The final general-solution formula; the formula for the Cauchy problem.

## What else they may ask

- The same formula is obtained by Lagrange's method for systems with $n=1$ ([[Lec15.pdf#page=27|L15, sl. 27]]).
- Why one function $v$ is enough ($C=0$ in $(*)$) ([[Lec04.pdf#page=5|L4, sl. 5]]).

## Typical mistakes

- In the inner integral of the Cauchy-problem formula the upper limit is $s$ ([[Lec04.pdf#page=4|L4, sl. 4]]).
- The boards do not name the method: it is the substitution $y=u\cdot v$ ([[Lec04.pdf#page=5|L4, sl. 5]]).

## Related questions

- [[Q09 Separable equations]] — Separable equations.
- [[Q60 Justification of Lagrange's method for linear systems]] — Justification of Lagrange's method for linear systems (the method of variation of an arbitrary constant).

## Flashcards

#flashcards/ode

General solution of the equation $y'=p(x)y+q(x)$?::$y=e^{\int p\,dx}\bigl(C+\int e^{-\int p\,dx}q\,dx\bigr)$ ([[Lec04.pdf#page=4|L4, sl. 4]])
How is $v$ chosen in the substitution $y=uv$?::From $v'-pv=0$ with $C=0$: $v=e^{\int p(x)dx}$ ([[Lec04.pdf#page=5|L4, sl. 5]])

## Sources

- [[Lec04.pdf#page=4|L4, sl. 4]] · [[Lec04-en#^s4|transcript Lec04, slide 4]]
- [[Lec04.pdf#page=5|L4, sl. 5]] · [[Lec04-en#^s5|transcript Lec04, slide 5]]
- [[Lec04.pdf#page=6|L4, sl. 6]] · [[Lec04-en#^s6|transcript Lec04, slide 6]]
- [[Lec15.pdf#page=27|L15, sl. 27]] · [[Lec15-en#^s27|transcript Lec15, slide 27]]

Notes: [[First-order linear equation]], [[Solving a first-order linear equation]]
