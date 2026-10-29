---
title: Lección 9
type: transcripción-fuente
lecture: 9
date: 2025-10-30
tags:
- diffeq
- lección
- fuente
- parte-1
---
# Lección 9 — Convergencia uniforme de las aproximaciones de Picard, solución de la ecuación integral, puntos y dominios de unicidad, lema de Gronwall

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Fuentes/Texto/Lec09-es.md`](../../../../diffeq/es/Fuentes/Texto/Lec09-es.md). Edite la fuente, no este archivo.

> [!NOTE]
> **Fuente y numeración**
>
> Archivo `Источники/PDF/Lec09.pdf`, **14 páginas de PDF**. La numeración `## Diapositiva N` y `^sN` sigue las páginas físicas del PDF; los mismos números se usan en `#page=N`.
> El pie de las diapositivas impresas indica «8»: es el contador de diapositivas impresas; las pizarras manuscritas se intercalan entre ellas y no tienen numeración propia, por lo que el contador no coincide con el número de páginas del PDF (14).
> Fecha en la portada: 2025-10-30. Véase también [MANIFEST](<../Manifiesto de fuentes.md>) y [Registro de incidencias](<../../Registro de incidencias.md>).

> [!WARNING]
> **Cómo leer las fórmulas**
>
> La capa de texto del PDF usa fuentes Computer Modern, por lo que los símbolos matemáticos se extraen con distorsiones. Todas las fórmulas marcadas con `⟦F-…⟧` se restauraron a partir del renderizado visual de la página y deben cotejarse con el PDF incrustado. Las pizarras manuscritas se transcribieron a mano.

---

<a id="s1"></a>

## Diapositiva 1 — Ecuaciones diferenciales

*PDF: página 1 de `Lec09.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa.*

lección 9 30 de octubre de 2025

---

<a id="s2"></a>

## Diapositiva 2 — Cita del día:

*PDF: página 2 de `Lec09.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa.*

Pregunta: ¿qué se obtiene al dividir la longitud de la circunferencia de una linterna de calabaza entre su diámetro? Respuesta: ¡pi de calabaza!

---

<a id="s3"></a>

## Diapositiva 3 — Objetivo de la lección:

*PDF: página 3 de `Lec09.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa.*

Terminemos con el tormento del teorema de Picard. Definiremos el punto de unicidad y el dominio de unicidad.

Demostraremos el lema de Gronwall.

---

<a id="s4"></a>

## Diapositiva 4 — §4. Teorema de Picard

*PDF: página 4 de `Lec09.pdf` — los PDF se guardan localmente y no están en el repositorio.*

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

## Diapositiva 5 — Propiedades de las aproximaciones de Picard-3

*PDF: página 5 de `Lec09.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 2. Sistemas de ED / §4. Teorema de Picard. Tipo de página: diapositiva impresa.*

**Lema 2.4.4.** La sucesión $`\{\varphi_m(t)\}`$ converge uniformemente en $`[t_0,t_0+h]`$. En otras palabras, $`\exists\varphi(t)`$ tal que $`\forall t\in[t_0,t_0+h]`$

```math
\varphi_m(t)\rightrightarrows\varphi(t)\quad\text{cuando}\quad m\to\infty.
```

---

<a id="s6"></a>

## Diapositiva 6 — Demostración del lema 2.4.4: la serie funcional (pizarra)

*PDF: página 6 de `Lec09.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**Demostración (lema 2.4.4).** Consideremos la serie funcional $`\varphi_0(t)+\displaystyle\sum_{m=1}^{\infty}[\varphi_m(t)-\varphi_{m-1}(t)]`$.

Observemos que la suma parcial de la serie tiene la forma $`\Sigma_k=\varphi_0(t)+(\varphi_1-\varphi_0)+(\varphi_2-\varphi_1)+\dots+(\varphi_k-\varphi_{k-1})=\varphi_k`$. La serie converge $`\iff`$ converge la sucesión de sumas parciales $`\iff`$ $`\{\varphi_k\}`$ converge.

Apliquemos el criterio de Weierstrass: si $`\sum\limits_{k=0}^{\infty}g_k(t)`$, $`|g_k(t)|\le a_k`$ y $`\sum\limits_{k=0}^{\infty}a_k`$ converge, entonces $`\sum\limits_{k=0}^{\infty}g_k(t)`$ converge.

```math
|g_m(t)|=|\varphi_m(t)-\varphi_{m-1}(t)|\le\frac{M}{L}\frac{[L(t-t_0)]^m}{m!}\le\frac{M}{L}\frac{(Lh)^m}{m!}=:a_m,\quad t\in[t_0,t_0+h]
```

(lema 2.4.3).

---

<a id="s7"></a>

## Diapositiva 7 — Demostración del lema 2.4.4: convergencia uniforme (pizarra)

*PDF: página 7 de `Lec09.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

```math
\sum_{m=1}^{\infty}a_m=\sum_{m=1}^{\infty}\frac{M}{L}\frac{(Lh)^m}{m!}=\frac{M}{L}\sum_{m=1}^{\infty}\frac{(Lh)^m}{m!}<\frac{M}{L}\sum_{m=0}^{\infty}\frac{(Lh)^m}{m!}=\frac{M}{L}e^{Lh}\;\text{— converge.}
```

$`\Rightarrow\sum\limits_{m=1}^{\infty}(\varphi_m(t)-\varphi_{m-1}(t))`$ converge $`\Rightarrow`$ $`\varphi_0(t)+\sum\limits_{m=1}^{\infty}(\varphi_m(t)-\varphi_{m-1}(t))`$ converge $`\Rightarrow`$ $`\{\varphi_m\}`$ converge.

**¡Y todas las convergencias son uniformes!**

---

<a id="s8"></a>

## Diapositiva 8 — Diapositiva 8

*PDF: página 8 de `Lec09.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 2. Sistemas de ED / §4. Teorema de Picard. Tipo de página: diapositiva impresa.*

Manuscrito sobre el lema: $`\{\varphi_m\}`$ converge uniformemente en $`[t_0,t_0+h]`$ $`\Rightarrow`$ $`\exists\varphi(t)`$: $`\varphi_m(t)\rightrightarrows\varphi(t)`$ en $`[t_0,t_0+h]`$, $`m\mapsto\infty`$.

**Lema 2.4.5.** La función $`\varphi(t)`$ es solución de la ecuación integral.

---

<a id="s9"></a>

## Diapositiva 9 — Demostración del lema 2.4.5, puntos 1–3 (pizarra)

*PDF: página 9 de `Lec09.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**Demostración (lema 2.4.5).** 1) $`\varphi_m`$ son continuas, $`\varphi`$ es el límite uniforme $`\Rightarrow`$ $`\varphi`$ es continua ✓.

2) Consideremos $`t\in[t_0,t_0+h]`$: $`(t,\varphi_m(t))\in R`$, cuando $`m\to\infty`$ obtenemos $`(t,\varphi(t))`$; $`R`$ es cerrado $`\Rightarrow`$ $`(t,\varphi(t))\in R\subset G`$ ✓.

3) $`\varphi_{m+1}(t)=x_0+\displaystyle\int_{t_0}^{t}f(s,\varphi_m(s))ds`$; cuando $`m\to\infty`$: $`\varphi(t)=x_0+?`$ Demostremos que $`\displaystyle\int_{t_0}^{t}f(s,\varphi_m(s))ds\to\int_{t_0}^{t}f(s,\varphi(s))ds`$ cuando $`m\to\infty`$.

---

<a id="s10"></a>

## Diapositiva 10 — Final de la demostración del teorema de Picard (pizarra)

*PDF: página 10 de `Lec09.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

Consideremos la diferencia
```math
\left|\int_{t_0}^{t}f(s,\varphi_m(s))ds-\int_{t_0}^{t}f(s,\varphi(s))ds\right|\le\int_{t_0}^{t}\bigl|f(s,\varphi_m(s))-f(s,\varphi(s))\bigr|ds\le\int_{t_0}^{t}L|\varphi_m(s)-\varphi(s)|ds.
```

Aquí $`f\in\mathrm{Lip}_{x,\mathrm{loc}}(G)`$, $`(s,\varphi_m(s))\in R\subset G`$, $`(s,\varphi(s))\in R\subset G`$, $`R`$ es compacto $`\Rightarrow`$ $`|f(s,\varphi_m(s))-f(s,\varphi(s))|\le L|\varphi_m(s)-\varphi(s)|`$.

$`\le L\max\limits_{t\in[t_0,t_0+h]}|\varphi_m(t)-\varphi(t)|\cdot(t-t_0)\le Lh\max|\varphi_m-\varphi|\to0`$ cuando $`m\to\infty`$, pues $`\varphi_m\rightrightarrows\varphi`$.

**¡Y el teorema de Picard queda demostrado!** ☺

> [!WARNING]
> **⟦F-L09P10⟧ La notación matemática de esta página se restauró a partir de la capa de texto distorsionada y puede contener errores; cotéjela con el PDF incrustado.**
>

---

<a id="s11"></a>

## Diapositiva 11 — §5. Teoremas de unicidad

*PDF: página 11 de `Lec09.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 2. Sistemas de ED / §5. Teoremas de unicidad. Tipo de página: diapositiva impresa.*

Consideremos el sistema normal

```math
\frac{dx}{dt}=f(t,x),\qquad G\subset\mathbb{R}^{n+1}_{t,x}
```

**Definición 2.5.1.** Un punto $`(t_0,x_0)`$ es un punto de unicidad si para cualesquiera $`\varphi_1(t)`$, $`\varphi_2(t)`$, soluciones del problema de Cauchy con datos iniciales $`(t_0,x_0)`$, existe un intervalo $`(\alpha,\beta)\ni t_0`$ tal que

```math
\varphi_1(t)\equiv\varphi_2(t)\qquad\forall t\in(\alpha,\beta).
```

**Definición 2.5.2.** $`G`$ se llama dominio de unicidad si $`\forall(t_0,x_0)\in G`$ es un punto de unicidad.

Figura de la diapositiva: dos soluciones en $`(a_1,b_1)`$ y $`(a_2,b_2)`$ que coinciden en $`(\alpha,\beta)\ni t_0`$.

---

<a id="s12"></a>

## Diapositiva 12 — Lema de Gronwall

*PDF: página 12 de `Lec09.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 2. Sistemas de ED / §5. Teoremas de unicidad. Tipo de página: diapositiva impresa.*

**Lema 2.5.1 (de Gronwall).** Sea una función $`u(t)`$ continua en $`(a,b)`$ y supongamos que existen $`t_0\in(a,b)`$ y constantes $`\lambda,\mu\geqslant0`$ tales que
```math
0\leqslant u(t)\leqslant\lambda+\mu\left|\int_{t_0}^{t}u(s)ds\right|.
```

Entonces se cumple la estimación
```math
u(t)\leqslant\lambda e^{\mu|t-t_0|}.
```

---

<a id="s13"></a>

## Diapositiva 13 — Demostración del lema de Gronwall 2.5.1, caso t ≥ t0 (pizarra)

*PDF: página 13 de `Lec09.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**Demostración (lema 2.5.1).** Para no complicarnos con los valores absolutos, consideremos $`t\ge t_0`$, es decir, $`t\in[t_0,b)`$:
```math
0\le u(t)\le\lambda+\mu\int_{t_0}^{t}u(s)ds=:\mathcal{F}(t).
```

$`\displaystyle\int_{t_0}^{t}u(s)ds=U(t)-U(t_0)`$, $`U'(t)=u(t)`$; $`\mathcal{F}\in C^1`$ (continuamente derivable).

$`\mathcal{F}'(t)=\mu\left(\displaystyle\int_{t_0}^{t}u(s)ds\right)'=\mu\,u(t)\le\mu\,\mathcal{F}(t)`$ $`\Rightarrow`$ $`\mathcal{F}'(t)-\mu\mathcal{F}(t)\le0`$ $`\big|\cdot e^{-\mu(t-t_0)}`$:
```math
e^{-\mu(t-t_0)}\bigl(\mathcal{F}'(t)-\mu\mathcal{F}(t)\bigr)=\frac{d}{dt}\left(e^{-\mu(t-t_0)}\mathcal{F}(t)\right)\le0.
```

Conclusión profunda: ¡la función $`e^{-\mu(t-t_0)}\mathcal{F}(t)`$ es no creciente!

---

<a id="s14"></a>

## Diapositiva 14 — Final de la demostración del lema de Gronwall y corolario (pizarra)

*PDF: página 14 de `Lec09.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

Como $`t\ge t_0`$, por ser $`e^{-\mu(t-t_0)}\mathcal{F}(t)\le e^{-\mu(t_0-t_0)}\mathcal{F}(t_0)=\mathcal{F}(t_0)`$ no creciente $`\Rightarrow`$ $`\mathcal{F}(t)\le e^{\mu(t-t_0)}\mathcal{F}(t_0)`$; $`\mathcal{F}(t_0)=\lambda`$ por la definición de $`\Rightarrow`$ $`\mathcal{F}(t)\le\lambda e^{\mu(t-t_0)}`$.

Recordemos que $`0\le u(t)\le\mathcal{F}(t)\le\lambda e^{\mu(t-t_0)}`$.

El caso $`t\le t_0`$ se trata de manera análoga.

**Corolario.** $`\lambda=0`$, $`0\le u(t)\le\mu\left|\displaystyle\int_{t_0}^{t}u(s)ds\right|`$ $`\Rightarrow`$ $`u(t)\equiv0`$.

> [!WARNING]
> **⟦F-L09P14⟧ La notación matemática de esta página se restauró a partir de la capa de texto distorsionada y puede contener errores; cotéjela con el PDF incrustado.**
>

---
