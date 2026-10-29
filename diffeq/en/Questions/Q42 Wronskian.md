---
type: exam-question
id: Q42
number: 42
original: "Определитель Вронского."
topic: "[[Wronskian]]"
tags: [exam, ode/linear-homogeneous]
sources: ["[[Lec12.pdf#page=6]]", "[[Lec12-en#^s6]]", "[[Lec12.pdf#page=7]]", "[[Lec12-en#^s7]]", "[[Lec12.pdf#page=8]]", "[[Lec12-en#^s8]]", "[[Lec15.pdf#page=12]]", "[[Lec15-en#^s12]]", "[[Lec16.pdf#page=13]]", "[[Lec16-en#^s13]]"]
prereqs: ["[[Linear dependence of functions]]", "[[Wronskian]]"]
status: draft
confidence: high
time_to_answer: "3 min"
---
# Q42. The Wronski determinant.

> [!abstract] Answer in 30 seconds
> For $n$ solutions $x_1,\dots,x_n$ of an HLDE-$n$ the Wronskian is the scalar function $\mathcal W(t)$, the determinant of the matrix whose first row is $x_1(t),\dots,x_n(t)$ and whose next rows are their derivatives up to order $n-1$ ([[Lec12.pdf#page=7|L12, sl. 7]]). The Wronskian is used to test the linear dependence of solutions (Theorem 3.2.2) ([[Lec12.pdf#page=8|L12, sl. 8]]).

## Detailed answer

### Definitions

![[Linear dependence of functions#^def]]

![[Wronskian#^def]]

## Answer outline (what to say, in order)

1. Linear dependence and independence of functions on $(a,b)$.
2. Definition 3.2.1 of the Wronskian.
3. Why: the criterion of linear dependence of solutions (Theorem 3.2.2).

## What else they may ask

- Do not confuse it with the determinant $W(t)$ of a system of solutions of a linear system — “Do not confuse!!!” ([[Lec15.pdf#page=12|L15, sl. 12]]).
- Liouville's formula for the Wronskian of an HLDE-$n$ ([[Lec16.pdf#page=13|L16, sl. 13]]).

## Typical mistakes

- The rows of the Wronskian contain derivatives up to order $(n-1)$, not up to order $n$ ([[Lec12.pdf#page=7|L12, sl. 7]]).
- Linear dependence is the existence of a set $c_i$ with $|c_1|+\dots+|c_n|\neq0$ ([[Lec12.pdf#page=6|L12, sl. 6]]).

## Related questions

- [[Q43 Theorem on properties of the Wronskian]] — The theorem on the properties of the Wronski determinant.
- [[Q44 Fundamental system of solutions and the theorem on its existence]] — Fundamental system of solutions. The theorem on the existence of an FSS.
- [[Q63 Ostrogradsky–Liouville formula]] — The Ostrogradsky–Liouville formula.

## Flashcards

#flashcards/ode

The Wronski determinant of $n$ solutions of an HLDE-$n$?::$\mathcal W(t)=\det$ of the matrix with rows $(x_1,\dots,x_n)$, $(x_1',\dots,x_n')$, …, $(x_1^{(n-1)},\dots,x_n^{(n-1)})$ ([[Lec12.pdf#page=7|L12, sl. 7]])

## Sources

- [[Lec12.pdf#page=6|L12, sl. 6]] · [[Lec12-en#^s6|transcript Lec12, slide 6]]
- [[Lec12.pdf#page=7|L12, sl. 7]] · [[Lec12-en#^s7|transcript Lec12, slide 7]]
- [[Lec12.pdf#page=8|L12, sl. 8]] · [[Lec12-en#^s8|transcript Lec12, slide 8]]
- [[Lec15.pdf#page=12|L15, sl. 12]] · [[Lec15-en#^s12|transcript Lec15, slide 12]]
- [[Lec16.pdf#page=13|L16, sl. 13]] · [[Lec16-en#^s13|transcript Lec16, slide 13]]

Notes: [[Linear dependence of functions]], [[Wronskian]]
