---
id: practice-18
type: practice
status: checked-with-sympy
tags:
- practice
- added-by-claude
- ode/linear-systems
added_by: claude
---
# Práctica 18 — Sistemas lineales con matriz constante

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Práctica/Práctica 18 — Sistemas lineales con matriz constante.md`](<../../../diffeq/es/Práctica/Práctica 18 — Sistemas lineales con matriz constante.md>). Edite la fuente, no este archivo.

> [!NOTE]
> **Añadido por Claude — no procede de las clases**
>
> Los problemas se escribieron para esta bóveda al estilo de los problemarios clásicos (el problemario de ecuaciones diferenciales de A. F. Filíppov y otros parecidos); ninguno está copiado de un libro.
> Cada respuesta se comprueba con sympy sustituyéndola en la ecuación y en las condiciones iniciales (`python3 scripts/build_practice.py --check`).

Teoría: [Sistema lineal homogéneo con matriz constante](<../Conceptos/Sistema lineal homogéneo con matriz constante.md>), [Método de Euler para sistemas lineales](<../Conceptos/Método de Euler para sistemas lineales.md>), [Matriz fundamental](<../Conceptos/Matriz fundamental.md>).

## Problema 18.1

Resuelva el sistema $`\begin{cases}\dot x=x+2y\\ \dot y=2x+y\end{cases}`$.

**Respuesta:** $`X=C_1e^{3t}\begin{pmatrix}1\\1\end{pmatrix}+C_2e^{-t}\begin{pmatrix}1\\-1\end{pmatrix}`$

<details>
<summary><b>Solución</b></summary>

1. Los valores propios: $`\lambda^{2}-2\lambda-3=0,\ \lambda_1=3,\ \lambda_2=-1`$.
2. Los vectores propios: $`\gamma_1=(1,1)^{T},\ \gamma_2=(1,-1)^{T}`$.
3. La solución general: $`X=C_1e^{3t}\begin{pmatrix}1\\1\end{pmatrix}+C_2e^{-t}\begin{pmatrix}1\\-1\end{pmatrix}`$.

</details>

## Problema 18.2

Resuelva el sistema $`\begin{cases}\dot x=4x-y\\ \dot y=2x+y\end{cases}`$.

**Respuesta:** $`X=C_1e^{2t}\begin{pmatrix}1\\2\end{pmatrix}+C_2e^{3t}\begin{pmatrix}1\\1\end{pmatrix}`$

<details>
<summary><b>Solución</b></summary>

1. Los valores propios: $`\lambda^{2}-5\lambda+6=0,\ \lambda_1=2,\ \lambda_2=3`$.
2. Los vectores propios: $`\gamma_1=(1,2)^{T},\ \gamma_2=(1,1)^{T}`$.
3. La solución general: $`X=C_1e^{2t}\begin{pmatrix}1\\2\end{pmatrix}+C_2e^{3t}\begin{pmatrix}1\\1\end{pmatrix}`$.

</details>

## Problema 18.3

Resuelva el sistema $`\begin{cases}\dot x=-2x+y\\ \dot y=x-2y\end{cases}`$.

**Respuesta:** $`X=C_1e^{-t}\begin{pmatrix}1\\1\end{pmatrix}+C_2e^{-3t}\begin{pmatrix}1\\-1\end{pmatrix}`$

<details>
<summary><b>Solución</b></summary>

1. Los valores propios: $`\lambda^{2}+4\lambda+3=0,\ \lambda_1=-1,\ \lambda_2=-3`$.
2. Los vectores propios: $`\gamma_1=(1,1)^{T},\ \gamma_2=(1,-1)^{T}`$.
3. La solución general: $`X=C_1e^{-t}\begin{pmatrix}1\\1\end{pmatrix}+C_2e^{-3t}\begin{pmatrix}1\\-1\end{pmatrix}`$.

</details>

## Problema 18.4

Resuelva el sistema $`\begin{cases}\dot x=x\\ \dot y=x+2y\\ \dot z=y+3z\end{cases}`$.

**Respuesta:** $`X=C_1e^{t}(2,-2,1)^{T}+C_2e^{2t}(0,1,-1)^{T}+C_3e^{3t}(0,0,1)^{T}`$

<details>
<summary><b>Solución</b></summary>

1. Los valores propios: $`\lambda_1=1,\ \lambda_2=2,\ \lambda_3=3`$.
2. Los vectores propios: $`(2,-2,1)^{T},\ (0,1,-1)^{T},\ (0,0,1)^{T}`$.
3. La solución general: $`X=C_1e^{t}(2,-2,1)^{T}+C_2e^{2t}(0,1,-1)^{T}+C_3e^{3t}(0,0,1)^{T}`$.

</details>

## Problema 18.5

Resuelva el sistema $`\begin{cases}\dot x=-y\\ \dot y=x\end{cases}`$.

**Respuesta:** $`X=C_1\begin{pmatrix}\cos t\\\sin t\end{pmatrix}+C_2\begin{pmatrix}-\sin t\\\cos t\end{pmatrix}`$

<details>
<summary><b>Solución</b></summary>

1. Los valores propios: $`\lambda^{2}+1=0,\ \lambda=\pm i`$.
2. Las partes real e imaginaria de la solución compleja: $`e^{it}(1,-i)^{T}=(\cos t,\sin t)^{T}+i(\sin t,-\cos t)^{T}`$.
3. La solución general: $`X=C_1\begin{pmatrix}\cos t\\\sin t\end{pmatrix}+C_2\begin{pmatrix}-\sin t\\\cos t\end{pmatrix}`$.

</details>

## Problema 18.6

Resuelva el sistema $`\begin{cases}\dot x=x-y\\ \dot y=x+y\end{cases}`$.

**Respuesta:** $`X=e^{t}\Bigl[C_1\begin{pmatrix}\cos t\\\sin t\end{pmatrix}+C_2\begin{pmatrix}\sin t\\-\cos t\end{pmatrix}\Bigr]`$

<details>
<summary><b>Solución</b></summary>

1. Los valores propios: $`\lambda^{2}-2\lambda+2=0,\ \lambda=1\pm i`$.
2. Las partes real e imaginaria de la solución compleja: $`e^{(1+i)t}(1,-i)^{T}=e^{t}(\cos t,\sin t)^{T}+ie^{t}(\sin t,-\cos t)^{T}`$.
3. La solución general: $`X=e^{t}\Bigl[C_1\begin{pmatrix}\cos t\\\sin t\end{pmatrix}+C_2\begin{pmatrix}\sin t\\-\cos t\end{pmatrix}\Bigr]`$.

</details>

## Problema 18.7

Resuelva el sistema $`\begin{cases}\dot x=3x-2y\\ \dot y=4x-y\end{cases}`$.

**Respuesta:** $`X=e^{t}\Bigl[C_1\begin{pmatrix}\cos2t\\\cos2t+\sin2t\end{pmatrix}+C_2\begin{pmatrix}\sin2t\\\sin2t-\cos2t\end{pmatrix}\Bigr]`$

<details>
<summary><b>Solución</b></summary>

1. Los valores propios: $`\lambda^{2}-2\lambda+5=0,\ \lambda=1\pm2i`$.
2. Los vectores propios: $`\lambda=1+2i:\ \gamma=(1,1-i)^{T}`$.
3. Las partes real e imaginaria de la solución compleja: $`\operatorname{Re},\ \operatorname{Im}\ e^{(1+2i)t}\gamma`$.
4. La solución general: $`X=e^{t}\Bigl[C_1\begin{pmatrix}\cos2t\\\cos2t+\sin2t\end{pmatrix}+C_2\begin{pmatrix}\sin2t\\\sin2t-\cos2t\end{pmatrix}\Bigr]`$.

</details>

## Problema 18.8

Resuelva el sistema $`\begin{cases}\dot x=x+y\\ \dot y=y\end{cases}`$.

**Respuesta:** $`x=(C_1+C_2t)e^{t}`$, $`y=C_2e^{t}`$

<details>
<summary><b>Solución</b></summary>

1. Los valores propios: $`(\lambda-1)^{2}=0`$.
2. Un valor propio de multiplicidad 2; buscamos una solución de la forma $`X=(\alpha+\beta t)e^{t}`$.
3. La solución general: $`x=(C_1+C_2t)e^{t},\ y=C_2e^{t}`$.

</details>

## Problema 18.9

Resuelva el sistema $`\begin{cases}\dot x=3x-y\\ \dot y=x+y\end{cases}`$.

**Respuesta:** $`x=(C_1+C_2t)e^{2t}`$, $`y=(C_1-C_2+C_2t)e^{2t}`$

<details>
<summary><b>Solución</b></summary>

1. Los valores propios: $`\lambda^{2}-4\lambda+4=0,\ \lambda=2`$.
2. Un valor propio de multiplicidad 2; buscamos una solución de la forma $`X=(\alpha+\beta t)e^{2t}`$.
3. La solución general: $`x=(C_1+C_2t)e^{2t},\ y=(C_1-C_2+C_2t)e^{2t}`$.

</details>

## Problema 18.10

Resuelva el sistema $`\begin{cases}\dot x=2x\\ \dot y=2y\end{cases}`$.

**Respuesta:** $`x=C_1e^{2t}`$, $`y=C_2e^{2t}`$

<details>
<summary><b>Solución</b></summary>

1. Un valor propio de multiplicidad 2 con dos vectores propios independientes: $`\lambda=2,\ (1,0)^{T},\ (0,1)^{T}`$.
2. La solución general: $`X=e^{2t}(C_1,C_2)^{T}`$.

Aquí el rango de $`\mathbb A-2\mathbb E`$ es $`0`$: los polinomios de la solución se reducen a constantes.

</details>
