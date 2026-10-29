---
id: Q46
type: exam-question
number: 46
original: Характеристический многочлен и его корни.
status: draft
confidence: medium
time_to_answer: 6 min
tags:
- exam
- ode/constant-coefficients
---
# Q46. El polinomio característico y sus raíces.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q46 Polinomio característico y sus raíces.md`](<../../../diffeq/es/Preguntas/Q46 Polinomio característico y sus raíces.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Para $`L(x)=x^{(n)}+a_1x^{(n-1)}+\dots+a_nx`$ (coeficientes constantes) $`L(e^{\lambda t})=e^{\lambda t}p_n(\lambda)`$, donde $`p_n(\lambda)=\lambda^n+a_1\lambda^{n-1}+\dots+a_n`$ es el polinomio característico; lema 3.3.1: $`e^{\lambda t}`$ es solución $`\Leftrightarrow`$ $`p_n(\lambda)=0`$; lema 3.3.2: a una raíz $`\lambda_0`$ de multiplicidad $`m>1`$ le corresponden las soluciones $`e^{\lambda_0t},te^{\lambda_0t},\dots,t^{m-1}e^{\lambda_0t}`$ ([L13, diap. 8](../Fuentes/Texto/Lec13-es.md#s8)). Las raíces pueden ser simples o múltiples, reales o complejas: cuatro casos ([L13, diap. 15](../Fuentes/Texto/Lec13-es.md#s15)).

## Respuesta detallada

### Definiciones

> **La ecuación del §3 «Método de Euler»**
>
> ```math
> L(x):=x^{(n)}+a_1x^{(n-1)}+\dots+a_nx,\qquad L(x)=x^{(n)}+a_1x^{(n-1)}+\dots+a_nx=0.
> ```
> ([L13, diap. 8](../Fuentes/Texto/Lec13-es.md#s8), [diap. 15](../Fuentes/Texto/Lec13-es.md#s15))
>
> *Bloque de: [Ecuación lineal homogénea con coeficientes constantes](<../Conceptos/Ecuación lineal homogénea con coeficientes constantes.md#def>)*

> **Definición 3.3.1**
>
> $`p_n(\lambda)=\lambda^n+a_1\lambda^{n-1}+\dots+a_n`$ se llama **polinomio característico**. ([L13, diap. 8](../Fuentes/Texto/Lec13-es.md#s8))
>
> *Bloque de: [Polinomio característico](<../Conceptos/Polinomio característico.md#def>)*

### Teorema

> **Lema 3.3.1**
>
> ```math
> x(t)=e^{\lambda t}\ \text{es solución de la EDLH-}n\quad\Leftrightarrow\quad p_n(\lambda)=0.
> ```
> ([L13, diap. 8](../Fuentes/Texto/Lec13-es.md#s8))
>
> *Bloque de: [Polinomio característico](<../Conceptos/Polinomio característico.md#thm>)*

> **Lema 3.3.2**
>
> $`\lambda_0`$ es raíz de $`p_n(\lambda)`$ de multiplicidad $`m>1`$ $`\quad\Rightarrow\quad`$ $`e^{\lambda t},te^{\lambda t},\dots,t^{m-1}e^{\lambda t}`$ son soluciones de la EDLH-$`n`$ ⟦A-L13P08⟧. ([L13, diap. 8](../Fuentes/Texto/Lec13-es.md#s8))
>
> *Bloque de: [Lema de la raíz múltiple del polinomio característico](<../Conceptos/Lema de la raíz múltiple del polinomio característico.md#thm>)*

### Demostración

<details>
<summary><b>Demostración (pizarras)</b></summary>

```math
\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k}=t^ke^{\lambda t};\qquad
L(t^ke^{\lambda t})=L\Bigl(\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k}\Bigr)=
\frac{d^n}{dt^n}\Bigl(\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k}\Bigr)+a_1\frac{d^{n-1}}{dt^{n-1}}\Bigl(\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k}\Bigr)+\dots+a_n\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k}=
```
```math
=\frac{\partial^k}{\partial\lambda^k}\Bigl(\frac{d^n(e^{\lambda t})}{dt^n}\Bigr)+a_1\frac{\partial^k}{\partial\lambda^k}\Bigl(\frac{d^{n-1}(e^{\lambda t})}{dt^{n-1}}\Bigr)+\dots+a_n\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k}
=\frac{\partial^k}{\partial\lambda^k}\bigl[L(e^{\lambda t})\bigr]=\frac{\partial^k}{\partial\lambda^k}\bigl(e^{\lambda t}\cdot p_n(\lambda)\bigr)
```
(los coeficientes $`a_1,\dots,a_n`$ se introducen bajo el signo $`\partial^k/\partial\lambda^k`$). Recordemos la fórmula de Leibniz para la derivada $`k`$-ésima del producto de dos funciones:
```math
(u\cdot v)^{(k)}=\sum_{i=0}^{k}C_k^iu^{(i)}v^{(k-i)}=\sum_{i=0}^{k}\frac{k!}{i!(k-i)!}u^{(i)}v^{(k-i)}.
```
([L13, diap. 9](../Fuentes/Texto/Lec13-es.md#s9))

Ejemplo: $`k=1`$: $`(u\cdot v)'=\sum_{i=0}^{1}C_1^iu^{(i)}v^{(1-i)}=C_1^0u\cdot v'+C_1^1u'\cdot v=uv'+u'v`$.
```math
L(t^ke^{\lambda t})=\sum_{i=0}^{k}C_k^i\,(p_n(\lambda))^{(i)}\cdot\frac{\partial^{(k-i)}}{\partial\lambda^{(k-i)}}(e^{\lambda t}),\qquad p_n(\lambda)=\lambda^n+a_1\lambda^{n-1}+\dots+a_n.
```
Por hipótesis $`\lambda_0`$ es raíz de $`p_n(\lambda)`$ de multiplicidad $`m>1`$ $`\Rightarrow`$ si $`k\le m-1`$ y $`\lambda=\lambda_0`$: $`p_n(\lambda_0)=p_n'(\lambda_0)=\dots=p_n^{(m-1)}(\lambda_0)=0`$ $`\Rightarrow`$ para $`k\le m-1`$ $`L(t^ke^{\lambda t})=0`$. ∎ ([L13, diap. 10](../Fuentes/Texto/Lec13-es.md#s10))

*Bloque de: [Lema de la raíz múltiple del polinomio característico](<../Conceptos/Lema de la raíz múltiple del polinomio característico.md#proof>)*

</details>

### Ejemplo

> [!TIP]
> **Raíces de $`p_n(\lambda)`$: cuatro casos (pizarra)**
>
> 1. Todas las raíces $`\in\mathbb{R}`$, $`\lambda_i\neq\lambda_j`$ si $`i\neq j`$, y son simples.
> 2. Todas las raíces $`\in\mathbb{R}`$, pero entre ellas hay múltiples.
> 3. Hay raíces $`\in\mathbb{C}`$: $`\lambda_1=\alpha+i\beta`$, $`\lambda_2=\alpha-i\beta`$, pero no son múltiples.
> 4. Hay raíces $`\in\mathbb{C}`$ y entre ellas hay múltiples.
>
> ([L13, diap. 15](../Fuentes/Texto/Lec13-es.md#s15))
>
> *Bloque de: [Polinomio característico](<../Conceptos/Polinomio característico.md#cases>)*

> [!IMPORTANT]
> **Demostración del lema 3.3.1**
>
> Sobre el lema solo se escribe la identidad $`L(e^{\lambda t})=e^{\lambda t}p_n(\lambda)`$ ([L13, diap. 8](../Fuentes/Texto/Lec13-es.md#s8)).

## Esquema de la respuesta (qué decir, por orden)

1. Una ecuación con coeficientes constantes, $`L(e^{\lambda t})`$.
2. La definición 3.3.1 y el lema 3.3.1.
3. Lema 3.3.2: derivación respecto a $`\lambda`$, la fórmula de Leibniz.
4. Una raíz múltiple: $`p_n=p_n'=\dots=p_n^{(m-1)}=0`$ en $`\lambda_0`$.
5. Los cuatro casos de raíces.

## Qué más pueden preguntar

- Raíces complejas: los enunciados de los lemas 3.3.1–3.3.3 siguen siendo válidos ([L13, diap. 12](../Fuentes/Texto/Lec13-es.md#s12)).
- El método de Euler según las raíces — Q49 ([L13, diap. 16](../Fuentes/Texto/Lec13-es.md#s16)).

## Errores típicos

- En el lema 3.3.2 las funciones deberían llevar $`\lambda_0`$ ⟦A-L13P08⟧ ([L13, diap. 8](../Fuentes/Texto/Lec13-es.md#s8)).
- Que los coeficientes son constantes solo se indica en el objetivo de la lección ⟦A-L13P08⟧ ([L13, diap. 3](../Fuentes/Texto/Lec13-es.md#s3)).

## Preguntas relacionadas

- [Q47 Cuasimonomios y su independencia lineal](<Q47 Cuasimonomios y su independencia lineal.md>) — Cuasimonomios y su independencia lineal.
- [Q48 Sistema fundamental real](<Q48 Sistema fundamental real.md>) — Paso a un SFS real.
- [Q49 Justificación del método de Euler](<Q49 Justificación del método de Euler.md>) — Justificación del método de Euler.

## Tarjetas

#flashcards/ode

- **¿Polinomio característico de una EDLH-$`n`$ con coeficientes constantes?** — $`p_n(\lambda)=\lambda^n+a_1\lambda^{n-1}+\dots+a_n`$; $`L(e^{\lambda t})=e^{\lambda t}p_n(\lambda)`$ ([L13, diap. 8](../Fuentes/Texto/Lec13-es.md#s8))
- **¿Qué soluciones da una raíz $`\lambda_0`$ de multiplicidad $`m`$?** — $`e^{\lambda_0t},te^{\lambda_0t},\dots,t^{m-1}e^{\lambda_0t}`$ (lema 3.3.2) ([L13, diap. 8](../Fuentes/Texto/Lec13-es.md#s8))

## Fuentes

- [L13, diap. 3](../Fuentes/Texto/Lec13-es.md#s3) · [transcripción Lec13, diapositiva 3](../Fuentes/Texto/Lec13-es.md#s3)
- [L13, diap. 8](../Fuentes/Texto/Lec13-es.md#s8) · [transcripción Lec13, diapositiva 8](../Fuentes/Texto/Lec13-es.md#s8)
- [L13, diap. 9](../Fuentes/Texto/Lec13-es.md#s9) · [transcripción Lec13, diapositiva 9](../Fuentes/Texto/Lec13-es.md#s9)
- [L13, diap. 10](../Fuentes/Texto/Lec13-es.md#s10) · [transcripción Lec13, diapositiva 10](../Fuentes/Texto/Lec13-es.md#s10)
- [L13, diap. 12](../Fuentes/Texto/Lec13-es.md#s12) · [transcripción Lec13, diapositiva 12](../Fuentes/Texto/Lec13-es.md#s12)
- [L13, diap. 15](../Fuentes/Texto/Lec13-es.md#s15) · [transcripción Lec13, diapositiva 15](../Fuentes/Texto/Lec13-es.md#s15)
- [L13, diap. 16](../Fuentes/Texto/Lec13-es.md#s16) · [transcripción Lec13, diapositiva 16](../Fuentes/Texto/Lec13-es.md#s16)

Notas: [Ecuación lineal homogénea con coeficientes constantes](<../Conceptos/Ecuación lineal homogénea con coeficientes constantes.md>), [Polinomio característico](<../Conceptos/Polinomio característico.md>), [Lema de la raíz múltiple del polinomio característico](<../Conceptos/Lema de la raíz múltiple del polinomio característico.md>)
