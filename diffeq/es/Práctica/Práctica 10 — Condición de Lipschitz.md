---
type: practice
id: practice-10
tags: [practice, added-by-claude, ode/lipschitz]
added_by: claude
status: checked-with-sympy
---
# Práctica 10 — Condición de Lipschitz

> [!info] Añadido por Claude — no procede de las clases
> Los problemas se escribieron para esta bóveda al estilo de los problemarios clásicos (el problemario de ecuaciones diferenciales de A. F. Filíppov y otros parecidos); ninguno está copiado de un libro.
> Cada respuesta se comprueba con sympy sustituyéndola en la ecuación y en las condiciones iniciales (`python3 scripts/build_practice.py --check`).

Teoría: [[Condición de Lipschitz]], [[Criterio de lipschitzianidad local]].

## Problema 10.1

Halle una constante de Lipschitz respecto a $y$ de $f(x,y)=x^{2}+y^{2}$ en el rectángulo $|x|\le1$, $|y|\le2$.

**Respuesta:** $L=4$

> [!tip]- Solución
> 1. La derivada parcial: $\dfrac{\partial f}{\partial y}=2y$.
> 2. El conjunto es convexo, así que por el corolario del teorema 2.3.1 $L=\max_{|y|\le2}|2y|=4$.

## Problema 10.2

¿Satisface $f(x,y)=\sqrt{|y|}$ la condición de Lipschitz local respecto a $y$ en todo el plano?

**Respuesta:** No: en todo entorno de un punto $(x_0,0)$ la condición de Lipschitz respecto a $y$ falla.

> [!tip]- Solución
> 1. El cociente $\dfrac{|f(x,y)-f(x,0)|}{|y|}=\dfrac{1}{\sqrt{|y|}}\to\infty\ \ (y\to0)$, así que no hay una constante común $L$ en ningún entorno de los puntos $(x,0)$.

## Problema 10.3

Halle una constante de Lipschitz respecto a $y$ de $f(x,y)=x\sin y$ en la franja $|x|\le3$.

**Respuesta:** $L=3$

> [!tip]- Solución
> 1. La derivada parcial: $\dfrac{\partial f}{\partial y}=x\cos y$.
> 2. El conjunto es convexo, así que por el corolario del teorema 2.3.1 $|x\cos y|\le3$.

## Problema 10.4

¿Satisface $f(x,y)=\dfrac{y}{1+x^{2}}$ la condición de Lipschitz respecto a $y$ en todo el plano? ¿Con qué constante?

**Respuesta:** Sí, globalmente con $L=1$.

> [!tip]- Solución
> 1. La derivada parcial: $\dfrac{\partial f}{\partial y}=\dfrac{1}{1+x^{2}}$.
> 2. El conjunto es convexo, así que por el corolario del teorema 2.3.1 $L=\sup_{\mathbb{R}^{2}}\dfrac{1}{1+x^{2}}=1$.
