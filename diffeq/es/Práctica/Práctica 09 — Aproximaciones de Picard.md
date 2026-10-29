---
type: practice
id: practice-09
tags: [practice, added-by-claude, ode/picard]
added_by: claude
status: checked-with-sympy
---
# Práctica 09 — Aproximaciones de Picard

> [!info] Añadido por Claude — no procede de las clases
> Los problemas se escribieron para esta bóveda al estilo de los problemarios clásicos (el problemario de ecuaciones diferenciales de A. F. Filíppov y otros parecidos); ninguno está copiado de un libro.
> Cada respuesta se comprueba con sympy sustituyéndola en la ecuación y en las condiciones iniciales (`python3 scripts/build_practice.py --check`).

Teoría: [[Iteraciones de Picard]], [[Teorema de Picard]].

## Problema 9.1

Construya las aproximaciones de Picard del problema de Cauchy $y'=y$, $y(0)=1$ y halle su límite.

**Respuesta:** $\varphi_n=\sum_{k=0}^{n}\dfrac{x^{k}}{k!}\to e^{x}$

> [!tip]- Solución
> 1. $\varphi_0=1,\ \varphi_1=1+\int_0^x1\,ds=1+x,\ \varphi_2=1+x+\dfrac{x^{2}}{2}$.
> 2. Por inducción, $\varphi_n=\sum_{k=0}^{n}\dfrac{x^{k}}{k!}\to e^{x}$.

## Problema 9.2

Construya las aproximaciones de Picard del problema de Cauchy $y'=x+y$, $y(0)=0$ y halle su límite.

**Respuesta:** $\varphi_n=\sum_{k=2}^{n+1}\dfrac{x^{k}}{k!}\to e^{x}-x-1$

> [!tip]- Solución
> 1. $\varphi_0=0,\ \varphi_1=\dfrac{x^{2}}{2},\ \varphi_2=\dfrac{x^{2}}{2}+\dfrac{x^{3}}{6},\ \varphi_3=\dfrac{x^{2}}{2}+\dfrac{x^{3}}{6}+\dfrac{x^{4}}{24}$.
> 2. Por inducción, $\varphi_n\to e^{x}-x-1$.

## Problema 9.3

Construya las aproximaciones de Picard del problema de Cauchy $y'=2xy$, $y(0)=1$ y halle su límite.

**Respuesta:** $\varphi_n=\sum_{k=0}^{n}\dfrac{x^{2k}}{k!}\to e^{x^{2}}$

> [!tip]- Solución
> 1. $\varphi_0=1,\ \varphi_1=1+x^{2},\ \varphi_2=1+x^{2}+\dfrac{x^{4}}{2}$.
> 2. Por inducción, $\varphi_n\to e^{x^{2}}$.

## Problema 9.4

Construya las aproximaciones de Picard del problema de Cauchy $y'=y^{2}$, $y(0)=1$ y halle su límite.

**Respuesta:** $\varphi_1=1+x$, $\varphi_2=1+x+x^{2}+\dfrac{x^{3}}{3}$; el límite es $\dfrac{1}{1-x}$ para $|x|<1$

> [!tip]- Solución
> 1. $\varphi_1=1+\int_0^x1\,ds=1+x,\ \varphi_2=1+\int_0^x(1+s)^{2}ds=1+x+x^{2}+\dfrac{x^{3}}{3}$.
> 2. La solución exacta es $y=\dfrac{1}{1-x}=1+x+x^{2}+x^{3}+\dots$; $\varphi_2$ coincide con su serie de Taylor hasta $x^{2}$.
