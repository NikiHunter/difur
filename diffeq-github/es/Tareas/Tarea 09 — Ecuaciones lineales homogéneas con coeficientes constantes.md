---
id: idz-09
type: idz
status: checked-with-sympy
tags:
- idz
- added-by-claude
- ode/linear-constant
added_by: claude
---
# Tarea 09 — Ecuaciones lineales homogéneas con coeficientes constantes

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Tareas/Tarea 09 — Ecuaciones lineales homogéneas con coeficientes constantes.md`](<../../../diffeq/es/Tareas/Tarea 09 — Ecuaciones lineales homogéneas con coeficientes constantes.md>). Edite la fuente, no este archivo.

Idiomas: [RU](<../../ru/ИДЗ/ИДЗ 09 — Однородные ЛДУ с постоянными коэффициентами.md>) · [EN](<../../en/Assignments/Assignment 09 — Homogeneous linear equations with constant coefficients.md>) · **ES**

> [!NOTE]
> **Soluciones de Claude — no proceden de las clases**
>
> Tarea 9 de las tareas individuales (3.er semestre, curso 2026–2027), las 10 variantes. Cada respuesta está comprobada con sympy sustituyendo la solución general en la ecuación (`python3 scripts/check_solutions.py`). La tarea solo cuenta con comprobación: aparece después de cada respuesta.

**Tarea.** Resuelva las ecuaciones.

Teoría (en la [base de conocimientos del curso](https://github.com/NikiHunter/difur)): Ecuación lineal homogénea con coeficientes constantes, Polinomio característico, Método de Euler, Sistema fundamental real de soluciones, Sistema fundamental de soluciones. Esquema: el polinomio característico $`P(\lambda)`$; a una raíz $`\lambda`$ de multiplicidad $`k`$ le corresponden $`e^{\lambda x},xe^{\lambda x},\dots,x^{k-1}e^{\lambda x}`$; a un par $`\alpha\pm i\beta`$ de multiplicidad $`k`$, $`x^je^{\alpha x}\cos\beta x`$, $`x^je^{\alpha x}\sin\beta x`$, $`j<k`$. Comprobación: $`P(\lambda_0)=0`$ para cada raíz, y para una raíz múltiple también $`P'(\lambda_0)=0`$, …, $`P^{(k-1)}(\lambda_0)=0`$; el número de funciones es igual al orden de la ecuación.

## Variante 1

**Enunciado.** $`y^{IV}-y=0`$.

**Solución.** $`\lambda^4-1=(\lambda^2-1)(\lambda^2+1)`$: $`\lambda=\pm1`$, $`\pm i`$.

**Respuesta:** $`y=C_1e^{x}+C_2e^{-x}+C_3\cos x+C_4\sin x`$.

**Comprobación.** $`P(\pm1)=1-1=0`$, $`P(\pm i)=i^4-1=0`$; cuatro funciones para el orden 4. ✓

## Variante 2

**Enunciado.** $`y^{IV}+4y=0`$.

**Solución.** $`\lambda^4+4=(\lambda^2+2\lambda+2)(\lambda^2-2\lambda+2)`$: $`\lambda=1\pm i`$, $`-1\pm i`$.

**Respuesta:** $`y=e^{x}(C_1\cos x+C_2\sin x)+e^{-x}(C_3\cos x+C_4\sin x)`$.

**Comprobación.** $`(1+i)^4=\bigl((1+i)^2\bigr)^2=(2i)^2=-4`$, $`(-1+i)^4=(-2i)^2=-4`$, es decir, $`P=0`$. ✓

## Variante 3

**Enunciado.** $`y^{VI}+64y=0`$.

**Solución.** $`\lambda^6=-64=64e^{i\pi}`$, $`\lambda_k=2e^{i(\pi+2\pi k)/6}`$: $`\pm2i`$, $`\sqrt3\pm i`$, $`-\sqrt3\pm i`$. (Otra forma: $`\lambda^6+64=(\lambda^2+4)(\lambda^4-4\lambda^2+16)`$.)

**Respuesta:** $`y=C_1\cos2x+C_2\sin2x+e^{\sqrt3x}(C_3\cos x+C_4\sin x)+e^{-\sqrt3x}(C_5\cos x+C_6\sin x)`$.

**Comprobación.** $`(2i)^6=64i^6=-64`$; $`\sqrt3+i=2e^{i\pi/6}`$ y $`-\sqrt3+i=2e^{5i\pi/6}`$, sus sextas potencias son $`64e^{i\pi}=-64`$ y $`64e^{5i\pi}=-64`$; igual para las raíces conjugadas. Seis funciones para el orden 6. ✓

## Variante 4

**Enunciado.** $`y^{V}-6y^{IV}+9y'''=0`$.

**Solución.** $`\lambda^5-6\lambda^4+9\lambda^3=\lambda^3(\lambda-3)^2`$: $`\lambda=0`$ de multiplicidad 3, $`\lambda=3`$ de multiplicidad 2.

**Respuesta:** $`y=C_1+C_2x+C_3x^2+(C_4+C_5x)e^{3x}`$.

**Comprobación.** $`\lambda=0`$ es raíz de multiplicidad 3 (el factor $`\lambda^3`$); $`P'(\lambda)=\lambda^2(\lambda-3)(5\lambda-9)`$, $`P(3)=P'(3)=0`$. ✓

## Variante 5

**Enunciado.** $`y^{V}-10y'''+9y'=0`$.

**Solución.** $`\lambda(\lambda^4-10\lambda^2+9)=\lambda(\lambda^2-1)(\lambda^2-9)`$: $`\lambda=0,\pm1,\pm3`$.

**Respuesta:** $`y=C_1+C_2e^{x}+C_3e^{-x}+C_4e^{3x}+C_5e^{-3x}`$.

**Comprobación.** $`P(\pm1)=\pm(1-10+9)=0`$, $`P(\pm3)=\pm3(81-90+9)=0`$, $`P(0)=0`$. ✓

## Variante 6

**Enunciado.** $`y^{IV}+2y''+y=0`$.

**Solución.** $`\lambda^4+2\lambda^2+1=(\lambda^2+1)^2`$: $`\lambda=\pm i`$ de multiplicidad 2.

**Respuesta:** $`y=(C_1+C_2x)\cos x+(C_3+C_4x)\sin x`$.

**Comprobación.** $`P(i)=1-2+1=0`$, $`P'(\lambda)=4\lambda(\lambda^2+1)`$, $`P'(i)=0`$. ✓

## Variante 7

**Enunciado.** $`y'''-3y''+3y'-y=0`$.

**Solución.** $`\lambda^3-3\lambda^2+3\lambda-1=(\lambda-1)^3`$: $`\lambda=1`$ de multiplicidad 3.

**Respuesta:** $`y=(C_1+C_2x+C_3x^2)e^{x}`$.

**Comprobación.** $`P(1)=P'(1)=P''(1)=0`$ para $`P=(\lambda-1)^3`$. Por ejemplo, $`y=x^2e^x`$: $`y'=(x^2+2x)e^x`$, $`y''=(x^2+4x+2)e^x`$, $`y'''=(x^2+6x+6)e^x`$, y $`y'''-3y''+3y'-y=e^x\bigl[(x^2+6x+6)-3(x^2+4x+2)+3(x^2+2x)-x^2\bigr]=0`$. ✓

## Variante 8

**Enunciado.** $`y'''-y''-y'+y=0`$.

**Solución.** $`\lambda^3-\lambda^2-\lambda+1=\lambda^2(\lambda-1)-(\lambda-1)=(\lambda-1)^2(\lambda+1)`$.

**Respuesta:** $`y=(C_1+C_2x)e^{x}+C_3e^{-x}`$.

**Comprobación.** $`P(1)=0`$, $`P'(\lambda)=3\lambda^2-2\lambda-1`$, $`P'(1)=0`$; $`P(-1)=-1-1+1+1=0`$. ✓

## Variante 9

**Enunciado.** $`y^{IV}-5y''+4y=0`$.

**Solución.** $`\lambda^4-5\lambda^2+4=(\lambda^2-1)(\lambda^2-4)`$: $`\lambda=\pm1,\pm2`$.

**Respuesta:** $`y=C_1e^{x}+C_2e^{-x}+C_3e^{2x}+C_4e^{-2x}`$.

**Comprobación.** $`P(\pm1)=1-5+4=0`$, $`P(\pm2)=16-20+4=0`$. ✓

## Variante 10

**Enunciado.** $`y^{V}+8y'''+16y'=0`$.

**Solución.** $`\lambda(\lambda^4+8\lambda^2+16)=\lambda(\lambda^2+4)^2`$: $`\lambda=0`$, $`\lambda=\pm2i`$ de multiplicidad 2.

**Respuesta:** $`y=C_1+(C_2+C_3x)\cos2x+(C_4+C_5x)\sin2x`$.

**Comprobación.** $`P(2i)=2i\bigl((2i)^2+4\bigr)^2=0`$; $`P'(\lambda)=(\lambda^2+4)^2+4\lambda^2(\lambda^2+4)`$, $`P'(2i)=0`$; $`P(0)=0`$. ✓
