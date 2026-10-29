---
title: Lección 4
type: transcripción-fuente
lecture: 4
date: 2025-09-25
tags:
- diffeq
- lección
- fuente
- parte-1
---
# Lección 4 — Ecuaciones lineales de primer orden, ecuación integral equivalente, teorema de Peano

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Fuentes/Texto/Lec04-es.md`](../../../../diffeq/es/Fuentes/Texto/Lec04-es.md). Edite la fuente, no este archivo.

> [!NOTE]
> **Fuente y numeración**
>
> Archivo `Источники/PDF/Lec04.pdf`, **11 páginas de PDF**. La numeración `## Diapositiva N` y `^sN` sigue las páginas físicas del PDF; los mismos números se usan en `#page=N`.
> El pie de las diapositivas impresas indica «7»: es el contador de diapositivas impresas; las pizarras manuscritas se intercalan entre ellas y no tienen numeración propia, por lo que el contador no coincide con el número de páginas del PDF (11).
> Fecha en la portada: 2025-09-25. Véase también [MANIFEST](<../Manifiesto de fuentes.md>) y [Registro de incidencias](<../../Registro de incidencias.md>).

> [!WARNING]
> **Cómo leer las fórmulas**
>
> La capa de texto del PDF usa fuentes Computer Modern, por lo que los símbolos matemáticos se extraen con distorsiones. Todas las fórmulas marcadas con `⟦F-…⟧` se restauraron a partir del renderizado visual de la página y deben cotejarse con el PDF incrustado. Las pizarras manuscritas se transcribieron a mano.

---

<a id="s1"></a>

## Diapositiva 1 — Ecuaciones diferenciales

*PDF: página 1 de `Lec04.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa.*

lección 4 25 de septiembre de 2025

---

<a id="s2"></a>

## Diapositiva 2 — Cita del día:

*PDF: página 2 de `Lec04.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 1. EDO de primer orden. Tipo de página: diapositiva impresa.*

Todo lo que pasa, pasa para bien. Solo que no siempre para el suyo.

---

<a id="s3"></a>

## Diapositiva 3 — Objetivo de la lección:

*PDF: página 3 de `Lec04.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 1. EDO de primer orden. Tipo de página: diapositiva impresa.*

Continuaremos con los tipos integrables de ED de primer orden.

Enunciaremos el teorema de Peano y empezaremos a demostrarlo.

---

<a id="s4"></a>

## Diapositiva 4 — Ecuación lineal

*PDF: página 4 de `Lec04.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 1. EDO de primer orden / §3. Tipos integrables de ED de primer orden. Tipo de página: diapositiva impresa.*

```math
G=(a,b)\times\mathbb{R},\qquad p,q\in C(a,b),\qquad y'=p(x)y+q(x).
```

La solución general de la ecuación lineal viene dada por la fórmula
```math
y=e^{\int p(x)dx}\left(C+\int e^{-\int p(x)dx}q(x)dx\right).
```

La solución del problema de Cauchy con datos iniciales $`(x_0,y_0)`$ para la ecuación lineal viene dada por la fórmula
```math
y=e^{\int_{x_0}^{x}p(t)dt}\left(y_0+\int_{x_0}^{x}e^{-\int_{x_0}^{s}p(t)dt}q(s)ds\right).
```

---

<a id="s5"></a>

## Diapositiva 5 — Método de variación de la constante, paso 1 (pizarra)

*PDF: página 5 de `Lec04.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

$`y'=p(x)y+q(x)`$. Hagamos $`y(x)=u(x)\cdot v(x)`$:
```math
u'v+v'u=p(x)uv+q(x),\qquad u'v+u\,(v'-p\,v)=q.
```

Elegimos $`v`$ de modo que $`v'-pv=0`$: $`v'-pv=\dfrac{dv}{dx}-p\,v=0`$ $`\Rightarrow`$ $`\dfrac{dv}{v}=p(x)dx`$ $`\Rightarrow`$ $`\ln|v|=\int p(x)dx+C\quad(*)`$.

Nos basta con una función $`v`$ así, por eso hacemos $`C=0`$ en $`(*)`$:
```math
\boxed{v(x)=e^{\int p(x)dx}}
```
$`\Rightarrow u'\cdot v=q(x)`$, y la función $`v`$ ya la conocemos.

---

<a id="s6"></a>

## Diapositiva 6 — Método de variación de la constante, paso 2 (pizarra)

*PDF: página 6 de `Lec04.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

$`\Rightarrow\dfrac{du}{dx}\cdot v=q(x)`$ $`\Rightarrow`$ $`du=v^{-1}(x)q(x)dx`$ $`\Rightarrow`$ $`\boxed{u(x)=\displaystyle\int\frac{q(x)}{v(x)}dx+C}`$.

Así, $`y=u\cdot v`$, $`v(x)=e^{\int p(x)dx}`$ $`\Rightarrow`$ $`\dfrac{1}{v(x)}=e^{-\int p(x)dx}`$, $`u(x)=\displaystyle\int e^{-\int p(x)dx}q(x)dx+C`$.

```math
\boxed{y=e^{\int p(x)dx}\left[C+\int e^{-\int p(x)dx}q(x)dx\right]}
```

---

<a id="s7"></a>

## Diapositiva 7 — §4. Teorema de Peano

*PDF: página 7 de `Lec04.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 1. EDO de primer orden / §4. Teorema de Peano. Tipo de página: diapositiva impresa.*

```math
\frac{dx}{dt}=f(t,x),\qquad f\in C(G),\qquad G\subset\mathbb{R}^2_{t,x} \qquad (1.4.1)
```

**Teorema 1.4.1 (teorema de Peano).** Sea $`f\in C(G)`$. Entonces $`\forall(t_0,x_0)\in G`$ existe una solución del problema de Cauchy con datos iniciales $`(t_0,x_0)`$.

---

<a id="s8"></a>

## Diapositiva 8 — Ecuación integral

*PDF: página 8 de `Lec04.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 1. EDO de primer orden / §4. Teorema de Peano. Tipo de página: diapositiva impresa.*

```math
\varphi(t)=x_0+\int_{t_0}^{t}f(s,\varphi(s))ds\tag{1.4.2}
```

**Definición 1.4.1.** Una función $`\varphi=\varphi(t)`$ se llama solución de la ecuación integral (1.4.2) en $`(a,b)`$ si $`\varphi\in C(a,b)`$; $`(t,\varphi(t))\in G`$ para $`t\in(a,b)`$; $`\forall t\in(a,b)`$ se cumple la igualdad (1.4.2).

> [!WARNING]
> **⟦F-L04P08⟧ Al extraer el texto se obtuvo $`f(x,\varphi(s))`$ en lugar de $`f(s,\varphi(s))`$. Aquí se restaura la notación estándar según el lema 1.4.1 y las pizarras manuscritas; es necesario cotejar con el PDF.**
>

---

<a id="s9"></a>

## Diapositiva 9 — Ecuación integral equivalente

*PDF: página 9 de `Lec04.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 1. EDO de primer orden / §4. Teorema de Peano. Tipo de página: diapositiva impresa.*

**Lema 1.4.1 (de la ecuación integral equivalente).** $`\varphi(t)`$ es solución del problema de Cauchy para la ecuación (1.4.1) con datos iniciales $`(t_0,x_0)`$ $`\Longleftrightarrow`$ $`\varphi(t)`$ es solución de la ecuación integral (1.4.2).

---

<a id="s10"></a>

## Diapositiva 10 — Demostración del lema 1.4.1, necesidad (pizarra)

*PDF: página 10 de `Lec04.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**Demostración (lema 1.4.1).** Ⓝ $`\varphi(t)`$ es solución de la ecuación $`\dfrac{dx}{dt}=f(t,x)`$ en $`(a,b)`$ $`\Rightarrow`$ 1) $`\exists\,\varphi'`$ $`\forall t\in(a,b)`$; 2) $`(t,\varphi(t))\in G`$ $`\forall t\in(a,b)`$; 3) $`\varphi'(t)=f(t,\varphi(t))`$ $`\forall t\in(a,b)`$.

```math
\int_{t_0}^{t}\varphi'(s)ds=\int_{t_0}^{t}f(s,\varphi(s))ds,\qquad\underbrace{\int_{t_0}^{t}\varphi'(s)ds}_{\varphi(t)-\varphi(t_0)}\Rightarrow\;\varphi(t)=\varphi(t_0)+\int_{t_0}^{t}f(s,\varphi(s))ds.
```

---

<a id="s11"></a>

## Diapositiva 11 — Demostración del lema 1.4.1, suficiencia (pizarra)

*PDF: página 11 de `Lec04.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

Ⓢ $`\varphi(t)`$ es solución de la ecuación integral $`\varphi(t)=x_0+\displaystyle\int_{t_0}^{t}f(s,\varphi(s))ds`$ $`\Rightarrow`$

1) $`f\in C(G)`$, $`\varphi\in C^1(G)`$ $`\Rightarrow\exists\,\varphi'`$; 2) $`(t,\varphi(t))\in G`$;

3) $`\varphi(t)=x_0+\displaystyle\int_{t_0}^{t}f(s,\varphi(s))ds\;\Big|\;\dfrac{d}{dt}`$ $`\Rightarrow`$ $`\varphi'(t)=f(t,\varphi(t))`$.

> [!WARNING]
> **⟦F-L04P11⟧ En el punto 1 manuscrito la clase de regularidad $`\varphi`$ se lee como $`C^1(G)`$; el superíndice está escrito de forma ilegible.**
>

---
