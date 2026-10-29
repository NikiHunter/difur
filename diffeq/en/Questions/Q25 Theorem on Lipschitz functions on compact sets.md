---
type: exam-question
id: Q25
number: 25
original: "Теорема о липшицевых функциях на компактах."
topic: "[[Theorem on Lipschitz functions on compact sets]]"
tags: [exam, ode/lipschitz]
sources: ["[[Lec07.pdf#page=4]]", "[[Lec07-en#^s4]]", "[[Lec07.pdf#page=5]]", "[[Lec07-en#^s5]]", "[[Lec07.pdf#page=11]]", "[[Lec07-en#^s11]]", "[[Lec07.pdf#page=12]]", "[[Lec07-en#^s12]]", "[[Lec07.pdf#page=13]]", "[[Lec07-en#^s13]]", "[[Lec07.pdf#page=14]]", "[[Lec07-en#^s14]]", "[[Lec07.pdf#page=15]]", "[[Lec07-en#^s15]]", "[[Lec08.pdf#page=12]]", "[[Lec08-en#^s12]]"]
prereqs: ["[[Lipschitz condition]]", "[[Local Lipschitz condition]]", "[[Theorem on Lipschitz functions on compact sets]]"]
status: draft
confidence: high
time_to_answer: "8 min"
---
# Q25. The theorem on Lipschitz functions on compact sets.

> [!abstract] Answer in 30 seconds
> Theorem 2.3.2: if $f\in C(G)$ and $f\in\mathrm{Lip}_{x,loc}(G)$, then $f\in\mathrm{Lip}_x(K)$ on every compact set $K\subset G$ ([[Lec07.pdf#page=11|L7, sl. 11]]). By contradiction: there are pairs $(t_m,\bar x_m)$, $(t_m,\bar{\bar x}_m)$ with $|f(t_m,\bar x_m)-f(t_m,\bar{\bar x}_m)|>L_m|\bar x_m-\bar{\bar x}_m|$, $L_m\to\infty$; we pick convergent subsequences; for $\bar x_0=\bar{\bar x}_0$ we get a contradiction with local Lipschitz continuity, for $\bar x_0\neq\bar{\bar x}_0$ with the boundedness of the continuous $\mathcal F=\frac{|f(t,x)-f(t,y)|}{|x-y|}$ ([[Lec07.pdf#page=12|L7, sl. 12]], [[Lec07.pdf#page=14|sl. 14]], [[Lec07.pdf#page=15|sl. 15]]).

## Detailed answer

### Definitions

![[Lipschitz condition#^def]]

![[Local Lipschitz condition#^def]]

### Theorem

![[Theorem on Lipschitz functions on compact sets#^thm]]

### Proof

![[Theorem on Lipschitz functions on compact sets#^proof]]

## Answer outline (what to say, in order)

1. The statement of Theorem 2.3.2.
2. The negation: sequences of pairs and $L_m\to\infty$ $(*)$.
3. Choosing convergent subsequences (common indices).
4. Case 1: the limits coincide — a contradiction with $(**)$.
5. Case 2: the limits differ — $\mathcal F$ is bounded in a neighbourhood, a contradiction with $(*)$.

## What else they may ask

- Application: estimates of Picard approximations on the compact set $R$ ([[Lec08.pdf#page=12|L8, sl. 12]]).

## Typical mistakes

- The continuity of $f$ is needed: case 2 relies on the continuity of $\mathcal F$ ([[Lec07.pdf#page=14|L7, sl. 14]]).
- The subsequence of the second sequence is chosen among the already selected indices $m_k$ ([[Lec07.pdf#page=13|L7, sl. 13]]).

## Related questions

- [[Q23 Lipschitz condition and local Lipschitz condition]] — The Lipschitz condition. The local Lipschitz condition.
- [[Q24 Criterion of local Lipschitz continuity]] — The criterion of local Lipschitz continuity for functions.
- [[Q28 Lemma on the estimate of Picard iterates]] — The lemma on the estimate of Picard approximations.

## Flashcards

#flashcards/ode

Theorem 2.3.2 on Lipschitz functions on compact sets?::$f\in C(G)$, $f\in\mathrm{Lip}_{x,loc}(G)$ ⇒ $f\in\mathrm{Lip}_x(K)$ on every compact set $K\subset G$ ([[Lec07.pdf#page=11|L7, sl. 11]])

## Sources

- [[Lec07.pdf#page=4|L7, sl. 4]] · [[Lec07-en#^s4|transcript Lec07, slide 4]]
- [[Lec07.pdf#page=5|L7, sl. 5]] · [[Lec07-en#^s5|transcript Lec07, slide 5]]
- [[Lec07.pdf#page=11|L7, sl. 11]] · [[Lec07-en#^s11|transcript Lec07, slide 11]]
- [[Lec07.pdf#page=12|L7, sl. 12]] · [[Lec07-en#^s12|transcript Lec07, slide 12]]
- [[Lec07.pdf#page=13|L7, sl. 13]] · [[Lec07-en#^s13|transcript Lec07, slide 13]]
- [[Lec07.pdf#page=14|L7, sl. 14]] · [[Lec07-en#^s14|transcript Lec07, slide 14]]
- [[Lec07.pdf#page=15|L7, sl. 15]] · [[Lec07-en#^s15|transcript Lec07, slide 15]]
- [[Lec08.pdf#page=12|L8, sl. 12]] · [[Lec08-en#^s12|transcript Lec08, slide 12]]

Notes: [[Lipschitz condition]], [[Local Lipschitz condition]], [[Theorem on Lipschitz functions on compact sets]]
