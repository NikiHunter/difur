---
title: Lección 11 (parte 1)
type: transcripción-fuente
lecture: 11
date: 2025-11-13
tags:
- diffeq
- lección
- fuente
- parte-2
---
# Lección 11 (parte 1) — Solución completa, solución completa y compacto

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Fuentes/Texto/Lec11a-es.md`](../../../../diffeq/es/Fuentes/Texto/Lec11a-es.md). Edite la fuente, no este archivo.

> [!NOTE]
> **Fuente y numeración**
>
> Archivo `Источники/PDF/Lec11a.pdf` (nombre original `ode25_26_lecture_11_part1_notes.pdf`), **7 páginas de PDF**. La numeración `## Diapositiva N` y `^sN` sigue las páginas físicas del PDF; los mismos números se usan en `#page=N`.
> 5 diapositivas impresas (contador `k / 5`), 2 pizarras manuscritas (páginas 5–6). La segunda parte de la lección 11 es un archivo aparte [Lec11b-es](Lec11b-es.md).
> Fecha en la portada: 13 de noviembre de 2025. Véase también [MANIFEST](<../Manifiesto de fuentes.md>) y [Registro de incidencias](<../../Registro de incidencias.md>).

---

<a id="s1"></a>

## Diapositiva 1 — Ecuaciones diferenciales

*PDF: página 1 de `Lec11a.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa (portada), 1 / 5.*

Ecuaciones diferenciales. Lección 11 (parte 1). 13 de noviembre de 2025. © D. E. Apushkinskaya (RUDN).

---

<a id="s2"></a>

## Diapositiva 2 — Cita del día:

*PDF: página 2 de `Lec11a.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa, 2 / 5.*

MÉTODOS TÍPICOS DE DEMOSTRACIÓN - 3

Demostración por arrullo: Una justificación detallada se dará en el capítulo 7, tras desarrollar la teoría correspondiente . . . Capítulo 7: por simplicidad, supongamos que $`z = 0`$ (el caso general se trata en el Apéndice 2) . . . Apéndice 2: Una demostración formal queda fuera del alcance de esta monografía . . .

Demostración de los antiguos hindúes: un dibujo y la leyenda «¡MIRA!»

Demostración al estilo de Terence Tao: Teorema 3.3.8. Demostración: véase el ejercicio 3.4.2. Ejercicio 3.4.2: Demuestre el teorema 3.3.8.

---

<a id="s3"></a>

## Diapositiva 3 — Objetivo de la lección:

*PDF: página 3 de `Lec11a.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa, 3 / 5.*

Demostraremos el teorema de existencia de una solución completa. Analizaremos el teorema sobre la solución completa y un compacto.

---

<a id="s4"></a>

## Diapositiva 4 — Solución completa

*PDF: página 4 de `Lec11a.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 2. Sistemas de ED / §6. Prolongación de soluciones. Tipo de página: diapositiva impresa, 4 / 5.*

**Definición 2.6.2** Una solución $`\varphi(t)`$ de un sistema normal en $`(a, b)`$ se llama solución *completa (no prolongable)* si $`\varphi(t)`$ no puede prolongarse ni a la derecha más allá de $`b`$ ni a la izquierda más allá de $`a`$.

**Teorema 2.6.2** Para todo punto $`(t_0, x_0) \in G`$ existe una única solución completa del problema de Cauchy con datos iniciales $`(t_0, x_0)`$.

---

<a id="s5"></a>

## Diapositiva 5 — Demostración del teorema 2.6.2 (comienzo)

*PDF: página 5 de `Lec11a.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

Demostración (teorema 2.6.2):

Consideremos un punto arbitrario $`(t_0,x_0) \in G`$
$`\Rightarrow`$ por el teorema de Picard en $`[t_0-h, t_0+h]`$
$`\exists`$ una solución del problema de Cauchy con datos iniciales $`(t_0,x_0)`$

Prolonguemos esta solución a la derecha y a la izquierda mientras sea posible
$`\Rightarrow`$ una solución completa $`\exists`$

Demostremos ahora la unicidad: (por reducción al absurdo)

Sea $`\varphi(t)`$ una solución completa en $`(a,b) \ni t_0`$, $`\varphi(t_0) = x_0`$

$`\tilde\varphi(t)`$ una solución completa en $`(\tilde a,\tilde b) \ni t_0`$, $`\tilde\varphi(t_0) = x_0`$

Supongamos que $`\tilde b > b`$

*(esquema: en el eje los puntos $`t_0 < b < \tilde b`$, el segmento $`[t_0,b)`$ resaltado en rojo)*

---

<a id="s6"></a>

## Diapositiva 6 — Demostración del teorema 2.6.2 (final)

*PDF: página 6 de `Lec11a.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

Ambas soluciones $`\varphi`$ y $`\tilde\varphi`$ están definidas en $`[t_0,b)`$

$`G`$ es un dominio de unicidad $`\Rightarrow \varphi = \tilde\varphi`$ en $`[t_0,b)`$

$`\Rightarrow \tilde\varphi`$ es una prolongación de $`\varphi`$ a la derecha más allá del punto $`b`$

¡Pero $`\varphi`$ es una solución completa! $`\Rightarrow \tilde b = b`$

$`\Rightarrow \tilde\varphi = \varphi`$ $`t \in [t_0,b)`$, pues $`G`$ es un dominio de unicidad

La prolongación a la izquierda es análoga ∎

---

<a id="s7"></a>

## Diapositiva 7 — Solución completa y compacto

*PDF: página 7 de `Lec11a.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Capítulo 2. Sistemas de ED / §6. Prolongación de soluciones. Tipo de página: diapositiva impresa, 5 / 5, con anotaciones manuscritas.*

*Anotación manuscrita junto a la palabra «compacto»: «un conjunto cerrado y acotado». Esquema manuscrito: el intervalo $`(a,b)`$, con $`(a,a+\delta)`$ y $`(b-\delta,b)`$ sombreados en los extremos.*

**Teorema 2.6.3** Sea $`K`$ un compacto, $`K \subset G`$, y sea $`\varphi(t)`$ una solución completa en $`(a, b)`$. Entonces $`\exists \delta > 0`$ tal que

```math
(t, \varphi(t)) \notin K \qquad \forall t \in (a, a + \delta) \cup (b - \delta, b).
```

**Observación** El enunciado del teorema 2.6.3 significa que una solución completa abandona todo compacto al acercarse a los extremos del intervalo.
