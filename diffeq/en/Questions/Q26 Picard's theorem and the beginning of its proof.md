---
type: exam-question
id: Q26
number: 26
original: "Теорема Пикара и начало ее доказательства."
topic: "[[Picard's theorem]]"
tags: [exam, ode/picard]
sources: ["[[Lec05.pdf#page=5]]", "[[Lec05-en#^s5]]", "[[Lec08.pdf#page=4]]", "[[Lec08-en#^s4]]", "[[Lec08.pdf#page=5]]", "[[Lec08-en#^s5]]", "[[Lec08.pdf#page=6]]", "[[Lec08-en#^s6]]", "[[Lec08.pdf#page=7]]", "[[Lec08-en#^s7]]", "[[Lec08.pdf#page=8]]", "[[Lec08-en#^s8]]", "[[Lec08.pdf#page=11]]", "[[Lec08-en#^s11]]", "[[Lec09.pdf#page=4]]", "[[Lec09-en#^s4]]", "[[Lec09.pdf#page=5]]", "[[Lec09-en#^s5]]", "[[Lec09.pdf#page=8]]", "[[Lec09-en#^s8]]", "[[Lec09.pdf#page=10]]", "[[Lec09-en#^s10]]"]
prereqs: ["[[Picard iterates]]", "[[Picard's theorem]]", "[[Lemma on equivalent integral equations for systems]]"]
status: draft
confidence: medium
time_to_answer: "6 min"
---
# Q26. Picard's theorem and the beginning of its proof.

> [!abstract] Answer in 30 seconds
> Picard's theorem 2.4.1: if $f\in C(G)$ and $f\in\mathrm{Lip}_{x,\mathrm{loc}}(G)$, then for every $(t_0,x_0)\in G$ the Cauchy problem for the normal system $\frac{dx}{dt}=f(t,x)$ has a solution ([[Lec08.pdf#page=4|L8, sl. 4]]). The problem is equivalent to an integral equation (Lemma 2.4.1) ([[Lec08.pdf#page=5|L8, sl. 5]]); we construct the compact set $R\subset G$, $M\ge\max_R|f|$, $h=\min\{a,\frac bM\}$ and work on $[t_0,t_0+h]$ ([[Lec08.pdf#page=6|L8, sl. 6]]); Picard approximations: $\varphi_0\equiv x_0$, $\varphi_{m+1}(t)=x_0+\int_{t_0}^tf(s,\varphi_m(s))ds$ ([[Lec08.pdf#page=7|L8, sl. 7]]).

## Detailed answer

### Definitions

![[Picard iterates#^def]]

### Theorem

![[Picard's theorem#^thm]]

![[Lemma on equivalent integral equations for systems#^thm]]

### Proof

![[Picard's theorem#^proof-start]]

![[Picard's theorem#^proof-end]]

> [!gap] Proof of Lemma 2.4.1
> For systems the lemma is given without a proof (for a scalar equation it is Lemma 1.4.1) ([[Lec08.pdf#page=5|L8, sl. 5]]).

> [!gap] The segment $[t_0-h,t_0]$
> “More precisely, we will work with $[t_0,t_0+h]$” — the second half of the interval is not treated ([[Lec08.pdf#page=6|L8, sl. 6]]).

## Answer outline (what to say, in order)

1. The statement of Picard's theorem.
2. Lemma 2.4.1: passing to the integral equation.
3. $R$, $M$, $h$ — as in Peano's theorem (“the Peano interval”).
4. The definition of Picard approximations.
5. Plan: Lemmas 2.4.2–2.4.5.

## What else they may ask

- Comparison with Peano: the same scheme with the integral equation, but Picard approximations instead of Euler polygons ([[Lec05.pdf#page=5|L5, sl. 5]], [[Lec08.pdf#page=7|L8, sl. 7]]).
- On the board $[t_0-h,t_0+h]$ is called “the Peano interval” ([[Lec08.pdf#page=6|L8, sl. 6]]).

## Typical mistakes

- The hypothesis of Picard's theorem is not only continuity but also local Lipschitz continuity ([[Lec08.pdf#page=4|L8, sl. 4]]).
- $R$ is a closed rectangle (non-strict inequalities); otherwise there is no compactness ([[Lec08.pdf#page=6|L8, sl. 6]]).

## Related questions

- [[Q27 Lemma on properties of Picard iterates]] — The lemma on the properties of Picard approximations.
- [[Q28 Lemma on the estimate of Picard iterates]] — The lemma on the estimate of Picard approximations.
- [[Q29 Lemma on uniform convergence of Picard iterates]] — The lemma on the uniform convergence of Picard approximations.
- [[Q30 Completion of the proof of Picard's theorem]] — Completion of the proof of Picard's theorem.
- [[Q13 Peano's theorem and the lemma on the equivalent integral equation]] — Peano's theorem. The lemma on the equivalent integral equation.

## Flashcards

#flashcards/ode

Picard's theorem (2.4.1)?::$f\in C(G)$, $f\in\mathrm{Lip}_{x,loc}(G)$ ⇒ $\forall(t_0,x_0)\in G$ the Cauchy problem for $x'=f(t,x)$ has a solution ([[Lec08.pdf#page=4|L8, sl. 4]])
Picard approximations?::$\varphi_0\equiv x_0$, $\varphi_{m+1}(t)=x_0+\int_{t_0}^tf(s,\varphi_m(s))ds$ on $[t_0,t_0+h]$ ([[Lec08.pdf#page=7|L8, sl. 7]])

## Sources

- [[Lec05.pdf#page=5|L5, sl. 5]] · [[Lec05-en#^s5|transcript Lec05, slide 5]]
- [[Lec08.pdf#page=4|L8, sl. 4]] · [[Lec08-en#^s4|transcript Lec08, slide 4]]
- [[Lec08.pdf#page=5|L8, sl. 5]] · [[Lec08-en#^s5|transcript Lec08, slide 5]]
- [[Lec08.pdf#page=6|L8, sl. 6]] · [[Lec08-en#^s6|transcript Lec08, slide 6]]
- [[Lec08.pdf#page=7|L8, sl. 7]] · [[Lec08-en#^s7|transcript Lec08, slide 7]]
- [[Lec08.pdf#page=8|L8, sl. 8]] · [[Lec08-en#^s8|transcript Lec08, slide 8]]
- [[Lec08.pdf#page=11|L8, sl. 11]] · [[Lec08-en#^s11|transcript Lec08, slide 11]]
- [[Lec09.pdf#page=4|L9, sl. 4]] · [[Lec09-en#^s4|transcript Lec09, slide 4]]
- [[Lec09.pdf#page=5|L9, sl. 5]] · [[Lec09-en#^s5|transcript Lec09, slide 5]]
- [[Lec09.pdf#page=8|L9, sl. 8]] · [[Lec09-en#^s8|transcript Lec09, slide 8]]
- [[Lec09.pdf#page=10|L9, sl. 10]] · [[Lec09-en#^s10|transcript Lec09, slide 10]]

Notes: [[Picard iterates]], [[Picard's theorem]], [[Lemma on equivalent integral equations for systems]]
