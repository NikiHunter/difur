---
type: exam-question
id: Q22
number: 22
original: "Векторная запись нормальной системы. Векторные и матричные нормы. Непрерывность, дифференцируемость и интегрируемость вектор-функций."
topic: "[[Vector form of a normal system]]"
tags: [exam, ode/normal-systems]
sources: ["[[Lec06.pdf#page=10]]", "[[Lec06-en#^s10]]", "[[Lec06.pdf#page=11]]", "[[Lec06-en#^s11]]", "[[Lec06.pdf#page=12]]", "[[Lec06-en#^s12]]", "[[Lec06.pdf#page=13]]", "[[Lec06-en#^s13]]", "[[Lec06.pdf#page=14]]", "[[Lec06-en#^s14]]", "[[Lec06.pdf#page=15]]", "[[Lec06-en#^s15]]", "[[Lec06.pdf#page=16]]", "[[Lec06-en#^s16]]", "[[Lec07.pdf#page=4]]", "[[Lec07-en#^s4]]", "[[Lec07.pdf#page=8]]", "[[Lec07-en#^s8]]"]
prereqs: ["[[Vector form of a normal system]]", "[[Vector norms]]", "[[Matrix norm]]", "[[Continuity, differentiability and integrability of vector functions]]", "[[Solution of a normal system]]", "[[Cauchy problem for a normal system]]"]
status: draft
confidence: high
time_to_answer: "8 min"
---
# Q22. Vector form of a normal system. Vector and matrix norms. Continuity, differentiability and integrability of vector functions.

> [!abstract] Answer in 30 seconds
> For $x=(x_1,\dots,x_m)^T$ and $f=(f_1,\dots,f_m)^T:G\to\mathbb{R}^m$ the normal system is written as $\frac{dx}{dt}=f(t,x)$ ([[Lec06.pdf#page=14|L6, sl. 14]]). Norms: $\|x\|=\sqrt{\sum x_i^2}$, $|x|=\max|x_i|$, $\frac1{\sqrt m}\|x\|\le|x|\le\|x\|$ ([[Lec06.pdf#page=10|L6, sl. 10]]); for matrices $\|\mathbb{A}\|=\max|a_{ij}|$, and for $\mathbb{C}=\mathbb{AB}$ the estimate $|c_{ij}|\le n\|\mathbb{A}\|\|\mathbb{B}\|$ holds ([[Lec06.pdf#page=12|L6, sl. 12]]). A vector function is continuous (differentiable) if all its components are; the derivative and the integral are taken componentwise ([[Lec06.pdf#page=13|L6, sl. 13]]).

## Detailed answer

### Definitions

![[Vector form of a normal system#^def]]

![[Vector norms#^def]]

![[Matrix norm#^def]]

![[Continuity, differentiability and integrability of vector functions#^def]]

![[Solution of a normal system#^def2]]

![[Cauchy problem for a normal system#^def]]

### Theorem

![[Vector norms#^thm]]

![[Matrix norm#^thm]]

### Proof

![[Vector norms#^proof]]

## Answer outline (what to say, in order)

1. The vectors $x$, $f$ and the form $x'=f(t,x)$.
2. Two norms of a vector and the inequality between them (with a proof).
3. The norm of a matrix and the estimate of the entries of a product.
4. Componentwise continuity, derivative and integral.
5. A solution and the Cauchy problem in vector form.

## What else they may ask

- Where the norms are used: the Lipschitz condition $|f(t,x^1)-f(t,x^2)|\le L|x^1-x^2|$ ([[Lec07.pdf#page=4|L7, sl. 4]]).
- The norm of the Jacobian matrix in Theorem 2.3.1 ([[Lec07.pdf#page=8|L7, sl. 8]]).

## Typical mistakes

- Do not mix up the sides of the inequality: $|x|$ is not larger than the Euclidean norm, $\|x\|\le\sqrt m|x|$ ([[Lec06.pdf#page=11|L6, sl. 11]]).
- The factor $n$ in the estimate $|c_{ij}|$ is the number of terms, the common size of $\mathbb{A}_{m\times n}$ and $\mathbb{B}_{n\times k}$ ([[Lec06.pdf#page=12|L6, sl. 12]]).

## Related questions

- [[Q20 Normal systems and their relation to ODEs of order m]] — Normal systems. Basic definitions. The relation between an ODE of order m and a normal system.
- [[Q23 Lipschitz condition and local Lipschitz condition]] — The Lipschitz condition. The local Lipschitz condition.

## Flashcards

#flashcards/ode

The inequality between the norms of a vector?::$\frac1{\sqrt m}\|x\|\le|x|\le\|x\|$, where $|x|=\max|x_i|$ ([[Lec06.pdf#page=10|L6, sl. 10]])
The norm of a matrix and the estimate of the entries of a product?::$\|\mathbb{A}\|=\max|a_{ij}|$; $|c_{ij}|\le n\|\mathbb{A}\|\|\mathbb{B}\|$ ([[Lec06.pdf#page=12|L6, sl. 12]])

## Sources

- [[Lec06.pdf#page=10|L6, sl. 10]] · [[Lec06-en#^s10|transcript Lec06, slide 10]]
- [[Lec06.pdf#page=11|L6, sl. 11]] · [[Lec06-en#^s11|transcript Lec06, slide 11]]
- [[Lec06.pdf#page=12|L6, sl. 12]] · [[Lec06-en#^s12|transcript Lec06, slide 12]]
- [[Lec06.pdf#page=13|L6, sl. 13]] · [[Lec06-en#^s13|transcript Lec06, slide 13]]
- [[Lec06.pdf#page=14|L6, sl. 14]] · [[Lec06-en#^s14|transcript Lec06, slide 14]]
- [[Lec06.pdf#page=15|L6, sl. 15]] · [[Lec06-en#^s15|transcript Lec06, slide 15]]
- [[Lec06.pdf#page=16|L6, sl. 16]] · [[Lec06-en#^s16|transcript Lec06, slide 16]]
- [[Lec07.pdf#page=4|L7, sl. 4]] · [[Lec07-en#^s4|transcript Lec07, slide 4]]
- [[Lec07.pdf#page=8|L7, sl. 8]] · [[Lec07-en#^s8|transcript Lec07, slide 8]]

Notes: [[Vector form of a normal system]], [[Vector norms]], [[Matrix norm]], [[Continuity, differentiability and integrability of vector functions]], [[Solution of a normal system]], [[Cauchy problem for a normal system]]
