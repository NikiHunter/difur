---
id: Q11
type: exam-question
number: 11
original: Интегрирующий множитель. Теорема о существовании интегрирующего множителя.
status: draft
confidence: high
time_to_answer: 10 min
tags:
- exam
- ode/first-order-methods
---
# Q11. Factor integrante. Teorema de existencia de un factor integrante.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q11 Factor integrante.md`](<../../../diffeq/es/Preguntas/Q11 Factor integrante.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> $`\mu(x,y)`$ es un factor integrante si $`\mu\in C^1(G)`$, $`\mu\neq0`$ y $`\mu m\,dx+\mu n\,dy=0`$ es una ecuación exacta ([L3, diap. 15](../Fuentes/Texto/Lec03-es.md#s15)). Teorema 1.3.4: para $`w\in C^1(G)`$ existe un factor de la forma $`\mu(w(x,y))`$ $`\Leftrightarrow`$ $`\frac{m w_y-n w_x}{n_x-m_y}`$ depende solo de $`w`$ ([L3, diap. 16](../Fuentes/Texto/Lec03-es.md#s16)); entonces $`\mu=e^{\int f(w)dw}`$, $`f=\frac{n_x-m_y}{m w_y-n w_x}`$ ⟦M-L03P18⟧; para $`w=x`$ y $`w=y`$ se obtienen $`\mu(x)`$ y $`\mu(y)`$ ([L3, diap. 20](../Fuentes/Texto/Lec03-es.md#s20)).

## Respuesta detallada

### Definiciones

> **Definición 1.3.2**
>
> Una función $`\mu(x,y)`$ se llama **factor integrante** si $`\mu\in C^1(G)`$, $`\mu\neq0`$ y
> ```math
> \mu m\,dx+\mu n\,dy=0
> ```
> es una ecuación exacta. ([L3, diap. 15](../Fuentes/Texto/Lec03-es.md#s15))
>
> *Bloque de: [Factor integrante](<../Conceptos/Factor integrante.md#def>)*

### Teorema

> **Teorema 1.3.4**
>
> Existe un factor integrante $`\mu(w(x,y))`$
> ```math
> \Updownarrow
> ```
> la función
> ```math
> \frac{m\dfrac{\partial w}{\partial y}-n\dfrac{\partial w}{\partial x}}{\dfrac{\partial n}{\partial x}-\dfrac{\partial m}{\partial y}}
> ```
> depende solo de $`w`$. ([L3, diap. 16](../Fuentes/Texto/Lec03-es.md#s16))
>
> *Bloque de: [Teorema de existencia de un factor integrante](<../Conceptos/Teorema de existencia de un factor integrante.md#thm>)*

### Demostración

<details>
<summary><b>Demostración (pizarras)</b></summary>

**(N)** Sea $`\exists\,\mu(w)`$ un factor integrante $`\Rightarrow`$ $`\mu m\,dx+\mu n\,dy=0`$ es una ecuación exacta $`\Rightarrow`$ $`\dfrac{\partial(\mu m)}{\partial y}=\dfrac{\partial(\mu n)}{\partial x}`$ $`\Rightarrow`$
```math
\frac{\partial(\mu m)}{\partial y}=\frac{\partial\mu}{\partial y}m+\mu\frac{\partial m}{\partial y}=\frac{d\mu}{dw}\cdot\frac{\partial w}{\partial y}\cdot m+\mu\frac{\partial m}{\partial y},\qquad
\frac{\partial(\mu n)}{\partial x}=\frac{\partial\mu}{\partial x}n+\mu\frac{\partial n}{\partial x}=\frac{d\mu}{dw}\cdot\frac{\partial w}{\partial x}\cdot n+\mu\frac{\partial n}{\partial x}
```
(aquí $`\mu=\mu(w)`$, $`w=w(x,y)`$, $`\dfrac{\partial}{\partial y}\mu(w)=\dfrac{d\mu}{dw}\cdot\dfrac{\partial w}{\partial y}`$, $`\dfrac{\partial}{\partial x}\mu(w)=\dfrac{d\mu}{dw}\cdot\dfrac{\partial w}{\partial x}`$)
```math
\Rightarrow\ \frac{d\mu}{dw}\Bigl(m\frac{\partial w}{\partial y}-n\frac{\partial w}{\partial x}\Bigr)=\mu\Bigl(\frac{\partial n}{\partial x}-\frac{\partial m}{\partial y}\Bigr).
```
([L3, diap. 17](../Fuentes/Texto/Lec03-es.md#s17))
```math
\Rightarrow\ \underbrace{\frac1\mu\frac{d\mu}{dw}}_{\text{función de }w}=\frac{\dfrac{\partial n}{\partial x}-\dfrac{\partial m}{\partial y}}{m\dfrac{\partial w}{\partial y}-n\dfrac{\partial w}{\partial x}}
\ \Rightarrow\ \frac{\dfrac{\partial n}{\partial x}-\dfrac{\partial m}{\partial y}}{m\dfrac{\partial w}{\partial y}-n\dfrac{\partial w}{\partial x}}\ \text{también es función de}\ w.
```
**(S)** Sea $`\dfrac{m\,\partial w/\partial y-n\,\partial w/\partial x}{\partial n/\partial x-\partial m/\partial y}`$ una función que depende solo de $`w`$ $`\Rightarrow`$ en la pizarra: $`\dfrac{m\,\partial w/\partial y-n\,\partial w/\partial x}{\partial n/\partial x-\partial m/\partial y}=:f(w)`$ ⟦M-L03P18⟧. Afirmamos que $`\mu(w)=e^{\int f(w)dw}`$.

Comprobemos que $`\mu(w)`$ es un factor integrante: $`\mu(w)\neq0`$ (pues definimos $`\mu(w)=e^{\int f(w)dw}`$) ✓. ([L3, diap. 18](../Fuentes/Texto/Lec03-es.md#s18))

$`\mu(w)\in C^1(G)`$, pues $`m,n\in C^1(G)`$, $`w\in C^1(G)`$ $`\Rightarrow`$ $`f(w)\in C(G)`$ $`\Rightarrow`$ $`\mu(w)\in C^1(G)`$ ✓.

Solo queda comprobar que $`\dfrac{\partial(\mu m)}{\partial y}=\dfrac{\partial(\mu n)}{\partial x}`$ $`\iff`$ $`\dfrac{\partial\mu}{\partial y}m+\mu\dfrac{\partial m}{\partial y}=\dfrac{\partial\mu}{\partial x}n+\mu\dfrac{\partial n}{\partial x}`$;
```math
\frac{\partial\mu}{\partial y}=\frac{d\mu}{dw}\cdot\frac{\partial w}{\partial y}=\mu(w)f(w)\cdot\frac{\partial w}{\partial y},\qquad
\frac{d\mu}{dw}=\frac{d\bigl(e^{\int f(w)dw}\bigr)}{dw}=e^{\int f(w)dw}\cdot f(w)=\mu(w)\cdot f(w)
```
```math
\Rightarrow\ \mu(w)f(w)\frac{\partial w}{\partial y}m+\mu(w)\frac{\partial m}{\partial y}=\mu(w)f(w)\frac{\partial w}{\partial x}n+\mu(w)\frac{\partial n}{\partial x}
```
(el factor $`\mu(w)`$ está tachado en la pizarra)
```math
f(w)\Bigl[m\frac{\partial w}{\partial y}-n\frac{\partial w}{\partial x}\Bigr]=\frac{\partial n}{\partial x}-\frac{\partial m}{\partial y}
\ \Rightarrow\ f(w)=\frac{\dfrac{\partial n}{\partial x}-\dfrac{\partial m}{\partial y}}{m\dfrac{\partial w}{\partial y}-n\dfrac{\partial w}{\partial x}}\ ✓ \ ∎
```
([L3, diap. 19](../Fuentes/Texto/Lec03-es.md#s19))

*Bloque de: [Teorema de existencia de un factor integrante](<../Conceptos/Teorema de existencia de un factor integrante.md#proof>)*

</details>

### Método

> [!TIP]
> **Algoritmo: en casos particulares el teorema 1.3.4 tiene una forma práctica (pizarra)**
>
> 1. $`w=x`$:
> ```math
> \frac{\dfrac{\partial n}{\partial x}-\dfrac{\partial m}{\partial y}}{m\dfrac{\partial w}{\partial y}-n\dfrac{\partial w}{\partial x}}=\frac{\dfrac{\partial n}{\partial x}-\dfrac{\partial m}{\partial y}}{-n}=f(x)\ \Rightarrow\ \mu=\mu(x)=e^{\int f(x)dx}.
> ```
> 2. $`w=y`$:
> ```math
> \frac{\dfrac{\partial n}{\partial x}-\dfrac{\partial m}{\partial y}}{m\dfrac{\partial w}{\partial y}-n\dfrac{\partial w}{\partial x}}=\frac{\dfrac{\partial n}{\partial x}-\dfrac{\partial m}{\partial y}}{m}=f(y)\ \Rightarrow\ \mu=\mu(y)=e^{\int f(y)dy}.
> ```
> ([L3, diap. 20](../Fuentes/Texto/Lec03-es.md#s20))
>
> *Bloque de: [Método del factor integrante](<../Conceptos/Método del factor integrante.md#algo>)*

## Esquema de la respuesta (qué decir, por orden)

1. Definición 1.3.2.
2. Teorema 1.3.4 (⇔).
3. (N): la condición $`\partial(\mu m)/\partial y=\partial(\mu n)/\partial x`$ y la regla de la cadena ⇒ $`\frac1\mu\frac{d\mu}{dw}`$ es función de $`w`$.
4. (S): $`\mu=e^{\int f dw}`$, comprobación de las tres propiedades.
5. Casos particulares $`\mu(x)`$, $`\mu(y)`$.

## Qué más pueden preguntar

- Por qué $`\mu(w)\in C^1(G)`$ y $`\mu\neq0`$ ([L3, diap. 19](../Fuentes/Texto/Lec03-es.md#s19)).
- Tras multiplicar por $`\mu`$: las fórmulas de las ecuaciones exactas, Q10 ([L3, diap. 14](../Fuentes/Texto/Lec03-es.md#s14)).

## Errores típicos

- En la suficiencia la pizarra define $`f(w)`$ con una fracción «invertida» ⟦M-L03P18⟧: hay que tomar $`f=\frac{n_x-m_y}{m w_y-n w_x}`$ ([L3, diap. 18](../Fuentes/Texto/Lec03-es.md#s18)).
- En el caso $`w=x`$ el denominador es $`-n`$, y en el caso $`w=y`$ es $`m`$ ([L3, diap. 20](../Fuentes/Texto/Lec03-es.md#s20)).

## Preguntas relacionadas

- [Q10 Ecuaciones exactas](<Q10 Ecuaciones exactas.md>) — Ecuaciones exactas.
- [Q07 Integral e integral suave](<Q07 Integral e integral suave.md>) — Los conceptos de integral e integral suave para una ecuación en forma simétrica.

## Tarjetas

#flashcards/ode

- **¿Definición de factor integrante?** — $`\mu\in C^1(G)`$, $`\mu\neq0`$ y $`\mu m\,dx+\mu n\,dy=0`$ es una ecuación exacta ([L3, diap. 15](../Fuentes/Texto/Lec03-es.md#s15))
- **¿Cuándo existe un factor integrante $`\mu(x)`$?** — Cuando $`\frac{n_x-m_y}{-n}=f(x)`$ depende solo de $`x`$; entonces $`\mu=e^{\int f(x)dx}`$ ([L3, diap. 20](../Fuentes/Texto/Lec03-es.md#s20))

## Fuentes

- [L3, diap. 14](../Fuentes/Texto/Lec03-es.md#s14) · [transcripción Lec03, diapositiva 14](../Fuentes/Texto/Lec03-es.md#s14)
- [L3, diap. 15](../Fuentes/Texto/Lec03-es.md#s15) · [transcripción Lec03, diapositiva 15](../Fuentes/Texto/Lec03-es.md#s15)
- [L3, diap. 16](../Fuentes/Texto/Lec03-es.md#s16) · [transcripción Lec03, diapositiva 16](../Fuentes/Texto/Lec03-es.md#s16)
- [L3, diap. 17](../Fuentes/Texto/Lec03-es.md#s17) · [transcripción Lec03, diapositiva 17](../Fuentes/Texto/Lec03-es.md#s17)
- [L3, diap. 18](../Fuentes/Texto/Lec03-es.md#s18) · [transcripción Lec03, diapositiva 18](../Fuentes/Texto/Lec03-es.md#s18)
- [L3, diap. 19](../Fuentes/Texto/Lec03-es.md#s19) · [transcripción Lec03, diapositiva 19](../Fuentes/Texto/Lec03-es.md#s19)
- [L3, diap. 20](../Fuentes/Texto/Lec03-es.md#s20) · [transcripción Lec03, diapositiva 20](../Fuentes/Texto/Lec03-es.md#s20)

Notas: [Factor integrante](<../Conceptos/Factor integrante.md>), [Teorema de existencia de un factor integrante](<../Conceptos/Teorema de existencia de un factor integrante.md>), [Método del factor integrante](<../Conceptos/Método del factor integrante.md>)
