---
id: Q29
type: exam-question
number: 29
original: Лемма о равномерной сходимости пикаровских приближений.
status: draft
confidence: high
time_to_answer: 5 min
tags:
- exam
- ode/picard
---
# Q29. Lema de la convergencia uniforme de las aproximaciones de Picard.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q29 Lema de la convergencia uniforme de las iteraciones de Picard.md`](<../../../diffeq/es/Preguntas/Q29 Lema de la convergencia uniforme de las iteraciones de Picard.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Lema 2.4.4: $`\varphi_m\rightrightarrows\varphi`$ en $`[t_0,t_0+h]`$ ([L9, diap. 5](../Fuentes/Texto/Lec09-es.md#s5)). Las sumas parciales de la serie $`\varphi_0+\sum(\varphi_m-\varphi_{m-1})`$ son $`\varphi_k`$; por el lema 2.4.3 los términos de la serie están mayorados por los números $`a_m=\frac ML\frac{(Lh)^m}{m!}`$ ([L9, diap. 6](../Fuentes/Texto/Lec09-es.md#s6)), y $`\sum a_m\le\frac MLe^{Lh}`$ converge: por el criterio de Weierstrass la serie, y con ella la sucesión, convergen uniformemente ([L9, diap. 7](../Fuentes/Texto/Lec09-es.md#s7)).

## Respuesta detallada

### Teorema

> **Lema 2.4.4**
>
> La sucesión $`\{\varphi_m(t)\}`$ converge uniformemente en $`[t_0,t_0+h]`$. En otras palabras, $`\exists\varphi(t)`$ tal que $`\forall t\in[t_0,t_0+h]`$
> ```math
> \varphi_m(t)\rightrightarrows\varphi(t)\quad\text{cuando}\quad m\to\infty.
> ```
> ([L9, diap. 5](../Fuentes/Texto/Lec09-es.md#s5))
>
> *Bloque de: [Lema de la convergencia uniforme de las iteraciones de Picard](<../Conceptos/Lema de la convergencia uniforme de las iteraciones de Picard.md#thm>)*

### Demostración

<details>
<summary><b>Demostración (pizarras)</b></summary>

Consideremos la serie de funciones $`\varphi_0(t)+\displaystyle\sum_{m=1}^{\infty}[\varphi_m(t)-\varphi_{m-1}(t)]`$.

Observemos que la suma parcial de la serie tiene la forma $`\Sigma_k=\varphi_0(t)+(\varphi_1-\varphi_0)+(\varphi_2-\varphi_1)+\dots+(\varphi_k-\varphi_{k-1})=\varphi_k`$. La serie converge $`\iff`$ converge la sucesión de sumas parciales $`\Sigma_k`$ $`\iff`$ $`\{\varphi_k\}`$ converge.

Aplicamos el criterio de Weierstrass: $`\sum\limits_{k=0}^{\infty}g_k(t)`$, $`|g_k(t)|\le a_k`$ y $`\sum\limits_{k=0}^{\infty}a_k`$ converge $`\Rightarrow`$ $`\sum\limits_{k=0}^{\infty}g_k(t)`$ converge.
```math
|g_m(t)|=|\varphi_m(t)-\varphi_{m-1}(t)|\underset{\text{lema 2.4.3}}{\le}\frac ML\frac{[L(t-t_0)]^m}{m!}\underset{t\in[t_0,t_0+h]}{\le}\frac ML\frac{(Lh)^m}{m!}=:a_m.
```
([L9, diap. 6](../Fuentes/Texto/Lec09-es.md#s6))
```math
\sum_{m=1}^{\infty}a_m=\sum_{m=1}^{\infty}\frac ML\frac{(Lh)^m}{m!}=\frac ML\sum_{m=1}^{\infty}\frac{(Lh)^m}{m!}\le\frac ML\sum_{m=0}^{\infty}\frac{(Lh)^m}{m!}=\frac MLe^{Lh}\ \text{— converge}
```
$`\Rightarrow`$ $`\sum\limits_{m=1}^{\infty}(\varphi_m(t)-\varphi_{m-1}(t))`$ converge $`\Rightarrow`$ $`\varphi_0(t)+\sum\limits_{m=1}^{\infty}(\varphi_m(t)-\varphi_{m-1}(t))`$ converge $`\Rightarrow`$ $`\{\varphi_m\}`$ converge.

**¡Y todas las convergencias son uniformes!** ∎ ([L9, diap. 7](../Fuentes/Texto/Lec09-es.md#s7))

*Bloque de: [Lema de la convergencia uniforme de las iteraciones de Picard](<../Conceptos/Lema de la convergencia uniforme de las iteraciones de Picard.md#proof>)*

</details>

## Esquema de la respuesta (qué decir, por orden)

1. La serie $`\varphi_0+\sum(\varphi_m-\varphi_{m-1})`$ y sus sumas parciales.
2. El criterio de Weierstrass.
3. El mayorante $`a_m`$ del lema 2.4.3 y la convergencia de $`\sum a_m`$.
4. Conclusión: convergencia uniforme de $`\varphi_m`$.

## Qué más pueden preguntar

- El criterio de Weierstrass: un recordatorio en la pizarra ([L9, diap. 6](../Fuentes/Texto/Lec09-es.md#s6)).
- Lo que sigue: lema 2.4.5, Q30 ([L9, diap. 8](../Fuentes/Texto/Lec09-es.md#s8)).

## Errores típicos

- La uniformidad la da precisamente el criterio de Weierstrass: el mayorante $`a_m`$ no depende de $`t`$ ([L9, diap. 6](../Fuentes/Texto/Lec09-es.md#s6), [diap. 7](../Fuentes/Texto/Lec09-es.md#s7)).

## Preguntas relacionadas

- [Q28 Lema de la estimación de las iteraciones de Picard](<Q28 Lema de la estimación de las iteraciones de Picard.md>) — Lema de la estimación de las aproximaciones de Picard.
- [Q30 Conclusión de la demostración del teorema de Picard](<Q30 Conclusión de la demostración del teorema de Picard.md>) — Final de la demostración del teorema de Picard.

## Tarjetas

#flashcards/ode

- **¿Mayorante de la serie en el lema 2.4.4?** — $`a_m=\frac ML\frac{(Lh)^m}{m!}`$, $`\sum a_m\le\frac MLe^{Lh}`$ ([L9, diap. 7](../Fuentes/Texto/Lec09-es.md#s7))

## Fuentes

- [L9, diap. 5](../Fuentes/Texto/Lec09-es.md#s5) · [transcripción Lec09, diapositiva 5](../Fuentes/Texto/Lec09-es.md#s5)
- [L9, diap. 6](../Fuentes/Texto/Lec09-es.md#s6) · [transcripción Lec09, diapositiva 6](../Fuentes/Texto/Lec09-es.md#s6)
- [L9, diap. 7](../Fuentes/Texto/Lec09-es.md#s7) · [transcripción Lec09, diapositiva 7](../Fuentes/Texto/Lec09-es.md#s7)
- [L9, diap. 8](../Fuentes/Texto/Lec09-es.md#s8) · [transcripción Lec09, diapositiva 8](../Fuentes/Texto/Lec09-es.md#s8)

Notas: [Lema de la convergencia uniforme de las iteraciones de Picard](<../Conceptos/Lema de la convergencia uniforme de las iteraciones de Picard.md>)
