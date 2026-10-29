---
title: "Lección 1"
lecture: 1
date: 2025-09-04
source: "[[Lec01.pdf]]"
pdf_pages: 20
printed_slides: 15
type: transcripción-fuente
stage: 1
tags: [diffeq, lección, fuente, parte-1]
---

# Lección 1 — Introducción: EDO de primer orden, solución, problema de Cauchy, teorema de Peano, unicidad, campo de direcciones

> [!info] Fuente y numeración
> Archivo `Источники/PDF/Lec01.pdf`, **20 páginas de PDF**. La numeración `## Diapositiva N` y `^sN` sigue las páginas físicas del PDF; los mismos números se usan en `#page=N`.
> El pie de las diapositivas impresas indica «15»: es el contador de diapositivas impresas; las pizarras manuscritas se intercalan entre ellas y no tienen numeración propia, por lo que el contador no coincide con el número de páginas del PDF (20).
> Fecha en la portada: 2025-09-04. Véase también [[Manifiesto de fuentes|MANIFEST]] y [[Registro de incidencias]].

> [!warning] Cómo leer las fórmulas
> La capa de texto del PDF usa fuentes Computer Modern, por lo que los símbolos matemáticos se extraen con distorsiones. Todas las fórmulas marcadas con `⟦F-…⟧` se restauraron a partir del renderizado visual de la página y deben cotejarse con el PDF incrustado. Las pizarras manuscritas se transcribieron a mano.

---

## Diapositiva 1 — Ecuaciones diferenciales ^s1

![[Lec01.pdf#page=1&height=400]]

*Tipo de página: diapositiva impresa.*

lección 1 4 de septiembre de 2025

---

## Diapositiva 2 — Cita del día: ^s2

![[Lec01.pdf#page=2&height=400]]

*Sección: Capítulo 1. EDO de primer orden. Tipo de página: diapositiva impresa.*

«La primera clase siempre empieza con una sesión de intimidación ritual. Buenas, soy Baba Yagá del cuento docente A., y voy a darles clase de esta asignatura. Tiemblen, porque la hora del juicio está cerca.

Si faltan a K clases, se les considerará absentistas contumaces. Si faltan a M clases, su retrato aparecerá en la puerta del decanato con la leyenda "Wanted, y si son N, es que nunca existieron. Y así sucesivamente. Esta parte de la clase siempre se escucha con atención: puede que la asignatura no le interese a nadie, pero todos quieren sobrevivir hasta el semestre siguiente $...$ » (tchainka, LiveJournal)

---

## Diapositiva 3 — Objetivo de la lección: ^s3

![[Lec01.pdf#page=3&height=400]]

*Sección: Capítulo 1. EDO de primer orden. Tipo de página: diapositiva impresa.*

Introduciremos los conceptos de ecuación diferencial ordinaria y de su solución. Definiremos el problema de Cauchy. Enunciaremos y demostraremos varios resultados sobre la existencia y unicidad de la solución del problema de Cauchy. Definiremos el campo de direcciones y la curva integral.

---

## Diapositiva 4 — ¿Qué es una ecuación? (esquema manuscrito) ^s4

![[Lec01.pdf#page=4&height=400]]

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**¿Qué es una ecuación?** $F(\dots\text{objeto}\dots)=0$.

Ecuaciones (esquema en «árbol»): trigonométricas ($\sin x=\cos 3x$, $\operatorname{tg} x=1$), algebraicas ($x^3-10=0$, $Ax=b$), ecuaciones del álgebra de conjuntos ($(A\cap B)\cup (X\setminus C)=\varnothing$ ⟦A-L01P04⟧), funcionales ($f(x)=f(3x)(1-f(x))$), ecuaciones del álgebra vectorial ($\vec a+\vec x=[\vec b\times\vec c]$), ecuaciones integrales ($\int_\Omega (\Delta u\,\nabla\eta-f\eta)dx=0$, $\forall\eta\in C_0^\infty$), ecuaciones en diferencias (en la diapositiva solo hay rayas).

Una flecha roja desde el centro del esquema apunta hacia abajo, a las ecuaciones diferenciales.

> [!warning] La inscripción junto a las «ecuaciones del álgebra de conjuntos» está escrita a mano de forma ilegible; el símbolo entre $A$ y $B$ se lee como $\cap$, y entre $X$ y $C$, como $\setminus$.

---

## Diapositiva 5 — Ecuaciones diferenciales: EDO y EDP ^s5

![[Lec01.pdf#page=5&height=400]]

*Tipo de página: pizarra manuscrita (sin capa de texto).*

Las **ecuaciones diferenciales** se dividen en dos ramas (esquema).

*Ecuaciones diferenciales ordinarias (EDO):*
$$F(x,u(x),u'(x),\dots,u^{(k)}(x))=0,\qquad x\in\mathbb{R},\quad u=u(x),\quad u:\mathbb{R}\mapsto\mathbb{R}.$$

*Ecuaciones en derivadas parciales (EDP) o ecuaciones de la física matemática:*
$$F\bigl(x_1,\dots,x_d,\;u,\;\nabla u,\;\tfrac{\partial^{|\alpha|}u(x_1,\dots,x_d)}{\partial^{\alpha_1}x_1\cdots\partial^{\alpha_d}x_d}\bigr)=0,\qquad x\in\mathbb{R}^d,\quad u:\mathbb{R}^d\mapsto\mathbb{R}.$$

> [!warning] ⟦A-L01P05⟧ En el bloque verde el orden de la derivada parcial está escrito a mano y se lee con dificultad; se ha restaurado como la notación multiíndice $\partial^{|\alpha|}$, que es la lectura más probable, aunque no segura.

---

## Diapositiva 6 — Ecuación diferencial ordinaria (EDO) ^s6

![[Lec01.pdf#page=6&height=400]]

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**Ecuación diferencial ordinaria (EDO):**
$$F(x,y,y',y'',\dots,y^{(n)})=0$$
— una EDO de orden $n$.

$x\in D\subset\mathbb{R}$; $y:D\to\mathbb{R}$; $y=y(x)$ es la función incógnita, es decir, buscamos $y$ y estudiamos sus propiedades.

**Ejemplo:** $m\dfrac{d^2y}{dt^2}=F(t,y,y')$ es una EDO de segundo orden; una flecha «segunda ley de Newton»: $m\vec a=\vec F$. Debajo: $F(x,y)=0$, $y=y(x)$.

---

## Diapositiva 7 — §1. EDO de primer orden resuelta respecto a la derivada ^s7

![[Lec01.pdf#page=7&height=400]]

*Sección: Capítulo 1. EDO de primer orden / §1. EDO de primer orden resuelta respecto a la derivada. Tipo de página: diapositiva impresa.*

Sea dado un dominio $G\subset\mathbb{R}^2$ (anotación manuscrita sobre la palabra «dominio»: «un conjunto abierto y conexo»). Consideremos $f:G\to\mathbb{R}$.

**Definición 1.1.1.** Llamaremos ecuación diferencial ordinaria (EDO) de primer orden resuelta respecto a la derivada a una expresión de la forma

$$
\frac{dy}{dx}=f(x,y) \qquad (1.1.1)
$$

**Observación.** Dar una EDO equivale, de hecho, a dar $G$ y $f$.

---

## Diapositiva 8 — Solución de una EDO en un intervalo (a, b) ^s8

![[Lec01.pdf#page=8&height=400]]

*Sección: Capítulo 1. EDO de primer orden / §1. EDO de primer orden resuelta respecto a la derivada. Tipo de página: diapositiva impresa.*

Manuscrito junto al título: $\dfrac{dy}{dx}=f(x,y)$ (1.1.1) y un dibujo del dominio $G$.

**Definición 1.1.2.** Una función $y(x)$ se llama solución de la ecuación (1.1.1) en el intervalo $(a,b)$ si

1. $\exists\,y'(x)\quad\forall x\in(a,b)$ (derivabilidad),
2. $(x,y(x))\in G\quad\forall x\in(a,b)$,
3. $y'(x)\equiv f(x,y)\quad\forall x\in(a,b)$.

---

## Diapositiva 9 — Curva integral ^s9

![[Lec01.pdf#page=9&height=400]]

*Sección: Capítulo 1. EDO de primer orden / §1. EDO de primer orden resuelta respecto a la derivada. Tipo de página: diapositiva impresa.*

Manuscrito junto al título: $\dfrac{dy}{dx}=f(x,y)$ (1.1.1); la figura muestra dos curvas integrales en el dominio $G$.

**Definición 1.1.3.** Si $y(x)$ es una solución de la ecuación (1.1.1) en el intervalo $(a,b)$, la gráfica de esta solución $(x,y(x))$ se llama curva integral de la ecuación (1.1.1).

Ejemplo manuscrito: $y'=2$, $f(x,y)=2$, $y=y(x)$ $\Rightarrow$ $y=2x+c$, $c\in\mathbb{R}$; $y(0)=4$ — añadimos la condición $\Rightarrow$ $c=4$ $\Rightarrow$ $y=2x+4$.

---

## Diapositiva 10 — Problema de Cauchy ^s10

![[Lec01.pdf#page=10&height=400]]

*Sección: Capítulo 1. EDO de primer orden / §1. EDO de primer orden resuelta respecto a la derivada. Tipo de página: diapositiva impresa.*

Habitualmente se plantea el problema de hallar una solución de la EDO con ciertas propiedades.

**Definición 1.1.4.** Sea $\dfrac{dy}{dx}=f(x,y)$ en un dominio $G$. Fijemos un punto $(x_0,y_0)\in G$.

Una función $y(x)$ se llama solución del problema de Cauchy con datos iniciales $(x_0,y_0)$ si

1. $y(x)$ es solución de la ecuación (1.1.1) en $(a,b)\ni x_0$;
2. $y(x_0)=y_0$.

---

## Diapositiva 11 — Teorema de Peano ^s11

![[Lec01.pdf#page=11&height=400]]

*Sección: Capítulo 1. EDO de primer orden / §1. EDO de primer orden resuelta respecto a la derivada. Tipo de página: diapositiva impresa.*

**Teorema 1.1.1 (Peano).** Sea dada

$$
\frac{dy}{dx}=f(x,y),\qquad f\in C(G).
$$

Entonces para todo punto $(x_0,y_0)\in G$ existe una solución del problema de Cauchy con datos iniciales $(x_0,y_0)$.

Sentido geométrico del teorema de Peano: cualquiera que sea el punto del conjunto $G$ que elijamos, por él pasa una curva integral.

Es decir, todo el dominio $G$ está cubierto por curvas integrales.

Figura de la diapositiva: el dominio $G$, el punto $(x_0,y_0)$ y dos curvas $y=y(x)$ y $\tilde y=\tilde y(x)$ que pasan por él sobre el intervalo $(a,b)\ni x_0$.

---

## Diapositiva 12 — Unicidad ^s12

![[Lec01.pdf#page=12&height=400]]

*Sección: Capítulo 1. EDO de primer orden / §1. EDO de primer orden resuelta respecto a la derivada. Tipo de página: diapositiva impresa.*

**Definición 1.1.5.** Un punto $(x_0,y_0)$ se llama punto de unicidad de la ecuación (1.1.1) si para cualesquiera dos soluciones $y_1(x)$ y $y_2(x)$ del problema de Cauchy con datos iniciales $(x_0,y_0)$ existe un intervalo $(\alpha,\beta)\ni x_0$ tal que

$$
y_1(x)\equiv y_2(x)\quad\text{en}\quad(\alpha,\beta).
$$

**Teorema 1.1.2 (de unicidad).** Sea $y'=f(x,y)$. Si $f,\ \dfrac{\partial f}{\partial y}\in C(G)$, entonces $\forall(x_0,y_0)\in G$ es un punto de unicidad.

La unicidad desaparece donde $\dfrac{\partial f}{\partial y}$ deja de ser continua.

Figura de la diapositiva: los intervalos $(a_1,b_1)$, $(a_2,b_2)$ y $(\alpha,\beta)\ni x_0$ dentro de su intersección.

---

## Diapositiva 13 — Ejemplo: pérdida de la unicidad ^s13

![[Lec01.pdf#page=13&height=400]]

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**Ejemplo.** $f(x,y)=2\sqrt{y}$, $y'=2\sqrt{y}$, $f\in C(\mathbb{R}^2_x\times\mathbb{R}^2_{\ge 0,y})$ ⟦A-L01P13⟧.

$$y_1(x)=0,\ x\in\mathbb{R};\qquad y_2(x)=(x-c)^2,\ x\in(c,+\infty);$$
$$y_3(x)=\begin{cases}0,&x\le 0,\\ x^2,&x>0.\end{cases}$$

$(x^0,y^0)=(0,0)$ **no es un punto de unicidad**. La figura muestra $y_1(x)$ (horizontal amarilla), $y_2(x)$ (parábola verde desde el punto $c$), $y_3(x)$ (roja: cero a la izquierda, parábola a la derecha).

¡$f(x,y)=2\sqrt{y}\Rightarrow \dfrac{\partial f}{\partial y}=\dfrac{1}{\sqrt{y}}$ es discontinua en $y=0$!

> [!warning] Los exponentes de $\mathbb{R}$ en la condición de continuidad están escritos a mano; se leen como $\mathbb{R}^2_x\times\mathbb{R}^2_{\ge0,y}$.

---

## Diapositiva 14 — Otros tipos de soluciones ^s14

![[Lec01.pdf#page=14&height=400]]

*Sección: Capítulo 1. EDO de primer orden / §1. EDO de primer orden resuelta respecto a la derivada. Tipo de página: diapositiva impresa.*

**Definición 1.1.6.** Una solución $y(x)$ en $(a,b)$ se llama solución singular si para $\forall x\in(a,b)$ el punto $(x,y(x))$ no es un punto de unicidad.

**Definición 1.1.7.** $\Phi(x,c)$ se llama solución general en $G$ si

1. para todo $c$ fijo, $\Phi(x,c)$ es solución;
2. $\forall(x_0,y_0)\in G$ existe $c_0$ tal que $\Phi(x,c_0)$ es solución del problema de Cauchy con datos iniciales $(x_0,y_0)$.

Si hay una solución general, entonces $\Phi(x,c_0)$ es una solución particular.

---

## Diapositiva 15 — Campo de direcciones ^s15

![[Lec01.pdf#page=15&height=400]]

*Sección: Capítulo 1. EDO de primer orden / §1. EDO de primer orden resuelta respecto a la derivada. Tipo de página: diapositiva impresa.*

Consideremos una EDO de primer orden

$$
\frac{dy}{dx}=f(x,y),\qquad f:G\to\mathbb{R},\qquad G\subset\mathbb{R}^2.
$$

- Si $y=y(x)$ es solución de la ecuación, entonces la curva integral correspondiente (la gráfica de la solución $y=y(x)$) tiene en cada uno de sus puntos $(x,y(x))$ una tangente de pendiente $k=\dfrac{dy}{dx}=f(x,y(x))$.
- Por cada punto $(x,y)$ del dominio $G\subset\mathbb{R}^2$ se puede trazar un segmento corto de pendiente $k$.

---

## Diapositiva 16 — Campo de direcciones (figura) ^s16

![[Lec01.pdf#page=16&height=400]]

*Tipo de página: pizarra manuscrita (sin capa de texto).*

**Figura (extraída):** ![[Lec01_с16_поле_направлений.png]]

Figura: el dominio $G$ (contorno verde cerrado), dentro de él la curva integral $y=y(x)$ (amarilla) y segmentos rosas cortos: los elementos del campo de direcciones.

$$y'=f(x,y),\qquad f\in C(G),\qquad y'(x_0)=f(x_0,y_0)=k.$$

$k$ es la $\operatorname{tg}$ del ángulo de inclinación de la tangente. El punto $(x_0,y_0)$ está marcado con líneas discontinuas hacia los ejes.

---

## Diapositiva 17 — Campo de direcciones ^s17

![[Lec01.pdf#page=17&height=400]]

*Sección: Capítulo 1. EDO de primer orden / §1. EDO de primer orden resuelta respecto a la derivada. Tipo de página: diapositiva impresa.*

Por cada punto $(x, y)$ del dominio $G \subset \mathbb{R}^{2}$ se puede trazar un segmento corto de pendiente $k $.

Haciendo esta construcción en todos los nodos de una malla rectangular del dominio $G \subset \mathbb{R}^{2}$, obtenemos una imagen del campo de direcciones.

Si los nodos de la malla están «suficientemente próximos», el campo de direcciones da una imagen completa del comportamiento de las curvas integrales.

---

## Diapositiva 18 — Ejemplo ^s18

![[Lec01.pdf#page=18&height=400]]

*Sección: Capítulo 1. EDO de primer orden / §1. EDO de primer orden resuelta respecto a la derivada. Tipo de página: diapositiva impresa.*

**Figura (extraída):** ![[Lec01_с18_рис.png]]

$$
\frac{dy}{dx}=\frac{x^2}{y^2}
$$

Fig.: campo de direcciones de la ecuación.

Cálculos manuscritos en la diapositiva: $x=5,\ y=0\Rightarrow k=f(5,0)=\dfrac{5^2}{0^2}=+\infty$; $x=1,\ y=1\Rightarrow k=\dfrac11=1$; $x=1,\ y=5\Rightarrow k=\dfrac1{25}$.

---

## Diapositiva 19 — Ejemplo ^s19

![[Lec01.pdf#page=19&height=400]]

*Sección: Capítulo 1. EDO de primer orden / §1. EDO de primer orden resuelta respecto a la derivada. Tipo de página: diapositiva impresa.*

**Figura (extraída):** ![[Lec01_с19_рис.png]]

Fig.: campo de direcciones con varias curvas integrales. En la figura se ve que en los puntos de corte con el eje de abscisas $y = 0 $ las tangentes a las curvas integrales son perpendiculares al eje 0y. Esto significa, en particular, que en esos puntos la velocidad de cambio de la solución crece hasta el infinito.

---

## Diapositiva 20 — Ejemplo ^s20

![[Lec01.pdf#page=20&height=400]]

*Sección: Capítulo 1. EDO de primer orden / §1. EDO de primer orden resuelta respecto a la derivada. Tipo de página: diapositiva impresa.*

En la figura también se ve que, a medida que el punto $(x, y(x))$ se aleja ( $x \to \infty $, $y(x) \to \infty $), la velocidad de cambio de la solución se estabiliza.

En este caso hay motivos para suponer que las curvas integrales tienen una asíntota oblicua.

---
