---
id: Q28
type: exam-question
number: 28
original: Лемма об оценке пикаровских приближений.
status: draft
confidence: high
time_to_answer: 6 min
tags:
- exam
- ode/picard
---
# Q28. Lema de la estimación de las aproximaciones de Picard.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q28 Lema de la estimación de las iteraciones de Picard.md`](<../../../diffeq/es/Preguntas/Q28 Lema de la estimación de las iteraciones de Picard.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Lema 2.4.3: $`|\varphi_{m+1}(t)-\varphi_m(t)|\le\frac ML\frac{[L(t-t_0)]^{m+1}}{(m+1)!}`$ en $`[t_0,t_0+h]`$ ([L8, diap. 11](../Fuentes/Texto/Lec08-es.md#s11)). Base: $`|\varphi_1-\varphi_0|\le M(t-t_0)`$; paso: por el teorema 2.3.2, $`f`$ es lipschitziana en el compacto $`R`$ con constante $`L`$, así que $`|\varphi_{m+1}-\varphi_m|\le\int_{t_0}^tL|\varphi_m-\varphi_{m-1}|ds`$, y sustituyendo la hipótesis de inducción se obtiene la estimación factorial ([L8, diap. 12](../Fuentes/Texto/Lec08-es.md#s12), [diap. 13](../Fuentes/Texto/Lec08-es.md#s13)).

## Respuesta detallada

### Teorema

> **Lema 2.4.3**
>
> Para todo $`m=0,1,\dots`$ se cumple la estimación
> ```math
> |\varphi_{m+1}(t)-\varphi_m(t)|\leqslant\frac ML\frac{[L(t-t_0)]^{m+1}}{(m+1)!}\qquad\forall t\in[t_0,t_0+h].
> ```
> ([L8, diap. 11](../Fuentes/Texto/Lec08-es.md#s11))
>
> *Bloque de: [Lema de la estimación de las iteraciones de Picard](<../Conceptos/Lema de la estimación de las iteraciones de Picard.md#thm>)*

### Demostración

<details>
<summary><b>Demostración (pizarras) — inducción sobre $`m`$</b></summary>

**Base** $`m=0`$: $`\varphi_0(t)\equiv x_0`$, $`\varphi_1(t)=x_0+\displaystyle\int_{t_0}^tf(s,\varphi_0(s))ds`$;
```math
|\varphi_1(t)-\varphi_0(t)|=\Bigl|\int_{t_0}^{t}f(s,\varphi_0(s))ds\Bigr|\le M(t-t_0)=\frac{M\cdot L(t-t_0)}{L\cdot1!}\ ✓
```
**Hipótesis de inducción:** la estimación se cumple para $`0,1,\dots,m-1`$. **Paso de inducción:** $`m-1\mapsto m`$:
```math
|\varphi_{m+1}(t)-\varphi_m(t)|=\Bigl|\int_{t_0}^{t}f(s,\varphi_m(s))ds-\int_{t_0}^{t}f(s,\varphi_{m-1}(s))ds\Bigr|\le\int_{t_0}^{t}|f(s,\varphi_m(s))-f(s,\varphi_{m-1}(s))|ds\ \le
```
$`f\in\mathrm{Lip}_{x,loc}(G)`$, $`(s,\varphi_m(s))\in R\subset G`$, $`(s,\varphi_{m-1}(s))\in R\subset G`$, $`R`$ es compacto $`\Rightarrow`$ $`f\in\mathrm{Lip}_x(K)`$ ([teorema 2.3.2](<../Conceptos/Teorema de las funciones lipschitzianas en compactos.md>)) $`\Rightarrow`$ $`|f(s,\varphi_m(s))-f(s,\varphi_{m-1}(s))|\le L|\varphi_m(s)-\varphi_{m-1}(s)|`$. ([L8, diap. 12](../Fuentes/Texto/Lec08-es.md#s12))
```math
\le\int_{t_0}^{t}L|\varphi_m(s)-\varphi_{m-1}(s)|ds\ \le
```
Por la hipótesis de inducción $`|\varphi_m(s)-\varphi_{m-1}(s)|\le\dfrac ML\dfrac{[L(s-t_0)]^m}{m!}`$:
```math
\le\int_{t_0}^{t}L\cdot\frac ML\frac{[L(s-t_0)]^m}{m!}ds=\frac ML\frac{L^{m+1}}{m!}\int_{t_0}^{t}(s-t_0)^mds=\frac ML\frac{L^{m+1}}{m!}\frac{(s-t_0)^{m+1}}{m+1}\Bigg|_{t_0}^{t}=\frac ML\frac{L^{m+1}(t-t_0)^{m+1}}{(m+1)!}.\ ∎
```
([L8, diap. 13](../Fuentes/Texto/Lec08-es.md#s13))

*Bloque de: [Lema de la estimación de las iteraciones de Picard](<../Conceptos/Lema de la estimación de las iteraciones de Picard.md#proof>)*

</details>

## Esquema de la respuesta (qué decir, por orden)

1. El enunciado del lema 2.4.3.
2. Base $`m=0`$: $`M(t-t_0)=\frac{M}{L}\frac{L(t-t_0)}{1!}`$.
3. Paso: la diferencia de las integrales y la lipschitzianidad en el compacto $`R`$.
4. La integral de $`(s-t_0)^m`$: la estimación factorial.

## Qué más pueden preguntar

- Cómo se usa: como mayorante de la serie en el lema 2.4.4 ([L9, diap. 6](../Fuentes/Texto/Lec09-es.md#s6)).
- Lipschitzianidad en un compacto: teorema 2.3.2 ([L7, diap. 11](../Fuentes/Texto/Lec07-es.md#s11)).

## Errores típicos

- $`L`$ es la constante de Lipschitz en el compacto $`R`$ (teorema 2.3.2), no la constante de la condición local ([L8, diap. 12](../Fuentes/Texto/Lec08-es.md#s12)).
- El paso usa la hipótesis para $`m-1`$: $`|\varphi_m-\varphi_{m-1}|\le\frac ML\frac{[L(s-t_0)]^m}{m!}`$ ([L8, diap. 13](../Fuentes/Texto/Lec08-es.md#s13)).

## Preguntas relacionadas

- [Q27 Lema de las propiedades de las iteraciones de Picard](<Q27 Lema de las propiedades de las iteraciones de Picard.md>) — Lema sobre las propiedades de las aproximaciones de Picard.
- [Q29 Lema de la convergencia uniforme de las iteraciones de Picard](<Q29 Lema de la convergencia uniforme de las iteraciones de Picard.md>) — Lema de la convergencia uniforme de las aproximaciones de Picard.
- [Q25 Teorema de las funciones lipschitzianas en compactos](<Q25 Teorema de las funciones lipschitzianas en compactos.md>) — Teorema de las funciones lipschitzianas en compactos.

## Tarjetas

#flashcards/ode

- **¿Estimación factorial de las aproximaciones de Picard?** — $`|\varphi_{m+1}-\varphi_m|\le\frac ML\frac{[L(t-t_0)]^{m+1}}{(m+1)!}`$ ([L8, diap. 11](../Fuentes/Texto/Lec08-es.md#s11))

## Fuentes

- [L7, diap. 11](../Fuentes/Texto/Lec07-es.md#s11) · [transcripción Lec07, diapositiva 11](../Fuentes/Texto/Lec07-es.md#s11)
- [L8, diap. 11](../Fuentes/Texto/Lec08-es.md#s11) · [transcripción Lec08, diapositiva 11](../Fuentes/Texto/Lec08-es.md#s11)
- [L8, diap. 12](../Fuentes/Texto/Lec08-es.md#s12) · [transcripción Lec08, diapositiva 12](../Fuentes/Texto/Lec08-es.md#s12)
- [L8, diap. 13](../Fuentes/Texto/Lec08-es.md#s13) · [transcripción Lec08, diapositiva 13](../Fuentes/Texto/Lec08-es.md#s13)
- [L9, diap. 6](../Fuentes/Texto/Lec09-es.md#s6) · [transcripción Lec09, diapositiva 6](../Fuentes/Texto/Lec09-es.md#s6)

Notas: [Lema de la estimación de las iteraciones de Picard](<../Conceptos/Lema de la estimación de las iteraciones de Picard.md>)
