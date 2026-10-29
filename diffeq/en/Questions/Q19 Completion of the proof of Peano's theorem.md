---
type: exam-question
id: Q19
number: 19
original: "Завершение доказательства теоремы Пеано."
topic: "[[Peano's theorem]]"
tags: [exam, ode/peano]
sources: ["[[Lec04.pdf#page=7]]", "[[Lec04-en#^s7]]", "[[Lec04.pdf#page=9]]", "[[Lec04-en#^s9]]", "[[Lec05.pdf#page=4]]", "[[Lec05-en#^s4]]", "[[Lec05.pdf#page=6]]", "[[Lec05-en#^s6]]", "[[Lec05.pdf#page=8]]", "[[Lec05-en#^s8]]", "[[Lec05.pdf#page=11]]", "[[Lec05-en#^s11]]", "[[Lec05.pdf#page=15]]", "[[Lec05-en#^s15]]", "[[Lec05.pdf#page=17]]", "[[Lec05-en#^s17]]", "[[Lec05.pdf#page=18]]", "[[Lec05-en#^s18]]"]
prereqs: ["[[Peano's theorem]]"]
status: draft
confidence: medium
time_to_answer: "8 min"
---
# Q19. Completion of the proof of Peano's theorem.

> [!abstract] Answer in 30 seconds
> The polygons $g_n$ with $|g_n'-f|<\frac1n$ are uniformly bounded and equicontinuous, so by the Arzelà–Ascoli lemma $g_{n_p}\rightrightarrows\varphi$ on $[t_0,t_0+h]$ ([[Lec05.pdf#page=15|L5, sl. 15]]). The limit is continuous and $(t,\varphi(t))\in R\subset G$ ([[Lec05.pdf#page=17|L5, sl. 17]]); the quantity $|\varphi(t)-x_0-\int_{t_0}^tf(s,\varphi(s))ds|$ is estimated by a sum of three terms, each tending to 0, so $\varphi$ solves the integral equation ([[Lec05.pdf#page=18|L5, sl. 18]]).

## Detailed answer

### Theorem

![[Peano's theorem#^thm2]]

### Proof

![[Peano's theorem#^proof-middle]]

![[Peano's theorem#^proof-end]]

> [!gap] Justifying the three limits
> On the board the fact that each of the three terms tends to zero is only indicated by arrows “→0” ([[Lec05.pdf#page=18|L5, sl. 18]]).

> [!gap] The segment $[t_0-h,t_0]$
> Existence is proved on $[t_0,t_0+h]$; the other half and the passage to an interval containing $t_0$ are not treated ([[Lec05.pdf#page=6|L5, sl. 6]]).

## Answer outline (what to say, in order)

1. Polygons $g_n$, Lemma 1.4.5, the Arzelà–Ascoli lemma ⇒ $g_n\rightrightarrows\varphi$.
2. 1) $\varphi$ is continuous.
3. 2) $(t,\varphi(t))\in R\subset G$ — closedness of $R$.
4. 3) An estimate via $\pm g_n(t)$ and $\pm\int f(s,g_n(s))ds$ — three terms.
5. Conclusion: $\varphi$ is a solution of the integral equation ⇒ a solution of the Cauchy problem (Lemma 1.4.1).

## What else they may ask

- Why the middle term is small: $|g_n'-f|<\frac1n$ by Lemma 1.4.3 ([[Lec05.pdf#page=11|L5, sl. 11]]).
- Why it is enough to solve the integral equation — Lemma 1.4.1 ([[Lec04.pdf#page=9|L4, sl. 9]]).

## Typical mistakes

- “Uniform continuity implies pointwise” is a slip; it is about convergence ⟦T-L05P17⟧ ([[Lec05.pdf#page=17|L5, sl. 17]]).
- In the middle term the integrand has $g_n'(s)$, not $g_n'(t)$ ⟦T-L05P18⟧ ([[Lec05.pdf#page=18|L5, sl. 18]]).

## Related questions

- [[Q14 Beginning of the proof of Peano's theorem]] — Beginning of the proof of Peano's theorem.
- [[Q17 Uniform boundedness, equicontinuity, Arzelà–Ascoli lemma]] — Uniform boundedness and equicontinuity. The Arzelà–Ascoli lemma.
- [[Q18 Uniform boundedness and equicontinuity of Euler polygons]] — Uniform boundedness and equicontinuity of Euler polygons.
- [[Q13 Peano's theorem and the lemma on the equivalent integral equation]] — Peano's theorem. The lemma on the equivalent integral equation.

## Flashcards

#flashcards/ode

Into which three terms is the estimate at the end of the proof of Peano's theorem split?::$|\varphi-g_n|+|\int(g_n'(s)-f(s,g_n(s)))ds|+|\int[f(s,g_n(s))-f(s,\varphi(s))]ds|$, all $\to0$ ([[Lec05.pdf#page=18|L5, sl. 18]])

## Sources

- [[Lec04.pdf#page=7|L4, sl. 7]] · [[Lec04-en#^s7|transcript Lec04, slide 7]]
- [[Lec04.pdf#page=9|L4, sl. 9]] · [[Lec04-en#^s9|transcript Lec04, slide 9]]
- [[Lec05.pdf#page=4|L5, sl. 4]] · [[Lec05-en#^s4|transcript Lec05, slide 4]]
- [[Lec05.pdf#page=6|L5, sl. 6]] · [[Lec05-en#^s6|transcript Lec05, slide 6]]
- [[Lec05.pdf#page=8|L5, sl. 8]] · [[Lec05-en#^s8|transcript Lec05, slide 8]]
- [[Lec05.pdf#page=11|L5, sl. 11]] · [[Lec05-en#^s11|transcript Lec05, slide 11]]
- [[Lec05.pdf#page=15|L5, sl. 15]] · [[Lec05-en#^s15|transcript Lec05, slide 15]]
- [[Lec05.pdf#page=17|L5, sl. 17]] · [[Lec05-en#^s17|transcript Lec05, slide 17]]
- [[Lec05.pdf#page=18|L5, sl. 18]] · [[Lec05-en#^s18|transcript Lec05, slide 18]]

Notes: [[Peano's theorem]]
