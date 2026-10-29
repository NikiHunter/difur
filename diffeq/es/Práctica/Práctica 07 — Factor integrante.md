---
type: practice
id: practice-07
tags: [practice, added-by-claude, ode/first-order-methods]
added_by: claude
status: checked-with-sympy
---
# Práctica 07 — Factor integrante

> [!info] Añadido por Claude — no procede de las clases
> Los problemas se escribieron para esta bóveda al estilo de los problemarios clásicos (el problemario de ecuaciones diferenciales de A. F. Filíppov y otros parecidos); ninguno está copiado de un libro.
> Cada respuesta se comprueba con sympy sustituyéndola en la ecuación y en las condiciones iniciales (`python3 scripts/build_practice.py --check`).

Teoría: [[Factor integrante]], [[Teorema de existencia de un factor integrante]].

## Problema 7.1

Halle la solución general de $(x^{2}+y)\,dx-x\,dy=0\ \ (x\neq0)$.

**Respuesta:** $y=x^{2}-Cx$

> [!tip]- Solución
> 1. La expresión $\dfrac{m_y-n_x}{n}=\dfrac{1-(-1)}{-x}=-\dfrac{2}{x}$ solo depende de $x$, así que existe un factor $\mu(x)$ con $\mu'/\mu$ igual a ella.
> 2. El factor integrante: $\mu=e^{-\int 2\,dx/x}=\dfrac{1}{x^{2}}$.
> 3. Buscamos $u$ con $u_x=\mu m$, $u_y=\mu n$: $u=x-\dfrac{y}{x}$.
> 4. La integral general: $x-\dfrac{y}{x}=C\iff y=x^{2}-Cx$.

## Problema 7.2

Halle la integral general de $(y+xy^{2})\,dx-x\,dy=0$.

**Respuesta:** $\dfrac{x}{y}+\dfrac{x^{2}}{2}=C$ y $y\equiv0$

> [!tip]- Solución
> 1. La expresión $\dfrac{n_x-m_y}{m}=\dfrac{-1-1-2xy}{y(1+xy)}=-\dfrac{2}{y}$ solo depende de $y$, así que existe un factor $\mu(y)$ con $\mu'/\mu$ igual a ella.
> 2. El factor integrante: $\mu=\dfrac{1}{y^{2}}$.
> 3. Buscamos $u$ con $u_x=\mu m$, $u_y=\mu n$: $u=\dfrac{x}{y}+\dfrac{x^{2}}{2}$.
> 4. La integral general: $\dfrac{x}{y}+\dfrac{x^{2}}{2}=C$.
> 5. Al dividir pueden perderse soluciones; la comprobación muestra que $y\equiv0$ también es solución.

## Problema 7.3

Halle la integral general de $(2xy+2y^{2}+y)\,dx+(x+2y)\,dy=0$.

**Respuesta:** $e^{2x}(xy+y^{2})=C$

> [!tip]- Solución
> 1. La expresión $\dfrac{m_y-n_x}{n}=\dfrac{2x+4y+1-1}{x+2y}=2$ solo depende de $x$, así que existe un factor $\mu(x)$ con $\mu'/\mu$ igual a ella.
> 2. El factor integrante: $\mu=e^{2x}$.
> 3. Buscamos $u$ con $u_x=\mu m$, $u_y=\mu n$: $u=e^{2x}(xy+y^{2})$.
> 4. La integral general: $e^{2x}(xy+y^{2})=C$.

## Problema 7.4

Halle la integral general de $y\,dx+(2x+3y)\,dy=0$.

**Respuesta:** $xy^{2}+y^{3}=C$

> [!tip]- Solución
> 1. La expresión $\dfrac{n_x-m_y}{m}=\dfrac{2-1}{y}=\dfrac1y$ solo depende de $y$, así que existe un factor $\mu(y)$ con $\mu'/\mu$ igual a ella.
> 2. El factor integrante: $\mu=y$.
> 3. Buscamos $u$ con $u_x=\mu m$, $u_y=\mu n$: $u=xy^{2}+y^{3}$.
> 4. La integral general: $xy^{2}+y^{3}=C$.

## Problema 7.5

Halle la integral general de $(x^{2}+y^{2}+x)\,dx+y\,dy=0$.

**Respuesta:** $e^{2x}(x^{2}+y^{2})=C$

> [!tip]- Solución
> 1. La expresión $\dfrac{m_y-n_x}{n}=\dfrac{2y}{y}=2$ solo depende de $x$, así que existe un factor $\mu(x)$ con $\mu'/\mu$ igual a ella.
> 2. El factor integrante: $\mu=e^{2x}$.
> 3. Buscamos $u$ con $u_x=\mu m$, $u_y=\mu n$: $u=\tfrac12e^{2x}(x^{2}+y^{2})$.
> 4. La integral general: $e^{2x}(x^{2}+y^{2})=C$.
