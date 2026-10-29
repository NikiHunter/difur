---
id: practice-15
type: practice
status: checked-with-sympy
tags:
- practice
- added-by-claude
- ode/constant-coefficients
added_by: claude
---
# Práctica 15 — Ecuaciones con coeficientes constantes

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Práctica/Práctica 15 — Ecuaciones con coeficientes constantes.md`](<../../../diffeq/es/Práctica/Práctica 15 — Ecuaciones con coeficientes constantes.md>). Edite la fuente, no este archivo.

> [!NOTE]
> **Añadido por Claude — no procede de las clases**
>
> Los problemas se escribieron para esta bóveda al estilo de los problemarios clásicos (el problemario de ecuaciones diferenciales de A. F. Filíppov y otros parecidos); ninguno está copiado de un libro.
> Cada respuesta se comprueba con sympy sustituyéndola en la ecuación y en las condiciones iniciales (`python3 scripts/build_practice.py --check`).

Teoría: [Ecuación lineal homogénea con coeficientes constantes](<../Conceptos/Ecuación lineal homogénea con coeficientes constantes.md>), [Polinomio característico](<../Conceptos/Polinomio característico.md>), [Método de Euler](<../Conceptos/Método de Euler.md>), [Sistema fundamental real de soluciones](<../Conceptos/Sistema fundamental real de soluciones.md>).

## Problema 15.1

Halle la solución general de $`y''-3y'+2y=0`$.

**Respuesta:** $`y=C_1e^{x}+C_2e^{2x}`$

<details>
<summary><b>Solución</b></summary>

1. El polinomio característico: $`\lambda^{2}-3\lambda+2=0,\ \lambda_1=1,\ \lambda_2=2`$.
2. SFS (método de Euler): $`e^{x},\ e^{2x}`$.
3. La solución general: $`y=C_1e^{x}+C_2e^{2x}`$.

</details>

## Problema 15.2

Halle la solución general de $`y''-y=0`$.

**Respuesta:** $`y=C_1e^{x}+C_2e^{-x}`$

<details>
<summary><b>Solución</b></summary>

1. El polinomio característico: $`\lambda^{2}-1=0,\ \lambda=\pm1`$.
2. SFS (método de Euler): $`e^{x},\ e^{-x}`$.
3. La solución general: $`y=C_1e^{x}+C_2e^{-x}`$.

</details>

## Problema 15.3

Halle la solución general de $`y'''-6y''+11y'-6y=0`$.

**Respuesta:** $`y=C_1e^{x}+C_2e^{2x}+C_3e^{3x}`$

<details>
<summary><b>Solución</b></summary>

1. El polinomio característico: $`\lambda^{3}-6\lambda^{2}+11\lambda-6=(\lambda-1)(\lambda-2)(\lambda-3)`$.
2. SFS (método de Euler): $`e^{x},\ e^{2x},\ e^{3x}`$.
3. La solución general: $`y=C_1e^{x}+C_2e^{2x}+C_3e^{3x}`$.

</details>

## Problema 15.4

Resuelva el problema de Cauchy $`y''+5y'+6y=0`$, $`y(0)=1,\ y'(0)=0`$.

**Respuesta:** $`y=3e^{-2x}-2e^{-3x}`$

<details>
<summary><b>Solución</b></summary>

1. El polinomio característico: $`\lambda^{2}+5\lambda+6=0,\ \lambda_1=-2,\ \lambda_2=-3`$.
2. La solución general: $`y=C_1e^{-2x}+C_2e^{-3x}`$.
3. De las condiciones iniciales: $`C_1+C_2=1,\ -2C_1-3C_2=0\Rightarrow C_1=3,\ C_2=-2`$.

</details>

## Problema 15.5

Halle la solución general de $`y'''-y'=0`$.

**Respuesta:** $`y=C_1+C_2e^{x}+C_3e^{-x}`$

<details>
<summary><b>Solución</b></summary>

1. El polinomio característico: $`\lambda^{3}-\lambda=\lambda(\lambda-1)(\lambda+1)`$.
2. SFS (método de Euler): $`1,\ e^{x},\ e^{-x}`$.
3. La solución general: $`y=C_1+C_2e^{x}+C_3e^{-x}`$.

</details>

## Problema 15.6

Halle la solución general de $`y''-4y'+4y=0`$.

**Respuesta:** $`y=(C_1+C_2x)e^{2x}`$

<details>
<summary><b>Solución</b></summary>

1. El polinomio característico: $`(\lambda-2)^{2}=0,\ \lambda=2\ (k=2)`$.
2. SFS (método de Euler): $`e^{2x},\ xe^{2x}`$.
3. La solución general: $`y=(C_1+C_2x)e^{2x}`$.

</details>

## Problema 15.7

Halle la solución general de $`y'''-3y''+3y'-y=0`$.

**Respuesta:** $`y=(C_1+C_2x+C_3x^{2})e^{x}`$

<details>
<summary><b>Solución</b></summary>

1. El polinomio característico: $`(\lambda-1)^{3}=0,\ \lambda=1\ (k=3)`$.
2. SFS (método de Euler): $`e^{x},\ xe^{x},\ x^{2}e^{x}`$.
3. La solución general: $`y=(C_1+C_2x+C_3x^{2})e^{x}`$.

</details>

## Problema 15.8

Halle la solución general de $`y^{(4)}-2y''+y=0`$.

**Respuesta:** $`y=(C_1+C_2x)e^{x}+(C_3+C_4x)e^{-x}`$

<details>
<summary><b>Solución</b></summary>

1. El polinomio característico: $`(\lambda^{2}-1)^{2}=0,\ \lambda=\pm1\ (k=2)`$.
2. SFS (método de Euler): $`e^{x},\ xe^{x},\ e^{-x},\ xe^{-x}`$.
3. La solución general: $`y=(C_1+C_2x)e^{x}+(C_3+C_4x)e^{-x}`$.

</details>

## Problema 15.9

Resuelva el problema de Cauchy $`y''+2y'+y=0`$, $`y(0)=2,\ y'(0)=-1`$.

**Respuesta:** $`y=(2+x)e^{-x}`$

<details>
<summary><b>Solución</b></summary>

1. El polinomio característico: $`(\lambda+1)^{2}=0`$.
2. La solución general: $`y=(C_1+C_2x)e^{-x}`$.
3. De las condiciones iniciales: $`C_1=2,\ C_2-C_1=-1\Rightarrow C_2=1`$.

</details>

## Problema 15.10

Halle la solución general de $`y''+4y=0`$.

**Respuesta:** $`y=C_1\cos2x+C_2\sin2x`$

<details>
<summary><b>Solución</b></summary>

1. El polinomio característico: $`\lambda^{2}+4=0,\ \lambda=\pm2i`$.
2. SFS (método de Euler): $`\cos2x,\ \sin2x`$.
3. La solución general: $`y=C_1\cos2x+C_2\sin2x`$.

</details>

## Problema 15.11

Halle la solución general de $`y''-2y'+5y=0`$.

**Respuesta:** $`y=e^{x}(C_1\cos2x+C_2\sin2x)`$

<details>
<summary><b>Solución</b></summary>

1. El polinomio característico: $`\lambda^{2}-2\lambda+5=0,\ \lambda=1\pm2i`$.
2. SFS (método de Euler): $`e^{x}\cos2x,\ e^{x}\sin2x`$.
3. La solución general: $`y=e^{x}(C_1\cos2x+C_2\sin2x)`$.

</details>

## Problema 15.12

Resuelva el problema de Cauchy $`y''+2y'+10y=0`$, $`y(0)=0,\ y'(0)=3`$.

**Respuesta:** $`y=e^{-x}\sin3x`$

<details>
<summary><b>Solución</b></summary>

1. El polinomio característico: $`\lambda^{2}+2\lambda+10=0,\ \lambda=-1\pm3i`$.
2. La solución general: $`y=e^{-x}(C_1\cos3x+C_2\sin3x)`$.
3. De las condiciones iniciales: $`C_1=0,\ 3C_2=3\Rightarrow C_2=1`$.

</details>

## Problema 15.13

Halle la solución general de $`y'''+y'=0`$.

**Respuesta:** $`y=C_1+C_2\cos x+C_3\sin x`$

<details>
<summary><b>Solución</b></summary>

1. El polinomio característico: $`\lambda^{3}+\lambda=\lambda(\lambda^{2}+1),\ \lambda=0,\ \pm i`$.
2. SFS (método de Euler): $`1,\ \cos x,\ \sin x`$.
3. La solución general: $`y=C_1+C_2\cos x+C_3\sin x`$.

</details>

## Problema 15.14

Halle la solución general de $`y^{(4)}+2y''+y=0`$.

**Respuesta:** $`y=(C_1+C_2x)\cos x+(C_3+C_4x)\sin x`$

<details>
<summary><b>Solución</b></summary>

1. El polinomio característico: $`(\lambda^{2}+1)^{2}=0,\ \lambda=\pm i\ (k=2)`$.
2. SFS (método de Euler): $`\cos x,\ x\cos x,\ \sin x,\ x\sin x`$.
3. La solución general: $`y=(C_1+C_2x)\cos x+(C_3+C_4x)\sin x`$.

</details>

## Problema 15.15

Halle la solución general de $`y'''-y=0`$.

**Respuesta:** $`y=C_1e^{x}+e^{-x/2}\Bigl(C_2\cos\dfrac{\sqrt3x}{2}+C_3\sin\dfrac{\sqrt3x}{2}\Bigr)`$

<details>
<summary><b>Solución</b></summary>

1. El polinomio característico: $`\lambda^{3}-1=(\lambda-1)(\lambda^{2}+\lambda+1),\ \lambda=1,\ -\tfrac12\pm\tfrac{\sqrt3}{2}i`$.
2. SFS (método de Euler): $`e^{x},\ e^{-x/2}\cos\tfrac{\sqrt3x}{2},\ e^{-x/2}\sin\tfrac{\sqrt3x}{2}`$.
3. La solución general: $`y=C_1e^{x}+e^{-x/2}\Bigl(C_2\cos\dfrac{\sqrt3x}{2}+C_3\sin\dfrac{\sqrt3x}{2}\Bigr)`$.

</details>

## Problema 15.16

Halle la solución general de $`y^{(4)}-y=0`$.

**Respuesta:** $`y=C_1e^{x}+C_2e^{-x}+C_3\cos x+C_4\sin x`$

<details>
<summary><b>Solución</b></summary>

1. El polinomio característico: $`\lambda^{4}-1=(\lambda^{2}-1)(\lambda^{2}+1),\ \lambda=\pm1,\ \pm i`$.
2. SFS (método de Euler): $`e^{x},\ e^{-x},\ \cos x,\ \sin x`$.
3. La solución general: $`y=C_1e^{x}+C_2e^{-x}+C_3\cos x+C_4\sin x`$.

</details>
