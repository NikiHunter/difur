---
type: exam-question
id: Q40
number: 40
original: "Теорема существования и единственности для ЛДУ-n."
topic: "[[Existence and uniqueness theorem for LDE-n]]"
tags: [exam, ode/linear-n]
sources: ["[[Lec06.pdf#page=8]]", "[[Lec06-en#^s8]]", "[[Lec08.pdf#page=6]]", "[[Lec08-en#^s6]]", "[[Lec11b.pdf#page=7]]", "[[Lec11b-en#^s7]]", "[[Lec11b.pdf#page=8]]", "[[Lec11b-en#^s8]]", "[[Lec11b.pdf#page=9]]", "[[Lec11b-en#^s9]]", "[[Lec11b.pdf#page=10]]", "[[Lec11b-en#^s10]]", "[[Lec11b.pdf#page=11]]", "[[Lec11b-en#^s11]]", "[[Lec12.pdf#page=12]]", "[[Lec12-en#^s12]]"]
prereqs: ["[[Cauchy problem for an LDE-n]]", "[[Existence and uniqueness theorem for LDE-n]]"]
status: draft
confidence: medium
time_to_answer: "7 min"
---
# Q40. Existence and uniqueness theorem for an LDE-n.

> [!abstract] Answer in 30 seconds
> Theorem 3.1.1: for any initial data $(t_0,x_0,\dots,x_0^{(n-1)})\in(a,b)\times\mathbb{R}^n$ the Cauchy problem has a solution on $(a,b)$, and two solutions with the same initial data coincide ([[Lec11b.pdf#page=8|L11b, sl. 8]]). Proof: by the substitution $y=(x,x',\dots,x^{(n-1)})^T$ the equation is equivalent to the system $y'=\mathbb{P}(t)y+\mathbb{Q}(t)$ ([[Lec11b.pdf#page=9|L11b, sl. 9]], [[Lec11b.pdf#page=10|sl. 10]]); $f=\mathbb{P}y+\mathbb{Q}$ is continuous and $\frac{\partial f}{\partial y}=\mathbb{P}\in C$, so the conditions of Picard's theorem and of the uniqueness theorem hold ([[Lec11b.pdf#page=11|L11b, sl. 11]]).

## Detailed answer

### Definitions

![[Cauchy problem for an LDE-n#^def]]

### Theorem

![[Existence and uniqueness theorem for LDE-n#^thm]]

### Proof

![[Existence and uniqueness theorem for LDE-n#^proof]]

> [!gap] Existence on the whole of $(a,b)$
> The proof refers to Picard's theorem, which gives a solution only on $[t_0-h,t_0+h]$; the passage to the whole of $(a,b)$ is not justified on the slides ([[Lec11b.pdf#page=11|L11b, sl. 11]], [[Lec08.pdf#page=6|L8, sl. 6]]).

## Answer outline (what to say, in order)

1. The statement of Theorem 3.1.1 (two items).
2. Reduction to a system: $y_k=x^{(k-1)}$, the matrix $\mathbb{P}(t)$, the column $\mathbb{Q}(t)$.
3. Equivalence of the equation and the system.
4. Checking the conditions of Picard and of uniqueness: $f$ and $\partial f/\partial y=\mathbb{P}$ are continuous.
5. Caveat: global existence on $(a,b)$ is not proved on the slides.

## What else they may ask

- Reducing a DE of order $m$ to a system — Proposition 2.1.1 ([[Lec06.pdf#page=8|L6, sl. 8]]).
- Where uniqueness is used: the proof of Theorem 3.2.2 ([[Lec12.pdf#page=12|L12, sl. 12]]).

## Typical mistakes

- In the last equation of the system the board has $-p_n(t)y_n$; the correct form is $-p_1(t)y_n$ ⟦T-L11bP09⟧ ([[Lec11b.pdf#page=9|L11b, sl. 9]]).
- The last row of the matrix $\mathbb{P}$: $(-p_n,-p_{n-1},\dots,-p_1)$ ([[Lec11b.pdf#page=9|L11b, sl. 9]]).

## Related questions

- [[Q39 Higher-order linear ODEs, basic definitions]] — Linear DEs of higher orders. Basic definitions.
- [[Q34 Existence and uniqueness theorem]] — Existence and uniqueness theorem.
- [[Q52 Existence and uniqueness of solutions of a linear system]] — Existence and uniqueness of solutions of a linear system of differential equations.

## Flashcards

#flashcards/ode

How does an LDE-$n$ reduce to a system?::$y=(x,x',\dots,x^{(n-1)})^T$: $y'=\mathbb{P}(t)y+\mathbb{Q}(t)$, the last row of $\mathbb{P}$ is $(-p_n,\dots,-p_1)$ ([[Lec11b.pdf#page=9|L11b, sl. 9]])

## Sources

- [[Lec06.pdf#page=8|L6, sl. 8]] · [[Lec06-en#^s8|transcript Lec06, slide 8]]
- [[Lec08.pdf#page=6|L8, sl. 6]] · [[Lec08-en#^s6|transcript Lec08, slide 6]]
- [[Lec11b.pdf#page=7|L11b, sl. 7]] · [[Lec11b-en#^s7|transcript Lec11b, slide 7]]
- [[Lec11b.pdf#page=8|L11b, sl. 8]] · [[Lec11b-en#^s8|transcript Lec11b, slide 8]]
- [[Lec11b.pdf#page=9|L11b, sl. 9]] · [[Lec11b-en#^s9|transcript Lec11b, slide 9]]
- [[Lec11b.pdf#page=10|L11b, sl. 10]] · [[Lec11b-en#^s10|transcript Lec11b, slide 10]]
- [[Lec11b.pdf#page=11|L11b, sl. 11]] · [[Lec11b-en#^s11|transcript Lec11b, slide 11]]
- [[Lec12.pdf#page=12|L12, sl. 12]] · [[Lec12-en#^s12|transcript Lec12, slide 12]]

Notes: [[Cauchy problem for an LDE-n]], [[Existence and uniqueness theorem for LDE-n]]
