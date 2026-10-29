---
title: "Lección 6"
lecture: 6
date: 2025-10-02
source: "[[Lec06.pdf]]"
pdf_pages: 16
printed_slides: 14
type: transcripción-fuente
stage: 1
tags: [diffeq, lección, fuente, parte-1]
---

# Lección 6 — Sistemas de ED: ED de orden m y sistema normal, normas vectoriales y matriciales, funciones vectoriales, problema de Cauchy

> [!info] Fuente y numeración
> Archivo `Источники/PDF/Lec06.pdf`, **16 páginas de PDF**. La numeración `## Diapositiva N` y `^sN` sigue las páginas físicas del PDF; los mismos números se usan en `#page=N`.
> El pie de las diapositivas impresas indica «14»: es el contador de diapositivas impresas; las pizarras manuscritas se intercalan entre ellas y no tienen numeración propia, por lo que el contador no coincide con el número de páginas del PDF (16).
> Fecha en la portada: 2025-10-02. Véase también [[Manifiesto de fuentes|MANIFEST]] y [[Registro de incidencias]].

> [!warning] Cómo leer las fórmulas
> La capa de texto del PDF usa fuentes Computer Modern, por lo que los símbolos matemáticos se extraen con distorsiones. Todas las fórmulas marcadas con `⟦F-…⟧` se restauraron a partir del renderizado visual de la página y deben cotejarse con el PDF incrustado. Las pizarras manuscritas se transcribieron a mano.

---

## Diapositiva 1 — Ecuaciones diferenciales ^s1

![[Lec06.pdf#page=1&height=400]]

*Tipo de página: diapositiva impresa.*

lección 6 2 de octubre de 2025

---

## Diapositiva 2 — Cita del día: ^s2

![[Lec06.pdf#page=2&height=400]]

*Tipo de página: diapositiva impresa.*

Todo se puede explicar, pero no a todo el mundo

---

## Diapositiva 3 — Objetivo de la lección: ^s3

![[Lec06.pdf#page=3&height=400]]

*Tipo de página: diapositiva impresa.*

Analizaremos la forma vectorial de un sistema normal.

---

## Diapositiva 4 — Capítulo 2. Sistemas de ecuaciones diferenciales ^s4

![[Lec06.pdf#page=4&height=400]]

*Sección: Capítulo 2. Sistemas de ED. Tipo de página: diapositiva impresa.*

> [!gap] ⟦G-L06P04⟧ No se encontró texto en la página (página vacía o puramente gráfica); su contenido solo está disponible en el PDF incrustado.

---

## Diapositiva 5 — §1. Definiciones básicas ^s5

![[Lec06.pdf#page=5&height=400]]

*Sección: Capítulo 2. Sistemas de ED / §1. Definiciones básicas. Tipo de página: diapositiva impresa.*

**Definición 2.1.1.** Llamaremos ED de orden $m$ a una expresión

$$
\frac{d^mx}{dt^m}=f\Bigl(t,x,\frac{dx}{dt},\dots,\frac{d^{m-1}x}{dt^{m-1}}\Bigr).
$$

**Definición 2.1.2.** Llamaremos sistema normal de ED de orden

$$
\begin{cases}\dfrac{dx_1}{dt}=f_1(t,x_1,\dots,x_m),\\ \dots\dots\dots\qquad\dots\dots\\ \dfrac{dx_m}{dt}=f_m(t,x_1,\dots,x_m),\end{cases}\qquad(2.1.1)
$$

donde $G\subset\mathbb{R}^{m+1}_{t,x_1,\dots,x_m}$, y $f_1,f_2,\dots,f_m:G\to\mathbb{R}$.

---

## Diapositiva 6 — Definiciones básicas ^s6

![[Lec06.pdf#page=6&height=400]]

*Sección: Capítulo 2. Sistemas de ED / §1. Definiciones básicas. Tipo de página: diapositiva impresa.*

**Definición 2.1.3.** Se llama solución del sistema normal (2.1.1) en $(a,b)$ a una colección de funciones $x_1(t),\dots,x_m(t)$ tales que

1. $x_1(t),\dots,x_m(t)$ son derivables;
2. $(t,x_1(t),\dots,x_m(t))\in G$, $\forall t\in(a,b)$;
3. $\dfrac{dx_i}{dt}=f_i(t,x_1(t),\dots,x_m(t))$, $\forall t\in(a,b)$, $\forall i=1,\dots,m$.

---

## Diapositiva 7 — Relación entre una ED de orden m y un sistema normal ^s7

![[Lec06.pdf#page=7&height=400]]

*Sección: Capítulo 2. Sistemas de ED / §1. Definiciones básicas. Tipo de página: diapositiva impresa.*

Proposición 2.1.1 Toda ED de orden $m $ se reduce a un sistema normal de ED de forma especial.

---

## Diapositiva 8 — Demostración de la proposición 2.1.1: reducción de una ED de orden m a un sistema (pizarra) ^s8

![[Lec06.pdf#page=8&height=400]]

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**Demostración (prop. 2.1.1).** Consideremos el sistema normal de ED de la forma siguiente:
$$\begin{cases}\dfrac{dy_1}{dt}=y_2,\\ \dfrac{dy_2}{dt}=y_3,\\ \cdots\cdots\cdots\\ \dfrac{dy_{m-1}}{dt}=y_m,\\ \dfrac{dy_m}{dt}=f(t,y_1,y_2,\dots,y_{m-1})\end{cases}\iff\frac{d^mx}{dt^m}=f\left(t,x,\frac{dx}{dt},\dots,\frac{d^{m-1}x}{dt^{m-1}}\right).$$

Sea $x(t)$ una solución de la ED de orden $m$ $\Rightarrow$ la colección $y_1(t)=x(t)$, $y_2(t)=\dfrac{dx}{dt}$, …, $y_m(t)=\dfrac{d^{m-1}x}{dt^{m-1}}$ es solución del sistema.

---

## Diapositiva 9 — Interpretación mecánica de un sistema normal ^s9

![[Lec06.pdf#page=9&height=400]]

*Sección: Capítulo 2. Sistemas de ED / §1. Definiciones básicas. Tipo de página: diapositiva impresa.*

Sea un objeto mecánico descrito por las funciones $x_1(t),\dots,x_m(t)$ (por ejemplo, las coordenadas de un punto material en $\mathbb{R}^m$).

$$
\frac{dx_i}{dt}=f_i(t,x_1,\dots,x_m),\qquad i=1,\dots,m
$$

la dependencia de las componentes de la velocidad del objeto respecto del tiempo $t$ y del estado del sistema $x_1(t),\dots,x_m(t)$.

---

## Diapositiva 10 — §2. Forma vectorial de un sistema normal ^s10

![[Lec06.pdf#page=10&height=400]]

*Sección: Capítulo 2. Sistemas de ED / §2. Forma vectorial de un sistema normal. Tipo de página: diapositiva impresa.*

$$x=(x_1,\dots,x_m)^T\in\mathbb{R}^m.$$

$\|x\|=\sqrt{x_1^2+x_2^2+\dots+x_m^2}$ es la norma euclídea de un vector; $|x|=\max\limits_{1\leqslant i\leqslant m}|x_i|$.

$$\frac{1}{\sqrt m}\,\|x\|\leqslant|x|\leqslant\|x\|.$$

---

## Diapositiva 11 — Equivalencia de normas: la segunda desigualdad (pizarra) ^s11

![[Lec06.pdf#page=11&height=400]]

*Tipo de página: pizarra manuscrita (sin capa de texto).*

$|x|^2=\max\limits_{1\le i\le n}|x_i|^2\le x_1^2+x_2^2+\dots+x_n^2$ $\Rightarrow$ $|x|\le\|x\|$.

Por otro lado, $\underbrace{x_1^2+x_2^2+\dots+x_n^2}_{\|x\|^2}\le n\cdot\underbrace{\max\limits_{1\le i\le n}|x_i|^2}_{|x|^2}$ $\Rightarrow$ $\|x\|\le\sqrt{n}\,|x|$.

Así, $|x|\le\|x\|$ y $\|x\|\le\sqrt{n}\,|x|$ $\Rightarrow$ $\boxed{\dfrac{1}{\sqrt n}\|x\|\le|x|\le\|x\|}$.

---

## Diapositiva 12 — Normas matriciales ^s12

![[Lec06.pdf#page=12&height=400]]

*Sección: Capítulo 2. Sistemas de ED / §2. Forma vectorial de un sistema normal. Tipo de página: diapositiva impresa.*

$\mathbb{A}$ es una matriz de tamaño $m\times n$, $\mathbb{B}$ es una matriz de tamaño $n\times k$, $\mathbb{C}=\mathbb{A}\cdot\mathbb{B}$ es una matriz de tamaño $m\times k$:

$$\mathbb{A}=\begin{pmatrix}a_{11}&\dots&a_{1n}\\ \dots&\dots&\dots\\ a_{m1}&\dots&a_{mn}\end{pmatrix},\quad \mathbb{B}=\begin{pmatrix}b_{11}&\dots&b_{1k}\\ \dots&\dots&\dots\\ b_{n1}&\dots&b_{nk}\end{pmatrix},\quad \mathbb{C}=\begin{pmatrix}c_{11}&\dots&c_{1k}\\ \dots&\dots&\dots\\ c_{m1}&\dots&c_{mk}\end{pmatrix}.$$

$$\|\mathbb{A}\|=\max_{i,j}|a_{ij}|,\qquad c_{ij}=\sum_{p=1}^{n}a_{ip}\cdot b_{pj}.$$

$$|c_{ij}|=\left|\sum_{p=1}^{n}a_{ip}b_{pj}\right|\leqslant\sum_{p=1}^{n}|a_{ip}|\,|b_{pj}|\leqslant\sum_{p=1}^{n}\|\mathbb{A}\|\,\|\mathbb{B}\|=n\|\mathbb{A}\|\,\|\mathbb{B}\|.$$

---

## Diapositiva 13 — Continuidad y derivabilidad de funciones vectoriales ^s13

![[Lec06.pdf#page=13&height=400]]

*Sección: Capítulo 2. Sistemas de ED / §2. Forma vectorial de un sistema normal. Tipo de página: diapositiva impresa.*

**Definición 2.2.1.** Sea $x_i:\mathbb{R}\to\mathbb{R}$,

$$
x(t)=\begin{pmatrix}x_1(t)\\ \vdots\\ x_m(t)\end{pmatrix},\qquad\frac{dx}{dt}=\begin{pmatrix}\dfrac{dx_1}{dt}\\ \vdots\\ \dfrac{dx_m}{dt}\end{pmatrix},\qquad\int_a^bx(t)dt=\begin{pmatrix}\int_a^bx_1(t)dt\\ \vdots\\ \int_a^bx_m(t)dt\end{pmatrix}.
$$

$x(t)$ es continua si $\forall i=1,\dots,m$ las funciones $x_i(t)$ son continuas. $x(t)$ es derivable si $\forall i=1,\dots,m$ las funciones $x_i(t)$ son derivables.

---

## Diapositiva 14 — Forma vectorial de un sistema normal ^s14

![[Lec06.pdf#page=14&height=400]]

*Sección: Capítulo 2. Sistemas de ED / §2. Forma vectorial de un sistema normal. Tipo de página: diapositiva impresa.*

Sea $G\subset\mathbb{R}^{m+1}_{t,x_1,\dots,x_m}$ y sea $f_i:G\to\mathbb{R}$, $i=1,\dots,m$.

Consideremos el sistema normal

$$
\begin{cases}\dfrac{dx_1}{dt}=f_1(t,x_1,\dots,x_m)\\ \qquad\vdots\\ \dfrac{dx_m}{dt}=f_m(t,x_1,\dots,x_m)\end{cases}
$$

y las funciones vectoriales $x(t)=\begin{pmatrix}x_1(t)\\ \vdots\\ x_m(t)\end{pmatrix}\in\mathbb{R}^m$ y $f=\begin{pmatrix}f_1\\ \vdots\\ f_m\end{pmatrix}:G\to\mathbb{R}^m$.

Entonces

$$
\frac{dx}{dt}=f(t,x)
$$

- la forma vectorial de un sistema normal.

---

## Diapositiva 15 — Solución de un sistema normal ^s15

![[Lec06.pdf#page=15&height=400]]

*Sección: Capítulo 2. Sistemas de ED / §2. Forma vectorial de un sistema normal. Tipo de página: diapositiva impresa.*

**Definición 2.2.2.** Se llama solución del sistema normal

$$
\frac{dx}{dt}=f(t,x)
$$

a una función vectorial $x:(a,b)\to\mathbb{R}^m$ tal que

1. $x(t)$ es derivable en $(a,b)$,
2. $(t,x(t))\in G$,
3. $\dfrac{dx}{dt}=f(t,x)\quad\forall t\in(a,b)$.

---

## Diapositiva 16 — Solución del problema de Cauchy ^s16

![[Lec06.pdf#page=16&height=400]]

*Sección: Capítulo 2. Sistemas de ED / §2. Forma vectorial de un sistema normal. Tipo de página: diapositiva impresa.*

**Definición 2.2.3.** Se llama solución del problema de Cauchy con datos iniciales $(t^0,x^0)$, $x^0=\begin{pmatrix}x^0_1\\ \vdots\\ x^0_n\end{pmatrix}$, a una solución del sistema normal

$$
\frac{dx}{dt}=f(t,x)
$$

tal que $x(t^0)=x^0$.

---
