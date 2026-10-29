---
type: exam-question
id: Q32
number: 32
original: "Лемма Гронуолла."
topic: "[[Gronwall's lemma]]"
tags: [exam, ode/uniqueness]
sources: ["[[Lec09.pdf#page=12]]", "[[Lec09-en#^s12]]", "[[Lec09.pdf#page=13]]", "[[Lec09-en#^s13]]", "[[Lec09.pdf#page=14]]", "[[Lec09-en#^s14]]", "[[Lec10.pdf#page=7]]", "[[Lec10-en#^s7]]"]
prereqs: ["[[Gronwall's lemma]]"]
status: draft
confidence: high
time_to_answer: "6 min"
---
# Q32. Gronwall's lemma.

> [!abstract] Answer in 30 seconds
> Lemma 2.5.1: if $u$ is continuous on $(a,b)$ and $0\le u(t)\le\lambda+\mu|\int_{t_0}^tu(s)ds|$ with $\lambda,\mu\ge0$, then $u(t)\le\lambda e^{\mu|t-t_0|}$ ([[Lec09.pdf#page=12|L9, sl. 12]]). For $t\ge t_0$: $\mathcal F(t)=\lambda+\mu\int_{t_0}^tu$, $\mathcal F'=\mu u\le\mu\mathcal F$, so $e^{-\mu(t-t_0)}\mathcal F(t)$ is non-increasing ([[Lec09.pdf#page=13|L9, sl. 13]]), whence $u\le\mathcal F\le\lambda e^{\mu(t-t_0)}$; corollary: for $\lambda=0$ $u\equiv0$ ([[Lec09.pdf#page=14|L9, sl. 14]]).

## Detailed answer

### Theorem

![[Gronwall's lemma#^thm]]

![[Gronwall's lemma#^cor]]

### Proof

![[Gronwall's lemma#^proof]]

> [!gap] The case $t\le t_0$
> On the board: “The case $t\le t_0$ is treated similarly” ([[Lec09.pdf#page=14|L9, sl. 14]]).

## Answer outline (what to say, in order)

1. The statement of Lemma 2.5.1.
2. The case $t\ge t_0$: the function $\mathcal F$ and its derivative.
3. Multiplying by $e^{-\mu(t-t_0)}$: the derivative is non-positive.
4. Non-increase ⇒ $\mathcal F(t)\le\lambda e^{\mu(t-t_0)}$.
5. The corollary for $\lambda=0$.

## What else they may ask

- Application: the proof of uniqueness theorem 2.5.1 ([[Lec10.pdf#page=7|L10, sl. 7]]).

## Typical mistakes

- The key step is multiplying the inequality $\mathcal F'-\mu\mathcal F\le0$ by $e^{-\mu(t-t_0)}$ ([[Lec09.pdf#page=13|L9, sl. 13]]).
- The corollary holds for $\lambda=0$ ([[Lec09.pdf#page=14|L9, sl. 14]]).

## Related questions

- [[Q33 Uniqueness theorem]] — Uniqueness theorem.
- [[Q31 Uniqueness point and uniqueness domain]] — Uniqueness point and uniqueness domain.

## Flashcards

#flashcards/ode

Gronwall's lemma (2.5.1)?::$0\le u\le\lambda+\mu|\int_{t_0}^tu|$, $\lambda,\mu\ge0$ ⇒ $u(t)\le\lambda e^{\mu|t-t_0|}$ ([[Lec09.pdf#page=12|L9, sl. 12]])
The corollary of Gronwall's lemma?::$\lambda=0$, $0\le u\le\mu|\int_{t_0}^tu|$ ⇒ $u\equiv0$ ([[Lec09.pdf#page=14|L9, sl. 14]])

## Sources

- [[Lec09.pdf#page=12|L9, sl. 12]] · [[Lec09-en#^s12|transcript Lec09, slide 12]]
- [[Lec09.pdf#page=13|L9, sl. 13]] · [[Lec09-en#^s13|transcript Lec09, slide 13]]
- [[Lec09.pdf#page=14|L9, sl. 14]] · [[Lec09-en#^s14|transcript Lec09, slide 14]]
- [[Lec10.pdf#page=7|L10, sl. 7]] · [[Lec10-en#^s7|transcript Lec10, slide 7]]

Notes: [[Gronwall's lemma]]
