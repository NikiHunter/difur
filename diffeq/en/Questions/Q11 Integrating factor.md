---
type: exam-question
id: Q11
number: 11
original: "Интегрирующий множитель. Теорема о существовании интегрирующего множителя."
topic: "[[Integrating factor]]"
tags: [exam, ode/first-order-methods]
sources: ["[[Lec03.pdf#page=14]]", "[[Lec03-en#^s14]]", "[[Lec03.pdf#page=15]]", "[[Lec03-en#^s15]]", "[[Lec03.pdf#page=16]]", "[[Lec03-en#^s16]]", "[[Lec03.pdf#page=17]]", "[[Lec03-en#^s17]]", "[[Lec03.pdf#page=18]]", "[[Lec03-en#^s18]]", "[[Lec03.pdf#page=19]]", "[[Lec03-en#^s19]]", "[[Lec03.pdf#page=20]]", "[[Lec03-en#^s20]]"]
prereqs: ["[[Integrating factor]]", "[[Theorem on existence of an integrating factor]]", "[[Integrating factor method]]"]
status: draft
confidence: high
time_to_answer: "10 min"
---
# Q11. Integrating factor. The theorem on the existence of an integrating factor.

> [!abstract] Answer in 30 seconds
> $\mu(x,y)$ is an integrating factor if $\mu\in C^1(G)$, $\mu\neq0$ and $\mu m\,dx+\mu n\,dy=0$ is an exact equation ([[Lec03.pdf#page=15|L3, sl. 15]]). Theorem 1.3.4: for $w\in C^1(G)$ a factor of the form $\mu(w(x,y))$ exists $\Leftrightarrow$ $\frac{m w_y-n w_x}{n_x-m_y}$ depends only on $w$ ([[Lec03.pdf#page=16|L3, sl. 16]]); then $\mu=e^{\int f(w)dw}$, $f=\frac{n_x-m_y}{m w_y-n w_x}$ ⟦M-L03P18⟧; for $w=x$ and $w=y$ one gets $\mu(x)$ and $\mu(y)$ ([[Lec03.pdf#page=20|L3, sl. 20]]).

## Detailed answer

### Definitions

![[Integrating factor#^def]]

### Theorem

![[Theorem on existence of an integrating factor#^thm]]

### Proof

![[Theorem on existence of an integrating factor#^proof]]

### Method

![[Integrating factor method#^algo]]

## Answer outline (what to say, in order)

1. Definition 1.3.2.
2. Theorem 1.3.4 (⇔).
3. (N): the condition $\partial(\mu m)/\partial y=\partial(\mu n)/\partial x$ and the chain rule ⇒ $\frac1\mu\frac{d\mu}{dw}$ is a function of $w$.
4. (S): $\mu=e^{\int f dw}$, checking the three properties.
5. Special cases $\mu(x)$, $\mu(y)$.

## What else they may ask

- Why $\mu(w)\in C^1(G)$ and $\mu\neq0$ ([[Lec03.pdf#page=19|L3, sl. 19]]).
- After multiplying by $\mu$ — the formulas for exact equations, Q10 ([[Lec03.pdf#page=14|L3, sl. 14]]).

## Typical mistakes

- In the sufficiency part the board defines $f(w)$ by an “upside-down” fraction ⟦M-L03P18⟧ — take $f=\frac{n_x-m_y}{m w_y-n w_x}$ ([[Lec03.pdf#page=18|L3, sl. 18]]).
- In the case $w=x$ the denominator equals $-n$, in the case $w=y$ it is $m$ ([[Lec03.pdf#page=20|L3, sl. 20]]).

## Related questions

- [[Q10 Exact equations]] — Exact equations.
- [[Q07 Integral and smooth integral]] — The notions of an integral and a smooth integral for an equation in symmetric form.

## Flashcards

#flashcards/ode

Definition of an integrating factor?::$\mu\in C^1(G)$, $\mu\neq0$ and $\mu m\,dx+\mu n\,dy=0$ is an exact equation ([[Lec03.pdf#page=15|L3, sl. 15]])
When does an integrating factor $\mu(x)$ exist?::When $\frac{n_x-m_y}{-n}=f(x)$ depends only on $x$; then $\mu=e^{\int f(x)dx}$ ([[Lec03.pdf#page=20|L3, sl. 20]])

## Sources

- [[Lec03.pdf#page=14|L3, sl. 14]] · [[Lec03-en#^s14|transcript Lec03, slide 14]]
- [[Lec03.pdf#page=15|L3, sl. 15]] · [[Lec03-en#^s15|transcript Lec03, slide 15]]
- [[Lec03.pdf#page=16|L3, sl. 16]] · [[Lec03-en#^s16|transcript Lec03, slide 16]]
- [[Lec03.pdf#page=17|L3, sl. 17]] · [[Lec03-en#^s17|transcript Lec03, slide 17]]
- [[Lec03.pdf#page=18|L3, sl. 18]] · [[Lec03-en#^s18|transcript Lec03, slide 18]]
- [[Lec03.pdf#page=19|L3, sl. 19]] · [[Lec03-en#^s19|transcript Lec03, slide 19]]
- [[Lec03.pdf#page=20|L3, sl. 20]] · [[Lec03-en#^s20|transcript Lec03, slide 20]]

Notes: [[Integrating factor]], [[Theorem on existence of an integrating factor]], [[Integrating factor method]]
