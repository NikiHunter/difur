---
type: exam-question
id: Q28
number: 28
original: "Лемма об оценке пикаровских приближений."
topic: "[[Lemma on the estimate of Picard iterates]]"
tags: [exam, ode/picard]
sources: ["[[Lec07.pdf#page=11]]", "[[Lec07-en#^s11]]", "[[Lec08.pdf#page=11]]", "[[Lec08-en#^s11]]", "[[Lec08.pdf#page=12]]", "[[Lec08-en#^s12]]", "[[Lec08.pdf#page=13]]", "[[Lec08-en#^s13]]", "[[Lec09.pdf#page=6]]", "[[Lec09-en#^s6]]"]
prereqs: ["[[Lemma on the estimate of Picard iterates]]"]
status: draft
confidence: high
time_to_answer: "6 min"
---
# Q28. The lemma on the estimate of Picard approximations.

> [!abstract] Answer in 30 seconds
> Lemma 2.4.3: $|\varphi_{m+1}(t)-\varphi_m(t)|\le\frac ML\frac{[L(t-t_0)]^{m+1}}{(m+1)!}$ on $[t_0,t_0+h]$ ([[Lec08.pdf#page=11|L8, sl. 11]]). Base: $|\varphi_1-\varphi_0|\le M(t-t_0)$; step: by Theorem 2.3.2, $f$ is Lipschitz on the compact set $R$ with constant $L$, so $|\varphi_{m+1}-\varphi_m|\le\int_{t_0}^tL|\varphi_m-\varphi_{m-1}|ds$, and substituting the induction hypothesis gives the factorial estimate ([[Lec08.pdf#page=12|L8, sl. 12]], [[Lec08.pdf#page=13|sl. 13]]).

## Detailed answer

### Theorem

![[Lemma on the estimate of Picard iterates#^thm]]

### Proof

![[Lemma on the estimate of Picard iterates#^proof]]

## Answer outline (what to say, in order)

1. The statement of Lemma 2.4.3.
2. Base $m=0$: $M(t-t_0)=\frac{M}{L}\frac{L(t-t_0)}{1!}$.
3. Step: the difference of the integrals and Lipschitz continuity on the compact set $R$.
4. The integral of $(s-t_0)^m$ — the factorial estimate.

## What else they may ask

- How it is used — a majorant of the series in Lemma 2.4.4 ([[Lec09.pdf#page=6|L9, sl. 6]]).
- Lipschitz continuity on a compact set — Theorem 2.3.2 ([[Lec07.pdf#page=11|L7, sl. 11]]).

## Typical mistakes

- $L$ is the Lipschitz constant on the compact set $R$ (Theorem 2.3.2), not the constant from the local condition ([[Lec08.pdf#page=12|L8, sl. 12]]).
- The step uses the hypothesis for $m-1$: $|\varphi_m-\varphi_{m-1}|\le\frac ML\frac{[L(s-t_0)]^m}{m!}$ ([[Lec08.pdf#page=13|L8, sl. 13]]).

## Related questions

- [[Q27 Lemma on properties of Picard iterates]] — The lemma on the properties of Picard approximations.
- [[Q29 Lemma on uniform convergence of Picard iterates]] — The lemma on the uniform convergence of Picard approximations.
- [[Q25 Theorem on Lipschitz functions on compact sets]] — The theorem on Lipschitz functions on compact sets.

## Flashcards

#flashcards/ode

The factorial estimate of Picard approximations?::$|\varphi_{m+1}-\varphi_m|\le\frac ML\frac{[L(t-t_0)]^{m+1}}{(m+1)!}$ ([[Lec08.pdf#page=11|L8, sl. 11]])

## Sources

- [[Lec07.pdf#page=11|L7, sl. 11]] · [[Lec07-en#^s11|transcript Lec07, slide 11]]
- [[Lec08.pdf#page=11|L8, sl. 11]] · [[Lec08-en#^s11|transcript Lec08, slide 11]]
- [[Lec08.pdf#page=12|L8, sl. 12]] · [[Lec08-en#^s12|transcript Lec08, slide 12]]
- [[Lec08.pdf#page=13|L8, sl. 13]] · [[Lec08-en#^s13|transcript Lec08, slide 13]]
- [[Lec09.pdf#page=6|L9, sl. 6]] · [[Lec09-en#^s6|transcript Lec09, slide 6]]

Notes: [[Lemma on the estimate of Picard iterates]]
