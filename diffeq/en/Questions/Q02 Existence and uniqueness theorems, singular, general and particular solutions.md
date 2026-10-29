---
type: exam-question
id: Q02
number: 2
original: "Теоремы существования и единственности (формулировки). Особые, общие и частные решения."
topic: "[[Peano's theorem]]"
tags: [exam, ode/first-order, ode/peano]
sources: ["[[Lec01.pdf#page=11]]", "[[Lec01-en#^s11]]", "[[Lec01.pdf#page=12]]", "[[Lec01-en#^s12]]", "[[Lec01.pdf#page=13]]", "[[Lec01-en#^s13]]", "[[Lec01.pdf#page=14]]", "[[Lec01-en#^s14]]", "[[Lec04.pdf#page=7]]", "[[Lec04-en#^s7]]"]
prereqs: ["[[Uniqueness point]]", "[[Singular solution]]", "[[General solution]]", "[[Peano's theorem]]", "[[Uniqueness theorem for first-order ODEs]]", "[[Example — non-uniqueness for y′ = 2√y]]"]
status: draft
confidence: high
time_to_answer: "5 min"
---
# Q02. Existence and uniqueness theorems (statements). Singular, general and particular solutions.

> [!abstract] Answer in 30 seconds
> Existence: by Peano's theorem, for $f\in C(G)$ the Cauchy problem has a solution for every point $(x_0,y_0)\in G$ ([[Lec01.pdf#page=11|L1, sl. 11]]). Uniqueness: for $f,\frac{\partial f}{\partial y}\in C(G)$ every point $G$ is a uniqueness point (Theorem 1.1.2) ([[Lec01.pdf#page=12|L1, sl. 12]]). A singular solution is a solution none of whose graph points is a uniqueness point; a general solution $\Phi(x,c)$ is a family of solutions from which the solution of any Cauchy problem can be singled out; $\Phi(x,c_0)$ is a particular solution ([[Lec01.pdf#page=14|L1, sl. 14]]).

## Detailed answer

### Definitions

![[Uniqueness point#^def]]

![[Singular solution#^def]]

![[General solution#^def]]

![[General solution#^def2]]

### Theorem

![[Peano's theorem#^thm]]

![[Uniqueness theorem for first-order ODEs#^thm]]

### Example

![[Example — non-uniqueness for y′ = 2√y#^example]]

## Answer outline (what to say, in order)

1. The statement of Peano's theorem and its geometric meaning.
2. The definition of a uniqueness point.
3. Uniqueness theorem 1.1.2: the conditions $f,\ \partial f/\partial y\in C(G)$.
4. The example $y'=2\sqrt y$: where uniqueness fails and why.
5. The definitions of singular, general and particular solutions.

## What else they may ask

- The geometric meaning of Peano's theorem: the whole domain $G$ is covered by integral curves ([[Lec01.pdf#page=11|L1, sl. 11]]).
- Peano's theorem in the form 1.4.1 for $\frac{dx}{dt}=f(t,x)$ and its proof — Q13–Q19 ([[Lec04.pdf#page=7|L4, sl. 7]]).
- Why there is no uniqueness in the example: $\frac{\partial f}{\partial y}=\frac1{\sqrt y}$ is discontinuous at $y=0$ ([[Lec01.pdf#page=13|L1, sl. 13]]).

## Typical mistakes

- Uniqueness needs the continuity of both $f$ and $\frac{\partial f}{\partial y}$ ([[Lec01.pdf#page=12|L1, sl. 12]]).
- A particular solution is defined only when there is a general one ([[Lec01.pdf#page=14|L1, sl. 14]]).

## Related questions

- [[Q01 First-order ODE, solution, integral curve, Cauchy problem]] — First-order ODE solved for the derivative. The notion of a solution. Integral curve, the Cauchy problem.
- [[Q13 Peano's theorem and the lemma on the equivalent integral equation]] — Peano's theorem. The lemma on the equivalent integral equation.
- [[Q33 Uniqueness theorem]] — Uniqueness theorem.
- [[Q34 Existence and uniqueness theorem]] — Existence and uniqueness theorem.

## Flashcards

#flashcards/ode

Statement of Peano's theorem (1.1.1)?::$y'=f(x,y)$, $f\in C(G)$ ⇒ for every $(x_0,y_0)\in G$ the Cauchy problem has a solution ([[Lec01.pdf#page=11|L1, sl. 11]])
Uniqueness theorem 1.1.2?::If $f,\ \partial f/\partial y\in C(G)$, then every point $G$ is a uniqueness point ([[Lec01.pdf#page=12|L1, sl. 12]])
What is a singular solution?::A solution on $(a,b)$ none of whose points $(x,y(x))$ is a uniqueness point ([[Lec01.pdf#page=14|L1, sl. 14]])

## Sources

- [[Lec01.pdf#page=11|L1, sl. 11]] · [[Lec01-en#^s11|transcript Lec01, slide 11]]
- [[Lec01.pdf#page=12|L1, sl. 12]] · [[Lec01-en#^s12|transcript Lec01, slide 12]]
- [[Lec01.pdf#page=13|L1, sl. 13]] · [[Lec01-en#^s13|transcript Lec01, slide 13]]
- [[Lec01.pdf#page=14|L1, sl. 14]] · [[Lec01-en#^s14|transcript Lec01, slide 14]]
- [[Lec04.pdf#page=7|L4, sl. 7]] · [[Lec04-en#^s7|transcript Lec04, slide 7]]

Notes: [[Uniqueness point]], [[Singular solution]], [[General solution]], [[Peano's theorem]], [[Uniqueness theorem for first-order ODEs]], [[Example — non-uniqueness for y′ = 2√y]]
