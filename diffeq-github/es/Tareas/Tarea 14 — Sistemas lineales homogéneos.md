---
id: idz-14
type: idz
status: checked-with-sympy
tags:
- idz
- added-by-claude
- ode/systems
added_by: claude
---
# Tarea 14 — Sistemas lineales homogéneos

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Tareas/Tarea 14 — Sistemas lineales homogéneos.md`](<../../../diffeq/es/Tareas/Tarea 14 — Sistemas lineales homogéneos.md>). Edite la fuente, no este archivo.

Idiomas: [RU](<../../ru/ИДЗ/ИДЗ 14 — Однородные линейные системы.md>) · [EN](<../../en/Assignments/Assignment 14 — Homogeneous linear systems.md>) · **ES**

> [!NOTE]
> **Soluciones de Claude — no proceden de las clases**
>
> Tarea 14 de las tareas individuales (3.er semestre, curso 2026–2027), las 10 variantes. Cada respuesta está comprobada con sympy sustituyéndola en las dos ecuaciones (`python3 scripts/check_solutions.py`). La tarea solo cuenta con comprobación: aparece después de cada respuesta.

**Tarea.** Resuelva los sistemas de ecuaciones diferenciales.

Teoría (en la [base de conocimientos del curso](https://github.com/NikiHunter/difur)): Sistema lineal homogéneo con matriz constante, Método de Euler para sistemas lineales, Teorema de la solución general de un sistema lineal homogéneo, Matriz fundamental. Esquema (método de Euler): $`X'=\mathbb AX`$, $`\det(\mathbb A-\lambda E)=0`$; a un valor propio simple le corresponde la solución $`e^{\lambda t}v`$, donde $`(\mathbb A-\lambda E)v=0`$; a uno complejo $`\lambda`$, las partes real e imaginaria de $`e^{\lambda t}v`$; a uno doble $`\lambda`$ con un solo vector propio, otra solución $`e^{\lambda t}(tv+w)`$, donde $`(\mathbb A-\lambda E)w=v`$.

## Variante 1

**Enunciado.** $`\dfrac{dx}{dt}=2x+y`$, $`\dfrac{dy}{dt}=3x+4y`$.

**Solución.** $`\lambda^2-6\lambda+5=0`$: $`\lambda=1`$, $`v=(1,-1)`$; $`\lambda=5`$, $`v=(1,3)`$.

**Respuesta:** $`x=C_1e^{t}+C_2e^{5t}`$, $`y=-C_1e^{t}+3C_2e^{5t}`$.

**Comprobación.** $`x'=C_1e^t+5C_2e^{5t}=2x+y`$; $`y'=-C_1e^t+15C_2e^{5t}=3x+4y`$. ✓

## Variante 2

**Enunciado.** $`\dfrac{dx}{dt}=x-y`$, $`\dfrac{dy}{dt}=y-4x`$.

**Solución.** $`\mathbb A=\begin{pmatrix}1&-1\\-4&1\end{pmatrix}`$, $`\lambda^2-2\lambda-3=0`$: $`\lambda=3`$, $`v=(1,-2)`$; $`\lambda=-1`$, $`v=(1,2)`$.

**Respuesta:** $`x=C_1e^{3t}+C_2e^{-t}`$, $`y=-2C_1e^{3t}+2C_2e^{-t}`$.

**Comprobación.** $`x'=3C_1e^{3t}-C_2e^{-t}=x-y`$; $`y'=-6C_1e^{3t}-2C_2e^{-t}=y-4x`$. ✓

## Variante 3

**Enunciado.** $`\dfrac{dx}{dt}+x-8y=0`$, $`\dfrac{dy}{dt}-x-y=0`$.

**Solución.** $`x'=-x+8y`$, $`y'=x+y`$; $`\lambda^2-9=0`$: $`\lambda=3`$, $`v=(2,1)`$; $`\lambda=-3`$, $`v=(4,-1)`$.

**Respuesta:** $`x=2C_1e^{3t}+4C_2e^{-3t}`$, $`y=C_1e^{3t}-C_2e^{-3t}`$.

**Comprobación.** $`x'=6C_1e^{3t}-12C_2e^{-3t}=-x+8y`$; $`y'=3C_1e^{3t}+3C_2e^{-3t}=x+y`$. ✓

## Variante 4

**Enunciado.** $`\dfrac{dx}{dt}=x+y`$, $`\dfrac{dy}{dt}=3y-2x`$.

**Solución.** $`\lambda^2-4\lambda+5=0`$, $`\lambda=2\pm i`$; para $`\lambda=2+i`$: $`v=(1,1+i)`$. $`e^{(2+i)t}v`$: la parte real es $`e^{2t}(\cos t,\ \cos t-\sin t)`$, la imaginaria $`e^{2t}(\sin t,\ \sin t+\cos t)`$.

**Respuesta:** $`x=e^{2t}(C_1\cos t+C_2\sin t)`$, $`y=e^{2t}\bigl(C_1(\cos t-\sin t)+C_2(\cos t+\sin t)\bigr)`$.

**Comprobación.** $`x'=e^{2t}\bigl((2C_1+C_2)\cos t+(2C_2-C_1)\sin t\bigr)=x+y`$; $`y'=e^{2t}\bigl((C_1+3C_2)\cos t+(C_2-3C_1)\sin t\bigr)=3y-2x`$. ✓

## Variante 5

**Enunciado.** $`\dfrac{dx}{dt}=x-3y`$, $`\dfrac{dy}{dt}=3x+y`$.

**Solución.** $`\lambda=1\pm3i`$; para $`1+3i`$: $`v=(1,-i)`$. $`e^{(1+3i)t}v`$: la parte real es $`e^{t}(\cos3t,\ \sin3t)`$, la imaginaria $`e^{t}(\sin3t,\ -\cos3t)`$.

**Respuesta:** $`x=e^{t}(C_1\cos3t+C_2\sin3t)`$, $`y=e^{t}(C_1\sin3t-C_2\cos3t)`$.

**Comprobación.** $`x'=e^t\bigl((C_1+3C_2)\cos3t+(C_2-3C_1)\sin3t\bigr)=x-3y`$; $`y'=e^t\bigl((C_1+3C_2)\sin3t+(3C_1-C_2)\cos3t\bigr)=3x+y`$. ✓

## Variante 6

**Enunciado.** $`\dfrac{dx}{dt}+x+5y=0`$, $`\dfrac{dy}{dt}-x-y=0`$.

**Solución.** $`\mathbb A=\begin{pmatrix}-1&-5\\1&1\end{pmatrix}`$, $`\lambda^2+4=0`$, $`\lambda=\pm2i`$; para $`2i`$: $`v=(5,\,-1-2i)`$. $`e^{2it}v`$: la parte real es $`(5\cos2t,\ 2\sin2t-\cos2t)`$, la imaginaria $`(5\sin2t,\ -\sin2t-2\cos2t)`$.

**Respuesta:** $`x=5C_1\cos2t+5C_2\sin2t`$, $`y=C_1(2\sin2t-\cos2t)-C_2(\sin2t+2\cos2t)`$.

**Comprobación.** $`y'=(4C_1-2C_2)\cos2t+(2C_1+4C_2)\sin2t=x+y`$; $`x'=-10C_1\sin2t+10C_2\cos2t`$ y $`-x-5y=-10C_1\sin2t+10C_2\cos2t`$. ✓

## Variante 7

**Enunciado.** $`\dfrac{dx}{dt}=2x+y`$, $`\dfrac{dy}{dt}=4y-x`$.

**Solución.** $`\lambda^2-6\lambda+9=0`$, $`\lambda=3`$ de multiplicidad 2; $`\mathbb A-3E=\begin{pmatrix}-1&1\\-1&1\end{pmatrix}`$, $`v=(1,1)`$, el vector asociado $`w=(0,1)`$. $`X=C_1e^{3t}v+C_2e^{3t}(tv+w)`$.

**Respuesta:** $`x=e^{3t}(C_1+C_2t)`$, $`y=e^{3t}\bigl(C_1+C_2(t+1)\bigr)`$.

**Comprobación.** $`x'=e^{3t}(3C_1+3C_2t+C_2)=2x+y`$; $`y'=e^{3t}(3C_1+3C_2t+4C_2)=4y-x`$. ✓

## Variante 8

**Enunciado.** $`\dfrac{dx}{dt}=3x-y`$, $`\dfrac{dy}{dt}=4x-y`$.

**Solución.** $`\lambda^2-2\lambda+1=0`$, $`\lambda=1`$ de multiplicidad 2; $`\mathbb A-E=\begin{pmatrix}2&-1\\4&-2\end{pmatrix}`$, $`v=(1,2)`$, $`w=(0,-1)`$.

**Respuesta:** $`x=e^{t}(C_1+C_2t)`$, $`y=e^{t}\bigl(2C_1+C_2(2t-1)\bigr)`$.

**Comprobación.** $`x'=e^t(C_1+C_2+C_2t)=3x-y`$; $`y'=e^t(2C_1+C_2+2C_2t)=4x-y`$. ✓

## Variante 9

**Enunciado.** $`\dfrac{dx}{dt}=2y-3x`$, $`\dfrac{dy}{dt}=y-2x`$.

**Solución.** $`\lambda^2+2\lambda+1=0`$, $`\lambda=-1`$ de multiplicidad 2; $`\mathbb A+E=\begin{pmatrix}-2&2\\-2&2\end{pmatrix}`$, $`v=(1,1)`$, $`w=\bigl(0,\tfrac12\bigr)`$; tomamos $`2C_2`$ en lugar de $`C_2`$ para evitar la fracción.

**Respuesta:** $`x=e^{-t}(C_1+2C_2t)`$, $`y=e^{-t}\bigl(C_1+C_2(2t+1)\bigr)`$.

**Comprobación.** $`x'=e^{-t}(-C_1-2C_2t+2C_2)=2y-3x`$; $`y'=e^{-t}(-C_1-2C_2t+C_2)=y-2x`$. ✓

## Variante 10

**Enunciado.** $`\dfrac{dx}{dt}-5x-3y=0`$, $`\dfrac{dy}{dt}+3x+y=0`$.

**Solución.** $`x'=5x+3y`$, $`y'=-3x-y`$; $`\lambda^2-4\lambda+4=0`$, $`\lambda=2`$ de multiplicidad 2; $`\mathbb A-2E=\begin{pmatrix}3&3\\-3&-3\end{pmatrix}`$, $`v=(1,-1)`$, $`w=\bigl(\tfrac13,0\bigr)`$; tomamos $`3C_2`$ en lugar de $`C_2`$.

**Respuesta:** $`x=e^{2t}\bigl(C_1+C_2(3t+1)\bigr)`$, $`y=-e^{2t}(C_1+3C_2t)`$.

**Comprobación.** $`x'=e^{2t}(2C_1+6C_2t+5C_2)=5x+3y`$; $`y'=-e^{2t}(2C_1+6C_2t+3C_2)=-3x-y`$. ✓
