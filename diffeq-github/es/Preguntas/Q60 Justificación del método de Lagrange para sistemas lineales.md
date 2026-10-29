---
id: Q60
type: exam-question
number: 60
original: Обоснование метода Лагранжа для линейных систем (метод вариации произвольной постоянной).
status: draft
confidence: high
time_to_answer: 6 min
tags:
- exam
- ode/linear-systems
---
# Q60. Justificación del método de Lagrange para sistemas lineales (método de variación de la constante arbitraria).

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q60 Justificación del método de Lagrange para sistemas lineales.md`](<../../../diffeq/es/Preguntas/Q60 Justificación del método de Lagrange para sistemas lineales.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Buscamos una solución particular del sistema (4.3.1) de la forma $`\varphi=\Phi(t)\alpha(t)`$, donde $`\Phi`$ es una matriz fundamental de (4.3.2), $`\alpha\in C^1`$; la sustitución con $`\frac{d\Phi}{dt}=\mathbb{P}\Phi`$ da $`\Phi\frac{d\alpha}{dt}=Q`$; como $`\det\Phi\neq0`$, $`\frac{d\alpha}{dt}=\Phi^{-1}Q`$ y $`\varphi=\Phi\int\Phi^{-1}Q\,dt`$ ([L15, diap. 26](../Fuentes/Texto/Lec15-es.md#s26)). Para $`n=1`$ se obtiene la fórmula de la ecuación lineal de primer orden ([L15, diap. 27](../Fuentes/Texto/Lec15-es.md#s27), [diap. 28](../Fuentes/Texto/Lec15-es.md#s28)).

## Respuesta detallada

### Teorema

> **Teorema 4.2.6**
>
> $`\Phi`$ es una matriz fundamental $`\quad\Rightarrow\quad\dfrac{d\Phi}{dt}=\mathbb{P}(t)\Phi`$. ([L15, diap. 23](../Fuentes/Texto/Lec15-es.md#s23))
>
> *Bloque de: [Teorema de las propiedades de la matriz fundamental](<../Conceptos/Teorema de las propiedades de la matriz fundamental.md#thm>)*

### Método

> [!TIP]
> **Método de Lagrange (variación de la constante arbitraria) — diapositiva**
>
> Buscaremos una solución particular del sistema (4.3.1) de la forma
> ```math
> \varphi(t)=\Phi(t)\cdot\alpha(t),\qquad\alpha\in C^1([a,b])\ \text{— función vectorial},
> ```
> y $`\Phi(t)`$ es una matriz fundamental del sistema (4.3.2).
> ```math
> \mathbb{P}\varphi+Q=\frac{d\varphi}{dt}=\frac{d\Phi}{dt}\alpha+\Phi\frac{d\alpha}{dt}=\mathbb{P}\Phi\alpha+\Phi\frac{d\alpha}{dt}=\mathbb{P}\varphi+\Phi\frac{d\alpha}{dt},
> ```
> ```math
> \Phi\frac{d\alpha}{dt}=Q\qquad\Bigl(\text{a mano:}\ \Phi^{-1}\Bigl(\Phi\frac{d\alpha}{dt}\Bigr)=\Phi^{-1}Q\Bigr),
> ```
> ```math
> \det\Phi(t)\neq0\ \Rightarrow\ \exists\,\Phi^{-1}(t)\in C([a,b])\ \Rightarrow\ \frac{d\alpha}{dt}=\Phi^{-1}Q,\qquad\alpha=\int\Phi^{-1}Q\,dt\ \Rightarrow\ \boxed{\varphi=\Phi\int\Phi^{-1}Q\,dt}.
> ```
> ([L15, diap. 26](../Fuentes/Texto/Lec15-es.md#s26))
>
> *Bloque de: [Método de Lagrange para sistemas lineales](<../Conceptos/Método de Lagrange para sistemas lineales.md#algo>)*

### Ejemplo

> **Ejemplo (pizarras)**
>
> Consideremos una ED lineal de primer orden ($`n=1`$):
> ```math
> \begin{cases}\dfrac{dx}{dt}=p(t)x+q(t),\quad t\in(a,b),\quad x\in\mathbb{R}\\[2mm] \dfrac{dx}{dt}=p(t)x\end{cases}
> ```
> ```math
> \frac{dx}{dt}=p(t)x\ \Rightarrow\ \frac{dx}{x}=p(t)dt\ \Rightarrow\ \ln|x|=\int p(t)dt\ \Rightarrow\ x=e^{\int p(t)dt}
> ```
> $`\Rightarrow`$ $`\Phi(t)=e^{\int p(t)dt}`$ es la «matriz fundamental» (esta solución no se anula);
> ```math
> \underset{\text{solución particular}}{\varphi(t)}=\Bigl[\Phi\int\Phi^{-1}Q\,dt\Bigr]=\underbrace{e^{\int p(t)dt}}_{\Phi}\Bigl(\int\underbrace{e^{-\int p(t)dt}}_{\Phi^{-1}}\cdot\underbrace{q(t)}_{Q}dt\Bigr).
> ```
> ([L15, diap. 27](../Fuentes/Texto/Lec15-es.md#s27))
> ```math
> \Rightarrow\ x(t)=\bigl[\Phi(t)\cdot c+\varphi(t)\bigr]=e^{\int p(t)dt}\cdot c+e^{\int p(t)dt}\Bigl(\int e^{-\int p(t)dt}\cdot q(t)dt\Bigr)=e^{\int p(t)dt}\Bigl[c+\int e^{-\int p(t)dt}\cdot q(t)dt\Bigr].
> ```
> ([L15, diap. 28](../Fuentes/Texto/Lec15-es.md#s28))
>
> *Bloque de: [Ejemplo — método de Lagrange para un sistema con n = 1](<../Ejemplos/Ejemplo — método de Lagrange para un sistema con n = 1.md#example>)*

> **Ejemplo (pizarras de la lección 16)**
>
> ```math
> \begin{cases}\dot y_1=y_1+2y_2+e^t\\ \dot y_2=2y_1+y_2\end{cases}\qquad\mathbb{P}(t)=\mathbb{A}=\begin{pmatrix}1&2\\ 2&1\end{pmatrix},\quad\mathbb{Q}(t)=\begin{pmatrix}e^t\\ 0\end{pmatrix}
> ```
> ```math
> \det(\mathbb{A}-\lambda E)=0:\ \begin{vmatrix}1-\lambda&2\\ 2&1-\lambda\end{vmatrix}=(1-\lambda)^2-4=0,\ (1-\lambda)^2=4\to1-\lambda=\pm2\ \Rightarrow\ \lambda_1=3,\ \lambda_2=-1.
> ```
> ([L16, diap. 14](../Fuentes/Texto/Lec16-es.md#s14))
>
> $`(\mathbb{A}-\lambda E)\binom{y_1}{y_2}=0`$:
> - $`\boxed{\lambda=3}`$: $`\begin{pmatrix}-2&2\\ 2&-2\end{pmatrix}\binom{y_1}{y_2}=\binom00`$, $`y_1=y_2`$ $`\Rightarrow`$ $`\gamma_1=\binom11`$;
> - $`\boxed{\lambda=-1}`$: $`\begin{pmatrix}2&2\\ 2&2\end{pmatrix}\binom{y_1}{y_2}=\binom00`$, $`y_1=-y_2`$ $`\Rightarrow`$ $`\gamma_2=\binom{-1}{1}`$;
> ```math
> \Phi(t)=\bigl(\gamma_1e^{3t}\ \ \gamma_2e^{-t}\bigr)=\begin{pmatrix}e^{3t}&-e^{-t}\\ e^{3t}&e^{-t}\end{pmatrix},\qquad\Phi^{-1}(t)=\frac12\begin{pmatrix}e^{-3t}&e^{-3t}\\ -e^{t}&e^{t}\end{pmatrix},\qquad\varphi=\Phi\cdot\int\Phi^{-1}\cdot\mathbb{Q}\,dt.
> ```
> ([L16, diap. 15](../Fuentes/Texto/Lec16-es.md#s15))
> ```math
> \Phi^{-1}\cdot\mathbb{Q}=\frac12\begin{pmatrix}e^{-2t}\\ -e^{2t}\end{pmatrix},\qquad\int\Phi^{-1}\mathbb{Q}\,dt=\frac12\begin{pmatrix}\int e^{-2t}dt\\ -\int e^{2t}dt\end{pmatrix}=-\frac14\begin{pmatrix}e^{-2t}\\ e^{2t}\end{pmatrix},
> ```
> ```math
> \varphi(t)=\Bigl(-\frac14\Bigr)\begin{pmatrix}e^{3t}&-e^{-t}\\ e^{3t}&e^{-t}\end{pmatrix}\begin{pmatrix}e^{-2t}\\ e^{2t}\end{pmatrix}=\Bigl(-\frac14\Bigr)\begin{pmatrix}e^t-e^t\\ e^t+e^t\end{pmatrix}=-\frac12\begin{pmatrix}0\\ e^t\end{pmatrix},
> ```
> ```math
> y(t)=\Phi\cdot C+\varphi(t)=c_1\begin{pmatrix}e^{3t}\\ e^{3t}\end{pmatrix}+c_2\begin{pmatrix}-e^{-t}\\ e^{-t}\end{pmatrix}-\frac12\begin{pmatrix}0\\ e^t\end{pmatrix}.
> ```
> ([L16, diap. 16](../Fuentes/Texto/Lec16-es.md#s16))
>
> *Bloque de: [Ejemplo — sistema con matriz ((1, 2), (2, 1)) y término independiente (eᵗ, 0)](<../Ejemplos/Ejemplo — sistema con matriz ((1, 2), (2, 1)) y término independiente (eᵗ, 0).md#example>)*

## Esquema de la respuesta (qué decir, por orden)

1. La forma de la solución particular $`\varphi=\Phi\alpha`$.
2. Sustitución y teorema 4.2.6: $`\Phi\alpha'=Q`$.
3. Invertibilidad de $`\Phi`$ ⇒ $`\alpha'=\Phi^{-1}Q`$.
4. La fórmula $`\varphi=\Phi\int\Phi^{-1}Q\,dt`$ y la solución general $`\Phi c+\varphi`$.
5. Ejemplo $`n=1`$.

## Qué más pueden preguntar

- Un ejemplo con $`\mathbb{A}=\begin{pmatrix}1&2\\ 2&1\end{pmatrix}`$, $`Q=(e^t,0)^T`$ ([L16, diap. 14](../Fuentes/Texto/Lec16-es.md#s14), [diap. 16](../Fuentes/Texto/Lec16-es.md#s16)).
- El método de Lagrange para una EDLNH-$`n`$ — Q51 ([L14, diap. 7](../Fuentes/Texto/Lec14-es.md#s7)).

## Errores típicos

- La solución general se obtiene como $`\Phi c+\varphi`$ (teorema 4.3.1), como en el ejemplo $`n=1`$ ([L15, diap. 28](../Fuentes/Texto/Lec15-es.md#s28)).
- La invertibilidad de $`\Phi(t)`$ procede de $`\det\Phi(t)\neq0`$ ([L15, diap. 26](../Fuentes/Texto/Lec15-es.md#s26)).

## Preguntas relacionadas

- [Q59 Solución general de un sistema lineal no homogéneo](<Q59 Solución general de un sistema lineal no homogéneo.md>) — Solución general de un sistema lineal no homogéneo.
- [Q51 Justificación del método de Lagrange](<Q51 Justificación del método de Lagrange.md>) — Justificación del método de Lagrange (método de variación de las constantes arbitrarias).
- [Q12 Ecuación lineal de primer orden](<Q12 Ecuación lineal de primer orden.md>) — Ecuación lineal de primer orden.
- [Q58 Teorema de las propiedades de la matriz fundamental](<Q58 Teorema de las propiedades de la matriz fundamental.md>) — Teorema de las propiedades de la matriz fundamental.

## Tarjetas

#flashcards/ode

- **¿Fórmula de la solución particular en el método de Lagrange para sistemas?** — $`\varphi=\Phi\int\Phi^{-1}Q\,dt`$ ([L15, diap. 26](../Fuentes/Texto/Lec15-es.md#s26))

## Fuentes

- [L14, diap. 7](../Fuentes/Texto/Lec14-es.md#s7) · [transcripción Lec14, diapositiva 7](../Fuentes/Texto/Lec14-es.md#s7)
- [L15, diap. 23](../Fuentes/Texto/Lec15-es.md#s23) · [transcripción Lec15, diapositiva 23](../Fuentes/Texto/Lec15-es.md#s23)
- [L15, diap. 26](../Fuentes/Texto/Lec15-es.md#s26) · [transcripción Lec15, diapositiva 26](../Fuentes/Texto/Lec15-es.md#s26)
- [L15, diap. 27](../Fuentes/Texto/Lec15-es.md#s27) · [transcripción Lec15, diapositiva 27](../Fuentes/Texto/Lec15-es.md#s27)
- [L15, diap. 28](../Fuentes/Texto/Lec15-es.md#s28) · [transcripción Lec15, diapositiva 28](../Fuentes/Texto/Lec15-es.md#s28)
- [L16, diap. 14](../Fuentes/Texto/Lec16-es.md#s14) · [transcripción Lec16, diapositiva 14](../Fuentes/Texto/Lec16-es.md#s14)
- [L16, diap. 15](../Fuentes/Texto/Lec16-es.md#s15) · [transcripción Lec16, diapositiva 15](../Fuentes/Texto/Lec16-es.md#s15)
- [L16, diap. 16](../Fuentes/Texto/Lec16-es.md#s16) · [transcripción Lec16, diapositiva 16](../Fuentes/Texto/Lec16-es.md#s16)

Notas: [Teorema de las propiedades de la matriz fundamental](<../Conceptos/Teorema de las propiedades de la matriz fundamental.md>), [Método de Lagrange para sistemas lineales](<../Conceptos/Método de Lagrange para sistemas lineales.md>), [Ejemplo — método de Lagrange para un sistema con n = 1](<../Ejemplos/Ejemplo — método de Lagrange para un sistema con n = 1.md>), [Ejemplo — sistema con matriz ((1, 2), (2, 1)) y término independiente (eᵗ, 0)](<../Ejemplos/Ejemplo — sistema con matriz ((1, 2), (2, 1)) y término independiente (eᵗ, 0).md>)
