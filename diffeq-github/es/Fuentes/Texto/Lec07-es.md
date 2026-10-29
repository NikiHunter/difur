---
title: Lección 7
type: transcripción-fuente
lecture: 7
date: 2025-10-16
tags:
- diffeq
- lección
- fuente
- parte-1
---
# Lección 7 — La condición de Lipschitz: global y local, criterio por la continuidad del jacobiano, lipschitzianidad en compactos

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Fuentes/Texto/Lec07-es.md`](../../../../diffeq/es/Fuentes/Texto/Lec07-es.md). Edite la fuente, no este archivo.

> [!NOTE]
> **Fuente y numeración**
>
> Archivo `Источники/PDF/Lec07.pdf`, **15 páginas de PDF**. La numeración `## Diapositiva N` y `^sN` sigue las páginas físicas del PDF; los mismos números se usan en `#page=N`.
> El pie de las diapositivas impresas indica «6»: es el contador de diapositivas impresas; las pizarras manuscritas se intercalan entre ellas y no tienen numeración propia, por lo que el contador no coincide con el número de páginas del PDF (15).
> Fecha en la portada: 2025-10-16. Véase también [MANIFEST](<../Manifiesto de fuentes.md>) y [Registro de incidencias](<../../Registro de incidencias.md>).

> [!WARNING]
> **Cómo leer las fórmulas**
>
> La capa de texto del PDF usa fuentes Computer Modern, por lo que los símbolos matemáticos se extraen con distorsiones. Todas las fórmulas marcadas con `⟦F-…⟧` se restauraron a partir del renderizado visual de la página y deben cotejarse con el PDF incrustado. Las pizarras manuscritas se transcribieron a mano.

---

<a id="s1"></a>

## Diapositiva 1 — Ecuaciones diferenciales

*PDF: página 1 de `Lec07.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa.*

lección 7 16 de octubre de 2025

---

<a id="s2"></a>

## Diapositiva 2 — Cita del día:

*PDF: página 2 de `Lec07.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa.*

«Estoy de mal humor... Me levanté con el pie izquierdo... Me subí a la escoba equivocada... Y encima salí volando en la dirección equivocada... »

---

<a id="s3"></a>

## Diapositiva 3 — Objetivo de la lección:

*PDF: página 3 de `Lec07.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa.*

Hablemos de la condición de Lipschitz y demostremos el teorema del criterio de lipschitzianidad local para funciones.

---

<a id="s4"></a>

## Diapositiva 4 — §3. Condición de Lipschitz

*PDF: página 4 de `Lec07.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 2. Sistemas de ED / §3. Condición de Lipschitz. Tipo de página: diapositiva impresa.*

Consideremos $`f:G\subset\mathbb{R}^{m+1}_{t,x}\to\mathbb{R}^m`$. Sea $`H\subset G`$.

**Definición 2.3.1.** Diremos que una función $`f`$ satisface la condición de Lipschitz respecto a la variable $`x`$ en $`H`$

```math
f\in\mathrm{Lip}_x(H)
```

si $`\exists L>0`$ $`\forall(t,x^1),(t,x^2)\in H`$

```math
|f(t,x^1)-f(t,x^2)|\leqslant L|x^1-x^2|.
```

Figura de la diapositiva: el conjunto $`H`$ y los puntos $`(t,x_1)`$, $`(t,x_2)`$ sobre una misma vertical $`t=\mathrm{const}`$.

---

<a id="s5"></a>

## Diapositiva 5 — Condición de Lipschitz local

*PDF: página 5 de `Lec07.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 2. Sistemas de ED / §3. Condición de Lipschitz. Tipo de página: diapositiva impresa.*

**Definición 2.3.2.** Diremos que una función $`f`$ satisface la condición de Lipschitz localmente respecto a la variable $`x`$ en $`H`$

```math
f\in\mathrm{Lip}_{x,loc}(H)
```

si $`\forall(t^0,x^0)\in H`$ existe un entorno $`U=U(t^0,x^0)`$ tal que $`f\in\mathrm{Lip}_x(U)`$.

Figura de la diapositiva: el conjunto $`H`$ con los entornos $`U_1`$ y $`U_2`$ de dos puntos.

---

<a id="s6"></a>

## Diapositiva 6 — Recordatorio: la matriz jacobiana (pizarra)

*PDF: página 6 de `Lec07.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

$`f:G\subset\mathbb{R}^{m+1}_{t,x}\to\mathbb{R}^m`$, $`f=(f_1,\dots,f_m)^T`$.

```math
\frac{\partial f_i}{\partial x_1}=\lim_{h\to0}\frac{f_i(t,x_1+h,x_2,\dots,x_m)-f_i(t,x_1,x_2,\dots,x_m)}{h}.
```

$`\dfrac{\partial f}{\partial x_i}=\left(\dfrac{\partial f_1}{\partial x_i},\dots,\dfrac{\partial f_m}{\partial x_i}\right)^T`$; $`\dfrac{\partial f}{\partial x}\in C(G)`$ si $`\forall`$ elemento de la matriz $`\dfrac{\partial f}{\partial x}`$ es continuo.

```math
\frac{\partial f}{\partial x}=\left(\frac{\partial f_i}{\partial x_j}\right)_{i,j=1}^{m}\;\text{— matriz jacobiana (jacobiano).}
```

> [!WARNING]
> **⟦U-L07P06⟧ La página está invertida en el PDF; el contenido se restauró a partir del renderizado invertido.**
>

---

<a id="s7"></a>

## Diapositiva 7 — Criterio de lipschitzianidad (local) para funciones

*PDF: página 7 de `Lec07.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 2. Sistemas de ED / §3. Condición de Lipschitz. Tipo de página: diapositiva impresa.*

**Teorema 2.3.1.** Sean $`G\subset\mathbb{R}^{m+1}_{t,x}`$, $`f:G\to\mathbb{R}^m`$. Entonces

```math
\frac{\partial f}{\partial x}\in C(G)\ \Rightarrow\ f\in\mathrm{Lip}_{x,loc}(G).
```

**Corolario.** Sea $`G`$ convexo y sea $`\bigl\|\frac{\partial f}{\partial x}\bigr\|\leqslant M`$ en $`G`$. Entonces $`f\in\mathrm{Lip}_x(G)`$ con constante de Lipschitz $`L=mM`$.

---

<a id="s8"></a>

## Diapositiva 8 — Demostración del teorema 2.3.1, comienzo (pizarra)

*PDF: página 8 de `Lec07.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**Figura (extraída):** ![Lec07_с08_область_U.png](../../../../diffeq/Источники/Рисунки/Lec07_с08_область_U.png)

**Demostración (teorema 2.3.1).** Tomemos $`(t_0,x_0)\in G`$, $`\overline{U}\subset G`$ (figura: el entorno $`U`$ del punto $`(t_0,x_0)`$ dentro de $`G`$).

$`\dfrac{\partial f}{\partial x}\in C(G)`$ $`\Rightarrow`$ $`\left\|\dfrac{\partial f}{\partial x}\right\|\le M`$ en $`\overline U`$ $`\Rightarrow`$ $`\left|\dfrac{\partial f_i}{\partial x_j}(t,x)\right|\le M`$ $`\forall(t,x)\in\overline U`$.

Mostremos que $`U`$ puede tomarse como el entorno buscado, y $`L=n\cdot M`$.

> [!WARNING]
> **⟦F-L07P08⟧ La notación matemática de esta página se restauró a partir de la capa de texto distorsionada y puede contener errores; cotéjela con el PDF incrustado.**
>

---

<a id="s9"></a>

## Diapositiva 9 — Demostración del teorema 2.3.1, la función escalar (pizarra)

*PDF: página 9 de `Lec07.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

Consideremos $`(t,\bar{x})`$ y $`(t,\bar{\bar{x}})\in U`$. Comprobemos que $`|f(t,\bar x)-f(t,\bar{\bar x})|\le nM|\bar x-\bar{\bar x}|`$, es decir, mostremos que $`\forall i=1,\dots,n`$: $`|f_i(t,\bar x)-f_i(t,\bar{\bar x})|\le nM|\bar x-\bar{\bar x}|`$.

Consideremos la función escalar de argumento escalar $`s`$: $`g(s):=f_i(t,\bar x+s(\bar{\bar x}-\bar x))`$, $`s\in[0,1]`$. Es claro que $`g(0)=f_i(t,\bar x)`$, $`g(1)=f_i(t,\bar{\bar x})`$.

---

<a id="s10"></a>

## Diapositiva 10 — Demostración del teorema 2.3.1, fórmula de Lagrange (pizarra)

*PDF: página 10 de `Lec07.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

$`|f_i(t,\bar x)-f_i(t,\bar{\bar x})|=|g(0)-g(1)|=|g'(\theta)(1-0)|=|g'(\theta)|`$ — fórmula de Lagrange.

$`g(s)=f_i\!\left(t,(\bar x_1,\dots,\bar x_m)^T+s(\bar{\bar x}_1-\bar x_1,\dots,\bar{\bar x}_m-\bar x_m)^T\right)`$;
```math
g'(s)=\sum_{j=1}^{n}\frac{\partial f_i}{\partial x_j}\langle\bar{\bar x}_j-\bar x_j\rangle\Rightarrow|g'(s)|\le n\cdot M|\bar x-\bar{\bar x}|\Rightarrow|g(1)-g(0)|\le nM|\bar x-\bar{\bar x}|.
```

---

<a id="s11"></a>

## Diapositiva 11 — Funciones lipschitzianas en compactos: enunciado (pizarra)

*PDF: página 11 de `Lec07.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**Figura (extraída):** ![Lec07_с11_компакт_K.png](../../../../diffeq/Источники/Рисунки/Lec07_с11_компакт_K.png)

**Funciones lipschitzianas en compactos. Teorema 2.3.2.** Sean $`G\subset\mathbb{R}^{m+1}_{t,x}`$, $`f:G\to\mathbb{R}^m`$, $`f\in C(G)`$, $`f\in\mathrm{Lip}_{x,\mathrm{loc}}(G)`$.

Entonces en todo compacto $`K\subset G`$ la función $`f`$ satisface la condición de Lipschitz, es decir, $`f\in\mathrm{Lip}_x(K)`$. Figura: el compacto $`K`$ dentro del dominio $`G`$.

---

<a id="s12"></a>

## Diapositiva 12 — Demostración del teorema 2.3.2, comienzo (pizarra)

*PDF: página 12 de `Lec07.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**Demostración (teorema 2.3.2).** Razonamos por reducción al absurdo: $`A\Rightarrow B\iff\neg B\Rightarrow\neg A`$.

$`\exists\,K\subset G`$: $`\forall L>0`$ $`\exists\,(t,x_1)`$ y $`(t,x_2)\in K`$ tales que $`|f(t,x_1)-f(t,x_2)|>L|x_1-x_2|`$.

Consideremos $`\{L_m\}`$: $`L_m>0`$, $`L_m\to+\infty`$ para $`m\to+\infty`$ $`\Rightarrow`$ existen $`\{(t_m,\bar x_m)\}`$, $`\{(t_m,\bar{\bar x}_m)\}`$ tales que $`|f(t_m,\bar x_m)-f(t_m,\bar{\bar x}_m)|>L_m|\bar x_m-\bar{\bar x}_m|`$ $`(*)`$.

$`\{(t_{m_k},\bar x_{m_k})\}\subset K`$ $`\Rightarrow`$ $`(t_{m_k},\bar x_{m_k})\to(t_0,\bar x_0)\in K`$ cuando $`k\to\infty`$. De $`\{(t_m,\bar{\bar x}_m)\}`$ extraemos la subsucesión con los mismos índices $`m_k`$ que tenía $`\{(t_m,\bar x_m)\}`$.

---

<a id="s13"></a>

## Diapositiva 13 — Demostración del teorema 2.3.2, caso 1 (pizarra)

*PDF: página 13 de `Lec07.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**Figura (extraída):** ![Lec07_с13_последовательности.png](../../../../diffeq/Источники/Рисунки/Lec07_с13_последовательности.png)

De los índices seleccionados extraemos una subsucesión convergente $`\{(t_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})\}`$: $`(t_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})\mapsto(t_0,\bar{\bar x}_0)\in K`$ cuando $`\ell\to\infty`$. Figura: dos sucesiones de puntos que se acercan a $`(t_0,\bar x_0)`$.

**1.** $`\bar x_0=\bar{\bar x}_0=:x_0`$ $`\Rightarrow`$ $`(t_0,x_0)\in K`$.

$`f\in\mathrm{Lip}_{x,\mathrm{loc}}(G)`$ $`\Rightarrow`$ $`\exists\,U\ni(t_0,x_0)`$ y $`\exists\,L_0>0`$: $`\forall(t,x_1),(t,x_2)\in U`$ $`|f(t,x_1)-f(t,x_2)|\le L_0|x_1-x_2|`$ (aquí se cumple $`(**)`$).

---

<a id="s14"></a>

## Diapositiva 14 — Demostración del teorema 2.3.2, caso 2 (pizarra)

*PDF: página 14 de `Lec07.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

Por otro lado: $`(t_{m_{k_\ell}},\bar x_{m_{k_\ell}})\mapsto(t_0,x_0)`$ y $`(t_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})\mapsto(t_0,x_0)`$ cuando $`\ell\to+\infty`$.

Es decir, para $`m`$ suficientemente grande los puntos $`(t_{m_{k_\ell}},\bar x_{m_{k_\ell}})`$ y $`(t_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})`$ caen en $`U`$. Pero entonces $`(*)`$ contradice $`(**)`$.⚡

**2.** $`\bar x_0\ne\bar{\bar x}_0`$. Consideremos $`\mathcal{F}(t,x,y)=\dfrac{|f(t,x)-f(t,y)|}{|x-y|}`$, definida para los puntos $`(t,x)\in G`$, $`(t,y)\in G`$, $`x\ne y`$. $`\mathcal{F}`$ es continua en algún entorno de $`V(t_0,\bar x_0,\bar{\bar x}_0)`$.

---

<a id="s15"></a>

## Diapositiva 15 — Final de la demostración del teorema 2.3.2 (pizarra)

*PDF: página 15 de `Lec07.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (sin capa de texto).*

$`\Rightarrow\exists\,\tilde L:\mathcal{F}\le\tilde L`$ en $`V`$ (en algún entorno).

Pero para $`l`$ suficientemente grande $`(t_{m_{k_\ell}},\bar x_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})\in V`$, y entonces
```math
\mathcal{F}(t_{m_{k_\ell}},\bar x_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})=\frac{|f(t_{m_{k_\ell}},\bar x_{m_{k_\ell}})-f(t_{m_{k_\ell}},\bar{\bar x}_{m_{k_\ell}})|}{|\bar x_{m_{k_\ell}}-\bar{\bar x}_{m_{k_\ell}}|}<\tilde L\quad(***)
```

Y $`(***)`$ contradice $`(*)`$. ⚡ El teorema queda demostrado.

---
