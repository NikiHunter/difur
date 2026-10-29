---
type: exam-question
id: Q01
number: 1
original: "ОДУ 1-го порядка, разрешенное относительно производной. Понятие решения. Интегральная кривая, Задача Коши."
topic: "[[First-order ODE solved for the derivative]]"
tags: [exam, ode/first-order]
sources: ["[[Lec01.pdf#page=6]]", "[[Lec01-en#^s6]]", "[[Lec01.pdf#page=7]]", "[[Lec01-en#^s7]]", "[[Lec01.pdf#page=8]]", "[[Lec01-en#^s8]]", "[[Lec01.pdf#page=9]]", "[[Lec01-en#^s9]]", "[[Lec01.pdf#page=10]]", "[[Lec01-en#^s10]]", "[[Lec01.pdf#page=11]]", "[[Lec01-en#^s11]]"]
prereqs: ["[[First-order ODE solved for the derivative]]", "[[Solution of an ODE on an interval]]", "[[Integral curve]]", "[[Cauchy problem]]", "[[Example — Cauchy problem for y′ = 2]]"]
status: draft
confidence: high
time_to_answer: "5 min"
---
# Q01. First-order ODE solved for the derivative. The notion of a solution. Integral curve, the Cauchy problem.

> [!abstract] Answer in 30 seconds
> A first-order ODE solved for the derivative is an expression $\frac{dy}{dx}=f(x,y)$, where $f:G\to\mathbb{R}$ and $G\subset\mathbb{R}^2$ is a domain ([[Lec01.pdf#page=7|L1, sl. 7]]). A solution on $(a,b)$ is a function $y(x)$ with $\exists y'$, $(x,y(x))\in G$ and $y'\equiv f(x,y)$ on $(a,b)$ ([[Lec01.pdf#page=8|L1, sl. 8]]); the graph of a solution is an integral curve ([[Lec01.pdf#page=9|L1, sl. 9]]). A solution of the Cauchy problem with initial data $(x_0,y_0)\in G$ is a solution on $(a,b)\ni x_0$ with $y(x_0)=y_0$ ([[Lec01.pdf#page=10|L1, sl. 10]]).

## Detailed answer

### Definitions

![[First-order ODE solved for the derivative#^def]]

![[Solution of an ODE on an interval#^def]]

![[Integral curve#^def]]

![[Cauchy problem#^def]]

### Example

![[Example — Cauchy problem for y′ = 2#^example]]

## Answer outline (what to say, in order)

1. The domain $G$ (an open connected set), $f:G\to\mathbb{R}$, equation (1.1.1).
2. The three conditions for a solution on $(a,b)$: differentiability, $(x,y(x))\in G$, the identity $y'\equiv f$.
3. An integral curve is the graph of a solution.
4. Cauchy problem: a solution on an interval containing $x_0$, and $y(x_0)=y_0$.
5. Example $y'=2$: $y=2x+c$; the condition $y(0)=4$ gives $c=4$.

## What else they may ask

- Remark: giving an ODE means giving $G$ and $f$ ([[Lec01.pdf#page=7|L1, sl. 7]]).
- An ODE of order $n$: $F(x,y,y',\dots,y^{(n)})=0$ ([[Lec01.pdf#page=6|L1, sl. 6]]).
- Does a solution of the Cauchy problem exist? Peano's theorem for $f\in C(G)$ ([[Lec01.pdf#page=11|L1, sl. 11]]).

## Typical mistakes

- Forgetting the condition $(x,y(x))\in G$ in the definition of a solution ([[Lec01.pdf#page=8|L1, sl. 8]]).
- In the Cauchy problem the interval of the solution must contain $x_0$ ([[Lec01.pdf#page=10|L1, sl. 10]]).

## Related questions

- [[Q02 Existence and uniqueness theorems, singular, general and particular solutions]] — Existence and uniqueness theorems (statements). Singular, general and particular solutions.
- [[Q03 Direction field]] — Direction field.
- [[Q05 Equation in symmetric form, Cauchy problem, singular point]] — First-order DE in symmetric form. Solution of the Cauchy problem. Singular point.

## Flashcards

#flashcards/ode

What is called a solution of the equation $y'=f(x,y)$ on $(a,b)$?::A function $y(x)$: $\exists y'$ on $(a,b)$, $(x,y(x))\in G$, $y'(x)\equiv f(x,y)$ on $(a,b)$ ([[Lec01.pdf#page=8|L1, sl. 8]])
What is an integral curve?::The graph of a solution $(x,y(x))$ of equation (1.1.1) on $(a,b)$ ([[Lec01.pdf#page=9|L1, sl. 9]])
What is a solution of the Cauchy problem with initial data $(x_0,y_0)$?::A solution on $(a,b)\ni x_0$ for which $y(x_0)=y_0$ ([[Lec01.pdf#page=10|L1, sl. 10]])

## Sources

- [[Lec01.pdf#page=6|L1, sl. 6]] · [[Lec01-en#^s6|transcript Lec01, slide 6]]
- [[Lec01.pdf#page=7|L1, sl. 7]] · [[Lec01-en#^s7|transcript Lec01, slide 7]]
- [[Lec01.pdf#page=8|L1, sl. 8]] · [[Lec01-en#^s8|transcript Lec01, slide 8]]
- [[Lec01.pdf#page=9|L1, sl. 9]] · [[Lec01-en#^s9|transcript Lec01, slide 9]]
- [[Lec01.pdf#page=10|L1, sl. 10]] · [[Lec01-en#^s10|transcript Lec01, slide 10]]
- [[Lec01.pdf#page=11|L1, sl. 11]] · [[Lec01-en#^s11|transcript Lec01, slide 11]]

Notes: [[First-order ODE solved for the derivative]], [[Solution of an ODE on an interval]], [[Integral curve]], [[Cauchy problem]], [[Example — Cauchy problem for y′ = 2]]
