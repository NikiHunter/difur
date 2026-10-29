---
title: Lección 6
type: transcripción-fuente
lecture: 6
date: 2025-10-02
tags:
- diffeq
- lección
- fuente
- parte-1
---
# Lección 6 — Sistemas de ED: ED de orden m y sistema normal, normas vectoriales y matriciales, funciones vectoriales, problema de Cauchy

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Fuentes/Texto/Lec06-es.md`](../../../../diffeq/es/Fuentes/Texto/Lec06-es.md). Edite la fuente, no este archivo.

> [!NOTE]
> **Fuente y numeración**
>
> Archivo `Источники/PDF/Lec06.pdf`, **16 páginas de PDF**. La numeración `## Diapositiva N` y `^sN` sigue las páginas físicas del PDF; los mismos números se usan en `#page=N`.
> El pie de las diapositivas impresas indica «14»: es el contador de diapositivas impresas; las pizarras manuscritas se intercalan entre ellas y no tienen numeración propia, por lo que el contador no coincide con el número de páginas del PDF (16).
> Fecha en la portada: 2025-10-02. Véase también [MANIFEST](<../Manifiesto de fuentes.md>) y [Registro de incidencias](<../../Registro de incidencias.md>).

> [!WARNING]
> **Cómo leer las fórmulas**
>
> La capa de texto del PDF usa fuentes Computer Modern, por lo que los símbolos matemáticos se extraen con distorsiones. Todas las fórmulas marcadas con `⟦F-…⟧` se restauraron a partir del renderizado visual de la página y deben cotejarse con el PDF incrustado. Las pizarras manuscritas se transcribieron a mano.

---

<a id="s1"></a>

## Diapositiva 1 — Ecuaciones diferenciales

*PDF: página 1 de `Lec06.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa.*

lección 6 2 de octubre de 2025

---

<a id="s2"></a>

## Diapositiva 2 — Cita del día:

*PDF: página 2 de `Lec06.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa.*

Todo se puede explicar, pero no a todo el mundo

---

<a id="s3"></a>

## Diapositiva 3 — Objetivo de la lección:

*PDF: página 3 de `Lec06.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa.*

Analizaremos la forma vectorial de un sistema normal.

---

<a id="s4"></a>

## Diapositiva 4 — Capítulo 2. Sistemas de ecuaciones diferenciales

*PDF: página 4 de `Lec06.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 2. Sistemas de ED. Tipo de página: diapositiva impresa.*

> [!IMPORTANT]
> **⟦G-L06P04⟧ No se encontró texto en la página (página vacía o puramente gráfica); su contenido solo está disponible en el PDF incrustado.**
>

---

<a id="s5"></a>

## Diapositiva 5 — §1. Definiciones básicas

*PDF: página 5 de `Lec06.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 2. Sistemas de ED / §1. Definiciones básicas. Tipo de página: diapositiva impresa.*

**Definición 2.1.1.** Llamaremos ED de orden $`m`$ a una expresión

```math
\frac{d^mx}{dt^m}=f\Bigl(t,x,\frac{dx}{dt},\dots,\frac{d^{m-1}x}{dt^{m-1}}\Bigr).
```

**Definición 2.1.2.** Llamaremos sistema normal de ED de orden

```math
\begin{cases}\dfrac{dx_1}{dt}=f_1(t,x_1,\dots,x_m),\\ \dots\dots\dots\qquad\dots\dots\\ \dfrac{dx_m}{dt}=f_m(t,x_1,\dots,x_m),\end{cases}\qquad(2.1.1)
```

donde $`G\subset\mathbb{R}^{m+1}_{t,x_1,\dots,x_m}`$, y $`f_1,f_2,\dots,f_m:G\to\mathbb{R}`$.

---

<a id="s6"></a>

## Diapositiva 6 — Definiciones básicas

*PDF: página 6 de `Lec06.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 2. Sistemas de ED / §1. Definiciones básicas. Tipo de página: diapositiva impresa.*

**Definición 2.1.3.** Se llama solución del sistema normal (2.1.1) en $`(a,b)`$ a una colección de funciones $`x_1(t),\dots,x_m(t)`$ tales que

1. $`x_1(t),\dots,x_m(t)`$ son derivables;
2. $`(t,x_1(t),\dots,x_m(t))\in G`$, $`\forall t\in(a,b)`$;
3. $`\dfrac{dx_i}{dt}=f_i(t,x_1(t),\dots,x_m(t))`$, $`\forall t\in(a,b)`$, $`\forall i=1,\dots,m`$.

---

<a id="s7"></a>

## Diapositiva 7 — Relación entre una ED de orden m y un sistema normal

*PDF: página 7 de `Lec06.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 2. Sistemas de ED / §1. Definiciones básicas. Tipo de página: diapositiva impresa.*

Proposición 2.1.1 Toda ED de orden $`m `$ se reduce a un sistema normal de ED de forma especial.

---

<a id="s8"></a>

## Diapositiva 8 — Demostración de la proposición 2.1.1: reducción de una ED de orden m a un sistema (pizarra)

*PDF: página 8 de `Lec06.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**Demostración (prop. 2.1.1).** Consideremos el sistema normal de ED de la forma siguiente:
```math
\begin{cases}\dfrac{dy_1}{dt}=y_2,\\ \dfrac{dy_2}{dt}=y_3,\\ \cdots\cdots\cdots\\ \dfrac{dy_{m-1}}{dt}=y_m,\\ \dfrac{dy_m}{dt}=f(t,y_1,y_2,\dots,y_{m-1})\end{cases}\iff\frac{d^mx}{dt^m}=f\left(t,x,\frac{dx}{dt},\dots,\frac{d^{m-1}x}{dt^{m-1}}\right).
```

Sea $`x(t)`$ una solución de la ED de orden $`m`$ $`\Rightarrow`$ la colección $`y_1(t)=x(t)`$, $`y_2(t)=\dfrac{dx}{dt}`$, …, $`y_m(t)=\dfrac{d^{m-1}x}{dt^{m-1}}`$ es solución del sistema.

---

<a id="s9"></a>

## Diapositiva 9 — Interpretación mecánica de un sistema normal

*PDF: página 9 de `Lec06.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 2. Sistemas de ED / §1. Definiciones básicas. Tipo de página: diapositiva impresa.*

Sea un objeto mecánico descrito por las funciones $`x_1(t),\dots,x_m(t)`$ (por ejemplo, las coordenadas de un punto material en $`\mathbb{R}^m`$).

```math
\frac{dx_i}{dt}=f_i(t,x_1,\dots,x_m),\qquad i=1,\dots,m
```

la dependencia de las componentes de la velocidad del objeto respecto del tiempo $`t`$ y del estado del sistema $`x_1(t),\dots,x_m(t)`$.

---

<a id="s10"></a>

## Diapositiva 10 — §2. Forma vectorial de un sistema normal

*PDF: página 10 de `Lec06.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 2. Sistemas de ED / §2. Forma vectorial de un sistema normal. Tipo de página: diapositiva impresa.*

```math
x=(x_1,\dots,x_m)^T\in\mathbb{R}^m.
```

$`\|x\|=\sqrt{x_1^2+x_2^2+\dots+x_m^2}`$ es la norma euclídea de un vector; $`|x|=\max\limits_{1\leqslant i\leqslant m}|x_i|`$.

```math
\frac{1}{\sqrt m}\,\|x\|\leqslant|x|\leqslant\|x\|.
```

---

<a id="s11"></a>

## Diapositiva 11 — Equivalencia de normas: la segunda desigualdad (pizarra)

*PDF: página 11 de `Lec06.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

$`|x|^2=\max\limits_{1\le i\le n}|x_i|^2\le x_1^2+x_2^2+\dots+x_n^2`$ $`\Rightarrow`$ $`|x|\le\|x\|`$.

Por otro lado, $`\underbrace{x_1^2+x_2^2+\dots+x_n^2}_{\|x\|^2}\le n\cdot\underbrace{\max\limits_{1\le i\le n}|x_i|^2}_{|x|^2}`$ $`\Rightarrow`$ $`\|x\|\le\sqrt{n}\,|x|`$.

Así, $`|x|\le\|x\|`$ y $`\|x\|\le\sqrt{n}\,|x|`$ $`\Rightarrow`$ $`\boxed{\dfrac{1}{\sqrt n}\|x\|\le|x|\le\|x\|}`$.

---

<a id="s12"></a>

## Diapositiva 12 — Normas matriciales

*PDF: página 12 de `Lec06.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 2. Sistemas de ED / §2. Forma vectorial de un sistema normal. Tipo de página: diapositiva impresa.*

$`\mathbb{A}`$ es una matriz de tamaño $`m\times n`$, $`\mathbb{B}`$ es una matriz de tamaño $`n\times k`$, $`\mathbb{C}=\mathbb{A}\cdot\mathbb{B}`$ es una matriz de tamaño $`m\times k`$:

```math
\mathbb{A}=\begin{pmatrix}a_{11}&\dots&a_{1n}\\ \dots&\dots&\dots\\ a_{m1}&\dots&a_{mn}\end{pmatrix},\quad \mathbb{B}=\begin{pmatrix}b_{11}&\dots&b_{1k}\\ \dots&\dots&\dots\\ b_{n1}&\dots&b_{nk}\end{pmatrix},\quad \mathbb{C}=\begin{pmatrix}c_{11}&\dots&c_{1k}\\ \dots&\dots&\dots\\ c_{m1}&\dots&c_{mk}\end{pmatrix}.
```

```math
\|\mathbb{A}\|=\max_{i,j}|a_{ij}|,\qquad c_{ij}=\sum_{p=1}^{n}a_{ip}\cdot b_{pj}.
```

```math
|c_{ij}|=\left|\sum_{p=1}^{n}a_{ip}b_{pj}\right|\leqslant\sum_{p=1}^{n}|a_{ip}|\,|b_{pj}|\leqslant\sum_{p=1}^{n}\|\mathbb{A}\|\,\|\mathbb{B}\|=n\|\mathbb{A}\|\,\|\mathbb{B}\|.
```

---

<a id="s13"></a>

## Diapositiva 13 — Continuidad y derivabilidad de funciones vectoriales

*PDF: página 13 de `Lec06.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 2. Sistemas de ED / §2. Forma vectorial de un sistema normal. Tipo de página: diapositiva impresa.*

**Definición 2.2.1.** Sea $`x_i:\mathbb{R}\to\mathbb{R}`$,

```math
x(t)=\begin{pmatrix}x_1(t)\\ \vdots\\ x_m(t)\end{pmatrix},\qquad\frac{dx}{dt}=\begin{pmatrix}\dfrac{dx_1}{dt}\\ \vdots\\ \dfrac{dx_m}{dt}\end{pmatrix},\qquad\int_a^bx(t)dt=\begin{pmatrix}\int_a^bx_1(t)dt\\ \vdots\\ \int_a^bx_m(t)dt\end{pmatrix}.
```

$`x(t)`$ es continua si $`\forall i=1,\dots,m`$ las funciones $`x_i(t)`$ son continuas. $`x(t)`$ es derivable si $`\forall i=1,\dots,m`$ las funciones $`x_i(t)`$ son derivables.

---

<a id="s14"></a>

## Diapositiva 14 — Forma vectorial de un sistema normal

*PDF: página 14 de `Lec06.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 2. Sistemas de ED / §2. Forma vectorial de un sistema normal. Tipo de página: diapositiva impresa.*

Sea $`G\subset\mathbb{R}^{m+1}_{t,x_1,\dots,x_m}`$ y sea $`f_i:G\to\mathbb{R}`$, $`i=1,\dots,m`$.

Consideremos el sistema normal

```math
\begin{cases}\dfrac{dx_1}{dt}=f_1(t,x_1,\dots,x_m)\\ \qquad\vdots\\ \dfrac{dx_m}{dt}=f_m(t,x_1,\dots,x_m)\end{cases}
```

y las funciones vectoriales $`x(t)=\begin{pmatrix}x_1(t)\\ \vdots\\ x_m(t)\end{pmatrix}\in\mathbb{R}^m`$ y $`f=\begin{pmatrix}f_1\\ \vdots\\ f_m\end{pmatrix}:G\to\mathbb{R}^m`$.

Entonces

```math
\frac{dx}{dt}=f(t,x)
```

- la forma vectorial de un sistema normal.

---

<a id="s15"></a>

## Diapositiva 15 — Solución de un sistema normal

*PDF: página 15 de `Lec06.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 2. Sistemas de ED / §2. Forma vectorial de un sistema normal. Tipo de página: diapositiva impresa.*

**Definición 2.2.2.** Se llama solución del sistema normal

```math
\frac{dx}{dt}=f(t,x)
```

a una función vectorial $`x:(a,b)\to\mathbb{R}^m`$ tal que

1. $`x(t)`$ es derivable en $`(a,b)`$,
2. $`(t,x(t))\in G`$,
3. $`\dfrac{dx}{dt}=f(t,x)\quad\forall t\in(a,b)`$.

---

<a id="s16"></a>

## Diapositiva 16 — Solución del problema de Cauchy

*PDF: página 16 de `Lec06.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 2. Sistemas de ED / §2. Forma vectorial de un sistema normal. Tipo de página: diapositiva impresa.*

**Definición 2.2.3.** Se llama solución del problema de Cauchy con datos iniciales $`(t^0,x^0)`$, $`x^0=\begin{pmatrix}x^0_1\\ \vdots\\ x^0_n\end{pmatrix}`$, a una solución del sistema normal

```math
\frac{dx}{dt}=f(t,x)
```

tal que $`x(t^0)=x^0`$.

---
