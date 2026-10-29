---
id: Q14
type: exam-question
number: 14
original: Начало доказательства теоремы Пеано.
status: draft
confidence: medium
time_to_answer: 6 min
tags:
- exam
- ode/peano
---
# Q14. Comienzo de la demostración del teorema de Peano.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q14 Inicio de la demostración del teorema de Peano.md`](<../../../diffeq/es/Preguntas/Q14 Inicio de la demostración del teorema de Peano.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Basta demostrar que la ecuación integral tiene solución (lema 1.4.1). Construimos en $`G`$ un rectángulo $`R=\{|t-t_0|\le a,\ |x-x_0|\le b\}\subset G`$, que es compacto ([L5, diap. 5](../Fuentes/Texto/Lec05-es.md#s5)); $`M:=\max_R|f|`$, $`h:=\min\{a,\frac bM\}`$; demostramos la existencia en $`[t_0,t_0+h]`$; sobre la partición $`t_0<t_1<\dots<t_k=t_0+h`$ construimos la poligonal de Euler ([L5, diap. 6](../Fuentes/Texto/Lec05-es.md#s6), [diap. 7](../Fuentes/Texto/Lec05-es.md#s7)).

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
<summary><b>Comienzo de la demostración (pizarras de la lección 5)</b></summary>

Ahora nos basta con demostrar que $`\exists`$ una solución de la ecuación integral $`\varphi(t)=x_0+\displaystyle\int_{t_0}^{t}f(s,\varphi(s))ds`$ (por el [lema 1.4.1](<../Conceptos/Lema de la ecuación integral equivalente.md>)).

**1)** Construimos en $`G`$ un rectángulo $`R=\{(t,x):|t-t_0|\le a,\ |x-x_0|\le b\}`$; $`a,b`$ se elige de modo que $`R\subset G`$. $`R`$ siempre puede construirse, pues $`G`$ es un dominio. $`R`$ es un conjunto cerrado y acotado $`\Rightarrow`$ $`R`$ es compacto. ([L5, diap. 5](../Fuentes/Texto/Lec05-es.md#s5))

$`R\subset G`$, $`R`$ es compacto, $`f\in C(G)`$ $`\Rightarrow`$ $`f\in C(R)`$ y $`f`$ alcanza en $`R`$ sus valores máximo y mínimo.

**2)** $`M:=\max\limits_{(t,x)\in R}|f(t,x)|`$, $`h:=\min\Bigl\{a,\dfrac bM\Bigr\}`$. Demostremos que la solución de la ecuación integral existe en $`[t_0,t_0+h]`$.

**3)** Consideremos la partición $`[t_0,t_0+h]`$: $`t_0<t_1<t_2<\dots<t_k=t_0+h`$ — y construyamos la [poligonal de Euler](<../Conceptos/Poligonal de Euler.md>). ([L5, diap. 6](../Fuentes/Texto/Lec05-es.md#s6))

*Bloque de: [Teorema de Peano](<../Conceptos/Teorema de Peano.md#proof-start>)*

</details>

> [!IMPORTANT]
> **Solo el segmento $`[t_0,t_0+h]`$**
>
> La solución se construye en $`[t_0,t_0+h]`$ («Demostremos que la solución de la ecuación integral existe en $`[t_0,t_0+h]`$»); las diapositivas no tratan el segmento $`[t_0-h,t_0]`$ ([L5, diap. 6](../Fuentes/Texto/Lec05-es.md#s6)).

## Esquema de la respuesta (qué decir, por orden)

1. Reducción a la ecuación integral.
2. El rectángulo $`R\subset G`$ y su compacidad.
3. $`M=\max_R|f|`$ (se alcanza en un compacto), $`h=\min\{a,b/M\}`$.
4. La partición $`[t_0,t_0+h]`$ y la fórmula de la poligonal de Euler.

## Qué más pueden preguntar

- Por qué $`R`$ puede construirse: $`G`$ es un dominio ([L5, diap. 5](../Fuentes/Texto/Lec05-es.md#s5)).
- Las propiedades de la poligonal: lema 1.4.2, Q15 ([L5, diap. 8](../Fuentes/Texto/Lec05-es.md#s8)).

## Errores típicos

- En la diapositiva impresa $`h=\min\{a,\frac bm\}`$ es una errata; lo correcto es $`\frac bM`$ ⟦S-L05P08⟧ ([L5, diap. 8](../Fuentes/Texto/Lec05-es.md#s8)).
- La $`g'(t)`$ de la poligonal es discontinua en los nodos; los valores $`g'(t_0)`$, $`g'(t_k)`$ se fijan por convenio ([L5, diap. 7](../Fuentes/Texto/Lec05-es.md#s7)).

## Preguntas relacionadas

- [Q13 Teorema de Peano y lema de la ecuación integral equivalente](<Q13 Teorema de Peano y lema de la ecuación integral equivalente.md>) — Teorema de Peano. Lema de la ecuación integral equivalente.
- [Q15 Poligonales de Euler y el lema de sus propiedades](<Q15 Poligonales de Euler y el lema de sus propiedades.md>) — Poligonales de Euler. Lema sobre las propiedades de las poligonales de Euler.
- [Q19 Conclusión de la demostración del teorema de Peano](<Q19 Conclusión de la demostración del teorema de Peano.md>) — Final de la demostración del teorema de Peano.

## Tarjetas

#flashcards/ode

- **¿Cómo empieza la demostración del teorema de Peano?** — Reducimos a la ecuación integral y construimos el compacto $`R\subset G`$, $`M=\max_R|f|`$, $`h=\min\{a,b/M\}`$ ([L5, diap. 6](../Fuentes/Texto/Lec05-es.md#s6))
- **¿Fórmula de la poligonal de Euler en $`[t_m,t_{m+1}]`$?** — $`g(t)=g(t_m)+f(t_m,g(t_m))(t-t_m)`$ ([L5, diap. 7](../Fuentes/Texto/Lec05-es.md#s7))

## Fuentes

- [L4, diap. 7](../Fuentes/Texto/Lec04-es.md#s7) · [transcripción Lec04, diapositiva 7](../Fuentes/Texto/Lec04-es.md#s7)
- [L5, diap. 4](../Fuentes/Texto/Lec05-es.md#s4) · [transcripción Lec05, diapositiva 4](../Fuentes/Texto/Lec05-es.md#s4)
- [L5, diap. 5](../Fuentes/Texto/Lec05-es.md#s5) · [transcripción Lec05, diapositiva 5](../Fuentes/Texto/Lec05-es.md#s5)
- [L5, diap. 6](../Fuentes/Texto/Lec05-es.md#s6) · [transcripción Lec05, diapositiva 6](../Fuentes/Texto/Lec05-es.md#s6)
- [L5, diap. 7](../Fuentes/Texto/Lec05-es.md#s7) · [transcripción Lec05, diapositiva 7](../Fuentes/Texto/Lec05-es.md#s7)
- [L5, diap. 8](../Fuentes/Texto/Lec05-es.md#s8) · [transcripción Lec05, diapositiva 8](../Fuentes/Texto/Lec05-es.md#s8)

Notas: [Poligonal de Euler](<../Conceptos/Poligonal de Euler.md>), [Teorema de Peano](<../Conceptos/Teorema de Peano.md>)
