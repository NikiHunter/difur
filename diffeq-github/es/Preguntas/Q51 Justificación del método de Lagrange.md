---
id: Q51
type: exam-question
number: 51
original: Обоснование метода Лагранжа (метода вариации произвольных постоянных).
status: draft
confidence: high
time_to_answer: 8 min
tags:
- exam
- ode/linear-inhomogeneous
---
# Q51. Justificación del método de Lagrange (método de variación de las constantes arbitrarias).

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q51 Justificación del método de Lagrange.md`](<../../../diffeq/es/Preguntas/Q51 Justificación del método de Lagrange.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Teorema 3.4.2: si $`\alpha_1,\dots,\alpha_n\in C^1(a,b)`$ satisfacen el sistema $`\sum_i\alpha_i'y_i^{(k)}=0`$ para $`k=0,\dots,n-2`$ y $`\sum_i\alpha_i'y_i^{(n-1)}=q`$, donde $`y_1,\dots,y_n`$ es un SFS de (3.4.2), entonces $`\psi=\alpha_1y_1+\dots+\alpha_ny_n`$ es solución de (3.4.1) ([L14, diap. 7](../Fuentes/Texto/Lec14-es.md#s7)). Demostración: en $`\psi',\dots,\psi^{(n-1)}`$ los términos con $`\alpha_i'`$ son 0 y en $`\psi^{(n)}`$ valen $`q`$; la sustitución da $`\sum\alpha_iL(y_i)+q=q`$ ([L14, diap. 8](../Fuentes/Texto/Lec14-es.md#s8), [diap. 9](../Fuentes/Texto/Lec14-es.md#s9)).

## Respuesta detallada

### Teorema

> **Teorema 3.4.2**
>
> Supongamos que las funciones $`\alpha_1(t),\dots,\alpha_n(t)\in C^1(a,b)`$ satisfacen el sistema de ecuaciones
> ```math
> \begin{cases}\alpha_1'y_1+\dots+\alpha_n'(t)y_n=0\\ \alpha_1'y_1'+\dots+\alpha_n'(t)y_n'=0\\ \dots\dots\dots\dots\dots\dots\dots\dots\\ \alpha_1'y_1^{(n-2)}+\dots+\alpha_n'(t)y_n^{(n-2)}=0\\ \alpha_1'y_1^{(n-1)}+\dots+\alpha_n'(t)y_n^{(n-1)}=q\end{cases}
> ```
> (anotación manuscrita: $`\alpha_1'=\alpha_1'(t)`$).
>
> Entonces la función $`\psi=\alpha_1y_1+\dots+\alpha_ny_n`$ es solución de la ecuación (3.4.1). ([L14, diap. 7](../Fuentes/Texto/Lec14-es.md#s7))
>
> *Bloque de: [Teorema que justifica el método de Lagrange](<../Conceptos/Teorema que justifica el método de Lagrange.md#thm>)*

### Demostración

<details>
<summary><b>Demostración (pizarras)</b></summary>

Mostremos que $`\psi=\alpha_1(t)y_1(t)+\dots+\alpha_n(t)y_n(t)`$ es solución de (3.4.1):
```math
\psi'=\alpha_1y_1'+\dots+\alpha_ny_n'+\underbrace{\alpha_1'y_1+\dots+\alpha_n'y_n}_{=0\ \text{por la hipótesis del teorema 3.4.2}},
```
```math
\psi''=\alpha_1y_1''+\dots+\alpha_ny_n''+\underbrace{\alpha_1'y_1'+\dots+\alpha_n'y_n'}_{=0},\qquad\dots\dots,
```
```math
\psi^{(n)}=\alpha_1y_1^{(n)}+\dots+\alpha_ny_n^{(n)}+\underbrace{\alpha_1'y_1^{(n-1)}+\dots+\alpha_n'y_n^{(n-1)}}_{=q(t)}.
```
Sustituimos $`\psi`$ en la ecuación: $`\psi^{(n)}+p_1(t)\psi^{(n-1)}+\dots+p_n(t)\psi=`$ ([L14, diap. 8](../Fuentes/Texto/Lec14-es.md#s8))
```math
=\alpha_1\underbrace{\bigl(y_1^{(n)}+p_1(t)y_1^{(n-1)}+\dots+p_n(t)y_1\bigr)}_{=0}+\alpha_2\underbrace{(\dots\dots)}_{=0}+\dots+\alpha_n\underbrace{(\dots\dots)}_{=0}+q(t)=q(t).\ ∎
```
([L14, diap. 9](../Fuentes/Texto/Lec14-es.md#s9))

*Bloque de: [Teorema que justifica el método de Lagrange](<../Conceptos/Teorema que justifica el método de Lagrange.md#proof>)*

</details>

### Método

> [!TIP]
> **Algoritmo (según los teoremas 3.4.2 y 3.4.1)**
>
> 1. Buscamos una solución particular de la forma $`\psi=\alpha_1(t)y_1+\dots+\alpha_n(t)y_n`$, donde $`\alpha_1',\dots,\alpha_n'`$ satisfacen el sistema del teorema 3.4.2 (las primeras $`n-1`$ ecuaciones valen $`0`$, la última $`q`$). ([L14, diap. 7](../Fuentes/Texto/Lec14-es.md#s7))
> 2. Del sistema hallamos $`\alpha_i'(t)`$ e integramos: $`\alpha_i(t)=\int\alpha_i'(t)dt+C_i`$ (así se hace en el ejemplo para $`n=2`$). ([L14, diap. 9](../Fuentes/Texto/Lec14-es.md#s9))
> 3. Por el [teorema 3.4.1](<../Conceptos/Teorema de la solución general de una EDLNH-n.md>) la solución general es $`x(t)=\psi(t)+c_1y_1(t)+\dots+c_ny_n(t)`$. ([L14, diap. 5](../Fuentes/Texto/Lec14-es.md#s5))
>
> *Bloque de: [Método de Lagrange](<../Conceptos/Método de Lagrange.md#algo>)*

### Ejemplo

> **Ejemplo (pizarra)**
>
> $`x''+p_1(t)x'+p_2(t)x=f(t)`$; $`x_1,x_2`$ es un SFS de la ecuación homogénea.
> ```math
> \begin{cases}x_1\alpha_1'+x_2\alpha_2'=0\\ x_1'\alpha_1'+x_2'\alpha_2'=f(t)\end{cases}
> \ \Rightarrow\ \alpha_1'(t)=-\frac{x_2f(t)}{W[x_1x_2]},\qquad\alpha_2'(t)=+\frac{x_1f(t)}{W[x_1x_2]}
> ```
> (el signo de $`\alpha_2'`$ y $`\alpha_2`$ está corregido — ⟦M-L14P09⟧)
> ```math
> \Rightarrow\ \alpha_1(t)=-\int\frac{x_2f(t)}{W[x_1,x_2]}dt+C_1,\qquad\alpha_2(t)=+\int\frac{x_1f(t)}{W[x_1,x_2]}dt+C_2.
> ```
> ([L14, diap. 9](../Fuentes/Texto/Lec14-es.md#s9))
>
> *Bloque de: [Ejemplo — método de Lagrange para n = 2](<../Ejemplos/Ejemplo — método de Lagrange para n = 2.md#example>)*

> [!IMPORTANT]
> **Resolubilidad del sistema para $`\alpha_i'`$**
>
> Las diapositivas no explican por qué el sistema del teorema 3.4.2 tiene solución ([L14, diap. 7](../Fuentes/Texto/Lec14-es.md#s7)).

## Esquema de la respuesta (qué decir, por orden)

1. La idea: buscar $`\psi=\sum\alpha_i(t)y_i`$.
2. El sistema para $`\alpha_i'`$ (teorema 3.4.2).
3. Derivadas sucesivas de $`\psi`$: los términos con $`\alpha_i'`$ dan 0, y en $`\psi^{(n)}`$ dan $`q`$.
4. Sustitución: $`L(\psi)=q`$.
5. Ejemplo $`n=2`$ (regla de Cramer).

## Qué más pueden preguntar

- Ejemplo $`n=2`$ ([L14, diap. 9](../Fuentes/Texto/Lec14-es.md#s9)).
- La solución general: por el teorema 3.4.1 ([L14, diap. 5](../Fuentes/Texto/Lec14-es.md#s5)).
- El método de Lagrange para sistemas — Q60 ([L15, diap. 26](../Fuentes/Texto/Lec15-es.md#s26)).

## Errores típicos

- En el ejemplo $`n=2`$ la pizarra tiene un signo erróneo: lo correcto es $`\alpha_2'=+\frac{x_1f}{W}`$ ⟦M-L14P09⟧ ([L14, diap. 9](../Fuentes/Texto/Lec14-es.md#s9)).
- El objetivo de la lección habla de coeficientes constantes, pero el teorema 3.4.2 también vale para $`p_i(t)`$ variables ⟦A-L14P03⟧ ([L14, diap. 3](../Fuentes/Texto/Lec14-es.md#s3)).

## Preguntas relacionadas

- [Q50 Solución general de una EDLNH-n](<Q50 Solución general de una EDLNH-n.md>) — Solución general de una ecuación diferencial lineal no homogénea de orden n.
- [Q60 Justificación del método de Lagrange para sistemas lineales](<Q60 Justificación del método de Lagrange para sistemas lineales.md>) — Justificación del método de Lagrange para sistemas lineales (método de variación de la constante arbitraria).
- [Q45 Teorema de la solución general de una EDLH-n](<Q45 Teorema de la solución general de una EDLH-n.md>) — Teorema de la solución general de una EDLH-n.

## Tarjetas

#flashcards/ode

- **¿El sistema para $`\alpha_i'`$ en el método de Lagrange?** — $`\sum\alpha_i'y_i^{(k)}=0`$, $`k=0,\dots,n-2`$; $`\sum\alpha_i'y_i^{(n-1)}=q`$ ([L14, diap. 7](../Fuentes/Texto/Lec14-es.md#s7))
- **¿$`\alpha_1'`$, $`\alpha_2'`$ para $`n=2`$?** — $`\alpha_1'=-\frac{x_2f}{W}`$, $`\alpha_2'=+\frac{x_1f}{W}`$, $`W=x_1x_2'-x_2x_1'`$ (el signo de $`\alpha_2'`$ en la pizarra es erróneo) ([L14, diap. 9](../Fuentes/Texto/Lec14-es.md#s9))

## Fuentes

- [L14, diap. 3](../Fuentes/Texto/Lec14-es.md#s3) · [transcripción Lec14, diapositiva 3](../Fuentes/Texto/Lec14-es.md#s3)
- [L14, diap. 5](../Fuentes/Texto/Lec14-es.md#s5) · [transcripción Lec14, diapositiva 5](../Fuentes/Texto/Lec14-es.md#s5)
- [L14, diap. 7](../Fuentes/Texto/Lec14-es.md#s7) · [transcripción Lec14, diapositiva 7](../Fuentes/Texto/Lec14-es.md#s7)
- [L14, diap. 8](../Fuentes/Texto/Lec14-es.md#s8) · [transcripción Lec14, diapositiva 8](../Fuentes/Texto/Lec14-es.md#s8)
- [L14, diap. 9](../Fuentes/Texto/Lec14-es.md#s9) · [transcripción Lec14, diapositiva 9](../Fuentes/Texto/Lec14-es.md#s9)
- [L15, diap. 26](../Fuentes/Texto/Lec15-es.md#s26) · [transcripción Lec15, diapositiva 26](../Fuentes/Texto/Lec15-es.md#s26)

Notas: [Teorema que justifica el método de Lagrange](<../Conceptos/Teorema que justifica el método de Lagrange.md>), [Método de Lagrange](<../Conceptos/Método de Lagrange.md>), [Ejemplo — método de Lagrange para n = 2](<../Ejemplos/Ejemplo — método de Lagrange para n = 2.md>)
