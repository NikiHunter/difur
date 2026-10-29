---
title: Lección 3
type: transcripción-fuente
lecture: 3
date: 2025-09-18
tags:
- diffeq
- lección
- fuente
- parte-1
---
# Lección 3 — Tipos integrables: variables separadas y separables, ecuaciones exactas, factor integrante

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Fuentes/Texto/Lec03-es.md`](../../../../diffeq/es/Fuentes/Texto/Lec03-es.md). Edite la fuente, no este archivo.

> [!NOTE]
> **Fuente y numeración**
>
> Archivo `Источники/PDF/Lec03.pdf`, **20 páginas de PDF**. La numeración `## Diapositiva N` y `^sN` sigue las páginas físicas del PDF; los mismos números se usan en `#page=N`.
> El pie de las diapositivas impresas indica «12»: es el contador de diapositivas impresas; las pizarras manuscritas se intercalan entre ellas y no tienen numeración propia, por lo que el contador no coincide con el número de páginas del PDF (20).
> [!warning] ⟦S-L03P00⟧ El contador del pie es 12, pero en realidad hay 11 diapositivas impresas (20 páginas menos 9 pizarras). La discrepancia se registra en [Registro de incidencias](<../../Registro de incidencias.md>).
> Fecha en la portada: 2025-09-18. Véase también [MANIFEST](<../Manifiesto de fuentes.md>) y [Registro de incidencias](<../../Registro de incidencias.md>).

> [!WARNING]
> **Cómo leer las fórmulas**
>
> La capa de texto del PDF usa fuentes Computer Modern, por lo que los símbolos matemáticos se extraen con distorsiones. Todas las fórmulas marcadas con `⟦F-…⟧` se restauraron a partir del renderizado visual de la página y deben cotejarse con el PDF incrustado. Las pizarras manuscritas se transcribieron a mano.

---

<a id="s1"></a>

## Diapositiva 1 — Ecuaciones diferenciales

*PDF: página 1 de `Lec03.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa.*

lección 3 18 de septiembre de 2025

---

<a id="s2"></a>

## Diapositiva 2 — Cita del día:

*PDF: página 2 de `Lec03.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 1. EDO de primer orden. Tipo de página: diapositiva impresa.*

A varios científicos les pidieron demostrar que todos los enteros impares mayores que 2 son primos.

Matemático: 3 es primo, 5 es primo, 7 es primo y, por inducción, todo entero impar mayor que 2 es primo.

Físico: 3 es primo, 5 es primo, 7 es primo, 9 es un error experimental, 11 es primo. Para asegurarnos, comprobemos algunos números elegidos al azar: 17 es primo, 23 es primo.

Ingeniero: 3 es primo, 5 es primo, 7 es primo, 9 es una aproximación a un primo, 11 es primo.

---

<a id="s3"></a>

## Diapositiva 3 — Objetivo de la lección:

*PDF: página 3 de `Lec03.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 1. EDO de primer orden. Tipo de página: diapositiva impresa.*

Hablemos de los tipos integrables de ED de primer orden.

---

<a id="s4"></a>

## Diapositiva 4 — §3. Tipos integrables de ED de primer orden

*PDF: página 4 de `Lec03.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 1. EDO de primer orden / §3. Tipos integrables de ED de primer orden. Tipo de página: diapositiva impresa.*

1 Ecuaciones con variables separadas 2 Ecuaciones de variables separables 3 Ecuaciones exactas 4 Factor integrante

---

<a id="s5"></a>

## Diapositiva 5 — Ecuaciones con variables separadas

*PDF: página 5 de `Lec03.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 1. EDO de primer orden / §3. Tipos integrables de ED de primer orden. Tipo de página: diapositiva impresa.*

```math
G=(a,b)\times(\alpha,\beta)\subset\mathbb{R}^2,\quad m\in C(a,b),\; n\in C(\alpha,\beta),\quad (x_0,y_0)\in G,\quad m^2(x_0)+n^2(y_0)\neq0.
```

Ecuación con variables separadas: $`m(x)dx+n(y)dy=0`$.

**Teorema 1.3.1.** La expresión
```math
U(x,y)=\int_{x_0}^{x}m(s)ds+\int_{y_0}^{y}n(t)dt
```
es una integral suave.

---

<a id="s6"></a>

## Diapositiva 6 — Demostración del teorema 1.3.1 (pizarra)

*PDF: página 6 de `Lec03.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**Demostración (teorema 1.3.1).** $`U(x,y)=\displaystyle\int_{x_0}^{x}m(s)ds+\int_{y_0}^{y}n(t)dt\in C^1(G)`$, pues $`m,n\in C(G)`$.

Recordatorio: $`\int f(t)dt=F(t)+C`$, $`F'(t)=f(t)`$; $`\int_a^x f(t)dt=F(x)-F(a)\Rightarrow\dfrac{d}{dx}(F(x)-F(a))=F'(x)=f(x)`$.

$`\Rightarrow\dfrac{\partial u}{\partial x}=m(x)`$, $`\dfrac{\partial u}{\partial y}=n(y)`$ $`\Rightarrow`$ $`\begin{vmatrix}\partial u/\partial x & \partial u/\partial y\\ m & n\end{vmatrix}=\begin{vmatrix}m & n\\ m & n\end{vmatrix}=0`$.

$`\left|\dfrac{\partial u}{\partial x}\right|+\left|\dfrac{\partial u}{\partial y}\right|=|m(x)|+|n(y)|\ne0`$ por hipótesis, pues $`m^2+n^2\ne0`$.

**Observación.** $`\displaystyle\int_{x_0}^{x}m(s)ds+\int_{y_0}^{y}n(t)dt=C`$ es la integral general; es la forma estándar de la integral de una ecuación con variables separadas.

> [!WARNING]
> **⟦F-L03P06⟧ La notación matemática de esta página se restauró a partir de la capa de texto distorsionada y puede contener errores; cotéjela con el PDF incrustado.**
>

---

<a id="s7"></a>

## Diapositiva 7 — Ecuaciones de variables separables

*PDF: página 7 de `Lec03.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 1. EDO de primer orden / §3. Tipos integrables de ED de primer orden. Tipo de página: diapositiva impresa.*

```math
G=(a,b)\times(\alpha,\beta)\subset\mathbb{R}^2,\quad m_1,m_2\in C(a,b),\quad n_1,n_2\in C(\alpha,\beta).
```

La ecuación original: $`m_1(x)n_1(y)dx+m_2(x)n_2(y)dy=0`$.

Consideremos la ecuación
```math
\frac{m_1(x)}{m_2(x)}dx+\frac{n_2(y)}{n_1(y)}dy=0
```
en el conjunto $`G\setminus\{(x,y):m_2(x)n_1(y)=0\}`$.

Al dividir entre $`m_2(x)n_1(y)`$ podríamos haber perdido soluciones. Por eso comprobamos por separado dos «candidatas» a solución: $`m_2(x)\equiv0`$ y $`n_1(y)\equiv0`$.

---

<a id="s8"></a>

## Diapositiva 8 — Ecuaciones exactas

*PDF: página 8 de `Lec03.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 1. EDO de primer orden / §3. Tipos integrables de ED de primer orden. Tipo de página: diapositiva impresa.*

```math
m(x,y)dx+n(x,y)dy=0,\qquad m,n\in C(G) \qquad (1.3.1)
```

**Definición 1.3.1.** La ecuación (1.3.1) se llama ecuación exacta si $`\exists`$ una función $`u(x,y)\in C^1(G)`$ tal que

```math
\frac{\partial u}{\partial x}=m,\qquad\frac{\partial u}{\partial y}=n.
```

**Teorema 1.3.2.** Una función $`u(x,y)\in C^1(G)`$ tal que $`\dfrac{\partial u}{\partial x}=m`$ y $`\dfrac{\partial u}{\partial y}=n`$ es una integral de la ecuación exacta (1.3.1).

---

<a id="s9"></a>

## Diapositiva 9 — Demostración del teorema 1.3.2 (pizarra)

*PDF: página 9 de `Lec03.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**Demostración (teorema 1.3.2).** $`\begin{vmatrix}\partial u/\partial x & \partial u/\partial y\\ m & n\end{vmatrix}=\begin{vmatrix}m & n\\ m & n\end{vmatrix}\equiv0`$ en $`G`$.

**Observación.** $`du=\dfrac{\partial u}{\partial x}dx+\dfrac{\partial u}{\partial y}dy`$ es la diferencial total de la función $`u`$.

---

<a id="s10"></a>

## Diapositiva 10 — Ecuaciones exactas

*PDF: página 10 de `Lec03.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 1. EDO de primer orden / §3. Tipos integrables de ED de primer orden. Tipo de página: diapositiva impresa.*

**Teorema 1.3.3.** Sea $`G=(a,b)\times(\alpha,\beta)\subset\mathbb{R}^2`$ y sea $`m,n\in C^1(G)`$. Entonces

```math
m(x,y)dx+n(x,y)dy=0\ \text{es una ecuación exacta}\quad\Updownarrow\quad\frac{\partial m}{\partial y}=\frac{\partial n}{\partial x}\quad\text{en}\quad G.
```

---

<a id="s11"></a>

## Diapositiva 11 — Demostración del teorema 1.3.3, necesidad (pizarra)

*PDF: página 11 de `Lec03.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**Demostración (teorema 1.3.3).** Ⓝ Nuestra ecuación es una ecuación exacta $`\Rightarrow\exists\,u\in C^1(G)`$: $`\dfrac{\partial u}{\partial x}=m`$ y $`\dfrac{\partial u}{\partial y}=n`$.

$`\dfrac{\partial m}{\partial y}=\dfrac{\partial}{\partial y}\left(\dfrac{\partial u}{\partial x}\right)=\dfrac{\partial^2u}{\partial x\partial y}\in C(G)`$, pues $`m\in C^1`$; $`\dfrac{\partial n}{\partial x}=\dfrac{\partial}{\partial x}\left(\dfrac{\partial u}{\partial y}\right)=\dfrac{\partial^2u}{\partial y\partial x}\in C(G)`$, pues $`n\in C^1`$ $`\Rightarrow\dfrac{\partial m}{\partial y}=\dfrac{\partial n}{\partial x}`$ ✓.

Ⓢ $`\dfrac{\partial m}{\partial y}=\dfrac{\partial n}{\partial x}`$; hay que construir $`u`$. Supongamos primero que se cumple $`\dfrac{\partial u}{\partial x}=m`$: $`u(x,y)=\displaystyle\int_{x_0}^{x}m(s,y)ds+\varphi(y)`$ $`\Rightarrow`$ $`\dfrac{\partial u}{\partial y}(x,y)=\dfrac{\partial}{\partial y}\left(\displaystyle\int_{x_0}^{x}m(s,y)ds\right)+\varphi'(y)`$. Figura: el rectángulo $`[a,b]\times[\alpha,\beta]`$ con el punto $`x_0`$.

---

<a id="s12"></a>

## Diapositiva 12 — Demostración del teorema 1.3.3, suficiencia (pizarra)

*PDF: página 12 de `Lec03.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

Recordatorio: $`\displaystyle\int_c^d f(x,y)dx`$, $`f\in C`$, $`\dfrac{\partial f}{\partial y}\in C`$ $`\Rightarrow\dfrac{\partial}{\partial y}\left(\displaystyle\int_c^d f(x,y)dx\right)=\displaystyle\int_c^d\dfrac{\partial f}{\partial y}(x,y)dx`$.

$`\displaystyle\int_{x_0}^{x}\dfrac{\partial}{\partial y}m(s,y)ds+\varphi'(y)=\int_{x_0}^{x}\dfrac{\partial n}{\partial x}(s,y)ds+\varphi'(y)=n(x,y)-n(x_0,y)+\varphi'(y)`$.

Así, para obtener $`\dfrac{\partial u}{\partial y}=n(x,y)`$ necesitamos $`\varphi'(y)=n(x_0,y)`$ $`\Rightarrow`$ $`\varphi(y)=\displaystyle\int_{y_0}^{y}n(x_0,t)dt`$, $`y_0\in(\alpha,\beta)`$.

$`\Rightarrow U(x,y)\equiv\displaystyle\int_{x_0}^{x}m(s,y)ds+\int_{y_0}^{y}n(x_0,t)dt`$, $`x_0\in(a,b)`$, $`y_0\in(\alpha,\beta)`$.

---

<a id="s13"></a>

## Diapositiva 13 — Fórmula alternativa de la integral (pizarra)

*PDF: página 13 de `Lec03.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

Si hubiéramos empezado por la recta vertical, entonces
```math
U(x,y)=\int_{x_0}^{x}m(s,y_0)ds+\int_{y_0}^{y}n(x,t)dt.
```

---

<a id="s14"></a>

## Diapositiva 14 — Ecuaciones exactas

*PDF: página 14 de `Lec03.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 1. EDO de primer orden / §3. Tipos integrables de ED de primer orden. Tipo de página: diapositiva impresa.*

La solución del problema de Cauchy con datos iniciales $`(x_0,y_0)\in G`$ para la ecuación (1.3.1) se halla con las fórmulas
```math
u(x,y)=\int_{x_0}^{x}m(s,y)ds+\int_{y_0}^{y}n(x_0,t)dt
```
o
```math
u(x,y)=\int_{x_0}^{x}m(s,y_0)ds+\int_{y_0}^{y}n(x,t)dt,
```
donde $`x_0\in(a,b)`$, $`y_0\in(\alpha,\beta)`$.

---

<a id="s15"></a>

## Diapositiva 15 — Factor integrante

*PDF: página 15 de `Lec03.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 1. EDO de primer orden / §3. Tipos integrables de ED de primer orden. Tipo de página: diapositiva impresa.*

```math
m(x,y)dx+n(x,y)dy=0,\qquad m,n\in C^1(G) \qquad (1.3.1)
```

(impreso $`C(G)`$; el superíndice $`1`$ está añadido a mano)

**Definición 1.3.2.** Una función $`\mu(x,y)`$ se llama factor integrante si $`\mu\in C^1(G)`$, $`\mu\neq0`$ y

```math
\mu m\,dx+\mu n\,dy=0
```

es una ecuación exacta.

---

<a id="s16"></a>

## Diapositiva 16 — Existencia de un factor integrante

*PDF: página 16 de `Lec03.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 1. EDO de primer orden / §3. Tipos integrables de ED de primer orden. Tipo de página: diapositiva impresa.*

Consideremos un caso particular. Sea la función $`w\in C^1(G)`$.

**Teorema 1.3.4.** Existe un factor integrante $`\mu(w(x,y))`$ $`\Updownarrow`$ la función
```math
\frac{m\,\partial w/\partial y-n\,\partial w/\partial x}{\partial n/\partial x-\partial m/\partial y}
```
depende solo de $`w`$.

---

<a id="s17"></a>

## Diapositiva 17 — Demostración del teorema 1.3.4, necesidad (pizarra)

*PDF: página 17 de `Lec03.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**Demostración (teorema 1.3.4).** Ⓝ Sea $`\exists\,\mu(w)`$ un factor integrante; $`\mu m\,dx+\mu n\,dy=0`$ es una ecuación exacta $`\Rightarrow`$
```math
\frac{\partial(\mu m)}{\partial y}=\frac{\partial(\mu n)}{\partial x}
```
```math
\Rightarrow\;\mu\frac{\partial m}{\partial y}+m\frac{\partial\mu}{\partial w}\frac{\partial w}{\partial y}=\mu\frac{\partial n}{\partial x}+n\frac{\partial\mu}{\partial w}\frac{\partial w}{\partial x}\quad(w=w(x,y)),
```
donde $`\dfrac{\partial\mu}{\partial y}=\dfrac{\partial\mu}{\partial w}\cdot\dfrac{\partial w}{\partial y}=:\mu'(w)w_y`$ y $`\dfrac{\partial\mu}{\partial x}=\dfrac{\partial\mu}{\partial w}\cdot\dfrac{\partial w}{\partial x}=:\mu'(w)w_x`$.

$`\Rightarrow\dfrac{\mu'(w)}{\mu(w)}=\dfrac{\partial n/\partial x-\partial m/\partial y}{m\,\partial w/\partial y-n\,\partial w/\partial x}`$ es función solo de $`w`$.

> [!WARNING]
> **⟦U-L03P17⟧ La página está invertida en el PDF; la transcripción se hizo a partir del renderizado invertido y del enunciado del teorema 1.3.4. Algunos índices de derivadas deben comprobarse.**
>

---

<a id="s18"></a>

## Diapositiva 18 — Demostración del teorema 1.3.4, suficiencia (pizarra)

*PDF: página 18 de `Lec03.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

Ⓢ Sea $`\dfrac{m\,\partial w/\partial y-n\,\partial w/\partial x}{\partial n/\partial x-\partial m/\partial y}=f(w)`$ una función que depende solo de $`w`$. Afirmamos que $`\mu(w)=e^{\int f(w)dw}`$ es un factor integrante.

Comprobemos que $`\mu(w)\ne0`$ (pues definimos $`\mu(w)=e^{\int f(w)dw}`$) ✓.

$`\mu(w)\in C^1(G)`$, pues $`m,n\in C^1(G)`$, $`w\in C^1(G)`$ $`\Rightarrow f(w)\in C(G)`$ $`\Rightarrow\mu(w)\in C^1(G)`$ ✓.

Solo queda comprobar que $`\dfrac{\partial(\mu m)}{\partial y}=\dfrac{\partial(\mu n)}{\partial x}`$. Como $`\mu'(w)=e^{\int f(w)dw}f(w)=\mu(w)f(w)`$, obtenemos $`\mu' m+\mu m_y-\mu' n-\mu n_x=\mu\left[f(w)\left(m\dfrac{\partial w}{\partial y}-n\dfrac{\partial w}{\partial x}\right)-\left(\dfrac{\partial n}{\partial x}-\dfrac{\partial m}{\partial y}\right)\right]=0`$ ✓.

> [!WARNING]
> **⟦U-L03P18⟧ La página está invertida en el PDF; el contenido se restauró a partir del renderizado invertido; se omiten los términos tachados en la pizarra.**
>

---

<a id="s19"></a>

## Diapositiva 19 — Demostración del teorema 1.3.4, continuación (pizarra)

*PDF: página 19 de `Lec03.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

Continuación de la comprobación de exactitud: al sustituir $`\mu'(w)=\mu(w)f(w)`$ y $`f(w)=\dfrac{m w_y-n w_x}{n_x-m_y}`$ en $`\dfrac{\partial(\mu m)}{\partial y}-\dfrac{\partial(\mu n)}{\partial x}`$ obtenemos idénticamente cero; el factor rodeado con un círculo $`\dfrac{1}{\mu}\dfrac{d\mu}{dw}=f(w)`$ es función solo de $`w`$.

Comprobemos que $`\mu(w)`$ es un factor integrante: $`\mu(w)\ne0`$ ✓ (pues $`\mu(w)=e^{\int f(w)dw}`$).

> [!WARNING]
> **⟦U-L03P19⟧ La página está invertida en el PDF; los cálculos intermedios se restauraron por el sentido y deben comprobarse con el PDF original.**
>

---

<a id="s20"></a>

## Diapositiva 20 — Casos particulares del teorema 1.3.4 (pizarra)

*PDF: página 20 de `Lec03.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**En casos particulares el teorema 1.3.4 adopta una forma práctica:**

1) $`w=x`$ $`\Rightarrow f(x)=\dfrac{\partial m/\partial y-\partial n/\partial x}{-n}=\dfrac{\partial n/\partial x-\partial m/\partial y}{n}`$ $`\Rightarrow\mu=\mu(x)=e^{\int f(x)dx}`$.

2) $`w=y`$ $`\Rightarrow f(y)=\dfrac{m}{\partial n/\partial x-\partial m/\partial y}`$ $`\Rightarrow\mu=\mu(y)=e^{\int f(y)dy}`$.

> [!WARNING]
> **⟦U-L03P20⟧ La página está invertida en el PDF; los signos de los denominadores se restauraron a partir del renderizado invertido y deben comprobarse.**
>

---
