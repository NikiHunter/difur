---
type: exam-question
id: Q07
number: 7
original: "Понятия интеграла и гладкого интеграла для уравнения в симметричной форме."
topic: "[[Integral of an equation in symmetric form]]"
tags: [exam, ode/symmetric-form]
sources: ["[[Lec02.pdf#page=19]]", "[[Lec02-en#^s19]]", "[[Lec02.pdf#page=20]]", "[[Lec02-en#^s20]]", "[[Lec02.pdf#page=21]]", "[[Lec02-en#^s21]]", "[[Lec02.pdf#page=22]]", "[[Lec02-en#^s22]]", "[[Lec02.pdf#page=23]]", "[[Lec02-en#^s23]]", "[[Lec02.pdf#page=24]]", "[[Lec02-en#^s24]]", "[[Lec03.pdf#page=5]]", "[[Lec03-en#^s5]]", "[[Lec03.pdf#page=8]]", "[[Lec03-en#^s8]]"]
prereqs: ["[[Integral of an equation in symmetric form]]", "[[General integral]]", "[[Smooth integral theorem]]"]
status: draft
confidence: high
time_to_answer: "8 min"
---
# Q07. The notions of an integral and a smooth integral for an equation in symmetric form.

> [!abstract] Answer in 30 seconds
> An integral of the equation $m\,dx+n\,dy=0$ is a function $u\in C^1(G)$ for which $\begin{vmatrix}u_x&u_y\\ m&n\end{vmatrix}\equiv0$ in $G$; the integral is smooth if $|u_x|+|u_y|\neq0$ in $G$ ([[Lec02.pdf#page=19|L2, sl. 19]]). For a smooth integral and a non-singular point the equation $u(x,y)=u(x_0,y_0)$ is solvable and gives a solution of the Cauchy problem (Theorem 1.2.4) ([[Lec02.pdf#page=20|L2, sl. 20]]); $u(x,y)=c$ is the general integral, and along a solution $u(x,\varphi(x))=const$ (Theorem 1.2.5) ([[Lec02.pdf#page=24|L2, sl. 24]]).

## Detailed answer

### Definitions

![[Integral of an equation in symmetric form#^def]]

![[Integral of an equation in symmetric form#^def2]]

![[General integral#^def]]

### Theorem

![[Smooth integral theorem#^thm]]

![[General integral#^thm]]

### Proof

![[Smooth integral theorem#^proof]]

> [!gap] The proof of Theorem 1.2.5 is missing from the slides
> Only the statement is given ([[Lec02.pdf#page=24|L2, sl. 24]]).

## Answer outline (what to say, in order)

1. Definition 1.2.5: $u\in C^1(G)$ and the determinant ≡ 0.
2. Definition 1.2.6: a smooth integral.
3. Theorem 1.2.4 and its proof via the implicit function theorem.
4. The general integral and Theorem 1.2.5 (no proof on the slides).

## What else they may ask

- The integral of an equation with separated variables is smooth (Theorem 1.3.1) ([[Lec03.pdf#page=5|L3, sl. 5]]).
- The integral of an exact equation (Theorem 1.3.2) ([[Lec03.pdf#page=8|L3, sl. 8]]).

## Typical mistakes

- Smoothness means $|u_x|+|u_y|\neq0$, not just $u\in C^1$ ([[Lec02.pdf#page=19|L2, sl. 19]]).
- The proof of Theorem 1.2.4 on the boards has two slips — ⟦T-L02P21⟧ (the condition $\neq0$) and ⟦T-L02P23⟧ (a superfluous minus) ([[Lec02.pdf#page=21|L2, sl. 21]], [[Lec02.pdf#page=23|sl. 23]]).

## Related questions

- [[Q05 Equation in symmetric form, Cauchy problem, singular point]] — First-order DE in symmetric form. Solution of the Cauchy problem. Singular point.
- [[Q06 Existence and uniqueness for equations in symmetric form]] — Existence and uniqueness theorems for the solution of the Cauchy problem for a first-order DE in symmetric form.
- [[Q08 Equations with separated variables]] — Equations with separated variables.
- [[Q10 Exact equations]] — Exact equations.

## Flashcards

#flashcards/ode

What is called an integral of the equation $m\,dx+n\,dy=0$?::$u\in C^1(G)$ and $\begin{vmatrix}u_x&u_y\\ m&n\end{vmatrix}\equiv0$ in $G$ ([[Lec02.pdf#page=19|L2, sl. 19]])
When is an integral called smooth?::If $|u_x|+|u_y|\neq0$ in $G$ ([[Lec02.pdf#page=19|L2, sl. 19]])
What does Theorem 1.2.4 state?::For a smooth integral and a non-singular $(x_0,y_0)$ the equation $u(x,y)=u(x_0,y_0)$ is solvable: $y=\varphi(x)$ or $x=\psi(y)$ is a solution of the Cauchy problem ([[Lec02.pdf#page=20|L2, sl. 20]])

## Sources

- [[Lec02.pdf#page=19|L2, sl. 19]] · [[Lec02-en#^s19|transcript Lec02, slide 19]]
- [[Lec02.pdf#page=20|L2, sl. 20]] · [[Lec02-en#^s20|transcript Lec02, slide 20]]
- [[Lec02.pdf#page=21|L2, sl. 21]] · [[Lec02-en#^s21|transcript Lec02, slide 21]]
- [[Lec02.pdf#page=22|L2, sl. 22]] · [[Lec02-en#^s22|transcript Lec02, slide 22]]
- [[Lec02.pdf#page=23|L2, sl. 23]] · [[Lec02-en#^s23|transcript Lec02, slide 23]]
- [[Lec02.pdf#page=24|L2, sl. 24]] · [[Lec02-en#^s24|transcript Lec02, slide 24]]
- [[Lec03.pdf#page=5|L3, sl. 5]] · [[Lec03-en#^s5|transcript Lec03, slide 5]]
- [[Lec03.pdf#page=8|L3, sl. 8]] · [[Lec03-en#^s8|transcript Lec03, slide 8]]

Notes: [[Integral of an equation in symmetric form]], [[General integral]], [[Smooth integral theorem]]
