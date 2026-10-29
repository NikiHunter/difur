---
type: exam-question
id: Q16
number: 16
original: "Лемма о неравенстве для ломаных Эйлера."
topic: "[[Lemma on the inequality for Euler polygons]]"
tags: [exam, ode/peano]
sources: ["[[Lec05.pdf#page=11]]", "[[Lec05-en#^s11]]", "[[Lec05.pdf#page=12]]", "[[Lec05-en#^s12]]", "[[Lec05.pdf#page=15]]", "[[Lec05-en#^s15]]"]
prereqs: ["[[Lemma on the inequality for Euler polygons]]"]
status: draft
confidence: high
time_to_answer: "5 min"
---
# Q16. The lemma on the inequality for Euler polygons.

> [!abstract] Answer in 30 seconds
> Lemma 1.4.3: if the mesh of the partition is $\max|t_{m+1}-t_m|<\delta$ (δ chosen according to ε), then for the Euler polygon $|g'(t)-f(t,g(t))|<\varepsilon$ on $[t_0,t_0+h]$ ([[Lec05.pdf#page=11|L5, sl. 11]]). Proof: $f$ is uniformly continuous on the compact set $R$; take $\delta=\min\{\Delta,\frac\Delta M\}$; for $t\in[t_m,t_{m+1})$ $|t-t_m|<\Delta$ and $|g(t)-g(t_m)|\le M\delta\le\Delta$, whence $|f(t_m,g(t_m))-f(t,g(t))|<\varepsilon$ ([[Lec05.pdf#page=12|L5, sl. 12]]).

## Detailed answer

### Theorem

![[Lemma on the inequality for Euler polygons#^thm]]

### Proof

![[Lemma on the inequality for Euler polygons#^proof]]

## Answer outline (what to say, in order)

1. The statement of Lemma 1.4.3.
2. Uniform continuity of $f$ on the compact set $R$: choosing $\Delta$ for $\varepsilon$.
3. $\delta=\min\{\Delta,\Delta/M\}$.
4. The estimates $|t-t_m|<\Delta$ and $|g(t)-g(t_m)|\le\Delta$ ⇒ the inequality.

## What else they may ask

- How it is applied: polygons $g_n$ with $|g_n'-f|<\frac1n$ ([[Lec05.pdf#page=15|L5, sl. 15]]).
- Why $f$ is uniformly continuous: $R$ is a closed bounded set ([[Lec05.pdf#page=12|L5, sl. 12]]).

## Typical mistakes

- The last line of the board has $|g'(t_m)-f(t,g(t))|$; the correct form is $g'(t)$ ⟦T-L05P12⟧ ([[Lec05.pdf#page=12|L5, sl. 12]]).
- $\delta$ on the board is $\min\{\Delta,\frac\Delta M\}$ (the part 1 transcription wrongly has $\min\{h,\frac\Delta M\}$) ([[Lec05.pdf#page=12|L5, sl. 12]]).

## Related questions

- [[Q15 Euler polygons and the lemma on their properties]] — Euler polygons. The lemma on the properties of Euler polygons.
- [[Q17 Uniform boundedness, equicontinuity, Arzelà–Ascoli lemma]] — Uniform boundedness and equicontinuity. The Arzelà–Ascoli lemma.
- [[Q18 Uniform boundedness and equicontinuity of Euler polygons]] — Uniform boundedness and equicontinuity of Euler polygons.

## Flashcards

#flashcards/ode

How is $\delta$ chosen in Lemma 1.4.3?::$\delta=\min\{\Delta,\Delta/M\}$, where $\Delta$ comes from the uniform continuity of $f$ on $R$ for the given $\varepsilon$ ([[Lec05.pdf#page=12|L5, sl. 12]])

## Sources

- [[Lec05.pdf#page=11|L5, sl. 11]] · [[Lec05-en#^s11|transcript Lec05, slide 11]]
- [[Lec05.pdf#page=12|L5, sl. 12]] · [[Lec05-en#^s12|transcript Lec05, slide 12]]
- [[Lec05.pdf#page=15|L5, sl. 15]] · [[Lec05-en#^s15|transcript Lec05, slide 15]]

Notes: [[Lemma on the inequality for Euler polygons]]
