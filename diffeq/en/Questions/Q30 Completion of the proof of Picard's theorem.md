---
type: exam-question
id: Q30
number: 30
original: "Завершение доказательства теоремы Пикара."
topic: "[[Lemma on the limit of Picard iterates]]"
tags: [exam, ode/picard]
sources: ["[[Lec08.pdf#page=5]]", "[[Lec08-en#^s5]]", "[[Lec08.pdf#page=6]]", "[[Lec08-en#^s6]]", "[[Lec08.pdf#page=8]]", "[[Lec08-en#^s8]]", "[[Lec08.pdf#page=11]]", "[[Lec08-en#^s11]]", "[[Lec09.pdf#page=5]]", "[[Lec09-en#^s5]]", "[[Lec09.pdf#page=8]]", "[[Lec09-en#^s8]]", "[[Lec09.pdf#page=9]]", "[[Lec09-en#^s9]]", "[[Lec09.pdf#page=10]]", "[[Lec09-en#^s10]]"]
prereqs: ["[[Lemma on the limit of Picard iterates]]", "[[Picard's theorem]]"]
status: draft
confidence: medium
time_to_answer: "5 min"
---
# Q30. Completion of the proof of Picard's theorem.

> [!abstract] Answer in 30 seconds
> Lemma 2.4.5: the limit $\varphi$ of the Picard approximations is a solution of the integral equation ([[Lec09.pdf#page=8|L9, sl. 8]]). $\varphi$ is continuous as a uniform limit, $(t,\varphi(t))\in R$ by the closedness of $R$; we pass to the limit in $\varphi_{m+1}=x_0+\int_{t_0}^tf(s,\varphi_m(s))ds$ ([[Lec09.pdf#page=9|L9, sl. 9]]): $|\int f(s,\varphi_m)ds-\int f(s,\varphi)ds|\le Lh\max|\varphi_m-\varphi|\to0$ — “And Picard's theorem is proved!” ([[Lec09.pdf#page=10|L9, sl. 10]]).

## Detailed answer

### Theorem

![[Lemma on the limit of Picard iterates#^thm]]

### Proof

![[Lemma on the limit of Picard iterates#^proof]]

![[Picard's theorem#^proof-end]]

> [!gap] The segment $[t_0-h,t_0]$
> The solution is constructed on $[t_0,t_0+h]$ ([[Lec08.pdf#page=6|L8, sl. 6]]).

## Answer outline (what to say, in order)

1. The statement of Lemma 2.4.5.
2. 1) Continuity of the limit.
3. 2) $(t,\varphi(t))\in R$.
4. 3) Passing to the limit under the integral via the Lipschitz condition on a compact set.
5. Conclusion: a solution of the integral equation ⇒ a solution of the Cauchy problem (Lemma 2.4.1).

## What else they may ask

- Why a solution of the integral equation is a solution of the Cauchy problem: Lemma 2.4.1 ([[Lec08.pdf#page=5|L8, sl. 5]]).

## Typical mistakes

- Estimating the difference of the integrals needs Lipschitz continuity on the compact set $R$, not just the continuity of $f$ ([[Lec09.pdf#page=10|L9, sl. 10]]).

## Related questions

- [[Q29 Lemma on uniform convergence of Picard iterates]] — The lemma on the uniform convergence of Picard approximations.
- [[Q26 Picard's theorem and the beginning of its proof]] — Picard's theorem and the beginning of its proof.
- [[Q33 Uniqueness theorem]] — Uniqueness theorem.

## Flashcards

#flashcards/ode

How is the difference of the integrals estimated in Lemma 2.4.5?::$\le L\max_{[t_0,t_0+h]}|\varphi_m-\varphi|\cdot(t-t_0)\le Lh\max|\varphi_m-\varphi|\to0$ ([[Lec09.pdf#page=10|L9, sl. 10]])

## Sources

- [[Lec08.pdf#page=5|L8, sl. 5]] · [[Lec08-en#^s5|transcript Lec08, slide 5]]
- [[Lec08.pdf#page=6|L8, sl. 6]] · [[Lec08-en#^s6|transcript Lec08, slide 6]]
- [[Lec08.pdf#page=8|L8, sl. 8]] · [[Lec08-en#^s8|transcript Lec08, slide 8]]
- [[Lec08.pdf#page=11|L8, sl. 11]] · [[Lec08-en#^s11|transcript Lec08, slide 11]]
- [[Lec09.pdf#page=5|L9, sl. 5]] · [[Lec09-en#^s5|transcript Lec09, slide 5]]
- [[Lec09.pdf#page=8|L9, sl. 8]] · [[Lec09-en#^s8|transcript Lec09, slide 8]]
- [[Lec09.pdf#page=9|L9, sl. 9]] · [[Lec09-en#^s9|transcript Lec09, slide 9]]
- [[Lec09.pdf#page=10|L9, sl. 10]] · [[Lec09-en#^s10|transcript Lec09, slide 10]]

Notes: [[Lemma on the limit of Picard iterates]], [[Picard's theorem]]
