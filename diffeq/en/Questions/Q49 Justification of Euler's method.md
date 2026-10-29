---
type: exam-question
id: Q49
number: 49
original: "Обоснование метода Эйлера."
topic: "[[Euler's method]]"
tags: [exam, ode/constant-coefficients]
sources: ["[[Lec13.pdf#page=3]]", "[[Lec13-en#^s3]]", "[[Lec13.pdf#page=4]]", "[[Lec13-en#^s4]]", "[[Lec13.pdf#page=8]]", "[[Lec13-en#^s8]]", "[[Lec13.pdf#page=11]]", "[[Lec13-en#^s11]]", "[[Lec13.pdf#page=12]]", "[[Lec13-en#^s12]]", "[[Lec13.pdf#page=15]]", "[[Lec13-en#^s15]]", "[[Lec13.pdf#page=16]]", "[[Lec13-en#^s16]]", "[[Lec13.pdf#page=17]]", "[[Lec13-en#^s17]]"]
prereqs: ["[[Homogeneous linear equation with constant coefficients]]", "[[Characteristic polynomial]]", "[[Lemma on a multiple root of the characteristic polynomial]]", "[[Lemma on linear independence of quasi-monomials]]", "[[Real fundamental system of solutions]]", "[[Euler's method]]"]
status: draft
confidence: low
time_to_answer: "8 min"
---
# Q49. Justification of Euler's method.

> [!abstract] Answer in 30 seconds
> Euler's method for an HLDE-$n$ with constant coefficients: find the roots $p_n(\lambda)$; simple real roots give $e^{\lambda_it}$, a root of multiplicity $m$ gives $e^{\lambda_0t},\dots,t^{m-1}e^{\lambda_0t}$, a pair $\alpha\pm\beta i$ gives $e^{\alpha t}\cos\beta t$, $e^{\alpha t}\sin\beta t$, and for multiplicity $m$ the same functions multiplied by $t^k$, $k<m$ ([[Lec13.pdf#page=16|L13, sl. 16]]). The justification is given by Lemmas 3.3.1–3.3.4 (“we give a number of statements justifying Euler's method”) ([[Lec13.pdf#page=3|L13, sl. 3]], [[Lec13.pdf#page=8|sl. 8]], [[Lec13.pdf#page=11|sl. 11]], [[Lec13.pdf#page=12|sl. 12]]).

## Detailed answer

### Definitions

![[Homogeneous linear equation with constant coefficients#^def]]

![[Characteristic polynomial#^def]]

### Theorem

![[Characteristic polynomial#^thm]]

![[Lemma on a multiple root of the characteristic polynomial#^thm]]

![[Lemma on linear independence of quasi-monomials#^thm]]

![[Real fundamental system of solutions#^thm]]

### Method

![[Euler's method#^algo]]

### Example

![[Real fundamental system of solutions#^example]]

How the items of the method are connected with the lemmas — see the block “Addition beyond the lecture material” in the note [[Euler's method]] ([[Lec13.pdf#page=16|L13, sl. 16]]).

> [!gap] Items 2–5 without proofs
> On the slide “Justification of Euler's method” the statements are listed without derivation; the “item — lemma” correspondence is not indicated, and item 5 (multiple complex roots) is not treated separately ([[Lec13.pdf#page=16|L13, sl. 16]]).

## Answer outline (what to say, in order)

1. The equation and the characteristic polynomial.
2. The five items of the method.
3. Lemmas 3.3.1–3.3.4 as the justification.
4. A complex pair: real and imaginary parts.
5. Result: FSS ⇒ general solution (Theorem 3.2.4).

## What else they may ask

- Why an FSS gives all solutions — Theorem 3.2.4 ([[Lec13.pdf#page=4|L13, sl. 4]]).
- The four cases of roots ([[Lec13.pdf#page=15|L13, sl. 15]]).

## Typical mistakes

- Lemma 3.3.3 (independence of quasi-monomials) is not proved on the slides — one can only refer to the idea ([[Lec13.pdf#page=11|L13, sl. 11]]).
- For a complex pair one takes the real and imaginary parts of $e^{(\alpha+i\beta)t}$ ([[Lec13.pdf#page=17|L13, sl. 17]]).

## Related questions

- [[Q46 Characteristic polynomial and its roots]] — The characteristic polynomial and its roots.
- [[Q47 Quasi-monomials and their linear independence]] — Quasi-monomials and their linear independence.
- [[Q48 Real fundamental system]] — Passing to a real FSS.
- [[Q61 Justification of Euler's method for linear systems]] — Justification of Euler's method for linear systems.

## Flashcards

#flashcards/ode

What does a pair of roots $\alpha\pm\beta i$ of multiplicity $m$ give in Euler's method?::$2m$ functions $t^ke^{\alpha t}\cos\beta t$, $t^ke^{\alpha t}\sin\beta t$, $k=0,\dots,m-1$ ([[Lec13.pdf#page=16|L13, sl. 16]])

## Sources

- [[Lec13.pdf#page=3|L13, sl. 3]] · [[Lec13-en#^s3|transcript Lec13, slide 3]]
- [[Lec13.pdf#page=4|L13, sl. 4]] · [[Lec13-en#^s4|transcript Lec13, slide 4]]
- [[Lec13.pdf#page=8|L13, sl. 8]] · [[Lec13-en#^s8|transcript Lec13, slide 8]]
- [[Lec13.pdf#page=11|L13, sl. 11]] · [[Lec13-en#^s11|transcript Lec13, slide 11]]
- [[Lec13.pdf#page=12|L13, sl. 12]] · [[Lec13-en#^s12|transcript Lec13, slide 12]]
- [[Lec13.pdf#page=15|L13, sl. 15]] · [[Lec13-en#^s15|transcript Lec13, slide 15]]
- [[Lec13.pdf#page=16|L13, sl. 16]] · [[Lec13-en#^s16|transcript Lec13, slide 16]]
- [[Lec13.pdf#page=17|L13, sl. 17]] · [[Lec13-en#^s17|transcript Lec13, slide 17]]

Notes: [[Homogeneous linear equation with constant coefficients]], [[Characteristic polynomial]], [[Lemma on a multiple root of the characteristic polynomial]], [[Lemma on linear independence of quasi-monomials]], [[Real fundamental system of solutions]], [[Euler's method]]
