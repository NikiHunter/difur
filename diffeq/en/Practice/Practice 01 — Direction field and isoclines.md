---
type: practice
id: practice-01
tags: [practice, added-by-claude, ode/first-order]
added_by: claude
status: checked-with-sympy
---
# Practice 01 — Direction field and isoclines

> [!info] Added by Claude — not from the lectures
> The problems were written for this vault in the style of the standard problem books (A. F. Filippov's problem book on differential equations and similar ones); none is copied from a book.
> Every answer is checked with sympy by substituting it into the equation and the initial conditions (`python3 scripts/build_practice.py --check`).

Theory: [[Direction field]], [[Method of isoclines]].

## Problem 1.1

Find the isoclines of $y'=x+y$. Which isocline is itself an integral curve?

**Answer:** The isoclines are the lines $x+y=k$ with slope $-1$; the isocline $k=-1$, i.e. $y=-x-1$, is an integral curve.

> [!tip]- Solution
> 1. The isocline of level $k$: $f(x,y)=k$, i.e. $x+y=k$.
> 2. An isocline is an integral curve if its slope equals $k$: $y=-x-1:\ y'=-1=x+y$.

## Problem 1.2

Find the isoclines of $y'=x^{2}+y^{2}$ and the points where the direction field is horizontal.

**Answer:** The isoclines $x^{2}+y^{2}=k$, $k>0$, are circles of radius $\sqrt k$; the field is horizontal only at $(0,0)$.

> [!tip]- Solution
> 1. The isocline of level $k$: $f(x,y)=k$, i.e. $x^{2}+y^{2}=k$.
> 2. Horizontal line elements form the isocline $k=0$: $x^{2}+y^{2}=0\iff(x,y)=(0,0)$.

## Problem 1.3

Find the isoclines of $y'=y-x^{2}$. Where do the solutions increase? Check that the parabola $y=x^{2}+2x+2$ is an integral curve.

**Answer:** The isoclines are the parabolas $y=x^{2}+k$; solutions increase above the parabola $y=x^{2}$ and decrease below it; the parabola $y=x^{2}+2x+2$ is an integral curve.

> [!tip]- Solution
> 1. The isocline of level $k$: $f(x,y)=k$, i.e. $y-x^{2}=k\iff y=x^{2}+k$.
> 2. Solutions increase where $y'>0$: $y'>0\iff y>x^{2}$.
> 3. Check by substitution: $y=x^{2}+2x+2:\ y'=2x+2=y-x^{2}$.

## Problem 1.4

Find the isoclines of $y'=\dfrac{y}{x}$ ($x\neq0$) and show that each of them is an integral curve.

**Answer:** The isoclines are the lines $y=kx$; each of them is an integral curve (on the half-planes $x>0$ and $x<0$).

> [!tip]- Solution
> 1. The isocline of level $k$: $f(x,y)=k$, i.e. $\dfrac{y}{x}=k\iff y=kx$.
> 2. An isocline is an integral curve if its slope equals $k$: $y=kx:\ y'=k=\dfrac{y}{x}$.
