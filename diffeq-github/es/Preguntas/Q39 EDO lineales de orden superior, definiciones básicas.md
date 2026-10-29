---
id: Q39
type: exam-question
number: 39
original: Линейные ДУ высших порядков. Основные определения.
status: draft
confidence: high
time_to_answer: 4 min
tags:
- exam
- ode/linear-n
---
# Q39. ED lineales de orden superior. Definiciones básicas.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q39 EDO lineales de orden superior, definiciones básicas.md`](<../../../diffeq/es/Preguntas/Q39 EDO lineales de orden superior, definiciones básicas.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Una EDL-$`n`$ es $`x^{(n)}+p_1(t)x^{(n-1)}+\dots+p_n(t)x=q(t)`$ con $`p_i`$ dadas; una solución en $`(\alpha,\beta)`$ es una función $`\varphi\in C^n`$ que convierte la ecuación en una identidad, con $`(t,\varphi(t))\in G=(\alpha,\beta)\times\mathbb{R}`$ ([L11b, diap. 5](../Fuentes/Texto/Lec11b-es.md#s5)). Problema de Cauchy: fijamos $`t_0\in(a,b)`$ y $`n`$ números $`x_0,x_0',\dots,x_0^{(n-1)}`$ y exigimos $`\varphi^{(k)}(t_0)=x_0^{(k)}`$, $`k=0,\dots,n-1`$ ([L11b, diap. 7](../Fuentes/Texto/Lec11b-es.md#s7)). Para $`q\equiv0`$ la ecuación es homogénea (EDLH-$`n`$) ([L12, diap. 4](../Fuentes/Texto/Lec12-es.md#s4)).

## Respuesta detallada

### Definiciones

> **Definición 3.1.1**
>
> Se llama ED lineal de orden $`n`$ (**EDL-$`n`$**) a una expresión
> ```math
> x^{(n)}(t)+p_1(t)x^{(n-1)}(t)+\dots+p_n(t)x(t)=q(t),
> ```
> donde $`p_1(t),\dots,p_n(t)\in C([a,b])`$ son funciones dadas. ([L11b, diap. 5](../Fuentes/Texto/Lec11b-es.md#s5))
>
> *Bloque de: [EDO lineal de orden n](<../Conceptos/EDO lineal de orden n.md#def>)*

> **Definición 3.1.2**
>
> Una función $`\varphi(t)`$ se llama **solución de la EDL-$`n`$ en $`(\alpha,\beta)`$** si
> 1. $`\varphi\in C^n((\alpha,\beta))`$,
> 2. $`\varphi^{(n)}(t)+p_1(t)\varphi^{(n-1)}(t)+\dots+p_n(t)\varphi(t)\equiv q(t)`$, $`\forall t\in(\alpha,\beta)`$,
> 3. $`(t,\varphi(t))\in G=(\alpha,\beta)\times\mathbb{R}`$.
>
> ([L11b, diap. 5](../Fuentes/Texto/Lec11b-es.md#s5))
>
> *Bloque de: [EDO lineal de orden n](<../Conceptos/EDO lineal de orden n.md#def2>)*

> **Definición 3.1.3**
>
> Se llama solución del problema de Cauchy para una EDL-$`n`$ con datos iniciales $`(t_0,x_0,x_0',\dots,x_0^{(n-1)})`$ a una solución $`\varphi(t)`$ tal que
> ```math
> \varphi(t_0)=x_0,\quad\varphi'(t_0)=x_0',\quad\dots,\quad\varphi^{(n-1)}(t_0)=x_0^{(n-1)}.
> ```
> ([L11b, diap. 7](../Fuentes/Texto/Lec11b-es.md#s7))
>
> *Bloque de: [Problema de Cauchy para una EDL-n](<../Conceptos/Problema de Cauchy para una EDL-n.md#def>)*

> **EDLH-$`n`$ y el operador $`L`$ (diapositiva «§2. Ecuación lineal homogénea de orden $`n`$»)**
>
> ```math
> x^{(n)}+p_1(t)x^{(n-1)}+\dots+p_n(t)x=0,\qquad p_1,\dots,p_n\in C((a,b)).
> ```
> Consideremos el operador $`L:C^n((a,b))\to C((a,b))`$,
> ```math
> L(x):=x^{(n)}+p_1(t)x^{(n-1)}+\dots+p_n(t)x,\qquad x\in C^n((a,b));
> ```
> ```math
> x(t)\ \text{es solución de la EDLH-}n\ \Leftrightarrow\ L(x(t))\equiv0.
> ```
> ([L12, diap. 4](../Fuentes/Texto/Lec12-es.md#s4))
>
> *Bloque de: [Ecuación lineal homogénea de orden n](<../Conceptos/Ecuación lineal homogénea de orden n.md#def>)*

> **EDLNH-$`n`$ y la EDLH-$`n`$ asociada (diapositiva «§4. Ecuaciones diferenciales lineales no homogéneas de orden n»)**
>
> ```math
> x^{(n)}+p_1(t)x^{(n-1)}+\dots+p_n(t)x=q(t),\qquad(3.4.1)
> ```
> ```math
> p_1,\dots,p_n,q\in C(a,b).
> ```
> Consideremos la EDLH-$`n`$ asociada
> ```math
> x^{(n)}+p_1(t)x^{(n-1)}+\dots+p_n(t)x=0.\qquad(3.4.2)
> ```
> ([L14, diap. 4](../Fuentes/Texto/Lec14-es.md#s4))
>
> *Bloque de: [Ecuación lineal no homogénea de orden n](<../Conceptos/Ecuación lineal no homogénea de orden n.md#def>)*

### Ejemplo

> **Ejemplo (pizarra)**
>
> $`x'''+(t^2+1)x'=2\sin t`$ $`\Rightarrow`$ una EDL-3:
> ```math
> q(t)=2\sin t,\qquad p_1(t)=0,\quad p_2(t)=t^2+1,\quad p_3(t)=0.
> ```
> ([L11b, diap. 6](../Fuentes/Texto/Lec11b-es.md#s6))
>
> *Bloque de: [Ejemplo — EDL-3](<../Ejemplos/Ejemplo — EDL-3.md#example>)*

## Esquema de la respuesta (qué decir, por orden)

1. La definición 3.1.1 de EDL-$`n`$.
2. La definición 3.1.2 de solución; $`G`$ es una franja vertical.
3. La definición 3.1.3 del problema de Cauchy ($`n`$ números iniciales).
4. Ecuaciones homogéneas y no homogéneas, el operador $`L`$.
5. Un ejemplo de EDL-3.

## Qué más pueden preguntar

- El teorema de existencia y unicidad 3.1.1 — Q40 ([L11b, diap. 8](../Fuentes/Texto/Lec11b-es.md#s8)).
- La diferencia con una EDO general: $`G=(\alpha,\beta)\times\mathbb{R}`$, no un dominio arbitrario ([L11b, diap. 6](../Fuentes/Texto/Lec11b-es.md#s6)).

## Errores típicos

- En la diapositiva los intervalos $`[a,b]`$, $`(\alpha,\beta)`$, $`(a,b)`$ no concuerdan, y no se dice nada de la continuidad de $`q`$ ⟦M-L11bP05⟧ ([L11b, diap. 5](../Fuentes/Texto/Lec11b-es.md#s5)).
- En el problema de Cauchy hay $`n`$ números iniciales (resaltado con «!» en la diapositiva); la errata $`x_0^{(n_1)}`$ en lugar de $`x_0^{(n-1)}`$ ⟦T-L11bP07⟧ ([L11b, diap. 7](../Fuentes/Texto/Lec11b-es.md#s7)).

## Preguntas relacionadas

- [Q40 Teorema de existencia y unicidad para EDL-n](<Q40 Teorema de existencia y unicidad para EDL-n.md>) — Teorema de existencia y unicidad para una EDL-n.
- [Q41 Propiedades del operador L](<Q41 Propiedades del operador L.md>) — Propiedades del operador que genera las ecuaciones lineales homogéneas de orden n.
- [Q50 Solución general de una EDLNH-n](<Q50 Solución general de una EDLNH-n.md>) — Solución general de una ecuación diferencial lineal no homogénea de orden n.

## Tarjetas

#flashcards/ode

- **¿Solución de una EDL-$`n`$ en $`(\alpha,\beta)`$ (def. 3.1.2)?** — $`\varphi\in C^n((\alpha,\beta))`$, la identidad $`\varphi^{(n)}+p_1\varphi^{(n-1)}+\dots+p_n\varphi\equiv q`$, $`(t,\varphi(t))\in(\alpha,\beta)\times\mathbb{R}`$ ([L11b, diap. 5](../Fuentes/Texto/Lec11b-es.md#s5))
- **¿Datos iniciales del problema de Cauchy para una EDL-$`n`$?** — $`t_0\in(a,b)`$ y $`n`$ números $`x_0,\dots,x_0^{(n-1)}`$: $`\varphi^{(k)}(t_0)=x_0^{(k)}`$ ([L11b, diap. 7](../Fuentes/Texto/Lec11b-es.md#s7))

## Fuentes

- [L11b, diap. 5](../Fuentes/Texto/Lec11b-es.md#s5) · [transcripción Lec11b, diapositiva 5](../Fuentes/Texto/Lec11b-es.md#s5)
- [L11b, diap. 6](../Fuentes/Texto/Lec11b-es.md#s6) · [transcripción Lec11b, diapositiva 6](../Fuentes/Texto/Lec11b-es.md#s6)
- [L11b, diap. 7](../Fuentes/Texto/Lec11b-es.md#s7) · [transcripción Lec11b, diapositiva 7](../Fuentes/Texto/Lec11b-es.md#s7)
- [L11b, diap. 8](../Fuentes/Texto/Lec11b-es.md#s8) · [transcripción Lec11b, diapositiva 8](../Fuentes/Texto/Lec11b-es.md#s8)
- [L12, diap. 4](../Fuentes/Texto/Lec12-es.md#s4) · [transcripción Lec12, diapositiva 4](../Fuentes/Texto/Lec12-es.md#s4)
- [L14, diap. 4](../Fuentes/Texto/Lec14-es.md#s4) · [transcripción Lec14, diapositiva 4](../Fuentes/Texto/Lec14-es.md#s4)

Notas: [EDO lineal de orden n](<../Conceptos/EDO lineal de orden n.md>), [Problema de Cauchy para una EDL-n](<../Conceptos/Problema de Cauchy para una EDL-n.md>), [Ecuación lineal homogénea de orden n](<../Conceptos/Ecuación lineal homogénea de orden n.md>), [Ecuación lineal no homogénea de orden n](<../Conceptos/Ecuación lineal no homogénea de orden n.md>), [Ejemplo — EDL-3](<../Ejemplos/Ejemplo — EDL-3.md>)
