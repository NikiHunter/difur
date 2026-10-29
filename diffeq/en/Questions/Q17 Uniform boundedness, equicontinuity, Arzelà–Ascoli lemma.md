---
type: exam-question
id: Q17
number: 17
original: "Равномерная ограниченность и равностепенная непрерывность. Лемма Арцела-Асколи."
topic: "[[Uniform boundedness and equicontinuity]]"
tags: [exam, ode/peano]
sources: ["[[Lec05.pdf#page=13]]", "[[Lec05-en#^s13]]", "[[Lec05.pdf#page=14]]", "[[Lec05-en#^s14]]", "[[Lec05.pdf#page=15]]", "[[Lec05-en#^s15]]"]
prereqs: ["[[Uniform boundedness and equicontinuity]]", "[[Arzelà–Ascoli lemma]]"]
status: draft
confidence: medium
time_to_answer: "4 min"
---
# Q17. Uniform boundedness and equicontinuity. The Arzelà–Ascoli lemma.

> [!abstract] Answer in 30 seconds
> $\{g_n\}$ is uniformly bounded on $[\alpha,\beta]$ if $\exists N>0$: $|g_n(t)|\le N$ $\forall n,\forall t$; it is equicontinuous if $\forall\varepsilon>0\ \exists\delta>0$: $|t-t'|<\delta\Rightarrow|g_n(t)-g_n(t')|\le\varepsilon$ for all $n$ at once ([[Lec05.pdf#page=13|L5, sl. 13]]). Arzelà–Ascoli lemma 1.4.4: a sequence that is uniformly bounded and equicontinuous on $[\alpha,\beta]$ has a uniformly convergent subsequence ([[Lec05.pdf#page=14|L5, sl. 14]]).

## Detailed answer

### Definitions

![[Uniform boundedness and equicontinuity#^def]]

![[Uniform boundedness and equicontinuity#^def2]]

### Theorem

![[Arzelà–Ascoli lemma#^thm]]

> [!gap] Proof of the Arzelà–Ascoli lemma
> The slides give the lemma without a proof ([[Lec05.pdf#page=14|L5, sl. 14]]).

## Answer outline (what to say, in order)

1. Definition 1.4.2 (one constant $N$ for all $n$ and $t$).
2. Definition 1.4.3 (one $\delta$ for all $n$).
3. The Arzelà–Ascoli lemma.
4. Where it is used: the proof of Peano's theorem.

## What else they may ask

- Application to Euler polygons — Lemma 1.4.5, Q18 ([[Lec05.pdf#page=15|L5, sl. 15]]).

## Typical mistakes

- In equicontinuity $\delta$ does not depend on $n$ ([[Lec05.pdf#page=13|L5, sl. 13]]).
- The lemma gives convergence of a subsequence, not of the whole sequence ([[Lec05.pdf#page=14|L5, sl. 14]]).

## Related questions

- [[Q18 Uniform boundedness and equicontinuity of Euler polygons]] — Uniform boundedness and equicontinuity of Euler polygons.
- [[Q19 Completion of the proof of Peano's theorem]] — Completion of the proof of Peano's theorem.

## Flashcards

#flashcards/ode

Uniform boundedness of a sequence $\{g_n\}$?::$\exists N>0$: $|g_n(t)|\le N$ $\forall n$, $\forall t\in[\alpha,\beta]$ ([[Lec05.pdf#page=13|L5, sl. 13]])
Equicontinuity of $\{g_n\}$?::$\forall\varepsilon>0\ \exists\delta>0$: $\forall n$, $|t-t'|<\delta\Rightarrow|g_n(t)-g_n(t')|\le\varepsilon$ ([[Lec05.pdf#page=13|L5, sl. 13]])
The Arzelà–Ascoli lemma?::A sequence that is uniformly bounded and equicontinuous on $[\alpha,\beta]$ has a uniformly convergent subsequence ([[Lec05.pdf#page=14|L5, sl. 14]])

## Sources

- [[Lec05.pdf#page=13|L5, sl. 13]] · [[Lec05-en#^s13|transcript Lec05, slide 13]]
- [[Lec05.pdf#page=14|L5, sl. 14]] · [[Lec05-en#^s14|transcript Lec05, slide 14]]
- [[Lec05.pdf#page=15|L5, sl. 15]] · [[Lec05-en#^s15|transcript Lec05, slide 15]]

Notes: [[Uniform boundedness and equicontinuity]], [[Arzelà–Ascoli lemma]]
