---
id: Q13
type: exam-question
number: 13
original: Теорема Пеано. Лемма об эквивалентном интегральном уравнении.
status: draft
confidence: high
time_to_answer: 7 min
tags:
- exam
- ode/peano
---
# Q13. Teorema de Peano. Lema de la ecuación integral equivalente.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q13 Teorema de Peano y lema de la ecuación integral equivalente.md`](<../../../diffeq/es/Preguntas/Q13 Teorema de Peano y lema de la ecuación integral equivalente.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Teorema de Peano 1.4.1: para $`\frac{dx}{dt}=f(t,x)`$, $`f\in C(G)`$, $`G\subset\mathbb{R}^2_{t,x}`$, para todo $`(t_0,x_0)\in G`$ el problema de Cauchy tiene solución ([L4, diap. 7](../Fuentes/Texto/Lec04-es.md#s7)). Lema 1.4.1: $`\varphi`$ es solución del problema de Cauchy con datos iniciales $`(t_0,x_0)`$ $`\Leftrightarrow`$ $`\varphi`$ es solución de la ecuación integral $`\varphi(t)=x_0+\int_{t_0}^tf(s,\varphi(s))ds`$ ([L4, diap. 9](../Fuentes/Texto/Lec04-es.md#s9)); (N) integrando la identidad $`\varphi'=f(t,\varphi)`$, (S) derivando la identidad integral ([L4, diap. 10](../Fuentes/Texto/Lec04-es.md#s10), [diap. 11](../Fuentes/Texto/Lec04-es.md#s11)).

## Respuesta detallada

### Definiciones

> **Definición 1.4.1**
>
> Una función $`\varphi=\varphi(t)`$ se llama **solución de la ecuación integral (1.4.2) en $`(a,b)`$** si
> - $`\varphi\in C(a,b)`$;
> - $`(t,\varphi(t))\in G`$, $`t\in(a,b)`$;
> - $`\forall t\in(a,b)`$ se cumple la igualdad (1.4.2).
>
> ([L4, diap. 8](../Fuentes/Texto/Lec04-es.md#s8))
>
> *Bloque de: [Solución de la ecuación integral](<../Conceptos/Solución de la ecuación integral.md#def>)*

### Teorema

> **Teorema 1.4.1 (teorema de Peano) — enunciado del §4**
>
> ```math
> \frac{dx}{dt}=f(t,x),\qquad f\in C(G),\qquad G\subset\mathbb{R}^2_{t,x} \qquad (1.4.1)
> ```
> Sea $`f\in C(G)`$. Entonces $`\forall(t_0,x_0)\in G`$ existe una solución del problema de Cauchy con datos iniciales $`(t_0,x_0)`$. ([L4, diap. 7](../Fuentes/Texto/Lec04-es.md#s7), [L5, diap. 4](../Fuentes/Texto/Lec05-es.md#s4))
>
> *Bloque de: [Teorema de Peano](<../Conceptos/Teorema de Peano.md#thm2>)*

> **Lema 1.4.1 (de la ecuación integral equivalente)**
>
> $`\varphi(t)`$ es solución del problema de Cauchy para la ecuación (1.4.1) con datos iniciales $`(t_0,x_0)`$
> ```math
> \Leftrightarrow
> ```
> $`\varphi(t)`$ es solución de la ecuación integral (1.4.2). ([L4, diap. 9](../Fuentes/Texto/Lec04-es.md#s9))
>
> *Bloque de: [Lema de la ecuación integral equivalente](<../Conceptos/Lema de la ecuación integral equivalente.md#thm>)*

### Demostración

<details>
<summary><b>Demostración (pizarras)</b></summary>

**(N)** $`\varphi(t)`$ es solución de la ecuación $`\dfrac{dx}{dt}=f(t,x)`$ en $`(a,b)`$ $`\Rightarrow`$
1. $`\exists\,\varphi'`$ $`\forall t\in(a,b)`$;
2. $`(t,\varphi(t))\in G`$ $`\forall t\in(a,b)`$;
3. $`\varphi'(t)=f(t,\varphi(t))`$ $`\forall t\in(a,b)`$
```math
\Downarrow\qquad\underbrace{\int_{t_0}^{t}\varphi'(s)ds}_{\varphi(t)-\varphi(t_0)}=\int_{t_0}^{t}f(s,\varphi(s))ds\ \Rightarrow\ \varphi(t)=\varphi(t_0)+\int_{t_0}^{t}f(s,\varphi(s))ds.
```
([L4, diap. 10](../Fuentes/Texto/Lec04-es.md#s10))

**(S)** $`\varphi(t)`$ es solución de la ecuación integral $`\varphi(t)=x_0+\displaystyle\int_{t_0}^{t}f(s,\varphi(s))ds`$ $`\Downarrow`$
1. $`f\in C(G)`$ $`\Rightarrow`$ $`\varphi\in C^1(G)`$ $`\Rightarrow`$ $`\exists\,\varphi'`$ ⟦F-L04P11⟧;
2. $`(t,\varphi(t))\in G`$;
3. $`\varphi(t)=x_0+\displaystyle\int_{t_0}^{t}f(s,\varphi(s))ds\ \Big|\ \dfrac{d}{dt}`$ $`\Rightarrow`$ $`\varphi'(t)=f(t,\varphi(t))`$. ∎

([L4, diap. 11](../Fuentes/Texto/Lec04-es.md#s11))

*Bloque de: [Lema de la ecuación integral equivalente](<../Conceptos/Lema de la ecuación integral equivalente.md#proof>)*

</details>

## Esquema de la respuesta (qué decir, por orden)

1. El enunciado del teorema de Peano 1.4.1.
2. La ecuación integral (1.4.2) y la definición de su solución.
3. Lema 1.4.1: el enunciado.
4. (N): integramos $`\varphi'(s)=f(s,\varphi(s))`$ desde $`t_0`$ hasta $`t`$.
5. (S): por la continuidad del integrando $`\varphi\in C^1`$, derivamos.
6. Conclusión: el teorema de Peano se reduce a la existencia de una solución de la ecuación integral.

## Qué más pueden preguntar

- Para qué sirve el lema: «Ahora nos basta con demostrar que ∃ una solución de la ecuación integral» ([L5, diap. 5](../Fuentes/Texto/Lec05-es.md#s5)).
- El análogo para sistemas es el lema 2.4.1 ([L8, diap. 5](../Fuentes/Texto/Lec08-es.md#s5)).

## Errores típicos

- En la diapositiva 8 aparece impreso $`f(x,\varphi(s))`$ en (1.4.2); lo correcto es $`f(s,\varphi(s))`$ ⟦F-L04P08⟧ ([L4, diap. 8](../Fuentes/Texto/Lec04-es.md#s8)).
- La definición de solución de la ecuación integral solo exige la continuidad de $`\varphi`$; la derivabilidad se deduce de la ecuación ([L4, diap. 8](../Fuentes/Texto/Lec04-es.md#s8), [diap. 11](../Fuentes/Texto/Lec04-es.md#s11)).

## Preguntas relacionadas

- [Q02 Teoremas de existencia y unicidad, soluciones singulares, generales y particulares](<Q02 Teoremas de existencia y unicidad, soluciones singulares, generales y particulares.md>) — Teoremas de existencia y unicidad (enunciados). Soluciones singulares, generales y particulares.
- [Q14 Inicio de la demostración del teorema de Peano](<Q14 Inicio de la demostración del teorema de Peano.md>) — Comienzo de la demostración del teorema de Peano.
- [Q19 Conclusión de la demostración del teorema de Peano](<Q19 Conclusión de la demostración del teorema de Peano.md>) — Final de la demostración del teorema de Peano.
- [Q26 Teorema de Picard e inicio de su demostración](<Q26 Teorema de Picard e inicio de su demostración.md>) — Teorema de Picard y comienzo de su demostración.

## Tarjetas

#flashcards/ode

- **¿Lema 1.4.1 de la ecuación integral equivalente?** — $`\varphi`$ es solución del problema de Cauchy para $`x'=f(t,x)`$ con datos iniciales $`(t_0,x_0)`$ ⇔ $`\varphi(t)=x_0+\int_{t_0}^tf(s,\varphi(s))ds`$ ([L4, diap. 9](../Fuentes/Texto/Lec04-es.md#s9))
- **¿Qué significa «solución de la ecuación integral en $`(a,b)`$»?** — $`\varphi\in C(a,b)`$, $`(t,\varphi(t))\in G`$ y la igualdad (1.4.2) para todo $`t\in(a,b)`$ ([L4, diap. 8](../Fuentes/Texto/Lec04-es.md#s8))

## Fuentes

- [L4, diap. 7](../Fuentes/Texto/Lec04-es.md#s7) · [transcripción Lec04, diapositiva 7](../Fuentes/Texto/Lec04-es.md#s7)
- [L4, diap. 8](../Fuentes/Texto/Lec04-es.md#s8) · [transcripción Lec04, diapositiva 8](../Fuentes/Texto/Lec04-es.md#s8)
- [L4, diap. 9](../Fuentes/Texto/Lec04-es.md#s9) · [transcripción Lec04, diapositiva 9](../Fuentes/Texto/Lec04-es.md#s9)
- [L4, diap. 10](../Fuentes/Texto/Lec04-es.md#s10) · [transcripción Lec04, diapositiva 10](../Fuentes/Texto/Lec04-es.md#s10)
- [L4, diap. 11](../Fuentes/Texto/Lec04-es.md#s11) · [transcripción Lec04, diapositiva 11](../Fuentes/Texto/Lec04-es.md#s11)
- [L5, diap. 4](../Fuentes/Texto/Lec05-es.md#s4) · [transcripción Lec05, diapositiva 4](../Fuentes/Texto/Lec05-es.md#s4)
- [L5, diap. 5](../Fuentes/Texto/Lec05-es.md#s5) · [transcripción Lec05, diapositiva 5](../Fuentes/Texto/Lec05-es.md#s5)
- [L8, diap. 5](../Fuentes/Texto/Lec08-es.md#s5) · [transcripción Lec08, diapositiva 5](../Fuentes/Texto/Lec08-es.md#s5)

Notas: [Solución de la ecuación integral](<../Conceptos/Solución de la ecuación integral.md>), [Teorema de Peano](<../Conceptos/Teorema de Peano.md>), [Lema de la ecuación integral equivalente](<../Conceptos/Lema de la ecuación integral equivalente.md>)
