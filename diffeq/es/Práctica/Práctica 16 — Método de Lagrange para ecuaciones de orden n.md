---
type: practice
id: practice-16
tags: [practice, added-by-claude, ode/linear-inhomogeneous]
added_by: claude
status: checked-with-sympy
---
# Práctica 16 — Método de Lagrange para ecuaciones de orden n

> [!info] Añadido por Claude — no procede de las clases
> Los problemas se escribieron para esta bóveda al estilo de los problemarios clásicos (el problemario de ecuaciones diferenciales de A. F. Filíppov y otros parecidos); ninguno está copiado de un libro.
> Cada respuesta se comprueba con sympy sustituyéndola en la ecuación y en las condiciones iniciales (`python3 scripts/build_practice.py --check`).

Teoría: [[Método de Lagrange]], [[Ecuación lineal no homogénea de orden n]].

## Problema 16.1

Halle la solución general de $y''+y=\dfrac{1}{\cos x}\ \ \bigl(|x|<\tfrac{\pi}{2}\bigr)$ por el método de Lagrange.

**Respuesta:** $y=C_1\cos x+C_2\sin x+\cos x\ln\cos x+x\sin x$

> [!tip]- Solución
> 1. Un SFS de la ecuación homogénea: $y_1=\cos x,\ y_2=\sin x$.
> 2. El sistema del método de Lagrange: $\begin{cases}C_1'\cos x+C_2'\sin x=0\\ -C_1'\sin x+C_2'\cos x=\dfrac{1}{\cos x}\end{cases}$.
> 3. Lo resolvemos: $C_1'=-\tan x,\ C_2'=1$.
> 4. Integramos: $C_1=\ln\cos x+\tilde C_1,\ C_2=x+\tilde C_2$.
> 5. La solución general: $y=\tilde C_1\cos x+\tilde C_2\sin x+\cos x\ln\cos x+x\sin x$.

## Problema 16.2

Halle la solución general de $y''-2y'+y=\dfrac{e^{x}}{x}\ \ (x>0)$ por el método de Lagrange.

**Respuesta:** $y=e^{x}(C_1+C_2x+x\ln x)$

> [!tip]- Solución
> 1. Un SFS de la ecuación homogénea: $y_1=e^{x},\ y_2=xe^{x}$.
> 2. El sistema del método de Lagrange: $\begin{cases}C_1'e^{x}+C_2'xe^{x}=0\\ C_1'e^{x}+C_2'(1+x)e^{x}=\dfrac{e^{x}}{x}\end{cases}$.
> 3. Lo resolvemos: $C_2'=\dfrac1x,\ C_1'=-1$.
> 4. Integramos: $C_1=-x+\tilde C_1,\ C_2=\ln x+\tilde C_2$.
> 5. La solución general: $y=e^{x}(\tilde C_1+(\tilde C_2-1)x+x\ln x)$.

## Problema 16.3

Halle la solución general de $y''+y=\tan x\ \ \bigl(|x|<\tfrac{\pi}{2}\bigr)$ por el método de Lagrange.

**Respuesta:** $y=C_1\cos x+C_2\sin x-\cos x\ln\dfrac{1+\sin x}{\cos x}$

> [!tip]- Solución
> 1. Un SFS de la ecuación homogénea: $y_1=\cos x,\ y_2=\sin x$.
> 2. El sistema del método de Lagrange: $\begin{cases}C_1'\cos x+C_2'\sin x=0\\ -C_1'\sin x+C_2'\cos x=\tan x\end{cases}$.
> 3. Lo resolvemos: $C_1'=\cos x-\dfrac{1}{\cos x},\ C_2'=\sin x$.
> 4. Integramos: $C_1=\sin x-\ln\dfrac{1+\sin x}{\cos x}+\tilde C_1,\ C_2=-\cos x+\tilde C_2$.
> 5. La solución general: $y=\tilde C_1\cos x+\tilde C_2\sin x-\cos x\ln\dfrac{1+\sin x}{\cos x}$.

## Problema 16.4

Halle la solución general de $y''+4y=\dfrac{1}{\sin2x}\ \ \bigl(0<x<\tfrac{\pi}{2}\bigr)$ por el método de Lagrange.

**Respuesta:** $y=C_1\cos2x+C_2\sin2x-\dfrac{x}{2}\cos2x+\dfrac14\sin2x\ln\sin2x$

> [!tip]- Solución
> 1. Un SFS de la ecuación homogénea: $y_1=\cos2x,\ y_2=\sin2x,\ W=2$.
> 2. El sistema del método de Lagrange: $\begin{cases}C_1'\cos2x+C_2'\sin2x=0\\ -2C_1'\sin2x+2C_2'\cos2x=\dfrac{1}{\sin2x}\end{cases}$.
> 3. Lo resolvemos: $C_1'=-\dfrac12,\ C_2'=\dfrac{\cos2x}{2\sin2x}$.
> 4. Integramos: $C_1=-\dfrac{x}{2}+\tilde C_1,\ C_2=\dfrac14\ln\sin2x+\tilde C_2$.
> 5. La solución general: $y=\tilde C_1\cos2x+\tilde C_2\sin2x-\dfrac{x}{2}\cos2x+\dfrac14\sin2x\ln\sin2x$.

## Problema 16.5

Halle la solución general de $y''+y=\dfrac{1}{\sin x}\ \ (0<x<\pi)$ por el método de Lagrange.

**Respuesta:** $y=C_1\cos x+C_2\sin x-x\cos x+\sin x\ln\sin x$

> [!tip]- Solución
> 1. Un SFS de la ecuación homogénea: $y_1=\cos x,\ y_2=\sin x$.
> 2. El sistema del método de Lagrange: $\begin{cases}C_1'\cos x+C_2'\sin x=0\\ -C_1'\sin x+C_2'\cos x=\dfrac{1}{\sin x}\end{cases}$.
> 3. Lo resolvemos: $C_1'=-1,\ C_2'=\dfrac{\cos x}{\sin x}$.
> 4. Integramos: $C_1=-x+\tilde C_1,\ C_2=\ln\sin x+\tilde C_2$.
> 5. La solución general: $y=\tilde C_1\cos x+\tilde C_2\sin x-x\cos x+\sin x\ln\sin x$.

## Problema 16.6

Halle la solución general de $x^{2}y''-2xy'+2y=x^{3}\ \ (x>0)$ por el método de Lagrange.

**Respuesta:** $y=C_1x+C_2x^{2}+\dfrac{x^{3}}{2}$

> [!tip]- Solución
> 1. Un SFS de la ecuación homogénea: $y_1=x,\ y_2=x^{2}$.
> 2. Dividimos entre el coeficiente principal: $y''-\dfrac2xy'+\dfrac{2}{x^{2}}y=x$.
> 3. El sistema del método de Lagrange: $\begin{cases}C_1'x+C_2'x^{2}=0\\ C_1'+2xC_2'=x\end{cases}$.
> 4. Lo resolvemos: $C_2'=1,\ C_1'=-x$.
> 5. La solución general: $y=\tilde C_1x+\tilde C_2x^{2}+\dfrac{x^{3}}{2}$.
