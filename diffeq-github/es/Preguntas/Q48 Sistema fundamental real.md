---
id: Q48
type: exam-question
number: 48
original: Овеществление ФСР.
status: draft
confidence: high
time_to_answer: 6 min
tags:
- exam
- ode/constant-coefficients
---
# Q48. Paso a un SFS real.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q48 Sistema fundamental real.md`](<../../../diffeq/es/Preguntas/Q48 Sistema fundamental real.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Lema 3.3.4: si $`y_1,\dots,y_n`$ es un SFS y $`y_1=\bar y_2`$, entonces $`\psi_1=\frac{y_1+y_2}2`$, $`\psi_2=\frac{y_1-y_2}{2i}`$, $`y_3,\dots,y_n`$ también es un SFS ([L13, diap. 12](../Fuentes/Texto/Lec13-es.md#s12)). $`\psi_1,\psi_2`$ son soluciones por ser combinaciones lineales; el wronskiano del nuevo sistema es $`\det\Phi\cdot\det K`$, donde $`\det K=-\frac1{2i}\neq0`$ ([L13, diap. 13](../Fuentes/Texto/Lec13-es.md#s13), [diap. 14](../Fuentes/Texto/Lec13-es.md#s14)). Para un par $`\alpha\pm i\beta`$ se obtienen las soluciones reales $`e^{\alpha t}\cos\beta t`$, $`e^{\alpha t}\sin\beta t`$ ([L13, diap. 17](../Fuentes/Texto/Lec13-es.md#s17)).

## Respuesta detallada

### Teorema

> **Lema 3.3.4**
>
> Sean $`y_1,\dots,y_n`$ un sistema fundamental de soluciones de la EDLH-$`n`$. Supongamos además que $`y_1=\overline{y}_2`$. Pongamos
> ```math
> \psi_1=\frac{y_1+y_2}{2},\qquad\psi_2=\frac{y_1-y_2}{2i}.
> ```
> Entonces $`\psi_1,\psi_2,y_3,\dots,y_n`$ también es un sistema fundamental de soluciones.
>
> Anotación manuscrita: $`y_1(t)=a(t)+ib(t)`$, $`y_2(t)=a(t)-ib(t)`$ $`\Rightarrow`$ $`y_1=\overline{y_2}`$. ([L13, diap. 12](../Fuentes/Texto/Lec13-es.md#s12))
>
> *Bloque de: [Sistema fundamental real de soluciones](<../Conceptos/Sistema fundamental real de soluciones.md#thm>)*

### Demostración

<details>
<summary><b>Demostración (pizarras)</b></summary>

**①** $`\psi_1,\psi_2`$ son soluciones de la EDLH-$`n`$, pues son combinaciones lineales de soluciones.

**②** Consideremos los wronskianos
```math
\Phi=\begin{pmatrix}y_1&y_2&\dots&y_n\\ y_1'&y_2'&\dots&y_n'\\ \dots&\dots&\dots&\dots\\ y_1^{(n-1)}&y_2^{(n-1)}&\dots&y_n^{(n-1)}\end{pmatrix},\qquad
\Psi=\begin{pmatrix}\psi_1&\psi_2&y_3&\dots&y_n\\ \psi_1'&\psi_2'&y_3'&\dots&y_n'\\ \dots&\dots&\dots&\dots&\dots\\ \psi_1^{(n-1)}&\psi_2^{(n-1)}&y_3^{(n-1)}&\dots&y_n^{(n-1)}\end{pmatrix}.
```
$`y_1,\dots,y_n`$ es un SFS $`\Rightarrow`$ $`\det\Phi\neq0`$. Mostremos que $`\det\Psi\neq0`$. Introducimos la matriz
```math
K=\begin{pmatrix}\frac12&\frac1{2i}&\\ \frac12&-\frac1{2i}&\mathbb{O}\\ \mathbb{O}&&\begin{matrix}1&&\mathbb{O}\\ &\ddots&\\ \mathbb{O}&&1\end{matrix}\end{pmatrix}_{n\times n}
```
([L13, diap. 13](../Fuentes/Texto/Lec13-es.md#s13))
```math
\det K=\det\begin{pmatrix}\frac12&\frac1{2i}\\ \frac12&-\frac1{2i}\end{pmatrix}\cdot1=-\frac1{4i}-\frac1{4i}=-\frac1{2i}\neq0,\qquad
\det\Psi=\underbrace{\det\Phi}_{\neq0}\cdot\underbrace{\det K}_{\neq0}\neq0.
```
Es decir, $`\psi_1,\psi_2,y_3,\dots,y_n`$ son soluciones de la EDLH-$`n`$ y su wronskiano $`\neq0`$ $`\Rightarrow`$ $`\psi_1,\psi_2,y_3,\dots,y_n`$ son linealmente independientes $`\Rightarrow`$ forman un SFS. ∎ ([L13, diap. 14](../Fuentes/Texto/Lec13-es.md#s14))

*Bloque de: [Sistema fundamental real de soluciones](<../Conceptos/Sistema fundamental real de soluciones.md#proof>)*

</details>

### Ejemplo

> **Un par de raíces complejas (pizarra)**
>
> ```math
> \lambda_1=\alpha+i\beta:\ e^{\lambda_1t}=e^{(\alpha+i\beta)t}=e^{\alpha t}(\cos\beta t+i\sin\beta t);\qquad
> \lambda_2=\alpha-i\beta:\ e^{\lambda_2t}=e^{(\alpha-i\beta)t}=e^{\alpha t}(\cos\beta t-i\sin\beta t);
> ```
> ```math
> \left.\begin{array}{l}y_1=e^{\alpha t}\cos\beta t+ie^{\alpha t}\sin\beta t\\ y_2=e^{\alpha t}\cos\beta t-ie^{\alpha t}\sin\beta t\end{array}\right\}\Rightarrow\
> \psi_1=\frac{y_1+y_2}{2}=e^{\alpha t}\cos\beta t,\qquad\psi_2=\frac{y_1-y_2}{2i}=e^{\alpha t}\sin\beta t.
> ```
> ([L13, diap. 17](../Fuentes/Texto/Lec13-es.md#s17))
>
> *Bloque de: [Sistema fundamental real de soluciones](<../Conceptos/Sistema fundamental real de soluciones.md#example>)*

## Esquema de la respuesta (qué decir, por orden)

1. Raíces complejas y soluciones complejas.
2. El enunciado del lema 3.3.4.
3. ① $`\psi_1,\psi_2`$ son soluciones.
4. ② Las matrices $`\Phi`$, $`\Psi`$, $`K`$; $`\det\Psi=\det\Phi\det K\neq0`$.
5. Un ejemplo de par $`\alpha\pm i\beta`$.

## Qué más pueden preguntar

- El análogo para sistemas: la matriz fundamental real ([L15, diap. 33](../Fuentes/Texto/Lec15-es.md#s33), [diap. 34](../Fuentes/Texto/Lec15-es.md#s34)).
- El punto 4 de la justificación del método de Euler ([L13, diap. 16](../Fuentes/Texto/Lec13-es.md#s16)).

## Errores típicos

- La igualdad $`\Psi=\Phi K`$ no se escribe en la pizarra: solo se usa $`\det\Psi=\det\Phi\cdot\det K`$ ([L13, diap. 14](../Fuentes/Texto/Lec13-es.md#s14)).
- $`\det K=-\frac1{4i}-\frac1{4i}=-\frac1{2i}`$ ([L13, diap. 14](../Fuentes/Texto/Lec13-es.md#s14)).

## Preguntas relacionadas

- [Q46 Polinomio característico y sus raíces](<Q46 Polinomio característico y sus raíces.md>) — El polinomio característico y sus raíces.
- [Q49 Justificación del método de Euler](<Q49 Justificación del método de Euler.md>) — Justificación del método de Euler.
- [Q61 Justificación del método de Euler para sistemas lineales](<Q61 Justificación del método de Euler para sistemas lineales.md>) — Justificación del método de Euler para sistemas lineales.

## Tarjetas

#flashcards/ode

- **¿Lema 3.3.4 del paso a un SFS real?** — $`y_1=\bar y_2`$ en un SFS ⇒ $`\frac{y_1+y_2}2`$, $`\frac{y_1-y_2}{2i}`$, $`y_3,\dots,y_n`$ también es un SFS ([L13, diap. 12](../Fuentes/Texto/Lec13-es.md#s12))
- **¿Soluciones reales para un par de raíces $`\alpha\pm i\beta`$?** — $`e^{\alpha t}\cos\beta t`$ y $`e^{\alpha t}\sin\beta t`$ ([L13, diap. 17](../Fuentes/Texto/Lec13-es.md#s17))

## Fuentes

- [L13, diap. 12](../Fuentes/Texto/Lec13-es.md#s12) · [transcripción Lec13, diapositiva 12](../Fuentes/Texto/Lec13-es.md#s12)
- [L13, diap. 13](../Fuentes/Texto/Lec13-es.md#s13) · [transcripción Lec13, diapositiva 13](../Fuentes/Texto/Lec13-es.md#s13)
- [L13, diap. 14](../Fuentes/Texto/Lec13-es.md#s14) · [transcripción Lec13, diapositiva 14](../Fuentes/Texto/Lec13-es.md#s14)
- [L13, diap. 16](../Fuentes/Texto/Lec13-es.md#s16) · [transcripción Lec13, diapositiva 16](../Fuentes/Texto/Lec13-es.md#s16)
- [L13, diap. 17](../Fuentes/Texto/Lec13-es.md#s17) · [transcripción Lec13, diapositiva 17](../Fuentes/Texto/Lec13-es.md#s17)
- [L15, diap. 33](../Fuentes/Texto/Lec15-es.md#s33) · [transcripción Lec15, diapositiva 33](../Fuentes/Texto/Lec15-es.md#s33)
- [L15, diap. 34](../Fuentes/Texto/Lec15-es.md#s34) · [transcripción Lec15, diapositiva 34](../Fuentes/Texto/Lec15-es.md#s34)

Notas: [Sistema fundamental real de soluciones](<../Conceptos/Sistema fundamental real de soluciones.md>)
