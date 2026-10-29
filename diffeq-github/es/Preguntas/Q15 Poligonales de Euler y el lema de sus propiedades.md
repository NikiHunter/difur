---
id: Q15
type: exam-question
number: 15
original: Ломаные Эйлера. Лемма о свойствах ломаных Эйлера.
status: draft
confidence: high
time_to_answer: 8 min
tags:
- exam
- ode/peano
---
# Q15. Poligonales de Euler. Lema sobre las propiedades de las poligonales de Euler.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q15 Poligonales de Euler y el lema de sus propiedades.md`](<../../../diffeq/es/Preguntas/Q15 Poligonales de Euler y el lema de sus propiedades.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> La poligonal de Euler sobre la partición $`t_0<t_1<\dots<t_k=t_0+h`$: $`g(t)=g(t_m)+f(t_m,g(t_m))(t-t_m)`$ en $`[t_m,t_{m+1}]`$, $`g(t_0)=x_0`$; $`g'`$ es constante a trozos y discontinua en los nodos ([L5, diap. 7](../Fuentes/Texto/Lec05-es.md#s7)). Lema 1.4.2: $`g`$ está definida en $`[t_0,t_0+h]`$, $`(t,g(t))\in R`$ y $`g(t)=x_0+\int_{t_0}^tg'(s)ds`$; la demostración es por inducción sobre $`m`$ con la estimación $`|g(t)-x_0|\le Mh\le b`$ ([L5, diap. 8](../Fuentes/Texto/Lec05-es.md#s8), [diap. 9](../Fuentes/Texto/Lec05-es.md#s9), [diap. 10](../Fuentes/Texto/Lec05-es.md#s10)).

## Respuesta detallada

### Definiciones

> **Poligonal de Euler (según la diapositiva)**
>
> ```math
> g(t)=\begin{cases}x_0+f(t_0,x_0)(t-t_0), & t\in[t_0,t_1]\\ g(t_1)+f(t_1,g(t_1))(t-t_1), & t\in[t_1,t_2]\\ \dots\dots\dots & \dots\\ g(t_m)+f(t_m,g(t_m))(t-t_m), & t\in[t_m,t_{m+1}]\end{cases}
> ```
> Convenimos en que $`g'(t_0)=f(t_0,x_0)`$, $`g'(t_k)=f(t_k,g(t_k))`$.
>
> Hemos definido la función $`g'(t)`$. Por supuesto, no será continua (tendrá saltos en los puntos $`t_0,t_1,\dots`$). ([L5, diap. 7](../Fuentes/Texto/Lec05-es.md#s7))
>
> *Bloque de: [Poligonal de Euler](<../Conceptos/Poligonal de Euler.md#def>)*

### Teorema

> **Lema 1.4.2**
>
> Sea $`t_0<t_1<\dots<t_k=t_0+h`$. Entonces la poligonal de Euler $`g(t)`$ tiene las propiedades siguientes:
> 1. $`g(t)`$ está definida en $`[t_0,t_0+h]`$;
> 2. $`(t,g(t))\in R`$, $`t\in[t_0,t_0+h]`$;
> 3. $`g(t)=x_0+\displaystyle\int_{t_0}^{t}g'(s)ds`$, $`t\in[t_0,t_0+h]`$.
>
> ([L5, diap. 8](../Fuentes/Texto/Lec05-es.md#s8))
>
> *Bloque de: [Lema de las propiedades de las poligonales de Euler](<../Conceptos/Lema de las propiedades de las poligonales de Euler.md#thm>)*

### Demostración

<details>
<summary><b>Demostración (pizarras)</b></summary>

Demostraremos el lema para $`[t_0,t_m]`$, $`m=1,2,\dots,k-1`$, y luego haremos inducción sobre $`m`$.

**Base** ($`m=1`$): $`[t_0,t_1]`$ $`\Rightarrow`$ en $`[t_0,t_1]`$ $`g(t)=x_0+f(t_0,x_0)(t-t_0)`$ $`\Rightarrow`$ $`g(t)`$ está definida $`\Rightarrow`$ 1) ✓.

3) $`g'(t)=f(t_0,x_0)`$, $`t\in[t_0,t_1)`$; $`x_0+\displaystyle\int_{t_0}^{t}g'(s)ds=x_0+\int_{t_0}^{t}f(t_0,x_0)ds=x_0+f(t_0,x_0)(t-t_0)=g(t)`$ ✓.

2) $`(t_0,x_0)\in R`$ $`\Rightarrow`$ $`|f(t_0,x_0)|\le M`$;
```math
|g(t)-x_0|=\Bigl|\int_{t_0}^{t}g'(s)ds\Bigr|=\Bigl|\int_{t_0}^{t}f(t_0,x_0)ds\Bigr|\le|f(t_0,x_0)|\cdot|t-t_0|\le M\cdot h\le M\cdot\frac bM=b;
```
$`(t,g(t))`$: $`|t-t_0|\le h\le a`$, $`|g(t)-x_0|\le b`$ $`\Rightarrow`$ $`(t,g(t))\in R`$ ✓. ¡Es decir, la base de inducción ($`m=1`$) está comprobada! ([L5, diap. 9](../Fuentes/Texto/Lec05-es.md#s9))

**Hipótesis de inducción:** en los intervalos $`[t_0,t_m]`$ los tres enunciados del lema están demostrados.

**Paso de inducción:** $`[t_0,t_m]\longmapsto[t_0,t_{m+1}]`$. $`(t_m,g(t_m))\in R\subset G`$; $`g'(t)=f(t_m,g(t_m))`$ $`\forall t\in[t_m,t_{m+1})`$; el punto 3) se demuestra como en la base.

2) $`(t,g(t))`$: $`|t-t_0|\le h\le a`$; $`|g(t)-x_0|=\Bigl|\displaystyle\int_{t_0}^{t}g'(s)ds\Bigr|`$. En $`[t_0,t]`$ para $`t\in[t_0,t_{m+1}]`$ la función $`g'(s)`$ es constante a trozos y toma los valores $`f(t_0,x_0),\ f(t_1,g(t_1)),\ \dots,\ f(t_m,g(t_m))`$ (puntos $`\in R`$)
```math
\Rightarrow\ \Bigl|\int_{t_0}^{t}g'(s)ds\Bigr|\le M(t-t_0)\le Mh\le b.
```
Así, $`|t-t_0|\le h\le a`$, $`|g(t)-x_0|\le Mh\le b`$ $`\Rightarrow`$ $`(t,g(t))\in R`$. ∎ ([L5, diap. 10](../Fuentes/Texto/Lec05-es.md#s10))

*Bloque de: [Lema de las propiedades de las poligonales de Euler](<../Conceptos/Lema de las propiedades de las poligonales de Euler.md#proof>)*

</details>

## Esquema de la respuesta (qué decir, por orden)

1. Notación: $`R`$, $`M`$, $`h`$.
2. La fórmula de la poligonal y el convenio sobre $`g'`$ en los nodos.
3. Lema 1.4.2: tres propiedades.
4. Base de la inducción ($`m=1`$): las tres propiedades en $`[t_0,t_1]`$.
5. Paso: $`g'`$ toma los valores $`f`$ en puntos de $`R`$ ⇒ $`|g-x_0|\le Mh\le b`$.

## Qué más pueden preguntar

- Dónde hace falta el punto 3: equicontinuidad de las poligonales, lema 1.4.5 ([L5, diap. 16](../Fuentes/Texto/Lec05-es.md#s16)).
- El lema 1.4.3 de la desigualdad para poligonales — Q16 ([L5, diap. 11](../Fuentes/Texto/Lec05-es.md#s11)).

## Errores típicos

- La errata $`h=\min\{a,\frac bm\}`$ en la diapositiva ⟦S-L05P08⟧: la estimación $`M\cdot h\le M\cdot\frac bM=b`$ necesita precisamente $`M`$ ([L5, diap. 9](../Fuentes/Texto/Lec05-es.md#s9)).
- La clave del punto 2: los valores de $`g'`$ son $`f`$ en los puntos $`(t_m,g(t_m))\in R`$, así que $`|g'|\le M`$ ([L5, diap. 10](../Fuentes/Texto/Lec05-es.md#s10)).

## Preguntas relacionadas

- [Q14 Inicio de la demostración del teorema de Peano](<Q14 Inicio de la demostración del teorema de Peano.md>) — Comienzo de la demostración del teorema de Peano.
- [Q16 Lema de la desigualdad para poligonales de Euler](<Q16 Lema de la desigualdad para poligonales de Euler.md>) — Lema de la desigualdad para las poligonales de Euler.
- [Q18 Acotación uniforme y equicontinuidad de las poligonales de Euler](<Q18 Acotación uniforme y equicontinuidad de las poligonales de Euler.md>) — Acotación uniforme y equicontinuidad de las poligonales de Euler.

## Tarjetas

#flashcards/ode

- **¿Propiedades de la poligonal de Euler (lema 1.4.2)?** — $`g`$ está definida en $`[t_0,t_0+h]`$, $`(t,g(t))\in R`$, $`g(t)=x_0+\int_{t_0}^tg'(s)ds`$ ([L5, diap. 8](../Fuentes/Texto/Lec05-es.md#s8))

## Fuentes

- [L5, diap. 7](../Fuentes/Texto/Lec05-es.md#s7) · [transcripción Lec05, diapositiva 7](../Fuentes/Texto/Lec05-es.md#s7)
- [L5, diap. 8](../Fuentes/Texto/Lec05-es.md#s8) · [transcripción Lec05, diapositiva 8](../Fuentes/Texto/Lec05-es.md#s8)
- [L5, diap. 9](../Fuentes/Texto/Lec05-es.md#s9) · [transcripción Lec05, diapositiva 9](../Fuentes/Texto/Lec05-es.md#s9)
- [L5, diap. 10](../Fuentes/Texto/Lec05-es.md#s10) · [transcripción Lec05, diapositiva 10](../Fuentes/Texto/Lec05-es.md#s10)
- [L5, diap. 11](../Fuentes/Texto/Lec05-es.md#s11) · [transcripción Lec05, diapositiva 11](../Fuentes/Texto/Lec05-es.md#s11)
- [L5, diap. 16](../Fuentes/Texto/Lec05-es.md#s16) · [transcripción Lec05, diapositiva 16](../Fuentes/Texto/Lec05-es.md#s16)

Notas: [Poligonal de Euler](<../Conceptos/Poligonal de Euler.md>), [Lema de las propiedades de las poligonales de Euler](<../Conceptos/Lema de las propiedades de las poligonales de Euler.md>)
