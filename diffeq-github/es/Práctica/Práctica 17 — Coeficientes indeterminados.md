---
id: practice-17
type: practice
status: checked-with-sympy
tags:
- practice
- added-by-claude
- ode/linear-inhomogeneous
added_by: claude
---
# Práctica 17 — Coeficientes indeterminados

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Práctica/Práctica 17 — Coeficientes indeterminados.md`](<../../../diffeq/es/Práctica/Práctica 17 — Coeficientes indeterminados.md>). Edite la fuente, no este archivo.

> [!NOTE]
> **Añadido por Claude — no procede de las clases**
>
> Los problemas se escribieron para esta bóveda al estilo de los problemarios clásicos (el problemario de ecuaciones diferenciales de A. F. Filíppov y otros parecidos); ninguno está copiado de un libro.
> Cada respuesta se comprueba con sympy sustituyéndola en la ecuación y en las condiciones iniciales (`python3 scripts/build_practice.py --check`).
>
> Este método **no forma parte del curso** — es un complemento para practicar.

Teoría: [Ecuación lineal no homogénea de orden n](<../Conceptos/Ecuación lineal no homogénea de orden n.md>), [Método de Lagrange](<../Conceptos/Método de Lagrange.md>).

Para un segundo miembro $`P(x)e^{\alpha x}`$ se busca una solución particular $`x^{s}Q(x)e^{\alpha x}`$, donde $`s`$ es la multiplicidad de $`\alpha`$ como raíz del polinomio característico. El método de Lagrange da el mismo resultado.

## Problema 17.1

Halle la solución general de $`y''-3y'+2y=4x`$; busque una solución particular por coeficientes indeterminados.

**Respuesta:** $`y=C_1e^{x}+C_2e^{2x}+2x+3`$

<details>
<summary><b>Solución</b></summary>

1. El segundo miembro es un cuasipolinomio; buscamos una solución particular de la forma $`\tilde y=ax+b`$.
2. Sustituimos y comparamos los coeficientes: $`-3a+2(ax+b)=4x\Rightarrow a=2,\ b=3`$.
3. La solución general: $`y=C_1e^{x}+C_2e^{2x}+2x+3`$.

</details>

## Problema 17.2

Halle la solución general de $`y''+y=x^{2}`$; busque una solución particular por coeficientes indeterminados.

**Respuesta:** $`y=C_1\cos x+C_2\sin x+x^{2}-2`$

<details>
<summary><b>Solución</b></summary>

1. El segundo miembro es un cuasipolinomio; buscamos una solución particular de la forma $`\tilde y=ax^{2}+bx+c`$.
2. Sustituimos y comparamos los coeficientes: $`2a+ax^{2}+bx+c=x^{2}\Rightarrow a=1,\ b=0,\ c=-2`$.
3. La solución general: $`y=C_1\cos x+C_2\sin x+x^{2}-2`$.

</details>

## Problema 17.3

Halle la solución general de $`y''-y=e^{2x}`$; busque una solución particular por coeficientes indeterminados.

**Respuesta:** $`y=C_1e^{x}+C_2e^{-x}+\dfrac{e^{2x}}{3}`$

<details>
<summary><b>Solución</b></summary>

1. El segundo miembro es un cuasipolinomio; buscamos una solución particular de la forma $`\tilde y=ae^{2x}`$.
2. Sustituimos y comparamos los coeficientes: $`4a-a=1,\ a=\tfrac13`$.
3. La solución general: $`y=C_1e^{x}+C_2e^{-x}+\tfrac13e^{2x}`$.

</details>

## Problema 17.4

Halle la solución general de $`y''-y=e^{x}`$; busque una solución particular por coeficientes indeterminados.

**Respuesta:** $`y=C_1e^{x}+C_2e^{-x}+\dfrac{x}{2}e^{x}`$

<details>
<summary><b>Solución</b></summary>

1. El exponente $`\alpha=1`$ es raíz del polinomio característico, de ahí el factor $`x`$ (resonancia).
2. El segundo miembro es un cuasipolinomio; buscamos una solución particular de la forma $`\tilde y=axe^{x}`$.
3. Sustituimos y comparamos los coeficientes: $`2ae^{x}=e^{x},\ a=\tfrac12`$.
4. La solución general: $`y=C_1e^{x}+C_2e^{-x}+\tfrac12xe^{x}`$.

</details>

## Problema 17.5

Halle la solución general de $`y''+y=\cos x`$; busque una solución particular por coeficientes indeterminados.

**Respuesta:** $`y=C_1\cos x+C_2\sin x+\dfrac{x}{2}\sin x`$

<details>
<summary><b>Solución</b></summary>

1. El exponente $`\alpha=i`$ es raíz del polinomio característico, de ahí el factor $`x`$ (resonancia).
2. El segundo miembro es un cuasipolinomio; buscamos una solución particular de la forma $`\tilde y=x(a\cos x+b\sin x)`$.
3. Sustituimos y comparamos los coeficientes: $`-2a\sin x+2b\cos x=\cos x\Rightarrow a=0,\ b=\tfrac12`$.
4. La solución general: $`y=C_1\cos x+C_2\sin x+\tfrac12x\sin x`$.

</details>

## Problema 17.6

Halle la solución general de $`y''+2y'+y=e^{-x}`$; busque una solución particular por coeficientes indeterminados.

**Respuesta:** $`y=(C_1+C_2x)e^{-x}+\dfrac{x^{2}}{2}e^{-x}`$

<details>
<summary><b>Solución</b></summary>

1. El exponente $`\alpha=-1\ (k=2)`$ es raíz del polinomio característico, de ahí el factor $`x`$ (resonancia).
2. El segundo miembro es un cuasipolinomio; buscamos una solución particular de la forma $`\tilde y=ax^{2}e^{-x}`$.
3. Sustituimos y comparamos los coeficientes: $`2ae^{-x}=e^{-x},\ a=\tfrac12`$.
4. La solución general: $`y=(C_1+C_2x)e^{-x}+\tfrac12x^{2}e^{-x}`$.

</details>
