---
title: Lección 11 (parte 2)
type: transcripción-fuente
lecture: 11
date: 2025-11-13
tags:
- diffeq
- lección
- fuente
- parte-2
---
# Lección 11 (parte 2) — ED lineales de orden superior: definiciones, teorema de existencia y unicidad

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Fuentes/Texto/Lec11b-es.md`](../../../../diffeq/es/Fuentes/Texto/Lec11b-es.md). Edite la fuente, no este archivo.

> [!NOTE]
> **Fuente y numeración**
>
> Archivo `Источники/PDF/Lec11b.pdf` (nombre original `ode25_26_lecture_11_part2_notes.pdf`), **11 páginas de PDF**. La numeración `## Diapositiva N` y `^sN` sigue las páginas físicas del PDF; los mismos números se usan en `#page=N`.
> 7 diapositivas impresas (contador `k / 7`), 4 pizarras manuscritas (páginas 6, 9–11). La primera parte de la lección 11 es [Lec11a-es](Lec11a-es.md).
> Fecha en la portada: 13 de noviembre de 2025. Véase también [MANIFEST](<../Manifiesto de fuentes.md>) y [Registro de incidencias](<../../Registro de incidencias.md>).

---

<a id="s1"></a>

## Diapositiva 1 — Ecuaciones diferenciales

*PDF: página 1 de `Lec11b.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa (portada), 1 / 7.*

Ecuaciones diferenciales. Lección 11 (parte 2). 13 de noviembre de 2025. © D. E. Apushkinskaya (RUDN).

---

<a id="s2"></a>

## Diapositiva 2 — Cita del día:

*PDF: página 2 de `Lec11b.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa, 2 / 7.*

El mismo texto que en [Lec11a, diapositiva 2](Lec11a-es.md#s2): MÉTODOS TÍPICOS DE DEMOSTRACIÓN - 3 (demostración por arrullo; demostración de los antiguos hindúes: un dibujo y la leyenda «¡MIRA!»; demostración al estilo de Terence Tao: «Teorema 3.3.8. Demostración: véase el ejercicio 3.4.2. Ejercicio 3.4.2: Demuestre el teorema 3.3.8.»).

---

<a id="s3"></a>

## Diapositiva 3 — Objetivo de la lección:

*PDF: página 3 de `Lec11b.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa, 3 / 7.*

Demostraremos el teorema de existencia y unicidad para una EDL-$`n`$.

---

<a id="s4"></a>

## Diapositiva 4 — Cap. 3. ED lineales de orden superior

*PDF: página 4 de `Lec11b.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa (título del capítulo), 4 / 7.*

Cap. 3. ED lineales de orden superior

---

<a id="s5"></a>

## Diapositiva 5 — §1. Teorema de existencia y unicidad. La EDL-n y su solución

*PDF: página 5 de `Lec11b.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Cap. 3. ED lineales de orden superior / §1. Teorema de existencia y unicidad. Tipo de página: diapositiva impresa, 5 / 7.*

**Definición 3.1.1** Se llama ED lineal de orden $`n`$ (EDL-$`n`$) a una expresión

```math
x^{(n)}(t) + p_1(t)x^{(n-1)}(t) + \dots + p_n(t)x(t) = q(t),
```

donde $`p_1(t), \dots, p_n(t) \in C([a, b])`$ son funciones dadas.

**Definición 3.1.2** Una función $`\varphi(t)`$ se llama solución de la EDL-$`n`$ en $`(\alpha, \beta)`$ si

1. $`\varphi \in C^n((\alpha, \beta))`$,
2. $`\varphi^{(n)}(t) + p_1(t)\varphi^{(n-1)}(t) + \dots + p_n(t)\varphi(t) \equiv q(t)`$, $`\quad \forall t \in (\alpha, \beta)`$,
3. $`(t, \varphi(t)) \in G = (\alpha, \beta) \times \mathbb{R}`$.

> [!WARNING]
> **⟦M-L11bP05⟧ Los coeficientes se dan en el segmento $`[a,b]`$ y la solución en $`(\alpha,\beta)`$, mientras que el teorema 3.1.1 ([diapositiva 8](#s8)) y la pizarra ([diapositiva 11](#s11)) usan el intervalo $`(a,b)`$; la definición no dice nada sobre la continuidad de $`q(t)`$, aunque en la [diapositiva 11](#s11) se usa $`Q \in C((a,b))`$. Se transcribe como en la diapositiva.**
>

---

<a id="s6"></a>

## Diapositiva 6 — Ejemplo y observación sobre el dominio G

*PDF: página 6 de `Lec11b.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

**Ejemplo** $`x''' + (t^2+1)\,x' = 2\sin t \;\Rightarrow\;`$ EDL-3
$`q(t) = 2\sin t`$
$`p_1(t) = 0`$, $`p_2(t) = t^2+1`$, $`p_3(t) = 0`$

**Obs.**

EDO: $`(t,\varphi(t)) \in G \subset \mathbb{R}^2`$

EDL-$`n`$: $`G = (\alpha,\beta)\times\mathbb{R} \subset \mathbb{R}^2`$

**Figura:** ![Lec11b_s06_fig1.png](../../../../diffeq/Источники/Рисунки/Lec11b_s06_fig1.png)
*(a la izquierda, un dominio arbitrario $`G`$ en el plano $`(t, x(t))`$; a la derecha, una franja vertical sombreada $`G`$ entre $`t=\alpha`$ y $`t=\beta`$)*

---

<a id="s7"></a>

## Diapositiva 7 — Solución del problema de Cauchy para una EDL-n

*PDF: página 7 de `Lec11b.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Cap. 3 / §1. Teorema de existencia y unicidad. Tipo de página: diapositiva impresa, 6 / 7, con una anotación manuscrita (las palabras «$`n`$ números» están rodeadas en rojo y encima hay un «!»).*

Fijemos $`t_0 \in (a, b)`$ y $`n`$ números $`x_0, x_0', \dots, x_0^{(n-1)}`$.

**Definición 3.1.3** Se llama solución del problema de Cauchy para la EDL-$`n`$ con datos iniciales $`(t_0, x_0, x_0', \dots, x_0^{(n-1)})`$ a una solución $`\varphi(t)`$ tal que

```math
\begin{aligned}
\varphi(t_0) &= x_0,\\
\varphi'(t_0) &= x_0',\\
&\ \,\vdots\\
\varphi^{(n-1)}(t_0) &= x_0^{(n_1)}.
\end{aligned}
```

> [!WARNING]
> **⟦T-L11bP07⟧ En la última línea de la diapositiva aparece $`x_0^{(n_1)}`$; por el sentido (y por la primera línea de la diapositiva) es $`x_0^{(n-1)}`$. Se transcribe como en la diapositiva.**
>

---

<a id="s8"></a>

## Diapositiva 8 — Teorema de existencia y unicidad para una EDL-n

*PDF: página 8 de `Lec11b.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Cap. 3 / §1. Teorema de existencia y unicidad. Tipo de página: diapositiva impresa, 7 / 7.*

**Teorema 3.1.1**

1. $`\forall (t_0, x_0, x_0', \dots, x_0^{(n-1)}) \in (a, b) \times \mathbb{R}^n`$ existe una solución del problema de Cauchy definida en $`(a, b)`$;
2. Dos soluciones del problema de Cauchy con los mismos datos iniciales coinciden.

---

<a id="s9"></a>

## Diapositiva 9 — Demostración del teorema 3.1.1: reducción a un sistema

*PDF: página 9 de `Lec11b.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

Dem.: ① $`\quad x^{(n)} + p_1(t)x^{(n-1)} + \dots + p_n(t)x = q(t) \quad (*)`$

```math
y = \begin{pmatrix} y_1 \\ \vdots \\ y_n \end{pmatrix}
\qquad
\begin{cases}
\dfrac{dy_1}{dt} = y_2\\[2mm]
\dfrac{dy_2}{dt} = y_3\\
\quad\vdots\\
\dfrac{dy_{n-1}}{dt} = y_n\\[2mm]
\dfrac{dy_n}{dt} = -p_n(t)\,y_1 - \dots - p_n(t)\,y_n + q(t)
\end{cases}
```

> [!WARNING]
> **⟦T-L11bP09⟧ En la última ecuación del sistema el coeficiente de $`y_n`$ está escrito como $`p_n(t)`$; según la última fila de la matriz $`\mathbb{P}(t)`$ de abajo ($`-p_n,\ -p_{n-1},\ \dots,\ -p_1`$) debería ser $`-p_1(t)\,y_n`$. Se transcribe como en la pizarra.**
>

$`(**)\quad \dfrac{dy}{dt} = \mathbb{P}(t)\,y + \mathbb{Q}(t)`$, donde

```math
\mathbb{P}(t) = \begin{pmatrix} 0 & 1 & 0 & \dots & 0\\ 0 & 0 & 1 & & \\ \vdots & \vdots & & \ddots & \\ 0 & & & & 1\\ -p_n & -p_{n-1} & & \dots & -p_1 \end{pmatrix}
\qquad
\mathbb{Q}(t) = \begin{pmatrix} 0\\ \vdots\\ 0\\ q(t) \end{pmatrix}
```

---

<a id="s10"></a>

## Diapositiva 10 — Demostración del teorema 3.1.1: equivalencia y condiciones de los teoremas

*PDF: página 10 de `Lec11b.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

② $`x(t)`$ es solución de la ecuación $`(*)`$ $`\Rightarrow`$ $`y(t) = \begin{pmatrix} x(t)\\ x'(t)\\ \vdots\\ x^{(n-1)}(t)\end{pmatrix}`$ es solución del sistema $`(**)`$

$`Y(t) = \begin{pmatrix} y_1(t)\\ \vdots\\ y_n(t)\end{pmatrix}`$ es solución del sistema $`(**)`$ $`\Rightarrow`$ $`\begin{aligned} x(t) &= y_1(t)\\ x'(t) &= y_2(t)\\ &\ \,\vdots\\ x^{(n-1)}(t) &= y_n(t)\end{aligned}`$

$`\Downarrow`$

$`x(t) = y_1(t)`$ es solución de la ecuación $`(*)`$

---

<a id="s11"></a>

## Diapositiva 11 — Demostración del teorema 3.1.1: comprobación de las condiciones

*PDF: página 11 de `Lec11b.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

③ Comprobemos que el sistema $`(**)`$ cumple las condiciones del teorema de Picard y del teorema de unicidad para sistemas

```math
\frac{dy}{dt} = \mathbb{P}(t)\cdot y + \mathbb{Q}(t)
```

$`\mathbb{P}, \mathbb{Q} \in C((a,b)) \Rightarrow f(t,y) = \mathbb{P}(t)\,y + \mathbb{Q}(t) \Rightarrow`$
$`\Rightarrow f(t,y) \in C((a,b)\times\mathbb{R}^n)`$

$`\left.\begin{array}{l}\dfrac{dy}{dt} = f(t,y)\\ f\in C(G)\end{array}\right\} \Rightarrow \exists`$ una solución del problema de Cauchy

$`\dfrac{\partial f}{\partial y} = \mathbb{P}(t) \in C(G) \Rightarrow`$ se cumple la condición del teorema de unicidad para sistemas ∎
