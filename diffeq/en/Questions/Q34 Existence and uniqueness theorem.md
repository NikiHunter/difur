---
type: exam-question
id: Q34
number: 34
original: "Теорема существования и единственности."
topic: "[[Existence and uniqueness theorem]]"
tags: [exam, ode/uniqueness]
sources: ["[[Lec07.pdf#page=7]]", "[[Lec07-en#^s7]]", "[[Lec08.pdf#page=4]]", "[[Lec08-en#^s4]]", "[[Lec10.pdf#page=4]]", "[[Lec10-en#^s4]]", "[[Lec10.pdf#page=8]]", "[[Lec10-en#^s8]]", "[[Lec11b.pdf#page=11]]", "[[Lec11b-en#^s11]]"]
prereqs: ["[[Existence and uniqueness theorem]]"]
status: draft
confidence: low
time_to_answer: "3 min"
---
# Q34. Existence and uniqueness theorem.

> [!abstract] Answer in 30 seconds
> Theorem 2.5.2: if $f\in C(G)$ and $\frac{\partial f}{\partial x}\in C(G)$, then for every $(t_0,x_0)\in G$ the Cauchy problem has a solution and $G$ is a uniqueness domain ([[Lec10.pdf#page=8|L10, sl. 8]]). The slides give no proof; by Theorem 2.3.1, the condition $\frac{\partial f}{\partial x}\in C(G)$ implies $f\in\mathrm{Lip}_{x,loc}(G)$ ([[Lec07.pdf#page=7|L7, sl. 7]]).

## Detailed answer

### Theorem

![[Existence and uniqueness theorem#^thm]]

How the theorem is connected with Theorems 2.3.1, 2.4.1 and 2.5.1 — see the block “Addition beyond the lecture material” in the note [[Existence and uniqueness theorem]] ([[Lec10.pdf#page=8|L10, sl. 8]]).

> [!gap] Proof of Theorem 2.5.2
> The slide gives only the statement ([[Lec10.pdf#page=8|L10, sl. 8]]).

## Answer outline (what to say, in order)

1. The statement of Theorem 2.5.2.
2. The condition $\partial f/\partial x\in C(G)$ and Theorem 2.3.1.
3. Existence — Picard's theorem, uniqueness — Theorem 2.5.1 (the link is not written out on the slides).

## What else they may ask

- Theorem 2.3.1: $\frac{\partial f}{\partial x}\in C(G)\Rightarrow f\in\mathrm{Lip}_{x,loc}(G)$ ([[Lec07.pdf#page=7|L7, sl. 7]]).
- The theorems of Picard and of uniqueness ([[Lec08.pdf#page=4|L8, sl. 4]], [[Lec10.pdf#page=4|L10, sl. 4]]).
- Application to an LDE-$n$ — Theorem 3.1.1 ([[Lec11b.pdf#page=11|L11b, sl. 11]]).

## Typical mistakes

- In Theorem 2.5.2 the hypothesis is the continuity of $\frac{\partial f}{\partial x}$, while in Theorem 2.5.1 it is local Lipschitz continuity ([[Lec10.pdf#page=4|L10, sl. 4]], [[Lec10.pdf#page=8|sl. 8]]).

## Related questions

- [[Q33 Uniqueness theorem]] — Uniqueness theorem.
- [[Q26 Picard's theorem and the beginning of its proof]] — Picard's theorem and the beginning of its proof.
- [[Q24 Criterion of local Lipschitz continuity]] — The criterion of local Lipschitz continuity for functions.
- [[Q40 Existence and uniqueness theorem for LDE-n]] — Existence and uniqueness theorem for an LDE-n.

## Flashcards

#flashcards/ode

Existence and uniqueness theorem 2.5.2?::$f,\ \partial f/\partial x\in C(G)$ ⇒ the Cauchy problem has a solution at every point and $G$ is a uniqueness domain ([[Lec10.pdf#page=8|L10, sl. 8]])

## Sources

- [[Lec07.pdf#page=7|L7, sl. 7]] · [[Lec07-en#^s7|transcript Lec07, slide 7]]
- [[Lec08.pdf#page=4|L8, sl. 4]] · [[Lec08-en#^s4|transcript Lec08, slide 4]]
- [[Lec10.pdf#page=4|L10, sl. 4]] · [[Lec10-en#^s4|transcript Lec10, slide 4]]
- [[Lec10.pdf#page=8|L10, sl. 8]] · [[Lec10-en#^s8|transcript Lec10, slide 8]]
- [[Lec11b.pdf#page=11|L11b, sl. 11]] · [[Lec11b-en#^s11|transcript Lec11b, slide 11]]

Notes: [[Existence and uniqueness theorem]]
