---
type: inicio
status: etapas 1–3 completadas (ambas partes)
tags:
- diffeq
- navegación
---
# Ecuaciones diferenciales — base de conocimiento

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/00 Inicio.md`](<../../diffeq/es/00 Inicio.md>). Edite la fuente, no este archivo.

Una bóveda de Obsidian para el curso de D. E. Apushkinskaya (RUDN), otoño de 2025. Se han procesado **las dos partes del archivo**: lecciones 1–16 (la lección 11 en dos archivos `Lec11a`/`Lec11b`), 275 páginas de PDF. El examen es escrito, 63 preguntas.

> [!TIP]
> **Idiomas y complementos**
>
> - Ediciones: [Русский](<../ru/00 Старт.md>) · [English](<../en/00 Start.md>) · **Español** (esta). La vista de GitHub de toda la bóveda es la carpeta `diffeq-github/` en la raíz del repositorio.
> - [Glosario](Glosario.md) — los términos en tres idiomas; [Notación y convenciones](<Notación y convenciones.md>) — referencias a diapositivas, marcadores, abreviaturas, las dos vistas.
> - [Práctica](<Práctica/Práctica — índice.md>) — 114 problemas de práctica con respuestas comprobadas con sympy (añadidos por Claude, no proceden de las clases).
> - Esta edición es una traducción de la bóveda rusa; cada respuesta de examen conserva el enunciado ruso de la pregunta en `original`.

> [!NOTE]
> **Qué contiene la bóveda**
>
> - **Fuentes.** 17 transcripciones página a página `Fuentes/Texto/Lec01-es.md` … `Lec16-es.md`: una sección `## Diapositiva N — … ^sN` por página del PDF, con la incrustación `![[LecNN.pdf#page=N&height=400]]`. Figuras: [README](../Источники/Рисунки/README.md); inventario: [MANIFEST](<Fuentes/Manifiesto de fuentes.md>).
> - **Conceptos** (117 notas, `Conceptos/`): una noción por nota; definiciones, teoremas, lemas con las demostraciones de las diapositivas, métodos con algoritmos. Cada afirmación tiene una referencia a la diapositiva `([[LecNN.pdf#page=N|LN, diap. N]])`.
> - **Ejemplos** (7 ejemplos resueltos de las diapositivas, `Ejemplos/`).
> - **Registro de incidencias**: [Registro de incidencias](<Registro de incidencias.md>) (62 marcadores `⟦ID⟧`); lagunas en la base de demostraciones: [Lagunas](Examen/Lagunas.md).

> [!WARNING]
> **Importante**
>
> Los PDF **no están en el repositorio** (≈ 108 MiB para las dos partes, por encima del límite de 50 MB). Las incrustaciones `![[LecNN.pdf#page=N]]` solo funcionan con copias locales en `Источники/PDF/`: coloque allí `Lec01.pdf` … `Lec16.pdf` (los nombres, en [MANIFEST](<Fuentes/Manifiesto de fuentes.md>)).
>
> La capa de texto de los PDF originales está distorsionada (fuentes Computer Modern sin un mapa ToUnicode correcto), así que las fórmulas de las notas de `Conceptos/` se cotejaron con las imágenes de las páginas. Los lapsus evidentes de las diapositivas se corrigen **y se marcan** con el marcador `⟦ID⟧` junto con la versión de la diapositiva (decisión del usuario del 28.10.2026); las transcripciones de `Fuentes/Texto/` se dejan como en las diapositivas.

## Lecciones

| N.º | Fecha | Páginas de PDF | Tema | Transcripción |
|---:|---|---:|---|---|
| 1 | 04.09.2025 | 20 | EDO, solución, problema de Cauchy, Peano, unicidad, campo de direcciones | [Lec01](Fuentes/Texto/Lec01-es.md) |
| 2 | 11.09.2025 | 24 | Isoclinas, forma simétrica, puntos no singulares, integral de una ecuación | [Lec02](Fuentes/Texto/Lec02-es.md) |
| 3 | 18.09.2025 | 20 | Variables separadas/separables, ecuaciones exactas, factor integrante | [Lec03](Fuentes/Texto/Lec03-es.md) |
| 4 | 25.09.2025 | 11 | Ecuaciones lineales, ecuación integral equivalente, Peano | [Lec04](Fuentes/Texto/Lec04-es.md) |
| 5 | 02.10.2025 | 18 | Poligonales de Euler, Arzelà–Ascoli, final de la demostración de Peano | [Lec05](Fuentes/Texto/Lec05-es.md) |
| 6 | 02.10.2025 | 16 | Sistemas de ED, normas vectoriales y matriciales, problema de Cauchy | [Lec06](Fuentes/Texto/Lec06-es.md) |
| 7 | 16.10.2025 | 15 | Condición de Lipschitz, jacobiano, lipschitzianidad en compactos | [Lec07](Fuentes/Texto/Lec07-es.md) |
| 8 | 23.10.2025 | 13 | Teorema de Picard, aproximaciones de Picard, estimaciones factoriales | [Lec08](Fuentes/Texto/Lec08-es.md) |
| 9 | 30.10.2025 | 14 | Convergencia de las aproximaciones, unicidad, lema de Gronwall | [Lec09](Fuentes/Texto/Lec09-es.md) |
| 10 | 06.11.2025 | 14 | Teorema de unicidad, prolongación de soluciones | [Lec10](Fuentes/Texto/Lec10-es.md) |
| 11 (parte 1) | 13.11.2025 | 7 | Solución completa, solución completa y compacto | [Lec11a](Fuentes/Texto/Lec11a-es.md) |
| 11 (parte 2) | 13.11.2025 | 11 | EDL-$`n`$: definiciones, existencia y unicidad | [Lec11b](Fuentes/Texto/Lec11b-es.md) |
| 12 | 20.11.2025 | 14 | EDLH-$`n`$: el operador $`L`$, el wronskiano, SFS | [Lec12](Fuentes/Texto/Lec12-es.md) |
| 13 | 04.12.2025 | 17 | Solución general de una EDLH-$`n`$, método de Euler | [Lec13](Fuentes/Texto/Lec13-es.md) |
| 14 | 11.12.2025 | 9 | EDLNH-$`n`$, método de Lagrange | [Lec14](Fuentes/Texto/Lec14-es.md) |
| 15 | 11.12.2025 | 35 | Sistemas lineales: matriz fundamental, métodos de Lagrange y de Euler | [Lec15](Fuentes/Texto/Lec15-es.md) |
| 16 | 18.12.2025 | 17 | Fórmula de Ostrogradski–Liouville, ejemplo de sistema no homogéneo | [Lec16](Fuentes/Texto/Lec16-es.md) |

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

Un mapa detallado de los conceptos con flechas según `prereqs`: [Mapa del curso.canvas](<../../diffeq/es/Mapa del curso.canvas>) (lienzo de Obsidian).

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

Notas de métodos: [Ecuación con variables separadas](<Conceptos/Ecuación con variables separadas.md>) · [Separación de variables](<Conceptos/Separación de variables.md>) · [Resolución de la ecuación exacta](<Conceptos/Resolución de la ecuación exacta.md>) · [Método del factor integrante](<Conceptos/Método del factor integrante.md>) · [Resolución de la ecuación lineal de primer orden](<Conceptos/Resolución de la ecuación lineal de primer orden.md>) · [Método de las isoclinas](<Conceptos/Método de las isoclinas.md>) · [Método de Euler](<Conceptos/Método de Euler.md>) · [Método de Lagrange](<Conceptos/Método de Lagrange.md>) · [Método de Euler para sistemas lineales](<Conceptos/Método de Euler para sistemas lineales.md>) · [Método de Lagrange para sistemas lineales](<Conceptos/Método de Lagrange para sistemas lineales.md>).

## Notas por tipo

| Tipo | Cantidad | Ejemplos |
|---|---:|---|
| `definition` | 54 | [Problema de Cauchy](<Conceptos/Problema de Cauchy.md>), [Campo de direcciones](<Conceptos/Campo de direcciones.md>), [Condición de Lipschitz](<Conceptos/Condición de Lipschitz.md>), [Sistema fundamental de soluciones](<Conceptos/Sistema fundamental de soluciones.md>), [Matriz fundamental](<Conceptos/Matriz fundamental.md>) |
| `theorem` | 36 | [Teorema de Peano](<Conceptos/Teorema de Peano.md>), [Teorema de Picard](<Conceptos/Teorema de Picard.md>), [Teorema de unicidad](<Conceptos/Teorema de unicidad.md>), [Teorema de las propiedades del wronskiano](<Conceptos/Teorema de las propiedades del wronskiano.md>), [Fórmula de Ostrogradski–Liouville](<Conceptos/Fórmula de Ostrogradski–Liouville.md>) |
| `lemma` | 15 | [Lema de Gronwall](<Conceptos/Lema de Gronwall.md>), [Lema de Arzelà–Ascoli](<Conceptos/Lema de Arzelà–Ascoli.md>), [Lema de la estimación de las iteraciones de Picard](<Conceptos/Lema de la estimación de las iteraciones de Picard.md>), [Lema de la derivada de un determinante](<Conceptos/Lema de la derivada de un determinante.md>) |
| `method` | 9 | [Método de Euler](<Conceptos/Método de Euler.md>), [Método de Lagrange](<Conceptos/Método de Lagrange.md>), [Método del factor integrante](<Conceptos/Método del factor integrante.md>) |
| `property` | 3 | [Normas vectoriales](<Conceptos/Normas vectoriales.md>), [Norma matricial](<Conceptos/Norma matricial.md>), [Interpretación mecánica de un sistema normal](<Conceptos/Interpretación mecánica de un sistema normal.md>) |
| `example` | 7 | [Ejemplo — falta de unicidad para y′ = 2√y](<Ejemplos/Ejemplo — falta de unicidad para y′ = 2√y.md>), [Ejemplo — sistema con matriz ((1, 2), (2, 1)) y término independiente (eᵗ, 0)](<Ejemplos/Ejemplo — sistema con matriz ((1, 2), (2, 1)) y término independiente (eᵗ, 0).md>) |

Estados: `verified` — 117, `needs-check` — 7 (notas con marcadores abiertos).

## Examen

- [Plan de estudio](<Examen/Plan de estudio.md>): una lista de las 63 preguntas por días, con tiempos y avisos de lagunas.
- [Cobertura](Examen/Cobertura.md): las matrices «diapositiva → conceptos → preguntas» y «pregunta → diapositivas».
- [Lagunas](Examen/Lagunas.md): lo que no está en las diapositivas (por concepto y por pregunta), confianza de las respuestas.
- [Hoja de fórmulas](<Examen/Hoja de fórmulas.md>) y [Lista de control](<Examen/Lista de control.md>): repaso breve y autocomprobación.
- Tarjetas `pregunta::respuesta`: la sección `## Tarjetas` de cada respuesta (complemento Spaced Repetition, etiqueta `#flashcards/ode`).

**Capítulo 1:** [Q01](<Preguntas/Q01 EDO de primer orden, solución, curva integral, problema de Cauchy.md>) · [Q02](<Preguntas/Q02 Teoremas de existencia y unicidad, soluciones singulares, generales y particulares.md>) · [Q03](<Preguntas/Q03 Campo de direcciones.md>) · [Q04](<Preguntas/Q04 Elementos del campo de direcciones y curvas integrales, método de las isoclinas.md>) · [Q05](<Preguntas/Q05 Ecuación en forma simétrica, problema de Cauchy, punto singular.md>) · [Q06](<Preguntas/Q06 Existencia y unicidad para ecuaciones en forma simétrica.md>) · [Q07](<Preguntas/Q07 Integral e integral suave.md>) · [Q08](<Preguntas/Q08 Ecuaciones con variables separadas.md>) · [Q09](<Preguntas/Q09 Ecuaciones de variables separables.md>) · [Q10](<Preguntas/Q10 Ecuaciones exactas.md>) · [Q11](<Preguntas/Q11 Factor integrante.md>) · [Q12](<Preguntas/Q12 Ecuación lineal de primer orden.md>) · [Q13](<Preguntas/Q13 Teorema de Peano y lema de la ecuación integral equivalente.md>) · [Q14](<Preguntas/Q14 Inicio de la demostración del teorema de Peano.md>) · [Q15](<Preguntas/Q15 Poligonales de Euler y el lema de sus propiedades.md>) · [Q16](<Preguntas/Q16 Lema de la desigualdad para poligonales de Euler.md>) · [Q17](<Preguntas/Q17 Acotación uniforme, equicontinuidad, lema de Arzelà–Ascoli.md>) · [Q18](<Preguntas/Q18 Acotación uniforme y equicontinuidad de las poligonales de Euler.md>) · [Q19](<Preguntas/Q19 Conclusión de la demostración del teorema de Peano.md>)

**Capítulo 2:** [Q20](<Preguntas/Q20 Sistemas normales y su relación con las EDO de orden m.md>) · [Q21](<Preguntas/Q21 Interpretación mecánica de un sistema normal.md>) · [Q22](<Preguntas/Q22 Forma vectorial de un sistema normal, normas, funciones vectoriales.md>) · [Q23](<Preguntas/Q23 Condición de Lipschitz y condición de Lipschitz local.md>) · [Q24](<Preguntas/Q24 Criterio de lipschitzianidad local.md>) · [Q25](<Preguntas/Q25 Teorema de las funciones lipschitzianas en compactos.md>) · [Q26](<Preguntas/Q26 Teorema de Picard e inicio de su demostración.md>) · [Q27](<Preguntas/Q27 Lema de las propiedades de las iteraciones de Picard.md>) · [Q28](<Preguntas/Q28 Lema de la estimación de las iteraciones de Picard.md>) · [Q29](<Preguntas/Q29 Lema de la convergencia uniforme de las iteraciones de Picard.md>) · [Q30](<Preguntas/Q30 Conclusión de la demostración del teorema de Picard.md>) · [Q31](<Preguntas/Q31 Punto de unicidad y dominio de unicidad.md>) · [Q32](<Preguntas/Q32 Lema de Gronwall.md>) · [Q33](<Preguntas/Q33 Teorema de unicidad.md>) · [Q34](<Preguntas/Q34 Teorema de existencia y unicidad.md>) · [Q35](<Preguntas/Q35 Prolongación de soluciones.md>) · [Q36](<Preguntas/Q36 Condiciones para prolongar una solución más allá de un punto.md>) · [Q37](<Preguntas/Q37 Teorema de existencia de una solución completa.md>) · [Q38](<Preguntas/Q38 Teorema de la solución completa y un compacto.md>)

**Capítulo 3:** [Q39](<Preguntas/Q39 EDO lineales de orden superior, definiciones básicas.md>) · [Q40](<Preguntas/Q40 Teorema de existencia y unicidad para EDL-n.md>) · [Q41](<Preguntas/Q41 Propiedades del operador L.md>) · [Q42](<Preguntas/Q42 Wronskiano.md>) · [Q43](<Preguntas/Q43 Teorema de las propiedades del wronskiano.md>) · [Q44](<Preguntas/Q44 Sistema fundamental de soluciones y el teorema de su existencia.md>) · [Q45](<Preguntas/Q45 Teorema de la solución general de una EDLH-n.md>) · [Q46](<Preguntas/Q46 Polinomio característico y sus raíces.md>) · [Q47](<Preguntas/Q47 Cuasimonomios y su independencia lineal.md>) · [Q48](<Preguntas/Q48 Sistema fundamental real.md>) · [Q49](<Preguntas/Q49 Justificación del método de Euler.md>) · [Q50](<Preguntas/Q50 Solución general de una EDLNH-n.md>) · [Q51](<Preguntas/Q51 Justificación del método de Lagrange.md>)

**Capítulo 4:** [Q52](<Preguntas/Q52 Existencia y unicidad de soluciones de un sistema lineal.md>) · [Q53](<Preguntas/Q53 Teorema del conjunto de soluciones de un sistema lineal homogéneo.md>) · [Q54](<Preguntas/Q54 Teorema de las propiedades de las soluciones de un sistema lineal homogéneo.md>) · [Q55](<Preguntas/Q55 Existencia de una matriz fundamental.md>) · [Q56](<Preguntas/Q56 Solución general de un sistema lineal homogéneo.md>) · [Q57](<Preguntas/Q57 Forma general de una matriz fundamental.md>) · [Q58](<Preguntas/Q58 Teorema de las propiedades de la matriz fundamental.md>) · [Q59](<Preguntas/Q59 Solución general de un sistema lineal no homogéneo.md>) · [Q60](<Preguntas/Q60 Justificación del método de Lagrange para sistemas lineales.md>) · [Q61](<Preguntas/Q61 Justificación del método de Euler para sistemas lineales.md>) · [Q62](<Preguntas/Q62 Lema de la derivada de un determinante.md>) · [Q63](<Preguntas/Q63 Fórmula de Ostrogradski–Liouville.md>)

## Etapas

1. **Etapa 1 — fuentes (hecha, ambas partes).** Transcripción página a página, figuras, registro de incidencias.
2. **Etapa 2 — notas atómicas (hecha).** `Conceptos/`, `Ejemplos/`, el mapa de temas de arriba, [canvas](<../../diffeq/es/Mapa del curso.canvas>) (lienzo de Obsidian). Todas las fórmulas se cotejaron con las imágenes de las páginas.
3. **Etapa 3 — respuestas escritas (hecha).** Las 63 notas `Preguntas/Q01 … Q63` se componen incrustando los bloques `![[Concepto#^def]]`, `![[Concepto#^thm]]`, `![[Concepto#^proof]]`; los materiales de estudio están en la sección «Examen» de arriba.

Plantillas: [diapositiva](<Plantillas/Plantilla de diapositiva.md>) · [concepto](<Plantillas/Plantilla de concepto.md>) · [teorema](<Plantillas/Plantilla de teorema.md>) · [método](<Plantillas/Plantilla de método.md>) · [ejemplo](<Plantillas/Plantilla de ejemplo.md>) · [pregunta](<Plantillas/Plantilla de pregunta.md>) (la carpeta de plantillas se define en `.obsidian/templates.json`). Grafo: colores por capítulo (etiquetas `ode/…`), preguntas en rojo, ejemplos en naranja, fuentes en gris (`.obsidian/graph.json`).

Véase también [Registro de incidencias](<Registro de incidencias.md>), [MANIFEST](<Fuentes/Manifiesto de fuentes.md>).
