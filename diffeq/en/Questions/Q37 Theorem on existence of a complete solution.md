---
type: exam-question
id: Q37
number: 37
original: "Теорема о существовании полного решения."
topic: "[[Theorem on existence of a complete solution]]"
tags: [exam, ode/extension]
sources: ["[[Lec10.pdf#page=4]]", "[[Lec10-en#^s4]]", "[[Lec11a.pdf#page=4]]", "[[Lec11a-en#^s4]]", "[[Lec11a.pdf#page=5]]", "[[Lec11a-en#^s5]]", "[[Lec11a.pdf#page=6]]", "[[Lec11a-en#^s6]]", "[[Lec11a.pdf#page=7]]", "[[Lec11a-en#^s7]]"]
prereqs: ["[[Complete solution]]", "[[Theorem on existence of a complete solution]]"]
status: draft
confidence: medium
time_to_answer: "5 min"
---
# Q37. The theorem on the existence of a complete solution.

> [!abstract] Answer in 30 seconds
> Theorem 2.6.2: for every $(t_0,x_0)\in G$ there exists a unique complete solution of the Cauchy problem ([[Lec11a.pdf#page=4|L11a, sl. 4]]). Existence: by Picard's theorem there is a solution on $[t_0-h,t_0+h]$; we extend it to the right and to the left as long as possible ([[Lec11a.pdf#page=5|L11a, sl. 5]]). Uniqueness: if $\tilde b>b$, then by uniqueness $\tilde\varphi=\varphi$ on $[t_0,b)$, and $\tilde\varphi$ extends the complete $\varphi$ — a contradiction; hence $\tilde b=b$ and $\tilde\varphi=\varphi$ ([[Lec11a.pdf#page=6|L11a, sl. 6]]).

## Detailed answer

### Definitions

![[Complete solution#^def]]

### Theorem

![[Theorem on existence of a complete solution#^thm]]

### Proof

![[Theorem on existence of a complete solution#^proof]]

> [!gap] The extension process
> The step “extend this solution to the right and to the left as long as possible” is not justified; the conditions on $f$ are not repeated in the statement ([[Lec11a.pdf#page=5|L11a, sl. 5]]).

## Answer outline (what to say, in order)

1. The definition of a complete solution.
2. The statement of Theorem 2.6.2.
3. Existence: Picard + extension.
4. Uniqueness by contradiction: $\tilde b>b$ ⇒ an extension of a complete solution.

## What else they may ask

- A complete solution and a compact set — Q38 ([[Lec11a.pdf#page=7|L11a, sl. 7]]).
- Uniqueness theorem 2.5.1 ([[Lec10.pdf#page=4|L10, sl. 4]]).

## Typical mistakes

- Uniqueness relies on $G$ being a uniqueness domain ([[Lec11a.pdf#page=6|L11a, sl. 6]]).

## Related questions

- [[Q35 Extension of solutions]] — Extension of solutions.
- [[Q36 Conditions for extending a solution beyond a point]] — Necessary and sufficient conditions for extending a solution beyond a point.
- [[Q38 Theorem on a complete solution and a compact set]] — The theorem on a complete solution and a compact set.

## Flashcards

#flashcards/ode

Theorem 2.6.2?::For every $(t_0,x_0)\in G$ there exists a unique complete solution of the Cauchy problem ([[Lec11a.pdf#page=4|L11a, sl. 4]])

## Sources

- [[Lec10.pdf#page=4|L10, sl. 4]] · [[Lec10-en#^s4|transcript Lec10, slide 4]]
- [[Lec11a.pdf#page=4|L11a, sl. 4]] · [[Lec11a-en#^s4|transcript Lec11a, slide 4]]
- [[Lec11a.pdf#page=5|L11a, sl. 5]] · [[Lec11a-en#^s5|transcript Lec11a, slide 5]]
- [[Lec11a.pdf#page=6|L11a, sl. 6]] · [[Lec11a-en#^s6|transcript Lec11a, slide 6]]
- [[Lec11a.pdf#page=7|L11a, sl. 7]] · [[Lec11a-en#^s7|transcript Lec11a, slide 7]]

Notes: [[Complete solution]], [[Theorem on existence of a complete solution]]
