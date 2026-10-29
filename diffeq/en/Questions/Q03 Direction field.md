---
type: exam-question
id: Q03
number: 3
original: "Поле направлений."
topic: "[[Direction field]]"
tags: [exam, ode/first-order]
sources: ["[[Lec01.pdf#page=15]]", "[[Lec01-en#^s15]]", "[[Lec01.pdf#page=16]]", "[[Lec01-en#^s16]]", "[[Lec01.pdf#page=17]]", "[[Lec01-en#^s17]]", "[[Lec01.pdf#page=18]]", "[[Lec01-en#^s18]]", "[[Lec01.pdf#page=19]]", "[[Lec01-en#^s19]]", "[[Lec02.pdf#page=4]]", "[[Lec02-en#^s4]]", "[[Lec02.pdf#page=5]]", "[[Lec02-en#^s5]]"]
prereqs: ["[[Direction field]]", "[[Example — direction field of y′ = x²∕y²]]"]
status: draft
confidence: high
time_to_answer: "4 min"
---
# Q03. Direction field.

> [!abstract] Answer in 30 seconds
> If $y=y(x)$ is a solution of $y'=f(x,y)$, then the integral curve has at each point $(x,y(x))$ a tangent with slope $k=f(x,y(x))$ ([[Lec01.pdf#page=15|L1, sl. 15]]). Drawing through the nodes of a rectangular grid in $G$ short segments with slope $k=f(x,y)$, we get a picture of the direction field; for a dense grid it gives a complete picture of the behaviour of the integral curves ([[Lec01.pdf#page=17|L1, sl. 17]]).

## Detailed answer

### Definitions

![[Direction field#^def]]

### Example

![[Example — direction field of y′ = x²∕y²#^example]]

## Answer outline (what to say, in order)

1. The tangent to an integral curve: $k=f(x,y(x))$.
2. A segment at each point $G$ with slope $k$ is a line element of the field.
3. A grid and the picture of the field; a dense grid gives the picture of the integral curves.
4. The example $y'=x^2/y^2$: the values of $k$ at points, vertical tangents at $y=0$, an asymptote.

## What else they may ask

- Statement 1.1.3 on the line elements of the field and integral curves — Q4 ([[Lec02.pdf#page=4|L2, sl. 4]]).
- Isoclines $f(x,y)=c$ for an approximate construction — Q4 ([[Lec02.pdf#page=5|L2, sl. 5]]).

## Typical mistakes

- A slip on slide 19: at $y=0$ the tangents are vertical, i.e. perpendicular to the $0x$ axis, not to $0y$ ⟦T-L01P19⟧ ([[Lec01.pdf#page=19|L1, sl. 19]]).
- The slope of the line element at a point is the value of $f$ at that point: $y'(x_0)=f(x_0,y_0)=k$ ([[Lec01.pdf#page=16|L1, sl. 16]]).

## Related questions

- [[Q04 Direction field elements and integral curves, method of isoclines]] — The statement on the line elements of the direction field and integral curves. The method of isoclines.
- [[Q01 First-order ODE, solution, integral curve, Cauchy problem]] — First-order ODE solved for the derivative. The notion of a solution. Integral curve, the Cauchy problem.

## Flashcards

#flashcards/ode

What is the slope of the tangent to an integral curve at the point $(x,y(x))$?::$k=\frac{dy}{dx}=f(x,y(x))$ ([[Lec01.pdf#page=15|L1, sl. 15]])
How is a picture of the direction field obtained?::Through the nodes of a rectangular grid in $G$ one draws segments with slope $k=f(x,y)$ ([[Lec01.pdf#page=17|L1, sl. 17]])

## Sources

- [[Lec01.pdf#page=15|L1, sl. 15]] · [[Lec01-en#^s15|transcript Lec01, slide 15]]
- [[Lec01.pdf#page=16|L1, sl. 16]] · [[Lec01-en#^s16|transcript Lec01, slide 16]]
- [[Lec01.pdf#page=17|L1, sl. 17]] · [[Lec01-en#^s17|transcript Lec01, slide 17]]
- [[Lec01.pdf#page=18|L1, sl. 18]] · [[Lec01-en#^s18|transcript Lec01, slide 18]]
- [[Lec01.pdf#page=19|L1, sl. 19]] · [[Lec01-en#^s19|transcript Lec01, slide 19]]
- [[Lec02.pdf#page=4|L2, sl. 4]] · [[Lec02-en#^s4|transcript Lec02, slide 4]]
- [[Lec02.pdf#page=5|L2, sl. 5]] · [[Lec02-en#^s5|transcript Lec02, slide 5]]

Notes: [[Direction field]], [[Example — direction field of y′ = x²∕y²]]
