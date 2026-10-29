---
type: exam-question
id: Q29
number: 29
original: "Лемма о равномерной сходимости пикаровских приближений."
topic: "[[Lemma on uniform convergence of Picard iterates]]"
tags: [exam, ode/picard]
sources: ["[[Lec09.pdf#page=5]]", "[[Lec09-en#^s5]]", "[[Lec09.pdf#page=6]]", "[[Lec09-en#^s6]]", "[[Lec09.pdf#page=7]]", "[[Lec09-en#^s7]]", "[[Lec09.pdf#page=8]]", "[[Lec09-en#^s8]]"]
prereqs: ["[[Lemma on uniform convergence of Picard iterates]]"]
status: draft
confidence: high
time_to_answer: "5 min"
---
# Q29. The lemma on the uniform convergence of Picard approximations.

> [!abstract] Answer in 30 seconds
> Lemma 2.4.4: $\varphi_m\rightrightarrows\varphi$ on $[t_0,t_0+h]$ ([[Lec09.pdf#page=5|L9, sl. 5]]). The partial sums of the series $\varphi_0+\sum(\varphi_m-\varphi_{m-1})$ equal $\varphi_k$; by Lemma 2.4.3 the terms of the series are majorized by the numbers $a_m=\frac ML\frac{(Lh)^m}{m!}$ ([[Lec09.pdf#page=6|L9, sl. 6]]), and $\sum a_m\le\frac MLe^{Lh}$ converges — by the Weierstrass test the series, and with it the sequence, converge uniformly ([[Lec09.pdf#page=7|L9, sl. 7]]).

## Detailed answer

### Theorem

![[Lemma on uniform convergence of Picard iterates#^thm]]

### Proof

![[Lemma on uniform convergence of Picard iterates#^proof]]

## Answer outline (what to say, in order)

1. The series $\varphi_0+\sum(\varphi_m-\varphi_{m-1})$ and its partial sums.
2. The Weierstrass test.
3. The majorant $a_m$ from Lemma 2.4.3 and the convergence of $\sum a_m$.
4. Conclusion: uniform convergence of $\varphi_m$.

## What else they may ask

- The Weierstrass test — a refresher on the board ([[Lec09.pdf#page=6|L9, sl. 6]]).
- What comes next: Lemma 2.4.5, Q30 ([[Lec09.pdf#page=8|L9, sl. 8]]).

## Typical mistakes

- It is the Weierstrass test that gives uniformity: the majorant $a_m$ does not depend on $t$ ([[Lec09.pdf#page=6|L9, sl. 6]], [[Lec09.pdf#page=7|sl. 7]]).

## Related questions

- [[Q28 Lemma on the estimate of Picard iterates]] — The lemma on the estimate of Picard approximations.
- [[Q30 Completion of the proof of Picard's theorem]] — Completion of the proof of Picard's theorem.

## Flashcards

#flashcards/ode

The majorant of the series in Lemma 2.4.4?::$a_m=\frac ML\frac{(Lh)^m}{m!}$, $\sum a_m\le\frac MLe^{Lh}$ ([[Lec09.pdf#page=7|L9, sl. 7]])

## Sources

- [[Lec09.pdf#page=5|L9, sl. 5]] · [[Lec09-en#^s5|transcript Lec09, slide 5]]
- [[Lec09.pdf#page=6|L9, sl. 6]] · [[Lec09-en#^s6|transcript Lec09, slide 6]]
- [[Lec09.pdf#page=7|L9, sl. 7]] · [[Lec09-en#^s7|transcript Lec09, slide 7]]
- [[Lec09.pdf#page=8|L9, sl. 8]] · [[Lec09-en#^s8|transcript Lec09, slide 8]]

Notes: [[Lemma on uniform convergence of Picard iterates]]
