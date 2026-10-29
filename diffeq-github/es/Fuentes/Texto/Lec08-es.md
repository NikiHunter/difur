---
title: Lección 8
type: transcripción-fuente
lecture: 8
date: 2025-10-23
tags:
- diffeq
- lección
- fuente
- parte-1
---
# Lección 8 — Teorema de Picard: ecuación integral equivalente, aproximaciones de Picard, estimaciones factoriales

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Fuentes/Texto/Lec08-es.md`](../../../../diffeq/es/Fuentes/Texto/Lec08-es.md). Edite la fuente, no este archivo.

> [!NOTE]
> **Fuente y numeración**
>
> Archivo `Источники/PDF/Lec08.pdf`, **13 páginas de PDF**. La numeración `## Diapositiva N` y `^sN` sigue las páginas físicas del PDF; los mismos números se usan en `#page=N`.
> El pie de las diapositivas impresas indica «7»: es el contador de diapositivas impresas; las pizarras manuscritas se intercalan entre ellas y no tienen numeración propia, por lo que el contador no coincide con el número de páginas del PDF (13).
> Fecha en la portada: 2025-10-23. Véase también [MANIFEST](<../Manifiesto de fuentes.md>) y [Registro de incidencias](<../../Registro de incidencias.md>).

> [!WARNING]
> **Cómo leer las fórmulas**
>
> La capa de texto del PDF usa fuentes Computer Modern, por lo que los símbolos matemáticos se extraen con distorsiones. Todas las fórmulas marcadas con `⟦F-…⟧` se restauraron a partir del renderizado visual de la página y deben cotejarse con el PDF incrustado. Las pizarras manuscritas se transcribieron a mano.

---

<a id="s1"></a>

## Diapositiva 1 — Ecuaciones diferenciales

*PDF: página 1 de `Lec08.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa.*

lección 8 23 de octubre de 2025

---

<a id="s2"></a>

## Diapositiva 2 — Cita del día:

*PDF: página 2 de `Lec08.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa.*

**MÉTODOS TÍPICOS DE DEMOSTRACIÓN**

**Demostración por intimidación:** «Como es fácil ver, [fórmula paródica] para $`[H]W\setminus\ldots`$».

> [!WARNING]
> **⟦F-L08P02⟧ La fórmula humorística de la cita está compuesta con fuentes matemáticas poco comunes (CM/MSAM) y no puede restaurarse a partir de la capa de texto. Abajo se da la salida literal del extractor; la forma exacta puede verse en el PDF incrustado.**
>

```text
\left| ⊕  \in _S
K\mathbb{F}\alpha (^i) ^i \in U
||| \preceq \preceq ^1 при [H]W \setminus \mathbb{F}\alpha (\mathbb{N}) \not= .
```

**Demostración por ofuscación:** Este enunciado es una reformulación de la proposición 5.3.18, que se deduce del teorema 7.1.24, basado en el lema 2.4.14, que es consecuencia del teorema 7.1.24 y de la proposición 5.3.18.

**Demostración por autoridad:** Evidente.

---

<a id="s3"></a>

## Diapositiva 3 — Objetivo de la lección:

*PDF: página 3 de `Lec08.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa.*

Enunciaremos el teorema de Picard y empezaremos a demostrarlo.

---

<a id="s4"></a>

## Diapositiva 4 — §4. Teorema de Picard

*PDF: página 4 de `Lec08.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 2. Sistemas de ED / §4. Teorema de Picard. Tipo de página: diapositiva impresa.*

```math
\frac{dx}{dt}=f(t,x),\qquad f:G\subset\mathbb{R}^{n+1}_{t,x}\to\mathbb{R}^n
```

**Teorema 2.4.1 (de Picard).** Sean $`f\in C(G)`$, $`f\in\mathrm{Lip}_{x,\mathrm{loc}}(G)`$.

Entonces para $`\forall(t_0,x_0)\in G`$ existe una solución del problema de Cauchy para el sistema normal

```math
\frac{dx}{dt}=f(t,x)
```

con datos iniciales $`(t_0,x_0)`$.

---

<a id="s5"></a>

## Diapositiva 5 — Ecuaciones integrales equivalentes

*PDF: página 5 de `Lec08.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 2. Sistemas de ED / §4. Teorema de Picard. Tipo de página: diapositiva impresa.*

**Lema 2.4.1 (de las ecuaciones integrales equivalentes).** $`\varphi(t)`$ es solución del problema de Cauchy para el sistema normal
```math
\frac{dx}{dt}=f(t,x)
```
con datos iniciales $`(t_0,x_0)`$ $`\Longleftrightarrow`$ $`\varphi(t)`$ es solución de la ecuación integral
```math
\varphi(t)=x_0+\int_{t_0}^{t}f(s,\varphi(s))ds.
```

---

<a id="s6"></a>

## Diapositiva 6 — Demostración del teorema de Picard: el rectángulo y h (pizarra)

*PDF: página 6 de `Lec08.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**Figura (extraída):** ![Lec08_с06_прямоугольник_R.png](../../../../diffeq/Источники/Рисунки/Lec08_с06_прямоугольник_R.png)

**Demostración (teorema de Picard).** $`G`$ es un conjunto abierto $`\Rightarrow`$ $`\exists\,a,b>0`$: $`R=\{(t,x):|t-t_0|<a,\;|x-x_0|<b\}\subset G`$ (figura: $`R`$ dentro de $`G`$ con el punto $`(t_0,x_0)`$).

Por construcción $`R`$ es cerrado y acotado $`\Rightarrow`$ $`R`$ es compacto. $`f\in C(G)`$ por hipótesis $`\Rightarrow`$ $`\exists\,M>0`$: $`\max\limits_{(t,x)\in R}|f(t,x)|\le M`$.

$`\Rightarrow`$ $`\exists\,h:=\min\left\{a,\dfrac{b}{M}\right\}`$ $`\Rightarrow`$ $`[t_0-h,t_0+h]`$ es un intervalo de Peano. Más exactamente, trabajaremos con $`[t_0,t_0+h]`$.

---

<a id="s7"></a>

## Diapositiva 7 — Aproximaciones de Picard (pizarra)

*PDF: página 7 de `Lec08.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

Construimos la sucesión de aproximaciones de Picard $`\varphi_0(t),\varphi_1(t),\varphi_2(t),\dots,\varphi_m(t),\dots`$
```math
\varphi_0(t)\equiv x_0,\qquad\varphi_{m+1}(t):=x_0+\int_{t_0}^{t}f(s,\varphi_m(s))ds,\quad\forall m\ge0,\quad\forall t\in[t_0,t_0+h].
```

$`\Rightarrow\exists\,\{\varphi_m(t)\}`$, $`m\ge0`$.

---

<a id="s8"></a>

## Diapositiva 8 — Propiedades de las aproximaciones de Picard-1

*PDF: página 8 de `Lec08.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 2. Sistemas de ED / §4. Teorema de Picard. Tipo de página: diapositiva impresa.*

**Lema 2.4.2.** Todas las aproximaciones de Picard $`\varphi_m`$ están definidas y son continuas en $`[t_0,t_0+h]`$ y

```math
(t,\varphi_m(t))\in R,\qquad\forall m\geqslant0,\qquad\forall t\in[t_0,t_0+h].
```

---

<a id="s9"></a>

## Diapositiva 9 — Demostración del lema 2.4.2, inducción (pizarra)

*PDF: página 9 de `Lec08.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**Demostración (lema 2.4.2)**: inducción matemática sobre $`m`$. **Base:** $`m=0`$: $`\varphi_0(t)\equiv x_0`$ es una función constante, continua y definida en todo $`R`$; $`(t_0,\varphi(t_0))=(t_0,x_0)\in R`$ ✓.

**Hipótesis de inducción:** el enunciado del lema se cumple para $`\varphi_0,\varphi_1,\varphi_2,\dots,\varphi_m`$.

**Paso de inducción:** $`m\mapsto m+1`$: $`\varphi_{m+1}(t)=x_0+\displaystyle\int_{t_0}^{t}f(s,\varphi_m(s))ds`$. $`(s,\varphi_m(s))\in R\subset G`$ $`\Rightarrow`$ $`f(s,\varphi_m(s))`$ está definida; $`\varphi_m`$ es continua $`\Rightarrow`$ $`f(s,\varphi_m(s))`$ es continua $`\Rightarrow`$ la integral está definida y es continua $`\Rightarrow`$ $`\varphi_{m+1}`$ está definida y es continua. Queda comprobar $`(t,\varphi_{m+1}(t))\in R=\{(t,x)\in G:|t-t_0|<a,\;|x-x_0|<b\}`$ (en la pizarra hay un signo «?»).

---

<a id="s10"></a>

## Diapositiva 10 — Demostración del lema 2.4.2, la estimación (pizarra)

*PDF: página 10 de `Lec08.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

$`t\in[t_0,t_0+h]`$ $`\Rightarrow`$ $`|t-t_0|<h\le a`$.
```math
|\varphi_{m+1}(t)-x_0|=\left|\int_{t_0}^{t}f(s,\varphi_m(s))ds\right|\le\int_{t_0}^{t}\underbrace{|f(s,\varphi_m(s))|}_{\le M}ds\le\int_{t_0}^{t}M\,ds=M|t-t_0|\le M\cdot h\le b
```

por la elección de $`h`$, $`t\in[t_0,t_0+h]`$. Así, $`(t,\varphi_{m+1}(t))\in R`$ ✓.

> [!WARNING]
> **⟦F-L08P10⟧ La notación matemática de esta página se restauró a partir de la capa de texto distorsionada y puede contener errores; cotéjela con el PDF incrustado.**
>

---

<a id="s11"></a>

## Diapositiva 11 — Propiedades de las aproximaciones de Picard-2

*PDF: página 11 de `Lec08.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 2. Sistemas de ED / §4. Teorema de Picard. Tipo de página: diapositiva impresa.*

**Lema 2.4.3.** Para todo $`m=0,1,\dots`$ se cumple la estimación

```math
|\varphi_{m+1}(t)-\varphi_m(t)|\leqslant\frac ML\frac{[L(t-t_0)]^{m+1}}{(m+1)!}\qquad\forall t\in[t_0,t_0+h].
```

---

<a id="s12"></a>

## Diapositiva 12 — Demostración del lema 2.4.3, base y paso (pizarra)

*PDF: página 12 de `Lec08.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**Demostración (lema 2.4.3)**: inducción matemática sobre $`m`$. **Base** $`m=0`$: $`\varphi_0(t)\equiv x_0`$, $`\varphi_1(t)=x_0+\displaystyle\int_{t_0}^{t}f(s,\varphi_0(s))ds`$;
```math
|\varphi_1(t)-\varphi_0(t)|=\left|\int_{t_0}^{t}f(s,\varphi_0(s))ds\right|<M(t-t_0)=\frac{M\cdot L(t-t_0)}{L\cdot1!}\;\checkmark
```

**Hipótesis de inducción:** la estimación se cumple para $`0,1,\dots,m-1`$. **Paso de inducción:** $`m-1\mapsto m`$:
```math
|\varphi_{m+1}(t)-\varphi_m(t)|=\left|\int_{t_0}^{t}f(s,\varphi_m(s))ds-\int_{t_0}^{t}f(s,\varphi_{m-1}(s))ds\right|\le\int_{t_0}^{t}\bigl|f(s,\varphi_m(s))-f(s,\varphi_{m-1}(s))\bigr|ds.
```

$`f\in\mathrm{Lip}_{x,\mathrm{loc}}(G)`$, $`(s,\varphi_m(s))\in R\subset G`$, $`(s,\varphi_{m-1}(s))\in R\subset G`$, $`R`$ es compacto $`\Rightarrow`$ $`f\in\mathrm{Lip}_x(K)`$ $`\Rightarrow`$ $`\bigl|f(s,\varphi_m(s))-f(s,\varphi_{m-1}(s))\bigr|\le L|\varphi_m(s)-\varphi_{m-1}(s)|`$.

> [!WARNING]
> **⟦F-L08P12⟧ La notación matemática de esta página se restauró a partir de la capa de texto distorsionada y puede contener errores; cotéjela con el PDF incrustado.**
>

---

<a id="s13"></a>

## Diapositiva 13 — Demostración del lema 2.4.3, la estimación factorial (pizarra)

*PDF: página 13 de `Lec08.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

$`\le\displaystyle\int_{t_0}^{t}L|\varphi_m(s)-\varphi_{m-1}(s)|ds`$. Por la hipótesis de inducción $`|\varphi_m(s)-\varphi_{m-1}(s)|\le\dfrac{M}{L}\dfrac{[L(s-t_0)]^m}{m!}`$, por lo tanto
```math
\le\int_{t_0}^{t}L\cdot\frac{M}{L}\frac{[L(s-t_0)]^m}{m!}ds=\frac{M}{L}\cdot\frac{L^{m+1}}{m!}\int_{t_0}^{t}(s-t_0)^m ds=\frac{M}{L}\cdot\frac{L^{m+1}(t-t_0)^{m+1}}{(m+1)!}.
```

---
