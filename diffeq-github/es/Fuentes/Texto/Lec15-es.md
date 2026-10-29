---
title: Lección 15
type: transcripción-fuente
lecture: 15
date: 2025-12-11
tags:
- diffeq
- lección
- fuente
- parte-2
---
# Lección 15 — Sistemas lineales de ED: existencia y unicidad, sistemas homogéneos, matriz fundamental, sistemas no homogéneos, métodos de Lagrange y de Euler

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Fuentes/Texto/Lec15-es.md`](../../../../diffeq/es/Fuentes/Texto/Lec15-es.md). Edite la fuente, no este archivo.

> [!NOTE]
> **Fuente y numeración**
>
> Archivo `Источники/PDF/Lec15.pdf` (nombre original `ode25_26_lecture_15_notes.pdf`), **35 páginas de PDF**. La numeración `## Diapositiva N` y `^sN` sigue las páginas físicas del PDF; los mismos números se usan en `#page=N`.
> 23 diapositivas impresas (contador `k / 23`), 12 pizarras manuscritas (páginas 9, 12–14, 17, 19, 21, 22, 25, 27, 28, 34).
> Fecha en la portada: 11 de diciembre de 2025, **la misma que la de la lección 14**; la cita del día también coincide — ⟦S-L15P01⟧. Véase también [MANIFEST](<../Manifiesto de fuentes.md>) y [Registro de incidencias](<../../Registro de incidencias.md>).

---

<a id="s1"></a>

## Diapositiva 1 — Ecuaciones diferenciales

*PDF: página 1 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa (portada), 1 / 23.*

Ecuaciones diferenciales. Lección 15. 11 de diciembre de 2025. © D. E. Apushkinskaya (RUDN).

---

<a id="s2"></a>

## Diapositiva 2 — Cita del día:

*PDF: página 2 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa, 2 / 23. La misma imagen que en [Lec14, diapositiva 2](Lec14-es.md#s2) (decorativa, no extraída):* «Nuestra vida es interesante pero estresante. Por eso somos alegres pero malhumorados.»

---

<a id="s3"></a>

## Diapositiva 3 — Objetivo de la lección:

*PDF: página 3 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa, 3 / 23.*

- Daremos una serie de enunciados sobre el sistema lineal homogéneo y la matriz fundamental.
- Demostraremos el teorema sobre la solución general de un sistema lineal homogéneo.
- Enunciaremos la forma general de una matriz fundamental.
- Demostraremos el teorema sobre la solución general de un sistema lineal no homogéneo.
- Estudiaremos los métodos de Lagrange y de Euler para sistemas lineales no homogéneos.

---

<a id="s4"></a>

## Diapositiva 4 — Cap. 4. Sistemas lineales de ED

*PDF: página 4 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa (título del capítulo), 4 / 23.*

Cap. 4. Sistemas lineales de ED

---

<a id="s5"></a>

## Diapositiva 5 — §1. Existencia y unicidad

*PDF: página 5 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Cap. 4. Sistemas lineales de ED / §1. Existencia y unicidad. Tipo de página: diapositiva impresa, 5 / 23.*

```math
\begin{aligned}
\frac{dx_1}{dt} &= p_{11}(t)x_1 + p_{12}(t)x_2 + \dots + p_{1n}(t)x_n + q_1(t)\\
\frac{dx_2}{dt} &= p_{21}(t)x_1 + p_{22}(t)x_2 + \dots + p_{2n}(t)x_n + q_2(t)\\
&\dots\dots\dots\dots\dots\dots\dots\dots\dots\dots\dots\dots\\
\frac{dx_n}{dt} &= p_{n1}(t)x_1 + p_{n2}(t)x_2 + \dots + p_{nn}(t)x_n + q_n(t)
\end{aligned}
```

$`x_1, \dots, x_n`$ son funciones independientes
$`p_{11}, \dots, p_{nn}, q_1, \dots, q_n \in C[a, b]`$ son funciones dadas.

Es un *sistema lineal* de ecuaciones diferenciales.

> [!WARNING]
> **⟦A-L15P05⟧ «$`x_1,\dots,x_n`$ son funciones independientes»: por el sentido, probablemente «funciones incógnitas» (en contraposición a las «dadas» $`p_{ij}, q_i`$). Se transcribe como en la diapositiva.**
>

---

<a id="s6"></a>

## Diapositiva 6 — Forma vectorial de un sistema lineal

*PDF: página 6 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Cap. 4 / §1. Tipo de página: diapositiva impresa, 6 / 23.*

```math
\mathbb{P}(t) = \begin{pmatrix} p_{11}(t) & \dots & p_{1n}(t)\\ \dots & \dots & \dots\\ p_{n1}(t) & \dots & p_{nn}(t) \end{pmatrix}
```

```math
Q(t) = \begin{pmatrix} q_1\\ \vdots\\ q_n \end{pmatrix}, \qquad x(t) = \begin{pmatrix} x_1\\ \vdots\\ x_n \end{pmatrix}
```

```math
\frac{dx}{dt} = \mathbb{P}(t)x + Q(t) =: f(t, x)
```

---

<a id="s7"></a>

## Diapositiva 7 — Teorema de existencia y unicidad

*PDF: página 7 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Cap. 4 / §1. Tipo de página: diapositiva impresa, 7 / 23.*

**Teorema 4.1.1** Sea $`\mathbb{P}(t), Q(t) \in C[a, b]`$. Entonces

1. $`\forall (t_0, x_0) \in (a, b) \times \mathbb{R}^n`$ existe una solución del problema de Cauchy.
2. $`G = (a, b) \times \mathbb{R}^n`$ es un dominio de unicidad.
3. Toda solución completa está definida en $`(a, b)`$.

**Corolario** Sean $`\varphi_1`$, $`\varphi_2`$ soluciones de un sistema lineal en $`(a, b)`$ y supongamos que existe $`t_0 \in (a, b)`$ tal que $`\varphi_1(t_0) = \varphi_2(t_0)`$.
Entonces $`\varphi_1 \equiv \varphi_2`$ en $`(a, b)`$.

---

<a id="s8"></a>

## Diapositiva 8 — §2. Sistemas lineales homogéneos

*PDF: página 8 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Cap. 4 / §2. Sistemas lineales homogéneos. Tipo de página: diapositiva impresa, 8 / 23.*

Nuestro sistema es homogéneo si $`Q(t) \equiv 0`$, es decir,

```math
\frac{dx}{dt} = \mathbb{P}(t)x, \qquad x \in \mathbb{R}^n, \quad \mathbb{P} \in C([a, b]).
```

**Teorema 4.2.1** El conjunto de soluciones de un sistema lineal homogéneo es un espacio lineal.

---

<a id="s9"></a>

## Diapositiva 9 — Demostración del teorema 4.2.1

*PDF: página 9 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

Demostración (teorema 4.2.1):

① $`x(t)`$ es solución del sistema lineal homogéneo $`\dfrac{dx}{dt} = \mathbb{P}(t)x`$, $`\quad x = \begin{pmatrix}x_1\\ \vdots\\ x_n\end{pmatrix}`$, $`\quad \alpha \in \mathbb{R}^1`$

```math
\frac{d(\alpha x)}{dt} = \alpha\frac{dx}{dt} = \alpha(\mathbb{P}(t)x) = \mathbb{P}(t)(\alpha x) \Rightarrow
```

$`\Rightarrow (\alpha x)`$ es solución

② $`x_1, x_2`$ son soluciones del sistema lineal homogéneo, es decir, $`\dfrac{dx_1}{dt} = \mathbb{P}(t)x_1`$, $`\quad \dfrac{dx_2}{dt} = \mathbb{P}(t)x_2`$

```math
\Rightarrow \frac{d(x_1+x_2)}{dt} = \frac{dx_1}{dt} + \frac{dx_2}{dt} = \mathbb{P}(t)x_1 + \mathbb{P}(t)x_2 =
```

```math
= \mathbb{P}(t)[x_1 + x_2] \Rightarrow (x_1+x_2) \text{ es solución} \qquad ∎
```

---

<a id="s10"></a>

## Diapositiva 10 — Independencia lineal de las soluciones

*PDF: página 10 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Cap. 4 / §2. Tipo de página: diapositiva impresa, 9 / 23.*

**Definición 4.2.1** Las funciones vectoriales $`x_1(t), \dots, x_m(t)`$ se llaman *linealmente dependientes* en $`(a, b)`$ si $`\exists\, c_1, \dots, c_m \in \mathbb{R}`$ tales que

```math
c_1x_1(t) + \dots + c_mx_m(t) \equiv 0 \quad \forall t \in (a, b),
```

```math
|c_1| + \dots + |c_m| \neq 0.
```

Las funciones vectoriales $`x_1(t), \dots, x_m(t)`$ se llaman *linealmente independientes* en $`(a, b)`$ si no son linealmente dependientes.

---

<a id="s11"></a>

## Diapositiva 11 — El determinante W(t) y el teorema 4.2.2

*PDF: página 11 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Cap. 4 / §2. Tipo de página: diapositiva impresa, 10 / 23.*

**Definición 4.2.2** Sean $`x_1(t), \dots, x_n(t)`$ soluciones de un sistema lineal homogéneo en $`\mathbb{R}^n`$.

```math
W(t) := \det(x_1(t), \dots, x_n(t)).
```

**Teorema 4.2.2** Los tres enunciados siguientes son equivalentes.

1. $`x_1(t), \dots, x_n(t)`$ son linealmente dependientes en $`(a, b)`$;
2. $`W(t) \equiv 0`$ $`\quad\forall t \in (a, b)`$;
3. $`\exists\, t_0 \in (a, b)`$ tal que $`W(t_0) = 0`$.

---

<a id="s12"></a>

## Diapositiva 12 — Observación: el wronskiano de una ecuación y el determinante de un sistema

*PDF: página 12 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita (dividida en dos mitades por una línea vertical).*

**Observación**

*A la izquierda:* $`x^{(n)} + p_1(t)x^{(n-1)} + \dots + p_n(t)x = 0`$

```math
\mathcal{W}(t) = \begin{vmatrix} x_1(t) & x_2(t) & \dots & x_n(t)\\ x_1'(t) & x_2'(t) & \dots & x_n'(t)\\ \dots & \dots & \dots & \dots\\ x_1^{(n-1)}(t) & x_2^{(n-1)}(t) & \dots & x_n^{(n-1)}(t) \end{vmatrix}
```

Wronskiano

*A la derecha:* $`\dfrac{dx}{dt} = \mathbb{P}(t)x`$, $`\quad x = x(t) \in \mathbb{R}^n`$

```math
W(t) = |x_1(t)\ x_2(t) \dots x_n(t)| = \left| \begin{pmatrix} x_{11}(t)\\ x_{12}(t)\\ \vdots\\ x_{1n}(t) \end{pmatrix} \begin{pmatrix} x_{21}(t)\\ x_{22}(t)\\ \vdots\\ x_{2n}(t) \end{pmatrix} \dots \begin{pmatrix} x_{n1}(t)\\ x_{n2}(t)\\ \vdots\\ x_{nn}(t) \end{pmatrix} \right|
```

*Abajo, en un recuadro rojo:* **¡¡¡No confundir!!!**

---

<a id="s13"></a>

## Diapositiva 13 — Demostración del teorema 4.2.2 (comienzo)

*PDF: página 13 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

Demostración (del teorema 4.2.2)

*Esquema en la esquina superior derecha: ① ⇒ ② ⇒ ③ ⇒ ①; la flecha ② ⇒ ③ lleva la etiqueta «evidente».*

① $`\Rightarrow`$ ②

$`x_1(t), \dots, x_n(t)`$ son linealmente dependientes $`\Rightarrow`$
$`\Rightarrow \exists\, C_1, C_2, \dots, C_n :\ |C_1| + |C_2| + \dots + |C_n| \neq 0`$

```math
c_1x_1(t) + \dots + c_nx_n(t) = 0
```

$`\Updownarrow`$

$`x(t)\cdot C = 0`$, donde $`x(t) = \begin{pmatrix}x_1\\ x_2\\ \vdots\\ x_n\end{pmatrix}`$, $`\quad C = \begin{pmatrix}c_1\\ c_2\\ \vdots\\ c_n\end{pmatrix}`$

$`\Rightarrow \det x(t) = W(t) = 0`$

③ $`\Rightarrow`$ ① $`\quad \exists\, t_0 \in (a,b) :\ W(t_0) = 0`$

$`\Downarrow`$

> [!WARNING]
> **⟦A-L15P13⟧ Aquí y en la [diapositiva 14](#s14) la matriz de columnas $`x_1(t),\dots,x_n(t)`$ se denota con la misma letra $`x(t)`$ y se escribe como una columna $`(x_1,\dots,x_n)^T`$; por el sentido (pues se toma $`\det x(t)`$) es una matriz $`(x_1(t)\ \dots\ x_n(t))`$. Se transcribe como en la pizarra.**
>

---

<a id="s14"></a>

## Diapositiva 14 — Demostración del teorema 4.2.2 (final)

*PDF: página 14 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

consideremos $`x(t_0)\cdot C = 0`$, $`\quad x(t_0) = \begin{pmatrix}x_1(t_0)\\ \vdots\\ x_n(t_0)\end{pmatrix}`$, $`\quad C = \begin{pmatrix}c_1\\ \vdots\\ c_n\end{pmatrix} \in \mathbb{R}^n`$

```math
\det x(t_0) = W(t_0) = 0 \Rightarrow \exists\, C^* = \begin{pmatrix}c_1^*\\ \vdots\\ c_n^*\end{pmatrix} \neq 0 :
```

```math
x(t_0)\cdot C^* = 0
```

¡Pero! $`\quad x(t_0)\cdot C^* = c_1^*\cdot x_1(t_0) + c_2^*x_2(t_0) + \dots + c_n^*x_n(t_0) = 0`$, $`\quad C^* \neq \begin{pmatrix}0\\ \vdots\\ 0\end{pmatrix}`$

$`\Rightarrow x_1(t), x_2(t), \dots, x_n(t)`$ son linealmente dependientes ∎

> [!WARNING]
> **⟦M-L15P14⟧ El paso de $`c_1^*x_1(t_0)+\dots+c_n^*x_n(t_0)=0`$ (en un punto $`t_0`$) a la dependencia lineal en todo $`(a,b)`$ no se justifica en la pizarra: para la solución $`c_1^*x_1(t)+\dots+c_n^*x_n(t)`$ hay que remitirse a la unicidad (el corolario del teorema 4.1.1, [diapositiva 7](#s7)), como se hace para las ecuaciones de orden $`n`$ ([Lec12, diapositiva 12](Lec12-es.md#s12)). Se transcribe como en la pizarra; véase [Lagunas](../../Examen/Lagunas.md).**
>

---

<a id="s15"></a>

## Diapositiva 15 — Corolario del teorema 4.2.2

*PDF: página 15 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Cap. 4 / §2. Tipo de página: diapositiva impresa, 11 / 23.*

**Corolario** Los tres enunciados siguientes son equivalentes.

1. $`x_1(t), \dots, x_n(t)`$ son linealmente independientes en $`(a, b)`$;
2. $`W(t) \neq 0`$ $`\quad\forall t \in (a, b)`$;
3. $`\exists\, t_0 \in (a, b)`$ tal que $`W(t_0) \neq 0`$.

---

<a id="s16"></a>

## Diapositiva 16 — Matriz fundamental

*PDF: página 16 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Cap. 4 / §2. Tipo de página: diapositiva impresa, 12 / 23.*

**Definición 4.2.3** Sean $`x_1(t), \dots, x_n(t)`$ soluciones linealmente independientes de un sistema lineal homogéneo en $`\mathbb{R}^n`$. La matriz

```math
\Phi(t) = (x_1(t) \dots x_n(t))
```

se llama *matriz fundamental*.

**Teorema 4.2.3** Existe una matriz fundamental.

---

<a id="s17"></a>

## Diapositiva 17 — Demostración del teorema 4.2.3

*PDF: página 17 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

Demostración (teorema 4.2.3)

Consideremos $`e_i = \begin{pmatrix}0\\ \vdots\\ 1\\ \vdots\\ 0\end{pmatrix} \to i`$, $`\quad 1 \le i \le n`$

fijemos $`t_0 \in (a,b)`$

Por el teorema de existencia de solución del problema de Cauchy con datos iniciales $`(t_0, e_i)`$

$`\Rightarrow \exists\, x_i(t) :\ x_i(t_0) = e_i`$ *(rodeado con un círculo)*

Formemos la matriz

```math
\Phi(t) = (x_1(t)\ x_2(t)\ \dots\ x_n(t))
```

```math
\det\Phi(t_0) = W(t_0) = \det(e_1\ e_2 \dots e_n) = \det E = 1 \neq 0
```

$`\Rightarrow x_1(t), x_2(t), \dots, x_n(t)`$ son linealmente independientes $`\Rightarrow`$
$`\Rightarrow \Phi(t)`$ es una matriz fundamental ∎

---

<a id="s18"></a>

## Diapositiva 18 — Solución general de un sistema lineal homogéneo

*PDF: página 18 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Cap. 4 / §2. Tipo de página: diapositiva impresa, 13 / 23.*

**Teorema 4.2.4** Sea $`\Phi(t)`$ una matriz fundamental.

Para toda solución $`x(t)`$ del sistema lineal homogéneo $`\exists`$ un único vector $`c \in \mathbb{R}^n`$ tal que

```math
x(t) = \Phi(t)\cdot c.
```

---

<a id="s19"></a>

## Diapositiva 19 — Demostración del teorema 4.2.4

*PDF: página 19 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

Demostración (teorema 4.2.4):

Sea $`x(t)`$ una solución del sistema lineal homogéneo y sea $`t_0 \in (a,b)`$

Consideremos el sistema algebraico lineal

```math
\Phi(t_0)\cdot C = x(t_0)
```

$`\det\Phi(t_0) = W(t_0) \neq 0 \Rightarrow \exists!`$ una solución $`C^* \in \mathbb{R}^n`$:

```math
\Phi(t_0)\cdot C^* = x(t_0)
```

Consideremos $`\varphi(t) = \Phi(t)\cdot C^*`$

```math
\left.\begin{array}{l} \varphi(t_0) = \Phi(t_0)\cdot C^* = x(t_0)\\ \varphi(t) \text{ es solución del sistema lineal homogéneo} \end{array}\right\} \Rightarrow \text{Por la unicidad } \varphi(t) \equiv x(t)\ \forall t \qquad ∎
```

---

<a id="s20"></a>

## Diapositiva 20 — Forma general de una matriz fundamental

*PDF: página 20 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Cap. 4 / §2. Tipo de página: diapositiva impresa, 14 / 23.*

**Teorema 4.2.5** Sea $`\Phi(t)`$ una matriz fundamental.

El conjunto de todas las matrices fundamentales coincide con el conjunto de las matrices de la forma

```math
\{\Phi(t)\mathbb{A} : \mathbb{A} - \text{matriz constante de tamaño} (n \times n), \det\mathbb{A} \neq 0\}
```

---

<a id="s21"></a>

## Diapositiva 21 — Demostración del teorema 4.2.5 (comienzo)

*PDF: página 21 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

Demostración (teorema 4.2.5):

① Sea $`\Phi_1(t)`$ otra matriz fundamental

```math
\Phi_1(t) = (\varphi_1\ \varphi_2\ \dots\ \varphi_n)
```

*(leyenda en rojo:)* las columnas $`\Phi_1`$ son soluciones del sistema

Por el teorema 4.2.4 $`\exists\, c_1, c_2, \dots c_n \in \mathbb{R}^n`$ tales que

```math
\varphi_1 = \Phi c_1, \quad \varphi_2 = \Phi c_2, \quad \dots, \quad \varphi_n = \Phi c_n
```

Pero entonces

```math
\Phi_1 = (\Phi c_1\ \ \Phi c_2\ \dots\ \Phi c_n) = \Phi\cdot\tilde C
```

```math
\underbrace{\det\Phi_1}_{\neq 0} = \underbrace{\det\Phi}_{\neq 0}\cdot\det\tilde C \Rightarrow \det\tilde C \neq 0
```

---

<a id="s22"></a>

## Diapositiva 22 — Demostración del teorema 4.2.5 (final)

*PDF: página 22 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

$`\Rightarrow`$ obtenemos que toda matriz fundamental $`\Phi_1`$ puede escribirse como

```math
\Phi_1 = \Phi\cdot\tilde C
```

② Recíprocamente: consideremos la matriz $`\Phi(t)\cdot\mathbb{A}`$, donde $`\det\mathbb{A} \neq 0`$, $`\mathbb{A}`$ es una matriz constante $`(n\times n)`$

$`\Rightarrow`$ Cada columna de $`\Phi(t)\cdot\mathbb{A}`$ es combinación lineal de soluciones

```math
\det(\Phi\mathbb{A}) = \underbrace{\det\Phi}_{\neq 0}\cdot\underbrace{\det\mathbb{A}}_{\neq 0} \Rightarrow
```

$`\Rightarrow \det(\Phi\mathbb{A}) \neq 0 \Rightarrow \Phi\mathbb{A}`$ es una matriz fundamental ∎

---

<a id="s23"></a>

## Diapositiva 23 — Teorema 4.2.6 (con demostración)

*PDF: página 23 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Cap. 4 / §2. Tipo de página: diapositiva impresa, 15 / 23, con anotaciones manuscritas.*

*Anotación manuscrita arriba:* $`\dfrac{dx}{dt} = \mathbb{P}(t)x`$, $`\quad x = x(t) \in \mathbb{R}^n`$

**Teorema 4.2.6** $`\Phi`$ es una matriz fundamental $`\quad\Rightarrow\quad \dfrac{d\Phi}{dt} = \mathbb{P}(t)\Phi`$

*Demostración manuscrita en la diapositiva:*

**Demostración** Sea $`\Phi = (\varphi_1, \varphi_2, \dots, \varphi_n)`$

```math
\frac{d\Phi}{dt} = \left(\frac{d\varphi_1}{dt}\ \ \frac{d\varphi_2}{dt}\ \dots\ \frac{d\varphi_n}{dt}\right) =
```

```math
= (\mathbb{P}(t)\varphi_1\ \ \mathbb{P}(t)\varphi_2\ \dots\ \mathbb{P}(t)\varphi_n) = \mathbb{P}(t)\Phi \qquad ∎
```

---

<a id="s24"></a>

## Diapositiva 24 — §3. Sistemas lineales no homogéneos

*PDF: página 24 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Cap. 4 / §3. Sistemas lineales no homogéneos. Tipo de página: diapositiva impresa, 16 / 23.*

```math
\frac{dx}{dt} = \mathbb{P}(t)x + Q(t), \quad Q(t) \in \mathbb{R}^n, \qquad (4.3.1)
```

```math
\frac{dx}{dt} = \mathbb{P}(t)x \qquad (4.3.2)
```

**Teorema 4.3.1** Sea $`\varphi(t)`$ una solución del sistema (4.3.1) y sea $`\Phi(t)`$ una matriz fundamental del sistema homogéneo (4.3.2).

Entonces para toda solución $`x(t)`$ del sistema (4.3.1) *existe un único* vector $`c \in \mathbb{R}^n`$ tal que

```math
x(t) = \Phi(t)c + \varphi(t).
```

---

<a id="s25"></a>

## Diapositiva 25 — Demostración del teorema 4.3.1

*PDF: página 25 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

Demostración (teorema 4.3.1)

Sea $`x(t)`$ una solución arbitraria del sistema lineal no homogéneo $`\dfrac{dx}{dt} = \mathbb{P}(t)x + Q(t)`$

y sea $`\varphi(t)`$ una solución particular del sistema lineal no homogéneo $`\dfrac{dx}{dt} = \mathbb{P}(t)x + Q(t)`$

```math
\left.\begin{array}{l} \dfrac{dx}{dt} = \mathbb{P}(t)x + Q(t)\\[2mm] \dfrac{d\varphi}{dt} = \mathbb{P}(t)\varphi + Q(t) \end{array}\right\} \Rightarrow \frac{d(x-\varphi)}{dt} = \mathbb{P}(t)\cdot(x-\varphi)
```

```math
\Rightarrow \exists!\, c \in \mathbb{R}^n :\quad x - \varphi = \Phi(t)c \qquad ∎
```

---

<a id="s26"></a>

## Diapositiva 26 — Método de Lagrange (método de variación de la constante arbitraria)

*PDF: página 26 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Cap. 4 / §3. Tipo de página: diapositiva impresa, 17 / 23, con una anotación manuscrita (en un recuadro verde).*

Buscaremos una solución particular del sistema (4.3.1) de la forma

```math
\varphi(t) = \Phi(t)\cdot\alpha(t), \qquad \alpha \in C^1([a, b]) - \text{función vectorial},
```

y $`\Phi(t)`$ es una matriz fundamental del sistema (4.3.2).

```math
\mathbb{P}\varphi + Q = \frac{d\varphi}{dt} = \frac{d\Phi}{dt}\alpha + \Phi\frac{d\alpha}{dt} = \mathbb{P}\Phi\alpha + \Phi\frac{d\alpha}{dt} = \mathbb{P}\varphi + \Phi\frac{d\alpha}{dt}
```

```math
\Phi\frac{d\alpha}{dt} = Q \qquad \text{\it (a mano, en un recuadro:)}\ \Phi^{-1}\Bigl(\Phi\frac{d\alpha}{dt}\Bigr) = \Phi^{-1}Q
```

```math
\det\Phi(t) \neq 0 \quad\Rightarrow\quad \exists\,\Phi^{-1}(t) \in C([a, b]) \quad\Rightarrow\quad \frac{d\alpha}{dt} = \Phi^{-1}Q
```

```math
\alpha = \int\Phi^{-1}Q\,dt \quad\Rightarrow\quad \varphi = \Phi\int\Phi^{-1}Q\,dt
```

---

<a id="s27"></a>

## Diapositiva 27 — Ejemplo: ED lineal de primer orden (n = 1)

*PDF: página 27 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

**Ejemplo** Consideremos una ED lineal de primer orden $`(n = 1)`$

```math
\begin{cases} \dfrac{dx}{dt} = p(t)x + q(t), \quad t \in (a,b), \quad x \in \mathbb{R}\\[2mm] \dfrac{dx}{dt} = p(t)x \end{cases}
```

```math
\frac{dx}{dt} = p(t)x \Rightarrow \frac{dx}{x} = p(t)dt \Rightarrow \ln|x| = \int p(t)dt \Rightarrow
```

```math
\Rightarrow x = e^{\int p(t)dt}
```

```math
\Rightarrow \Phi(t) = e^{\int p(t)dt} - \text{«matriz fundamental»}
```

(leyenda: esta solución no se anula)

```math
\underset{\text{solución particular}}{\varphi(t)} = \Bigl[\Phi\int\Phi^{-1}Q\,dt\Bigr] = \underbrace{e^{\int p(t)dt}}_{\Phi}\Bigl(\int\underbrace{e^{-\int p(t)dt}}_{\Phi^{-1}}\cdot\underbrace{q(t)}_{Q}dt\Bigr)
```

---

<a id="s28"></a>

## Diapositiva 28 — Ejemplo (final)

*PDF: página 28 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

```math
\Rightarrow x(t) = \bigl[\Phi(t)\cdot c + \varphi(t)\bigr] =
```

```math
= e^{\int p(t)dt}\cdot c + e^{\int p(t)dt}\Bigl(\int e^{-\int p(t)dt}\cdot q(t)\,dt\Bigr) =
```

```math
= e^{\int p(t)dt}\Bigl[c + \int e^{-\int p(t)dt}\cdot q(t)\,dt\Bigr]
```

---

<a id="s29"></a>

## Diapositiva 29 — §4. Método de Euler

*PDF: página 29 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Cap. 4 / §4. Método de Euler. Tipo de página: diapositiva impresa, 18 / 23, con una anotación manuscrita «$`\dfrac{dx}{dt} = \mathbb{A}\cdot x`$» y $`x(t) = \gamma e^{\lambda t}`$ resaltado.*

El método de Euler es un método para construir $`\Phi(t)`$ cuando $`\mathbb{P}(t) = \mathbb{A} = (a_{ij})`$, $`a_{ij} \in \mathbb{R}`$, es una matriz constante de tamaño $`(n \times n)`$.

Consideremos un vector $`\gamma \in \mathbb{R}^n`$, un número $`\lambda \in \mathbb{C}`$ y la función $`x(t) = \gamma e^{\lambda t}`$.

Surge la pregunta: ¿para qué valores de $`\gamma`$ y $`\lambda`$ la función $`x(t)`$ es solución del sistema?

```math
\frac{d}{dt}\left(\gamma e^{\lambda t}\right) = \gamma\frac{d}{dt}e^{\lambda t} = \lambda\gamma e^{\lambda t} = \mathbb{A}\gamma e^{\lambda t}
```

```math
\gamma e^{\lambda t} - \text{solución} \;\Leftrightarrow\; \mathbb{A}\gamma = \lambda\gamma
```

Nos interesan las soluciones no nulas, es decir, $`\gamma \neq 0`$.

- $`\lambda`$ es un valor propio de la matriz $`\mathbb{A}`$,
- $`\gamma`$ es un vector propio asociado a $`\lambda`$

> [!WARNING]
> **⟦M-L15P29⟧ Aquí $`\gamma \in \mathbb{R}^n`$, aunque $`\lambda \in \mathbb{C}`$; en la [diapositiva 32](#s32), para $`\lambda`$ complejo se toma el vector conjugado $`\bar\gamma`$, es decir, $`\gamma`$ es de hecho complejo. Se transcribe como en la diapositiva.**
>

---

<a id="s30"></a>

## Diapositiva 30 — La ecuación para los valores propios de A

*PDF: página 30 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Cap. 4 / §4. Tipo de página: diapositiva impresa, 19 / 23.*

```math
\mathbb{A}\gamma = \lambda\gamma = \lambda\mathbb{E}\gamma
```

```math
\Updownarrow
```

```math
(\mathbb{A} - \lambda\mathbb{E})\,\gamma = 0, \text{ pues } \gamma \neq 0
```

```math
\Updownarrow
```

```math
\det(\mathbb{A} - \lambda\mathbb{E}) = 0
```

- $`n`$ raíces contadas con multiplicidad.
- Las raíces pueden ser reales o complejas.
- Una raíz compleja siempre aparece junto con su conjugada.

---

<a id="s31"></a>

## Diapositiva 31 — 1. Todos los valores propios de la matriz A son reales y simples

*PDF: página 31 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Cap. 4 / §4. Tipo de página: diapositiva impresa, 20 / 23.*

$`\lambda_1, \dots, \lambda_n`$ son los valores propios de la matriz $`\mathbb{A}`$, $`\forall i, j`$ $`\lambda_i \in \mathbb{R}`$, $`\lambda_i \neq \lambda_j`$, $`i \neq j`$.

Hallamos los vectores propios correspondientes $`\gamma_1, \dots, \gamma_n`$.

Entonces

```math
\Phi(t) = \left(\gamma_1e^{\lambda_1t} \dots \gamma_ne^{\lambda_nt}\right)
```

matriz fundamental.

---

<a id="s32"></a>

## Diapositiva 32 — 2. La matriz A tiene valores propios complejos simples

*PDF: página 32 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Cap. 4 / §4. Tipo de página: diapositiva impresa, 21 / 23.*

$`\lambda = a + bi`$ y sea $`\gamma`$ un vector propio asociado a $`\lambda`$

$`\exists\ \bar\lambda = a - bi`$ y $`\bar\gamma`$ es un vector propio asociado a $`\bar\lambda`$

```math
\mathbb{A}\gamma = \lambda\gamma \quad\Rightarrow\quad \overline{\mathbb{A}\gamma} = \overline{\lambda\gamma} \quad\Rightarrow\quad \mathbb{A}\bar\gamma = \bar\lambda\bar\gamma
```

Consideremos las soluciones complejas $`\varphi(t) = \gamma e^{\lambda t}`$ y $`\overline{\varphi}(t) = \bar\gamma e^{\bar\lambda t}`$

Introducimos las funciones:

```math
\psi_1 = \frac{\varphi + \bar\varphi}{2} = \operatorname{Re}\varphi, \qquad \psi_2 = \frac{\varphi - \bar\varphi}{2i} = \operatorname{Im}\varphi
```

---

<a id="s33"></a>

## Diapositiva 33 — 2. Valores propios complejos simples (continuación)

*PDF: página 33 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Cap. 4 / §4. Tipo de página: diapositiva impresa, 22 / 23.*

$`\psi_1`$ y $`\psi_2`$ son soluciones reales

```math
\Phi(t) = (\varphi\ \bar\varphi\ \varphi_3\ \dots\ \varphi_n) - \text{matriz fundamental}
```

Entonces

```math
\Psi(t) = (\psi_1\ \psi_2\ \varphi_3\ \dots\ \varphi_n)
```

matriz fundamental real.

Podemos proceder así con todas las soluciones complejas conjugadas.

---

<a id="s34"></a>

## Diapositiva 34 — Justificación de la matriz fundamental real

*PDF: página 34 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

```math
\Psi(t) = (\psi_1\ \psi_2\ \varphi_3 \dots \varphi_n), \qquad \Phi(t) = (\varphi\ \bar\varphi\ \varphi_3 \dots \varphi_n)
```

```math
\Psi(t) = \Phi(t)\underbrace{\begin{pmatrix} \frac12 & \frac{1}{2i} & \\ \frac12 & -\frac{1}{2i} & \mathbb{O}\\ & & \\ \mathbb{O} & & \begin{matrix}1 & & \mathbb{O}\\ & \ddots & \\ \mathbb{O} & & 1\end{matrix} \end{pmatrix}}_{C}
```

```math
\psi_1 = \frac{\varphi + \bar\varphi}{2} \qquad \psi_2 = \frac{\varphi - \bar\varphi}{2i}
```

```math
\det C = \begin{vmatrix} \frac12 & \frac{1}{2i}\\ \frac12 & -\frac{1}{2i} \end{vmatrix} = -\frac{1}{2i} \neq 0
```

---

<a id="s35"></a>

## Diapositiva 35 — 3. La matriz A tiene valores propios de multiplicidad k > 1

*PDF: página 35 de `Lec15.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Cap. 4 / §4. Tipo de página: diapositiva impresa, 23 / 23, con una anotación manuscrita (en verde).*

*Anotación manuscrita:* $`\lambda_1`$ es un valor propio de multiplicidad 3; $`\gamma_1(t)`$ es un vector propio; $`\gamma_2(t) = t\gamma_1(t)`$; $`\gamma_3(t) = t^2\gamma_1(t)`$

Buscamos una solución de la forma:

```math
x(t) = \begin{pmatrix} \gamma_1(t)\\ \vdots\\ \gamma_n(t) \end{pmatrix} e^{\lambda t}, \qquad \gamma_m(t) = \sum_{i=0}^{k-1} a_{im}t^i
```

Sustituimos la solución en nuestro sistema e igualamos los coeficientes de las potencias iguales. Obtenemos un sistema (algebraico) de $`nk`$ ecuaciones con $`nk`$ incógnitas.

El rango de la matriz de coeficientes del sistema algebraico obtenido es $`= nk - k`$.

Esto significa que $`k`$ incógnitas pueden elegirse arbitrariamente y las demás quedan determinadas de manera única.

> [!WARNING]
> **⟦A-L15P35⟧ En la fórmula impresa $`\gamma_1(t),\dots,\gamma_n(t)`$ son las componentes de un mismo vector solución (polinomios de grado $`\le k-1`$), mientras que en la anotación manuscrita $`\gamma_1,\gamma_2,\gamma_3`$ son vectores distintos ($`\gamma_2 = t\gamma_1`$, $`\gamma_3 = t^2\gamma_1`$). Las notaciones de la diapositiva no concuerdan; la afirmación sobre el rango $`nk-k`$ no se demuestra en las diapositivas. Se transcribe como en la diapositiva.**
>
