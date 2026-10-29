---
title: "Lección 12"
lecture: 12
date: 2025-11-20
source: "[[Lec12.pdf]]"
pdf_pages: 14
printed_slides: 8
type: transcripción-fuente
stage: 1
tags: [diffeq, lección, fuente, parte-2]
---

# Lección 12 — Ecuación lineal homogénea de orden n: el operador L, el wronskiano, el SFS

> [!info] Fuente y numeración
> Archivo `Источники/PDF/Lec12.pdf` (nombre original `ode25_26_lecture_12_notes.pdf`), **14 páginas de PDF**. La numeración `## Diapositiva N` y `^sN` sigue las páginas físicas del PDF; los mismos números se usan en `#page=N`.
> 8 diapositivas impresas (contador `k / 8`), 6 pizarras manuscritas (páginas 6, 9–12, 14).
> Fecha en la portada: 20 de noviembre de 2025. En la cabecera de las diapositivas 4–8 el título de la subsección se superpone al borde superior y no se lee; solo se ve «(ОЛДУ-$n$)», es decir, (EDLH-n) — ⟦S-L12P04⟧. Véase también [[Manifiesto de fuentes|MANIFEST]] y [[Registro de incidencias]].

> [!note] Notación
> Las diapositivas usan ambas abreviaturas, «ОЛДУ-$n$» y «ОДЛУ-$n$»; las dos significan ED lineal homogénea de orden $n$ — ⟦S-L12P05⟧. La transcripción rusa las conserva como en las diapositivas; esta traducción usa EDLH-n para ambas.

---

## Diapositiva 1 — Ecuaciones diferenciales ^s1

![[Lec12.pdf#page=1&height=400]]

*Tipo de página: diapositiva impresa (portada), 1 / 8.*

Ecuaciones diferenciales. Lección 12. 20 de noviembre de 2025. © D. E. Apushkinskaya (RUDN).

---

## Diapositiva 2 — Cita del día: ^s2

![[Lec12.pdf#page=2&height=400]]

*Tipo de página: diapositiva impresa, 2 / 8.*

«Principio de Arnold: si un concepto lleva nombre de persona, ese no es el nombre de su descubridor.» (V. I. Arnold)

---

## Diapositiva 3 — Objetivo de la lección: ^s3

![[Lec12.pdf#page=3&height=400]]

*Tipo de página: diapositiva impresa, 3 / 8.*

Analizaremos las propiedades del operador que genera las ecuaciones lineales homogéneas de orden $n$. Introduciremos el concepto de determinante de Wronski.

Demostraremos el teorema sobre la dependencia lineal de las soluciones de las ecuaciones lineales homogéneas de orden $n$.

Introduciremos el concepto de sistema fundamental de soluciones y demostraremos el teorema de existencia de un SFS.

---

## Diapositiva 4 — §2. Ecuación lineal homogénea de orden n ^s4

![[Lec12.pdf#page=4&height=400]]

*Sección: Cap. 3. ED lineales de orden superior / (EDLH-$n$). Tipo de página: diapositiva impresa, 4 / 8.*

$$
x^{(n)} + p_1(t)x^{(n-1)} + \dots + p_n(t)x = 0,
$$

$$
p_1, \dots, p_n \in C((a, b))
$$

Consideremos el operador $L : C^n((a, b)) \to C((a, b))$,

$$
L(x) := x^{(n)} + p_1(t)x^{(n-1)} + \dots + p_n(t)x
$$

$$
x \in C^n((a, b))
$$

$$
x(t) - \text{solución de la EDLH} - n \quad \Leftrightarrow \quad L(x(t)) \equiv 0
$$

---

## Diapositiva 5 — Propiedades del operador L ^s5

![[Lec12.pdf#page=5&height=400]]

*Sección: Cap. 3 / (EDLH-$n$). Tipo de página: diapositiva impresa, 5 / 8, con una anotación manuscrita.*

**Teorema 3.2.1** $L$ es un operador lineal.

*Anotación manuscrita junto al teorema:*
$x_1 = x_1(t) \in C^n(a,b)$, $x_2 = x_2(t) \in C^n(a,b)$, $\alpha \in \mathbb{R}$

$$
\begin{cases} L(x_1+x_2) = L(x_1) + L(x_2)\\ L(\alpha x_1) = \alpha L(x_1) \end{cases}
$$

**Corolario 3.2.1** El conjunto de soluciones de una EDLH-n es un espacio lineal.

**Observación** Sean $x_1, \dots, x_l$ soluciones de la EDLH-$n$, $c_1, \dots, c_l \in \mathbb{R}$. Entonces $c_1x_1 + \dots + c_lx_l$ también es solución de la EDLH-$n$.

---

## Diapositiva 6 — Independencia lineal y dependencia lineal ^s6

![[Lec12.pdf#page=6&height=400]]

*Tipo de página: pizarra manuscrita.*

**Independencia lineal** $x_1(t), x_2(t), \dots, x_n(t)$ en $(a,b)$

$\Updownarrow$

$c_1x_1(t) + c_2x_2(t) + \dots + c_nx_n(t) \equiv 0$ en $(a,b)$ $\Rightarrow c_1 = c_2 = \dots = c_n = 0$

---

**Dependencia lineal** de $x_1(t), \dots, x_n(t)$ en $(a,b)$ si $\exists\, c_1, \dots, c_n$ tales que

$$
|c_1| + |c_2| + \dots + |c_n| \neq 0 \quad \text{y}
$$

$$
c_1x_1(t) + c_2x_2(t) + \dots + c_nx_n(t) \equiv 0 \quad \text{en } (a,b)
$$

---

## Diapositiva 7 — Determinante de Wronski ^s7

![[Lec12.pdf#page=7&height=400]]

*Sección: Cap. 3 / (EDLH-$n$). Tipo de página: diapositiva impresa, 6 / 8.*

Consideremos $n$ soluciones de la EDLH-n $x_1(t), \dots, x_n(t)$.

**Definición 3.2.1** La función escalar

$$
\mathcal{W}(t) := \begin{vmatrix} x_1(t) & \dots & x_n(t)\\ x_1'(t) & \dots & x_n'(t)\\ \vdots & \vdots & \vdots\\ x_1^{(n-1)}(t) & \dots & x_n^{(n-1)}(t) \end{vmatrix}
$$

se llama *determinante de Wronski* o *wronskiano* de nuestro sistema de ecuaciones.

---

## Diapositiva 8 — Teorema 3.2.2 y corolario 3.2.2 ^s8

![[Lec12.pdf#page=8&height=400]]

*Sección: Cap. 3 / (EDLH-$n$). Tipo de página: diapositiva impresa, 7 / 8.*

**Teorema 3.2.2** Los tres enunciados siguientes son equivalentes:

1. $x_1(t), \dots, x_n(t)$ son linealmente dependientes $(a, b)$.
2. $\mathcal{W}(t) \equiv 0$ $\forall t \in (a, b)$.
3. $\exists\, t_0 \in (a, b) :\ \mathcal{W}(t_0) = 0$.

**Corolario 3.2.2** Los tres enunciados siguientes son equivalentes:

1. $x_1(t), \dots, x_n(t)$ son linealmente independientes $(a, b)$.
2. $\exists\, t_0 \in (a, b) :\ \mathcal{W}(t_0) \neq 0$.
3. $\mathcal{W}(t) \neq 0$ $\forall t \in (a, b)$.

---

## Diapositiva 9 — Demostración del teorema 3.2.2: ①⇒② ^s9

![[Lec12.pdf#page=9&height=400]]

*Tipo de página: pizarra manuscrita.*

Demostración (teorema 3.2.2)

*Esquema en la esquina superior derecha: ① ⇒ ② ⇒ ③ ⇒ ①; la flecha ② ⇒ ③ lleva la etiqueta «evidente».*

① $\Rightarrow$ ②

$x_1(t), x_2(t), \dots, x_n(t)$ son linealmente dependientes en $(a,b)$
$\Rightarrow \exists\, C_1, C_2, \dots, C_n \in \mathbb{R}$ tales que $|C_1| + |C_2| + \dots + |C_n| \neq 0$

$$
(*)\quad
\begin{cases}
C_1x_1(t) + C_2x_2(t) + \dots + C_nx_n(t) = 0 \qquad \forall t \in (a,b)\\
c_1x_1'(t) + c_2x_2'(t) + \dots + c_nx_n'(t) = 0\\
\dots\dots\dots\dots\dots\dots\dots\dots\dots\dots\\
c_1x_1^{(n-1)}(t) + c_2x_2^{(n-1)}(t) + \dots + c_nx_n^{(n-1)}(t) = 0
\end{cases}
$$

---

## Diapositiva 10 — Demostración del teorema 3.2.2: ①⇒② (final), ③⇒① (comienzo) ^s10

![[Lec12.pdf#page=10&height=400]]

*Tipo de página: pizarra manuscrita.*

Consideremos el sistema $(*)$ como un sistema de ecuaciones algebraicas lineales homogéneas con incógnitas $C_1, \dots, C_n$.

Sabemos: $c_1, c_2, \dots, c_n$ existen y a la vez $\neq 0$ (pues $|C_1| + \dots + |C_n| \geq 0$)

> [!warning] ⟦T-L12P10⟧ En el paréntesis pone «$|C_1| + \dots + |C_n| \geq 0$»; por el sentido (y por la [[Lec12-es#^s9|diapositiva 9]]) es $\neq 0$. Se transcribe como en la pizarra.

$\Rightarrow$ El determinante de la matriz de los coeficientes de $c_1, c_2, \dots, c_n$ es igual a $0$ $\Rightarrow$

$$
\Rightarrow \quad \mathcal{W}(t) = 0 \qquad \forall t \in (a,b)
$$

③ $\Rightarrow$ ① Consideremos el sistema algebraico

$$
(**)\quad
\begin{cases}
C_1x_1(t_0) + C_2x_2(t_0) + \dots + C_nx_n(t_0) = 0\\
C_1x_1'(t_0) + C_2x_2'(t_0) + \dots + C_nx_n'(t_0) = 0\\
\dots\dots\dots\dots\dots\dots\dots\dots\dots\dots\\
C_1x_1^{(n-1)}(t_0) + \dots + C_nx_n^{(n-1)}(t_0) = 0
\end{cases}
$$

---

## Diapositiva 11 — Demostración del teorema 3.2.2: ③⇒① (continuación) ^s11

![[Lec12.pdf#page=11&height=400]]

*Tipo de página: pizarra manuscrita.*

Se sabe que $\mathcal{W}(t_0) = 0$ $\Rightarrow$
$\Rightarrow \exists\, \tilde C_1, \tilde C_2, \dots, \tilde C_n :\ |\tilde C_1| + |\tilde C_2| + \dots + |\tilde C_n| \neq 0$
que forman una solución del sistema de ecuaciones algebraicas $(**)$

Consideremos $x(t) = \tilde C_1x_1(t) + \tilde C_2x_2(t) + \dots + \tilde C_nx_n(t)$

1. $x(t)$ es solución de la EDLH-$n$.
2. $x(t_0) = \tilde C_1x_1(t_0) + \dots + \tilde C_nx_n(t_0) = 0$ según ③
   $x'(t_0) = 0$
   $\vdots$
   $x^{(n-1)}(t_0) = 0$

Pero, por otro lado, $x^*(t) \equiv 0$ es solución de la EDLH-$n$

Comparemos ahora $x(t) = \tilde C_1x_1(t) + \dots + \tilde C_nx_n(t)$ y $x^*(t)$

---

## Diapositiva 12 — Demostración del teorema 3.2.2 (final) y del corolario 3.2.2 ^s12

![[Lec12.pdf#page=12&height=400]]

*Tipo de página: pizarra manuscrita.*

Observemos que

$$
\left.\begin{array}{l} x^*(t_0) = 0\\ (x^*)'(t_0) = 0\\ \quad\vdots\\ (x^*)^{(n-1)}(t_0) = 0 \end{array}\right\}
\Rightarrow \text{por el teorema de unicidad del problema de Cauchy con datos iniciales } (t_0, 0, \dots, 0) \Rightarrow x(t) \equiv x^*(t) = 0
$$

$\Rightarrow x(t) = \tilde C_1x_1(t) + \dots + \tilde C_nx_n(t) \equiv 0$ en $(a,b)$, $\quad |\tilde C_1| + \dots + |\tilde C_n| \neq 0$

$\Rightarrow x_1(t), x_2(t), \dots, x_n(t)$ son linealmente dependientes ∎

**Demostración (corolario 3.2.2)** Se sigue de que las negaciones de enunciados equivalentes también son equivalentes. ∎

---

## Diapositiva 13 — Sistema fundamental de soluciones (SFS) ^s13

![[Lec12.pdf#page=13&height=400]]

*Sección: Cap. 3 / (EDLH-$n$). Tipo de página: diapositiva impresa, 8 / 8.*

**Definición 3.2.2** Un conjunto de $n$ soluciones linealmente independientes de una EDLH-n se llama *sistema fundamental de soluciones*.

**Teorema 3.2.3** Toda EDLH-n tiene un sistema fundamental de soluciones.

---

## Diapositiva 14 — Demostración del teorema 3.2.3 ^s14

![[Lec12.pdf#page=14&height=400]]

*Tipo de página: pizarra manuscrita.*

Demostración (teorema 3.2.3) Consideremos una EDLH-$n$ arbitraria en $(a,b)$.

Planteamos para esta ecuación los siguientes problemas de Cauchy

| $t_0 \in (a,b)$ | $t_0$ | … | $t_0$ |
|---|---|---|---|
| $x_0 = 1$, $x_0' = 0$, …, $x_0^{(n-1)} = 0$ — columna $(1,0,\dots,0)^T$ | $x_0 = 0$, $x_0' = 1$, …, $x_0^{(n-1)} = 0$ — columna $(0,1,0,\dots,0)^T$ | … | $x_0 = 0$, $x_0' = 0$, …, $x_0^{(n-1)} = 1$ — columna $(0,\dots,0,1)^T$ |
| $\Downarrow$ $\exists\,\varphi_1(t)$ es solución del problema de Cauchy | $\Downarrow$ $\exists\,\varphi_2(t)$ es solución del problema de Cauchy | … | $\Downarrow$ $\exists\,\varphi_n(t)$ es solución del problema de Cauchy |

$$
\mathcal{W}(t_0) = \begin{vmatrix} 1 & 0 & \dots & 0\\ 0 & 1 & & 0\\ \vdots & 0 & \ddots & \\ 0 & 0 & & 1 \end{vmatrix} = 1 \neq 0 \Rightarrow \varphi_1, \varphi_2, \dots \varphi_n \text{ son linealmente independientes}
$$

$\Rightarrow$ SFS ∎
