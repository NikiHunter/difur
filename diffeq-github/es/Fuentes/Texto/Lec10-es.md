---
title: Lección 10
type: transcripción-fuente
lecture: 10
date: 2025-11-06
tags:
- diffeq
- lección
- fuente
- parte-2
---
# Lección 10 — Teoremas de unicidad, prolongación de soluciones

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Fuentes/Texto/Lec10-es.md`](../../../../diffeq/es/Fuentes/Texto/Lec10-es.md). Edite la fuente, no este archivo.

> [!NOTE]
> **Fuente y numeración**
>
> Archivo `Источники/PDF/Lec10.pdf` (nombre original `ode25_26_lecture_10_notes.pdf`), **14 páginas de PDF**. La numeración `## Diapositiva N` y `^sN` sigue las páginas físicas del PDF; los mismos números se usan en `#page=N`.
> 7 diapositivas impresas (contador `k / 7` en el pie), 7 pizarras manuscritas (páginas 5–7, 11–14).
> Fecha en la portada: 6 de noviembre de 2025. El pie de todas las diapositivas impresas dice «lección 9» — ⟦T-L10P00⟧. Véase también [MANIFEST](<../Manifiesto de fuentes.md>) y [Registro de incidencias](<../../Registro de incidencias.md>).

---

<a id="s1"></a>

## Diapositiva 1 — Ecuaciones diferenciales

*PDF: página 1 de `Lec10.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa (portada), 1 / 7.*

Ecuaciones diferenciales. Lección 10. 6 de noviembre de 2025. © D. E. Apushkinskaya (RUDN).

---

<a id="s2"></a>

## Diapositiva 2 — Cita del día:

*PDF: página 2 de `Lec10.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa, 2 / 7.*

MÉTODOS TÍPICOS DE DEMOSTRACIÓN - 2

Demostración por referencia a la literatura: Se deduce directamente del resultado expuesto en [1].
[1] K. A. Koyto (ed.) Sociedad Matemática Yugoslava. Sesión II. 1925. Colección de manuscritos de comunicaciones fuera de sección. Pág. 17.

Demostración por referencia a una página: La justificación está en la pág. 478 de [2].
[2] Out Of Paper. Teoría de numeraciones. Moscú: Counter, 1990. 396 págs.

Demostración por referencia a: El lector interesado puede encontrar la demostración de este resultado en la página personal de L. User: Eror 404 Page not found

---

<a id="s3"></a>

## Diapositiva 3 — Objetivo de la lección:

*PDF: página 3 de `Lec10.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa, 3 / 7.*

Analizaremos variantes de los teoremas de unicidad.

Un teorema sobre las condiciones necesarias y suficientes para prolongar una solución más allá de un punto.

---

<a id="s4"></a>

## Diapositiva 4 — Teorema de unicidad

*PDF: página 4 de `Lec10.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 2. Sistemas de ED / §5. Teoremas de unicidad. Tipo de página: diapositiva impresa, 4 / 7.*

**Teorema 2.5.1** Sea dado un sistema normal

```math
\frac{dx}{dt} = f(t, x), \qquad G \subset \mathbb{R}^{n+1}_{t,x}
```

tal que $`f \in C(G)`$ y $`f \in \mathrm{Lip}_{x,\mathrm{loc}}(G)`$.

Entonces $`G`$ es un dominio de unicidad.

---

<a id="s5"></a>

## Diapositiva 5 — Demostración del teorema 2.5.1 (comienzo)

*PDF: página 5 de `Lec10.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

**Figura:** ![Lec10_s05_fig1.png](../../../../diffeq/Источники/Рисунки/Lec10_s05_fig1.png)
*(el entorno $`U(t_0,x_0)`$ con el punto $`(t_0,x_0)`$; en el eje $`t`$ están marcados los intervalos $`(a_1,b_1)`$ y $`(a_2,b_2)`$, que contienen $`t_0`$)*

Demostración (teorema 2.5.1) — «Por reducción al absurdo»

Sean $`\varphi_1(t)`$ y $`\varphi_2(t)`$ soluciones del problema de Cauchy con los mismos datos iniciales $`(t_0,x_0)`$.
Más exactamente: $`\varphi_1(t)`$ es solución del problema de Cauchy con datos iniciales $`(t_0,x_0)`$ en $`(a_1,b_1)`$;
$`\varphi_2(t)`$ es solución del problema de Cauchy con datos iniciales $`(t_0,x_0)`$ en $`(a_2,b_2)`$.

$`f \in \mathrm{Lip}_{x,\mathrm{loc}}(G) \Rightarrow \exists\, U(t_0,x_0)`$, donde $`f \in \mathrm{Lip}_x(U(t_0,x_0))`$ con constante $`L`$.

```math
\varphi_1(t) = x_0 + \int_{t_0}^{t} f(s,\varphi_1(s))\,ds
```

```math
\varphi_2(t) = x_0 + \int_{t_0}^{t} f(s,\varphi(s))\,ds
```

> [!WARNING]
> **⟦T-L10P05⟧ En la segunda fórmula el integrando está escrito como $`\varphi(s)`$ sin índice; por el sentido es $`\varphi_2(s)`$. Del mismo modo, en las líneas de abajo $`(t,\varphi(t))`$ aparece sin índice. Se transcribe como en la pizarra.**
>

$`t_0 \in (a_1,b_1)`$, $`(t,\varphi(t)) \in U(t_0,x_0)`$ $`\forall t \in (a_1,b_1)`$

$`t_0 \in (a_2,b_2)`$, $`(t,\varphi(t)) \in U(t_0,x_0)`$ $`\forall t \in (a_2,b_2)`$

---

<a id="s6"></a>

## Diapositiva 6 — Demostración del teorema 2.5.1 (continuación)

*PDF: página 6 de `Lec10.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

Consideremos $`(\alpha,\beta) = (a_1,b_1) \cap (a_2,b_2)`$.
Mostremos que $`\varphi_1(t) \equiv \varphi_2(t)`$ en $`(\alpha,\beta)`$.

```math
|\varphi_1(t) - \varphi_2(t)| = \left| \int_{t_0}^{t} f(s,\varphi_1(s))\,ds - \int_{t_0}^{t} f(s,\varphi_2(s))\,ds \right|
```

El primer miembro se denota $`v(t)`$ (rodeado con un círculo, con una flecha «$`\shortparallel`$ $`v(t)`$»). Consideremos $`v(t)`$ en $`(\alpha,\beta)`$.

```math
0 \le v(t) \le \int_{t_0}^{t} \bigl| f(s,\varphi_1(s)) - f(s,\varphi_2(s)) \bigr|\,ds \;\le
```

(escrito bajo los argumentos: $`(s,\varphi_1(s)) \in U(t_0,x_0)`$, $`(s,\varphi_2(s)) \in U(t_0,x_0)`$; a la derecha: $`|f(s,\varphi_1(s)) - f(s,\varphi_2(s))| \le L|\varphi_1(s)-\varphi_2(s)|`$)

```math
\le \int_{t_0}^{t} L|\varphi_1(s)-\varphi_2(s)|\,ds \le \left| \int_{t_0}^{t} L\,v(s)\,ds \right|
```

---

<a id="s7"></a>

## Diapositiva 7 — Demostración del teorema 2.5.1 (final)

*PDF: página 7 de `Lec10.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

Estamos en las condiciones del corolario del lema de Gronwall

$`\Rightarrow v(t) \equiv 0`$ en $`(\alpha,\beta)`$ $`\Rightarrow \varphi_1(t) \equiv \varphi_2(t)`$ en $`(\alpha,\beta)`$

$`\Rightarrow G`$ es un dominio de unicidad. ∎

---

<a id="s8"></a>

## Diapositiva 8 — Teorema de existencia y unicidad

*PDF: página 8 de `Lec10.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 2. Sistemas de ED / §5. Teoremas de unicidad. Tipo de página: diapositiva impresa, 5 / 7.*

**Teorema 2.5.2** Sea dado un sistema normal

```math
\frac{dx}{dt} = f(t, x), \qquad G \subset \mathbb{R}^{n+1}_{t,x}
```

tal que $`f \in C(G)`$ y $`\dfrac{\partial f}{\partial x} \in C(G)`$.

Entonces para $`\forall (t_0, x_0) \in G`$ existe una solución del problema de Cauchy con datos iniciales $`(t_0, x_0)`$, y $`G`$ es un dominio de unicidad.

---

<a id="s9"></a>

## Diapositiva 9 — §6. Prolongación de soluciones

*PDF: página 9 de `Lec10.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 2. Sistemas de ED / §6. Prolongación de soluciones. Tipo de página: diapositiva impresa, 6 / 7.*

Sea dado un sistema normal

```math
\frac{dx}{dt} = f(t, x), \qquad G \subset \mathbb{R}^{n+1}_{t,x}
```

tal que $`f \in C(G)`$ y $`f \in \mathrm{Lip}_{x,\mathrm{loc}}(G)`$. Sea $`\varphi(t)`$ una solución del sistema normal en $`(a, b)`$.

**Definición 2.6.1** Diremos que una solución $`\varphi(t)`$ es *prolongable a la derecha más allá del punto* $`b`$ si $`\exists\, \psi(t)`$ es una solución en un intervalo $`(a, b_1)`$, $`b_1 > b`$ tal que

```math
\varphi(t) = \psi(t) \qquad \forall t \in (a, b).
```

La función $`\psi(t)`$ se llama *prolongación* de $`\varphi(t)`$ más allá del punto $`b`$.

---

<a id="s10"></a>

## Diapositiva 10 — Condiciones necesarias y suficientes para prolongar una solución más allá de un punto

*PDF: página 10 de `Lec10.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 2. Sistemas de ED / §6. Prolongación de soluciones. Tipo de página: diapositiva impresa, 7 / 7.*

**Teorema 2.6.1** Una solución $`\varphi(t)`$ en $`(a, b)`$ es prolongable a la derecha más allá del punto $`b`$ si y solo si

1. $`\exists \lim\limits_{t \to b-0} \varphi(t) = \beta`$
2. $`(b, \beta) \in G`$.

---

<a id="s11"></a>

## Diapositiva 11 — Demostración del teorema 2.6.1: necesidad

*PDF: página 11 de `Lec10.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

Demostración (teorema 2.6.1) Ⓝ ($`\Rightarrow`$)

Sea $`\varphi`$ prolongable a la derecha $`\Rightarrow \exists\, \psi`$ una solución en $`(a,b_1)`$, $`b_1 > b`$.
$`\psi \in C(a,b_1)`$ pues $`\psi`$ es solución, y es derivable;
$`(t,\psi(t)) \in G`$ $`\forall t \in (a,b_1)`$.

*(esquema: en el eje están marcados los puntos $`a < b < b_1`$)*

Recordemos que en un punto interior una función continua tiene límite

```math
\exists \lim_{t \to b-0} \psi(t) = \psi(b) = \lim_{t\to b-0} \varphi(t)
```

pues $`(t,\psi(t)) \in G`$ $`\forall t \in (a,b)`$ $`\Rightarrow (b,\psi(b)) \in G`$. Rodeado con un círculo: $`\beta = \psi(b)`$.

> [!WARNING]
> **⟦A-L10P11⟧ En la pizarra pone «$`\forall t \in (a,b)`$», aunque para deducir $`(b,\psi(b))\in G`$ hace falta $`t\in(a,b_1)`$ (el punto $`b`$ está dentro de $`(a,b_1)`$, no en $`(a,b)`$). Se transcribe como en la pizarra; véase la línea 3 de la misma pizarra.**
>

Ⓢ ($`\Leftarrow`$) Por el teorema de Picard podemos resolver el problema de Cauchy con datos iniciales $`(b,\beta) \in G`$

---

<a id="s12"></a>

## Diapositiva 12 — Demostración del teorema 2.6.1: suficiencia

*PDF: página 12 de `Lec10.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

$`\Rightarrow \varphi_1(t)`$ es solución del problema de Cauchy con datos iniciales $`(b,\beta)`$ en $`(a,b_2) \ni b`$

Consideremos

```math
\psi(t) = \begin{cases} \varphi(t), & t \in (a,b) \\ \varphi_1(t), & t \in [b,b_2) \end{cases}
```

*(esquema: la curva roja en $`(a,b)`$, la amarilla en $`[b,b_2)`$)*

Según nuestra definición $`\varphi \equiv \psi`$ $`\forall t \in (a,b)`$.
Hay que mostrar que $`\psi`$ es solución del sistema en $`(a,b_2)`$, es decir, hay que comprobar que $`\psi \in C(a,b_2)`$

$`t \in (a,b)`$, $`t > t_0`$:

```math
\varphi(t) = x_0 + \int_{t_0}^{t} f(s,\varphi(s))\,ds
```

¡Pero en $`(a,b)`$ $`\varphi \equiv \psi`$! $`\Rightarrow`$

```math
\psi(t) = x_0 + \int_{t_0}^{t} f(s,\psi(s))\,ds \Rightarrow
```

$`\Rightarrow \psi`$ satisface la ecuación integral.

Por otro lado $`\left.\begin{array}{l}\psi \in C(a,b_2)\\ f \in C(a,b_2)\end{array}\right\} \Rightarrow f(s,\psi(s)) \in C(a,b_2) \Rightarrow`$

```math
\Rightarrow \int_{t_0}^{t} f(s,\psi(s))\,ds \in C(a,b_2)
```

> [!WARNING]
> **⟦A-L10P12⟧ En la primera línea pone «en $`(a,b_2) \ni b`$»; como $`\varphi_1`$ se construye por el teorema de Picard en un entorno del punto $`b`$, quizá se quería decir $`(a_1, b_2)`$ o $`(b-\delta, b_2)`$. Además, se escribe «$`f \in C(a,b_2)`$» en lugar de $`f\in C(G)`$. Se transcribe como en la pizarra.**
>

---

<a id="s13"></a>

## Diapositiva 13 — Demostración del teorema 2.6.1: final

*PDF: página 13 de `Lec10.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

Pasemos a $`\lim\limits_{t\to b}`$

```math
\psi(b) = \beta = x_0 + \int_{t_0}^{b} f(s,\psi(s))\,ds
```

Queda comprobar $`(b,b_1)`$.

En $`(b,b_1)`$ $`\psi(t) \equiv \varphi_1(t)`$, y $`\varphi_1(t)`$ es solución del problema de Cauchy con datos iniciales $`(b,\beta)`$

```math
\psi(t) = \varphi_1(t) = \beta + \int_{b}^{t} f(s,\varphi_1(s))\,ds = x_0 + \int_{t_0}^{b} f(s,\psi(s))\,ds + 
```

```math
+ \int_{b}^{t} f(s,\psi(s))\,ds = x_0 + \int_{t_0}^{t} f(s,\psi(s))\,ds
```

$`\Rightarrow \psi`$ es solución ∎

> [!WARNING]
> **⟦T-L10P13⟧ «Queda comprobar $`(b,b_1)`$», «En $`(b,b_1)`$»: en la pizarra anterior la prolongación $`\psi`$ se construyó en $`[b,b_2)`$; por el sentido debe ser $`(b,b_2)`$. Se transcribe como en la pizarra.**
>

---

<a id="s14"></a>

## Diapositiva 14 — Observación: cuándo una solución no puede prolongarse

*PDF: página 14 de `Lec10.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

Observación: Una solución no puede prolongarse si

① $`(b,\varphi(b))`$ cae en la frontera del dominio

**Figura:** ![Lec10_s14_fig1.png](../../../../diffeq/Источники/Рисунки/Lec10_s14_fig1.png)
*(el dominio $`G`$, con un punto rojo $`(b,\varphi(b))`$ en su frontera)*

② No $`\exists`$ el límite $`\lim\limits_{t\to b-0} \varphi(t)`$

**Figura:** ![Lec10_s14_fig2.png](../../../../diffeq/Источники/Рисунки/Lec10_s14_fig2.png)
*(el dominio $`G`$; una curva amarilla que empieza cerca del nivel $`x_0`$ oscila cada vez más a menudo al acercarse a $`t=b`$)*
