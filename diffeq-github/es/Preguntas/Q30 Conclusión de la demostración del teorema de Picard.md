---
id: Q30
type: exam-question
number: 30
original: Завершение доказательства теоремы Пикара.
status: draft
confidence: medium
time_to_answer: 5 min
tags:
- exam
- ode/picard
---
# Q30. Final de la demostración del teorema de Picard.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q30 Conclusión de la demostración del teorema de Picard.md`](<../../../diffeq/es/Preguntas/Q30 Conclusión de la demostración del teorema de Picard.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Lema 2.4.5: el límite $`\varphi`$ de las aproximaciones de Picard es solución de la ecuación integral ([L9, diap. 8](../Fuentes/Texto/Lec09-es.md#s8)). $`\varphi`$ es continua por ser límite uniforme, $`(t,\varphi(t))\in R`$ por ser cerrado $`R`$; pasamos al límite en $`\varphi_{m+1}=x_0+\int_{t_0}^tf(s,\varphi_m(s))ds`$ ([L9, diap. 9](../Fuentes/Texto/Lec09-es.md#s9)): $`|\int f(s,\varphi_m)ds-\int f(s,\varphi)ds|\le Lh\max|\varphi_m-\varphi|\to0`$ — «¡Y el teorema de Picard queda demostrado!» ([L9, diap. 10](../Fuentes/Texto/Lec09-es.md#s10)).

## Respuesta detallada

### Teorema

> **Lema 2.4.5**
>
> La función $`\varphi(t)`$ es solución de la ecuación integral. ([L9, diap. 8](../Fuentes/Texto/Lec09-es.md#s8))
>
> *Bloque de: [Lema del límite de las iteraciones de Picard](<../Conceptos/Lema del límite de las iteraciones de Picard.md#thm>)*

### Demostración

<details>
<summary><b>Demostración (pizarras)</b></summary>

**1.** $`\varphi_m`$ son continuas, $`\varphi`$ es el límite uniforme $`\Rightarrow`$ $`\varphi`$ es continua ✓.

**2.** Consideremos $`t\in[t_0,t_0+h]`$: $`(t,\varphi_m(t))\in R`$, cuando $`m\mapsto\infty`$ $`\to(t,\varphi(t))`$; $`R`$ es cerrado $`\Rightarrow`$ $`(t,\varphi(t))\in R\subset G`$ ✓.

**3.** $`\varphi_{m+1}(t)=x_0+\displaystyle\int_{t_0}^{t}f(s,\varphi_m(s))ds`$; cuando $`m\mapsto\infty`$: $`\varphi(t)=x_0+\ ?`$ Demostremos que $`\displaystyle\int_{t_0}^{t}f(s,\varphi_m(s))ds\xrightarrow[m\to\infty]{}\int_{t_0}^{t}f(s,\varphi(s))ds`$. ([L9, diap. 9](../Fuentes/Texto/Lec09-es.md#s9))

Consideremos la diferencia
```math
\Bigl|\int_{t_0}^{t}f(s,\varphi_m(s))ds-\int_{t_0}^{t}f(s,\varphi(s))ds\Bigr|\le\int_{t_0}^{t}|f(s,\varphi_m(s))-f(s,\varphi(s))|ds\le\int_{t_0}^{t}L\,|\varphi_m(s)-\varphi(s)|ds\ \le
```
($`f\in\mathrm{Lip}_{x,loc}(G)`$, $`(s,\varphi_m(s))\in R\subset G`$, $`(s,\varphi(s))\in R\subset G`$, $`R`$ es compacto $`\Rightarrow`$ $`|f(s,\varphi_m(s))-f(s,\varphi(s))|\le L|\varphi_m(s)-\varphi(s)|`$; $`|\varphi_m(s)-\varphi(s)|\le\max_{t\in[t_0,t_0+h]}|\varphi_m(t)-\varphi(t)|`$)
```math
\le L\max_{t\in[t_0,t_0+h]}|\varphi_m(t)-\varphi(t)|\cdot\underbrace{(t-t_0)}_{\le h}\xrightarrow[m\to\infty]{}0,\quad\text{pues}\ \varphi_m\rightrightarrows\varphi.
```
**¡Y el teorema de Picard queda demostrado!** ☺ ∎ ([L9, diap. 10](../Fuentes/Texto/Lec09-es.md#s10))

*Bloque de: [Lema del límite de las iteraciones de Picard](<../Conceptos/Lema del límite de las iteraciones de Picard.md#proof>)*

</details>

<details>
<summary><b>Esquema de los pasos siguientes</b></summary>

1. [Lema 2.4.2](<../Conceptos/Lema de las propiedades de las iteraciones de Picard.md>): todas las $`\varphi_m`$ están definidas y son continuas en $`[t_0,t_0+h]`$, y $`(t,\varphi_m(t))\in R`$. ([L8, diap. 8](../Fuentes/Texto/Lec08-es.md#s8))
2. [Lema 2.4.3](<../Conceptos/Lema de la estimación de las iteraciones de Picard.md>): $`|\varphi_{m+1}(t)-\varphi_m(t)|\leqslant\dfrac ML\dfrac{[L(t-t_0)]^{m+1}}{(m+1)!}`$. ([L8, diap. 11](../Fuentes/Texto/Lec08-es.md#s11))
3. [Lema 2.4.4](<../Conceptos/Lema de la convergencia uniforme de las iteraciones de Picard.md>): $`\varphi_m(t)\rightrightarrows\varphi(t)`$ en $`[t_0,t_0+h]`$. ([L9, diap. 5](../Fuentes/Texto/Lec09-es.md#s5))
4. [Lema 2.4.5](<../Conceptos/Lema del límite de las iteraciones de Picard.md>): $`\varphi(t)`$ es solución de la ecuación integral. «¡Y el teorema de Picard queda demostrado!» ([L9, diap. 8](../Fuentes/Texto/Lec09-es.md#s8), [diap. 10](../Fuentes/Texto/Lec09-es.md#s10))

*Bloque de: [Teorema de Picard](<../Conceptos/Teorema de Picard.md#proof-end>)*

</details>

> [!IMPORTANT]
> **El segmento $`[t_0-h,t_0]`$**
>
> La solución se construye en $`[t_0,t_0+h]`$ ([L8, diap. 6](../Fuentes/Texto/Lec08-es.md#s6)).

## Esquema de la respuesta (qué decir, por orden)

1. El enunciado del lema 2.4.5.
2. 1) Continuidad del límite.
3. 2) $`(t,\varphi(t))\in R`$.
4. 3) Paso al límite bajo la integral mediante la condición de Lipschitz en un compacto.
5. Conclusión: solución de la ecuación integral ⇒ solución del problema de Cauchy (lema 2.4.1).

## Qué más pueden preguntar

- Por qué una solución de la ecuación integral es solución del problema de Cauchy: lema 2.4.1 ([L8, diap. 5](../Fuentes/Texto/Lec08-es.md#s5)).

## Errores típicos

- Para estimar la diferencia de las integrales hace falta la lipschitzianidad en el compacto $`R`$, no solo la continuidad de $`f`$ ([L9, diap. 10](../Fuentes/Texto/Lec09-es.md#s10)).

## Preguntas relacionadas

- [Q29 Lema de la convergencia uniforme de las iteraciones de Picard](<Q29 Lema de la convergencia uniforme de las iteraciones de Picard.md>) — Lema de la convergencia uniforme de las aproximaciones de Picard.
- [Q26 Teorema de Picard e inicio de su demostración](<Q26 Teorema de Picard e inicio de su demostración.md>) — Teorema de Picard y comienzo de su demostración.
- [Q33 Teorema de unicidad](<Q33 Teorema de unicidad.md>) — Teorema de unicidad.

## Tarjetas

#flashcards/ode

- **¿Cómo se estima la diferencia de las integrales en el lema 2.4.5?** — $`\le L\max_{[t_0,t_0+h]}|\varphi_m-\varphi|\cdot(t-t_0)\le Lh\max|\varphi_m-\varphi|\to0`$ ([L9, diap. 10](../Fuentes/Texto/Lec09-es.md#s10))

## Fuentes

- [L8, diap. 5](../Fuentes/Texto/Lec08-es.md#s5) · [transcripción Lec08, diapositiva 5](../Fuentes/Texto/Lec08-es.md#s5)
- [L8, diap. 6](../Fuentes/Texto/Lec08-es.md#s6) · [transcripción Lec08, diapositiva 6](../Fuentes/Texto/Lec08-es.md#s6)
- [L8, diap. 8](../Fuentes/Texto/Lec08-es.md#s8) · [transcripción Lec08, diapositiva 8](../Fuentes/Texto/Lec08-es.md#s8)
- [L8, diap. 11](../Fuentes/Texto/Lec08-es.md#s11) · [transcripción Lec08, diapositiva 11](../Fuentes/Texto/Lec08-es.md#s11)
- [L9, diap. 5](../Fuentes/Texto/Lec09-es.md#s5) · [transcripción Lec09, diapositiva 5](../Fuentes/Texto/Lec09-es.md#s5)
- [L9, diap. 8](../Fuentes/Texto/Lec09-es.md#s8) · [transcripción Lec09, diapositiva 8](../Fuentes/Texto/Lec09-es.md#s8)
- [L9, diap. 9](../Fuentes/Texto/Lec09-es.md#s9) · [transcripción Lec09, diapositiva 9](../Fuentes/Texto/Lec09-es.md#s9)
- [L9, diap. 10](../Fuentes/Texto/Lec09-es.md#s10) · [transcripción Lec09, diapositiva 10](../Fuentes/Texto/Lec09-es.md#s10)

Notas: [Lema del límite de las iteraciones de Picard](<../Conceptos/Lema del límite de las iteraciones de Picard.md>), [Teorema de Picard](<../Conceptos/Teorema de Picard.md>)
