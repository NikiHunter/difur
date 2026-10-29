---
id: Q61
type: exam-question
number: 61
original: Обоснование метода Эйлера для линейных систем.
status: draft
confidence: low
time_to_answer: 8 min
tags:
- exam
- ode/linear-systems
---
# Q61. Justificación del método de Euler para sistemas lineales.

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Preguntas/Q61 Justificación del método de Euler para sistemas lineales.md`](<../../../diffeq/es/Preguntas/Q61 Justificación del método de Euler para sistemas lineales.md>). Edite la fuente, no este archivo.

> **Respuesta en 30 segundos**
>
> Para $`\frac{dx}{dt}=\mathbb{A}x`$ con $`\mathbb{A}`$ constante buscamos soluciones $`x=\gamma e^{\lambda t}`$: es solución $`\Leftrightarrow`$ $`\mathbb{A}\gamma=\lambda\gamma`$, es decir, $`\lambda`$ es raíz de $`\det(\mathbb{A}-\lambda\mathbb{E})=0`$ y $`\gamma`$ es un vector propio ([L15, diap. 29](../Fuentes/Texto/Lec15-es.md#s29), [diap. 30](../Fuentes/Texto/Lec15-es.md#s30)). $`\lambda_i`$ reales simples: $`\Phi=(\gamma_1e^{\lambda_1t}\ \dots\ \gamma_ne^{\lambda_nt})`$ ([L15, diap. 31](../Fuentes/Texto/Lec15-es.md#s31)); un par complejo: $`\mathrm{Re}`$ y $`\mathrm{Im}`$ son soluciones $`\gamma e^{\lambda t}`$, $`\Psi=\Phi C`$ con $`\det C=-\frac1{2i}\neq0`$ ([L15, diap. 32](../Fuentes/Texto/Lec15-es.md#s32), [diap. 34](../Fuentes/Texto/Lec15-es.md#s34)); multiplicidad $`k`$: una solución de la forma $`(\gamma_1(t),\dots,\gamma_n(t))^Te^{\lambda t}`$ con polinomios de grado $`\le k-1`$ ([L15, diap. 35](../Fuentes/Texto/Lec15-es.md#s35)).

## Respuesta detallada

### Definiciones

> **El caso del método de Euler (diapositiva «§4. Método de Euler»)**
>
> $`\mathbb{P}(t)=\mathbb{A}=(a_{ij})`$, $`a_{ij}\in\mathbb{R}`$, es una matriz constante de tamaño $`(n\times n)`$; anotación manuscrita: $`\dfrac{dx}{dt}=\mathbb{A}\cdot x`$. ([L15, diap. 29](../Fuentes/Texto/Lec15-es.md#s29))
>
> *Bloque de: [Sistema lineal homogéneo con matriz constante](<../Conceptos/Sistema lineal homogéneo con matriz constante.md#def>)*

### Demostración

<details>
<summary><b>Justificación de la matriz fundamental real (pizarra)</b></summary>

```math
\Psi(t)=(\psi_1\ \psi_2\ \varphi_3\ \dots\ \varphi_n),\quad\Phi(t)=(\varphi\ \bar\varphi\ \varphi_3\ \dots\ \varphi_n),\quad
\Psi(t)=\Phi(t)\underbrace{\begin{pmatrix}\frac12&\frac1{2i}&\\ \frac12&-\frac1{2i}&\mathbb{O}\\ \mathbb{O}&&\begin{matrix}1&&\mathbb{O}\\ &\ddots&\\ \mathbb{O}&&1\end{matrix}\end{pmatrix}}_{C};
```
```math
\psi_1=\frac{\varphi+\bar\varphi}{2},\quad\psi_2=\frac{\varphi-\bar\varphi}{2i},\qquad\det C=\begin{vmatrix}\frac12&\frac1{2i}\\ \frac12&-\frac1{2i}\end{vmatrix}=-\frac1{2i}\neq0.
```
([L15, diap. 34](../Fuentes/Texto/Lec15-es.md#s34))

*Bloque de: [Método de Euler para sistemas lineales](<../Conceptos/Método de Euler para sistemas lineales.md#proof>)*

</details>

### Método

> [!TIP]
> **Soluciones de la forma $`\gamma e^{\lambda t}`$ (diapositivas)**
>
> Consideremos un vector $`\gamma\in\mathbb{R}^n`$ ⟦M-L15P29⟧, un número $`\lambda\in\mathbb{C}`$ y la función $`x(t)=\gamma e^{\lambda t}`$. ¿Para qué valores de $`\gamma`$ y $`\lambda`$ la función $`x(t)`$ es solución del sistema?
> ```math
> \frac{d}{dt}\bigl(\gamma e^{\lambda t}\bigr)=\gamma\frac{d}{dt}e^{\lambda t}=\lambda\gamma e^{\lambda t}=\mathbb{A}\gamma e^{\lambda t};\qquad\gamma e^{\lambda t}\ \text{es solución}\ \Leftrightarrow\ \mathbb{A}\gamma=\lambda\gamma.
> ```
> Nos interesan las soluciones no nulas, es decir, $`\gamma\neq0`$: $`\lambda`$ es un valor propio de la matriz $`\mathbb{A}`$, $`\gamma`$ es un vector propio asociado a $`\lambda`$. ([L15, diap. 29](../Fuentes/Texto/Lec15-es.md#s29))
> ```math
> \mathbb{A}\gamma=\lambda\gamma=\lambda\mathbb{E}\gamma\ \Updownarrow\ (\mathbb{A}-\lambda\mathbb{E})\gamma=0,\ \text{pues}\ \gamma\neq0\ \Updownarrow\ \det(\mathbb{A}-\lambda\mathbb{E})=0.
> ```
> - $`n`$ raíces contadas con multiplicidad.
> - Las raíces pueden ser reales o complejas.
> - Una raíz compleja siempre aparece junto con su conjugada.
>
> ([L15, diap. 30](../Fuentes/Texto/Lec15-es.md#s30))
>
> *Bloque de: [Método de Euler para sistemas lineales](<../Conceptos/Método de Euler para sistemas lineales.md#idea>)*

> [!TIP]
> **Algoritmo: tres casos (diapositivas)**
>
> **1. Todos los valores propios de la matriz $`\mathbb{A}`$ son reales y simples.** $`\lambda_1,\dots,\lambda_n`$ son los valores propios, $`\lambda_i\in\mathbb{R}`$, $`\lambda_i\neq\lambda_j`$, $`i\neq j`$. Hallamos los vectores propios correspondientes $`\gamma_1,\dots,\gamma_n`$. Entonces $`\Phi(t)=(\gamma_1e^{\lambda_1t}\ \dots\ \gamma_ne^{\lambda_nt})`$ es una matriz fundamental. ([L15, diap. 31](../Fuentes/Texto/Lec15-es.md#s31))
>
> **2. La matriz $`\mathbb{A}`$ tiene valores propios complejos simples.** $`\lambda=a+bi`$, $`\gamma`$ es un vector propio asociado a $`\lambda`$; $`\exists\,\bar\lambda=a-bi`$ y $`\bar\gamma`$ es un vector propio asociado a $`\bar\lambda`$: $`\mathbb{A}\gamma=\lambda\gamma\Rightarrow\overline{\mathbb{A}\gamma}=\overline{\lambda\gamma}\Rightarrow\mathbb{A}\bar\gamma=\bar\lambda\bar\gamma`$. Consideremos las soluciones complejas $`\varphi(t)=\gamma e^{\lambda t}`$ y $`\bar\varphi(t)=\bar\gamma e^{\bar\lambda t}`$; introducimos
> ```math
> \psi_1=\frac{\varphi+\bar\varphi}{2}=\mathrm{Re}\,\varphi,\qquad\psi_2=\frac{\varphi-\bar\varphi}{2i}=\mathrm{Im}\,\varphi.
> ```
> ([L15, diap. 32](../Fuentes/Texto/Lec15-es.md#s32)) $`\psi_1`$ y $`\psi_2`$ son soluciones reales; $`\Phi(t)=(\varphi\ \bar\varphi\ \varphi_3\ \dots\ \varphi_n)`$ es una matriz fundamental. Entonces $`\Psi(t)=(\psi_1\ \psi_2\ \varphi_3\ \dots\ \varphi_n)`$ es la matriz fundamental real. Podemos proceder así con todas las soluciones complejas conjugadas. ([L15, diap. 33](../Fuentes/Texto/Lec15-es.md#s33))
>
> **3. La matriz $`\mathbb{A}`$ tiene valores propios de multiplicidad $`k>1`$.** Buscamos una solución de la forma
> ```math
> x(t)=\begin{pmatrix}\gamma_1(t)\\ \vdots\\ \gamma_n(t)\end{pmatrix}e^{\lambda t},\qquad\gamma_m(t)=\sum_{i=0}^{k-1}a_{im}t^i.
> ```
> Sustituimos la solución en el sistema e igualamos los coeficientes de las potencias iguales. Obtenemos un sistema (algebraico) de $`nk`$ ecuaciones con $`nk`$ incógnitas. El rango de la matriz de coeficientes de este sistema algebraico es $`=nk-k`$. Esto significa que $`k`$ incógnitas pueden elegirse arbitrariamente y las demás quedan determinadas de manera única. Anotación manuscrita: $`\lambda_1`$ es un valor propio de multiplicidad 3; $`\gamma_1(t)`$ es un vector propio; $`\gamma_2(t)=t\gamma_1(t)`$; $`\gamma_3(t)=t^2\gamma_1(t)`$ ⟦A-L15P35⟧. ([L15, diap. 35](../Fuentes/Texto/Lec15-es.md#s35))
>
> *Bloque de: [Método de Euler para sistemas lineales](<../Conceptos/Método de Euler para sistemas lineales.md#algo>)*

### Ejemplo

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

> [!IMPORTANT]
> **Casos 1 y 3 sin demostración**
>
> La independencia lineal de $`\gamma_ie^{\lambda_it}`$ (caso 1) y la afirmación sobre el rango $`nk-k`$ (caso 3) no se demuestran en las diapositivas ([L15, diap. 31](../Fuentes/Texto/Lec15-es.md#s31), [diap. 35](../Fuentes/Texto/Lec15-es.md#s35)).

## Esquema de la respuesta (qué decir, por orden)

1. Una matriz constante $`\mathbb{A}`$, soluciones $`\gamma e^{\lambda t}`$.
2. Valores propios: $`\det(\mathbb{A}-\lambda\mathbb{E})=0`$.
3. Caso 1: reales simples.
4. Caso 2: un par complejo, paso a la $`\Psi=\Phi C`$ real.
5. Caso 3: valores propios múltiples, polinomios de grado $`\le k-1`$.
6. Ejemplo $`\lambda=3,-1`$.

## Qué más pueden preguntar

- Ejemplo: $`\lambda=3,-1`$, $`\Phi=\begin{pmatrix}e^{3t}&-e^{-t}\\ e^{3t}&e^{-t}\end{pmatrix}`$ ([L16, diap. 15](../Fuentes/Texto/Lec16-es.md#s15)).
- El análogo para una EDLH-$`n`$: el método de Euler y el lema 3.3.4 ([L13, diap. 16](../Fuentes/Texto/Lec13-es.md#s16), [diap. 12](../Fuentes/Texto/Lec13-es.md#s12)).

## Errores típicos

- Para $`\lambda`$ complejo el vector propio $`\gamma`$ es complejo (la diapositiva pone $`\gamma\in\mathbb{R}^n`$) ⟦M-L15P29⟧ ([L15, diap. 29](../Fuentes/Texto/Lec15-es.md#s29)).
- Las notaciones del caso de valores propios múltiples en la diapositiva no concuerdan ⟦A-L15P35⟧ ([L15, diap. 35](../Fuentes/Texto/Lec15-es.md#s35)).

## Preguntas relacionadas

- [Q49 Justificación del método de Euler](<Q49 Justificación del método de Euler.md>) — Justificación del método de Euler.
- [Q57 Forma general de una matriz fundamental](<Q57 Forma general de una matriz fundamental.md>) — Forma general de una matriz fundamental.
- [Q60 Justificación del método de Lagrange para sistemas lineales](<Q60 Justificación del método de Lagrange para sistemas lineales.md>) — Justificación del método de Lagrange para sistemas lineales (método de variación de la constante arbitraria).
- [Q48 Sistema fundamental real](<Q48 Sistema fundamental real.md>) — Paso a un SFS real.

## Tarjetas

#flashcards/ode

- **¿Cuándo es $`\gamma e^{\lambda t}`$ solución del sistema $`x'=\mathbb{A}x`$?** — Cuando $`\mathbb{A}\gamma=\lambda\gamma`$: $`\lambda`$ es un valor propio y $`\gamma\neq0`$ es un vector propio ([L15, diap. 29](../Fuentes/Texto/Lec15-es.md#s29))
- **¿Matriz fundamental con valores propios reales simples?** — $`\Phi(t)=(\gamma_1e^{\lambda_1t}\ \dots\ \gamma_ne^{\lambda_nt})`$ ([L15, diap. 31](../Fuentes/Texto/Lec15-es.md#s31))

## Fuentes

- [L13, diap. 12](../Fuentes/Texto/Lec13-es.md#s12) · [transcripción Lec13, diapositiva 12](../Fuentes/Texto/Lec13-es.md#s12)
- [L13, diap. 16](../Fuentes/Texto/Lec13-es.md#s16) · [transcripción Lec13, diapositiva 16](../Fuentes/Texto/Lec13-es.md#s16)
- [L15, diap. 29](../Fuentes/Texto/Lec15-es.md#s29) · [transcripción Lec15, diapositiva 29](../Fuentes/Texto/Lec15-es.md#s29)
- [L15, diap. 30](../Fuentes/Texto/Lec15-es.md#s30) · [transcripción Lec15, diapositiva 30](../Fuentes/Texto/Lec15-es.md#s30)
- [L15, diap. 31](../Fuentes/Texto/Lec15-es.md#s31) · [transcripción Lec15, diapositiva 31](../Fuentes/Texto/Lec15-es.md#s31)
- [L15, diap. 32](../Fuentes/Texto/Lec15-es.md#s32) · [transcripción Lec15, diapositiva 32](../Fuentes/Texto/Lec15-es.md#s32)
- [L15, diap. 33](../Fuentes/Texto/Lec15-es.md#s33) · [transcripción Lec15, diapositiva 33](../Fuentes/Texto/Lec15-es.md#s33)
- [L15, diap. 34](../Fuentes/Texto/Lec15-es.md#s34) · [transcripción Lec15, diapositiva 34](../Fuentes/Texto/Lec15-es.md#s34)
- [L15, diap. 35](../Fuentes/Texto/Lec15-es.md#s35) · [transcripción Lec15, diapositiva 35](../Fuentes/Texto/Lec15-es.md#s35)
- [L16, diap. 14](../Fuentes/Texto/Lec16-es.md#s14) · [transcripción Lec16, diapositiva 14](../Fuentes/Texto/Lec16-es.md#s14)
- [L16, diap. 15](../Fuentes/Texto/Lec16-es.md#s15) · [transcripción Lec16, diapositiva 15](../Fuentes/Texto/Lec16-es.md#s15)
- [L16, diap. 16](../Fuentes/Texto/Lec16-es.md#s16) · [transcripción Lec16, diapositiva 16](../Fuentes/Texto/Lec16-es.md#s16)

Notas: [Sistema lineal homogéneo con matriz constante](<../Conceptos/Sistema lineal homogéneo con matriz constante.md>), [Método de Euler para sistemas lineales](<../Conceptos/Método de Euler para sistemas lineales.md>), [Ejemplo — sistema con matriz ((1, 2), (2, 1)) y término independiente (eᵗ, 0)](<../Ejemplos/Ejemplo — sistema con matriz ((1, 2), (2, 1)) y término independiente (eᵗ, 0).md>)
