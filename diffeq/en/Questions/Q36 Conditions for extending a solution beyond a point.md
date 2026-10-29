---
type: exam-question
id: Q36
number: 36
original: "Необходимые и достаточные условия продолжимости решения за точку."
topic: "[[Necessary and sufficient conditions for extending a solution]]"
tags: [exam, ode/extension]
sources: ["[[Lec10.pdf#page=9]]", "[[Lec10-en#^s9]]", "[[Lec10.pdf#page=10]]", "[[Lec10-en#^s10]]", "[[Lec10.pdf#page=11]]", "[[Lec10-en#^s11]]", "[[Lec10.pdf#page=12]]", "[[Lec10-en#^s12]]", "[[Lec10.pdf#page=13]]", "[[Lec10-en#^s13]]", "[[Lec10.pdf#page=14]]", "[[Lec10-en#^s14]]"]
prereqs: ["[[Extension of a solution]]", "[[Necessary and sufficient conditions for extending a solution]]"]
status: draft
confidence: medium
time_to_answer: "8 min"
---
# Q36. Necessary and sufficient conditions for extending a solution beyond a point.

> [!abstract] Answer in 30 seconds
> Theorem 2.6.1: a solution $\varphi$ on $(a,b)$ is extendable to the right beyond $b$ $\Leftrightarrow$ there exists $\lim_{t\to b-0}\varphi(t)=\beta$ and $(b,\beta)\in G$ ([[Lec10.pdf#page=10|L10, sl. 10]]). (N): the extension $\psi$ is continuous at the interior point $b$, $\beta=\psi(b)$ ([[Lec10.pdf#page=11|L10, sl. 11]]). (S): by Picard's theorem we solve the Cauchy problem with initial data $(b,\beta)$, glue $\psi=\varphi$ on $(a,b)$ and $\psi=\varphi_1$ on $[b,b_2)$, and check the integral equation ([[Lec10.pdf#page=12|L10, sl. 12]], [[Lec10.pdf#page=13|sl. 13]]).

## Detailed answer

### Definitions

![[Extension of a solution#^def]]

### Theorem

![[Necessary and sufficient conditions for extending a solution#^thm]]

### Proof

![[Necessary and sufficient conditions for extending a solution#^proof]]

### Example

![[Necessary and sufficient conditions for extending a solution#^remark]]

> [!gap] The interval for $\varphi_1$ in the gluing
> On the board the interval of the solution $\varphi_1$ and the domain of continuity of $f$ are written inaccurately ⟦A-L10P12⟧; the passage to the limit as $t\to b$ is given without explanation ([[Lec10.pdf#page=12|L10, sl. 12]], [[Lec10.pdf#page=13|sl. 13]]).

## Answer outline (what to say, in order)

1. The statement of Theorem 2.6.1.
2. (N): the limit at the point $b$ via the continuity of the extension.
3. (S): the solution of the Cauchy problem with initial data $(b,\beta)$ by Picard.
4. Gluing $\psi$ and checking the integral equation to the left and to the right of $b$.
5. Remark: when an extension is impossible.

## What else they may ask

- Remark: a solution cannot be extended if $(b,\varphi(b))$ is on the boundary of $G$ or there is no limit ([[Lec10.pdf#page=14|L10, sl. 14]]).
- The definition of an extension ([[Lec10.pdf#page=9|L10, sl. 9]]).

## Typical mistakes

- Slips and inaccuracies on the boards: $(b,b_1)$ instead of $(b,b_2)$ ⟦T-L10P13⟧, the intervals ⟦A-L10P11⟧ ([[Lec10.pdf#page=13|L10, sl. 13]], [[Lec10.pdf#page=11|sl. 11]]).
- Both conditions are needed: the existence of the limit and $(b,\beta)\in G$ ([[Lec10.pdf#page=10|L10, sl. 10]]).

## Related questions

- [[Q35 Extension of solutions]] — Extension of solutions.
- [[Q37 Theorem on existence of a complete solution]] — The theorem on the existence of a complete solution.
- [[Q26 Picard's theorem and the beginning of its proof]] — Picard's theorem and the beginning of its proof.

## Flashcards

#flashcards/ode

The criterion for extending a solution to the right beyond $b$ (Theorem 2.6.1)?::$\exists\lim_{t\to b-0}\varphi(t)=\beta$ and $(b,\beta)\in G$ ([[Lec10.pdf#page=10|L10, sl. 10]])

## Sources

- [[Lec10.pdf#page=9|L10, sl. 9]] · [[Lec10-en#^s9|transcript Lec10, slide 9]]
- [[Lec10.pdf#page=10|L10, sl. 10]] · [[Lec10-en#^s10|transcript Lec10, slide 10]]
- [[Lec10.pdf#page=11|L10, sl. 11]] · [[Lec10-en#^s11|transcript Lec10, slide 11]]
- [[Lec10.pdf#page=12|L10, sl. 12]] · [[Lec10-en#^s12|transcript Lec10, slide 12]]
- [[Lec10.pdf#page=13|L10, sl. 13]] · [[Lec10-en#^s13|transcript Lec10, slide 13]]
- [[Lec10.pdf#page=14|L10, sl. 14]] · [[Lec10-en#^s14|transcript Lec10, slide 14]]

Notes: [[Extension of a solution]], [[Necessary and sufficient conditions for extending a solution]]
