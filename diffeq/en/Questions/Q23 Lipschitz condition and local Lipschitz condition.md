---
type: exam-question
id: Q23
number: 23
original: "Условие Липшица. Локальное условие Липшица."
topic: "[[Lipschitz condition]]"
tags: [exam, ode/lipschitz]
sources: ["[[Lec07.pdf#page=4]]", "[[Lec07-en#^s4]]", "[[Lec07.pdf#page=5]]", "[[Lec07-en#^s5]]", "[[Lec07.pdf#page=7]]", "[[Lec07-en#^s7]]", "[[Lec07.pdf#page=11]]", "[[Lec07-en#^s11]]", "[[Lec08.pdf#page=4]]", "[[Lec08-en#^s4]]", "[[Lec10.pdf#page=4]]", "[[Lec10-en#^s4]]"]
prereqs: ["[[Lipschitz condition]]", "[[Local Lipschitz condition]]"]
status: draft
confidence: high
time_to_answer: "3 min"
---
# Q23. The Lipschitz condition. The local Lipschitz condition.

> [!abstract] Answer in 30 seconds
> $f\in\mathrm{Lip}_x(H)$ if $\exists L>0$: $|f(t,x^1)-f(t,x^2)|\le L|x^1-x^2|$ for all $(t,x^1),(t,x^2)\in H$ — points with the same $t$ ([[Lec07.pdf#page=4|L7, sl. 4]]). $f\in\mathrm{Lip}_{x,loc}(H)$ if every point $(t^0,x^0)\in H$ has a neighbourhood $U$ with $f\in\mathrm{Lip}_x(U)$ ([[Lec07.pdf#page=5|L7, sl. 5]]).

## Detailed answer

### Definitions

![[Lipschitz condition#^def]]

![[Local Lipschitz condition#^def]]

## Answer outline (what to say, in order)

1. $f:G\subset\mathbb{R}^{m+1}_{t,x}\to\mathbb{R}^m$, $H\subset G$.
2. The global Lipschitz condition in $x$ in $H$.
3. The local one: a neighbourhood of every point, each with its own constant.
4. Where it is used: Picard, uniqueness.

## What else they may ask

- A sufficient condition for local Lipschitz continuity is the continuity of $\frac{\partial f}{\partial x}$, Q24 ([[Lec07.pdf#page=7|L7, sl. 7]]).
- Local implies global on compact sets, Q25 ([[Lec07.pdf#page=11|L7, sl. 11]]).
- The condition in Picard's theorem and in the uniqueness theorem ([[Lec08.pdf#page=4|L8, sl. 4]], [[Lec10.pdf#page=4|L10, sl. 4]]).

## Typical mistakes

- The values are compared at the same $t$ ([[Lec07.pdf#page=4|L7, sl. 4]]).
- In the local condition each neighbourhood has its own constant ([[Lec07.pdf#page=5|L7, sl. 5]]).

## Related questions

- [[Q24 Criterion of local Lipschitz continuity]] — The criterion of local Lipschitz continuity for functions.
- [[Q25 Theorem on Lipschitz functions on compact sets]] — The theorem on Lipschitz functions on compact sets.
- [[Q26 Picard's theorem and the beginning of its proof]] — Picard's theorem and the beginning of its proof.

## Flashcards

#flashcards/ode

The Lipschitz condition in $x$ in $H$?::$\exists L>0$: $|f(t,x^1)-f(t,x^2)|\le L|x^1-x^2|$ for all $(t,x^1),(t,x^2)\in H$ ([[Lec07.pdf#page=4|L7, sl. 4]])
The local Lipschitz condition?::Every $(t^0,x^0)\in H$ has a neighbourhood $U$ with $f\in\mathrm{Lip}_x(U)$ ([[Lec07.pdf#page=5|L7, sl. 5]])

## Sources

- [[Lec07.pdf#page=4|L7, sl. 4]] · [[Lec07-en#^s4|transcript Lec07, slide 4]]
- [[Lec07.pdf#page=5|L7, sl. 5]] · [[Lec07-en#^s5|transcript Lec07, slide 5]]
- [[Lec07.pdf#page=7|L7, sl. 7]] · [[Lec07-en#^s7|transcript Lec07, slide 7]]
- [[Lec07.pdf#page=11|L7, sl. 11]] · [[Lec07-en#^s11|transcript Lec07, slide 11]]
- [[Lec08.pdf#page=4|L8, sl. 4]] · [[Lec08-en#^s4|transcript Lec08, slide 4]]
- [[Lec10.pdf#page=4|L10, sl. 4]] · [[Lec10-en#^s4|transcript Lec10, slide 4]]

Notes: [[Lipschitz condition]], [[Local Lipschitz condition]]
