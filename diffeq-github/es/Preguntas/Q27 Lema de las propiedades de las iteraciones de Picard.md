---
id: Q27
type: exam-question
number: 27
original: Лемма о свойствах пикаровских приближений.
status: draft
confidence: high
time_to_answer: 5 min
tags:
- exam
- ode/picard
---
# Q27. Lema sobre las propiedades de las aproximaciones de Picard.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q27 Lema de las propiedades de las iteraciones de Picard.md`](<../../../diffeq/es/Preguntas/Q27 Lema de las propiedades de las iteraciones de Picard.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Lema 2.4.2: todas las aproximaciones de Picard $`\varphi_m`$ están definidas y son continuas en $`[t_0,t_0+h]`$, y $`(t,\varphi_m(t))\in R`$ ([L8, diap. 8](../Fuentes/Texto/Lec08-es.md#s8)). Inducción sobre $`m`$: $`\varphi_0\equiv x_0`$; si $`(s,\varphi_m(s))\in R`$, entonces $`f(s,\varphi_m(s))`$ está definida y es continua, la integral es continua ([L8, diap. 9](../Fuentes/Texto/Lec08-es.md#s9)) y $`|\varphi_{m+1}(t)-x_0|\le M|t-t_0|\le Mh\le b`$ ([L8, diap. 10](../Fuentes/Texto/Lec08-es.md#s10)).

## Respuesta detallada

### Definiciones

> **Aproximaciones de Picard (pizarra)**
>
> Construimos la sucesión de aproximaciones de Picard $`\varphi_0(t),\varphi_1(t),\varphi_2(t),\dots,\varphi_m(t),\dots`$:
> ```math
> \varphi_0(t)\equiv x_0,\qquad\varphi_{m+1}(t):=x_0+\int_{t_0}^{t}f(s,\varphi_m(s))ds\qquad\forall m\ge0,\quad\forall t\in[t_0,t_0+h]
> ```
> $`\Rightarrow`$ $`\exists\{\varphi_m(t)\}`$, $`m\ge0`$. ([L8, diap. 7](../Fuentes/Texto/Lec08-es.md#s7))
>
> *Bloque de: [Iteraciones de Picard](<../Conceptos/Iteraciones de Picard.md#def>)*

### Teorema

> **Lema 2.4.2**
>
> Todas las iteraciones de Picard $`\varphi_m`$ están definidas y son continuas en $`[t_0,t_0+h]`$ y
> ```math
> (t,\varphi_m(t))\in R,\qquad\forall m\geqslant0,\qquad\forall t\in[t_0,t_0+h].
> ```
> ([L8, diap. 8](../Fuentes/Texto/Lec08-es.md#s8))
>
> *Bloque de: [Lema de las propiedades de las iteraciones de Picard](<../Conceptos/Lema de las propiedades de las iteraciones de Picard.md#thm>)*

### Demostración

<details>
<summary><b>Demostración (pizarras) — inducción sobre $`m`$</b></summary>

**Base:** $`m=0`$. $`\varphi_0(t)\equiv x_0`$ es una función constante, continua y definida en todo $`R`$; $`(t_0,\varphi(t_0))=(t_0,x_0)\in R`$ ✓.

**Hipótesis de inducción:** el enunciado del lema se cumple para $`\varphi_0,\varphi_1,\varphi_2,\dots,\varphi_m`$.

**Paso de inducción:** $`m\mapsto m+1`$: $`\varphi_{m+1}(t)=x_0+\displaystyle\int_{t_0}^{t}f(s,\varphi_m(s))ds`$.
$`(s,\varphi_m(s))\in R\subset G`$ $`\Rightarrow`$ $`f(s,\varphi_m(s))`$ está definida; $`\varphi_m`$, $`f`$ son continuas $`\Rightarrow`$ $`f(s,\varphi_m(s))`$ es continua $`\Rightarrow`$ $`\int_{t_0}^tf(s,\varphi_m(s))ds`$ está definida y es continua $`\Rightarrow`$ $`\varphi_{m+1}`$ está definida y es continua.
```math
(t,\varphi_{m+1}(t))\overset{?}{\in}R=\{(t,x)\in G:|t-t_0|\le a,\ |x-x_0|\le b\}
```
([L8, diap. 9](../Fuentes/Texto/Lec08-es.md#s9))

$`t\in[t_0,t_0+h]`$ $`\Rightarrow`$ $`|t-t_0|\le h\le a`$;
```math
|\varphi_{m+1}(t)-x_0|=\Bigl|\int_{t_0}^{t}f(s,\varphi_m(s))ds\Bigr|\le\int_{t_0}^{t}\underbrace{|f(s,\varphi_m(s))|}_{\le M}ds\le\int_{t_0}^{t}M\,ds=M|t-t_0|\le M\cdot h\le b
```
(pues $`t\in[t_0,t_0+h]`$; la última desigualdad, por la elección de $`h`$). ∎ ([L8, diap. 10](../Fuentes/Texto/Lec08-es.md#s10))

*Bloque de: [Lema de las propiedades de las iteraciones de Picard](<../Conceptos/Lema de las propiedades de las iteraciones de Picard.md#proof>)*

</details>

## Esquema de la respuesta (qué decir, por orden)

1. El enunciado del lema 2.4.2.
2. Base: $`\varphi_0\equiv x_0`$.
3. Paso: $`\varphi_{m+1}`$ está definida y es continua.
4. Paso: $`(t,\varphi_{m+1}(t))\in R`$, la estimación $`|\varphi_{m+1}-x_0|\le Mh\le b`$.

## Qué más pueden preguntar

- Para qué sirve el lema: sin $`(t,\varphi_m(t))\in R`$ no se puede aplicar $`|f|\le M`$ ni la condición de Lipschitz en un compacto ([L8, diap. 12](../Fuentes/Texto/Lec08-es.md#s12)).

## Errores típicos

- La desigualdad clave $`Mh\le b`$, por la elección de $`h=\min\{a,\frac bM\}`$ ([L8, diap. 10](../Fuentes/Texto/Lec08-es.md#s10)).
- Se comprueban las dos condiciones: $`|t-t_0|\le h\le a`$ y $`|x-x_0|\le b`$ ([L8, diap. 10](../Fuentes/Texto/Lec08-es.md#s10)).

## Preguntas relacionadas

- [Q26 Teorema de Picard e inicio de su demostración](<Q26 Teorema de Picard e inicio de su demostración.md>) — Teorema de Picard y comienzo de su demostración.
- [Q28 Lema de la estimación de las iteraciones de Picard](<Q28 Lema de la estimación de las iteraciones de Picard.md>) — Lema de la estimación de las aproximaciones de Picard.

## Tarjetas

#flashcards/ode

- **¿Lema 2.4.2 de las aproximaciones de Picard?** — Todas las $`\varphi_m`$ están definidas y son continuas en $`[t_0,t_0+h]`$, y $`(t,\varphi_m(t))\in R`$ ([L8, diap. 8](../Fuentes/Texto/Lec08-es.md#s8))

## Fuentes

- [L8, diap. 7](../Fuentes/Texto/Lec08-es.md#s7) · [transcripción Lec08, diapositiva 7](../Fuentes/Texto/Lec08-es.md#s7)
- [L8, diap. 8](../Fuentes/Texto/Lec08-es.md#s8) · [transcripción Lec08, diapositiva 8](../Fuentes/Texto/Lec08-es.md#s8)
- [L8, diap. 9](../Fuentes/Texto/Lec08-es.md#s9) · [transcripción Lec08, diapositiva 9](../Fuentes/Texto/Lec08-es.md#s9)
- [L8, diap. 10](../Fuentes/Texto/Lec08-es.md#s10) · [transcripción Lec08, diapositiva 10](../Fuentes/Texto/Lec08-es.md#s10)
- [L8, diap. 12](../Fuentes/Texto/Lec08-es.md#s12) · [transcripción Lec08, diapositiva 12](../Fuentes/Texto/Lec08-es.md#s12)

Notas: [Iteraciones de Picard](<../Conceptos/Iteraciones de Picard.md>), [Lema de las propiedades de las iteraciones de Picard](<../Conceptos/Lema de las propiedades de las iteraciones de Picard.md>)
