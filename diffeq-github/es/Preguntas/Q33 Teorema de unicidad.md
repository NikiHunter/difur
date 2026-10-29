---
id: Q33
type: exam-question
number: 33
original: Теорема единственности.
status: draft
confidence: medium
time_to_answer: 6 min
tags:
- exam
- ode/uniqueness
---
# Q33. Teorema de unicidad.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q33 Teorema de unicidad.md`](<../../../diffeq/es/Preguntas/Q33 Teorema de unicidad.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Teorema 2.5.1: si $`f\in C(G)`$ y $`f\in\mathrm{Lip}_{x,\mathrm{loc}}(G)`$, entonces $`G`$ es un dominio de unicidad ([L10, diap. 4](../Fuentes/Texto/Lec10-es.md#s4)). Dos soluciones con datos iniciales $`(t_0,x_0)`$ en $`(\alpha,\beta)=(a_1,b_1)\cap(a_2,b_2)`$ se escriben mediante la ecuación integral; en un entorno $`U(t_0,x_0)`$ con constante de Lipschitz $`L`$, para $`v=|\varphi_1-\varphi_2|`$ obtenemos $`0\le v(t)\le|\int_{t_0}^tLv(s)ds|`$ ([L10, diap. 5](../Fuentes/Texto/Lec10-es.md#s5), [diap. 6](../Fuentes/Texto/Lec10-es.md#s6)), y por el corolario del lema de Gronwall $`v\equiv0`$ ([L10, diap. 7](../Fuentes/Texto/Lec10-es.md#s7)).

## Respuesta detallada

### Definiciones

> **Definición 2.5.2**
>
> $`G`$ se llama **dominio de unicidad** si $`\forall(t_0,x_0)\in G`$ es un punto de unicidad. ([L9, diap. 11](../Fuentes/Texto/Lec09-es.md#s11))
>
> *Bloque de: [Dominio de unicidad](<../Conceptos/Dominio de unicidad.md#def>)*

### Teorema

> **Teorema 2.5.1**
>
> Sea dado un sistema normal
> ```math
> \frac{dx}{dt}=f(t,x),\qquad G\subset\mathbb{R}^{n+1}_{t,x}
> ```
> tal que $`f\in C(G)`$ y $`f\in\mathrm{Lip}_{x,\mathrm{loc}}(G)`$.
>
> Entonces $`G`$ es un dominio de unicidad. ([L10, diap. 4](../Fuentes/Texto/Lec10-es.md#s4))
>
> *Bloque de: [Teorema de unicidad](<../Conceptos/Teorema de unicidad.md#thm>)*

### Demostración

<details>
<summary><b>Demostración (pizarras) — «por reducción al absurdo»</b></summary>

Sean $`\varphi_1(t)`$ y $`\varphi_2(t)`$ soluciones del problema de Cauchy con los mismos datos iniciales $`(t_0,x_0)`$. Más exactamente: $`\varphi_1(t)`$ es solución del problema de Cauchy con datos iniciales $`(t_0,x_0)`$ en $`(a_1,b_1)`$; $`\varphi_2(t)`$ es solución del problema de Cauchy con datos iniciales $`(t_0,x_0)`$ en $`(a_2,b_2)`$.

$`f\in\mathrm{Lip}_{x,\mathrm{loc}}(G)`$ $`\Rightarrow`$ $`\exists\,U(t_0,x_0)`$, donde $`f\in\mathrm{Lip}_x(U(t_0,x_0))`$ con constante $`L`$.
```math
\varphi_1(t)=x_0+\int_{t_0}^{t}f(s,\varphi_1(s))ds,\qquad\varphi_2(t)=x_0+\int_{t_0}^{t}f(s,\varphi_2(s))ds
```
(índices restituidos — ⟦T-L10P05⟧)
$`t_0\in(a_1,b_1)`$, $`(t,\varphi_1(t))\in U(t_0,x_0)`$ $`\forall t\in(a_1,b_1)`$; $`t_0\in(a_2,b_2)`$, $`(t,\varphi_2(t))\in U(t_0,x_0)`$ $`\forall t\in(a_2,b_2)`$. ([L10, diap. 5](../Fuentes/Texto/Lec10-es.md#s5))

Consideremos $`(\alpha,\beta)=(a_1,b_1)\cap(a_2,b_2)`$. Mostremos que $`\varphi_1(t)\equiv\varphi_2(t)`$ en $`(\alpha,\beta)`$.
```math
\underbrace{|\varphi_1(t)-\varphi_2(t)|}_{v(t)}=\Bigl|\int_{t_0}^{t}f(s,\varphi_1(s))ds-\int_{t_0}^{t}f(s,\varphi_2(s))ds\Bigr|.
```
Consideremos $`v(t)`$ en $`(\alpha,\beta)`$ ($`(s,\varphi_1(s))\in U(t_0,x_0)`$, $`(s,\varphi_2(s))\in U(t_0,x_0)`$ $`\Rightarrow`$ $`|f(s,\varphi_1(s))-f(s,\varphi_2(s))|\le L|\varphi_1(s)-\varphi_2(s)|`$):
```math
0\le v(t)\le\int_{t_0}^{t}|f(s,\varphi_1(s))-f(s,\varphi_2(s))|ds\le\int_{t_0}^{t}L|\varphi_1(s)-\varphi_2(s)|ds\le\Bigl|\int_{t_0}^{t}L\,v(s)ds\Bigr|.
```
([L10, diap. 6](../Fuentes/Texto/Lec10-es.md#s6))

Estamos en las condiciones del corolario del [lema de Gronwall](<../Conceptos/Lema de Gronwall.md>) $`\Rightarrow`$ $`v(t)\equiv0`$ en $`(\alpha,\beta)`$ $`\Rightarrow`$ $`\varphi_1(t)\equiv\varphi_2(t)`$ en $`(\alpha,\beta)`$ $`\Rightarrow`$ $`G`$ es un dominio de unicidad. ∎ ([L10, diap. 7](../Fuentes/Texto/Lec10-es.md#s7))

*Bloque de: [Teorema de unicidad](<../Conceptos/Teorema de unicidad.md#proof>)*

</details>

> [!IMPORTANT]
> **Las gráficas de las soluciones en el entorno $`U`$**
>
> En la pizarra se supone que $`(t,\varphi_i(t))\in U(t_0,x_0)`$ en todo $`(a_i,b_i)`$; no se discute cómo reducir los intervalos si fuera necesario ([L10, diap. 5](../Fuentes/Texto/Lec10-es.md#s5)).

## Esquema de la respuesta (qué decir, por orden)

1. El enunciado del teorema 2.5.1.
2. Dos soluciones, las ecuaciones integrales, el entorno $`U`$ con constante $`L`$.
3. La función $`v=|\varphi_1-\varphi_2|`$ en la intersección de los intervalos.
4. La estimación $`0\le v\le|\int Lv|`$.
5. El corolario del lema de Gronwall ⇒ $`v\equiv0`$.

## Qué más pueden preguntar

- El corolario del lema de Gronwall ([L9, diap. 14](../Fuentes/Texto/Lec09-es.md#s14)).
- El teorema de existencia y unicidad 2.5.2, Q34 ([L10, diap. 8](../Fuentes/Texto/Lec10-es.md#s8)).

## Errores típicos

- En la pizarra faltan índices ($`\varphi(s)`$ en lugar de $`\varphi_2(s)`$) ⟦T-L10P05⟧ ([L10, diap. 5](../Fuentes/Texto/Lec10-es.md#s5)).
- Hace falta precisamente la estimación con el valor absoluto de una integral: es la forma del corolario del lema de Gronwall ([L10, diap. 6](../Fuentes/Texto/Lec10-es.md#s6)).

## Preguntas relacionadas

- [Q32 Lema de Gronwall](<Q32 Lema de Gronwall.md>) — Lema de Gronwall.
- [Q31 Punto de unicidad y dominio de unicidad](<Q31 Punto de unicidad y dominio de unicidad.md>) — Punto de unicidad y dominio de unicidad.
- [Q34 Teorema de existencia y unicidad](<Q34 Teorema de existencia y unicidad.md>) — Teorema de existencia y unicidad.
- [Q02 Teoremas de existencia y unicidad, soluciones singulares, generales y particulares](<Q02 Teoremas de existencia y unicidad, soluciones singulares, generales y particulares.md>) — Teoremas de existencia y unicidad (enunciados). Soluciones singulares, generales y particulares.

## Tarjetas

#flashcards/ode

- **¿Teorema de unicidad 2.5.1?** — $`f\in C(G)`$, $`f\in\mathrm{Lip}_{x,loc}(G)`$ ⇒ $`G`$ es un dominio de unicidad ([L10, diap. 4](../Fuentes/Texto/Lec10-es.md#s4))
- **¿Estimación clave en la demostración del teorema 2.5.1?** — $`0\le v(t)\le|\int_{t_0}^tLv(s)ds|`$, $`v=|\varphi_1-\varphi_2|`$ ⇒ $`v\equiv0`$ por Gronwall ([L10, diap. 6](../Fuentes/Texto/Lec10-es.md#s6))

## Fuentes

- [L9, diap. 11](../Fuentes/Texto/Lec09-es.md#s11) · [transcripción Lec09, diapositiva 11](../Fuentes/Texto/Lec09-es.md#s11)
- [L9, diap. 14](../Fuentes/Texto/Lec09-es.md#s14) · [transcripción Lec09, diapositiva 14](../Fuentes/Texto/Lec09-es.md#s14)
- [L10, diap. 4](../Fuentes/Texto/Lec10-es.md#s4) · [transcripción Lec10, diapositiva 4](../Fuentes/Texto/Lec10-es.md#s4)
- [L10, diap. 5](../Fuentes/Texto/Lec10-es.md#s5) · [transcripción Lec10, diapositiva 5](../Fuentes/Texto/Lec10-es.md#s5)
- [L10, diap. 6](../Fuentes/Texto/Lec10-es.md#s6) · [transcripción Lec10, diapositiva 6](../Fuentes/Texto/Lec10-es.md#s6)
- [L10, diap. 7](../Fuentes/Texto/Lec10-es.md#s7) · [transcripción Lec10, diapositiva 7](../Fuentes/Texto/Lec10-es.md#s7)
- [L10, diap. 8](../Fuentes/Texto/Lec10-es.md#s8) · [transcripción Lec10, diapositiva 8](../Fuentes/Texto/Lec10-es.md#s8)

Notas: [Dominio de unicidad](<../Conceptos/Dominio de unicidad.md>), [Teorema de unicidad](<../Conceptos/Teorema de unicidad.md>)
