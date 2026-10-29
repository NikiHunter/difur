---
id: practice-01
type: practice
status: checked-with-sympy
tags:
- practice
- added-by-claude
- ode/first-order
added_by: claude
---
# Práctica 01 — Campo de direcciones e isoclinas

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Práctica/Práctica 01 — Campo de direcciones e isoclinas.md`](<../../../diffeq/es/Práctica/Práctica 01 — Campo de direcciones e isoclinas.md>). Edite la fuente, no este archivo.

> [!NOTE]
> **Añadido por Claude — no procede de las clases**
>
> Los problemas se escribieron para esta bóveda al estilo de los problemarios clásicos (el problemario de ecuaciones diferenciales de A. F. Filíppov y otros parecidos); ninguno está copiado de un libro.
> Cada respuesta se comprueba con sympy sustituyéndola en la ecuación y en las condiciones iniciales (`python3 scripts/build_practice.py --check`).

Teoría: [Campo de direcciones](<../Conceptos/Campo de direcciones.md>), [Método de las isoclinas](<../Conceptos/Método de las isoclinas.md>).

## Problema 1.1

Halle las isoclinas de $`y'=x+y`$. ¿Qué isoclina es ella misma una curva integral?

**Respuesta:** Las isoclinas son las rectas $`x+y=k`$ de pendiente $`-1`$; la isoclina $`k=-1`$, es decir, $`y=-x-1`$, es una curva integral.

<details>
<summary><b>Solución</b></summary>

1. La isoclina de nivel $`k`$: $`f(x,y)=k`$, es decir, $`x+y=k`$.
2. Una isoclina es curva integral si su pendiente es igual a $`k`$: $`y=-x-1:\ y'=-1=x+y`$.

</details>

## Problema 1.2

Halle las isoclinas de $`y'=x^{2}+y^{2}`$ y los puntos donde el campo de direcciones es horizontal.

**Respuesta:** Las isoclinas $`x^{2}+y^{2}=k`$, $`k>0`$, son circunferencias de radio $`\sqrt k`$; el campo solo es horizontal en $`(0,0)`$.

<details>
<summary><b>Solución</b></summary>

1. La isoclina de nivel $`k`$: $`f(x,y)=k`$, es decir, $`x^{2}+y^{2}=k`$.
2. Los elementos horizontales del campo forman la isoclina $`k=0`$: $`x^{2}+y^{2}=0\iff(x,y)=(0,0)`$.

</details>

## Problema 1.3

Halle las isoclinas de $`y'=y-x^{2}`$. ¿Dónde crecen las soluciones? Compruebe que la parábola $`y=x^{2}+2x+2`$ es una curva integral.

**Respuesta:** Las isoclinas son las parábolas $`y=x^{2}+k`$; las soluciones crecen por encima de la parábola $`y=x^{2}`$ y decrecen por debajo; la parábola $`y=x^{2}+2x+2`$ es una curva integral.

<details>
<summary><b>Solución</b></summary>

1. La isoclina de nivel $`k`$: $`f(x,y)=k`$, es decir, $`y-x^{2}=k\iff y=x^{2}+k`$.
2. Las soluciones crecen donde $`y'>0`$: $`y'>0\iff y>x^{2}`$.
3. Comprobación por sustitución: $`y=x^{2}+2x+2:\ y'=2x+2=y-x^{2}`$.

</details>

## Problema 1.4

Halle las isoclinas de $`y'=\dfrac{y}{x}`$ ($`x\neq0`$) y muestre que cada una es una curva integral.

**Respuesta:** Las isoclinas son las rectas $`y=kx`$; cada una es una curva integral (en los semiplanos $`x>0`$ y $`x<0`$).

<details>
<summary><b>Solución</b></summary>

1. La isoclina de nivel $`k`$: $`f(x,y)=k`$, es decir, $`\dfrac{y}{x}=k\iff y=kx`$.
2. Una isoclina es curva integral si su pendiente es igual a $`k`$: $`y=kx:\ y'=k=\dfrac{y}{x}`$.

</details>
