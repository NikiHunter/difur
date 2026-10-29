---
title: "Lección 4"
lecture: 4
date: 2025-09-25
source: "[[Lec04.pdf]]"
pdf_pages: 11
printed_slides: 7
type: transcripción-fuente
stage: 1
tags: [diffeq, lección, fuente, parte-1]
---

# Lección 4 — Ecuaciones lineales de primer orden, ecuación integral equivalente, teorema de Peano

> [!info] Fuente y numeración
> Archivo `Источники/PDF/Lec04.pdf`, **11 páginas de PDF**. La numeración `## Diapositiva N` y `^sN` sigue las páginas físicas del PDF; los mismos números se usan en `#page=N`.
> El pie de las diapositivas impresas indica «7»: es el contador de diapositivas impresas; las pizarras manuscritas se intercalan entre ellas y no tienen numeración propia, por lo que el contador no coincide con el número de páginas del PDF (11).
> Fecha en la portada: 2025-09-25. Véase también [[Manifiesto de fuentes|MANIFEST]] y [[Registro de incidencias]].

> [!warning] Cómo leer las fórmulas
> La capa de texto del PDF usa fuentes Computer Modern, por lo que los símbolos matemáticos se extraen con distorsiones. Todas las fórmulas marcadas con `⟦F-…⟧` se restauraron a partir del renderizado visual de la página y deben cotejarse con el PDF incrustado. Las pizarras manuscritas se transcribieron a mano.

---

## Diapositiva 1 — Ecuaciones diferenciales ^s1

![[Lec04.pdf#page=1&height=400]]

*Tipo de página: diapositiva impresa.*

lección 4 25 de septiembre de 2025

---

## Diapositiva 2 — Cita del día: ^s2

![[Lec04.pdf#page=2&height=400]]

*Sección: Capítulo 1. EDO de primer orden. Tipo de página: diapositiva impresa.*

Todo lo que pasa, pasa para bien. Solo que no siempre para el suyo.

---

## Diapositiva 3 — Objetivo de la lección: ^s3

![[Lec04.pdf#page=3&height=400]]

*Sección: Capítulo 1. EDO de primer orden. Tipo de página: diapositiva impresa.*

Continuaremos con los tipos integrables de ED de primer orden.

Enunciaremos el teorema de Peano y empezaremos a demostrarlo.

---

## Diapositiva 4 — Ecuación lineal ^s4

![[Lec04.pdf#page=4&height=400]]

*Sección: Capítulo 1. EDO de primer orden / §3. Tipos integrables de ED de primer orden. Tipo de página: diapositiva impresa.*

$$G=(a,b)\times\mathbb{R},\qquad p,q\in C(a,b),\qquad y'=p(x)y+q(x).$$

La solución general de la ecuación lineal viene dada por la fórmula
$$y=e^{\int p(x)dx}\left(C+\int e^{-\int p(x)dx}q(x)dx\right).$$

La solución del problema de Cauchy con datos iniciales $(x_0,y_0)$ para la ecuación lineal viene dada por la fórmula
$$y=e^{\int_{x_0}^{x}p(t)dt}\left(y_0+\int_{x_0}^{x}e^{-\int_{x_0}^{s}p(t)dt}q(s)ds\right).$$

---

## Diapositiva 5 — Método de variación de la constante, paso 1 (pizarra) ^s5

![[Lec04.pdf#page=5&height=400]]

*Tipo de página: pizarra manuscrita (sin capa de texto).*

$y'=p(x)y+q(x)$. Hagamos $y(x)=u(x)\cdot v(x)$:
$$u'v+v'u=p(x)uv+q(x),\qquad u'v+u\,(v'-p\,v)=q.$$

Elegimos $v$ de modo que $v'-pv=0$: $v'-pv=\dfrac{dv}{dx}-p\,v=0$ $\Rightarrow$ $\dfrac{dv}{v}=p(x)dx$ $\Rightarrow$ $\ln|v|=\int p(x)dx+C\quad(*)$.

Nos basta con una función $v$ así, por eso hacemos $C=0$ en $(*)$:
$$\boxed{v(x)=e^{\int p(x)dx}}$$
$\Rightarrow u'\cdot v=q(x)$, y la función $v$ ya la conocemos.

---

## Diapositiva 6 — Método de variación de la constante, paso 2 (pizarra) ^s6

![[Lec04.pdf#page=6&height=400]]

*Tipo de página: pizarra manuscrita (sin capa de texto).*

$\Rightarrow\dfrac{du}{dx}\cdot v=q(x)$ $\Rightarrow$ $du=v^{-1}(x)q(x)dx$ $\Rightarrow$ $\boxed{u(x)=\displaystyle\int\frac{q(x)}{v(x)}dx+C}$.

Así, $y=u\cdot v$, $v(x)=e^{\int p(x)dx}$ $\Rightarrow$ $\dfrac{1}{v(x)}=e^{-\int p(x)dx}$, $u(x)=\displaystyle\int e^{-\int p(x)dx}q(x)dx+C$.

$$\boxed{y=e^{\int p(x)dx}\left[C+\int e^{-\int p(x)dx}q(x)dx\right]}$$

---

## Diapositiva 7 — §4. Teorema de Peano ^s7

![[Lec04.pdf#page=7&height=400]]

*Sección: Capítulo 1. EDO de primer orden / §4. Teorema de Peano. Tipo de página: diapositiva impresa.*

$$
\frac{dx}{dt}=f(t,x),\qquad f\in C(G),\qquad G\subset\mathbb{R}^2_{t,x} \qquad (1.4.1)
$$

**Teorema 1.4.1 (teorema de Peano).** Sea $f\in C(G)$. Entonces $\forall(t_0,x_0)\in G$ existe una solución del problema de Cauchy con datos iniciales $(t_0,x_0)$.

---

## Diapositiva 8 — Ecuación integral ^s8

![[Lec04.pdf#page=8&height=400]]

*Sección: Capítulo 1. EDO de primer orden / §4. Teorema de Peano. Tipo de página: diapositiva impresa.*

$$\varphi(t)=x_0+\int_{t_0}^{t}f(s,\varphi(s))ds\tag{1.4.2}$$

**Definición 1.4.1.** Una función $\varphi=\varphi(t)$ se llama solución de la ecuación integral (1.4.2) en $(a,b)$ si $\varphi\in C(a,b)$; $(t,\varphi(t))\in G$ para $t\in(a,b)$; $\forall t\in(a,b)$ se cumple la igualdad (1.4.2).

> [!warning] ⟦F-L04P08⟧ Al extraer el texto se obtuvo $f(x,\varphi(s))$ en lugar de $f(s,\varphi(s))$. Aquí se restaura la notación estándar según el lema 1.4.1 y las pizarras manuscritas; es necesario cotejar con el PDF.

---

## Diapositiva 9 — Ecuación integral equivalente ^s9

![[Lec04.pdf#page=9&height=400]]

*Sección: Capítulo 1. EDO de primer orden / §4. Teorema de Peano. Tipo de página: diapositiva impresa.*

**Lema 1.4.1 (de la ecuación integral equivalente).** $\varphi(t)$ es solución del problema de Cauchy para la ecuación (1.4.1) con datos iniciales $(t_0,x_0)$ $\Longleftrightarrow$ $\varphi(t)$ es solución de la ecuación integral (1.4.2).

---

## Diapositiva 10 — Demostración del lema 1.4.1, necesidad (pizarra) ^s10

![[Lec04.pdf#page=10&height=400]]

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**Demostración (lema 1.4.1).** Ⓝ $\varphi(t)$ es solución de la ecuación $\dfrac{dx}{dt}=f(t,x)$ en $(a,b)$ $\Rightarrow$ 1) $\exists\,\varphi'$ $\forall t\in(a,b)$; 2) $(t,\varphi(t))\in G$ $\forall t\in(a,b)$; 3) $\varphi'(t)=f(t,\varphi(t))$ $\forall t\in(a,b)$.

$$\int_{t_0}^{t}\varphi'(s)ds=\int_{t_0}^{t}f(s,\varphi(s))ds,\qquad\underbrace{\int_{t_0}^{t}\varphi'(s)ds}_{\varphi(t)-\varphi(t_0)}\Rightarrow\;\varphi(t)=\varphi(t_0)+\int_{t_0}^{t}f(s,\varphi(s))ds.$$

---

## Diapositiva 11 — Demostración del lema 1.4.1, suficiencia (pizarra) ^s11

![[Lec04.pdf#page=11&height=400]]

*Tipo de página: pizarra manuscrita (sin capa de texto).*

Ⓢ $\varphi(t)$ es solución de la ecuación integral $\varphi(t)=x_0+\displaystyle\int_{t_0}^{t}f(s,\varphi(s))ds$ $\Rightarrow$

1) $f\in C(G)$, $\varphi\in C^1(G)$ $\Rightarrow\exists\,\varphi'$; 2) $(t,\varphi(t))\in G$;

3) $\varphi(t)=x_0+\displaystyle\int_{t_0}^{t}f(s,\varphi(s))ds\;\Big|\;\dfrac{d}{dt}$ $\Rightarrow$ $\varphi'(t)=f(t,\varphi(t))$.

> [!warning] ⟦F-L04P11⟧ En el punto 1 manuscrito la clase de regularidad $\varphi$ se lee como $C^1(G)$; el superíndice está escrito de forma ilegible.

---
