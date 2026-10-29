---
title: "Lección 14"
lecture: 14
date: 2025-12-11
source: "[[Lec14.pdf]]"
pdf_pages: 9
printed_slides: 6
type: transcripción-fuente
stage: 1
tags: [diffeq, lección, fuente, parte-2]
---

# Lección 14 — Ecuaciones lineales no homogéneas de orden n: solución general, método de Lagrange

> [!info] Fuente y numeración
> Archivo `Источники/PDF/Lec14.pdf` (nombre original `ode25_26_lecture_14_notes.pdf`), **9 páginas de PDF**. La numeración `## Diapositiva N` y `^sN` sigue las páginas físicas del PDF; los mismos números se usan en `#page=N`.
> 6 diapositivas impresas (contador `k / 6`), 3 pizarras manuscritas (páginas 6, 8, 9).
> Fecha en la portada: 11 de diciembre de 2025. Véase también [[Manifiesto de fuentes|MANIFEST]] y [[Registro de incidencias]].

---

## Diapositiva 1 — Ecuaciones diferenciales ^s1

![[Lec14.pdf#page=1&height=400]]

*Tipo de página: diapositiva impresa (portada), 1 / 6.*

Ecuaciones diferenciales. Lección 14. 11 de diciembre de 2025. © D. E. Apushkinskaya (RUDN).

---

## Diapositiva 2 — Cita del día: ^s2

![[Lec14.pdf#page=2&height=400]]

*Tipo de página: diapositiva impresa, 2 / 6. La cita se da como imagen (un gato tomando el té), decorativa y no extraída; el texto de la imagen:*

«Nuestra vida es interesante pero estresante. Por eso somos alegres pero malhumorados.»

---

## Diapositiva 3 — Objetivo de la lección: ^s3

![[Lec14.pdf#page=3&height=400]]

*Tipo de página: diapositiva impresa, 3 / 6.*

- Conoceremos el método de variación de las constantes arbitrarias para obtener una solución de una ecuación lineal no homogénea de orden $n$ con coeficientes constantes.

> [!warning] ⟦A-L14P03⟧ El objetivo de la lección dice «con coeficientes constantes», pero en la ecuación (3.4.1) y en el teorema 3.4.2 ([[Lec14-es#^s4|diapositiva 4]], [[Lec14-es#^s7|diapositiva 7]]) los coeficientes $p_i(t)$ son variables. Se transcribe como en la diapositiva.

---

## Diapositiva 4 — §4. Ecuaciones diferenciales lineales no homogéneas de orden n (EDLNH-n) ^s4

![[Lec14.pdf#page=4&height=400]]

*Sección: Cap. 3. ED lineales de orden superior / §4. EDLNH-n. Tipo de página: diapositiva impresa, 4 / 6.*

$$
x^{(n)} + p_1(t)x^{(n-1)} + \dots + p_n(t)x = q(t), \qquad (3.4.1)
$$

$$
p_1, \dots, p_n, q \in C(a, b)
$$

Consideremos la EDLH-n asociada

$$
x^{(n)} + p_1(t)x^{(n-1)} + \dots + p_n(t)x = 0. \qquad (3.4.2)
$$

---

## Diapositiva 5 — Solución general de una EDLNH-n ^s5

![[Lec14.pdf#page=5&height=400]]

*Sección: Cap. 3 / §4. EDLNH-n. Tipo de página: diapositiva impresa, 5 / 6.*

**Teorema 3.4.1** Sea $y_1, \dots, y_n$ un SFS de la ecuación lineal homogénea (3.4.2), y sea $\psi(t)$ una solución particular de la ecuación (3.4.1).

Entonces para toda solución $x(t)$ de la ecuación (3.4.1) existe un único conjunto de constantes $c_1, \dots, c_n$ tal que

$$
x(t) = \psi(t) + c_1y_1(t) + \dots + c_ny_n(t).
$$

---

## Diapositiva 6 — Demostración del teorema 3.4.1 ^s6

![[Lec14.pdf#page=6&height=400]]

*Tipo de página: pizarra manuscrita.*

Demostración (teorema 3.4.1):

$\psi$ es una solución particular, es decir,

$$
\psi^{(n)} + p_1\psi^{(n-1)} + \dots + p_n\psi = q \qquad (*)
$$

Consideremos otra solución $x = x(t)$

$$
x^{(n)} + p_1x^{(n-1)} + \dots + p_nx = q \qquad (**)
$$

$$
(**) - (*) = (x-\psi)^{(n)} + p_1(x-\psi)^{(n-1)} + \dots + p_n(x-\psi) = 0
$$

$\Rightarrow (x-\psi)$ es solución de la ecuación homogénea (3.4.2)

Por el teorema sobre la solución general de una EDLH-$n$ $\Rightarrow$

$\Rightarrow \exists$ un único conjunto $c_1, c_2, \dots, c_n$:

$$
x - \psi \equiv c_1y_1 + c_2y_2 + \dots + c_ny_n \qquad ∎
$$

---

## Diapositiva 7 — Método de Lagrange (método de variación de las constantes arbitrarias) ^s7

![[Lec14.pdf#page=7&height=400]]

*Sección: Cap. 3 / §4. EDLNH-n. Tipo de página: diapositiva impresa, 6 / 6, con una anotación manuscrita «$\alpha_1' = \alpha_1'(t)$» (una flecha hacia la primera ecuación del sistema).*

Sea $y_1, \dots, y_n$ un SFS de la ecuación lineal homogénea (3.4.2).

**Teorema 3.4.2** Supongamos que las funciones $\alpha_1(t), \dots, \alpha_n(t) \in C^1(a, b)$ satisfacen el sistema de ecuaciones

$$
\begin{cases}
\alpha_1'y_1 + \dots + \alpha_n'(t)y_n = 0\\
\alpha_1'y_1' + \dots + \alpha_n'(t)y_n' = 0\\
\dots\dots\dots\dots\dots\dots\dots\dots\\
\alpha_1'y_1^{(n-2)} + \dots + \alpha_n'(t)y_n^{(n-2)} = 0\\
\alpha_1'y_1^{(n-1)} + \dots + \alpha_n'(t)y_n^{(n-1)} = q
\end{cases}
$$

Entonces la función $\psi = \alpha_1y_1 + \dots + \alpha_ny_n$ es solución de la ecuación (3.4.1).

---

## Diapositiva 8 — Demostración del teorema 3.4.2 (comienzo) ^s8

![[Lec14.pdf#page=8&height=400]]

*Tipo de página: pizarra manuscrita.*

Demostración (teorema 3.4.2):

Mostremos que $\psi = \alpha_1(t)y_1(t) + \dots + \alpha_n(t)y_n(t)$ es solución de (3.4.1)

$$
\psi' = \alpha_1y_1' + \dots + \alpha_ny_n' + \underbrace{\alpha_1'y_1 + \dots + \alpha_n'y_n}_{\overset{\shortparallel}{0}\ \text{por la hipótesis del teorema 3.4.2}}
$$

$$
\psi'' = \alpha_1y_1'' + \dots + \alpha_ny_n'' + \underbrace{\alpha_1'y_1' + \dots + \alpha_n'y_n'}_{\overset{\shortparallel}{0}}
$$

$$
\dots\dots\dots\dots\dots\dots\dots
$$

$$
\psi^{(n)} = \alpha_1y_1^{(n)} + \dots + \alpha_ny_n^{(n)} + \underbrace{\alpha_1'y_1^{(n-1)} + \dots + \alpha_n'y_n^{(n-1)}}_{\overset{\shortparallel}{q(t)}}
$$

Sustituimos $\psi$ en la ecuación

$$
\psi^{(n)} + p_1(t)\psi^{(n-1)} + \dots + p_n(t)\psi =
$$

---

## Diapositiva 9 — Demostración del teorema 3.4.2 (final); ejemplo para n = 2 ^s9

![[Lec14.pdf#page=9&height=400]]

*Tipo de página: pizarra manuscrita.*

$$
= \alpha_1\underbrace{\bigl(y_1^{(n)} + p_1(t)y_1^{(n-1)} + \dots + p_n(t)y_1\bigr)}_{\overset{\shortparallel}{0}} +
$$

$$
+ \alpha_2\underbrace{(\dots\dots)}_{=0} + \dots + \alpha_n\underbrace{(\dots\dots)}_{=0} + q(t) = q(t) \qquad ∎
$$

**Ejemplo:** $x'' + p_1(t)x' + p_2(t)x = f(t)$

$$
\begin{cases} x_1\alpha_1' + x_2\alpha_2' = 0\\ x_1'\alpha_1' + x_2'\alpha_2' = f(t) \end{cases}
\Rightarrow\quad
\alpha_1'(t) = -\frac{x_2f(t)}{W[x_1x_2]}, \qquad \alpha_2'(t) = -\frac{x_1f(t)}{W[x_1x_2]}
$$

$$
\Rightarrow \quad \alpha_1(t) = -\int\frac{x_2f(t)}{W[x_1,x_2]}\,dt + C_1
$$

$$
\alpha_2(t) = -\int\frac{x_1f(t)}{W[x_1,x_2]}\,dt + C_2
$$

> [!warning] ⟦M-L14P09⟧ Probable error de signo: para $W[x_1,x_2] = x_1x_2' - x_2x_1'$, la regla de Cramer aplicada a este sistema da $\alpha_1' = -\dfrac{x_2f}{W}$, pero $\alpha_2' = +\dfrac{x_1f}{W}$. En la pizarra $\alpha_2'$ y $\alpha_2$ llevan el signo «$-$». La definición de $W[x_1,x_2]$ no se da en la pizarra. Se transcribe como en la pizarra; no se corrige.
