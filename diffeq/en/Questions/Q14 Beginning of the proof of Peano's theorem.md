---
type: exam-question
id: Q14
number: 14
original: "Начало доказательства теоремы Пеано."
topic: "[[Peano's theorem]]"
tags: [exam, ode/peano]
sources: ["[[Lec04.pdf#page=7]]", "[[Lec04-en#^s7]]", "[[Lec05.pdf#page=4]]", "[[Lec05-en#^s4]]", "[[Lec05.pdf#page=5]]", "[[Lec05-en#^s5]]", "[[Lec05.pdf#page=6]]", "[[Lec05-en#^s6]]", "[[Lec05.pdf#page=7]]", "[[Lec05-en#^s7]]", "[[Lec05.pdf#page=8]]", "[[Lec05-en#^s8]]"]
prereqs: ["[[Euler polygon]]", "[[Peano's theorem]]"]
status: draft
confidence: medium
time_to_answer: "6 min"
---
# Q14. Beginning of the proof of Peano's theorem.

> [!abstract] Answer in 30 seconds
> It is enough to prove that the integral equation has a solution (Lemma 1.4.1). We construct in $G$ a rectangle $R=\{|t-t_0|\le a,\ |x-x_0|\le b\}\subset G$, a compact set ([[Lec05.pdf#page=5|L5, sl. 5]]); $M:=\max_R|f|$, $h:=\min\{a,\frac bM\}$; we prove existence on $[t_0,t_0+h]$; on the partition $t_0<t_1<\dots<t_k=t_0+h$ we construct the Euler polygon ([[Lec05.pdf#page=6|L5, sl. 6]], [[Lec05.pdf#page=7|sl. 7]]).

## Detailed answer

### Definitions

![[Euler polygon#^def]]

### Theorem

![[Peano's theorem#^thm2]]

### Proof

![[Peano's theorem#^proof-start]]

> [!gap] Only the segment $[t_0,t_0+h]$
> The solution is constructed on $[t_0,t_0+h]$ (“We prove that a solution of the integral equation exists on $[t_0,t_0+h]$”); the slides do not treat the segment $[t_0-h,t_0]$ ([[Lec05.pdf#page=6|L5, sl. 6]]).

## Answer outline (what to say, in order)

1. Reduction to the integral equation.
2. The rectangle $R\subset G$ and its compactness.
3. $M=\max_R|f|$ (attained on a compact set), $h=\min\{a,b/M\}$.
4. The partition $[t_0,t_0+h]$ and the formula of the Euler polygon.

## What else they may ask

- Why $R$ can be constructed: $G$ is a domain ([[Lec05.pdf#page=5|L5, sl. 5]]).
- The properties of the polygon — Lemma 1.4.2, Q15 ([[Lec05.pdf#page=8|L5, sl. 8]]).

## Typical mistakes

- On the typeset slide $h=\min\{a,\frac bm\}$ is a misprint; the correct form is $\frac bM$ ⟦S-L05P08⟧ ([[Lec05.pdf#page=8|L5, sl. 8]]).
- The $g'(t)$ of the polygon is discontinuous at the nodes; the values $g'(t_0)$, $g'(t_k)$ are fixed by convention ([[Lec05.pdf#page=7|L5, sl. 7]]).

## Related questions

- [[Q13 Peano's theorem and the lemma on the equivalent integral equation]] — Peano's theorem. The lemma on the equivalent integral equation.
- [[Q15 Euler polygons and the lemma on their properties]] — Euler polygons. The lemma on the properties of Euler polygons.
- [[Q19 Completion of the proof of Peano's theorem]] — Completion of the proof of Peano's theorem.

## Flashcards

#flashcards/ode

How does the proof of Peano's theorem begin?::We reduce to the integral equation and construct the compact set $R\subset G$, $M=\max_R|f|$, $h=\min\{a,b/M\}$ ([[Lec05.pdf#page=6|L5, sl. 6]])
The formula of the Euler polygon on $[t_m,t_{m+1}]$?::$g(t)=g(t_m)+f(t_m,g(t_m))(t-t_m)$ ([[Lec05.pdf#page=7|L5, sl. 7]])

## Sources

- [[Lec04.pdf#page=7|L4, sl. 7]] · [[Lec04-en#^s7|transcript Lec04, slide 7]]
- [[Lec05.pdf#page=4|L5, sl. 4]] · [[Lec05-en#^s4|transcript Lec05, slide 4]]
- [[Lec05.pdf#page=5|L5, sl. 5]] · [[Lec05-en#^s5|transcript Lec05, slide 5]]
- [[Lec05.pdf#page=6|L5, sl. 6]] · [[Lec05-en#^s6|transcript Lec05, slide 6]]
- [[Lec05.pdf#page=7|L5, sl. 7]] · [[Lec05-en#^s7|transcript Lec05, slide 7]]
- [[Lec05.pdf#page=8|L5, sl. 8]] · [[Lec05-en#^s8|transcript Lec05, slide 8]]

Notes: [[Euler polygon]], [[Peano's theorem]]
