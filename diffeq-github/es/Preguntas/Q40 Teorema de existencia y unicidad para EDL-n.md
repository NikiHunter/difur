---
id: Q40
type: exam-question
number: 40
original: Теорема существования и единственности для ЛДУ-n.
status: draft
confidence: medium
time_to_answer: 7 min
tags:
- exam
- ode/linear-n
---
# Q40. Teorema de existencia y unicidad para una EDL-n.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q40 Teorema de existencia y unicidad para EDL-n.md`](<../../../diffeq/es/Preguntas/Q40 Teorema de existencia y unicidad para EDL-n.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Teorema 3.1.1: para cualesquiera datos iniciales $`(t_0,x_0,\dots,x_0^{(n-1)})\in(a,b)\times\mathbb{R}^n`$ el problema de Cauchy tiene solución en $`(a,b)`$, y dos soluciones con los mismos datos iniciales coinciden ([L11b, diap. 8](../Fuentes/Texto/Lec11b-es.md#s8)). Demostración: con el cambio $`y=(x,x',\dots,x^{(n-1)})^T`$ la ecuación equivale al sistema $`y'=\mathbb{P}(t)y+\mathbb{Q}(t)`$ ([L11b, diap. 9](../Fuentes/Texto/Lec11b-es.md#s9), [diap. 10](../Fuentes/Texto/Lec11b-es.md#s10)); $`f=\mathbb{P}y+\mathbb{Q}`$ es continua y $`\frac{\partial f}{\partial y}=\mathbb{P}\in C`$, así que se cumplen las condiciones del teorema de Picard y del teorema de unicidad ([L11b, diap. 11](../Fuentes/Texto/Lec11b-es.md#s11)).

## Respuesta detallada

### Definiciones

> **Definición 3.1.3**
>
> Se llama solución del problema de Cauchy para una EDL-$`n`$ con datos iniciales $`(t_0,x_0,x_0',\dots,x_0^{(n-1)})`$ a una solución $`\varphi(t)`$ tal que
> ```math
> \varphi(t_0)=x_0,\quad\varphi'(t_0)=x_0',\quad\dots,\quad\varphi^{(n-1)}(t_0)=x_0^{(n-1)}.
> ```
> ([L11b, diap. 7](../Fuentes/Texto/Lec11b-es.md#s7))
>
> *Bloque de: [Problema de Cauchy para una EDL-n](<../Conceptos/Problema de Cauchy para una EDL-n.md#def>)*

### Teorema

> **Teorema 3.1.1**
>
> 1. $`\forall(t_0,x_0,x_0',\dots,x_0^{(n-1)})\in(a,b)\times\mathbb{R}^n`$ existe una solución del problema de Cauchy definida en $`(a,b)`$;
> 2. Dos soluciones del problema de Cauchy con los mismos datos iniciales coinciden.
>
> ([L11b, diap. 8](../Fuentes/Texto/Lec11b-es.md#s8))
>
> *Bloque de: [Teorema de existencia y unicidad para EDL-n](<../Conceptos/Teorema de existencia y unicidad para EDL-n.md#thm>)*

### Demostración

<details>
<summary><b>Demostración (pizarras)</b></summary>

**①** $`x^{(n)}+p_1(t)x^{(n-1)}+\dots+p_n(t)x=q(t)`$ $`(*)`$;
```math
y=\begin{pmatrix}y_1\\ \vdots\\ y_n\end{pmatrix},\qquad
\begin{cases}\dfrac{dy_1}{dt}=y_2\\ \dfrac{dy_2}{dt}=y_3\\ \quad\vdots\\ \dfrac{dy_{n-1}}{dt}=y_n\\ \dfrac{dy_n}{dt}=-p_n(t)y_1-\dots-p_1(t)y_n+q(t)\end{cases}
```
(en la última ecuación la pizarra tiene $`-p_n(t)y_n`$ ⟦T-L11bP09⟧);
```math
(**)\quad\frac{dy}{dt}=\mathbb{P}(t)y+\mathbb{Q}(t),\qquad
\mathbb{P}(t)=\begin{pmatrix}0&1&0&\dots&0\\ 0&0&1&&\\ \vdots&\vdots&&\ddots&\\ 0&&&&1\\ -p_n&-p_{n-1}&&\dots&-p_1\end{pmatrix},\qquad
\mathbb{Q}(t)=\begin{pmatrix}0\\ \vdots\\ 0\\ q(t)\end{pmatrix}.
```
([L11b, diap. 9](../Fuentes/Texto/Lec11b-es.md#s9))

**②** $`x(t)`$ es solución de la ecuación $`(*)`$ $`\Rightarrow`$ $`y(t)=(x(t),x'(t),\dots,x^{(n-1)}(t))^T`$ es solución del sistema $`(**)`$; $`Y(t)=(y_1(t),\dots,y_n(t))^T`$ es solución del sistema $`(**)`$ $`\Rightarrow`$ $`x(t)=y_1(t)`$, $`x'(t)=y_2(t)`$, …, $`x^{(n-1)}(t)=y_n(t)`$ $`\Downarrow`$ $`x(t)=y_1(t)`$ es solución de la ecuación $`(*)`$. ([L11b, diap. 10](../Fuentes/Texto/Lec11b-es.md#s10))

**③** Comprobemos que el sistema $`(**)`$ cumple las condiciones del teorema de Picard y del teorema de unicidad para sistemas: $`\dfrac{dy}{dt}=\mathbb{P}(t)\cdot y+\mathbb{Q}(t)`$; $`\mathbb{P},\mathbb{Q}\in C((a,b))`$ $`\Rightarrow`$ $`f(t,y)=\mathbb{P}(t)y+\mathbb{Q}(t)`$ $`\Rightarrow`$ $`f(t,y)\in C((a,b)\times\mathbb{R}^n)`$;
$`\dfrac{dy}{dt}=f(t,y)`$, $`f\in C(G)`$ $`\Rightarrow`$ $`\exists`$ una solución del problema de Cauchy; $`\dfrac{\partial f}{\partial y}=\mathbb{P}(t)\in C(G)`$ $`\Rightarrow`$ se cumple la condición del teorema de unicidad para sistemas. ∎ ([L11b, diap. 11](../Fuentes/Texto/Lec11b-es.md#s11))

*Bloque de: [Teorema de existencia y unicidad para EDL-n](<../Conceptos/Teorema de existencia y unicidad para EDL-n.md#proof>)*

</details>

> [!IMPORTANT]
> **Existencia en todo $`(a,b)`$**
>
> La demostración remite al teorema de Picard, que da una solución solo en $`[t_0-h,t_0+h]`$; el paso a todo $`(a,b)`$ no se justifica en las diapositivas ([L11b, diap. 11](../Fuentes/Texto/Lec11b-es.md#s11), [L8, diap. 6](../Fuentes/Texto/Lec08-es.md#s6)).

## Esquema de la respuesta (qué decir, por orden)

1. El enunciado del teorema 3.1.1 (dos puntos).
2. Reducción a un sistema: $`y_k=x^{(k-1)}`$, la matriz $`\mathbb{P}(t)`$, la columna $`\mathbb{Q}(t)`$.
3. Equivalencia de la ecuación y del sistema.
4. Comprobación de las condiciones de Picard y de unicidad: $`f`$ y $`\partial f/\partial y=\mathbb{P}`$ son continuas.
5. Salvedad: la existencia global en $`(a,b)`$ no se demuestra en las diapositivas.

## Qué más pueden preguntar

- Reducción de una ED de orden $`m`$ a un sistema: proposición 2.1.1 ([L6, diap. 8](../Fuentes/Texto/Lec06-es.md#s8)).
- Dónde se usa la unicidad: en la demostración del teorema 3.2.2 ([L12, diap. 12](../Fuentes/Texto/Lec12-es.md#s12)).

## Errores típicos

- En la última ecuación del sistema la pizarra tiene $`-p_n(t)y_n`$; lo correcto es $`-p_1(t)y_n`$ ⟦T-L11bP09⟧ ([L11b, diap. 9](../Fuentes/Texto/Lec11b-es.md#s9)).
- La última fila de la matriz $`\mathbb{P}`$: $`(-p_n,-p_{n-1},\dots,-p_1)`$ ([L11b, diap. 9](../Fuentes/Texto/Lec11b-es.md#s9)).

## Preguntas relacionadas

- [Q39 EDO lineales de orden superior, definiciones básicas](<Q39 EDO lineales de orden superior, definiciones básicas.md>) — ED lineales de orden superior. Definiciones básicas.
- [Q34 Teorema de existencia y unicidad](<Q34 Teorema de existencia y unicidad.md>) — Teorema de existencia y unicidad.
- [Q52 Existencia y unicidad de soluciones de un sistema lineal](<Q52 Existencia y unicidad de soluciones de un sistema lineal.md>) — Existencia y unicidad de soluciones de un sistema lineal de ecuaciones diferenciales.

## Tarjetas

#flashcards/ode

- **¿Cómo se reduce una EDL-$`n`$ a un sistema?** — $`y=(x,x',\dots,x^{(n-1)})^T`$: $`y'=\mathbb{P}(t)y+\mathbb{Q}(t)`$, la última fila de $`\mathbb{P}`$ es $`(-p_n,\dots,-p_1)`$ ([L11b, diap. 9](../Fuentes/Texto/Lec11b-es.md#s9))

## Fuentes

- [L6, diap. 8](../Fuentes/Texto/Lec06-es.md#s8) · [transcripción Lec06, diapositiva 8](../Fuentes/Texto/Lec06-es.md#s8)
- [L8, diap. 6](../Fuentes/Texto/Lec08-es.md#s6) · [transcripción Lec08, diapositiva 6](../Fuentes/Texto/Lec08-es.md#s6)
- [L11b, diap. 7](../Fuentes/Texto/Lec11b-es.md#s7) · [transcripción Lec11b, diapositiva 7](../Fuentes/Texto/Lec11b-es.md#s7)
- [L11b, diap. 8](../Fuentes/Texto/Lec11b-es.md#s8) · [transcripción Lec11b, diapositiva 8](../Fuentes/Texto/Lec11b-es.md#s8)
- [L11b, diap. 9](../Fuentes/Texto/Lec11b-es.md#s9) · [transcripción Lec11b, diapositiva 9](../Fuentes/Texto/Lec11b-es.md#s9)
- [L11b, diap. 10](../Fuentes/Texto/Lec11b-es.md#s10) · [transcripción Lec11b, diapositiva 10](../Fuentes/Texto/Lec11b-es.md#s10)
- [L11b, diap. 11](../Fuentes/Texto/Lec11b-es.md#s11) · [transcripción Lec11b, diapositiva 11](../Fuentes/Texto/Lec11b-es.md#s11)
- [L12, diap. 12](../Fuentes/Texto/Lec12-es.md#s12) · [transcripción Lec12, diapositiva 12](../Fuentes/Texto/Lec12-es.md#s12)

Notas: [Problema de Cauchy para una EDL-n](<../Conceptos/Problema de Cauchy para una EDL-n.md>), [Teorema de existencia y unicidad para EDL-n](<../Conceptos/Teorema de existencia y unicidad para EDL-n.md>)
