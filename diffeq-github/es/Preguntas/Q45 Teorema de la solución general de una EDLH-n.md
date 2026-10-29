---
id: Q45
type: exam-question
number: 45
original: Теорема об общем решении ОДЛУ-n.
status: draft
confidence: high
time_to_answer: 7 min
tags:
- exam
- ode/linear-homogeneous
---
# Q45. Teorema de la solución general de una EDLH-n.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q45 Teorema de la solución general de una EDLH-n.md`](<../../../diffeq/es/Preguntas/Q45 Teorema de la solución general de una EDLH-n.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Teorema 3.2.4: si $`\varphi_1,\dots,\varphi_n`$ es un SFS de una EDLH-$`n`$, toda solución se escribe de forma única como $`x=c_1\varphi_1+\dots+c_n\varphi_n`$; corolario 3.2.3: un SFS es una base del espacio de soluciones, y para hallar todas las soluciones basta con hallar un SFS ([L13, diap. 4](../Fuentes/Texto/Lec13-es.md#s4)). Existencia de los coeficientes: por el sistema algebraico en el punto $`t_0`$ con wronskiano no nulo y el teorema de unicidad ([L13, diap. 5](../Fuentes/Texto/Lec13-es.md#s5), [diap. 6](../Fuentes/Texto/Lec13-es.md#s6)); unicidad: por la independencia lineal del SFS ([L13, diap. 7](../Fuentes/Texto/Lec13-es.md#s7)).

## Respuesta detallada

### Teorema

> **Teorema 3.2.4**
>
> Sea $`\varphi_1,\dots,\varphi_n`$ un sistema fundamental de soluciones de la EDLH-$`n`$.
>
> Entonces para toda solución $`x(t)`$ de la EDLH-$`n`$ existe un *único* conjunto de constantes $`c_1,\dots,c_n`$ tal que
> ```math
> x(t)=c_1\varphi_1(t)+\dots+c_n\varphi_n(t).
> ```
> ([L13, diap. 4](../Fuentes/Texto/Lec13-es.md#s4))
>
> *Bloque de: [Teorema de la solución general de una EDLH-n](<../Conceptos/Teorema de la solución general de una EDLH-n.md#thm>)*

> **Corolario 3.2.3**
>
> Un SFS es una base del espacio lineal de soluciones de la EDLH-$`n`$.
>
> **Conclusión:** para hallar todas las soluciones de la EDLH-$`n`$ basta con hallar un SFS. ([L13, diap. 4](../Fuentes/Texto/Lec13-es.md#s4))
>
> *Bloque de: [Teorema de la solución general de una EDLH-n](<../Conceptos/Teorema de la solución general de una EDLH-n.md#cor>)*

### Demostración

<details>
<summary><b>Demostración (pizarras)</b></summary>

Consideremos $`x(t)`$, una solución arbitraria de la EDLH-$`n`$, y tomemos un punto arbitrario $`t_0\in(a,b)`$. Planteamos el sistema algebraico lineal con incógnitas $`c_1,\dots,c_n`$:
```math
\begin{cases}c_1\varphi_1(t_0)+\dots+c_n\varphi_n(t_0)=x(t_0)\\ c_1\varphi_1'(t_0)+\dots+c_n\varphi_n'(t_0)=x'(t_0)\\ \dots\dots\dots\\ c_1\varphi_1^{(n-1)}(t_0)+\dots+c_n\varphi_n^{(n-1)}(t_0)=x^{(n-1)}(t_0)\end{cases}
```
$`\Rightarrow`$ el determinante de la matriz de coeficientes de este sistema
```math
\begin{vmatrix}\varphi_1(t_0)&\dots&\varphi_n(t_0)\\ \varphi_1'(t_0)&\dots&\varphi_n'(t_0)\\ \dots&\dots&\dots\\ \varphi_1^{(n-1)}(t_0)&\dots&\varphi_n^{(n-1)}(t_0)\end{vmatrix}\neq0\ \Rightarrow
```
([L13, diap. 5](../Fuentes/Texto/Lec13-es.md#s5))

$`\Rightarrow`$ $`\exists`$ un único conjunto $`\tilde c_1,\dots,\tilde c_n`$, y $`\tilde x(t)=\tilde c_1\varphi_1(t)+\dots+\tilde c_n\varphi_n(t)`$ es solución de la EDLH-$`n`$ por ser combinación lineal de soluciones;
```math
\left.\begin{array}{l}\tilde x(t_0)=\tilde c_1\varphi_1(t_0)+\dots+\tilde c_n\varphi_n(t_0)=x(t_0)\\ \tilde x'(t_0)=x'(t_0)\\ \dots\dots\\ \tilde x^{(n-1)}(t_0)=x^{(n-1)}(t_0)\end{array}\right\}\Rightarrow\ \text{por el teorema de unicidad}\ \tilde x(t)\equiv x(t)
```
$`\Rightarrow`$ $`x(t)=\tilde c_1\varphi_1(t)+\dots+\tilde c_n\varphi_n(t)`$. Demostremos ahora que tal descomposición es única. ([L13, diap. 6](../Fuentes/Texto/Lec13-es.md#s6))

Supongamos que existen $`x(t)=c_1\varphi_1(t)+\dots+c_n\varphi_n(t)`$ y $`x(t)=\tilde c_1\varphi_1(t)+\dots+\tilde c_n\varphi_n(t)`$ $`\Rightarrow`$ $`0=(c_1-\tilde c_1)\varphi_1(t)+\dots+(c_n-\tilde c_n)\varphi_n(t)`$; $`\varphi_1,\dots,\varphi_n`$ son linealmente independientes $`\Rightarrow`$ $`c_1-\tilde c_1=0`$, …, $`c_n-\tilde c_n=0`$ $`\Rightarrow`$ la descomposición según $`(\varphi_1,\dots,\varphi_n)`$ es única. ∎ ([L13, diap. 7](../Fuentes/Texto/Lec13-es.md#s7))

*Bloque de: [Teorema de la solución general de una EDLH-n](<../Conceptos/Teorema de la solución general de una EDLH-n.md#proof>)*

</details>

## Esquema de la respuesta (qué decir, por orden)

1. El enunciado del teorema 3.2.4.
2. El sistema para $`c_i`$ en el punto $`t_0`$; su determinante es el wronskiano del SFS ($`\neq0`$).
3. La función $`\tilde x=\sum\tilde c_i\varphi_i`$ y el teorema de unicidad.
4. Unicidad de la descomposición mediante la independencia.
5. Corolario: una base; la conclusión sobre el SFS.

## Qué más pueden preguntar

- Cómo hallar un SFS con coeficientes constantes: método de Euler, Q49 ([L13, diap. 16](../Fuentes/Texto/Lec13-es.md#s16)).
- El análogo para sistemas es el teorema 4.2.4 ([L15, diap. 18](../Fuentes/Texto/Lec15-es.md#s18)).

## Errores típicos

- El determinante del sistema en $`t_0`$ es el wronskiano del SFS; es $`\neq0`$ por el corolario 3.2.2 ([L13, diap. 5](../Fuentes/Texto/Lec13-es.md#s5)).
- Hay que demostrar tanto la existencia como la unicidad de la descomposición ([L13, diap. 6](../Fuentes/Texto/Lec13-es.md#s6)).

## Preguntas relacionadas

- [Q44 Sistema fundamental de soluciones y el teorema de su existencia](<Q44 Sistema fundamental de soluciones y el teorema de su existencia.md>) — Sistema fundamental de soluciones. Teorema de existencia de un SFS.
- [Q50 Solución general de una EDLNH-n](<Q50 Solución general de una EDLNH-n.md>) — Solución general de una ecuación diferencial lineal no homogénea de orden n.
- [Q56 Solución general de un sistema lineal homogéneo](<Q56 Solución general de un sistema lineal homogéneo.md>) — Solución general de un sistema lineal homogéneo.

## Tarjetas

#flashcards/ode

- **¿Teorema 3.2.4 de la solución general de una EDLH-$`n`$?** — Toda solución es $`x=c_1\varphi_1+\dots+c_n\varphi_n`$ con un único conjunto $`c_i`$, donde $`\varphi_i`$ es un SFS ([L13, diap. 4](../Fuentes/Texto/Lec13-es.md#s4))

## Fuentes

- [L13, diap. 4](../Fuentes/Texto/Lec13-es.md#s4) · [transcripción Lec13, diapositiva 4](../Fuentes/Texto/Lec13-es.md#s4)
- [L13, diap. 5](../Fuentes/Texto/Lec13-es.md#s5) · [transcripción Lec13, diapositiva 5](../Fuentes/Texto/Lec13-es.md#s5)
- [L13, diap. 6](../Fuentes/Texto/Lec13-es.md#s6) · [transcripción Lec13, diapositiva 6](../Fuentes/Texto/Lec13-es.md#s6)
- [L13, diap. 7](../Fuentes/Texto/Lec13-es.md#s7) · [transcripción Lec13, diapositiva 7](../Fuentes/Texto/Lec13-es.md#s7)
- [L13, diap. 16](../Fuentes/Texto/Lec13-es.md#s16) · [transcripción Lec13, diapositiva 16](../Fuentes/Texto/Lec13-es.md#s16)
- [L15, diap. 18](../Fuentes/Texto/Lec15-es.md#s18) · [transcripción Lec15, diapositiva 18](../Fuentes/Texto/Lec15-es.md#s18)

Notas: [Teorema de la solución general de una EDLH-n](<../Conceptos/Teorema de la solución general de una EDLH-n.md>)
