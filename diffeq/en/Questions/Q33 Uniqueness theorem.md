---
type: exam-question
id: Q33
number: 33
original: "Теорема единственности."
topic: "[[Uniqueness theorem]]"
tags: [exam, ode/uniqueness]
sources: ["[[Lec09.pdf#page=11]]", "[[Lec09-en#^s11]]", "[[Lec09.pdf#page=14]]", "[[Lec09-en#^s14]]", "[[Lec10.pdf#page=4]]", "[[Lec10-en#^s4]]", "[[Lec10.pdf#page=5]]", "[[Lec10-en#^s5]]", "[[Lec10.pdf#page=6]]", "[[Lec10-en#^s6]]", "[[Lec10.pdf#page=7]]", "[[Lec10-en#^s7]]", "[[Lec10.pdf#page=8]]", "[[Lec10-en#^s8]]"]
prereqs: ["[[Uniqueness domain]]", "[[Uniqueness theorem]]"]
status: draft
confidence: medium
time_to_answer: "6 min"
---
# Q33. Uniqueness theorem.

> [!abstract] Answer in 30 seconds
> Theorem 2.5.1: if $f\in C(G)$ and $f\in\mathrm{Lip}_{x,\mathrm{loc}}(G)$, then $G$ is a uniqueness domain ([[Lec10.pdf#page=4|L10, sl. 4]]). Two solutions with initial data $(t_0,x_0)$ on $(\alpha,\beta)=(a_1,b_1)\cap(a_2,b_2)$ are written via the integral equation; in a neighbourhood $U(t_0,x_0)$ with Lipschitz constant $L$, for $v=|\varphi_1-\varphi_2|$ we get $0\le v(t)\le|\int_{t_0}^tLv(s)ds|$ ([[Lec10.pdf#page=5|L10, sl. 5]], [[Lec10.pdf#page=6|sl. 6]]), and by the corollary of Gronwall's lemma $v\equiv0$ ([[Lec10.pdf#page=7|L10, sl. 7]]).

## Detailed answer

### Definitions

![[Uniqueness domain#^def]]

### Theorem

![[Uniqueness theorem#^thm]]

### Proof

![[Uniqueness theorem#^proof]]

> [!gap] The graphs of the solutions in the neighbourhood $U$
> The board assumes that $(t,\varphi_i(t))\in U(t_0,x_0)$ on the whole of $(a_i,b_i)$; how to shrink the intervals if necessary is not discussed ([[Lec10.pdf#page=5|L10, sl. 5]]).

## Answer outline (what to say, in order)

1. The statement of Theorem 2.5.1.
2. Two solutions, the integral equations, the neighbourhood $U$ with constant $L$.
3. The function $v=|\varphi_1-\varphi_2|$ on the intersection of the intervals.
4. The estimate $0\le v\le|\int Lv|$.
5. The corollary of Gronwall's lemma ⇒ $v\equiv0$.

## What else they may ask

- The corollary of Gronwall's lemma ([[Lec09.pdf#page=14|L9, sl. 14]]).
- Existence and uniqueness theorem 2.5.2, Q34 ([[Lec10.pdf#page=8|L10, sl. 8]]).

## Typical mistakes

- The board omits indices ($\varphi(s)$ instead of $\varphi_2(s)$) ⟦T-L10P05⟧ ([[Lec10.pdf#page=5|L10, sl. 5]]).
- What is needed is precisely the estimate with the absolute value of an integral — the form of the corollary of Gronwall's lemma ([[Lec10.pdf#page=6|L10, sl. 6]]).

## Related questions

- [[Q32 Gronwall's lemma]] — Gronwall's lemma.
- [[Q31 Uniqueness point and uniqueness domain]] — Uniqueness point and uniqueness domain.
- [[Q34 Existence and uniqueness theorem]] — Existence and uniqueness theorem.
- [[Q02 Existence and uniqueness theorems, singular, general and particular solutions]] — Existence and uniqueness theorems (statements). Singular, general and particular solutions.

## Flashcards

#flashcards/ode

Uniqueness theorem 2.5.1?::$f\in C(G)$, $f\in\mathrm{Lip}_{x,loc}(G)$ ⇒ $G$ is a uniqueness domain ([[Lec10.pdf#page=4|L10, sl. 4]])
The key estimate in the proof of Theorem 2.5.1?::$0\le v(t)\le|\int_{t_0}^tLv(s)ds|$, $v=|\varphi_1-\varphi_2|$ ⇒ $v\equiv0$ by Gronwall ([[Lec10.pdf#page=6|L10, sl. 6]])

## Sources

- [[Lec09.pdf#page=11|L9, sl. 11]] · [[Lec09-en#^s11|transcript Lec09, slide 11]]
- [[Lec09.pdf#page=14|L9, sl. 14]] · [[Lec09-en#^s14|transcript Lec09, slide 14]]
- [[Lec10.pdf#page=4|L10, sl. 4]] · [[Lec10-en#^s4|transcript Lec10, slide 4]]
- [[Lec10.pdf#page=5|L10, sl. 5]] · [[Lec10-en#^s5|transcript Lec10, slide 5]]
- [[Lec10.pdf#page=6|L10, sl. 6]] · [[Lec10-en#^s6|transcript Lec10, slide 6]]
- [[Lec10.pdf#page=7|L10, sl. 7]] · [[Lec10-en#^s7|transcript Lec10, slide 7]]
- [[Lec10.pdf#page=8|L10, sl. 8]] · [[Lec10-en#^s8|transcript Lec10, slide 8]]

Notes: [[Uniqueness domain]], [[Uniqueness theorem]]
