---
type: exam-question
id: Q20
number: 20
original: "Нормальные системы. Основные определения. Связь между ОДУ порядка m и нормальной системой."
topic: "[[Normal system]]"
tags: [exam, ode/normal-systems]
sources: ["[[Lec06.pdf#page=5]]", "[[Lec06-en#^s5]]", "[[Lec06.pdf#page=6]]", "[[Lec06-en#^s6]]", "[[Lec06.pdf#page=7]]", "[[Lec06-en#^s7]]", "[[Lec06.pdf#page=8]]", "[[Lec06-en#^s8]]", "[[Lec06.pdf#page=9]]", "[[Lec06-en#^s9]]", "[[Lec11b.pdf#page=9]]", "[[Lec11b-en#^s9]]"]
prereqs: ["[[ODE of order m]]", "[[Normal system]]", "[[Solution of a normal system]]", "[[Reducing an ODE of order m to a normal system]]"]
status: draft
confidence: high
time_to_answer: "6 min"
---
# Q20. Normal systems. Basic definitions. The relation between an ODE of order m and a normal system.

> [!abstract] Answer in 30 seconds
> A DE of order $m$: $\frac{d^mx}{dt^m}=f(t,x,\frac{dx}{dt},\dots,\frac{d^{m-1}x}{dt^{m-1}})$; a normal system (2.1.1): $\frac{dx_i}{dt}=f_i(t,x_1,\dots,x_m)$, $i=1,\dots,m$, $f_i:G\to\mathbb{R}$, $G\subset\mathbb{R}^{m+1}$ ([[Lec06.pdf#page=5|L6, sl. 5]]); a solution on $(a,b)$ is a set of differentiable $x_i(t)$ with $(t,x(t))\in G$ satisfying the system ([[Lec06.pdf#page=6|L6, sl. 6]]). Proposition 2.1.1: a DE of order $m$ reduces to the system $y_1'=y_2,\dots,y_{m-1}'=y_m$, $y_m'=f(t,y_1,\dots,y_m)$ for $y_1=x,\dots,y_m=x^{(m-1)}$ ([[Lec06.pdf#page=7|L6, sl. 7]], [[Lec06.pdf#page=8|sl. 8]]).

## Detailed answer

### Definitions

![[ODE of order m#^def]]

![[Normal system#^def]]

![[Solution of a normal system#^def]]

### Theorem

![[Reducing an ODE of order m to a normal system#^thm]]

### Proof

![[Reducing an ODE of order m to a normal system#^proof]]

> [!gap] The converse direction in Proposition 2.1.1
> The board has “⇔”, but only the fact that a solution of the equation gives a solution of the system is written out ([[Lec06.pdf#page=8|L6, sl. 8]]).

## Answer outline (what to say, in order)

1. The definition of a DE of order $m$.
2. The definition of a normal system and its solution.
3. Proposition 2.1.1: the substitution $y_k=x^{(k-1)}$.
4. The system of special form and the check that the collection $y_k$ is a solution.

## What else they may ask

- Mechanical interpretation — Q21 ([[Lec06.pdf#page=9|L6, sl. 9]]).
- The same reduction for an LDE-$n$ in the proof of Theorem 3.1.1 ([[Lec11b.pdf#page=9|L11b, sl. 9]]).

## Typical mistakes

- In the last equation the board has $f(t,y_1,\dots,y_{m-1})$; the correct form is $f(t,y_1,\dots,y_m)$ ⟦T-L06P08⟧ ([[Lec06.pdf#page=8|L6, sl. 8]]).
- In Definition 2.1.2 a word after “of order” is missing — a misprint on the slide, not a special notion ([[Lec06.pdf#page=5|L6, sl. 5]]).

## Related questions

- [[Q21 Mechanical interpretation of a normal system]] — Mechanical interpretation of a normal system.
- [[Q22 Vector form of a normal system, norms, vector functions]] — Vector form of a normal system. Vector and matrix norms. Continuity, differentiability and integrability of vector functions.
- [[Q40 Existence and uniqueness theorem for LDE-n]] — Existence and uniqueness theorem for an LDE-n.

## Flashcards

#flashcards/ode

How does a DE of order $m$ reduce to a normal system?::$y_1=x,\ y_2=x',\dots,y_m=x^{(m-1)}$: $y_k'=y_{k+1}$, $y_m'=f(t,y_1,\dots,y_m)$ ([[Lec06.pdf#page=8|L6, sl. 8]])
What is a solution of a normal system on $(a,b)$?::Differentiable $x_1(t),\dots,x_m(t)$, $(t,x(t))\in G$ and $\frac{dx_i}{dt}=f_i(t,x(t))$ ([[Lec06.pdf#page=6|L6, sl. 6]])

## Sources

- [[Lec06.pdf#page=5|L6, sl. 5]] · [[Lec06-en#^s5|transcript Lec06, slide 5]]
- [[Lec06.pdf#page=6|L6, sl. 6]] · [[Lec06-en#^s6|transcript Lec06, slide 6]]
- [[Lec06.pdf#page=7|L6, sl. 7]] · [[Lec06-en#^s7|transcript Lec06, slide 7]]
- [[Lec06.pdf#page=8|L6, sl. 8]] · [[Lec06-en#^s8|transcript Lec06, slide 8]]
- [[Lec06.pdf#page=9|L6, sl. 9]] · [[Lec06-en#^s9|transcript Lec06, slide 9]]
- [[Lec11b.pdf#page=9|L11b, sl. 9]] · [[Lec11b-en#^s9|transcript Lec11b, slide 9]]

Notes: [[ODE of order m]], [[Normal system]], [[Solution of a normal system]], [[Reducing an ODE of order m to a normal system]]
