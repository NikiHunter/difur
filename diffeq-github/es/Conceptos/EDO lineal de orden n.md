---
id: linear-ode-n
type: definition
status: needs-check
tags:
- ode/linear-n
---
# EDO lineal de orden n

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/EDO lineal de orden n.md`](<../../../diffeq/es/Conceptos/EDO lineal de orden n.md>). Edite la fuente, no este archivo.

El capítulo 3 del curso es «ED lineales de orden superior». ([L11b, diap. 4](../Fuentes/Texto/Lec11b-es.md#s4))

<a id="def"></a>

> **Definición 3.1.1**
>
> Se llama ED lineal de orden $`n`$ (**EDL-$`n`$**) a una expresión
> ```math
> x^{(n)}(t)+p_1(t)x^{(n-1)}(t)+\dots+p_n(t)x(t)=q(t),
> ```
> donde $`p_1(t),\dots,p_n(t)\in C([a,b])`$ son funciones dadas. ([L11b, diap. 5](../Fuentes/Texto/Lec11b-es.md#s5))

<a id="def2"></a>

> **Definición 3.1.2**
>
> Una función $`\varphi(t)`$ se llama **solución de la EDL-$`n`$ en $`(\alpha,\beta)`$** si
> 1. $`\varphi\in C^n((\alpha,\beta))`$,
> 2. $`\varphi^{(n)}(t)+p_1(t)\varphi^{(n-1)}(t)+\dots+p_n(t)\varphi(t)\equiv q(t)`$, $`\forall t\in(\alpha,\beta)`$,
> 3. $`(t,\varphi(t))\in G=(\alpha,\beta)\times\mathbb{R}`$.
>
> ([L11b, diap. 5](../Fuentes/Texto/Lec11b-es.md#s5))

> [!WARNING]
> **⟦M-L11bP05⟧ Intervalos inconsistentes (abierto)**
>
> Los coeficientes se dan en el segmento $`[a,b]`$, la solución en $`(\alpha,\beta)`$, y el [teorema 3.1.1](<Teorema de existencia y unicidad para EDL-n.md>) usa el intervalo $`(a,b)`$; la definición no dice nada de la continuidad de $`q(t)`$, aunque la demostración usa $`\mathbb{Q}\in C((a,b))`$ ([L11b, diap. 11](../Fuentes/Texto/Lec11b-es.md#s11)). Se transcribe como en la diapositiva. ([L11b, diap. 5](../Fuentes/Texto/Lec11b-es.md#s5))

Observación (pizarra): para una EDO $`(t,\varphi(t))\in G\subset\mathbb{R}^2`$ es un dominio arbitrario; para una EDL-$`n`$ $`G=(\alpha,\beta)\times\mathbb{R}\subset\mathbb{R}^2`$ es una franja vertical. ([L11b, diap. 6](../Fuentes/Texto/Lec11b-es.md#s6))

Ejemplo: [Ejemplo — EDL-3](<../Ejemplos/Ejemplo — EDL-3.md>).
