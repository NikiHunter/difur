---
id: Q19
type: exam-question
number: 19
original: Завершение доказательства теоремы Пеано.
status: draft
confidence: medium
time_to_answer: 8 min
tags:
- exam
- ode/peano
---
# Q19. Final de la demostración del teorema de Peano.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q19 Conclusión de la demostración del teorema de Peano.md`](<../../../diffeq/es/Preguntas/Q19 Conclusión de la demostración del teorema de Peano.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Las poligonales $`g_n`$ con $`|g_n'-f|<\frac1n`$ son uniformemente acotadas y equicontinuas, así que por el lema de Arzelà–Ascoli $`g_{n_p}\rightrightarrows\varphi`$ en $`[t_0,t_0+h]`$ ([L5, diap. 15](../Fuentes/Texto/Lec05-es.md#s15)). El límite es continuo y $`(t,\varphi(t))\in R\subset G`$ ([L5, diap. 17](../Fuentes/Texto/Lec05-es.md#s17)); la cantidad $`|\varphi(t)-x_0-\int_{t_0}^tf(s,\varphi(s))ds|`$ se acota por una suma de tres términos que tienden a 0, luego $`\varphi`$ resuelve la ecuación integral ([L5, diap. 18](../Fuentes/Texto/Lec05-es.md#s18)).

## Respuesta detallada

### Teorema

> **Teorema 1.4.1 (teorema de Peano) — enunciado del §4**
>
> ```math
> \frac{dx}{dt}=f(t,x),\qquad f\in C(G),\qquad G\subset\mathbb{R}^2_{t,x} \qquad (1.4.1)
> ```
> Sea $`f\in C(G)`$. Entonces $`\forall(t_0,x_0)\in G`$ existe una solución del problema de Cauchy con datos iniciales $`(t_0,x_0)`$. ([L4, diap. 7](../Fuentes/Texto/Lec04-es.md#s7), [L5, diap. 4](../Fuentes/Texto/Lec05-es.md#s4))
>
> *Bloque de: [Teorema de Peano](<../Conceptos/Teorema de Peano.md#thm2>)*

### Demostración

<details>
<summary><b>Poligonales de Euler y elección de una subsucesión</b></summary>

Propiedades de la poligonal: [lema 1.4.2](<../Conceptos/Lema de las propiedades de las poligonales de Euler.md>) ($`g`$ está definida en $`[t_0,t_0+h]`$, $`(t,g(t))\in R`$, $`g(t)=x_0+\int_{t_0}^tg'(s)ds`$) y [lema 1.4.3](<../Conceptos/Lema de la desigualdad para poligonales de Euler.md>) ($`|g'(t)-f(t,g(t))|<\varepsilon`$ para una partición fina). ([L5, diap. 8](../Fuentes/Texto/Lec05-es.md#s8), [diap. 11](../Fuentes/Texto/Lec05-es.md#s11))

Ahora, para cada $`n\in\mathbb{N}`$ construimos en $`[t_0,t_0+h]`$ poligonales de Euler $`g_n(t)`$ tales que $`|g_n'(t)-f(t,g_n(t))|<\dfrac1n`$. Por el [lema 1.4.5](<../Conceptos/Lema de la acotación uniforme y equicontinuidad de las poligonales de Euler.md>) la sucesión $`\{g_n(t)\}`$ es uniformemente acotada y equicontinua en $`[t_0,t_0+h]`$. Según el [lema de Arzelà–Ascoli](<../Conceptos/Lema de Arzelà–Ascoli.md>) tiene una subsucesión uniformemente convergente $`\{g_{n_p}(t)\}`$:
```math
g_{n_p}(t)\rightrightarrows\varphi(t),\qquad n\to\infty,\qquad t\in[t_0,t_0+h].
```
([L5, diap. 15](../Fuentes/Texto/Lec05-es.md#s15))

*Bloque de: [Teorema de Peano](<../Conceptos/Teorema de Peano.md#proof-middle>)*

</details>

<details>
<summary><b>Final de la demostración (pizarras)</b></summary>

$`g_n(t)\rightrightarrows\varphi(t)`$, $`n\mapsto\infty`$, $`t\in[t_0,t_0+h]`$ (en la pizarra la subsucesión se denota de nuevo $`g_n`$).

**1.** $`\varphi\in C`$, pues $`g_n\in C`$, y el límite de funciones continuas es continuo.

**2.** $`(t,g_n(t))\in R`$; fijemos $`t\in[t_0,t_0+h]`$; cuando $`n\mapsto\infty`$: $`(t,g_n(t))\to(t,\varphi(t))`$ — «de la continuidad uniforme se sigue la puntual» (por el sentido, de la **convergencia** uniforme, ⟦T-L05P17⟧). $`R`$ es cerrado, $`R\subset G`$ $`\Rightarrow`$ $`(t,\varphi(t))\in R`$ $`\Rightarrow`$ $`(t,\varphi(t))\in G`$.

**3.** $`g_n(t)=x_0+\displaystyle\int_{t_0}^{t}g_n'(s)ds`$;
```math
\Bigl|\varphi(t)-x_0-\int_{t_0}^{t}f(s,\varphi(s))ds\Bigr|=\Bigl|\varphi(t)-x_0\pm g_n(t)-\int_{t_0}^{t}f(s,\varphi(s))ds\Bigr|\le
```
([L5, diap. 17](../Fuentes/Texto/Lec05-es.md#s17))
```math
\le\underbrace{|\varphi(t)-g_n(t)|}_{\to0,\ n\to\infty}+\Bigl|g_n(t)-x_0-\int_{t_0}^{t}f(s,\varphi(s))ds\Bigr|\qquad\Bigl(\pm\int_{t_0}^{t}f(s,g_n(s))ds\Bigr).
```
Recordemos que $`g_n(t_0)=x_0`$ $`\forall n`$ $`\Rightarrow`$ $`\displaystyle\int_{t_0}^{t}g_n'(s)ds=g_n(t)-g_n(t_0)=g_n(t)-x_0`$.
```math
\Bigl|\varphi(t)-x_0-\int_{t_0}^{t}f(s,\varphi(s))ds\Bigr|\le\underbrace{|\varphi(t)-g_n(t)|}_{\to0}+\underbrace{\Bigl|\int_{t_0}^{t}\bigl(g_n'(s)-f(s,g_n(s))\bigr)ds\Bigr|}_{\to0}+\underbrace{\Bigl|\int_{t_0}^{t}\bigl[f(s,g_n(s))-f(s,\varphi(s))\bigr]ds\Bigr|}_{\to0}\quad(n\mapsto\infty).
```
(en el término central la pizarra tiene $`g_n'(t)`$ — ⟦T-L05P18⟧). ∎ ([L5, diap. 18](../Fuentes/Texto/Lec05-es.md#s18))

*Bloque de: [Teorema de Peano](<../Conceptos/Teorema de Peano.md#proof-end>)*

</details>

> [!IMPORTANT]
> **Justificación de los tres límites**
>
> En la pizarra, que cada uno de los tres términos tiende a cero solo se indica con flechas «→0» ([L5, diap. 18](../Fuentes/Texto/Lec05-es.md#s18)).

> [!IMPORTANT]
> **El segmento $`[t_0-h,t_0]`$**
>
> La existencia se demuestra en $`[t_0,t_0+h]`$; la otra mitad y el paso a un intervalo que contenga $`t_0`$ no se tratan ([L5, diap. 6](../Fuentes/Texto/Lec05-es.md#s6)).

## Esquema de la respuesta (qué decir, por orden)

1. Poligonales $`g_n`$, lema 1.4.5, lema de Arzelà–Ascoli ⇒ $`g_n\rightrightarrows\varphi`$.
2. 1) $`\varphi`$ es continua.
3. 2) $`(t,\varphi(t))\in R\subset G`$: $`R`$ es cerrado.
4. 3) Una estimación mediante $`\pm g_n(t)`$ y $`\pm\int f(s,g_n(s))ds`$: tres términos.
5. Conclusión: $`\varphi`$ es solución de la ecuación integral ⇒ solución del problema de Cauchy (lema 1.4.1).

## Qué más pueden preguntar

- Por qué el término central es pequeño: $`|g_n'-f|<\frac1n`$ por el lema 1.4.3 ([L5, diap. 11](../Fuentes/Texto/Lec05-es.md#s11)).
- Por qué basta resolver la ecuación integral: lema 1.4.1 ([L4, diap. 9](../Fuentes/Texto/Lec04-es.md#s9)).

## Errores típicos

- «De la continuidad uniforme se sigue la puntual» es un lapsus: se trata de la convergencia ⟦T-L05P17⟧ ([L5, diap. 17](../Fuentes/Texto/Lec05-es.md#s17)).
- En el término central el integrando lleva $`g_n'(s)`$, no $`g_n'(t)`$ ⟦T-L05P18⟧ ([L5, diap. 18](../Fuentes/Texto/Lec05-es.md#s18)).

## Preguntas relacionadas

- [Q14 Inicio de la demostración del teorema de Peano](<Q14 Inicio de la demostración del teorema de Peano.md>) — Comienzo de la demostración del teorema de Peano.
- [Q17 Acotación uniforme, equicontinuidad, lema de Arzelà–Ascoli](<Q17 Acotación uniforme, equicontinuidad, lema de Arzelà–Ascoli.md>) — Acotación uniforme y equicontinuidad. Lema de Arzelà–Ascoli.
- [Q18 Acotación uniforme y equicontinuidad de las poligonales de Euler](<Q18 Acotación uniforme y equicontinuidad de las poligonales de Euler.md>) — Acotación uniforme y equicontinuidad de las poligonales de Euler.
- [Q13 Teorema de Peano y lema de la ecuación integral equivalente](<Q13 Teorema de Peano y lema de la ecuación integral equivalente.md>) — Teorema de Peano. Lema de la ecuación integral equivalente.

## Tarjetas

#flashcards/ode

- **¿En qué tres términos se descompone la estimación al final de la demostración de Peano?** — $`|\varphi-g_n|+|\int(g_n'(s)-f(s,g_n(s)))ds|+|\int[f(s,g_n(s))-f(s,\varphi(s))]ds|`$, todos $`\to0`$ ([L5, diap. 18](../Fuentes/Texto/Lec05-es.md#s18))

## Fuentes

- [L4, diap. 7](../Fuentes/Texto/Lec04-es.md#s7) · [transcripción Lec04, diapositiva 7](../Fuentes/Texto/Lec04-es.md#s7)
- [L4, diap. 9](../Fuentes/Texto/Lec04-es.md#s9) · [transcripción Lec04, diapositiva 9](../Fuentes/Texto/Lec04-es.md#s9)
- [L5, diap. 4](../Fuentes/Texto/Lec05-es.md#s4) · [transcripción Lec05, diapositiva 4](../Fuentes/Texto/Lec05-es.md#s4)
- [L5, diap. 6](../Fuentes/Texto/Lec05-es.md#s6) · [transcripción Lec05, diapositiva 6](../Fuentes/Texto/Lec05-es.md#s6)
- [L5, diap. 8](../Fuentes/Texto/Lec05-es.md#s8) · [transcripción Lec05, diapositiva 8](../Fuentes/Texto/Lec05-es.md#s8)
- [L5, diap. 11](../Fuentes/Texto/Lec05-es.md#s11) · [transcripción Lec05, diapositiva 11](../Fuentes/Texto/Lec05-es.md#s11)
- [L5, diap. 15](../Fuentes/Texto/Lec05-es.md#s15) · [transcripción Lec05, diapositiva 15](../Fuentes/Texto/Lec05-es.md#s15)
- [L5, diap. 17](../Fuentes/Texto/Lec05-es.md#s17) · [transcripción Lec05, diapositiva 17](../Fuentes/Texto/Lec05-es.md#s17)
- [L5, diap. 18](../Fuentes/Texto/Lec05-es.md#s18) · [transcripción Lec05, diapositiva 18](../Fuentes/Texto/Lec05-es.md#s18)

Notas: [Teorema de Peano](<../Conceptos/Teorema de Peano.md>)
