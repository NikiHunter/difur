---
type: exam-question
id: Q13
number: 13
original: "Теорема Пеано. Лемма об эквивалентном интегральном уравнении."
topic: "[[Peano's theorem]]"
tags: [exam, ode/peano]
sources: ["[[Lec04.pdf#page=7]]", "[[Lec04-en#^s7]]", "[[Lec04.pdf#page=8]]", "[[Lec04-en#^s8]]", "[[Lec04.pdf#page=9]]", "[[Lec04-en#^s9]]", "[[Lec04.pdf#page=10]]", "[[Lec04-en#^s10]]", "[[Lec04.pdf#page=11]]", "[[Lec04-en#^s11]]", "[[Lec05.pdf#page=4]]", "[[Lec05-en#^s4]]", "[[Lec05.pdf#page=5]]", "[[Lec05-en#^s5]]", "[[Lec08.pdf#page=5]]", "[[Lec08-en#^s5]]"]
prereqs: ["[[Solution of the integral equation]]", "[[Peano's theorem]]", "[[Lemma on the equivalent integral equation]]"]
status: draft
confidence: high
time_to_answer: "7 min"
---
# Q13. Peano's theorem. The lemma on the equivalent integral equation.

> [!abstract] Answer in 30 seconds
> Peano's theorem 1.4.1: for $\frac{dx}{dt}=f(t,x)$, $f\in C(G)$, $G\subset\mathbb{R}^2_{t,x}$, for every $(t_0,x_0)\in G$ the Cauchy problem has a solution ([[Lec04.pdf#page=7|L4, sl. 7]]). Lemma 1.4.1: $\varphi$ is a solution of the Cauchy problem with initial data $(t_0,x_0)$ $\Leftrightarrow$ $\varphi$ is a solution of the integral equation $\varphi(t)=x_0+\int_{t_0}^tf(s,\varphi(s))ds$ ([[Lec04.pdf#page=9|L4, sl. 9]]); (N) by integrating the identity $\varphi'=f(t,\varphi)$, (S) by differentiating the integral identity ([[Lec04.pdf#page=10|L4, sl. 10]], [[Lec04.pdf#page=11|sl. 11]]).

## Detailed answer

### Definitions

![[Solution of the integral equation#^def]]

### Theorem

![[Peano's theorem#^thm2]]

![[Lemma on the equivalent integral equation#^thm]]

### Proof

![[Lemma on the equivalent integral equation#^proof]]

## Answer outline (what to say, in order)

1. The statement of Peano's theorem 1.4.1.
2. The integral equation (1.4.2) and the definition of its solution.
3. Lemma 1.4.1: the statement.
4. (N): integrate $\varphi'(s)=f(s,\varphi(s))$ from $t_0$ to $t$.
5. (S): from the continuity of the integrand $\varphi\in C^1$, differentiate.
6. Conclusion: Peano's theorem reduces to the existence of a solution of the integral equation.

## What else they may ask

- Why the lemma: “It is now enough for us to prove that ∃ a solution of the integral equation” ([[Lec05.pdf#page=5|L5, sl. 5]]).
- The analogue for systems is Lemma 2.4.1 ([[Lec08.pdf#page=5|L8, sl. 5]]).

## Typical mistakes

- Slide 8 prints $f(x,\varphi(s))$ in (1.4.2); the correct form is $f(s,\varphi(s))$ ⟦F-L04P08⟧ ([[Lec04.pdf#page=8|L4, sl. 8]]).
- The definition of a solution of the integral equation requires only the continuity of $\varphi$; differentiability follows from the equation ([[Lec04.pdf#page=8|L4, sl. 8]], [[Lec04.pdf#page=11|sl. 11]]).

## Related questions

- [[Q02 Existence and uniqueness theorems, singular, general and particular solutions]] — Existence and uniqueness theorems (statements). Singular, general and particular solutions.
- [[Q14 Beginning of the proof of Peano's theorem]] — Beginning of the proof of Peano's theorem.
- [[Q19 Completion of the proof of Peano's theorem]] — Completion of the proof of Peano's theorem.
- [[Q26 Picard's theorem and the beginning of its proof]] — Picard's theorem and the beginning of its proof.

## Flashcards

#flashcards/ode

Lemma 1.4.1 on the equivalent integral equation?::$\varphi$ is a solution of the Cauchy problem for $x'=f(t,x)$ with initial data $(t_0,x_0)$ ⇔ $\varphi(t)=x_0+\int_{t_0}^tf(s,\varphi(s))ds$ ([[Lec04.pdf#page=9|L4, sl. 9]])
What does “a solution of the integral equation on $(a,b)$” mean?::$\varphi\in C(a,b)$, $(t,\varphi(t))\in G$ and equality (1.4.2) for all $t\in(a,b)$ ([[Lec04.pdf#page=8|L4, sl. 8]])

## Sources

- [[Lec04.pdf#page=7|L4, sl. 7]] · [[Lec04-en#^s7|transcript Lec04, slide 7]]
- [[Lec04.pdf#page=8|L4, sl. 8]] · [[Lec04-en#^s8|transcript Lec04, slide 8]]
- [[Lec04.pdf#page=9|L4, sl. 9]] · [[Lec04-en#^s9|transcript Lec04, slide 9]]
- [[Lec04.pdf#page=10|L4, sl. 10]] · [[Lec04-en#^s10|transcript Lec04, slide 10]]
- [[Lec04.pdf#page=11|L4, sl. 11]] · [[Lec04-en#^s11|transcript Lec04, slide 11]]
- [[Lec05.pdf#page=4|L5, sl. 4]] · [[Lec05-en#^s4|transcript Lec05, slide 4]]
- [[Lec05.pdf#page=5|L5, sl. 5]] · [[Lec05-en#^s5|transcript Lec05, slide 5]]
- [[Lec08.pdf#page=5|L8, sl. 5]] · [[Lec08-en#^s5|transcript Lec08, slide 5]]

Notes: [[Solution of the integral equation]], [[Peano's theorem]], [[Lemma on the equivalent integral equation]]
