---
type: exam-question
id: Q43
number: 43
original: "Теорема о свойствах определителя Вронского."
topic: "[[Theorem on properties of the Wronskian]]"
tags: [exam, ode/linear-homogeneous]
sources: ["[[Lec12.pdf#page=7]]", "[[Lec12-en#^s7]]", "[[Lec12.pdf#page=8]]", "[[Lec12-en#^s8]]", "[[Lec12.pdf#page=9]]", "[[Lec12-en#^s9]]", "[[Lec12.pdf#page=10]]", "[[Lec12-en#^s10]]", "[[Lec12.pdf#page=11]]", "[[Lec12-en#^s11]]", "[[Lec12.pdf#page=12]]", "[[Lec12-en#^s12]]", "[[Lec12.pdf#page=14]]", "[[Lec12-en#^s14]]", "[[Lec15.pdf#page=11]]", "[[Lec15-en#^s11]]"]
prereqs: ["[[Wronskian]]", "[[Theorem on properties of the Wronskian]]"]
status: draft
confidence: high
time_to_answer: "10 min"
---
# Q43. The theorem on the properties of the Wronski determinant.

> [!abstract] Answer in 30 seconds
> Theorem 3.2.2: for solutions $x_1,\dots,x_n$ of an HLDE-$n$ the following are equivalent: (1) linear dependence on $(a,b)$, (2) $\mathcal W\equiv0$ on $(a,b)$, (3) $\mathcal W(t_0)=0$ at one point; Corollary 3.2.2 is the same for independence and $\mathcal W\neq0$ ([[Lec12.pdf#page=8|L12, sl. 8]]). (1)⇒(2): a nontrivial solution of a homogeneous algebraic system ⇒ its determinant equals 0 ([[Lec12.pdf#page=9|L12, sl. 9]], [[Lec12.pdf#page=10|sl. 10]]); (3)⇒(1): nontrivial $\tilde C_i$ from the system at $t_0$ give a solution with zero initial data, which by the uniqueness theorem is $\equiv0$ ([[Lec12.pdf#page=11|L12, sl. 11]], [[Lec12.pdf#page=12|sl. 12]]).

## Detailed answer

### Definitions

![[Wronskian#^def]]

### Theorem

![[Theorem on properties of the Wronskian#^thm]]

![[Theorem on properties of the Wronskian#^cor]]

### Proof

![[Theorem on properties of the Wronskian#^proof]]

## Answer outline (what to say, in order)

1. Statement: three equivalent statements; the scheme ① ⇒ ② ⇒ ③ ⇒ ①.
2. ① ⇒ ②: the algebraic system for $C_i$ at each point.
3. ② ⇒ ③ is obvious.
4. ③ ⇒ ①: the solution $x=\sum\tilde C_ix_i$ with zero initial data, comparison with $x^*\equiv0$, uniqueness.
5. Corollary 3.2.2 — the negations.

## What else they may ask

- The analogue for systems is Theorem 4.2.2 ([[Lec15.pdf#page=11|L15, sl. 11]]).
- Application: an FSS via $\mathcal W(t_0)=1$ ([[Lec12.pdf#page=14|L12, sl. 14]]).

## Typical mistakes

- The key step is ③ ⇒ ① with the uniqueness theorem ([[Lec12.pdf#page=12|L12, sl. 12]]).
- A slip on the board $|C_1|+\dots+|C_n|\ge0$ — it should be $\neq0$ ⟦T-L12P10⟧ ([[Lec12.pdf#page=10|L12, sl. 10]]).
- The theorem is about solutions of an HLDE-$n$: Definition 3.2.1 introduces the Wronskian for solutions ([[Lec12.pdf#page=7|L12, sl. 7]]).

## Related questions

- [[Q42 Wronskian]] — The Wronski determinant.
- [[Q44 Fundamental system of solutions and the theorem on its existence]] — Fundamental system of solutions. The theorem on the existence of an FSS.
- [[Q54 Theorem on properties of solutions of a homogeneous linear system]] — The theorem on the properties of solutions of a homogeneous linear system.

## Flashcards

#flashcards/ode

Theorem 3.2.2 (the Wronskian)?::For solutions of an HLDE-$n$: linearly dependent ⇔ $\mathcal W\equiv0$ ⇔ $\mathcal W(t_0)=0$ at one point ([[Lec12.pdf#page=8|L12, sl. 8]])
How is ③ ⇒ ① proved in Theorem 3.2.2?::The solution $\sum\tilde C_ix_i$ with zero initial data at $t_0$ coincides with $x^*\equiv0$ by the uniqueness theorem ([[Lec12.pdf#page=12|L12, sl. 12]])

## Sources

- [[Lec12.pdf#page=7|L12, sl. 7]] · [[Lec12-en#^s7|transcript Lec12, slide 7]]
- [[Lec12.pdf#page=8|L12, sl. 8]] · [[Lec12-en#^s8|transcript Lec12, slide 8]]
- [[Lec12.pdf#page=9|L12, sl. 9]] · [[Lec12-en#^s9|transcript Lec12, slide 9]]
- [[Lec12.pdf#page=10|L12, sl. 10]] · [[Lec12-en#^s10|transcript Lec12, slide 10]]
- [[Lec12.pdf#page=11|L12, sl. 11]] · [[Lec12-en#^s11|transcript Lec12, slide 11]]
- [[Lec12.pdf#page=12|L12, sl. 12]] · [[Lec12-en#^s12|transcript Lec12, slide 12]]
- [[Lec12.pdf#page=14|L12, sl. 14]] · [[Lec12-en#^s14|transcript Lec12, slide 14]]
- [[Lec15.pdf#page=11|L15, sl. 11]] · [[Lec15-en#^s11|transcript Lec15, slide 11]]

Notes: [[Wronskian]], [[Theorem on properties of the Wronskian]]
