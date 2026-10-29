---
id: Q22
type: exam-question
number: 22
original: Векторная запись нормальной системы. Векторные и матричные нормы. Непрерывность, дифференцируемость и интегрируемость вектор-функций.
status: draft
confidence: high
time_to_answer: 8 min
tags:
- exam
- ode/normal-systems
---
# Q22. Forma vectorial de un sistema normal. Normas vectoriales y matriciales. Continuidad, derivabilidad e integrabilidad de funciones vectoriales.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q22 Forma vectorial de un sistema normal, normas, funciones vectoriales.md`](<../../../diffeq/es/Preguntas/Q22 Forma vectorial de un sistema normal, normas, funciones vectoriales.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Para $`x=(x_1,\dots,x_m)^T`$ y $`f=(f_1,\dots,f_m)^T:G\to\mathbb{R}^m`$ el sistema normal se escribe como $`\frac{dx}{dt}=f(t,x)`$ ([L6, diap. 14](../Fuentes/Texto/Lec06-es.md#s14)). Normas: $`\|x\|=\sqrt{\sum x_i^2}`$, $`|x|=\max|x_i|`$, $`\frac1{\sqrt m}\|x\|\le|x|\le\|x\|`$ ([L6, diap. 10](../Fuentes/Texto/Lec06-es.md#s10)); para matrices $`\|\mathbb{A}\|=\max|a_{ij}|`$, y para $`\mathbb{C}=\mathbb{AB}`$ se cumple la estimación $`|c_{ij}|\le n\|\mathbb{A}\|\|\mathbb{B}\|`$ ([L6, diap. 12](../Fuentes/Texto/Lec06-es.md#s12)). Una función vectorial es continua (derivable) si lo son todas sus componentes; la derivada y la integral se toman por componentes ([L6, diap. 13](../Fuentes/Texto/Lec06-es.md#s13)).

## Respuesta detallada

### Definiciones

> **Forma vectorial (diapositiva)**
>
> Sean $`G\subset\mathbb{R}^{m+1}_{t,x_1,\dots,x_m}`$ y $`f_i:G\to\mathbb{R}`$, $`i=1,\dots,m`$. Consideremos el sistema normal
> ```math
> \begin{cases}\dfrac{dx_1}{dt}=f_1(t,x_1,\dots,x_m)\\ \qquad\vdots\\ \dfrac{dx_m}{dt}=f_m(t,x_1,\dots,x_m)\end{cases}
> ```
> y las funciones vectoriales $`x(t)=\begin{pmatrix}x_1(t)\\ \vdots\\ x_m(t)\end{pmatrix}\in\mathbb{R}^m`$ y $`f=\begin{pmatrix}f_1\\ \vdots\\ f_m\end{pmatrix}:G\to\mathbb{R}^m`$. Entonces
> ```math
> \boxed{\frac{dx}{dt}=f(t,x)}
> ```
> es la forma vectorial del sistema normal. ([L6, diap. 14](../Fuentes/Texto/Lec06-es.md#s14))
>
> *Bloque de: [Forma vectorial de un sistema normal](<../Conceptos/Forma vectorial de un sistema normal.md#def>)*

> **Normas de un vector (diapositiva)**
>
> $`x=\begin{pmatrix}x_1\\ \vdots\\ x_m\end{pmatrix}\in\mathbb{R}^m`$;
> ```math
> \|x\|=\sqrt{x_1^2+x_2^2+\dots+x_m^2}\ \text{— norma euclídea del vector;}\qquad |x|=\max_{1\leqslant i\leqslant m}|x_i|.
> ```
> ([L6, diap. 10](../Fuentes/Texto/Lec06-es.md#s10))
>
> *Bloque de: [Normas vectoriales](<../Conceptos/Normas vectoriales.md#def>)*

> **Norma matricial (diapositiva)**
>
> ```math
> \mathbb{A}=\begin{pmatrix}a_{11}&\dots&a_{1n}\\ \vdots&&\vdots\\ a_{m1}&\dots&a_{mn}\end{pmatrix}_{m\times n},\quad
> \mathbb{B}=\begin{pmatrix}b_{11}&\dots&b_{1k}\\ \vdots&&\vdots\\ b_{n1}&\dots&b_{nk}\end{pmatrix}_{n\times k},\quad
> \mathbb{C}=\mathbb{A}\cdot\mathbb{B}=\begin{pmatrix}c_{11}&\dots&c_{1k}\\ \vdots&&\vdots\\ c_{m1}&\dots&c_{mk}\end{pmatrix}_{m\times k}
> ```
> (los tamaños están añadidos a mano);
> ```math
> \|\mathbb{A}\|=\max_{i,j}|a_{ij}|,\qquad c_{ij}=\sum_{p=1}^{n}a_{ip}\cdot b_{pj}.
> ```
> ([L6, diap. 12](../Fuentes/Texto/Lec06-es.md#s12))
>
> *Bloque de: [Norma matricial](<../Conceptos/Norma matricial.md#def>)*

> **Definición 2.2.1**
>
> Sea $`x_i:\mathbb{R}\to\mathbb{R}`$,
> ```math
> x(t)=\begin{pmatrix}x_1(t)\\ \vdots\\ x_m(t)\end{pmatrix},\qquad
> \frac{dx}{dt}=\begin{pmatrix}\dfrac{dx_1}{dt}\\ \vdots\\ \dfrac{dx_m}{dt}\end{pmatrix},\qquad
> \int_a^bx(t)dt=\begin{pmatrix}\int_a^bx_1(t)dt\\ \vdots\\ \int_a^bx_m(t)dt\end{pmatrix}.
> ```
> $`x(t)`$ es continua si para $`\forall i=1,\dots,m`$ las funciones $`x_i(t)`$ son continuas. $`x(t)`$ es derivable si para $`\forall i=1,\dots,m`$ las funciones $`x_i(t)`$ son derivables. ([L6, diap. 13](../Fuentes/Texto/Lec06-es.md#s13))
>
> *Bloque de: [Continuidad, derivabilidad e integrabilidad de funciones vectoriales](<../Conceptos/Continuidad, derivabilidad e integrabilidad de funciones vectoriales.md#def>)*

> **Definición 2.2.2 (en notación vectorial)**
>
> Se llama solución del sistema normal $`\dfrac{dx}{dt}=f(t,x)`$ a una función vectorial $`x:(a,b)\to\mathbb{R}^m`$ tal que
> 1. $`x(t)`$ es derivable en $`(a,b)`$,
> 2. $`(t,x(t))\in G`$,
> 3. $`\dfrac{dx}{dt}=f(t,x)`$ $`\forall t\in(a,b)`$.
>
> ([L6, diap. 15](../Fuentes/Texto/Lec06-es.md#s15))
>
> *Bloque de: [Solución de un sistema normal](<../Conceptos/Solución de un sistema normal.md#def2>)*

> **Definición 2.2.3**
>
> Se llama solución del problema de Cauchy con datos iniciales $`(t^0,x^0)`$, $`x^0=\begin{pmatrix}x^0_1\\ \vdots\\ x^0_n\end{pmatrix}`$, a una solución del sistema normal
> ```math
> \frac{dx}{dt}=f(t,x)
> ```
> tal que $`x(t^0)=x^0`$. ([L6, diap. 16](../Fuentes/Texto/Lec06-es.md#s16))
>
> *Bloque de: [Problema de Cauchy para un sistema normal](<../Conceptos/Problema de Cauchy para un sistema normal.md#def>)*

### Teorema

> **Desigualdad entre las normas**
>
> ```math
> \frac{1}{\sqrt m}\|x\|\leqslant|x|\leqslant\|x\|
> ```
> ([L6, diap. 10](../Fuentes/Texto/Lec06-es.md#s10))
>
> *Bloque de: [Normas vectoriales](<../Conceptos/Normas vectoriales.md#thm>)*

> **Estimación de los elementos de un producto (diapositiva)**
>
> ```math
> |c_{ij}|=\Bigl|\sum_{p=1}^{n}a_{ip}\cdot b_{pj}\Bigr|\leqslant\sum_{p=1}^{n}|a_{ip}||b_{pj}|\leqslant\sum_{p=1}^{n}\|\mathbb{A}\|\|\mathbb{B}\|=n\|\mathbb{A}\|\|\mathbb{B}\|
> ```
> ([L6, diap. 12](../Fuentes/Texto/Lec06-es.md#s12))
>
> *Bloque de: [Norma matricial](<../Conceptos/Norma matricial.md#thm>)*

### Demostración

<details>
<summary><b>Demostración (pizarra; en la pizarra la dimensión se denota $`n`$)</b></summary>

```math
|x|^2=\max_{1\le i\le n}|x_i|^2\le x_1^2+x_2^2+\dots+x_n^2\ \Rightarrow\ |x|\le\|x\|.
```
Por otro lado,
```math
\underbrace{x_1^2+x_2^2+\dots+x_n^2}_{\|x\|^2}\le n\cdot\underbrace{\max_{1\le i\le n}|x_i|^2}_{|x|^2}\ \Rightarrow\ \|x\|\le\sqrt n\,|x|.
```
Así, $`|x|\le\|x\|`$ y $`\|x\|\le\sqrt n\,|x|`$ $`\Rightarrow`$ $`\dfrac{1}{\sqrt n}\|x\|\le|x|\le\|x\|`$. ∎ ([L6, diap. 11](../Fuentes/Texto/Lec06-es.md#s11))

*Bloque de: [Normas vectoriales](<../Conceptos/Normas vectoriales.md#proof>)*

</details>

## Esquema de la respuesta (qué decir, por orden)

1. Los vectores $`x`$, $`f`$ y la forma $`x'=f(t,x)`$.
2. Dos normas de un vector y la desigualdad entre ellas (con demostración).
3. La norma de una matriz y la estimación de los elementos de un producto.
4. Continuidad, derivada e integral por componentes.
5. Solución y problema de Cauchy en forma vectorial.

## Qué más pueden preguntar

- Dónde se usan las normas: la condición de Lipschitz $`|f(t,x^1)-f(t,x^2)|\le L|x^1-x^2|`$ ([L7, diap. 4](../Fuentes/Texto/Lec07-es.md#s4)).
- La norma de la matriz jacobiana en el teorema 2.3.1 ([L7, diap. 8](../Fuentes/Texto/Lec07-es.md#s8)).

## Errores típicos

- No confundir los miembros de la desigualdad: $`|x|`$ no es mayor que la norma euclídea, $`\|x\|\le\sqrt m|x|`$ ([L6, diap. 11](../Fuentes/Texto/Lec06-es.md#s11)).
- El factor $`n`$ de la estimación $`|c_{ij}|`$ es el número de sumandos, el tamaño común de $`\mathbb{A}_{m\times n}`$ y $`\mathbb{B}_{n\times k}`$ ([L6, diap. 12](../Fuentes/Texto/Lec06-es.md#s12)).

## Preguntas relacionadas

- [Q20 Sistemas normales y su relación con las EDO de orden m](<Q20 Sistemas normales y su relación con las EDO de orden m.md>) — Sistemas normales. Definiciones básicas. Relación entre una EDO de orden m y un sistema normal.
- [Q23 Condición de Lipschitz y condición de Lipschitz local](<Q23 Condición de Lipschitz y condición de Lipschitz local.md>) — La condición de Lipschitz. La condición de Lipschitz local.

## Tarjetas

#flashcards/ode

- **¿Desigualdad entre las normas de un vector?** — $`\frac1{\sqrt m}\|x\|\le|x|\le\|x\|`$, donde $`|x|=\max|x_i|`$ ([L6, diap. 10](../Fuentes/Texto/Lec06-es.md#s10))
- **¿Norma de una matriz y estimación de los elementos de un producto?** — $`\|\mathbb{A}\|=\max|a_{ij}|`$; $`|c_{ij}|\le n\|\mathbb{A}\|\|\mathbb{B}\|`$ ([L6, diap. 12](../Fuentes/Texto/Lec06-es.md#s12))

## Fuentes

- [L6, diap. 10](../Fuentes/Texto/Lec06-es.md#s10) · [transcripción Lec06, diapositiva 10](../Fuentes/Texto/Lec06-es.md#s10)
- [L6, diap. 11](../Fuentes/Texto/Lec06-es.md#s11) · [transcripción Lec06, diapositiva 11](../Fuentes/Texto/Lec06-es.md#s11)
- [L6, diap. 12](../Fuentes/Texto/Lec06-es.md#s12) · [transcripción Lec06, diapositiva 12](../Fuentes/Texto/Lec06-es.md#s12)
- [L6, diap. 13](../Fuentes/Texto/Lec06-es.md#s13) · [transcripción Lec06, diapositiva 13](../Fuentes/Texto/Lec06-es.md#s13)
- [L6, diap. 14](../Fuentes/Texto/Lec06-es.md#s14) · [transcripción Lec06, diapositiva 14](../Fuentes/Texto/Lec06-es.md#s14)
- [L6, diap. 15](../Fuentes/Texto/Lec06-es.md#s15) · [transcripción Lec06, diapositiva 15](../Fuentes/Texto/Lec06-es.md#s15)
- [L6, diap. 16](../Fuentes/Texto/Lec06-es.md#s16) · [transcripción Lec06, diapositiva 16](../Fuentes/Texto/Lec06-es.md#s16)
- [L7, diap. 4](../Fuentes/Texto/Lec07-es.md#s4) · [transcripción Lec07, diapositiva 4](../Fuentes/Texto/Lec07-es.md#s4)
- [L7, diap. 8](../Fuentes/Texto/Lec07-es.md#s8) · [transcripción Lec07, diapositiva 8](../Fuentes/Texto/Lec07-es.md#s8)

Notas: [Forma vectorial de un sistema normal](<../Conceptos/Forma vectorial de un sistema normal.md>), [Normas vectoriales](<../Conceptos/Normas vectoriales.md>), [Norma matricial](<../Conceptos/Norma matricial.md>), [Continuidad, derivabilidad e integrabilidad de funciones vectoriales](<../Conceptos/Continuidad, derivabilidad e integrabilidad de funciones vectoriales.md>), [Solución de un sistema normal](<../Conceptos/Solución de un sistema normal.md>), [Problema de Cauchy para un sistema normal](<../Conceptos/Problema de Cauchy para un sistema normal.md>)
