---
title: "Lección 2"
lecture: 2
date: 2025-09-11
source: "[[Lec02.pdf]]"
pdf_pages: 24
printed_slides: 16
type: transcripción-fuente
stage: 1
tags: [diffeq, lección, fuente, parte-1]
---

# Lección 2 — Campo de direcciones e isoclinas, forma simétrica, puntos no singulares, existencia y unicidad, integral de una ecuación

> [!info] Fuente y numeración
> Archivo `Источники/PDF/Lec02.pdf`, **24 páginas de PDF**. La numeración `## Diapositiva N` y `^sN` sigue las páginas físicas del PDF; los mismos números se usan en `#page=N`.
> El pie de las diapositivas impresas indica «16»: es el contador de diapositivas impresas; las pizarras manuscritas se intercalan entre ellas y no tienen numeración propia, por lo que el contador no coincide con el número de páginas del PDF (24).
> Fecha en la portada: 2025-09-11. Véase también [[Manifiesto de fuentes|MANIFEST]] y [[Registro de incidencias]].

> [!warning] Cómo leer las fórmulas
> La capa de texto del PDF usa fuentes Computer Modern, por lo que los símbolos matemáticos se extraen con distorsiones. Todas las fórmulas marcadas con `⟦F-…⟧` se restauraron a partir del renderizado visual de la página y deben cotejarse con el PDF incrustado. Las pizarras manuscritas se transcribieron a mano.

---

## Diapositiva 1 — Ecuaciones diferenciales ^s1

![[Lec02.pdf#page=1&height=400]]

*Tipo de página: diapositiva impresa.*

lección 2 11 de septiembre de 2025

---

## Diapositiva 2 — Cita del día: ^s2

![[Lec02.pdf#page=2&height=400]]

*Sección: Capítulo 1. EDO de primer orden. Tipo de página: diapositiva impresa.*

Haz lo que debas, pase lo que pase. Marco Aurelio

---

## Diapositiva 3 — Objetivo de la lección: ^s3

![[Lec02.pdf#page=3&height=400]]

*Sección: Capítulo 1. EDO de primer orden. Tipo de página: diapositiva impresa.*

Demostraremos el enunciado sobre los elementos del campo de direcciones y las curvas integrales. Analizaremos el método de las isoclinas.

Analizaremos las ED de primer orden en forma simétrica.

Demostraremos teoremas de existencia y unicidad de la solución del problema de Cauchy.

Introduciremos el concepto de integral de una ecuación en forma simétrica.

---

## Diapositiva 4 — Campo de direcciones ^s4

![[Lec02.pdf#page=4&height=400]]

*Sección: Capítulo 1. EDO de primer orden / §1. EDO de primer orden resuelta respecto a la derivada. Tipo de página: diapositiva impresa.*

**Teorema 1.1.3.** Una curva suave $y=\varphi(x)$ es una curva integral $\Updownarrow$ $\forall x$ la curva es tangente al elemento del campo de direcciones en el punto $(x,\varphi(x))$.

---

## Diapositiva 5 — Método de las isoclinas ^s5

![[Lec02.pdf#page=5&height=400]]

*Sección: Capítulo 1. EDO de primer orden / §1. EDO de primer orden resuelta respecto a la derivada. Tipo de página: diapositiva impresa.*

**Definición** 1.1.8 Una curva en todos cuyos puntos la dirección del campo es la misma se llama isoclina.

Las isoclinas pueden usarse para construir aproximadamente las curvas integrales.

La ecuación de una isoclina se obtiene haciendo $y' = c $, es decir, $f(x, y) = c $.

---

## Diapositiva 6 — §2. ED de primer orden en forma simétrica ^s6

![[Lec02.pdf#page=6&height=400]]

*Sección: Capítulo 1. EDO de primer orden / §2. ED de primer orden en forma simétrica. Tipo de página: diapositiva impresa.*

Manuscrito bajo el título: $y'=f(x,y)=\dfrac{dy}{dx}$, $dy-f(x,y)dx=0$.

Sea dado un dominio $G\subset\mathbb{R}^2$. Consideremos $m,n:G\to\mathbb{R}$.

**Definición 1.2.1.** La ecuación

$$
m(x,y)dx+n(x,y)dy=0 \qquad (1.2.1)
$$

se llama ED en forma simétrica.

---

## Diapositiva 7 — Forma simétrica: dos ecuaciones (pizarra) ^s7

![[Lec02.pdf#page=7&height=400]]

*Tipo de página: pizarra manuscrita (sin capa de texto).*

$$m(x,y)dx+n(x,y)dy=0$$

Se descompone en dos ecuaciones (etiquetas de la pizarra $(1.2.1.a)$, $(1.2.1.b)$):
$$\frac{dy}{dx}=-\frac{m(x,y)}{n(x,y)}\qquad(1.2.1.a),\qquad\frac{dx}{dy}=-\frac{n(x,y)}{m(x,y)}\qquad(1.2.1.b).$$

$(1.2.1.a)\iff y=y(x)$ en $(a,b)$, $\exists\,y'=\dfrac{dy}{dx}$ en $(a,b)$, $(x,y(x))\in G$; nota verde: $y'=-\dfrac{m(x,y)}{n(x,y)}$.

$(1.2.1.b)\iff x=x(y)$ en $(\alpha,\beta)$, $\exists\,x'=\dfrac{dx}{dy}$ en $(\alpha,\beta)$, $(x(y),y)\in G$; nota roja: $x'=-\dfrac{n(x,y)}{m(x,y)}$.

> [!warning] ⟦S-L02P07⟧ En la pizarra las ecuaciones llevan la etiqueta $(1.2.1.a)/(1.2.1.b)$, mientras que en las diapositivas impresas de la lección 2 llevan $(1.2.2)/(1.2.3)$. Se muestran ambas notaciones, como en la fuente.

---

## Diapositiva 8 — Solución del problema de Cauchy para una ecuación en forma simétrica ^s8

![[Lec02.pdf#page=8&height=400]]

*Sección: Capítulo 1. EDO de primer orden / §2. ED de primer orden en forma simétrica. Tipo de página: diapositiva impresa.*

**Definición 1.2.2.** Fijemos un punto $(x_0,y_0)\in G$. Se llama solución del problema de Cauchy para la ecuación (1.2.1) con datos iniciales $(x_0,y_0)$

- o bien $y(x)$, solución del problema de Cauchy $\dfrac{dy}{dx}=-\dfrac{m(x,y)}{n(x,y)}$, $y(x_0)=y_0$ (1.2.2);
- o bien $x(y)$, solución del problema de Cauchy $\dfrac{dx}{dy}=-\dfrac{n(x,y)}{m(x,y)}$, $x(y_0)=x_0$ (1.2.3).

Figura de la diapositiva: una curva en el dominio $G$ que pasa por el punto $(x_0,y_0)$.

---

## Diapositiva 9 — Punto singular ^s9

![[Lec02.pdf#page=9&height=400]]

*Sección: Capítulo 1. EDO de primer orden / §2. ED de primer orden en forma simétrica. Tipo de página: diapositiva impresa.*

**Definición** 1.2.3 Un punto $(x_{0}, y_{0} ) \in G $ se llama punto singular de la ecuación (1.2.1) si

$$m(x_{0} , y_{0} ) = n(x_{0} , y_{0} ) = 0.$$

---

## Diapositiva 10 — Existencia de solución del problema de Cauchy para una ecuación en forma simétrica ^s10

![[Lec02.pdf#page=10&height=400]]

*Sección: Capítulo 1. EDO de primer orden / §2. ED de primer orden en forma simétrica. Tipo de página: diapositiva impresa.*

**Teorema 1.2.1.** Sea el punto $(x_0,y_0)\in G$ un punto no singular de la ecuación (1.2.1) y sea $m,n\in C(G)$. $\Downarrow$ Existe una solución del problema de Cauchy con datos iniciales $(x_0,y_0)$.

---

## Diapositiva 11 — Demostración del teorema 1.2.1 (pizarra) ^s11

![[Lec02.pdf#page=11&height=400]]

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**Figura (extraída):** ![[Lec02_с11_окрестность.png]]

**Demostración (teorema 1.2.1).** Supongamos (para fijar ideas) que $n(x_0,y_0)\ne 0$.

$n\in C(G)$, $n(x_0,y_0)\ne0$ $\Rightarrow$ por el teorema de conservación del signo de una función continua podemos afirmar que $\exists\,U(x_0,y_0)\subset G$: $n(x,y)\ne0$ $\forall (x,y)\in U(x_0,y_0)$. Figura: el entorno $U(x_0,y_0)$ dentro del dominio $G$.

Además: $y'=\dfrac{dy}{dx}=-\dfrac{m(x,y)}{n(x,y)}=:f(x,y)$.

$f(x,y)$ está definida en $U(x_0,y_0)$ y es continua allí, pues $m,n\in C(G)$ y $n\ne0$. Por tanto, por el teorema de Peano $\exists$ una solución $y=y(x)$ en algún intervalo $(\alpha,\beta)\ni x_0$: $y(x_0)=y_0$.

---

## Diapositiva 12 — Existencia de solución del problema de Cauchy para una ecuación en forma simétrica ^s12

![[Lec02.pdf#page=12&height=400]]

*Sección: Capítulo 1. EDO de primer orden / §2. ED de primer orden en forma simétrica. Tipo de página: diapositiva impresa.*

**Teorema 1.2.2.** Sea $m,n\in C(G)$, sea $(x_0,y_0)\in G$ y sea $m(x_0,y_0)\cdot n(x_0,y_0)\neq0$. Supongamos además que $y=\varphi(x)$ es solución del problema de Cauchy con datos iniciales $(x_0,y_0)$ para la ecuación (1.2.2).

Entonces $x=\varphi^{-1}(y)$ es solución del problema de Cauchy con datos iniciales $(x_0,y_0)$ para la ecuación (1.2.3) en algún intervalo que contiene $y_0$.

---

## Diapositiva 13 — Demostración del teorema 1.2.2, parte 1 (pizarra) ^s13

![[Lec02.pdf#page=13&height=400]]

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**Figura (extraída):** ![[Lec02_с13_график.png]]

**Demostración (teorema 1.2.2).** $m,n\in C(G)$, $m(x_0,y_0)\cdot n(x_0,y_0)\ne0$ $\Rightarrow$ por el teorema de conservación del signo de una función continua $\exists\,U(x_0,y_0)\subset G$: $m(x,y)\cdot n(x,y)\ne0$ $\forall(x,y)\in U(x_0,y_0)$.

Por hipótesis $\varphi$ es solución del problema de Cauchy con datos iniciales $(x_0,y_0)$ para $(1.2.2)$, por lo que:
$$\begin{cases}\varphi\text{ está definida en }(a,b)\ni x_0,\\ \exists\,\varphi'\text{ en }(a,b),\\ \dfrac{d\varphi}{dx}=-\dfrac{m(x,\varphi(x))}{n(x,\varphi(x))},\\ \varphi(x_0)=y_0.\end{cases}$$

Figura: la gráfica $y=\varphi(x)$ en un entorno de $U(x_0,y_0)$, el punto $(x_0,y_0)$, el intervalo $(a,b)$.

---

## Diapositiva 14 — Demostración del teorema 1.2.2, parte 2 (pizarra) ^s14

![[Lec02.pdf#page=14&height=400]]

*Tipo de página: pizarra manuscrita (sin capa de texto).*

Continuación. $m(x,y)\cdot n(x,y)\ne0$ $\forall(x,y)\in U(x_0,y_0)$ $\Rightarrow$ $-\dfrac{m(x,y)}{n(x,y)}\ne0$ $\forall(x,y)\in U(x_0,y_0)$.

$\Rightarrow\;\varphi'=\dfrac{d\varphi}{dx}=-\dfrac{m(x,y)}{n(x,y)}\ne0$ en algún intervalo $(a,b)\ni x_0$.

$\varphi\in C([a,b])$ $\Rightarrow$ $\varphi$ es estrictamente monótona en $(a,b)\ni x_0$ $\Rightarrow$ $\exists\,\varphi^{-1}=\varphi^{-1}(y)$ en $(\alpha,\beta)\ni y_0$ $\Rightarrow$ $\varphi^{-1}\in C([\alpha,\beta])$.

$$\frac{d}{dy}\varphi^{-1}(y)=\frac{1}{\varphi'(x)}=\frac{1}{\varphi'(\varphi^{-1}(y))}=-\frac{n(\varphi^{-1}(y),y)}{m(\varphi^{-1}(y),y)}.$$

$\varphi(x_0)=\varphi(\varphi^{-1}(y_0))=y_0\Rightarrow x_0=\varphi^{-1}(y_0)$.

---

## Diapositiva 15 — Unicidad de la solución del problema de Cauchy para una ecuación en forma simétrica ^s15

![[Lec02.pdf#page=15&height=400]]

*Sección: Capítulo 1. EDO de primer orden / §2. ED de primer orden en forma simétrica. Tipo de página: diapositiva impresa.*

**Definición** 1.2.4 Un punto $(x_{0}, y_{0} )$ se llama punto de unicidad de la ecuación (1.2.1) si es a la vez punto de unicidad de las ecuaciones (1.2.2) y (1.2.3).

---

## Diapositiva 16 — Unicidad de la solución del problema de Cauchy para una ecuación en forma simétrica ^s16

![[Lec02.pdf#page=16&height=400]]

*Sección: Capítulo 1. EDO de primer orden / §2. ED de primer orden en forma simétrica. Tipo de página: diapositiva impresa.*

**Teorema** 1.2.3 Sea $m, n \in C^{1} (G)$, sea $(x_{0}, y_{0} ) \in G $ y sea

$$m(x_{0} , y_{0} ) \cdot n(x_{0} , y_{0} ) \neq 0.$$

Entonces $(x_{0}, y_{0} )$ es un punto de unicidad de la ecuación (1.2.1).

---

## Diapositiva 17 — Demostración del teorema 1.2.3 (pizarra) ^s17

![[Lec02.pdf#page=17&height=400]]

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**Demostración (teorema 1.2.3).** Primero tratamos el caso de la ecuación $(1.2.2)$: $y'=-\dfrac{m(x,y)}{n(x,y)}$ $\Rightarrow$ $-\dfrac{m(x,y)}{n(x,y)}\in C^1(G)$; la denotamos por $f(x,y)$.

$$\frac{\partial f}{\partial y}=-\frac{\partial}{\partial y}\left(\frac{m(x,y)}{n(x,y)}\right)=-\frac{m_y n-m n_y}{n^2}\in C(U(x_0,y_0)),$$

en la que $m(x,y)\cdot n(x,y)\ne0$. Entonces, por el teorema de unicidad para una ED de primer orden resuelta respecto a la derivada, $(x_0,y_0)$ es un punto de unicidad de $(1.2.2)$.

El caso $(1.2.3)$ se trata de manera análoga.

---

## Diapositiva 18 — Unicidad de la solución del problema de Cauchy para una ecuación en forma simétrica ^s18

![[Lec02.pdf#page=18&height=400]]

*Sección: Capítulo 1. EDO de primer orden / §2. ED de primer orden en forma simétrica. Tipo de página: diapositiva impresa.*

**Corolario** Sea $m, n \in C^{1} (G)$, sea $(x_{0}, y_{0} ) \in G $ y sea

$$m(x_{0} , y_{0} ) \cdot n(x_{0} , y_{0} ) \neq 0.$$

Entonces por el punto $(x_{0}, y_{0} )$ pasa una única curva integral.

---

## Diapositiva 19 — Integral de una ecuación en forma simétrica ^s19

![[Lec02.pdf#page=19&height=400]]

*Sección: Capítulo 1. EDO de primer orden / §2. ED de primer orden en forma simétrica. Tipo de página: diapositiva impresa.*

$$m(x,y)\,dx+n(x,y)\,dy=0\tag{1.2.1}$$

**Definición 1.2.5.** Una función $u(x,y)$ se llama integral de la ecuación (1.2.1) si 1) $u\in C^1(G)$; 2) $\begin{vmatrix}\partial u/\partial x & \partial u/\partial y\\ m & n\end{vmatrix}\equiv0$ en $G$.

**Definición 1.2.6.** Una integral se llama suave si $\left|\dfrac{\partial u}{\partial x}\right|+\left|\dfrac{\partial u}{\partial y}\right|\neq0$ en $G$.

---

## Diapositiva 20 — Integral de una ecuación en forma simétrica ^s20

![[Lec02.pdf#page=20&height=400]]

*Sección: Capítulo 1. EDO de primer orden / §2. ED de primer orden en forma simétrica. Tipo de página: diapositiva impresa.*

**Teorema 1.2.4.** Sea $u$ una integral suave de la ecuación (1.2.1) y sea $(x_0,y_0)\in G$ un punto no singular.

Entonces la ecuación

$$
u(x,y)=u(x_0,y_0)
$$

tiene solución y su solución

- o bien puede escribirse como $y=\varphi(x)$, donde $\varphi$ es solución del problema de Cauchy con datos iniciales $(x_0,y_0)$ para la ecuación (1.2.2);
- o bien puede escribirse como $x=\psi(y)$, donde $\psi$ es solución del problema de Cauchy con datos iniciales $(x_0,y_0)$ para la ecuación (1.2.3).

---

## Diapositiva 21 — Demostración del teorema 1.2.4, parte 1 (pizarra) ^s21

![[Lec02.pdf#page=21&height=400]]

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**Demostración (teorema 1.2.4).** Supongamos (para fijar ideas) que $\dfrac{\partial u}{\partial y}(x_0,y_0)\ne0$. Consideremos $F(x,y)=u(x,y)-u(x_0,y_0)$.

**Teorema de la función implícita.** Si 1) $F\in C^1(V(x_0,y_0))$, 2) $F(x_0,y_0)=0$, 3) $\dfrac{\partial F}{\partial y}(x_0,y_0)\ne0$, entonces $\exists$ una única $\varphi(x)$: $\varphi\in C^1([a,b])$, $(a,b)\ni x_0$, $\varphi(x_0)=y_0$, $F(x,\varphi(x))=0$.

Comprobemos las propiedades 1–3 para nuestra función $F$: $u$ es una integral suave $\Rightarrow u\in C^1(G)\Rightarrow F(x,y)\in C^1(V(x_0,y_0))$ $\Rightarrow$ 1 ✓; $F(x_0,y_0)=u(x_0,y_0)-u(x_0,y_0)=0$ $\Rightarrow$ 2 ✓; $\dfrac{\partial F}{\partial y}(x_0,y_0)=\dfrac{\partial u}{\partial y}(x_0,y_0)\ne0$ $\Rightarrow$ 3 ✓.

---

## Diapositiva 22 — Demostración del teorema 1.2.4, parte 2 (pizarra) ^s22

![[Lec02.pdf#page=22&height=400]]

*Tipo de página: pizarra manuscrita (sin capa de texto).*

Continuación: $\Rightarrow\exists\,\varphi(x)$: $\varphi(x_0)=y_0$, $\varphi\in C^1([a,b])$, $(a,b)\ni x_0$.

$$u(x,\varphi(x))-u(x_0,y_0)=0\;\Big|\;\frac{d}{dx}$$
$$\frac{\partial u}{\partial x}(x,\varphi(x))+\frac{\partial u}{\partial y}(x,\varphi(x))\cdot\frac{d\varphi}{dx}=0.$$

Hay que comprobar que $\dfrac{d\varphi}{dx}=-\dfrac{m(x,\varphi(x))}{n(x,\varphi(x))}$.

$U$ es una integral $\Rightarrow$ $\begin{vmatrix}\partial u/\partial x & \partial u/\partial y\\ m & n\end{vmatrix}=n\dfrac{\partial u}{\partial x}-m\dfrac{\partial u}{\partial y}\equiv0$.

> [!warning] ⟦U-L02P22⟧ La última línea de la pizarra está invertida en el PDF; se ha leído por el contexto y por la fórmula del determinante de la diapositiva anterior.

---

## Diapositiva 23 — Demostración del teorema 1.2.4, parte 3 (pizarra) ^s23

![[Lec02.pdf#page=23&height=400]]

*Tipo de página: pizarra manuscrita (sin capa de texto).*

Final de la demostración: de $\dfrac{d\varphi}{dx}=-\dfrac{m(x,\varphi(x))}{n(x,\varphi(x))}$ y de la igualdad $\dfrac{\partial u}{\partial x}(x,\varphi(x))+\dfrac{\partial u}{\partial y}(x,\varphi(x))\cdot\dfrac{d\varphi}{dx}=0$ obtenemos $\dfrac{\partial u}{\partial y}\left(\dfrac{d\varphi}{dx}+\dfrac{m}{n}\right)=0$; como $U$ es una integral, se cumple $\left\{\begin{matrix}\partial u/\partial y=n,\\ \partial u/\partial x=m,\end{matrix}\right.$, de donde $\dfrac{\partial u}{\partial y}\cdot\dfrac{d\varphi}{dx}+\dfrac{m}{n}\cdot\dfrac{\partial u}{\partial y}=0$ y $\dfrac{1}{n}\left(n\dfrac{\partial u}{\partial x}-m\dfrac{\partial u}{\partial y}\right)=0$.

> [!warning] ⟦U-L02P23⟧ **Toda la página está girada 180° en el PDF.** La transcripción se hizo a partir del renderizado girado `Lec02_p23_rot.png`; algunos símbolos manuscritos se leen con dificultad, por lo que las fórmulas se restauraron según el sentido de la demostración y deben comprobarse.

---

## Diapositiva 24 — Integral de una ecuación en forma simétrica ^s24

![[Lec02.pdf#page=24&height=400]]

*Sección: Capítulo 1. EDO de primer orden / §2. ED de primer orden en forma simétrica. Tipo de página: diapositiva impresa.*

**Definición** 1.2.7 Sea $u $ una integral de la ecuación (1.2.1). La expresión

$$u(x, y) = c$$

se llama integral general.

**Teorema** 1.2.5 Sea $u $ una integral de la ecuación (1.2.1) y sea $y = \varphi (x)$ una solución de la ecuación (1.2.1) en $(a, b)$. Entonces

$$u(x, \varphi (x)) = const, x \in (a, b).$$

---
