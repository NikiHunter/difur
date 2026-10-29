---
type: exam-question
id: Q04
number: 4
original: "Утверждение об элементах поля направлений и интегральных кривых. Метод изоклин."
topic: "[[Theorem on direction field elements and integral curves]]"
tags: [exam, ode/first-order]
sources: ["[[Lec01.pdf#page=9]]", "[[Lec01-en#^s9]]", "[[Lec01.pdf#page=18]]", "[[Lec01-en#^s18]]", "[[Lec02.pdf#page=4]]", "[[Lec02-en#^s4]]", "[[Lec02.pdf#page=5]]", "[[Lec02-en#^s5]]"]
prereqs: ["[[Method of isoclines]]", "[[Theorem on direction field elements and integral curves]]"]
status: draft
confidence: high
time_to_answer: "5 min"
---
# Q04. The statement on the line elements of the direction field and integral curves. The method of isoclines.

> [!abstract] Answer in 30 seconds
> Theorem 1.1.3: a smooth curve $y=\varphi(x)$ is an integral curve $\Leftrightarrow$ for all $x$ it is tangent to the line element of the direction field at the point $(x,\varphi(x))$; necessity follows from the construction of the field, sufficiency from $\varphi'(x)=\operatorname{tg}\alpha=f(x,\varphi(x))$ ([[Lec02.pdf#page=4|L2, sl. 4]]). An isocline is a curve at all points of which the direction of the field is the same; its equation is $f(x,y)=c$; isoclines are used for the approximate construction of integral curves ([[Lec02.pdf#page=5|L2, sl. 5]]).

## Detailed answer

### Definitions

![[Method of isoclines#^def]]

### Theorem

![[Theorem on direction field elements and integral curves#^thm]]

### Proof

![[Theorem on direction field elements and integral curves#^proof]]

### Method

![[Method of isoclines#^algo]]

## Answer outline (what to say, in order)

1. Recall the direction field.
2. State Theorem 1.1.3 (⇔).
3. Proof: (N) from the construction of the field, (S) $\varphi'=f(x,\varphi(x))$.
4. The definition of an isocline and its equation $f(x,y)=c$.
5. How isoclines help to construct integral curves.

## What else they may ask

- An example of a direction field $y'=x^2/y^2$ with the computation of $k$ at points ([[Lec01.pdf#page=18|L1, sl. 18]]).
- The definition of an integral curve ([[Lec01.pdf#page=9|L1, sl. 9]]).

## Typical mistakes

- Do not confuse an isocline (the curve $f(x,y)=c$, [[Lec02.pdf#page=5|L2, sl. 5]]) with an integral curve (the graph of a solution, [[Lec01.pdf#page=9|L1, sl. 9]]).
- Theorem 1.1.3 is about a smooth curve of the form $y=\varphi(x)$ ([[Lec02.pdf#page=4|L2, sl. 4]]).

## Related questions

- [[Q03 Direction field]] — Direction field.
- [[Q01 First-order ODE, solution, integral curve, Cauchy problem]] — First-order ODE solved for the derivative. The notion of a solution. Integral curve, the Cauchy problem.

## Flashcards

#flashcards/ode

Theorem 1.1.3 on the line elements of the direction field?::A smooth $y=\varphi(x)$ is an integral curve ⇔ $\forall x$ it is tangent to the line element of the field at the point $(x,\varphi(x))$ ([[Lec02.pdf#page=4|L2, sl. 4]])
What is an isocline and what is its equation?::A curve at all points of which the direction of the field is the same; $y'=c$, i.e. $f(x,y)=c$ ([[Lec02.pdf#page=5|L2, sl. 5]])

## Sources

- [[Lec01.pdf#page=9|L1, sl. 9]] · [[Lec01-en#^s9|transcript Lec01, slide 9]]
- [[Lec01.pdf#page=18|L1, sl. 18]] · [[Lec01-en#^s18|transcript Lec01, slide 18]]
- [[Lec02.pdf#page=4|L2, sl. 4]] · [[Lec02-en#^s4|transcript Lec02, slide 4]]
- [[Lec02.pdf#page=5|L2, sl. 5]] · [[Lec02-en#^s5|transcript Lec02, slide 5]]

Notes: [[Method of isoclines]], [[Theorem on direction field elements and integral curves]]
