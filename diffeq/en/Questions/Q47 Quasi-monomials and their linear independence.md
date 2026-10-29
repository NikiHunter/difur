---
type: exam-question
id: Q47
number: 47
original: "Квазиодночлены и их линейная независимость."
topic: "[[Quasi-monomial]]"
tags: [exam, ode/constant-coefficients]
sources: ["[[Lec13.pdf#page=8]]", "[[Lec13-en#^s8]]", "[[Lec13.pdf#page=11]]", "[[Lec13-en#^s11]]"]
prereqs: ["[[Quasi-monomial]]", "[[Lemma on linear independence of quasi-monomials]]"]
status: draft
confidence: low
time_to_answer: "3 min"
---
# Q47. Quasi-monomials and their linear independence.

> [!abstract] Answer in 30 seconds
> A quasi-monomial is a function $t^ke^{\lambda t}$ ([[Lec13.pdf#page=11|L13, sl. 11]]). Lemma 3.3.3: for a set of distinct pairs $(k_1,\lambda_1),\dots,(k_m,\lambda_m)$, $k_i\ge0$, the functions $t^{k_1}e^{\lambda_1t},\dots,t^{k_m}e^{\lambda_mt}$ are linearly independent on $\mathbb{R}$; the idea of the proof is induction on the number of distinct values $\lambda$ in the set ([[Lec13.pdf#page=11|L13, sl. 11]]).

## Detailed answer

### Definitions

![[Quasi-monomial#^def]]

### Theorem

![[Lemma on linear independence of quasi-monomials#^thm]]

### Proof

![[Lemma on linear independence of quasi-monomials#^idea]]

> [!gap] Proof of Lemma 3.3.3
> Only the idea is given — induction on the number $S$ of distinct $\lambda$ in the set ([[Lec13.pdf#page=11|L13, sl. 11]]).

## Answer outline (what to say, in order)

1. Definition 3.3.2.
2. Where they come from: a root $\lambda_i$ of multiplicity $k_i$.
3. Lemma 3.3.3.
4. The idea of the proof (induction on the number of distinct $\lambda$).

## What else they may ask

- Where quasi-monomials come from: a root $\lambda_i$ of multiplicity $k_i$ gives $e^{\lambda_it},\dots,t^{k_i-1}e^{\lambda_it}$ ([[Lec13.pdf#page=11|L13, sl. 11]]).
- Lemma 3.3.2 on a multiple root ([[Lec13.pdf#page=8|L13, sl. 8]]).

## Typical mistakes

- The pairs $(k_i,\lambda_i)$ are distinct, $k_i\geqslant0$ (the PDF text layer gives “$k_i>0$”, the image shows $\geqslant$) ([[Lec13.pdf#page=11|L13, sl. 11]]).

## Related questions

- [[Q46 Characteristic polynomial and its roots]] — The characteristic polynomial and its roots.
- [[Q49 Justification of Euler's method]] — Justification of Euler's method.

## Flashcards

#flashcards/ode

Lemma 3.3.3 on quasi-monomials?::For distinct pairs $(k_i,\lambda_i)$, $k_i\ge0$, the functions $t^{k_i}e^{\lambda_it}$ are linearly independent on $\mathbb{R}$ ([[Lec13.pdf#page=11|L13, sl. 11]])

## Sources

- [[Lec13.pdf#page=8|L13, sl. 8]] · [[Lec13-en#^s8|transcript Lec13, slide 8]]
- [[Lec13.pdf#page=11|L13, sl. 11]] · [[Lec13-en#^s11|transcript Lec13, slide 11]]

Notes: [[Quasi-monomial]], [[Lemma on linear independence of quasi-monomials]]
