---
type: practice
id: practice-04
tags: [practice, added-by-claude, ode/first-order-methods]
added_by: claude
status: checked-with-sympy
---
# Practice 04 — First-order linear equations

> [!info] Added by Claude — not from the lectures
> The problems were written for this vault in the style of the standard problem books (A. F. Filippov's problem book on differential equations and similar ones); none is copied from a book.
> Every answer is checked with sympy by substituting it into the equation and the initial conditions (`python3 scripts/build_practice.py --check`).

Theory: [[First-order linear equation]], [[Solving a first-order linear equation]].

## Problem 4.1

Find the general solution of $y'+2y=4x$.

**Answer:** $y=Ce^{-2x}+2x-1$

> [!tip]- Solution
> 1. Write the equation as $y'=p(x)y+q(x)$: $p=-2,\ q=4x$.
> 2. Substitute $y=u\,v$ with $v'=pv$: $v=e^{-2x}$.
> 3. Then $u'v=q$: $u=\int4xe^{2x}dx=(2x-1)e^{2x}+C$.
> 4. We get $y=Ce^{-2x}+2x-1$.

## Problem 4.2

Find the general solution of $y'-\dfrac{y}{x}=x^{2}\ \ (x>0)$.

**Answer:** $y=\dfrac{x^{3}}{2}+Cx$

> [!tip]- Solution
> 1. Write the equation as $y'=p(x)y+q(x)$: $p=\dfrac1x,\ q=x^{2}$.
> 2. Substitute $y=u\,v$ with $v'=pv$: $v=x$.
> 3. Then $u'v=q$: $u=\int x\,dx=\dfrac{x^{2}}{2}+C$.
> 4. We get $y=\dfrac{x^{3}}{2}+Cx$.

## Problem 4.3

Solve the Cauchy problem $y'+y\tan x=\cos x\ \ \bigl(|x|<\tfrac{\pi}{2}\bigr)$, $y(0)=0$.

**Answer:** $y=x\cos x$

> [!tip]- Solution
> 1. Write the equation as $y'=p(x)y+q(x)$: $p=-\tan x,\ q=\cos x$.
> 2. Substitute $y=u\,v$ with $v'=pv$: $v=\cos x$.
> 3. Then $u'v=q$: $u=\int dx=x+C$.
> 4. We get $y=(x+C)\cos x$.
> 5. From the initial condition: $C=0$.

## Problem 4.4

Solve the Cauchy problem $y'=y+e^{x}$, $y(0)=1$.

**Answer:** $y=(x+1)e^{x}$

> [!tip]- Solution
> 1. Write the equation as $y'=p(x)y+q(x)$: $p=1,\ q=e^{x}$.
> 2. Substitute $y=u\,v$ with $v'=pv$: $v=e^{x}$.
> 3. Then $u'v=q$: $u=x+C$.
> 4. From the initial condition: $C=1$.
> 5. We get $y=(x+1)e^{x}$.

## Problem 4.5

Find the general solution of $xy'+y=\sin x\ \ (x>0)$.

**Answer:** $y=\dfrac{C-\cos x}{x}$

> [!tip]- Solution
> 1. Write the equation as $y'=p(x)y+q(x)$: $p=-\dfrac1x,\ q=\dfrac{\sin x}{x}$.
> 2. Substitute $y=u\,v$ with $v'=pv$: $v=\dfrac1x$.
> 3. Then $u'v=q$: $u=\int\sin x\,dx=C-\cos x$.
> 4. We get $y=\dfrac{C-\cos x}{x}$.

## Problem 4.6

Find the general solution of $y'-2xy=x$.

**Answer:** $y=Ce^{x^{2}}-\tfrac12$

> [!tip]- Solution
> 1. Write the equation as $y'=p(x)y+q(x)$: $p=2x,\ q=x$.
> 2. Substitute $y=u\,v$ with $v'=pv$: $v=e^{x^{2}}$.
> 3. Then $u'v=q$: $u=\int xe^{-x^{2}}dx=-\tfrac12e^{-x^{2}}+C$.
> 4. We get $y=Ce^{x^{2}}-\tfrac12$.

## Problem 4.7

Find the general solution of $(1+x^{2})y'+2xy=\dfrac{1}{1+x^{2}}$.

**Answer:** $y=\dfrac{\arctan x+C}{1+x^{2}}$

> [!tip]- Solution
> 1. Write the equation as $y'=p(x)y+q(x)$: $p=-\dfrac{2x}{1+x^{2}},\ q=\dfrac{1}{(1+x^{2})^{2}}$.
> 2. Substitute $y=u\,v$ with $v'=pv$: $v=\dfrac{1}{1+x^{2}}$.
> 3. Then $u'v=q$: $u=\int\dfrac{dx}{1+x^{2}}=\arctan x+C$.
> 4. We get $y=\dfrac{\arctan x+C}{1+x^{2}}$.

## Problem 4.8

Solve the Cauchy problem $y'+y=e^{-x}\cos x$, $y(0)=0$.

**Answer:** $y=e^{-x}\sin x$

> [!tip]- Solution
> 1. Write the equation as $y'=p(x)y+q(x)$: $p=-1,\ q=e^{-x}\cos x$.
> 2. Substitute $y=u\,v$ with $v'=pv$: $v=e^{-x}$.
> 3. Then $u'v=q$: $u=\int\cos x\,dx=\sin x+C$.
> 4. From the initial condition: $C=0$.
> 5. We get $y=e^{-x}\sin x$.
