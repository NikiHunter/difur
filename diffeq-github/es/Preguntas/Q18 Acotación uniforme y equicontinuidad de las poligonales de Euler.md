---
id: Q18
type: exam-question
number: 18
original: Равномерная ограниченность и равностепенная непрерывность ломаных Эйлера.
status: draft
confidence: high
time_to_answer: 5 min
tags:
- exam
- ode/peano
---
# Q18. Acotación uniforme y equicontinuidad de las poligonales de Euler.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q18 Acotación uniforme y equicontinuidad de las poligonales de Euler.md`](<../../../diffeq/es/Preguntas/Q18 Acotación uniforme y equicontinuidad de las poligonales de Euler.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Para cada $`n`$ construimos en $`[t_0,t_0+h]`$ la poligonal de Euler $`g_n`$ con $`|g_n'(t)-f(t,g_n(t))|<\frac1n`$; lema 1.4.5: $`\{g_n\}`$ es uniformemente acotada y equicontinua ([L5, diap. 15](../Fuentes/Texto/Lec05-es.md#s15)). Acotación: $`(t,g_n(t))\in R`$ ⇒ $`|g_n(t)|\le|x_0|+b=:N`$; equicontinuidad: $`|g_n(t)-g_n(t')|=|\int_t^{t'}g_n'(s)ds|\le M|t-t'|\le\varepsilon`$ para $`\delta=\frac\varepsilon M`$ ([L5, diap. 16](../Fuentes/Texto/Lec05-es.md#s16)).

## Respuesta detallada

### Definiciones

> **Definición 1.4.2**
>
> Una sucesión de funciones $`\{g_n(t)\}`$ se llama **uniformemente acotada** si $`\exists N>0`$ tal que
> ```math
> |g_n(t)|\leqslant N,\qquad\forall n\quad\forall t\in[\alpha,\beta].
> ```
> ([L5, diap. 13](../Fuentes/Texto/Lec05-es.md#s13))
>
> *Bloque de: [Acotación uniforme y equicontinuidad](<../Conceptos/Acotación uniforme y equicontinuidad.md#def>)*

> **Definición 1.4.3**
>
> Una sucesión de funciones $`\{g_n(t)\}`$ se llama **equicontinua** si $`\forall\varepsilon>0`$ $`\exists\delta>0`$ tal que $`\forall n`$ $`\forall t,t'\in[\alpha,\beta]`$
> ```math
> |t-t'|<\delta\ \Rightarrow\ |g_n(t)-g_n(t')|\leqslant\varepsilon.
> ```
> ([L5, diap. 13](../Fuentes/Texto/Lec05-es.md#s13))
>
> *Bloque de: [Acotación uniforme y equicontinuidad](<../Conceptos/Acotación uniforme y equicontinuidad.md#def2>)*

### Teorema

> **Lema 1.4.5**
>
> La sucesión construida de poligonales de Euler $`\{g_n(t)\}`$ es uniformemente acotada y equicontinua en $`[t_0,t_0+h]`$. ([L5, diap. 15](../Fuentes/Texto/Lec05-es.md#s15))
>
> *Bloque de: [Lema de la acotación uniforme y equicontinuidad de las poligonales de Euler](<../Conceptos/Lema de la acotación uniforme y equicontinuidad de las poligonales de Euler.md#thm>)*

### Demostración

<details>
<summary><b>Demostración (pizarra)</b></summary>

$`\{g_n(t)\}`$ es una sucesión de poligonales de Euler.

**1)** $`(t,g_n(t))\in R`$ $`\Rightarrow`$ $`|g_n(t)-x_0|\le b`$, pues por construcción $`R=\{|t-t_0|\le a,\ |x-x_0|\le b\}`$ (figura: un rectángulo de lados $`2a`$, $`2b`$)
```math
\Downarrow\qquad |g_n(t)|\le|x_0|+b=:N
```
$`\Rightarrow`$ queda demostrada la acotación uniforme.

**2)** Fijemos $`\varepsilon>0`$ y consideremos $`\delta=\dfrac{\varepsilon}{M}`$. Tomemos $`t`$ y $`t'\in[t_0,t_0+h]`$ tales que $`|t-t'|<\delta`$:
```math
\begin{rcases}g_n(t)=x_0+\displaystyle\int_{t_0}^{t}g_n'(s)ds\\ g_n(t')=x_0+\displaystyle\int_{t_0}^{t'}g_n'(s)ds\end{rcases}
\Rightarrow\ |g_n(t)-g_n(t')|=\Bigl|\int_{t}^{t'}g_n'(s)ds\Bigr|\le M\cdot|t-t'|\le M\cdot\delta=\varepsilon
```
$`\Rightarrow`$ en la pizarra: «queda demostrada la acotación uniforme» — por el contenido del punto 2 lo que se demuestra es la **equicontinuidad** ⟦F-L05P16⟧. ∎ ([L5, diap. 16](../Fuentes/Texto/Lec05-es.md#s16))

*Bloque de: [Lema de la acotación uniforme y equicontinuidad de las poligonales de Euler](<../Conceptos/Lema de la acotación uniforme y equicontinuidad de las poligonales de Euler.md#proof>)*

</details>

## Esquema de la respuesta (qué decir, por orden)

1. La sucesión de poligonales $`g_n`$ con $`|g_n'-f|<1/n`$ (por el lema 1.4.3).
2. Acotación: $`N=|x_0|+b`$.
3. Equicontinuidad: $`\delta=\varepsilon/M`$ y la estimación de la integral de $`g_n'`$.
4. A continuación, el lema de Arzelà–Ascoli.

## Qué más pueden preguntar

- Después, por el lema de Arzelà–Ascoli se extrae $`g_{n_p}\rightrightarrows\varphi`$ ([L5, diap. 15](../Fuentes/Texto/Lec05-es.md#s15)).
- Por qué $`|g_n'|\le M`$: los puntos de la poligonal están en $`R`$ (lema 1.4.2) ([L5, diap. 10](../Fuentes/Texto/Lec05-es.md#s10)).

## Errores típicos

- Al final del punto 2 la pizarra dice «queda demostrada la acotación uniforme»; por el sentido es la equicontinuidad ⟦F-L05P16⟧ ([L5, diap. 16](../Fuentes/Texto/Lec05-es.md#s16)).
- La acotación se deduce de $`(t,g_n(t))\in R`$, no de una estimación de la derivada ([L5, diap. 16](../Fuentes/Texto/Lec05-es.md#s16)).

## Preguntas relacionadas

- [Q17 Acotación uniforme, equicontinuidad, lema de Arzelà–Ascoli](<Q17 Acotación uniforme, equicontinuidad, lema de Arzelà–Ascoli.md>) — Acotación uniforme y equicontinuidad. Lema de Arzelà–Ascoli.
- [Q15 Poligonales de Euler y el lema de sus propiedades](<Q15 Poligonales de Euler y el lema de sus propiedades.md>) — Poligonales de Euler. Lema sobre las propiedades de las poligonales de Euler.
- [Q19 Conclusión de la demostración del teorema de Peano](<Q19 Conclusión de la demostración del teorema de Peano.md>) — Final de la demostración del teorema de Peano.

## Tarjetas

#flashcards/ode

- **¿La constante $`N`$ del lema 1.4.5?** — $`N=|x_0|+b`$, pues $`(t,g_n(t))\in R`$ ⇒ $`|g_n(t)-x_0|\le b`$ ([L5, diap. 16](../Fuentes/Texto/Lec05-es.md#s16))
- **¿Qué $`\delta`$ se toma para la equicontinuidad de las poligonales?** — $`\delta=\varepsilon/M`$: $`|g_n(t)-g_n(t')|\le M|t-t'|\le\varepsilon`$ ([L5, diap. 16](../Fuentes/Texto/Lec05-es.md#s16))

## Fuentes

- [L5, diap. 10](../Fuentes/Texto/Lec05-es.md#s10) · [transcripción Lec05, diapositiva 10](../Fuentes/Texto/Lec05-es.md#s10)
- [L5, diap. 13](../Fuentes/Texto/Lec05-es.md#s13) · [transcripción Lec05, diapositiva 13](../Fuentes/Texto/Lec05-es.md#s13)
- [L5, diap. 15](../Fuentes/Texto/Lec05-es.md#s15) · [transcripción Lec05, diapositiva 15](../Fuentes/Texto/Lec05-es.md#s15)
- [L5, diap. 16](../Fuentes/Texto/Lec05-es.md#s16) · [transcripción Lec05, diapositiva 16](../Fuentes/Texto/Lec05-es.md#s16)

Notas: [Acotación uniforme y equicontinuidad](<../Conceptos/Acotación uniforme y equicontinuidad.md>), [Lema de la acotación uniforme y equicontinuidad de las poligonales de Euler](<../Conceptos/Lema de la acotación uniforme y equicontinuidad de las poligonales de Euler.md>)
