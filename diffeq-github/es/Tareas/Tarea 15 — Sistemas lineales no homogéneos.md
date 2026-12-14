---
id: idz-15
type: idz
status: checked-with-sympy
tags:
- idz
- added-by-claude
- ode/systems
added_by: claude
---
# Tarea 15 — Sistemas lineales no homogéneos

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Tareas/Tarea 15 — Sistemas lineales no homogéneos.md`](<../../../diffeq/es/Tareas/Tarea 15 — Sistemas lineales no homogéneos.md>). Edite la fuente, no este archivo.

Idiomas: [RU](<../../ru/ИДЗ/ИДЗ 15 — Неоднородные линейные системы.md>) · [EN](<../../en/Assignments/Assignment 15 — Inhomogeneous linear systems.md>) · **ES**

> [!NOTE]
> **Soluciones de Claude — no proceden de las clases**
>
> Tarea 15 de las tareas individuales (3.er semestre, curso 2026–2027), las 10 variantes. Cada respuesta está comprobada con sympy sustituyéndola en las dos ecuaciones y en las condiciones iniciales (`python3 scripts/check_solutions.py`). La tarea solo cuenta con comprobación: aparece después de cada respuesta.

**Tarea.** Resuelva los sistemas de ecuaciones diferenciales.

Teoría (en la [base de conocimientos del curso](https://github.com/NikiHunter/difur)): Sistema lineal no homogéneo, Método de Lagrange para sistemas lineales, Teorema de la solución general de un sistema lineal no homogéneo. Esquema: $`X=X_0+X_*`$, donde $`X_0`$ es la solución general del sistema homogéneo y $`X_*`$ una solución particular. La solución particular se obtiene por el método de Lagrange ($`X=\Phi(t)C(t)`$, $`\Phi C'=F`$), por tanteo (si el segundo miembro es un cuasipolinomio) o eliminando una incógnita. Conviene comprobar $`X_*`$: la solución general del sistema homogéneo se comprueba como en la [Tarea 14](<Tarea 14 — Sistemas lineales homogéneos.md>).

## Variante 1

**Enunciado.** $`\dfrac{dx}{dt}=y+\operatorname{tg}^2t-1`$, $`\dfrac{dy}{dt}=-x+\operatorname{tg}t`$.

**Solución.** Eliminamos $`x`$: $`y''=-x'+\dfrac1{\cos^2t}=-y-\operatorname{tg}^2t+1+\dfrac{1}{\cos^2t}=-y+2`$ (porque $`\frac1{\cos^2t}-\operatorname{tg}^2t=1`$). $`y''+y=2`$: $`y=C_1\cos t+C_2\sin t+2`$; $`x=\operatorname{tg}t-y'`$.

**Respuesta:** $`x=\operatorname{tg}t+C_1\sin t-C_2\cos t`$, $`y=C_1\cos t+C_2\sin t+2`$.

**Comprobación.** $`x'=\dfrac1{\cos^2t}+C_1\cos t+C_2\sin t`$ y $`y+\operatorname{tg}^2t-1=C_1\cos t+C_2\sin t+1+\operatorname{tg}^2t`$ son iguales; $`y'=-C_1\sin t+C_2\cos t=-x+\operatorname{tg}t`$. ✓

## Variante 2

**Enunciado.** $`\dfrac{dx}{dt}=2y-x`$, $`\dfrac{dy}{dt}=4y-3x+\dfrac{e^{3t}}{e^{2t}+1}`$.

**Solución.** $`\lambda^2-3\lambda+2=0`$: $`\lambda=1`$, $`v_1=(1,1)`$; $`\lambda=2`$, $`v_2=(2,3)`$. Método de Lagrange: $`X=C_1(t)e^{t}v_1+C_2(t)e^{2t}v_2`$,
$`C_1'e^t+2C_2'e^{2t}=0`$, $`C_1'e^t+3C_2'e^{2t}=f`$, $`f=\dfrac{e^{3t}}{e^{2t}+1}`$. De aquí $`C_2'=\dfrac{e^{t}}{e^{2t}+1}`$, $`C_2=\operatorname{arctg}e^{t}`$; $`C_1'=-\dfrac{2e^{2t}}{e^{2t}+1}`$, $`C_1=-\ln(1+e^{2t})`$.

**Respuesta:** $`x=C_1e^{t}+2C_2e^{2t}-e^{t}\ln(1+e^{2t})+2e^{2t}\operatorname{arctg}e^{t}`$, $`y=C_1e^{t}+3C_2e^{2t}-e^{t}\ln(1+e^{2t})+3e^{2t}\operatorname{arctg}e^{t}`$.

**Comprobación.** Sea $`L=\ln(1+e^{2t})`$, $`\Phi=\operatorname{arctg}e^t`$, $`L'=\dfrac{2e^{2t}}{1+e^{2t}}`$, $`\Phi'=\dfrac{e^t}{1+e^{2t}}`$. Para $`x_*=-e^tL+2e^{2t}\Phi`$, $`y_*=-e^tL+3e^{2t}\Phi`$: $`x_*'=-e^tL+4e^{2t}\Phi-2f+2f=2y_*-x_*`$; $`y_*'=-e^tL+6e^{2t}\Phi-2f+3f=4y_*-3x_*+f`$. ✓

## Variante 3

**Enunciado.** $`\dfrac{dx}{dt}=-4x-2y+\dfrac{2}{e^t-1}`$, $`\dfrac{dy}{dt}=6x+3y-\dfrac{3}{e^t-1}`$.

**Solución.** $`\operatorname{tr}\mathbb A=-1`$, $`\det\mathbb A=0`$: $`\lambda=0`$, $`v_0=(1,-2)`$; $`\lambda=-1`$, $`v_1=(2,-3)`$. El segundo miembro es $`F=g(t)\,v_1`$, $`g=\dfrac1{e^t-1}`$. Lagrange: $`C_1'v_0+C_2'e^{-t}v_1=gv_1`$, es decir, $`C_1'=0`$, $`C_2'=ge^{t}=\dfrac{e^t}{e^t-1}`$, $`C_2=\ln|e^t-1|`$.

**Respuesta:** $`x=C_1+2C_2e^{-t}+2e^{-t}\ln|e^t-1|`$, $`y=-2C_1-3C_2e^{-t}-3e^{-t}\ln|e^t-1|`$.

**Comprobación.** $`X_*=e^{-t}\ln|e^t-1|\,v_1`$, $`\mathbb Av_1=-v_1`$: $`X_*'=-X_*+e^{-t}\dfrac{e^t}{e^t-1}v_1=\mathbb AX_*+F`$. ✓

## Variante 4

**Enunciado.** $`\dfrac{dx}{dt}=x-y+\dfrac1{\cos t}`$, $`\dfrac{dy}{dt}=2x-y`$.

**Solución.** De la segunda ecuación $`x=\dfrac{y'+y}{2}`$; la primera: $`\dfrac{y''+y'}{2}=\dfrac{y'+y}{2}-y+\dfrac1{\cos t}`$, es decir, $`y''+y=\dfrac{2}{\cos t}`$. Variación de las constantes: $`C_1'=-2\operatorname{tg}t`$, $`C_1=2\ln|\cos t|`$; $`C_2'=2`$, $`C_2=2t`$. $`y=C_1\cos t+C_2\sin t+2\cos t\ln|\cos t|+2t\sin t`$, $`x=\dfrac{y'+y}{2}`$.

**Respuesta:** $`x=\dfrac{(C_1+C_2)\cos t+(C_2-C_1)\sin t}{2}+(\cos t-\sin t)\ln|\cos t|+t(\cos t+\sin t)`$, $`y=C_1\cos t+C_2\sin t+2\cos t\ln|\cos t|+2t\sin t`$.

**Comprobación.** La segunda ecuación se cumple por la construcción de $`x`$, y la primera equivale a $`y''+y=\dfrac2{\cos t}`$. Para $`y_*=2(\cos t\ln|\cos t|+t\sin t)`$: $`y_*'=2(-\sin t\ln|\cos t|+t\cos t)`$, $`y_*''=2\Bigl(-\cos t\ln|\cos t|+\dfrac{\sin^2t}{\cos t}+\cos t-t\sin t\Bigr)`$, $`y_*''+y_*=\dfrac{2(\sin^2t+\cos^2t)}{\cos t}=\dfrac2{\cos t}`$. ✓

## Variante 5

**Enunciado.** $`\dfrac{dx}{dt}=3x-2y`$, $`\dfrac{dy}{dt}=2x-y+15\sqrt t\,e^{t}`$.

**Solución.** De la primera ecuación $`y=\dfrac{3x-x'}{2}`$; la segunda da $`x''-2x'+x=-30\sqrt t\,e^{t}`$. $`x=e^tu`$: $`u''=-30t^{1/2}`$, $`u=C_1+2C_2t-8t^{5/2}`$. Entonces $`y=e^t\Bigl(u-\dfrac{u'}2\Bigr)`$.

**Respuesta:** $`x=e^{t}\bigl(C_1+2C_2t-8t^{5/2}\bigr)`$, $`y=e^{t}\bigl(C_1+C_2(2t-1)-8t^{5/2}+10t^{3/2}\bigr)`$.

**Comprobación.** Con $`x=e^tu`$, $`y=e^t(u-\tfrac{u'}2)`$: $`x'=e^t(u+u')=3x-2y`$ para todo $`u`$; $`y'=e^t\Bigl(u+\dfrac{u'}2-\dfrac{u''}2\Bigr)`$ y $`2x-y+15\sqrt te^t=e^t\Bigl(u+\dfrac{u'}2+15\sqrt t\Bigr)`$ son iguales porque $`u''=-30\sqrt t`$. ✓

## Variante 6

**Enunciado.** $`\dfrac{dx}{dt}+2x-y=-e^{2t}`$, $`\dfrac{dy}{dt}+3x-2y=6e^{2t}`$.

**Solución.** $`x'=-2x+y-e^{2t}`$, $`y'=-3x+2y+6e^{2t}`$; $`\lambda^2-1=0`$: $`\lambda=1`$, $`v=(1,3)`$; $`\lambda=-1`$, $`v=(1,1)`$. La solución particular $`X_*=(a,b)e^{2t}`$ ($`2`$ no es valor propio): $`2a=-2a+b-1`$, $`2b=-3a+2b+6`$; $`a=2`$, $`b=9`$.

**Respuesta:** $`x=C_1e^{t}+C_2e^{-t}+2e^{2t}`$, $`y=3C_1e^{t}+C_2e^{-t}+9e^{2t}`$.

**Comprobación.** $`x_*'+2x_*-y_*=(4+4-9)e^{2t}=-e^{2t}`$; $`y_*'+3x_*-2y_*=(18+6-18)e^{2t}=6e^{2t}`$. ✓

## Variante 7

**Enunciado.** $`\dfrac{dx}{dt}=x+y-\cos t`$, $`\dfrac{dy}{dt}=-y-2x+\cos t+\sin t`$, $`x(0)=1`$, $`y(0)=-2`$.

**Solución.** De la primera ecuación $`y=x'-x+\cos t`$; la segunda: $`x''-x'-\sin t=-x-x'+\sin t`$, es decir, $`x''+x=2\sin t`$ (resonancia): $`x_*=-t\cos t`$. $`x=C_1\cos t+C_2\sin t-t\cos t`$, $`y=(C_2-C_1)\cos t-(C_1+C_2)\sin t+t(\sin t+\cos t)`$. Las condiciones: $`C_1=1`$, $`C_2-C_1=-2`$, $`C_2=-1`$.

**Respuesta:** $`x=\cos t-\sin t-t\cos t`$, $`y=-2\cos t+t(\sin t+\cos t)`$.

**Comprobación.** $`x'=-2\cos t-\sin t+t\sin t`$ y $`x+y-\cos t=-2\cos t-\sin t+t\sin t`$; $`y'=3\sin t+\cos t+t\cos t-t\sin t`$ y $`-y-2x+\cos t+\sin t=3\sin t+\cos t-t\sin t+t\cos t`$; $`x(0)=1`$, $`y(0)=-2`$. ✓

## Variante 8

**Enunciado.** $`\dfrac{dx}{dt}=y`$, $`\dfrac{dy}{dt}=-x+\dfrac{1}{\cos t}`$.

**Solución.** $`x''+x=\dfrac{1}{\cos t}`$. Variación: $`C_1'=-\operatorname{tg}t`$, $`C_1=\ln|\cos t|`$; $`C_2'=1`$, $`C_2=t`$. $`x=C_1\cos t+C_2\sin t+\cos t\ln|\cos t|+t\sin t`$, $`y=x'`$.

**Respuesta:** $`x=C_1\cos t+C_2\sin t+\cos t\ln|\cos t|+t\sin t`$, $`y=-C_1\sin t+C_2\cos t-\sin t\ln|\cos t|+t\cos t`$.

**Comprobación.** $`x_*'=-\sin t\ln|\cos t|-\sin t+\sin t+t\cos t=y_*`$; $`y_*'=-\cos t\ln|\cos t|+\dfrac{\sin^2t}{\cos t}+\cos t-t\sin t=-x_*+\dfrac{1}{\cos t}`$. ✓

## Variante 9

**Enunciado.** $`\dfrac{dx}{dt}=3x+y+\dfrac1t-4\ln t`$, $`\dfrac{dy}{dt}=-x+y+\dfrac1t`$.

**Solución.** $`\lambda^2-4\lambda+4=0`$, $`\lambda=2`$ de multiplicidad 2; $`v=(1,-1)`$, $`w=(1,0)`$. Una solución particular por eliminación: de la segunda ecuación $`x=y-y'+\dfrac1t`$, y la primera da $`y''-4y'+4y=4\ln t-\dfrac4t-\dfrac1{t^2}`$, que cumple $`y=\ln t`$; entonces $`x=\ln t-\dfrac1t+\dfrac1t=\ln t`$.

**Respuesta:** $`x=e^{2t}\bigl(C_1+C_2(t+1)\bigr)+\ln t`$, $`y=-e^{2t}(C_1+C_2t)+\ln t`$.

**Comprobación.** $`x_*=y_*=\ln t`$: $`x_*'=\dfrac1t=3\ln t+\ln t+\dfrac1t-4\ln t`$; $`y_*'=\dfrac1t=-\ln t+\ln t+\dfrac1t`$. La parte homogénea: $`x'=e^{2t}(2C_1+2C_2t+3C_2)=3x+y`$, $`y'=-e^{2t}(2C_1+2C_2t+C_2)=-x+y`$. ✓

## Variante 10

**Enunciado.** $`\dfrac{dx}{dt}=3x+2y+3e^{2t}`$, $`\dfrac{dy}{dt}=x+2y+e^{2t}`$.

**Solución.** $`\lambda^2-5\lambda+4=0`$: $`\lambda=1`$, $`v=(1,-1)`$; $`\lambda=4`$, $`v=(2,1)`$. $`X_*=(a,b)e^{2t}`$: $`2a=3a+2b+3`$, $`2b=a+2b+1`$; $`a=-1`$, $`b=-1`$.

**Respuesta:** $`x=C_1e^{t}+2C_2e^{4t}-e^{2t}`$, $`y=-C_1e^{t}+C_2e^{4t}-e^{2t}`$.

**Comprobación.** $`x_*'=-2e^{2t}=(-3-2+3)e^{2t}`$; $`y_*'=-2e^{2t}=(-1-2+1)e^{2t}`$. La parte homogénea: $`\mathbb A(1,-1)^T=(1,-1)^T`$, $`\mathbb A(2,1)^T=(8,4)^T=4(2,1)^T`$. ✓
