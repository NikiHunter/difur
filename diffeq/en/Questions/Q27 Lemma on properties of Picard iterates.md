---
type: exam-question
id: Q27
number: 27
original: "Лемма о свойствах пикаровских приближений."
topic: "[[Lemma on properties of Picard iterates]]"
tags: [exam, ode/picard]
sources: ["[[Lec08.pdf#page=7]]", "[[Lec08-en#^s7]]", "[[Lec08.pdf#page=8]]", "[[Lec08-en#^s8]]", "[[Lec08.pdf#page=9]]", "[[Lec08-en#^s9]]", "[[Lec08.pdf#page=10]]", "[[Lec08-en#^s10]]", "[[Lec08.pdf#page=12]]", "[[Lec08-en#^s12]]"]
prereqs: ["[[Picard iterates]]", "[[Lemma on properties of Picard iterates]]"]
status: draft
confidence: high
time_to_answer: "5 min"
---
# Q27. The lemma on the properties of Picard approximations.

> [!abstract] Answer in 30 seconds
> Lemma 2.4.2: all Picard approximations $\varphi_m$ are defined and continuous on $[t_0,t_0+h]$, and $(t,\varphi_m(t))\in R$ ([[Lec08.pdf#page=8|L8, sl. 8]]). Induction on $m$: $\varphi_0\equiv x_0$; if $(s,\varphi_m(s))\in R$, then $f(s,\varphi_m(s))$ is defined and continuous, the integral is continuous ([[Lec08.pdf#page=9|L8, sl. 9]]), and $|\varphi_{m+1}(t)-x_0|\le M|t-t_0|\le Mh\le b$ ([[Lec08.pdf#page=10|L8, sl. 10]]).

## Detailed answer

### Definitions

![[Picard iterates#^def]]

### Theorem

![[Lemma on properties of Picard iterates#^thm]]

### Proof

![[Lemma on properties of Picard iterates#^proof]]

## Answer outline (what to say, in order)

1. The statement of Lemma 2.4.2.
2. Base: $\varphi_0\equiv x_0$.
3. Step: $\varphi_{m+1}$ is defined and continuous.
4. Step: $(t,\varphi_{m+1}(t))\in R$ — the estimate $|\varphi_{m+1}-x_0|\le Mh\le b$.

## What else they may ask

- Why the lemma: without $(t,\varphi_m(t))\in R$ one cannot apply $|f|\le M$ and the Lipschitz condition on a compact set ([[Lec08.pdf#page=12|L8, sl. 12]]).

## Typical mistakes

- The key inequality $Mh\le b$ — by the choice of $h=\min\{a,\frac bM\}$ ([[Lec08.pdf#page=10|L8, sl. 10]]).
- Both conditions are checked: $|t-t_0|\le h\le a$ and $|x-x_0|\le b$ ([[Lec08.pdf#page=10|L8, sl. 10]]).

## Related questions

- [[Q26 Picard's theorem and the beginning of its proof]] — Picard's theorem and the beginning of its proof.
- [[Q28 Lemma on the estimate of Picard iterates]] — The lemma on the estimate of Picard approximations.

## Flashcards

#flashcards/ode

Lemma 2.4.2 on Picard approximations?::All $\varphi_m$ are defined and continuous on $[t_0,t_0+h]$, and $(t,\varphi_m(t))\in R$ ([[Lec08.pdf#page=8|L8, sl. 8]])

## Sources

- [[Lec08.pdf#page=7|L8, sl. 7]] · [[Lec08-en#^s7|transcript Lec08, slide 7]]
- [[Lec08.pdf#page=8|L8, sl. 8]] · [[Lec08-en#^s8|transcript Lec08, slide 8]]
- [[Lec08.pdf#page=9|L8, sl. 9]] · [[Lec08-en#^s9|transcript Lec08, slide 9]]
- [[Lec08.pdf#page=10|L8, sl. 10]] · [[Lec08-en#^s10|transcript Lec08, slide 10]]
- [[Lec08.pdf#page=12|L8, sl. 12]] · [[Lec08-en#^s12|transcript Lec08, slide 12]]

Notes: [[Picard iterates]], [[Lemma on properties of Picard iterates]]
