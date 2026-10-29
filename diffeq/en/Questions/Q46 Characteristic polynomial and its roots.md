---
type: exam-question
id: Q46
number: 46
original: "Характеристический многочлен и его корни."
topic: "[[Characteristic polynomial]]"
tags: [exam, ode/constant-coefficients]
sources: ["[[Lec13.pdf#page=3]]", "[[Lec13-en#^s3]]", "[[Lec13.pdf#page=8]]", "[[Lec13-en#^s8]]", "[[Lec13.pdf#page=9]]", "[[Lec13-en#^s9]]", "[[Lec13.pdf#page=10]]", "[[Lec13-en#^s10]]", "[[Lec13.pdf#page=12]]", "[[Lec13-en#^s12]]", "[[Lec13.pdf#page=15]]", "[[Lec13-en#^s15]]", "[[Lec13.pdf#page=16]]", "[[Lec13-en#^s16]]"]
prereqs: ["[[Homogeneous linear equation with constant coefficients]]", "[[Characteristic polynomial]]", "[[Lemma on a multiple root of the characteristic polynomial]]"]
status: draft
confidence: medium
time_to_answer: "6 min"
---
# Q46. The characteristic polynomial and its roots.

> [!abstract] Answer in 30 seconds
> For $L(x)=x^{(n)}+a_1x^{(n-1)}+\dots+a_nx$ (constant coefficients) $L(e^{\lambda t})=e^{\lambda t}p_n(\lambda)$, where $p_n(\lambda)=\lambda^n+a_1\lambda^{n-1}+\dots+a_n$ is the characteristic polynomial; Lemma 3.3.1: $e^{\lambda t}$ is a solution $\Leftrightarrow$ $p_n(\lambda)=0$; Lemma 3.3.2: a root $\lambda_0$ of multiplicity $m>1$ gives the solutions $e^{\lambda_0t},te^{\lambda_0t},\dots,t^{m-1}e^{\lambda_0t}$ ([[Lec13.pdf#page=8|L13, sl. 8]]). Roots can be simple or multiple, real or complex — four cases ([[Lec13.pdf#page=15|L13, sl. 15]]).

## Detailed answer

### Definitions

![[Homogeneous linear equation with constant coefficients#^def]]

![[Characteristic polynomial#^def]]

### Theorem

![[Characteristic polynomial#^thm]]

![[Lemma on a multiple root of the characteristic polynomial#^thm]]

### Proof

![[Lemma on a multiple root of the characteristic polynomial#^proof]]

### Example

![[Characteristic polynomial#^cases]]

> [!gap] Proof of Lemma 3.3.1
> Above the lemma only the identity $L(e^{\lambda t})=e^{\lambda t}p_n(\lambda)$ is written out ([[Lec13.pdf#page=8|L13, sl. 8]]).

## Answer outline (what to say, in order)

1. An equation with constant coefficients, $L(e^{\lambda t})$.
2. Definition 3.3.1 and Lemma 3.3.1.
3. Lemma 3.3.2: differentiation with respect to $\lambda$, the Leibniz formula.
4. A multiple root: $p_n=p_n'=\dots=p_n^{(m-1)}=0$ in $\lambda_0$.
5. The four cases of roots.

## What else they may ask

- Complex roots: the statements of Lemmas 3.3.1–3.3.3 remain valid ([[Lec13.pdf#page=12|L13, sl. 12]]).
- Euler's method by the roots — Q49 ([[Lec13.pdf#page=16|L13, sl. 16]]).

## Typical mistakes

- In Lemma 3.3.2 the functions should contain $\lambda_0$ ⟦A-L13P08⟧ ([[Lec13.pdf#page=8|L13, sl. 8]]).
- That the coefficients are constant is stated only in the lecture goal ⟦A-L13P08⟧ ([[Lec13.pdf#page=3|L13, sl. 3]]).

## Related questions

- [[Q47 Quasi-monomials and their linear independence]] — Quasi-monomials and their linear independence.
- [[Q48 Real fundamental system]] — Passing to a real FSS.
- [[Q49 Justification of Euler's method]] — Justification of Euler's method.

## Flashcards

#flashcards/ode

The characteristic polynomial of an HLDE-$n$ with constant coefficients?::$p_n(\lambda)=\lambda^n+a_1\lambda^{n-1}+\dots+a_n$; $L(e^{\lambda t})=e^{\lambda t}p_n(\lambda)$ ([[Lec13.pdf#page=8|L13, sl. 8]])
Which solutions does a root $\lambda_0$ of multiplicity $m$ give?::$e^{\lambda_0t},te^{\lambda_0t},\dots,t^{m-1}e^{\lambda_0t}$ (Lemma 3.3.2) ([[Lec13.pdf#page=8|L13, sl. 8]])

## Sources

- [[Lec13.pdf#page=3|L13, sl. 3]] · [[Lec13-en#^s3|transcript Lec13, slide 3]]
- [[Lec13.pdf#page=8|L13, sl. 8]] · [[Lec13-en#^s8|transcript Lec13, slide 8]]
- [[Lec13.pdf#page=9|L13, sl. 9]] · [[Lec13-en#^s9|transcript Lec13, slide 9]]
- [[Lec13.pdf#page=10|L13, sl. 10]] · [[Lec13-en#^s10|transcript Lec13, slide 10]]
- [[Lec13.pdf#page=12|L13, sl. 12]] · [[Lec13-en#^s12|transcript Lec13, slide 12]]
- [[Lec13.pdf#page=15|L13, sl. 15]] · [[Lec13-en#^s15|transcript Lec13, slide 15]]
- [[Lec13.pdf#page=16|L13, sl. 16]] · [[Lec13-en#^s16|transcript Lec13, slide 16]]

Notes: [[Homogeneous linear equation with constant coefficients]], [[Characteristic polynomial]], [[Lemma on a multiple root of the characteristic polynomial]]
