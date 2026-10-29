---
type: exam-question
id: Q63
number: 63
original: "Формула Остроградского-Лиувилля."
topic: "[[Ostrogradsky–Liouville formula]]"
tags: [exam, ode/liouville]
sources: ["[[Lec15.pdf#page=11]]", "[[Lec15-en#^s11]]", "[[Lec16.pdf#page=4]]", "[[Lec16-en#^s4]]", "[[Lec16.pdf#page=5]]", "[[Lec16-en#^s5]]", "[[Lec16.pdf#page=6]]", "[[Lec16-en#^s6]]", "[[Lec16.pdf#page=7]]", "[[Lec16-en#^s7]]", "[[Lec16.pdf#page=8]]", "[[Lec16-en#^s8]]", "[[Lec16.pdf#page=9]]", "[[Lec16-en#^s9]]", "[[Lec16.pdf#page=10]]", "[[Lec16-en#^s10]]", "[[Lec16.pdf#page=11]]", "[[Lec16-en#^s11]]", "[[Lec16.pdf#page=12]]", "[[Lec16-en#^s12]]", "[[Lec16.pdf#page=13]]", "[[Lec16-en#^s13]]", "[[Lec16.pdf#page=14]]", "[[Lec16-en#^s14]]"]
prereqs: ["[[Trace of a matrix]]", "[[Determinant of solutions of a homogeneous linear system]]", "[[Ostrogradsky–Liouville formula]]"]
status: draft
confidence: medium
time_to_answer: "8 min"
---
# Q63. The Ostrogradsky–Liouville formula.

> [!abstract] Answer in 30 seconds
> For $n$ solutions of the system $\frac{dx}{dt}=\mathbb{P}(t)x$, $W(t)=\det(\varphi_1\ \dots\ \varphi_n)$ and $\mathrm{Sp}\,\mathbb{P}=p_{11}+\dots+p_{nn}$ ([[Lec16.pdf#page=4|L16, sl. 4]]): $W(t)=W(t_0)e^{\int_{t_0}^t\mathrm{Tr}\,\mathbb{P}(\tau)d\tau}$ (Theorem 4.5.1; on the slide the upper limit is $t_1$ ⟦T-L16P05⟧) ([[Lec16.pdf#page=5|L16, sl. 5]]). By Lemma 4.5.1, $W'$ is a sum of $n$ determinants; in the $k$-th one, subtracting rows leaves $p_{kk}W$, whence $W'=(\mathrm{Sp}\,\mathbb{P})W$ ([[Lec16.pdf#page=8|L16, sl. 8]], [[Lec16.pdf#page=10|sl. 10]]); for an HLDE-$n$ $\mathrm{Sp}\,\mathbb{P}=-p_1$ and $\mathcal W(t)=\mathcal W(t_0)e^{-\int_{t_0}^tp_1dt}$ ([[Lec16.pdf#page=13|L16, sl. 13]], [[Lec16.pdf#page=14|sl. 14]]).

## Detailed answer

### Definitions

![[Trace of a matrix#^def]]

![[Determinant of solutions of a homogeneous linear system#^def]]

### Theorem

![[Ostrogradsky–Liouville formula#^thm]]

![[Ostrogradsky–Liouville formula#^cor]]

### Proof

![[Ostrogradsky–Liouville formula#^proof]]

> [!gap] Division by $W$
> The step $\frac{dW}{W}=\mathrm{Sp}\,\mathbb{P}\,dt$ assumes $W\neq0$; the case $W\equiv0$ is mentioned only in the remark ([[Lec16.pdf#page=10|L16, sl. 10]], [[Lec16.pdf#page=11|sl. 11]]).

## Answer outline (what to say, in order)

1. The system, the solutions, $W(t)$, the trace $\mathrm{Sp}\,\mathbb{P}$.
2. The statement of Theorem 4.5.1.
3. Lemma 4.5.1: $W'$ is a sum of $n$ determinants.
4. The first determinant: the row $\dot\varphi_{1j}=\sum_kp_{1k}\varphi_{kj}$, subtracting rows ⇒ $p_{11}W$.
5. $W'=(\mathrm{Sp}\,\mathbb{P})W$ ⇒ the formula.
6. The special case of an HLDE-$n$: $\mathrm{Sp}\,\mathbb{P}=-p_1$.

## What else they may ask

- The lemma on differentiating a determinant — Q62 ([[Lec16.pdf#page=6|L16, sl. 6]]).
- Remark: if the solutions are linearly dependent, $W(t_0)=0\Leftrightarrow W\equiv0$ ([[Lec16.pdf#page=11|L16, sl. 11]]).

## Typical mistakes

- The factor of the $n$-th row is $(-p_{1n})$; the board has the slip $(-p_n)$ ⟦T-L16P09⟧ ([[Lec16.pdf#page=9|L16, sl. 9]]).
- The header of the §5 slides says “Ch. 3”, although this is Chapter 4 on systems ⟦S-L16P04⟧ ([[Lec16.pdf#page=4|L16, sl. 4]]).

## Related questions

- [[Q62 Lemma on differentiating a determinant]] — The lemma on differentiating a determinant.
- [[Q58 Theorem on properties of the fundamental matrix]] — The theorem on the properties of a fundamental matrix.
- [[Q42 Wronskian]] — The Wronski determinant.

## Flashcards

#flashcards/ode

The Ostrogradsky–Liouville formula?::$W(t)=W(t_0)e^{\int_{t_0}^t\mathrm{Sp}\,\mathbb{P}(\tau)d\tau}$ ([[Lec16.pdf#page=11|L16, sl. 11]])
Liouville's formula for an HLDE-$n$?::$\mathcal W(t)=\mathcal W(t_0)e^{-\int_{t_0}^tp_1dt}$, since $\mathrm{Sp}\,\mathbb{P}=-p_1$ ([[Lec16.pdf#page=13|L16, sl. 13]], [[Lec16.pdf#page=14|sl. 14]])

## Sources

- [[Lec15.pdf#page=11|L15, sl. 11]] · [[Lec15-en#^s11|transcript Lec15, slide 11]]
- [[Lec16.pdf#page=4|L16, sl. 4]] · [[Lec16-en#^s4|transcript Lec16, slide 4]]
- [[Lec16.pdf#page=5|L16, sl. 5]] · [[Lec16-en#^s5|transcript Lec16, slide 5]]
- [[Lec16.pdf#page=6|L16, sl. 6]] · [[Lec16-en#^s6|transcript Lec16, slide 6]]
- [[Lec16.pdf#page=7|L16, sl. 7]] · [[Lec16-en#^s7|transcript Lec16, slide 7]]
- [[Lec16.pdf#page=8|L16, sl. 8]] · [[Lec16-en#^s8|transcript Lec16, slide 8]]
- [[Lec16.pdf#page=9|L16, sl. 9]] · [[Lec16-en#^s9|transcript Lec16, slide 9]]
- [[Lec16.pdf#page=10|L16, sl. 10]] · [[Lec16-en#^s10|transcript Lec16, slide 10]]
- [[Lec16.pdf#page=11|L16, sl. 11]] · [[Lec16-en#^s11|transcript Lec16, slide 11]]
- [[Lec16.pdf#page=12|L16, sl. 12]] · [[Lec16-en#^s12|transcript Lec16, slide 12]]
- [[Lec16.pdf#page=13|L16, sl. 13]] · [[Lec16-en#^s13|transcript Lec16, slide 13]]
- [[Lec16.pdf#page=14|L16, sl. 14]] · [[Lec16-en#^s14|transcript Lec16, slide 14]]

Notes: [[Trace of a matrix]], [[Determinant of solutions of a homogeneous linear system]], [[Ostrogradsky–Liouville formula]]
