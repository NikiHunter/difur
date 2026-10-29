---
type: exam-question
id: Q48
number: 48
original: "Овеществление ФСР."
topic: "[[Real fundamental system of solutions]]"
tags: [exam, ode/constant-coefficients]
sources: ["[[Lec13.pdf#page=12]]", "[[Lec13-en#^s12]]", "[[Lec13.pdf#page=13]]", "[[Lec13-en#^s13]]", "[[Lec13.pdf#page=14]]", "[[Lec13-en#^s14]]", "[[Lec13.pdf#page=16]]", "[[Lec13-en#^s16]]", "[[Lec13.pdf#page=17]]", "[[Lec13-en#^s17]]", "[[Lec15.pdf#page=33]]", "[[Lec15-en#^s33]]", "[[Lec15.pdf#page=34]]", "[[Lec15-en#^s34]]"]
prereqs: ["[[Real fundamental system of solutions]]"]
status: draft
confidence: high
time_to_answer: "6 min"
---
# Q48. Passing to a real FSS.

> [!abstract] Answer in 30 seconds
> Lemma 3.3.4: if $y_1,\dots,y_n$ is an FSS and $y_1=\bar y_2$, then $\psi_1=\frac{y_1+y_2}2$, $\psi_2=\frac{y_1-y_2}{2i}$, $y_3,\dots,y_n$ is also an FSS ([[Lec13.pdf#page=12|L13, sl. 12]]). $\psi_1,\psi_2$ are solutions as linear combinations; the Wronskian of the new system equals $\det\Phi\cdot\det K$, where $\det K=-\frac1{2i}\neq0$ ([[Lec13.pdf#page=13|L13, sl. 13]], [[Lec13.pdf#page=14|sl. 14]]). For a pair $\alpha\pm i\beta$ we get the real solutions $e^{\alpha t}\cos\beta t$, $e^{\alpha t}\sin\beta t$ ([[Lec13.pdf#page=17|L13, sl. 17]]).

## Detailed answer

### Theorem

![[Real fundamental system of solutions#^thm]]

### Proof

![[Real fundamental system of solutions#^proof]]

### Example

![[Real fundamental system of solutions#^example]]

## Answer outline (what to say, in order)

1. Complex roots and complex solutions.
2. The statement of Lemma 3.3.4.
3. ① $\psi_1,\psi_2$ are solutions.
4. ② The matrices $\Phi$, $\Psi$, $K$; $\det\Psi=\det\Phi\det K\neq0$.
5. An example of a pair $\alpha\pm i\beta$.

## What else they may ask

- The analogue for systems: the real fundamental matrix ([[Lec15.pdf#page=33|L15, sl. 33]], [[Lec15.pdf#page=34|sl. 34]]).
- Item 4 of the justification of Euler's method ([[Lec13.pdf#page=16|L13, sl. 16]]).

## Typical mistakes

- The equality $\Psi=\Phi K$ is not written on the board — only $\det\Psi=\det\Phi\cdot\det K$ is used ([[Lec13.pdf#page=14|L13, sl. 14]]).
- $\det K=-\frac1{4i}-\frac1{4i}=-\frac1{2i}$ ([[Lec13.pdf#page=14|L13, sl. 14]]).

## Related questions

- [[Q46 Characteristic polynomial and its roots]] — The characteristic polynomial and its roots.
- [[Q49 Justification of Euler's method]] — Justification of Euler's method.
- [[Q61 Justification of Euler's method for linear systems]] — Justification of Euler's method for linear systems.

## Flashcards

#flashcards/ode

Lemma 3.3.4 on passing to a real FSS?::$y_1=\bar y_2$ in an FSS ⇒ $\frac{y_1+y_2}2$, $\frac{y_1-y_2}{2i}$, $y_3,\dots,y_n$ is also an FSS ([[Lec13.pdf#page=12|L13, sl. 12]])
Real solutions for a pair of roots $\alpha\pm i\beta$?::$e^{\alpha t}\cos\beta t$ and $e^{\alpha t}\sin\beta t$ ([[Lec13.pdf#page=17|L13, sl. 17]])

## Sources

- [[Lec13.pdf#page=12|L13, sl. 12]] · [[Lec13-en#^s12|transcript Lec13, slide 12]]
- [[Lec13.pdf#page=13|L13, sl. 13]] · [[Lec13-en#^s13|transcript Lec13, slide 13]]
- [[Lec13.pdf#page=14|L13, sl. 14]] · [[Lec13-en#^s14|transcript Lec13, slide 14]]
- [[Lec13.pdf#page=16|L13, sl. 16]] · [[Lec13-en#^s16|transcript Lec13, slide 16]]
- [[Lec13.pdf#page=17|L13, sl. 17]] · [[Lec13-en#^s17|transcript Lec13, slide 17]]
- [[Lec15.pdf#page=33|L15, sl. 33]] · [[Lec15-en#^s33|transcript Lec15, slide 33]]
- [[Lec15.pdf#page=34|L15, sl. 34]] · [[Lec15-en#^s34|transcript Lec15, slide 34]]

Notes: [[Real fundamental system of solutions]]
