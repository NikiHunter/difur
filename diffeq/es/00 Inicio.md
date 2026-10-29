---
type: inicio
part: [1, 2]
lectures: "1-16"
slides: 275
status: "etapas 1–3 completadas (ambas partes)"
tags: [diffeq, navegación]
---
# Ecuaciones diferenciales — base de conocimiento

Una bóveda de Obsidian para el curso de D. E. Apushkinskaya (RUDN), otoño de 2025. Se han procesado **las dos partes del archivo**: lecciones 1–16 (la lección 11 en dos archivos `Lec11a`/`Lec11b`), 275 páginas de PDF. El examen es escrito, 63 preguntas.

> [!tip] Idiomas y complementos
> - Ediciones: [[00 Старт|Русский]] · [[00 Start|English]] · **Español** (esta). La vista de GitHub de toda la bóveda es la carpeta `diffeq-github/` en la raíz del repositorio.
> - [[Glosario]] — los términos en tres idiomas; [[Notación y convenciones]] — referencias a diapositivas, marcadores, abreviaturas, las dos vistas.
> - [[Práctica — índice|Práctica]] — 114 problemas de práctica con respuestas comprobadas con sympy (añadidos por Claude, no proceden de las clases).
> - Esta edición es una traducción de la bóveda rusa; cada respuesta de examen conserva el enunciado ruso de la pregunta en `original`.

> [!info] Qué contiene la bóveda
> - **Fuentes.** 17 transcripciones página a página `Fuentes/Texto/Lec01-es.md` … `Lec16-es.md`: una sección `## Diapositiva N — … ^sN` por página del PDF, con la incrustación `![[LecNN.pdf#page=N&height=400]]`. Figuras: [[README|README]]; inventario: [[Manifiesto de fuentes|MANIFEST]].
> - **Conceptos** (117 notas, `Conceptos/`): una noción por nota; definiciones, teoremas, lemas con las demostraciones de las diapositivas, métodos con algoritmos. Cada afirmación tiene una referencia a la diapositiva `([[LecNN.pdf#page=N|LN, diap. N]])`.
> - **Ejemplos** (7 ejemplos resueltos de las diapositivas, `Ejemplos/`).
> - **Registro de incidencias**: [[Registro de incidencias]] (62 marcadores `⟦ID⟧`); lagunas en la base de demostraciones: [[Lagunas|Lagunas]].

> [!warning] Importante
> Los PDF **no están en el repositorio** (≈ 108 MiB para las dos partes, por encima del límite de 50 MB). Las incrustaciones `![[LecNN.pdf#page=N]]` solo funcionan con copias locales en `Источники/PDF/`: coloque allí `Lec01.pdf` … `Lec16.pdf` (los nombres, en [[Manifiesto de fuentes|MANIFEST]]).
>
> La capa de texto de los PDF originales está distorsionada (fuentes Computer Modern sin un mapa ToUnicode correcto), así que las fórmulas de las notas de `Conceptos/` se cotejaron con las imágenes de las páginas. Los lapsus evidentes de las diapositivas se corrigen **y se marcan** con el marcador `⟦ID⟧` junto con la versión de la diapositiva (decisión del usuario del 28.10.2026); las transcripciones de `Fuentes/Texto/` se dejan como en las diapositivas.

## Lecciones

| N.º | Fecha | Páginas de PDF | Tema | Transcripción |
|---:|---|---:|---|---|
| 1 | 04.09.2025 | 20 | EDO, solución, problema de Cauchy, Peano, unicidad, campo de direcciones | [[Lec01-es\|Lec01]] |
| 2 | 11.09.2025 | 24 | Isoclinas, forma simétrica, puntos no singulares, integral de una ecuación | [[Lec02-es\|Lec02]] |
| 3 | 18.09.2025 | 20 | Variables separadas/separables, ecuaciones exactas, factor integrante | [[Lec03-es\|Lec03]] |
| 4 | 25.09.2025 | 11 | Ecuaciones lineales, ecuación integral equivalente, Peano | [[Lec04-es\|Lec04]] |
| 5 | 02.10.2025 | 18 | Poligonales de Euler, Arzelà–Ascoli, final de la demostración de Peano | [[Lec05-es\|Lec05]] |
| 6 | 02.10.2025 | 16 | Sistemas de ED, normas vectoriales y matriciales, problema de Cauchy | [[Lec06-es\|Lec06]] |
| 7 | 16.10.2025 | 15 | Condición de Lipschitz, jacobiano, lipschitzianidad en compactos | [[Lec07-es\|Lec07]] |
| 8 | 23.10.2025 | 13 | Teorema de Picard, aproximaciones de Picard, estimaciones factoriales | [[Lec08-es\|Lec08]] |
| 9 | 30.10.2025 | 14 | Convergencia de las aproximaciones, unicidad, lema de Gronwall | [[Lec09-es\|Lec09]] |
| 10 | 06.11.2025 | 14 | Teorema de unicidad, prolongación de soluciones | [[Lec10-es\|Lec10]] |
| 11 (parte 1) | 13.11.2025 | 7 | Solución completa, solución completa y compacto | [[Lec11a-es\|Lec11a]] |
| 11 (parte 2) | 13.11.2025 | 11 | EDL-$n$: definiciones, existencia y unicidad | [[Lec11b-es\|Lec11b]] |
| 12 | 20.11.2025 | 14 | EDLH-$n$: el operador $L$, el wronskiano, SFS | [[Lec12-es\|Lec12]] |
| 13 | 04.12.2025 | 17 | Solución general de una EDLH-$n$, método de Euler | [[Lec13-es\|Lec13]] |
| 14 | 11.12.2025 | 9 | EDLNH-$n$, método de Lagrange | [[Lec14-es\|Lec14]] |
| 15 | 11.12.2025 | 35 | Sistemas lineales: matriz fundamental, métodos de Lagrange y de Euler | [[Lec15-es\|Lec15]] |
| 16 | 18.12.2025 | 17 | Fórmula de Ostrogradski–Liouville, ejemplo de sistema no homogéneo | [[Lec16-es\|Lec16]] |

## Mapa de temas (dependencias)

```mermaid
flowchart TD
    subgraph G1["Capítulo 1 — EDO de primer orden"]
        A1["§1 Nociones básicas: solución, problema de Cauchy, campo de direcciones"]
        A2["§2 Forma simétrica, integral"]
        A3["§3 Tipos integrables"]
        A4["§4 Teorema de Peano: poligonales de Euler, Arzelà–Ascoli"]
    end
    subgraph G2["Capítulo 2 — Sistemas de ED"]
        B1["§1–2 Sistemas normales, forma vectorial, normas"]
        B3["§3 Condición de Lipschitz"]
        B4["§4 Teorema de Picard"]
        B5["§5 Unicidad, lema de Gronwall"]
        B6["§6 Prolongación, solución completa"]
    end
    subgraph G3["Capítulo 3 — ED lineales de orden n"]
        C1["§1 EDL-n: existencia y unicidad"]
        C2["§2 EDLH-n: operador L, wronskiano, SFS"]
        C3["§3 Método de Euler"]
        C4["§4 EDLNH-n, método de Lagrange"]
    end
    subgraph G4["Capítulo 4 — Sistemas lineales de ED"]
        D1["§1 Existencia y unicidad"]
        D2["§2 Sistemas homogéneos, matriz fundamental"]
        D3["§3 Sistemas no homogéneos, método de Lagrange"]
        D4["§4 Método de Euler para sistemas"]
        D5["§5 Fórmula de Ostrogradski–Liouville"]
    end
    A1 --> A2 --> A3
    A1 --> A4
    A4 -->|"Peano en el teorema 1.2.1"| A2
    A1 --> B1
    B1 --> B3 --> B4 --> B5 --> B6
    A4 -.->|"el mismo esquema: ecuación integral"| B4
    B4 --> C1
    B5 --> C1
    C1 --> C2 --> C3
    C2 --> C4
    B5 --> D1
    B6 --> D1
    D1 --> D2 --> D3
    D2 --> D4
    D2 --> D5
    C2 -.->|"caso particular: el wronskiano"| D5
    A3 -.->|"ejemplo n = 1"| D3
```

Un mapa detallado de los conceptos con flechas según `prereqs`: [[Mapa del curso.canvas|Mapa del curso.canvas]].

## Cómo elegir un método

```mermaid
flowchart TD
    S{"¿Qué se da?"}
    S --> F{"ED de primer orden"}
    F -->|"m(x)dx + n(y)dy = 0"| M1["Variables separadas: integral general ∫m(s)ds + ∫n(t)dt = C"]
    F -->|"m1(x)n1(y)dx + m2(x)n2(y)dy = 0"| M2["Separación de variables: dividir entre m2(x)n1(y), comprobar m2 ≡ 0 y n1 ≡ 0"]
    F -->|"∂m/∂y = ∂n/∂x"| M3["Ecuación exacta: u = ∫m(s,y)ds + ∫n(x0,t)dt"]
    F -->|"∂m/∂y ≠ ∂n/∂x"| M4["Factor integrante μ(x) o μ(y), luego la ecuación exacta"]
    F -->|"y' = p(x)y + q(x)"| M5["Lineal: sustitución y = u·v"]
    F -->|"imagen cualitativa"| M6["Campo de direcciones, método de las isoclinas"]
    S --> N{"EDL de orden n"}
    N -->|"homogénea, coeficientes constantes"| E1["Método de Euler: raíces del polinomio característico"]
    N -->|"no homogénea, SFS conocido"| L1["Método de Lagrange: un sistema para α'"]
    S --> Y{"Sistema lineal"}
    Y -->|"dx/dt = Ax, A constante"| E2["Método de Euler: valores y vectores propios de A"]
    Y -->|"no homogéneo, Φ conocida"| L2["Método de Lagrange: φ = Φ ∫ Φ⁻¹Q dt"]
```

Notas de métodos: [[Ecuación con variables separadas]] · [[Separación de variables]] · [[Resolución de la ecuación exacta]] · [[Método del factor integrante]] · [[Resolución de la ecuación lineal de primer orden]] · [[Método de las isoclinas]] · [[Método de Euler]] · [[Método de Lagrange]] · [[Método de Euler para sistemas lineales]] · [[Método de Lagrange para sistemas lineales]].

## Notas por tipo

| Tipo | Cantidad | Ejemplos |
|---|---:|---|
| `definition` | 54 | [[Problema de Cauchy]], [[Campo de direcciones]], [[Condición de Lipschitz]], [[Sistema fundamental de soluciones]], [[Matriz fundamental]] |
| `theorem` | 36 | [[Teorema de Peano]], [[Teorema de Picard]], [[Teorema de unicidad]], [[Teorema de las propiedades del wronskiano]], [[Fórmula de Ostrogradski–Liouville]] |
| `lemma` | 15 | [[Lema de Gronwall]], [[Lema de Arzelà–Ascoli]], [[Lema de la estimación de las iteraciones de Picard]], [[Lema de la derivada de un determinante]] |
| `method` | 9 | [[Método de Euler]], [[Método de Lagrange]], [[Método del factor integrante]] |
| `property` | 3 | [[Normas vectoriales]], [[Norma matricial]], [[Interpretación mecánica de un sistema normal]] |
| `example` | 7 | [[Ejemplo — falta de unicidad para y′ = 2√y]], [[Ejemplo — sistema con matriz ((1, 2), (2, 1)) y término independiente (eᵗ, 0)]] |

Estados: `verified` — 117, `needs-check` — 7 (notas con marcadores abiertos).

## Examen

- [[Plan de estudio|Plan de estudio]]: una lista de las 63 preguntas por días, con tiempos y avisos de lagunas.
- [[Cobertura|Cobertura]]: las matrices «diapositiva → conceptos → preguntas» y «pregunta → diapositivas».
- [[Lagunas|Lagunas]]: lo que no está en las diapositivas (por concepto y por pregunta), confianza de las respuestas.
- [[Hoja de fórmulas|Hoja de fórmulas]] y [[Lista de control|Lista de control]]: repaso breve y autocomprobación.
- Tarjetas `pregunta::respuesta`: la sección `## Tarjetas` de cada respuesta (complemento Spaced Repetition, etiqueta `#flashcards/ode`).

**Capítulo 1:** [[Q01 EDO de primer orden, solución, curva integral, problema de Cauchy|Q01]] · [[Q02 Teoremas de existencia y unicidad, soluciones singulares, generales y particulares|Q02]] · [[Q03 Campo de direcciones|Q03]] · [[Q04 Elementos del campo de direcciones y curvas integrales, método de las isoclinas|Q04]] · [[Q05 Ecuación en forma simétrica, problema de Cauchy, punto singular|Q05]] · [[Q06 Existencia y unicidad para ecuaciones en forma simétrica|Q06]] · [[Q07 Integral e integral suave|Q07]] · [[Q08 Ecuaciones con variables separadas|Q08]] · [[Q09 Ecuaciones de variables separables|Q09]] · [[Q10 Ecuaciones exactas|Q10]] · [[Q11 Factor integrante|Q11]] · [[Q12 Ecuación lineal de primer orden|Q12]] · [[Q13 Teorema de Peano y lema de la ecuación integral equivalente|Q13]] · [[Q14 Inicio de la demostración del teorema de Peano|Q14]] · [[Q15 Poligonales de Euler y el lema de sus propiedades|Q15]] · [[Q16 Lema de la desigualdad para poligonales de Euler|Q16]] · [[Q17 Acotación uniforme, equicontinuidad, lema de Arzelà–Ascoli|Q17]] · [[Q18 Acotación uniforme y equicontinuidad de las poligonales de Euler|Q18]] · [[Q19 Conclusión de la demostración del teorema de Peano|Q19]]

**Capítulo 2:** [[Q20 Sistemas normales y su relación con las EDO de orden m|Q20]] · [[Q21 Interpretación mecánica de un sistema normal|Q21]] · [[Q22 Forma vectorial de un sistema normal, normas, funciones vectoriales|Q22]] · [[Q23 Condición de Lipschitz y condición de Lipschitz local|Q23]] · [[Q24 Criterio de lipschitzianidad local|Q24]] · [[Q25 Teorema de las funciones lipschitzianas en compactos|Q25]] · [[Q26 Teorema de Picard e inicio de su demostración|Q26]] · [[Q27 Lema de las propiedades de las iteraciones de Picard|Q27]] · [[Q28 Lema de la estimación de las iteraciones de Picard|Q28]] · [[Q29 Lema de la convergencia uniforme de las iteraciones de Picard|Q29]] · [[Q30 Conclusión de la demostración del teorema de Picard|Q30]] · [[Q31 Punto de unicidad y dominio de unicidad|Q31]] · [[Q32 Lema de Gronwall|Q32]] · [[Q33 Teorema de unicidad|Q33]] · [[Q34 Teorema de existencia y unicidad|Q34]] · [[Q35 Prolongación de soluciones|Q35]] · [[Q36 Condiciones para prolongar una solución más allá de un punto|Q36]] · [[Q37 Teorema de existencia de una solución completa|Q37]] · [[Q38 Teorema de la solución completa y un compacto|Q38]]

**Capítulo 3:** [[Q39 EDO lineales de orden superior, definiciones básicas|Q39]] · [[Q40 Teorema de existencia y unicidad para EDL-n|Q40]] · [[Q41 Propiedades del operador L|Q41]] · [[Q42 Wronskiano|Q42]] · [[Q43 Teorema de las propiedades del wronskiano|Q43]] · [[Q44 Sistema fundamental de soluciones y el teorema de su existencia|Q44]] · [[Q45 Teorema de la solución general de una EDLH-n|Q45]] · [[Q46 Polinomio característico y sus raíces|Q46]] · [[Q47 Cuasimonomios y su independencia lineal|Q47]] · [[Q48 Sistema fundamental real|Q48]] · [[Q49 Justificación del método de Euler|Q49]] · [[Q50 Solución general de una EDLNH-n|Q50]] · [[Q51 Justificación del método de Lagrange|Q51]]

**Capítulo 4:** [[Q52 Existencia y unicidad de soluciones de un sistema lineal|Q52]] · [[Q53 Teorema del conjunto de soluciones de un sistema lineal homogéneo|Q53]] · [[Q54 Teorema de las propiedades de las soluciones de un sistema lineal homogéneo|Q54]] · [[Q55 Existencia de una matriz fundamental|Q55]] · [[Q56 Solución general de un sistema lineal homogéneo|Q56]] · [[Q57 Forma general de una matriz fundamental|Q57]] · [[Q58 Teorema de las propiedades de la matriz fundamental|Q58]] · [[Q59 Solución general de un sistema lineal no homogéneo|Q59]] · [[Q60 Justificación del método de Lagrange para sistemas lineales|Q60]] · [[Q61 Justificación del método de Euler para sistemas lineales|Q61]] · [[Q62 Lema de la derivada de un determinante|Q62]] · [[Q63 Fórmula de Ostrogradski–Liouville|Q63]]

## Etapas

1. **Etapa 1 — fuentes (hecha, ambas partes).** Transcripción página a página, figuras, registro de incidencias.
2. **Etapa 2 — notas atómicas (hecha).** `Conceptos/`, `Ejemplos/`, el mapa de temas de arriba, [[Mapa del curso.canvas|canvas]]. Todas las fórmulas se cotejaron con las imágenes de las páginas.
3. **Etapa 3 — respuestas escritas (hecha).** Las 63 notas `Preguntas/Q01 … Q63` se componen incrustando los bloques `![[Concepto#^def]]`, `![[Concepto#^thm]]`, `![[Concepto#^proof]]`; los materiales de estudio están en la sección «Examen» de arriba.

Plantillas: [[Plantilla de diapositiva|diapositiva]] · [[Plantilla de concepto|concepto]] · [[Plantilla de teorema|teorema]] · [[Plantilla de método|método]] · [[Plantilla de ejemplo|ejemplo]] · [[Plantilla de pregunta|pregunta]] (la carpeta de plantillas se define en `.obsidian/templates.json`). Grafo: colores por capítulo (etiquetas `ode/…`), preguntas en rojo, ejemplos en naranja, fuentes en gris (`.obsidian/graph.json`).

Véase también [[Registro de incidencias]], [[Manifiesto de fuentes|MANIFEST]].
