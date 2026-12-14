---
id: idz-10
type: idz
status: checked-with-sympy
tags:
- idz
- added-by-claude
- ode/linear-constant
added_by: claude
---
# Tarea 10 — Variación de las constantes

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Tareas/Tarea 10 — Variación de las constantes.md`](<../../../diffeq/es/Tareas/Tarea 10 — Variación de las constantes.md>). Edite la fuente, no este archivo.

Idiomas: [RU](<../../ru/ИДЗ/ИДЗ 10 — Метод вариации постоянных.md>) · [EN](<../../en/Assignments/Assignment 10 — Variation of constants.md>) · **ES**

> [!NOTE]
> **Soluciones de Claude — no proceden de las clases**
>
> Tarea 10 de las tareas individuales (3.er semestre, curso 2026–2027), las 10 variantes. Cada respuesta está comprobada con sympy sustituyendo la solución general en la ecuación (`python3 scripts/check_solutions.py`). La tarea solo cuenta con comprobación: aparece después de cada respuesta.

**Tarea.** Resuelva las ecuaciones.

Teoría (en la [base de conocimientos del curso](https://github.com/NikiHunter/difur)): Método de Lagrange, Teorema que justifica el método de Lagrange, Ecuación lineal no homogénea de orden n, Teorema de la solución general de una EDLNH-n. Esquema para $`y''+a_1y'+a_2y=f(x)`$: un SFS $`y_1`$, $`y_2`$ de la ecuación homogénea; $`y=C_1(x)y_1+C_2(x)y_2`$, donde
```math
\begin{cases}C_1'y_1+C_2'y_2=0,\\ C_1'y_1'+C_2'y_2'=f,\end{cases}\qquad C_1'=-\frac{y_2f}{W},\quad C_2'=\frac{y_1f}{W},\quad W=y_1y_2'-y_1'y_2.
```
Conviene comprobar la solución particular $`y_*`$ (solución general $`=`$ solución general de la homogénea $`+`$ $`y_*`$). Si $`y=e^{\lambda x}u`$, entonces $`y''+a_1y'+a_2y=e^{\lambda x}\bigl(u''+(2\lambda+a_1)u'+P(\lambda)u\bigr)`$, lo que abrevia los cálculos.

## Variante 1

**Enunciado.** $`y''+y=\dfrac{1}{\sin x}`$.

**Solución.** $`y_1=\cos x`$, $`y_2=\sin x`$, $`W=1`$. $`C_1'=-\sin x\cdot\dfrac1{\sin x}=-1`$, $`C_2'=\dfrac{\cos x}{\sin x}`$; $`C_1(x)=-x+\tilde C_1`$, $`C_2(x)=\ln|\sin x|+\tilde C_2`$.

**Respuesta:** $`y=(C_1-x)\cos x+\bigl(C_2+\ln|\sin x|\bigr)\sin x`$.

**Comprobación.** $`y_*=-x\cos x+\sin x\ln|\sin x|`$: $`y_*'=x\sin x+\cos x\ln|\sin x|`$, $`y_*''=\sin x+x\cos x-\sin x\ln|\sin x|+\dfrac{\cos^2x}{\sin x}`$; $`y_*''+y_*=\sin x+\dfrac{\cos^2x}{\sin x}=\dfrac1{\sin x}`$. ✓

## Variante 2

**Enunciado.** $`y''-y'=\dfrac{1}{e^x+1}`$.

**Solución.** $`y_1=1`$, $`y_2=e^{x}`$, $`W=e^{x}`$. $`C_1'=-\dfrac{1}{e^x+1}`$, $`C_1=\ln(1+e^{-x})`$; $`C_2'=\dfrac{e^{-x}}{e^x+1}`$, y con el cambio $`t=e^{-x}`$: $`C_2=\displaystyle\int\Bigl(-\frac{t}{1+t}\Bigr)dt=-e^{-x}+\ln(1+e^{-x})`$. La solución particular es $`(1+e^x)\ln(1+e^{-x})-1`$; $`-1`$ pasa a $`C_1`$.

**Respuesta:** $`y=C_1+C_2e^{x}+(1+e^{x})\ln(1+e^{-x})`$.

**Comprobación.** $`y_*=(1+e^x)\ln(1+e^{-x})`$: $`y_*'=e^x\ln(1+e^{-x})-1`$, $`y_*''=e^x\ln(1+e^{-x})-\dfrac{e^x}{e^x+1}`$; $`y_*''-y_*'=1-\dfrac{e^x}{e^x+1}=\dfrac1{e^x+1}`$. ✓

## Variante 3

**Enunciado.** $`y''+y=\dfrac{1}{\cos^3x}`$.

**Solución.** $`y_1=\cos x`$, $`y_2=\sin x`$, $`W=1`$. $`C_1'=-\dfrac{\sin x}{\cos^3x}`$, $`C_1=-\dfrac{1}{2\cos^2x}`$; $`C_2'=\dfrac{1}{\cos^2x}`$, $`C_2=\operatorname{tg}x`$. $`y_*=-\dfrac{1}{2\cos x}+\dfrac{\sin^2x}{\cos x}=-\cos x+\dfrac{1}{2\cos x}`$, y $`-\cos x`$ pasa a $`C_1\cos x`$.

**Respuesta:** $`y=C_1\cos x+C_2\sin x+\dfrac{1}{2\cos x}`$.

**Comprobación.** $`y_*=\dfrac{1}{2\cos x}`$: $`y_*'=\dfrac{\sin x}{2\cos^2x}`$, $`y_*''=\dfrac{\cos^2x+2\sin^2x}{2\cos^3x}`$; $`y_*''+y_*=\dfrac{\cos^2x+2\sin^2x+\cos^2x}{2\cos^3x}=\dfrac{1}{\cos^3x}`$. ✓

## Variante 4

**Enunciado.** $`y''+4y=2\operatorname{tg}x`$.

**Solución.** $`y_1=\cos2x`$, $`y_2=\sin2x`$, $`W=2`$. $`C_1'=-\sin2x\operatorname{tg}x=-2\sin^2x=\cos2x-1`$, $`C_1=\dfrac{\sin2x}{2}-x`$; $`C_2'=\cos2x\operatorname{tg}x=\sin2x-\operatorname{tg}x`$, $`C_2=-\dfrac{\cos2x}{2}+\ln|\cos x|`$. $`y_*=-x\cos2x+\sin2x\ln|\cos x|`$.

**Respuesta:** $`y=C_1\cos2x+C_2\sin2x-x\cos2x+\sin2x\ln|\cos x|`$.

**Comprobación.** $`y_*'=-1+2x\sin2x+2\cos2x\ln|\cos x|`$ (porque $`\sin2x\operatorname{tg}x=1-\cos2x`$), $`y_*''=2\sin2x+4x\cos2x-4\sin2x\ln|\cos x|-2\cos2x\operatorname{tg}x`$; $`y_*''+4y_*=2\sin2x-2\cos2x\operatorname{tg}x=\dfrac{2(\sin2x\cos x-\cos2x\sin x)}{\cos x}=2\operatorname{tg}x`$. ✓

## Variante 5

**Enunciado.** $`y''-2y'+y=\dfrac{e^x}{x^2+1}`$.

**Solución.** $`y_1=e^{x}`$, $`y_2=xe^{x}`$, $`W=e^{2x}`$. $`C_1'=-\dfrac{x}{x^2+1}`$, $`C_1=-\dfrac12\ln(1+x^2)`$; $`C_2'=\dfrac{1}{1+x^2}`$, $`C_2=\operatorname{arctg}x`$.

**Respuesta:** $`y=e^{x}\Bigl(C_1+C_2x-\dfrac12\ln(1+x^2)+x\operatorname{arctg}x\Bigr)`$.

**Comprobación.** $`y_*=e^xu`$, $`u=x\operatorname{arctg}x-\frac12\ln(1+x^2)`$; aquí $`\lambda=1`$ es raíz doble, por eso $`y''-2y'+y=e^xu''`$. $`u'=\operatorname{arctg}x`$, $`u''=\dfrac1{1+x^2}`$. ✓

## Variante 6

**Enunciado.** $`y''+2y'+2y=\dfrac{1}{e^x\sin x}`$.

**Solución.** $`\lambda=-1\pm i`$: $`y_1=e^{-x}\cos x`$, $`y_2=e^{-x}\sin x`$, $`W=e^{-2x}`$. $`C_1'=-\dfrac{e^{-x}\sin x\cdot e^{-x}}{\sin x\cdot e^{-2x}}=-1`$, $`C_2'=\dfrac{\cos x}{\sin x}`$.

**Respuesta:** $`y=e^{-x}\bigl((C_1-x)\cos x+(C_2+\ln|\sin x|)\sin x\bigr)`$.

**Comprobación.** $`y=e^{-x}u`$: $`y''+2y'+2y=e^{-x}(u''+u)`$. Para $`u=-x\cos x+\sin x\ln|\sin x|`$ (variante 1) $`u''+u=\dfrac1{\sin x}`$. ✓

## Variante 7

**Enunciado.** $`y''+y=\dfrac{2}{\sin^3x}`$.

**Solución.** $`C_1'=-\dfrac{2}{\sin^2x}`$, $`C_1=2\operatorname{ctg}x`$; $`C_2'=\dfrac{2\cos x}{\sin^3x}`$, $`C_2=-\dfrac{1}{\sin^2x}`$. $`y_*=\dfrac{2\cos^2x-1}{\sin x}=\dfrac{1}{\sin x}-2\sin x`$, y $`-2\sin x`$ pasa a $`C_2\sin x`$.

**Respuesta:** $`y=C_1\cos x+C_2\sin x+\dfrac{1}{\sin x}`$.

**Comprobación.** $`y_*=\dfrac1{\sin x}`$: $`y_*'=-\dfrac{\cos x}{\sin^2x}`$, $`y_*''=\dfrac{\sin^2x+2\cos^2x}{\sin^3x}`$; $`y_*''+y_*=\dfrac{2\sin^2x+2\cos^2x}{\sin^3x}=\dfrac{2}{\sin^3x}`$. ✓

## Variante 8

**Enunciado.** $`y''-y'=e^{2x}\cos e^x`$.

**Solución.** $`y_1=1`$, $`y_2=e^{x}`$, $`W=e^{x}`$. $`C_1'=-e^{2x}\cos e^x`$, con el cambio $`t=e^x`$: $`C_1=-\displaystyle\int t\cos t\,dt=-(e^x\sin e^x+\cos e^x)`$; $`C_2'=e^x\cos e^x`$, $`C_2=\sin e^x`$. $`y_*=-e^x\sin e^x-\cos e^x+e^x\sin e^x=-\cos e^x`$.

**Respuesta:** $`y=C_1+C_2e^{x}-\cos e^{x}`$.

**Comprobación.** $`y_*'=e^x\sin e^x`$, $`y_*''=e^x\sin e^x+e^{2x}\cos e^x`$; $`y_*''-y_*'=e^{2x}\cos e^x`$. ✓

## Variante 9

**Enunciado.** $`y''-2y'+y=\dfrac{e^x}{x}`$.

**Solución.** $`y_1=e^{x}`$, $`y_2=xe^{x}`$, $`W=e^{2x}`$. $`C_1'=-1`$, $`C_1=-x`$; $`C_2'=\dfrac1x`$, $`C_2=\ln|x|`$. $`y_*=-xe^x+xe^x\ln|x|`$; $`-xe^x`$ pasa a $`C_2xe^x`$.

**Respuesta:** $`y=e^{x}\bigl(C_1+C_2x+x\ln|x|\bigr)`$.

**Comprobación.** $`y_*=e^xu`$, $`u=x\ln|x|`$: $`y''-2y'+y=e^xu''`$, $`u'=\ln|x|+1`$, $`u''=\dfrac1x`$. ✓

## Variante 10

**Enunciado.** $`y''+3y'+2y=\dfrac{1}{e^x+1}`$.

**Solución.** $`\lambda=-1,-2`$: $`y_1=e^{-x}`$, $`y_2=e^{-2x}`$, $`W=-e^{-3x}`$. $`C_1'=\dfrac{e^x}{e^x+1}`$, $`C_1=\ln(1+e^x)`$; $`C_2'=-\dfrac{e^{2x}}{e^x+1}`$, con el cambio $`t=e^x`$: $`C_2=-\displaystyle\int\frac{t\,dt}{t+1}=\ln(1+e^x)-e^x`$. $`y_*=(e^{-x}+e^{-2x})\ln(1+e^x)-e^{-x}`$; $`-e^{-x}`$ pasa a $`C_1e^{-x}`$.

**Respuesta:** $`y=C_1e^{-x}+C_2e^{-2x}+(e^{-x}+e^{-2x})\ln(1+e^{x})`$.

**Comprobación.** $`y''+3y'+2y=(D+1)(D+2)y`$. Para $`y_*=(e^{-x}+e^{-2x})L`$, $`L=\ln(1+e^x)`$, $`L'=\dfrac{e^x}{1+e^x}`$: $`w=y_*'+2y_*=e^{-x}L+(e^{-x}+e^{-2x})L'=e^{-x}L+e^{-x}`$, después $`w'+w=e^{-x}L'=\dfrac{1}{1+e^x}`$. ✓
