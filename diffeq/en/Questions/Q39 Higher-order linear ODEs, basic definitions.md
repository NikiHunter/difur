---
type: exam-question
id: Q39
number: 39
original: "Линейные ДУ высших порядков. Основные определения."
topic: "[[Linear ODE of order n]]"
tags: [exam, ode/linear-n]
sources: ["[[Lec11b.pdf#page=5]]", "[[Lec11b-en#^s5]]", "[[Lec11b.pdf#page=6]]", "[[Lec11b-en#^s6]]", "[[Lec11b.pdf#page=7]]", "[[Lec11b-en#^s7]]", "[[Lec11b.pdf#page=8]]", "[[Lec11b-en#^s8]]", "[[Lec12.pdf#page=4]]", "[[Lec12-en#^s4]]", "[[Lec14.pdf#page=4]]", "[[Lec14-en#^s4]]"]
prereqs: ["[[Linear ODE of order n]]", "[[Cauchy problem for an LDE-n]]", "[[Homogeneous linear equation of order n]]", "[[Inhomogeneous linear equation of order n]]", "[[Example — LDE-3]]"]
status: draft
confidence: high
time_to_answer: "4 min"
---
# Q39. Linear DEs of higher orders. Basic definitions.

> [!abstract] Answer in 30 seconds
> An LDE-$n$ is $x^{(n)}+p_1(t)x^{(n-1)}+\dots+p_n(t)x=q(t)$ with given $p_i$; a solution on $(\alpha,\beta)$ is a function $\varphi\in C^n$ that turns the equation into an identity, with $(t,\varphi(t))\in G=(\alpha,\beta)\times\mathbb{R}$ ([[Lec11b.pdf#page=5|L11b, sl. 5]]). Cauchy problem: we fix $t_0\in(a,b)$ and $n$ numbers $x_0,x_0',\dots,x_0^{(n-1)}$ and require $\varphi^{(k)}(t_0)=x_0^{(k)}$, $k=0,\dots,n-1$ ([[Lec11b.pdf#page=7|L11b, sl. 7]]). For $q\equiv0$ the equation is homogeneous (HLDE-$n$) ([[Lec12.pdf#page=4|L12, sl. 4]]).

## Detailed answer

### Definitions

![[Linear ODE of order n#^def]]

![[Linear ODE of order n#^def2]]

![[Cauchy problem for an LDE-n#^def]]

![[Homogeneous linear equation of order n#^def]]

![[Inhomogeneous linear equation of order n#^def]]

### Example

![[Example — LDE-3#^example]]

## Answer outline (what to say, in order)

1. Definition 3.1.1 of an LDE-$n$.
2. Definition 3.1.2 of a solution; $G$ is a vertical strip.
3. Definition 3.1.3 of the Cauchy problem ($n$ initial numbers).
4. Homogeneous and inhomogeneous equations, the operator $L$.
5. An example of an LDE-3.

## What else they may ask

- Existence and uniqueness theorem 3.1.1 — Q40 ([[Lec11b.pdf#page=8|L11b, sl. 8]]).
- The difference from a general ODE: $G=(\alpha,\beta)\times\mathbb{R}$, not an arbitrary domain ([[Lec11b.pdf#page=6|L11b, sl. 6]]).

## Typical mistakes

- On the slide the intervals $[a,b]$, $(\alpha,\beta)$, $(a,b)$ are not consistent, and nothing is said about the continuity of $q$ ⟦M-L11bP05⟧ ([[Lec11b.pdf#page=5|L11b, sl. 5]]).
- In the Cauchy problem there are $n$ initial numbers (highlighted with “!” on the slide); the misprint $x_0^{(n_1)}$ instead of $x_0^{(n-1)}$ ⟦T-L11bP07⟧ ([[Lec11b.pdf#page=7|L11b, sl. 7]]).

## Related questions

- [[Q40 Existence and uniqueness theorem for LDE-n]] — Existence and uniqueness theorem for an LDE-n.
- [[Q41 Properties of the operator L]] — Properties of the operator generating homogeneous linear equations of order n.
- [[Q50 General solution of an ILDE-n]] — General solution of an inhomogeneous linear differential equation of order n.

## Flashcards

#flashcards/ode

A solution of an LDE-$n$ on $(\alpha,\beta)$ (Def. 3.1.2)?::$\varphi\in C^n((\alpha,\beta))$, the identity $\varphi^{(n)}+p_1\varphi^{(n-1)}+\dots+p_n\varphi\equiv q$, $(t,\varphi(t))\in(\alpha,\beta)\times\mathbb{R}$ ([[Lec11b.pdf#page=5|L11b, sl. 5]])
Initial data of the Cauchy problem for an LDE-$n$?::$t_0\in(a,b)$ and $n$ numbers $x_0,\dots,x_0^{(n-1)}$: $\varphi^{(k)}(t_0)=x_0^{(k)}$ ([[Lec11b.pdf#page=7|L11b, sl. 7]])

## Sources

- [[Lec11b.pdf#page=5|L11b, sl. 5]] · [[Lec11b-en#^s5|transcript Lec11b, slide 5]]
- [[Lec11b.pdf#page=6|L11b, sl. 6]] · [[Lec11b-en#^s6|transcript Lec11b, slide 6]]
- [[Lec11b.pdf#page=7|L11b, sl. 7]] · [[Lec11b-en#^s7|transcript Lec11b, slide 7]]
- [[Lec11b.pdf#page=8|L11b, sl. 8]] · [[Lec11b-en#^s8|transcript Lec11b, slide 8]]
- [[Lec12.pdf#page=4|L12, sl. 4]] · [[Lec12-en#^s4|transcript Lec12, slide 4]]
- [[Lec14.pdf#page=4|L14, sl. 4]] · [[Lec14-en#^s4|transcript Lec14, slide 4]]

Notes: [[Linear ODE of order n]], [[Cauchy problem for an LDE-n]], [[Homogeneous linear equation of order n]], [[Inhomogeneous linear equation of order n]], [[Example — LDE-3]]
