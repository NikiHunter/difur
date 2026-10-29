---
id: idz-11
type: idz
status: checked-with-sympy
tags:
- idz
- added-by-claude
- ode/linear-constant
added_by: claude
---
# Tarea 11 — Coeficientes indeterminados, segundos miembros simples

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Tareas/Tarea 11 — Coeficientes indeterminados, segundos miembros simples.md`](<../../../diffeq/es/Tareas/Tarea 11 — Coeficientes indeterminados, segundos miembros simples.md>). Edite la fuente, no este archivo.

Idiomas: [RU](<../../ru/ИДЗ/ИДЗ 11 — Неопределённые коэффициенты, простые правые части.md>) · [EN](<../../en/Assignments/Assignment 11 — Undetermined coefficients, simple right-hand sides.md>) · **ES**

> [!NOTE]
> **Soluciones de Claude — no proceden de las clases**
>
> Tarea 11 de las tareas individuales (3.er semestre, curso 2026–2027), las 10 variantes. Cada respuesta está comprobada con sympy sustituyendo la solución general en la ecuación (`python3 scripts/check_solutions.py`). La tarea solo cuenta con comprobación: aparece después de cada respuesta.

**Tarea.** Resuelva las ecuaciones por el método de coeficientes indeterminados.

Teoría (en la [base de conocimientos del curso](https://github.com/NikiHunter/difur)): Ecuación lineal homogénea con coeficientes constantes, Teorema de la solución general de una EDLNH-n, Práctica 17 — Coeficientes indeterminados (el método no se vio en las clases). Esquema: si el segundo miembro es $`f=P_m(x)e^{\gamma x}`$ y $`\gamma`$ es raíz del polinomio característico de multiplicidad $`s`$ ($`s=0`$ si no es raíz), la solución particular es $`y_*=x^sQ_m(x)e^{\gamma x}`$ con coeficientes desconocidos de un polinomio $`Q_m`$ de grado $`m`$. Una constante es el caso $`\gamma=0`$.

## Variante 1

**Enunciado.** $`y''+2y'+2=0`$.

**Solución.** $`y''+2y'=-2`$; $`\lambda(\lambda+2)=0`$: $`\lambda=0,-2`$. $`\gamma=0`$ es raíz simple, $`y_*=Ax`$: $`2A=-2`$, $`A=-1`$.

**Respuesta:** $`y=C_1+C_2e^{-2x}-x`$.

**Comprobación.** $`y_*=-x`$: $`0+2\cdot(-1)+2=0`$. ✓

## Variante 2

**Enunciado.** $`y''+9y-9=0`$.

**Solución.** $`y''+9y=9`$; $`\lambda=\pm3i`$. $`\gamma=0`$ no es raíz: $`y_*=A`$, $`9A=9`$, $`A=1`$.

**Respuesta:** $`y=C_1\cos3x+C_2\sin3x+1`$.

**Comprobación.** $`y_*=1`$: $`0+9-9=0`$. ✓

## Variante 3

**Enunciado.** $`y'''+y''=1`$.

**Solución.** $`\lambda^2(\lambda+1)`$: $`\lambda=0`$ (multiplicidad 2), $`-1`$. $`y_*=Ax^2`$: $`y''=2A`$, $`y'''=0`$, $`2A=1`$.

**Respuesta:** $`y=C_1+C_2x+C_3e^{-x}+\dfrac{x^2}{2}`$.

**Comprobación.** $`y_*=\frac{x^2}2`$: $`y_*'''+y_*''=0+1=1`$. ✓

## Variante 4

**Enunciado.** $`5y'''-7y''-3=0`$.

**Solución.** $`5y'''-7y''=3`$; $`\lambda^2(5\lambda-7)`$: $`\lambda=0`$ (multiplicidad 2), $`\dfrac75`$. $`y_*=Ax^2`$: $`-14A=3`$, $`A=-\dfrac3{14}`$.

**Respuesta:** $`y=C_1+C_2x+C_3e^{7x/5}-\dfrac{3x^2}{14}`$.

**Comprobación.** $`y_*''=-\dfrac37`$, $`y_*'''=0`$: $`5\cdot0-7\cdot\bigl(-\tfrac37\bigr)-3=0`$. ✓

## Variante 5

**Enunciado.** $`y^{IV}-6y'''+6=0`$.

**Solución.** $`y^{IV}-6y'''=-6`$; $`\lambda^3(\lambda-6)`$: $`\lambda=0`$ (multiplicidad 3), $`6`$. $`y_*=Ax^3`$: $`y'''=6A`$, $`y^{IV}=0`$, $`-36A=-6`$, $`A=\dfrac16`$.

**Respuesta:** $`y=C_1+C_2x+C_3x^2+C_4e^{6x}+\dfrac{x^3}{6}`$.

**Comprobación.** $`y_*'''=1`$, $`y_*^{IV}=0`$: $`0-6+6=0`$. ✓

## Variante 6

**Enunciado.** $`3y^{IV}+y'''=2`$.

**Solución.** $`\lambda^3(3\lambda+1)`$: $`\lambda=0`$ (multiplicidad 3), $`-\dfrac13`$. $`y_*=Ax^3`$: $`6A=2`$, $`A=\dfrac13`$.

**Respuesta:** $`y=C_1+C_2x+C_3x^2+C_4e^{-x/3}+\dfrac{x^3}{3}`$.

**Comprobación.** $`y_*'''=2`$, $`y_*^{IV}=0`$: $`3\cdot0+2=2`$. ✓

## Variante 7

**Enunciado.** $`y^{IV}-2y'''+2y''-2y'+y=1`$.

**Solución.** $`\lambda^4-2\lambda^3+2\lambda^2-2\lambda+1=(\lambda-1)^2(\lambda^2+1)`$: $`\lambda=1`$ (multiplicidad 2), $`\pm i`$. $`\gamma=0`$ no es raíz: $`y_*=A=1`$.

**Respuesta:** $`y=(C_1+C_2x)e^{x}+C_3\cos x+C_4\sin x+1`$.

**Comprobación.** $`y_*=1`$: $`0-0+0-0+1=1`$; la factorización: $`(\lambda^2-2\lambda+1)(\lambda^2+1)=\lambda^4-2\lambda^3+2\lambda^2-2\lambda+1`$. ✓

## Variante 8

**Enunciado.** $`y''-4y'+4y=x^2`$.

**Solución.** $`(\lambda-2)^2`$; $`\gamma=0`$ no es raíz: $`y_*=Ax^2+Bx+C`$. $`2A-4(2Ax+B)+4(Ax^2+Bx+C)=x^2`$: $`4A=1`$, $`-8A+4B=0`$, $`2A-4B+4C=0`$; $`A=\dfrac14`$, $`B=\dfrac12`$, $`C=\dfrac38`$.

**Respuesta:** $`y=(C_1+C_2x)e^{2x}+\dfrac{x^2}{4}+\dfrac x2+\dfrac38`$.

**Comprobación.** $`y_*'=\dfrac x2+\dfrac12`$, $`y_*''=\dfrac12`$: $`\dfrac12-2x-2+x^2+2x+\dfrac32=x^2`$. ✓

## Variante 9

**Enunciado.** $`y''+8y'=8x`$.

**Solución.** $`\lambda(\lambda+8)`$; $`\gamma=0`$ es raíz simple: $`y_*=x(Ax+B)`$. $`2A+8(2Ax+B)=8x`$: $`16A=8`$, $`2A+8B=0`$; $`A=\dfrac12`$, $`B=-\dfrac18`$.

**Respuesta:** $`y=C_1+C_2e^{-8x}+\dfrac{x^2}{2}-\dfrac x8`$.

**Comprobación.** $`y_*'=x-\dfrac18`$, $`y_*''=1`$: $`1+8x-1=8x`$. ✓

## Variante 10

**Enunciado.** $`y''-2ky'+k^2y=e^{x}`$ ($`k\neq1`$).

**Solución.** $`(\lambda-k)^2`$: $`\lambda=k`$ (multiplicidad 2). $`\gamma=1\neq k`$ no es raíz: $`y_*=Ae^{x}`$, $`A(1-2k+k^2)=1`$, $`A=\dfrac{1}{(k-1)^2}`$.

**Respuesta:** $`y=(C_1+C_2x)e^{kx}+\dfrac{e^{x}}{(k-1)^2}`$.

**Comprobación.** $`y_*''-2ky_*'+k^2y_*=\dfrac{(1-2k+k^2)e^x}{(k-1)^2}=e^x`$. ✓
