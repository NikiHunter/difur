---
id: Q32
type: exam-question
number: 32
original: Лемма Гронуолла.
status: draft
confidence: high
time_to_answer: 6 min
tags:
- exam
- ode/uniqueness
---
# Q32. Lema de Gronwall.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q32 Lema de Gronwall.md`](<../../../diffeq/es/Preguntas/Q32 Lema de Gronwall.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Lema 2.5.1: si $`u`$ es continua en $`(a,b)`$ y $`0\le u(t)\le\lambda+\mu|\int_{t_0}^tu(s)ds|`$ con $`\lambda,\mu\ge0`$, entonces $`u(t)\le\lambda e^{\mu|t-t_0|}`$ ([L9, diap. 12](../Fuentes/Texto/Lec09-es.md#s12)). Para $`t\ge t_0`$: $`\mathcal F(t)=\lambda+\mu\int_{t_0}^tu`$, $`\mathcal F'=\mu u\le\mu\mathcal F`$, así que $`e^{-\mu(t-t_0)}\mathcal F(t)`$ es no creciente ([L9, diap. 13](../Fuentes/Texto/Lec09-es.md#s13)), de donde $`u\le\mathcal F\le\lambda e^{\mu(t-t_0)}`$; corolario: para $`\lambda=0`$ $`u\equiv0`$ ([L9, diap. 14](../Fuentes/Texto/Lec09-es.md#s14)).

## Respuesta detallada

### Teorema

> **Lema 2.5.1 (de Gronwall)**
>
> Sea una función $`u(t)`$ continua en $`(a,b)`$ y supongamos que existen $`t_0\in(a,b)`$ y constantes $`\lambda,\mu\geqslant0`$ tales que
> ```math
> 0\leqslant u(t)\leqslant\lambda+\mu\Bigl|\int_{t_0}^{t}u(s)ds\Bigr|.
> ```
> Entonces se cumple la estimación
> ```math
> u(t)\leqslant\lambda e^{\mu|t-t_0|}.
> ```
> ([L9, diap. 12](../Fuentes/Texto/Lec09-es.md#s12))
>
> *Bloque de: [Lema de Gronwall](<../Conceptos/Lema de Gronwall.md#thm>)*

> **Corolario**
>
> $`\lambda\equiv0`$, $`0\le u(t)\le\mu\Bigl|\displaystyle\int_{t_0}^{t}u(s)ds\Bigr|`$ $`\Rightarrow`$ $`u(t)\equiv0`$. ([L9, diap. 14](../Fuentes/Texto/Lec09-es.md#s14))
>
> *Bloque de: [Lema de Gronwall](<../Conceptos/Lema de Gronwall.md#cor>)*

### Demostración

<details>
<summary><b>Demostración (pizarras)</b></summary>

Para no lidiar con los módulos, consideremos $`t\ge t_0`$ $`\Rightarrow`$ $`t\in[t_0,b)`$:
```math
0\le u(t)\le\boxed{\lambda+\mu\int_{t_0}^{t}u(s)ds}=:\mathcal F(t)\qquad\Bigl(\int_{t_0}^tu(s)ds=U(t)-U(t_0),\ U'(t)=u(t)\Bigr).
```
$`\mathcal F\in C^1`$ (continuamente derivable);
```math
\mathcal F'(t)=\mu\cdot\Bigl(\int_{t_0}^{t}u(s)ds\Bigr)'_t=\mu\cdot u(t)\le\mu\cdot\mathcal F(t)\ \Rightarrow\ \mathcal F'(t)-\mu\mathcal F(t)\le0\ \Big|\cdot e^{-\mu(t-t_0)}
```
```math
\underbrace{e^{-\mu(t-t_0)}\bigl(\mathcal F'(t)-\mu\mathcal F(t)\bigr)}_{\frac{d}{dt}\left(e^{-\mu(t-t_0)}\mathcal F(t)\right)}\le0
```
$`\Rightarrow`$ Una conclusión profunda $`\Rightarrow`$ ¡la función $`e^{-\mu(t-t_0)}\mathcal F(t)`$ no crece! ([L9, diap. 13](../Fuentes/Texto/Lec09-es.md#s13))

Como $`t\ge t_0`$, por no ser creciente $`e^{-\mu(t-t_0)}\mathcal F(t)\le e^{-\mu(t_0-t_0)}\mathcal F(t_0)=\mathcal F(t_0)`$;
```math
e^{-\mu(t-t_0)}\mathcal F(t)\le\mathcal F(t_0)\ \Big|\,e^{\mu(t-t_0)}\ \Rightarrow\ \mathcal F(t)\le e^{\mu(t-t_0)}\cdot\mathcal F(t_0),\quad\mathcal F(t_0)=\lambda\ \text{(por definición)}\ \Rightarrow\ \mathcal F(t)\le\lambda e^{\mu(t-t_0)}.
```
Recordemos que $`0\le u(t)\le\mathcal F(t)\le\lambda e^{\mu(t-t_0)}`$. El caso $`t\le t_0`$ se trata de forma análoga. ∎ ([L9, diap. 14](../Fuentes/Texto/Lec09-es.md#s14))

*Bloque de: [Lema de Gronwall](<../Conceptos/Lema de Gronwall.md#proof>)*

</details>

> [!IMPORTANT]
> **El caso $`t\le t_0`$**
>
> En la pizarra: «El caso $`t\le t_0`$ se trata de manera análoga» ([L9, diap. 14](../Fuentes/Texto/Lec09-es.md#s14)).

## Esquema de la respuesta (qué decir, por orden)

1. El enunciado del lema 2.5.1.
2. El caso $`t\ge t_0`$: la función $`\mathcal F`$ y su derivada.
3. Multiplicando por $`e^{-\mu(t-t_0)}`$: la derivada es no positiva.
4. No crecimiento ⇒ $`\mathcal F(t)\le\lambda e^{\mu(t-t_0)}`$.
5. El corolario para $`\lambda=0`$.

## Qué más pueden preguntar

- Aplicación: la demostración del teorema de unicidad 2.5.1 ([L10, diap. 7](../Fuentes/Texto/Lec10-es.md#s7)).

## Errores típicos

- El paso clave es multiplicar la desigualdad $`\mathcal F'-\mu\mathcal F\le0`$ por $`e^{-\mu(t-t_0)}`$ ([L9, diap. 13](../Fuentes/Texto/Lec09-es.md#s13)).
- El corolario se cumple para $`\lambda=0`$ ([L9, diap. 14](../Fuentes/Texto/Lec09-es.md#s14)).

## Preguntas relacionadas

- [Q33 Teorema de unicidad](<Q33 Teorema de unicidad.md>) — Teorema de unicidad.
- [Q31 Punto de unicidad y dominio de unicidad](<Q31 Punto de unicidad y dominio de unicidad.md>) — Punto de unicidad y dominio de unicidad.

## Tarjetas

#flashcards/ode

- **¿Lema de Gronwall (2.5.1)?** — $`0\le u\le\lambda+\mu|\int_{t_0}^tu|`$, $`\lambda,\mu\ge0`$ ⇒ $`u(t)\le\lambda e^{\mu|t-t_0|}`$ ([L9, diap. 12](../Fuentes/Texto/Lec09-es.md#s12))
- **¿Corolario del lema de Gronwall?** — $`\lambda=0`$, $`0\le u\le\mu|\int_{t_0}^tu|`$ ⇒ $`u\equiv0`$ ([L9, diap. 14](../Fuentes/Texto/Lec09-es.md#s14))

## Fuentes

- [L9, diap. 12](../Fuentes/Texto/Lec09-es.md#s12) · [transcripción Lec09, diapositiva 12](../Fuentes/Texto/Lec09-es.md#s12)
- [L9, diap. 13](../Fuentes/Texto/Lec09-es.md#s13) · [transcripción Lec09, diapositiva 13](../Fuentes/Texto/Lec09-es.md#s13)
- [L9, diap. 14](../Fuentes/Texto/Lec09-es.md#s14) · [transcripción Lec09, diapositiva 14](../Fuentes/Texto/Lec09-es.md#s14)
- [L10, diap. 7](../Fuentes/Texto/Lec10-es.md#s7) · [transcripción Lec10, diapositiva 7](../Fuentes/Texto/Lec10-es.md#s7)

Notas: [Lema de Gronwall](<../Conceptos/Lema de Gronwall.md>)
