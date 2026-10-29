---
type: exam-question
id: Q15
number: 15
original: "Ломаные Эйлера. Лемма о свойствах ломаных Эйлера."
topic: "[[Euler polygon]]"
tags: [exam, ode/peano]
sources: ["[[Lec05.pdf#page=7]]", "[[Lec05-en#^s7]]", "[[Lec05.pdf#page=8]]", "[[Lec05-en#^s8]]", "[[Lec05.pdf#page=9]]", "[[Lec05-en#^s9]]", "[[Lec05.pdf#page=10]]", "[[Lec05-en#^s10]]", "[[Lec05.pdf#page=11]]", "[[Lec05-en#^s11]]", "[[Lec05.pdf#page=16]]", "[[Lec05-en#^s16]]"]
prereqs: ["[[Euler polygon]]", "[[Lemma on properties of Euler polygons]]"]
status: draft
confidence: high
time_to_answer: "8 min"
---
# Q15. Euler polygons. The lemma on the properties of Euler polygons.

> [!abstract] Answer in 30 seconds
> The Euler polygon on the partition $t_0<t_1<\dots<t_k=t_0+h$: $g(t)=g(t_m)+f(t_m,g(t_m))(t-t_m)$ on $[t_m,t_{m+1}]$, $g(t_0)=x_0$; $g'$ is piecewise constant and discontinuous at the nodes ([[Lec05.pdf#page=7|L5, sl. 7]]). Lemma 1.4.2: $g$ is defined on $[t_0,t_0+h]$, $(t,g(t))\in R$ and $g(t)=x_0+\int_{t_0}^tg'(s)ds$; the proof is by induction on $m$ with the estimate $|g(t)-x_0|\le Mh\le b$ ([[Lec05.pdf#page=8|L5, sl. 8]], [[Lec05.pdf#page=9|sl. 9]], [[Lec05.pdf#page=10|sl. 10]]).

## Detailed answer

### Definitions

![[Euler polygon#^def]]

### Theorem

![[Lemma on properties of Euler polygons#^thm]]

### Proof

![[Lemma on properties of Euler polygons#^proof]]

## Answer outline (what to say, in order)

1. Notation: $R$, $M$, $h$.
2. The formula of the polygon and the convention about $g'$ at the nodes.
3. Lemma 1.4.2: three properties.
4. Base of induction ($m=1$): all three properties on $[t_0,t_1]$.
5. Step: $g'$ takes the values $f$ at points of $R$ ⇒ $|g-x_0|\le Mh\le b$.

## What else they may ask

- Where item 3 is needed: equicontinuity of the polygons, Lemma 1.4.5 ([[Lec05.pdf#page=16|L5, sl. 16]]).
- Lemma 1.4.3 on the inequality for polygons — Q16 ([[Lec05.pdf#page=11|L5, sl. 11]]).

## Typical mistakes

- The misprint $h=\min\{a,\frac bm\}$ on the slide ⟦S-L05P08⟧ — the estimate $M\cdot h\le M\cdot\frac bM=b$ needs exactly $M$ ([[Lec05.pdf#page=9|L5, sl. 9]]).
- The key to item 2: the values of $g'$ are $f$ at the points $(t_m,g(t_m))\in R$, so $|g'|\le M$ ([[Lec05.pdf#page=10|L5, sl. 10]]).

## Related questions

- [[Q14 Beginning of the proof of Peano's theorem]] — Beginning of the proof of Peano's theorem.
- [[Q16 Lemma on the inequality for Euler polygons]] — The lemma on the inequality for Euler polygons.
- [[Q18 Uniform boundedness and equicontinuity of Euler polygons]] — Uniform boundedness and equicontinuity of Euler polygons.

## Flashcards

#flashcards/ode

Properties of the Euler polygon (Lemma 1.4.2)?::$g$ is defined on $[t_0,t_0+h]$, $(t,g(t))\in R$, $g(t)=x_0+\int_{t_0}^tg'(s)ds$ ([[Lec05.pdf#page=8|L5, sl. 8]])

## Sources

- [[Lec05.pdf#page=7|L5, sl. 7]] · [[Lec05-en#^s7|transcript Lec05, slide 7]]
- [[Lec05.pdf#page=8|L5, sl. 8]] · [[Lec05-en#^s8|transcript Lec05, slide 8]]
- [[Lec05.pdf#page=9|L5, sl. 9]] · [[Lec05-en#^s9|transcript Lec05, slide 9]]
- [[Lec05.pdf#page=10|L5, sl. 10]] · [[Lec05-en#^s10|transcript Lec05, slide 10]]
- [[Lec05.pdf#page=11|L5, sl. 11]] · [[Lec05-en#^s11|transcript Lec05, slide 11]]
- [[Lec05.pdf#page=16|L5, sl. 16]] · [[Lec05-en#^s16|transcript Lec05, slide 16]]

Notes: [[Euler polygon]], [[Lemma on properties of Euler polygons]]
