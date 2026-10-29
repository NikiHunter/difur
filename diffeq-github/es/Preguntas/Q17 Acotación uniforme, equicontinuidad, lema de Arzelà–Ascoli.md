---
id: Q17
type: exam-question
number: 17
original: Равномерная ограниченность и равностепенная непрерывность. Лемма Арцела-Асколи.
status: draft
confidence: medium
time_to_answer: 4 min
tags:
- exam
- ode/peano
---
# Q17. Acotación uniforme y equicontinuidad. Lema de Arzelà–Ascoli.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q17 Acotación uniforme, equicontinuidad, lema de Arzelà–Ascoli.md`](<../../../diffeq/es/Preguntas/Q17 Acotación uniforme, equicontinuidad, lema de Arzelà–Ascoli.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> $`\{g_n\}`$ es uniformemente acotada en $`[\alpha,\beta]`$ si $`\exists N>0`$: $`|g_n(t)|\le N`$ $`\forall n,\forall t`$; es equicontinua si $`\forall\varepsilon>0\ \exists\delta>0`$: $`|t-t'|<\delta\Rightarrow|g_n(t)-g_n(t')|\le\varepsilon`$ para todos los $`n`$ a la vez ([L5, diap. 13](../Fuentes/Texto/Lec05-es.md#s13)). Lema de Arzelà–Ascoli 1.4.4: una sucesión uniformemente acotada y equicontinua en $`[\alpha,\beta]`$ tiene una subsucesión uniformemente convergente ([L5, diap. 14](../Fuentes/Texto/Lec05-es.md#s14)).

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

> **Lema 1.4.4 (lema de Arzelà–Ascoli)**
>
> Si una sucesión de funciones $`\{g_n(t)\}`$ es uniformemente acotada y equicontinua en $`[\alpha,\beta]`$, entonces $`\exists`$ una subsucesión $`\{g_{n_p}(t)\}`$ que converge uniformemente en $`[\alpha,\beta]`$. ([L5, diap. 14](../Fuentes/Texto/Lec05-es.md#s14))
>
> *Bloque de: [Lema de Arzelà–Ascoli](<../Conceptos/Lema de Arzelà–Ascoli.md#thm>)*

> [!IMPORTANT]
> **Demostración del lema de Arzelà–Ascoli**
>
> Las diapositivas dan el lema sin demostración ([L5, diap. 14](../Fuentes/Texto/Lec05-es.md#s14)).

## Esquema de la respuesta (qué decir, por orden)

1. Definición 1.4.2 (una misma constante $`N`$ para todos los $`n`$ y $`t`$).
2. Definición 1.4.3 (un mismo $`\delta`$ para todos los $`n`$).
3. El lema de Arzelà–Ascoli.
4. Dónde se usa: en la demostración del teorema de Peano.

## Qué más pueden preguntar

- Aplicación a las poligonales de Euler: lema 1.4.5, Q18 ([L5, diap. 15](../Fuentes/Texto/Lec05-es.md#s15)).

## Errores típicos

- En la equicontinuidad $`\delta`$ no depende de $`n`$ ([L5, diap. 13](../Fuentes/Texto/Lec05-es.md#s13)).
- El lema da la convergencia de una subsucesión, no de toda la sucesión ([L5, diap. 14](../Fuentes/Texto/Lec05-es.md#s14)).

## Preguntas relacionadas

- [Q18 Acotación uniforme y equicontinuidad de las poligonales de Euler](<Q18 Acotación uniforme y equicontinuidad de las poligonales de Euler.md>) — Acotación uniforme y equicontinuidad de las poligonales de Euler.
- [Q19 Conclusión de la demostración del teorema de Peano](<Q19 Conclusión de la demostración del teorema de Peano.md>) — Final de la demostración del teorema de Peano.

## Tarjetas

#flashcards/ode

- **¿Acotación uniforme de una sucesión $`\{g_n\}`$?** — $`\exists N>0`$: $`|g_n(t)|\le N`$ $`\forall n`$, $`\forall t\in[\alpha,\beta]`$ ([L5, diap. 13](../Fuentes/Texto/Lec05-es.md#s13))
- **¿Equicontinuidad de $`\{g_n\}`$?** — $`\forall\varepsilon>0\ \exists\delta>0`$: $`\forall n`$, $`|t-t'|<\delta\Rightarrow|g_n(t)-g_n(t')|\le\varepsilon`$ ([L5, diap. 13](../Fuentes/Texto/Lec05-es.md#s13))
- **¿El lema de Arzelà–Ascoli?** — Una sucesión uniformemente acotada y equicontinua en $`[\alpha,\beta]`$ tiene una subsucesión uniformemente convergente ([L5, diap. 14](../Fuentes/Texto/Lec05-es.md#s14))

## Fuentes

- [L5, diap. 13](../Fuentes/Texto/Lec05-es.md#s13) · [transcripción Lec05, diapositiva 13](../Fuentes/Texto/Lec05-es.md#s13)
- [L5, diap. 14](../Fuentes/Texto/Lec05-es.md#s14) · [transcripción Lec05, diapositiva 14](../Fuentes/Texto/Lec05-es.md#s14)
- [L5, diap. 15](../Fuentes/Texto/Lec05-es.md#s15) · [transcripción Lec05, diapositiva 15](../Fuentes/Texto/Lec05-es.md#s15)

Notas: [Acotación uniforme y equicontinuidad](<../Conceptos/Acotación uniforme y equicontinuidad.md>), [Lema de Arzelà–Ascoli](<../Conceptos/Lema de Arzelà–Ascoli.md>)
