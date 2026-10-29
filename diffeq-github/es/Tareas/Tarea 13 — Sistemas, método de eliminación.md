---
id: idz-13
type: idz
status: checked-with-sympy
tags:
- idz
- added-by-claude
- ode/systems
added_by: claude
---
# Tarea 13 — Sistemas, método de eliminación

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Tareas/Tarea 13 — Sistemas, método de eliminación.md`](<../../../diffeq/es/Tareas/Tarea 13 — Sistemas, método de eliminación.md>). Edite la fuente, no este archivo.

Idiomas: [RU](<../../ru/ИДЗ/ИДЗ 13 — Системы, метод исключения.md>) · [EN](<../../en/Assignments/Assignment 13 — Systems, elimination method.md>) · **ES**

> [!NOTE]
> **Soluciones de Claude — no proceden de las clases**
>
> Tarea 13 de las tareas individuales (3.er semestre, curso 2026–2027), las 10 variantes. Cada respuesta está comprobada con sympy sustituyéndola en todas las ecuaciones del sistema y en las condiciones iniciales (`python3 scripts/check_solutions.py`). La tarea solo cuenta con comprobación: aparece después de cada respuesta.

**Tarea.** Resuelva los sistemas de ecuaciones diferenciales por el método de eliminación.

Teoría (en la [base de conocimientos del curso](https://github.com/NikiHunter/difur)): Sistema normal, Sistema lineal de EDO, Reducción de una EDO de orden m a un sistema normal (la eliminación es el camino inverso). Esquema: de una ecuación se despeja una función incógnita en términos de la otra y sus derivadas, se sustituye en la segunda y se obtiene una sola ecuación de orden superior; resuelta esta, la segunda función se halla **sin integrar** (si no, aparecen constantes de más). El número de constantes arbitrarias es igual al orden del sistema.

## Variante 1

**Enunciado.** $`\dfrac{dx}{dt}=-9y`$, $`\dfrac{dy}{dt}=x`$.

**Solución.** $`x''=-9y'=-9x`$, $`x=C_1\cos3t+C_2\sin3t`$; $`y=-\dfrac{x'}{9}=\dfrac{C_1\sin3t-C_2\cos3t}{3}`$.

**Respuesta:** $`x=C_1\cos3t+C_2\sin3t`$, $`y=\dfrac13\bigl(C_1\sin3t-C_2\cos3t\bigr)`$.

**Comprobación.** $`x'=-3C_1\sin3t+3C_2\cos3t=-9y`$; $`y'=C_1\cos3t+C_2\sin3t=x`$. ✓

## Variante 2

**Enunciado.** $`\dfrac{dx}{dt}=y+t`$, $`\dfrac{dy}{dt}=x-t`$.

**Solución.** $`x''=y'+1=x-t+1`$, es decir, $`x''-x=1-t`$; $`x_*=t-1`$. $`x=C_1e^{t}+C_2e^{-t}+t-1`$, $`y=x'-t=C_1e^{t}-C_2e^{-t}+1-t`$.

**Respuesta:** $`x=C_1e^{t}+C_2e^{-t}+t-1`$, $`y=C_1e^{t}-C_2e^{-t}+1-t`$.

**Comprobación.** $`x'=C_1e^t-C_2e^{-t}+1=y+t`$; $`y'=C_1e^t+C_2e^{-t}-1=x-t`$. ✓

## Variante 3

**Enunciado.** $`\dfrac{dx}{dt}+3x+4y=0`$, $`\dfrac{dy}{dt}+2x+5y=0`$, $`x(0)=1`$, $`y(0)=4`$.

**Solución.** $`y=-\dfrac{x'+3x}{4}`$; sustituimos en la segunda: $`-\dfrac{x''+3x'}{4}+2x-\dfrac{5(x'+3x)}{4}=0`$, es decir, $`x''+8x'+7x=0`$, $`x=C_1e^{-t}+C_2e^{-7t}`$, $`y=-\dfrac{C_1}{2}e^{-t}+C_2e^{-7t}`$. Las condiciones: $`C_1+C_2=1`$, $`-\dfrac{C_1}{2}+C_2=4`$, de donde $`C_1=-2`$, $`C_2=3`$.

**Respuesta:** $`x=-2e^{-t}+3e^{-7t}`$, $`y=e^{-t}+3e^{-7t}`$.

**Comprobación.** $`x'+3x+4y=(2-6+4)e^{-t}+(-21+9+12)e^{-7t}=0`$; $`y'+2x+5y=(-1-4+5)e^{-t}+(-21+6+15)e^{-7t}=0`$; $`x(0)=1`$, $`y(0)=4`$. ✓

## Variante 4

**Enunciado.** $`\dfrac{dx}{dt}=x+5y`$, $`\dfrac{dy}{dt}=-x-3y`$, $`x(0)=-2`$, $`y(0)=1`$.

**Solución.** $`y=\dfrac{x'-x}{5}`$; $`\dfrac{x''-x'}{5}=-x-\dfrac{3(x'-x)}{5}`$, es decir, $`x''+2x'+2x=0`$, $`x=e^{-t}(C_1\cos t+C_2\sin t)`$, $`y=\dfrac{e^{-t}}{5}\bigl((C_2-2C_1)\cos t-(C_1+2C_2)\sin t\bigr)`$. Las condiciones: $`C_1=-2`$, $`\dfrac{C_2+4}{5}=1`$, $`C_2=1`$.

**Respuesta:** $`x=e^{-t}(\sin t-2\cos t)`$, $`y=e^{-t}\cos t`$.

**Comprobación.** $`x'=e^{-t}(3\cos t+\sin t)=x+5y`$; $`y'=-e^{-t}(\cos t+\sin t)=-x-3y`$; $`x(0)=-2`$, $`y(0)=1`$. ✓

## Variante 5

**Enunciado.** $`4\dfrac{dx}{dt}-\dfrac{dy}{dt}+3x=\sin t`$, $`\dfrac{dx}{dt}+y=\cos t`$.

**Solución.** De la segunda ecuación $`y=\cos t-x'`$, $`y'=-\sin t-x''`$. La primera: $`4x'+\sin t+x''+3x=\sin t`$, es decir, $`x''+4x'+3x=0`$, $`x=C_1e^{-t}+C_2e^{-3t}`$, $`y=\cos t+C_1e^{-t}+3C_2e^{-3t}`$.

**Respuesta:** $`x=C_1e^{-t}+C_2e^{-3t}`$, $`y=\cos t+C_1e^{-t}+3C_2e^{-3t}`$.

**Comprobación.** $`x'+y=-C_1e^{-t}-3C_2e^{-3t}+\cos t+C_1e^{-t}+3C_2e^{-3t}=\cos t`$; $`4x'-y'+3x=(-4+1+3)C_1e^{-t}+(-12+9+3)C_2e^{-3t}+\sin t=\sin t`$. ✓

## Variante 6

**Enunciado.** $`\dfrac{dx}{dt}=-y+z`$, $`\dfrac{dy}{dt}=z`$, $`\dfrac{dz}{dt}=-x+z`$.

**Solución.** $`z=y'`$, y de la tercera ecuación $`x=z-z'=y'-y''`$. Entonces la primera: $`y''-y'''=-y+y'`$, es decir, $`y'''-y''+y'-y=0`$, $`(\lambda-1)(\lambda^2+1)=0`$. $`y=C_1e^{t}+C_2\cos t+C_3\sin t`$, $`z=y'`$, $`x=y'-y''`$.

**Respuesta:** $`x=(C_2+C_3)\cos t+(C_3-C_2)\sin t`$, $`y=C_1e^{t}+C_2\cos t+C_3\sin t`$, $`z=C_1e^{t}-C_2\sin t+C_3\cos t`$.

**Comprobación.** $`x'=(C_3-C_2)\cos t-(C_2+C_3)\sin t=-y+z`$; $`y'=z`$; $`z'=C_1e^t-C_2\cos t-C_3\sin t=-x+z`$. ✓

## Variante 7

**Enunciado.** $`\dfrac{dx}{dt}=y+z`$, $`\dfrac{dy}{dt}=x+z`$, $`\dfrac{dz}{dt}=x+y`$.

**Solución.** $`x''=y'+z'=2x+(y+z)=2x+x'`$, es decir, $`x''-x'-2x=0`$, $`x=C_1e^{2t}+C_2e^{-t}`$. Del mismo modo, $`y`$ y $`z`$ son combinaciones de $`e^{2t}`$, $`e^{-t}`$. La suma $`s=x+y+z`$ cumple $`s'=2s`$, y las diferencias ($`x-y`$, etc.) cumplen $`u'=-u`$: por tanto, los coeficientes de $`e^{2t}`$ son iguales para las tres funciones, y los coeficientes de $`e^{-t}`$ suman cero.

**Respuesta:** $`x=C_1e^{2t}+C_2e^{-t}`$, $`y=C_1e^{2t}+C_3e^{-t}`$, $`z=C_1e^{2t}-(C_2+C_3)e^{-t}`$.

**Comprobación.** $`x'=2C_1e^{2t}-C_2e^{-t}=y+z`$; $`y'=2C_1e^{2t}-C_3e^{-t}=x+z`$; $`z'=2C_1e^{2t}+(C_2+C_3)e^{-t}=x+y`$. ✓

## Variante 8

**Enunciado.** $`\dfrac{d^2x}{dt^2}=y`$, $`\dfrac{d^2y}{dt^2}=x`$.

**Solución.** $`x^{IV}=y''=x`$, $`\lambda^4=1`$: $`x=C_1e^{t}+C_2e^{-t}+C_3\cos t+C_4\sin t`$, $`y=x''`$.

**Respuesta:** $`x=C_1e^{t}+C_2e^{-t}+C_3\cos t+C_4\sin t`$, $`y=C_1e^{t}+C_2e^{-t}-C_3\cos t-C_4\sin t`$.

**Comprobación.** $`x''=y`$ por construcción; $`y''=C_1e^t+C_2e^{-t}+C_3\cos t+C_4\sin t=x`$. ✓

## Variante 9

**Enunciado.** $`\dfrac{d^2x}{dt^2}+\dfrac{dy}{dt}+x=0`$, $`\dfrac{dx}{dt}+\dfrac{d^2y}{dt^2}=0`$.

**Solución.** Derivamos la primera ecuación: $`x'''+y''+x'=0`$; de la segunda $`y''=-x'`$, por tanto $`x'''=0`$, $`x=C_1+C_2t+C_3t^2`$. De la primera $`y'=-x''-x=-C_1-2C_3-C_2t-C_3t^2`$, $`y=C_4-(C_1+2C_3)t-\dfrac{C_2t^2}{2}-\dfrac{C_3t^3}{3}`$. Cuatro constantes, el orden del sistema ($`\det\begin{pmatrix}D^2+1&D\\D&D^2\end{pmatrix}=D^4`$).

**Respuesta:** $`x=C_1+C_2t+C_3t^2`$, $`y=C_4-(C_1+2C_3)t-\dfrac{C_2t^2}{2}-\dfrac{C_3t^3}{3}`$.

**Comprobación.** $`x''+y'+x=2C_3-C_1-2C_3-C_2t-C_3t^2+C_1+C_2t+C_3t^2=0`$; $`x'+y''=C_2+2C_3t-C_2-2C_3t=0`$. ✓

## Variante 10

**Enunciado.** $`\dfrac{d^2x}{dt^2}=x^2+y`$, $`\dfrac{dy}{dt}=-2x\dfrac{dx}{dt}+x`$, $`x(0)=1`$, $`x'(0)=1`$, $`y(0)=0`$.

**Solución.** De la primera ecuación $`y=x''-x^2`$, $`y'=x'''-2xx'`$; la segunda da $`x'''-2xx'=-2xx'+x`$, es decir, $`x'''=x`$. Las condiciones iniciales para $`x`$: $`x(0)=1`$, $`x'(0)=1`$, $`x''(0)=x(0)^2+y(0)=1`$. Las cumple $`x=e^{t}`$ (y la solución del problema de Cauchy para $`x'''=x`$ es única). $`y=x''-x^2=e^{t}-e^{2t}`$.

**Respuesta:** $`x=e^{t}`$, $`y=e^{t}-e^{2t}`$.

**Comprobación.** $`x''=e^t=e^{2t}+(e^t-e^{2t})=x^2+y`$; $`y'=e^t-2e^{2t}=-2e^t\cdot e^t+e^t`$; $`x(0)=1`$, $`x'(0)=1`$, $`y(0)=0`$. ✓
