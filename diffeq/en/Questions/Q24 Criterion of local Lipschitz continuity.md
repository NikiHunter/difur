---
type: exam-question
id: Q24
number: 24
original: "Критерий локальной липшицевости для функций."
topic: "[[Criterion of local Lipschitz continuity]]"
tags: [exam, ode/lipschitz]
sources: ["[[Lec07.pdf#page=5]]", "[[Lec07-en#^s5]]", "[[Lec07.pdf#page=6]]", "[[Lec07-en#^s6]]", "[[Lec07.pdf#page=7]]", "[[Lec07-en#^s7]]", "[[Lec07.pdf#page=8]]", "[[Lec07-en#^s8]]", "[[Lec07.pdf#page=9]]", "[[Lec07-en#^s9]]", "[[Lec07.pdf#page=10]]", "[[Lec07-en#^s10]]", "[[Lec10.pdf#page=8]]", "[[Lec10-en#^s8]]"]
prereqs: ["[[Jacobian matrix]]", "[[Local Lipschitz condition]]", "[[Criterion of local Lipschitz continuity]]"]
status: draft
confidence: high
time_to_answer: "7 min"
---
# Q24. The criterion of local Lipschitz continuity for functions.

> [!abstract] Answer in 30 seconds
> Theorem 2.3.1: if $\frac{\partial f}{\partial x}\in C(G)$ (all entries of the Jacobian matrix are continuous), then $f\in\mathrm{Lip}_{x,loc}(G)$; corollary: in a convex $G$ with $\|\frac{\partial f}{\partial x}\|\le M$ $f\in\mathrm{Lip}_x(G)$ with $L=mM$ ([[Lec07.pdf#page=7|L7, sl. 7]]). Proof: in a closed neighbourhood $\overline U$ the partial derivatives are bounded by $M$; for $g(s)=f_i(t,\bar x+s(\bar{\bar x}-\bar x))$ Lagrange's formula gives $|f_i(t,\bar x)-f_i(t,\bar{\bar x})|=|g'(\theta)|\le nM|\bar{\bar x}-\bar x|$ ([[Lec07.pdf#page=8|L7, sl. 8]], [[Lec07.pdf#page=10|sl. 10]]).

## Detailed answer

### Definitions

![[Jacobian matrix#^def]]

![[Local Lipschitz condition#^def]]

### Theorem

![[Criterion of local Lipschitz continuity#^thm]]

![[Criterion of local Lipschitz continuity#^cor]]

### Proof

![[Criterion of local Lipschitz continuity#^proof]]

## Answer outline (what to say, in order)

1. The Jacobian matrix and its continuity.
2. The statement of Theorem 2.3.1 and the corollary.
3. The neighbourhood $\overline U\subset G$, the bound $M$ on the derivatives.
4. The auxiliary $g(s)$ on a segment, Lagrange's formula.
5. The estimate $|g'(s)|\le nM|\bar{\bar x}-\bar x|$ ⇒ the constant $L=nM$.

## What else they may ask

- A refresher on the Jacobian matrix ([[Lec07.pdf#page=6|L7, sl. 6]]).
- This condition appears in existence and uniqueness theorem 2.5.2 ([[Lec10.pdf#page=8|L10, sl. 8]]).

## Typical mistakes

- Despite the title of the slide, Theorem 2.3.1 is only a sufficient condition (“⇒”) ⟦S-L07P07⟧ ([[Lec07.pdf#page=7|L7, sl. 7]]).
- The slide has $L=mM$, the boards $L=nM$ — the same dimension denoted by different letters ([[Lec07.pdf#page=8|L7, sl. 8]]).

## Related questions

- [[Q23 Lipschitz condition and local Lipschitz condition]] — The Lipschitz condition. The local Lipschitz condition.
- [[Q25 Theorem on Lipschitz functions on compact sets]] — The theorem on Lipschitz functions on compact sets.
- [[Q34 Existence and uniqueness theorem]] — Existence and uniqueness theorem.

## Flashcards

#flashcards/ode

Theorem 2.3.1 on local Lipschitz continuity?::$\frac{\partial f}{\partial x}\in C(G)$ ⇒ $f\in\mathrm{Lip}_{x,loc}(G)$ ([[Lec07.pdf#page=7|L7, sl. 7]])
The Lipschitz constant in the corollary of Theorem 2.3.1?::$L=mM$ for convex $G$ and $\|\partial f/\partial x\|\le M$ ([[Lec07.pdf#page=7|L7, sl. 7]])

## Sources

- [[Lec07.pdf#page=5|L7, sl. 5]] · [[Lec07-en#^s5|transcript Lec07, slide 5]]
- [[Lec07.pdf#page=6|L7, sl. 6]] · [[Lec07-en#^s6|transcript Lec07, slide 6]]
- [[Lec07.pdf#page=7|L7, sl. 7]] · [[Lec07-en#^s7|transcript Lec07, slide 7]]
- [[Lec07.pdf#page=8|L7, sl. 8]] · [[Lec07-en#^s8|transcript Lec07, slide 8]]
- [[Lec07.pdf#page=9|L7, sl. 9]] · [[Lec07-en#^s9|transcript Lec07, slide 9]]
- [[Lec07.pdf#page=10|L7, sl. 10]] · [[Lec07-en#^s10|transcript Lec07, slide 10]]
- [[Lec10.pdf#page=8|L10, sl. 8]] · [[Lec10-en#^s8|transcript Lec10, slide 8]]

Notes: [[Jacobian matrix]], [[Local Lipschitz condition]], [[Criterion of local Lipschitz continuity]]
