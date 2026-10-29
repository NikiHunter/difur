---
title: Lección 5
type: transcripción-fuente
lecture: 5
date: 2025-10-02
tags:
- diffeq
- lección
- fuente
- parte-1
---
# Lección 5 — Poligonales de Euler, acotación uniforme y equicontinuidad, Arzelà–Ascoli, final de la demostración del teorema de Peano

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Fuentes/Texto/Lec05-es.md`](../../../../diffeq/es/Fuentes/Texto/Lec05-es.md). Edite la fuente, no este archivo.

> [!NOTE]
> **Fuente y numeración**
>
> Archivo `Источники/PDF/Lec05.pdf`, **18 páginas de PDF**. La numeración `## Diapositiva N` y `^sN` sigue las páginas físicas del PDF; los mismos números se usan en `#page=N`.
> El pie de las diapositivas impresas indica «10»: es el contador de diapositivas impresas; las pizarras manuscritas se intercalan entre ellas y no tienen numeración propia, por lo que el contador no coincide con el número de páginas del PDF (18).
> Fecha en la portada: 2025-10-02. Véase también [MANIFEST](<../Manifiesto de fuentes.md>) y [Registro de incidencias](<../../Registro de incidencias.md>).

> [!WARNING]
> **Cómo leer las fórmulas**
>
> La capa de texto del PDF usa fuentes Computer Modern, por lo que los símbolos matemáticos se extraen con distorsiones. Todas las fórmulas marcadas con `⟦F-…⟧` se restauraron a partir del renderizado visual de la página y deben cotejarse con el PDF incrustado. Las pizarras manuscritas se transcribieron a mano.

---

<a id="s1"></a>

## Diapositiva 1 — Ecuaciones diferenciales

*PDF: página 1 de `Lec05.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa.*

lección 5 2 de octubre de 2025

---

<a id="s2"></a>

## Diapositiva 2 — Cita del día:

*PDF: página 2 de `Lec05.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 1. EDO de primer orden. Tipo de página: diapositiva impresa.*

Todo se puede explicar, pero no a todo el mundo

---

<a id="s3"></a>

## Diapositiva 3 — Objetivo de la lección:

*PDF: página 3 de `Lec05.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 1. EDO de primer orden. Tipo de página: diapositiva impresa.*

Sigamos sufriendo con la demostración del teorema de Peano.

---

<a id="s4"></a>

## Diapositiva 4 — §4. Teorema de Peano

*PDF: página 4 de `Lec05.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 1. EDO de primer orden / §4. Teorema de Peano. Tipo de página: diapositiva impresa.*

```math
\frac{dx}{dt}=f(t,x),\qquad f\in C(G),\qquad G\subset\mathbb{R}^2_{t,x} \qquad (1.4.1)
```

**Teorema 1.4.1 (teorema de Peano).** Sea $`f\in C(G)`$. Entonces $`\forall(t_0,x_0)\in G`$ existe una solución del problema de Cauchy con datos iniciales $`(t_0,x_0)`$.

---

<a id="s5"></a>

## Diapositiva 5 — Demostración del teorema de Peano, paso 1: el rectángulo (pizarra)

*PDF: página 5 de `Lec05.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**Figura (extraída):** ![Lec05_с05_прямоугольник_R.png](../../../../diffeq/Источники/Рисунки/Lec05_с05_прямоугольник_R.png)

**Demostración (teorema de Peano, teorema 1.4.1).** Ahora nos basta con demostrar que $`\exists`$ una solución de la ecuación integral $`\varphi(t)=x_0+\displaystyle\int_{t_0}^{t}f(s,\varphi(s))ds`$.

1) Construimos en $`G`$ un rectángulo $`R=\{(t,x):|t-t_0|\le a,\;|x-x_0|\le b\}`$; $`a,b`$ se elige de modo que $`R\subset G`$. Figura: el rectángulo $`R`$ con el punto $`(t_0,x_0)`$ dentro.

$`R`$ siempre puede construirse, pues $`G`$ es un dominio. $`R`$ es un conjunto cerrado y acotado $`\Rightarrow`$ $`R`$ es compacto.

---

<a id="s6"></a>

## Diapositiva 6 — Demostración del teorema de Peano, pasos 2–3: M, h y la poligonal de Euler (pizarra)

*PDF: página 6 de `Lec05.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**Figura (extraída):** ![Lec05_с06_ломаная_Эйлера.png](../../../../diffeq/Источники/Рисунки/Lec05_с06_ломаная_Эйлера.png)

$`R\subset G`$, $`R`$ es compacto, $`f\in C(G)`$ $`\Rightarrow`$ $`f\in C(R)`$ y $`f`$ alcanza en $`R`$ sus valores máximo y mínimo.

2) $`M:=\max\limits_{(t,x)\in R}|f(t,x)|`$, $`h:=\min\left\{a,\dfrac{b}{M}\right\}`$.

Demostremos que la solución de la ecuación integral existe en $`[t_0,t_0+h]`$.

3) Consideremos la partición $`[t_0,t_0+h]`$ ($`t_0<t_1<t_2<\dots<t_k=t_0+h`$) y construyamos la poligonal de Euler. Figura: una poligonal amarilla con nodos $`t_0,t_1,t_2,t_k`$.

---

<a id="s7"></a>

## Diapositiva 7 — Poligonal de Euler

*PDF: página 7 de `Lec05.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 1. EDO de primer orden / §4. Teorema de Peano. Tipo de página: diapositiva impresa.*

```math
g(t)=\begin{cases}x_0+f(t_0,x_0)(t-t_0),&t\in[t_0,t_1],\\ g(t_1)+f(t_1,g(t_1))(t-t_1),&t\in[t_1,t_2],\\ \dots\ \dots\ \dots\ \dots\\ g(t_m)+f(t_m,g(t_m))(t-t_m),&t\in[t_m,t_{m+1}].\end{cases}
```

Convenimos en que $`g'(t_0)=f(t_0,x_0)`$, $`g'(t_k)=f(t_k,g(t_k))`$.

Hemos definido la función $`g'(t)`$. Por supuesto, no será continua (tendrá discontinuidades en los puntos $`t_0,t_1,\ldots`$).

---

<a id="s8"></a>

## Diapositiva 8 — Poligonal de Euler

*PDF: página 8 de `Lec05.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 1. EDO de primer orden / §4. Teorema de Peano. Tipo de página: diapositiva impresa.*

```math
R:=\{(t,x):|t-t_0|\leqslant a,\ |x-x_0|\leqslant b\}\subset G
```

$`R`$ es un conjunto cerrado y acotado. $`f\in C(G)\Rightarrow f\in C(R)`$.

Denotemos $`\max\limits_R|f(t,x)|=M`$ y $`h=\min\{a,\frac bm\}`$.

**Lema 1.4.2.** Sea $`t_0<t_1<\dots<t_k=t_0+h`$. Entonces la poligonal de Euler $`g(t)`$ tiene las propiedades siguientes:

1. $`g(t)`$ está definida en $`[t_0,t_0+h]`$;
2. $`(t,g(t))\in R`$, $`t\in[t_0,t_0+h]`$;
3. $`g(t)=x_0+\displaystyle\int_{t_0}^{t}g'(s)ds`$, $`t\in[t_0,t_0+h]`$.

> [!WARNING]
> **⟦S-L05P08⟧ En la diapositiva impresa el denominador de $`h=\min\{a,b/m\}`$ lleva una $`m`$ minúscula, mientras que arriba se define $`M=\max_R|f|`$; en la pizarra de la lección 5 (diapositiva 6) aparece $`h=\min\{a,b/M\}`$. Probablemente es una errata de la fuente.**
>

---

<a id="s9"></a>

## Diapositiva 9 — Demostración del lema 1.4.2, base de la inducción (pizarra)

*PDF: página 9 de `Lec05.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**Demostración (lema 1.4.2).** Demostraremos el lema para $`[t_0,t_m]`$, $`m=1,2,\dots,k-1`$, y después haremos inducción sobre $`m`$.

**Base:** $`m=1`$, $`[t_0,t_1]`$ $`\Rightarrow`$ en $`[t_0,t_1]`$ $`g(t)=x_0+f(t_0,x_0)(t-t_0)`$.

1) $`g(t)`$ está definida ✓.

2) $`g'(t)=f(t_0,x_0)`$, $`t\in[t_0,t_1]`$; $`x_0+\displaystyle\int_{t_0}^{t}g'(s)ds=x_0+\int_{t_0}^{t}f(t_0,x_0)ds=x_0+f(t_0,x_0)(t-t_0)=g(t)`$ ✓.

3) $`(t_0,x_0)\in R`$ $`\Rightarrow`$ $`|f(t_0,x_0)|\le M`$; $`|g(t)-x_0|=\left|\displaystyle\int_{t_0}^{t}g'(s)ds\right|=\left|\int_{t_0}^{t}f(t_0,x_0)ds\right|\le|f(t_0,x_0)|\cdot|t-t_0|\le Mh\le M\dfrac{b}{M}=b`$. Junto con $`|t-t_0|\le h\le a`$ esto da $`(t,g(t))\in R`$ ✓. Es decir, la base de la inducción ($`m=1`$) está comprobada.

> [!WARNING]
> **⟦F-L05P09⟧ La notación matemática de esta página se restauró a partir de la capa de texto distorsionada y puede contener errores; cotéjela con el PDF incrustado.**
>

---

<a id="s10"></a>

## Diapositiva 10 — Demostración del lema 1.4.2, paso de inducción (pizarra)

*PDF: página 10 de `Lec05.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**Hipótesis de inducción:** los tres enunciados del lema están demostrados en los intervalos $`[t_0,t_m]`$.

**Paso de inducción:** $`[t_0,t_m]\mapsto[t_0,t_{m+1}]`$. $`(t_m,g(t_m))\in R\subset G`$; $`g'(t)=f(t_m,g(t_m))`$ $`\forall t\in[t_m,t_{m+1}]`$; el punto 3 se demuestra igual que la base.

2) $`(t,g(t))`$: $`|t-t_0|\le h\le a`$; $`|g(t)-x_0|=\left|\displaystyle\int_{t_0}^{t}g'(s)ds\right|`$. En $`[t_0,t]`$ para $`t\in[t_0,t_{m+1}]`$ la función $`g'(s)`$ es constante a trozos y toma los valores $`f(t_0,x_0)`$, $`f(t_1,g(t_1))`$, …, $`f(t_m,g(t_m))`$, todos $`\in R`$. Por tanto $`\displaystyle\int_{t_0}^{t}g'(s)ds\le M(t-t_0)\le Mh\le b`$ $`\Rightarrow`$ $`(t,g(t))\in R`$.

> [!WARNING]
> **⟦F-L05P10⟧ La notación matemática de esta página se restauró a partir de la capa de texto distorsionada y puede contener errores; cotéjela con el PDF incrustado.**
>

---

<a id="s11"></a>

## Diapositiva 11 — Poligonal de Euler

*PDF: página 11 de `Lec05.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 1. EDO de primer orden / §4. Teorema de Peano. Tipo de página: diapositiva impresa.*

**Lema 1.4.3.** Sea $`\forall\varepsilon>0`$ $`\exists\delta>0`$ tal que para una partición

```math
t_0<t_1<\dots<t_k=t_0+h
```

se cumple la desigualdad

```math
\max|t_{m+1}-t_m|<\delta,\qquad m=0,\dots,k-1.
```

Entonces para la poligonal de Euler construida sobre esta partición se cumple la desigualdad

```math
|g'(t)-f(t,g(t))|<\varepsilon,\qquad t\in[t_0,t_0+h].
```

---

<a id="s12"></a>

## Diapositiva 12 — Demostración del lema 1.4.3 (pizarra)

*PDF: página 12 de `Lec05.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**Demostración (lema 1.4.3).** $`f\in C(R)`$, $`R\subset G`$, $`R`$ es un conjunto cerrado y acotado $`\Rightarrow`$ $`f`$ es uniformemente continua en $`R`$:
```math
\forall\varepsilon>0\;\exists\Delta>0:\forall(t,x),(t',x')\in R,\quad|t-t'|<\Delta,\;|x-x'|<\Delta\Rightarrow|f(t,x)-f(t',x')|<\varepsilon.
```

Consideremos ahora $`\delta=\min\left\{h,\dfrac{\Delta}{M}\right\}`$, $`t\in[t_0,t_0+h]`$, $`t\in[t_m,t_{m+1})`$. Entonces $`g'(t)=f(t_m,g(t_m))`$ y
```math
|g'(t)-f(t,g(t))|=|f(t_m,g(t_m))-f(t,g(t))|.
```

$`|t-t_m|<\delta\le\Delta`$ por la hipótesis del lema; $`|g(t)-g(t_m)|=|f(t_m,g(t_m))|\cdot|t-t_m|\le M\delta\le M\dfrac{\Delta}{M}=\Delta`$ $`\Rightarrow`$ $`|g'(t_m)-f(t,g(t))|=|f(t_m,g(t_m))-f(t,g(t))|<\varepsilon`$.

---

<a id="s13"></a>

## Diapositiva 13 — Acotación uniforme y equicontinuidad

*PDF: página 13 de `Lec05.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 1. EDO de primer orden / §4. Teorema de Peano. Tipo de página: diapositiva impresa.*

**Definición 1.4.2.** Una sucesión de funciones $`\{g_n(t)\}`$ se llama uniformemente acotada si $`\exists N>0`$ tal que

```math
|g_n(t)|\leqslant N,\qquad\forall n\quad\forall t\in[\alpha,\beta].
```

**Definición 1.4.3.** Una sucesión de funciones $`\{g_n(t)\}`$ se llama equicontinua si $`\forall\varepsilon>0`$ $`\exists\delta>0`$ tal que $`\forall n`$ $`\forall t,t'\in[\alpha,\beta]`$

```math
|t-t'|<\delta\ \Rightarrow\ |g_n(t)-g_n(t')|\leqslant\varepsilon.
```

---

<a id="s14"></a>

## Diapositiva 14 — Acotación uniforme y equicontinuidad

*PDF: página 14 de `Lec05.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 1. EDO de primer orden / §4. Teorema de Peano. Tipo de página: diapositiva impresa.*

**Lema 1.4.4 (lema de Arzelà–Ascoli).** Si una sucesión de funciones $`\{g_n(t)\}`$ es uniformemente acotada y equicontinua en $`[\alpha,\beta]`$, entonces $`\exists`$ una subsucesión $`\{g_{n_p}(t)\}`$ que converge uniformemente en $`[\alpha,\beta]`$.

---

<a id="s15"></a>

## Diapositiva 15 — Acotación uniforme y equicontinuidad

*PDF: página 15 de `Lec05.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 1. EDO de primer orden / §4. Teorema de Peano. Tipo de página: diapositiva impresa.*

Ahora, para cada $`n\in\mathbb{N}`$, construimos en $`[t_0,t_0+h]`$ poligonales de Euler $`g_n(t)`$ tales que
```math
|g_n'(t)-f(t,g_n(t))|<\frac1n.
```

**Lema 1.4.5.** La sucesión construida de poligonales de Euler $`\{g_n(t)\}`$ es uniformemente acotada y equicontinua en $`[t_0,t_0+h]`$.

Según el lema de Arzelà–Ascoli, la sucesión de poligonales de Euler $`\{g_n(t)\}`$ tiene una subsucesión uniformemente convergente $`\{g_{n_p}(t)\}`$: $`g_{n_p}(t)\rightrightarrows\varphi(t)`$, $`n\to\infty`$, $`t\in[t_0,t_0+h]`$.

---

<a id="s16"></a>

## Diapositiva 16 — Demostración del lema 1.4.5: acotación uniforme y continuidad (pizarra)

*PDF: página 16 de `Lec05.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**Demostración (del lema 1.4.5).** $`\{g_n(t)\}`$ es la sucesión de poligonales de Euler.

1) $`(t,g_n(t))\in R`$ $`\Rightarrow`$ $`|g_n(t)-x_0|\le b`$, pues por construcción $`R=\{|t-t_0|\le a,\;|x-x_0|\le b\}`$ $`\Rightarrow`$ $`|g_n(t)|\le|x_0|+b=:N`$ $`\Rightarrow`$ queda demostrada la acotación uniforme.

2) Fijemos $`\varepsilon>0`$ y consideremos $`\delta=\dfrac{\varepsilon}{M}`$. Tomemos $`t,t'\in[t_0,t_0+h]`$ tales que $`|t-t'|<\delta`$. De $`g_n(t)=x_0+\displaystyle\int_{t_0}^{t}g_n'(s)ds`$ obtenemos $`|g_n(t)-g_n(t')|=\left|\displaystyle\int_{t}^{t'}g_n'(s)ds\right|\le M|t-t'|\le M\delta=\varepsilon`$ $`\Rightarrow`$ queda demostrada la equicontinuidad.

> [!WARNING]
> **⟦F-L05P16⟧ La notación matemática de esta página se restauró a partir de la capa de texto distorsionada y puede contener errores; cotéjela con el PDF incrustado.**
>

---

<a id="s17"></a>

## Diapositiva 17 — Continuación de la demostración del teorema de Peano: la función límite (pizarra)

*PDF: página 17 de `Lec05.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**Continuación de la demostración del teorema de Peano.** $`g_n(t)\rightrightarrows\varphi(t)`$ cuando $`n\to\infty`$, $`t\in[t_0,t_0+h]`$ (por el teorema de Arzelà–Ascoli).

1) $`\varphi\in C`$, pues $`g_n\in C`$, y el límite de funciones continuas es continuo.

2) $`(t,g_n(t))\in R`$; fijemos $`t\in[t_0,t_0+h]`$; cuando $`n\to\infty`$ obtenemos $`(t,\varphi(t))`$ (de la continuidad uniforme se sigue la puntual). $`R`$ es cerrado, $`R\subset G`$ $`\Rightarrow`$ $`(t,\varphi(t))\in R`$ $`\Rightarrow`$ $`(t,\varphi(t))\in G`$.

3) $`g_n(t)=x_0+\displaystyle\int_{t_0}^{t}g_n'(s)ds`$ y $`\left|\varphi(t)-x_0-\int_{t_0}^{t}f(s,\varphi(s))ds\right|=\left|\varphi(t)-x_0\pm g_n(t)-\int_{t_0}^{t}f(s,\varphi(s))ds\right|`$.

> [!WARNING]
> **⟦F-L05P17⟧ La notación matemática de esta página se restauró a partir de la capa de texto distorsionada y puede contener errores; cotéjela con el PDF incrustado.**
>

---

<a id="s18"></a>

## Diapositiva 18 — Final de la demostración del teorema de Peano (pizarra)

*PDF: página 18 de `Lec05.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

$`\le|\varphi(t)-g_n(t)|+\left|g_n(t)-x_0-\displaystyle\int_{t_0}^{t}f(s,\varphi(s))ds\right|`$; el primer término $`\to0`$ cuando $`n\to\infty`$; añadimos $`\pm\displaystyle\int_{t_0}^{t}f(s,g_n(s))ds`$.

Recordemos que $`g_n(t_0)=x_0`$ $`\forall n`$ $`\Rightarrow`$ $`\displaystyle\int_{t_0}^{t}g_n'(s)ds=g_n(t)-g_n(t_0)=g_n(t)-x_0`$.

```math
\left|\varphi(t)-x_0-\int_{t_0}^{t}f(s,\varphi(s))ds\right|\le\underbrace{|\varphi(t)-g_n(t)|}_{\to0}+\underbrace{\left|\int_{t_0}^{t}\bigl(g_n'(t)-f(s,g_n(s))\bigr)ds\right|}_{\to0}+\underbrace{\left|\int_{t_0}^{t}\bigl[f(s,g_n(s))-f(s,\varphi(s))\bigr]ds\right|}_{\to0}.
```

Los tres términos tienden a cero cuando $`n\to\infty`$, luego $`\varphi`$ es solución de la ecuación integral.

> [!WARNING]
> **⟦F-L05P18⟧ La notación matemática de esta página se restauró a partir de la capa de texto distorsionada y puede contener errores; cotéjela con el PDF incrustado.**
>

---
