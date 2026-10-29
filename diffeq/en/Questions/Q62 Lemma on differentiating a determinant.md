---
type: exam-question
id: Q62
number: 62
original: "Лемма о дифференцировании определителя."
topic: "[[Lemma on differentiating a determinant]]"
tags: [exam, ode/liouville]
sources: ["[[Lec16.pdf#page=6]]", "[[Lec16-en#^s6]]", "[[Lec16.pdf#page=7]]", "[[Lec16-en#^s7]]", "[[Lec16.pdf#page=8]]", "[[Lec16-en#^s8]]"]
prereqs: ["[[Lemma on differentiating a determinant]]"]
status: draft
confidence: medium
time_to_answer: "3 min"
---
# Q62. The lemma on differentiating a determinant.

> [!abstract] Answer in 30 seconds
> Lemma 4.5.1: the derivative of the determinant $\Delta(t)=\det(a_{ij}(t))$ equals the sum of $n$ determinants, in the $k$-th of which the $k$-th row is differentiated ([[Lec16.pdf#page=6|L16, sl. 6]]). Proof: $\Delta=\sum(-1)^{\sigma}a_{1i_1}\cdots a_{ni_n}$, and the derivative of each product is a sum of $n$ terms, in each of which one factor is differentiated ([[Lec16.pdf#page=7|L16, sl. 7]]).

## Detailed answer

### Theorem

![[Lemma on differentiating a determinant#^thm]]

### Proof

![[Lemma on differentiating a determinant#^proof]]

> [!gap] The last step
> The board does not say explicitly that the groups of terms are the expansions of determinants with a differentiated row ([[Lec16.pdf#page=7|L16, sl. 7]]).

## Answer outline (what to say, in order)

1. A determinant $\Delta(t)$ with function entries.
2. The statement of Lemma 4.5.1.
3. Expansion over permutations and differentiation of products.
4. Regrouping of the terms.

## What else they may ask

- Application: the proof of the Ostrogradsky–Liouville formula ([[Lec16.pdf#page=8|L16, sl. 8]]).

## Typical mistakes

- In each term one row is differentiated, not the whole determinant at once ([[Lec16.pdf#page=6|L16, sl. 6]]).

## Related questions

- [[Q63 Ostrogradsky–Liouville formula]] — The Ostrogradsky–Liouville formula.
- [[Q58 Theorem on properties of the fundamental matrix]] — The theorem on the properties of a fundamental matrix.

## Flashcards

#flashcards/ode

Lemma 4.5.1 on the derivative of a determinant?::$\Delta'(t)$ = the sum of $n$ determinants, in the $k$-th of which the $k$-th row is differentiated ([[Lec16.pdf#page=6|L16, sl. 6]])

## Sources

- [[Lec16.pdf#page=6|L16, sl. 6]] · [[Lec16-en#^s6|transcript Lec16, slide 6]]
- [[Lec16.pdf#page=7|L16, sl. 7]] · [[Lec16-en#^s7|transcript Lec16, slide 7]]
- [[Lec16.pdf#page=8|L16, sl. 8]] · [[Lec16-en#^s8|transcript Lec16, slide 8]]

Notes: [[Lemma on differentiating a determinant]]
