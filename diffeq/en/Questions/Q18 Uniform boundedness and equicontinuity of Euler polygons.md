---
type: exam-question
id: Q18
number: 18
original: "Равномерная ограниченность и равностепенная непрерывность ломаных Эйлера."
topic: "[[Lemma on uniform boundedness and equicontinuity of Euler polygons]]"
tags: [exam, ode/peano]
sources: ["[[Lec05.pdf#page=10]]", "[[Lec05-en#^s10]]", "[[Lec05.pdf#page=13]]", "[[Lec05-en#^s13]]", "[[Lec05.pdf#page=15]]", "[[Lec05-en#^s15]]", "[[Lec05.pdf#page=16]]", "[[Lec05-en#^s16]]"]
prereqs: ["[[Uniform boundedness and equicontinuity]]", "[[Lemma on uniform boundedness and equicontinuity of Euler polygons]]"]
status: draft
confidence: high
time_to_answer: "5 min"
---
# Q18. Uniform boundedness and equicontinuity of Euler polygons.

> [!abstract] Answer in 30 seconds
> For each $n$ we construct on $[t_0,t_0+h]$ the Euler polygon $g_n$ with $|g_n'(t)-f(t,g_n(t))|<\frac1n$; Lemma 1.4.5: $\{g_n\}$ is uniformly bounded and equicontinuous ([[Lec05.pdf#page=15|L5, sl. 15]]). Boundedness: $(t,g_n(t))\in R$ ⇒ $|g_n(t)|\le|x_0|+b=:N$; equicontinuity: $|g_n(t)-g_n(t')|=|\int_t^{t'}g_n'(s)ds|\le M|t-t'|\le\varepsilon$ for $\delta=\frac\varepsilon M$ ([[Lec05.pdf#page=16|L5, sl. 16]]).

## Detailed answer

### Definitions

![[Uniform boundedness and equicontinuity#^def]]

![[Uniform boundedness and equicontinuity#^def2]]

### Theorem

![[Lemma on uniform boundedness and equicontinuity of Euler polygons#^thm]]

### Proof

![[Lemma on uniform boundedness and equicontinuity of Euler polygons#^proof]]

## Answer outline (what to say, in order)

1. The sequence of polygons $g_n$ with $|g_n'-f|<1/n$ (by Lemma 1.4.3).
2. Boundedness: $N=|x_0|+b$.
3. Equicontinuity: $\delta=\varepsilon/M$ and the estimate of the integral of $g_n'$.
4. Next comes the Arzelà–Ascoli lemma.

## What else they may ask

- Then the Arzelà–Ascoli lemma singles out $g_{n_p}\rightrightarrows\varphi$ ([[Lec05.pdf#page=15|L5, sl. 15]]).
- Why $|g_n'|\le M$: the points of the polygon lie in $R$ (Lemma 1.4.2) ([[Lec05.pdf#page=10|L5, sl. 10]]).

## Typical mistakes

- At the end of item 2 the board says “uniform boundedness is proved”; the meaning is equicontinuity ⟦F-L05P16⟧ ([[Lec05.pdf#page=16|L5, sl. 16]]).
- Boundedness follows from $(t,g_n(t))\in R$, not from an estimate of the derivative ([[Lec05.pdf#page=16|L5, sl. 16]]).

## Related questions

- [[Q17 Uniform boundedness, equicontinuity, Arzelà–Ascoli lemma]] — Uniform boundedness and equicontinuity. The Arzelà–Ascoli lemma.
- [[Q15 Euler polygons and the lemma on their properties]] — Euler polygons. The lemma on the properties of Euler polygons.
- [[Q19 Completion of the proof of Peano's theorem]] — Completion of the proof of Peano's theorem.

## Flashcards

#flashcards/ode

The constant $N$ in Lemma 1.4.5?::$N=|x_0|+b$, since $(t,g_n(t))\in R$ ⇒ $|g_n(t)-x_0|\le b$ ([[Lec05.pdf#page=16|L5, sl. 16]])
Which $\delta$ is taken for the equicontinuity of the polygons?::$\delta=\varepsilon/M$: $|g_n(t)-g_n(t')|\le M|t-t'|\le\varepsilon$ ([[Lec05.pdf#page=16|L5, sl. 16]])

## Sources

- [[Lec05.pdf#page=10|L5, sl. 10]] · [[Lec05-en#^s10|transcript Lec05, slide 10]]
- [[Lec05.pdf#page=13|L5, sl. 13]] · [[Lec05-en#^s13|transcript Lec05, slide 13]]
- [[Lec05.pdf#page=15|L5, sl. 15]] · [[Lec05-en#^s15|transcript Lec05, slide 15]]
- [[Lec05.pdf#page=16|L5, sl. 16]] · [[Lec05-en#^s16|transcript Lec05, slide 16]]

Notes: [[Uniform boundedness and equicontinuity]], [[Lemma on uniform boundedness and equicontinuity of Euler polygons]]
