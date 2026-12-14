---
id: idz-07
type: idz
status: checked-with-sympy
tags:
- idz
- added-by-claude
- ode/first-order-methods
added_by: claude
---
# Tarea 07 — Ecuaciones de Lagrange y Clairaut

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Tareas/Tarea 07 — Ecuaciones de Lagrange y Clairaut.md`](<../../../diffeq/es/Tareas/Tarea 07 — Ecuaciones de Lagrange y Clairaut.md>). Edite la fuente, no este archivo.

Idiomas: [RU](<../../ru/ИДЗ/ИДЗ 07 — Уравнения Лагранжа и Клеро.md>) · [EN](<../../en/Assignments/Assignment 07 — Lagrange and Clairaut equations.md>) · **ES**

> [!NOTE]
> **Soluciones de Claude — no proceden de las clases**
>
> Tarea 7 de las tareas individuales (3.er semestre, curso 2026–2027), las 10 variantes. Cada respuesta está comprobada con sympy (`python3 scripts/check_solutions.py`): las curvas paramétricas, sustituyendo $`y'=\dfrac{y'_p}{x'_p}`$. La tarea solo cuenta con comprobación: aparece después de cada respuesta.

**Tarea.** Resuelva las ecuaciones.

Este tema no está en las clases. Esquema. Escribimos $`y'=p`$.
- **Lagrange** $`y=x\varphi(p)+\psi(p)`$: derivamos respecto de $`x`$, $`p=\varphi(p)+\bigl(x\varphi'(p)+\psi'(p)\bigr)\dfrac{dp}{dx}`$. Es una ecuación lineal para $`x(p)`$; la respuesta es paramétrica: $`x=x(p,C)`$, $`y=x\varphi(p)+\psi(p)`$. Las raíces de $`p=\varphi(p)`$ dan además soluciones rectas $`y=x\varphi(p_0)+\psi(p_0)`$.
- **Clairaut** $`y=xp+\psi(p)`$: la solución general es $`y=Cx+\psi(C)`$; la solución singular sale del sistema $`y=xp+\psi(p)`$, $`x+\psi'(p)=0`$ (la envolvente de las rectas).
- Comprobación de una respuesta paramétrica: $`\dfrac{dy}{dp}=p\,\dfrac{dx}{dp}`$ (entonces $`y'=p`$), y la propia ecuación se cumple por la construcción de $`y`$.

## Variante 1

**Enunciado.** $`y=2xy'+\ln y'`$.

**Solución.** $`y=2xp+\ln p`$ ($`p>0`$). Derivamos: $`p=2p+\Bigl(2x+\dfrac1p\Bigr)\dfrac{dp}{dx}`$, es decir, $`\dfrac{dx}{dp}=-\dfrac{2x}{p}-\dfrac1{p^2}`$. Homogénea: $`x=\dfrac{C}{p^2}`$; variación: $`\dfrac{C'}{p^2}=-\dfrac1{p^2}`$, $`C=C_1-p`$. La única raíz de $`p=2p`$ es $`p=0`$, pero $`\ln0`$ no está definido: no hay soluciones adicionales.

**Respuesta:** $`x=\dfrac{C}{p^2}-\dfrac1p`$, $`y=\dfrac{2C}{p}-2+\ln p`$.

**Comprobación.** $`\dfrac{dx}{dp}=-\dfrac{2C}{p^3}+\dfrac1{p^2}`$, $`\dfrac{dy}{dp}=-\dfrac{2C}{p^2}+\dfrac1p=p\,\dfrac{dx}{dp}`$; $`2xp+\ln p=\dfrac{2C}p-2+\ln p=y`$. ✓

## Variante 2

**Enunciado.** $`y=x(1+y')+y'^2`$.

**Solución.** $`y=x(1+p)+p^2`$. Derivamos: $`p=1+p+(x+2p)\dfrac{dp}{dx}`$, es decir, $`\dfrac{dx}{dp}=-x-2p`$. La ecuación lineal $`x'+x=-2p`$: $`x=Ce^{-p}-2p+2`$. Entonces $`y=(1+p)x+p^2=C(1+p)e^{-p}+2-p^2`$. La ecuación $`p=1+p`$ no tiene raíces.

**Respuesta:** $`x=Ce^{-p}-2p+2`$, $`y=C(1+p)e^{-p}+2-p^2`$.

**Comprobación.** $`\dfrac{dx}{dp}=-Ce^{-p}-2`$, $`\dfrac{dy}{dp}=-Cpe^{-p}-2p=p\,\dfrac{dx}{dp}`$; $`x(1+p)+p^2=C(1+p)e^{-p}+(2-2p)(1+p)+p^2=y`$. ✓

## Variante 3

**Enunciado.** $`y=2xy'+\sin y'`$.

**Solución.** $`y=2xp+\sin p`$. Derivamos: $`p=2p+(2x+\cos p)\dfrac{dp}{dx}`$, es decir, $`\dfrac{dx}{dp}=-\dfrac{2x}{p}-\dfrac{\cos p}{p}`$. Homogénea: $`x=\dfrac C{p^2}`$; variación: $`C'=-p\cos p`$, $`C=C_1-p\sin p-\cos p`$. La raíz de $`p=2p`$: $`p=0`$, la recta $`y=0`$.

**Respuesta:** $`x=\dfrac{C-p\sin p-\cos p}{p^2}`$, $`y=\dfrac{2(C-p\sin p-\cos p)}{p}+\sin p`$; y también $`y=0`$.

**Comprobación.** $`y=2xp+\sin p`$ por construcción. Sea $`N=C-p\sin p-\cos p`$, $`N'=-p\cos p`$; entonces $`\dfrac{dx}{dp}=\dfrac{N'}{p^2}-\dfrac{2N}{p^3}=-\dfrac{\cos p}{p}-\dfrac{2x}{p}`$, es decir, $`2x+\cos p=-p\,\dfrac{dx}{dp}`$, y $`\dfrac{dy}{dp}=2x+2p\,\dfrac{dx}{dp}+\cos p=p\,\dfrac{dx}{dp}`$. ✓ $`y=0`$: $`0=0+\sin0`$. ✓

## Variante 4

**Enunciado.** $`y=xy'^2-\dfrac{1}{y'}`$.

**Solución.** $`y=xp^2-\dfrac1p`$. Derivamos: $`p=p^2+\Bigl(2xp+\dfrac1{p^2}\Bigr)\dfrac{dp}{dx}`$, es decir, $`\dfrac{dx}{dp}=\dfrac{2x}{1-p}+\dfrac{1}{p^3(1-p)}`$. Homogénea: $`x=\dfrac{C}{(1-p)^2}`$; variación: $`C'=\dfrac{1-p}{p^3}=\dfrac1{p^3}-\dfrac1{p^2}`$, $`C=C_1-\dfrac1{2p^2}+\dfrac1p`$. La raíz de $`p=p^2`$ con $`p\neq0`$: $`p=1`$, la recta $`y=x-1`$.

**Respuesta:** $`x=\dfrac{1}{(p-1)^2}\Bigl(C+\dfrac{2p-1}{2p^2}\Bigr)`$, $`y=xp^2-\dfrac1p`$; y también $`y=x-1`$.

**Comprobación.** De $`x(1-p)^2=C+\dfrac1p-\dfrac1{2p^2}`$: $`\dfrac{dx}{dp}(1-p)^2-2x(1-p)=\dfrac{1-p}{p^3}`$, es decir, $`\bigl(\tfrac{dx}{dp}\bigr)(1-p)=2x+\dfrac1{p^3}`$; entonces $`\dfrac{dy}{dp}=p^2\dfrac{dx}{dp}+2xp+\dfrac1{p^2}=p^2\dfrac{dx}{dp}+p(1-p)\dfrac{dx}{dp}=p\,\dfrac{dx}{dp}`$. ✓ $`y=x-1`$: $`y'=1`$, $`x\cdot1-1=y`$. ✓

## Variante 5

**Enunciado.** $`y=\dfrac32xy'+e^{y'}`$.

**Solución.** $`y=\dfrac32xp+e^{p}`$. Derivamos: $`p=\dfrac32p+\Bigl(\dfrac32x+e^{p}\Bigr)\dfrac{dp}{dx}`$, es decir, $`\dfrac{dx}{dp}=-\dfrac{3x}{p}-\dfrac{2e^{p}}{p}`$. Homogénea: $`x=\dfrac{C}{p^3}`$; variación: $`C'=-2p^2e^{p}`$, $`C=C_1-2e^{p}(p^2-2p+2)`$. La raíz de $`p=\tfrac32p`$: $`p=0`$, la recta $`y=1`$.

**Respuesta:** $`x=\dfrac{C-2e^{p}(p^2-2p+2)}{p^3}`$, $`y=\dfrac32xp+e^{p}=\dfrac{3\bigl(C-2e^{p}(p^2-2p+2)\bigr)}{2p^2}+e^{p}`$; y también $`y=1`$.

**Comprobación.** $`x`$ cumple $`\dfrac{dx}{dp}=-\dfrac{3x+2e^p}{p}`$ (porque $`(xp^3)'=-2p^2e^p`$); entonces $`\dfrac{dy}{dp}=\dfrac32x+\dfrac32p\dfrac{dx}{dp}+e^p=-\dfrac p2\dfrac{dx}{dp}+\dfrac32p\dfrac{dx}{dp}=p\,\dfrac{dx}{dp}`$. ✓ $`y=1`$: $`1=0+e^0`$. ✓

## Variante 6

**Enunciado.** $`y=xy'+\dfrac{a}{y'^2}`$.

**Solución.** Ecuación de Clairaut con $`\psi(p)=\dfrac a{p^2}`$. La solución general es $`y=Cx+\dfrac{a}{C^2}`$. Singular: $`x+\psi'(p)=x-\dfrac{2a}{p^3}=0`$, $`p^3=\dfrac{2a}{x}`$, $`y=xp+\dfrac a{p^2}=\dfrac{3a}{p^2}`$; eliminando $`p`$: $`4y^3=27ax^2`$.

**Respuesta:** $`y=Cx+\dfrac{a}{C^2}`$; la solución singular $`4y^3=27ax^2`$, es decir, $`y=3a\Bigl(\dfrac{x}{2a}\Bigr)^{2/3}`$.

**Comprobación.** $`y=Cx+\dfrac a{C^2}`$: $`y'=C`$, $`xy'+\dfrac a{y'^2}=y`$. ✓ Singular: $`y'=\Bigl(\dfrac{x}{2a}\Bigr)^{-1/3}`$, $`xy'+\dfrac{a}{y'^2}=2a\Bigl(\dfrac x{2a}\Bigr)^{2/3}+a\Bigl(\dfrac x{2a}\Bigr)^{2/3}=y`$. ✓

## Variante 7

**Enunciado.** $`y=xy'+y'^2`$.

**Solución.** Clairaut con $`\psi(p)=p^2`$. La solución general es $`y=Cx+C^2`$. Singular: $`x+2p=0`$, $`p=-\dfrac x2`$, $`y=-\dfrac{x^2}{2}+\dfrac{x^2}{4}=-\dfrac{x^2}{4}`$.

**Respuesta:** $`y=Cx+C^2`$; la solución singular $`y=-\dfrac{x^2}{4}`$.

**Comprobación.** $`y'=C`$: $`xC+C^2=y`$. ✓ $`y=-\dfrac{x^2}4`$: $`y'=-\dfrac x2`$, $`xy'+y'^2=-\dfrac{x^2}{2}+\dfrac{x^2}{4}=y`$. ✓

## Variante 8

**Enunciado.** $`xy'^2-yy'-y'+1=0`$.

**Solución.** Para $`p=0`$ se obtiene $`1=0`$, así que $`p\neq0`$ y $`y=xp-1+\dfrac1p`$ es una ecuación de Clairaut con $`\psi(p)=\dfrac1p-1`$. La solución general es $`y=Cx-1+\dfrac1C`$. Singular: $`x-\dfrac1{p^2}=0`$, $`p=\pm\dfrac1{\sqrt x}`$, $`y=\pm2\sqrt x-1`$.

**Respuesta:** $`y=Cx-1+\dfrac1C`$; la solución singular $`(y+1)^2=4x`$.

**Comprobación.** $`y'=C`$: $`xC^2-C\Bigl(Cx-1+\dfrac1C\Bigr)-C+1=0`$. ✓ $`y=2\sqrt x-1`$: $`y'=\dfrac1{\sqrt x}`$, $`1-\dfrac{2\sqrt x-1}{\sqrt x}-\dfrac1{\sqrt x}+1=0`$. ✓ (Igual para $`y=-2\sqrt x-1`$.)

## Variante 9

**Enunciado.** $`y=xy'+a\sqrt{1+y'^2}`$.

**Solución.** Clairaut con $`\psi(p)=a\sqrt{1+p^2}`$. La solución general es $`y=Cx+a\sqrt{1+C^2}`$. Singular: $`x+\dfrac{ap}{\sqrt{1+p^2}}=0`$, entonces $`y=xp+a\sqrt{1+p^2}=\dfrac{a}{\sqrt{1+p^2}}`$, y $`x^2+y^2=a^2`$.

**Respuesta:** $`y=Cx+a\sqrt{1+C^2}`$; la solución singular $`x^2+y^2=a^2`$ (la semicircunferencia $`y=\pm\sqrt{a^2-x^2}`$ con el signo de $`a`$).

**Comprobación.** $`y'=C`$: $`y=xy'+a\sqrt{1+y'^2}`$. ✓ Para $`a>0`$, $`y=\sqrt{a^2-x^2}`$: $`y'=-\dfrac{x}{\sqrt{a^2-x^2}}`$, $`\sqrt{1+y'^2}=\dfrac{a}{\sqrt{a^2-x^2}}`$, $`xy'+a\sqrt{1+y'^2}=\dfrac{a^2-x^2}{\sqrt{a^2-x^2}}=y`$. ✓

## Variante 10

**Enunciado.** $`x=\dfrac{y}{y'}+\dfrac{1}{y'^2}`$.

**Solución.** Multiplicando por $`p`$: $`y=xp-\dfrac1p`$, Clairaut con $`\psi(p)=-\dfrac1p`$. La solución general es $`y=Cx-\dfrac1C`$. Singular: $`x+\dfrac{1}{p^2}=0`$, $`p=\pm\dfrac{1}{\sqrt{-x}}`$, $`y=xp-\dfrac1p=\mp2\sqrt{-x}`$, es decir, $`y^2=-4x`$.

**Respuesta:** $`y=Cx-\dfrac1C`$; la solución singular $`y^2=-4x`$.

**Comprobación.** $`y'=C`$: $`\dfrac{Cx-1/C}{C}+\dfrac1{C^2}=x`$. ✓ $`y=2\sqrt{-x}`$: $`y'=-\dfrac{1}{\sqrt{-x}}`$, $`\dfrac{y}{y'}=2x`$, $`\dfrac1{y'^2}=-x`$, la suma es $`x`$. ✓ (Igual para $`y=-2\sqrt{-x}`$.)
