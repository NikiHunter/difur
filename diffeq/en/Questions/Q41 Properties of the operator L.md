---
type: exam-question
id: Q41
number: 41
original: "Свойства оператора, порождающего однородные линейные уравнения порядка n."
topic: "[[Theorem on the linearity of the operator L]]"
tags: [exam, ode/linear-homogeneous]
sources: ["[[Lec12.pdf#page=4]]", "[[Lec12-en#^s4]]", "[[Lec12.pdf#page=5]]", "[[Lec12-en#^s5]]", "[[Lec12.pdf#page=6]]", "[[Lec12-en#^s6]]", "[[Lec13.pdf#page=4]]", "[[Lec13-en#^s4]]"]
prereqs: ["[[Homogeneous linear equation of order n]]", "[[Theorem on the linearity of the operator L]]"]
status: draft
confidence: medium
time_to_answer: "3 min"
---
# Q41. Properties of the operator generating homogeneous linear equations of order n.

> [!abstract] Answer in 30 seconds
> The operator $L:C^n((a,b))\to C((a,b))$, $L(x)=x^{(n)}+p_1(t)x^{(n-1)}+\dots+p_n(t)x$; $x$ is a solution of the HLDE-$n$ $\Leftrightarrow$ $L(x)\equiv0$ ([[Lec12.pdf#page=4|L12, sl. 4]]). Theorem 3.2.1: $L$ is a linear operator: $L(x_1+x_2)=L(x_1)+L(x_2)$, $L(\alpha x_1)=\alpha L(x_1)$; Corollary 3.2.1: the set of solutions of an HLDE-$n$ is a linear space, and every linear combination of solutions is a solution ([[Lec12.pdf#page=5|L12, sl. 5]]).

## Detailed answer

### Definitions

![[Homogeneous linear equation of order n#^def]]

### Theorem

![[Theorem on the linearity of the operator L#^thm]]

![[Theorem on the linearity of the operator L#^cor]]

> [!gap] Proof of Theorem 3.2.1
> The handwritten insertion only spells out what “linear operator” means; there is no proof ([[Lec12.pdf#page=5|L12, sl. 5]]).

## Answer outline (what to say, in order)

1. The definition of the operator $L$ and its link with the HLDE-$n$.
2. Theorem 3.2.1: the two linearity properties.
3. Corollary 3.2.1 and the remark on linear combinations.

## What else they may ask

- Linear dependence of functions ([[Lec12.pdf#page=6|L12, sl. 6]]).
- A basis of the solution space is an FSS, Q44–Q45 ([[Lec13.pdf#page=4|L13, sl. 4]]).

## Typical mistakes

- The slides' ОЛДУ-$n$ / ОДЛУ-$n$ / ЛОДУ-$n$ are one and the same equation, the HLDE ⟦S-L12P05⟧ ([[Lec12.pdf#page=4|L12, sl. 4]]).
- The operator acts from $C^n((a,b))$ to $C((a,b))$ ([[Lec12.pdf#page=4|L12, sl. 4]]).

## Related questions

- [[Q42 Wronskian]] — The Wronski determinant.
- [[Q44 Fundamental system of solutions and the theorem on its existence]] — Fundamental system of solutions. The theorem on the existence of an FSS.
- [[Q45 Theorem on the general solution of an HLDE-n]] — The theorem on the general solution of an HLDE-n.
- [[Q53 Theorem on the solution set of a homogeneous linear system]] — The theorem on the set of solutions of a homogeneous linear system.

## Flashcards

#flashcards/ode

A corollary of the linearity of the operator $L$?::The set of solutions of an HLDE-$n$ is a linear space ([[Lec12.pdf#page=5|L12, sl. 5]])

## Sources

- [[Lec12.pdf#page=4|L12, sl. 4]] · [[Lec12-en#^s4|transcript Lec12, slide 4]]
- [[Lec12.pdf#page=5|L12, sl. 5]] · [[Lec12-en#^s5|transcript Lec12, slide 5]]
- [[Lec12.pdf#page=6|L12, sl. 6]] · [[Lec12-en#^s6|transcript Lec12, slide 6]]
- [[Lec13.pdf#page=4|L13, sl. 4]] · [[Lec13-en#^s4|transcript Lec13, slide 4]]

Notes: [[Homogeneous linear equation of order n]], [[Theorem on the linearity of the operator L]]
