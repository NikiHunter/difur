---
type: manifest
status: verified
---
# MANIFEST — fuentes del curso «Ecuaciones diferenciales»

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Fuentes/Manifiesto de fuentes.md`](<../../../diffeq/es/Fuentes/Manifiesto de fuentes.md>). Edite la fuente, no este archivo.

Elaborado en la etapa 0 (parte 1 del archivo). Idioma de las notas originales: ruso; esta página es la traducción al español.

## De dónde salió cada cosa

- `difur.txt` en la raíz del repositorio es un **puntero de Git LFS** (134 bytes, objeto de 110 086 552 bytes). El objeto en sí no es accesible desde el entorno aislado; **no se usó**.
- En `main` el usuario añadió `difur_part_1.txt` (58 661 083 bytes) y `difur_part_2.txt` (51 425 491 bytes): dos **archivos zip independientes cifrados con AES**, de 9 ficheros cada uno. Descargados a través de `codeload.github.com`.
- La contraseña se pasó mediante la variable de entorno `DIFFEQ_ZIP_PWD`, leída de un archivo fuera del repositorio (`/tmp/diffeq/.pwd`, permisos 600, eliminado tras el desempaquetado). La contraseña no llegó al repositorio, a los registros, a los nombres de procesos ni a las notas.
- Desempaquetado: `pyzipper` (AES), `/tmp/diffeq/extract/part1/`, comprobación de zip-slip, omisión de `__MACOSX` y `.DS_Store`. Los archivos originales no se modificaron y no se incluyen en commits.
- Rama: `arena/f06012ab-difur` (la rama de la sesión es fija; la solicitada `import/diffeq-exam` no está disponible).

## Parte 1 — procesada (lecciones 1–9)

Tamaño total de los PDF: 57.7 MiB (> 50 MB). Por decisión del usuario **los PDF no se incluyen en el repositorio**: se añadió la regla `diffeq/Источники/PDF/` a `.gitignore`. Las copias locales están en su sitio y Obsidian puede abrirlas; tras clonar la bóveda, hay que colocar allí los PDF a mano.

| Nombre original en el archivo | Nombre normalizado | Págs. | Capa de texto | Tamaño | Sospechas |
|---|---|---:|---|---:|---|
| `ode25_26_lecture_1_notes.pdf` | `Lec01.pdf` | 20 | parcial | 5.7 MiB | pizarras sin texto: 5 págs. (4, 5, 6, 13, 16); símbolos distorsionados en las fórmulas; diapositivas impresas: 15 | 
| `ode25_26_lecture_2_note.pdf` | `Lec02.pdf` | 24 | parcial | 8.6 MiB | pizarras sin texto: 8 págs. (7, 11, 13, 14, 17, 21, 22, 23); símbolos distorsionados en las fórmulas; diapositivas impresas: 16 | 
| `ode25_26_lecture_3_notes.pdf` | `Lec03.pdf` | 20 | parcial | 8.5 MiB | pizarras sin texto: 9 págs. (6, 9, 11, 12, 13, 17, 18, 19, 20); símbolos distorsionados en las fórmulas; contador del pie: 12 (discrepancia, véase el registro de incidencias); diapositivas impresas: 11 | 
| `ode25_26_lecture_4_notes.pdf` | `Lec04.pdf` | 11 | parcial | 2.9 MiB | pizarras sin texto: 4 págs. (5, 6, 10, 11); símbolos distorsionados en las fórmulas; diapositivas impresas: 7 | 
| `ode25_26_lecture-5_notes.pdf` | `Lec05.pdf` | 18 | parcial | 10.0 MiB | pizarras sin texto: 8 págs. (5, 6, 9, 10, 12, 16, 17, 18); símbolos distorsionados en las fórmulas; diapositivas impresas: 10 | 
| `ode25_26_lecture_6_notes.pdf` | `Lec06.pdf` | 16 | parcial | 1.9 MiB | pizarras sin texto: 2 págs. (8, 11); símbolos distorsionados en las fórmulas; diapositivas impresas: 14 | 
| `ode25_26_lecture_7_notes.pdf` | `Lec07.pdf` | 15 | parcial | 7.7 MiB | pizarras sin texto: 9 págs. (6, 8, 9, 10, 11, 12, 13, 14, 15); símbolos distorsionados en las fórmulas; diapositivas impresas: 6 | 
| `ode25_26_lecture_8_notes.pdf` | `Lec08.pdf` | 13 | parcial | 5.7 MiB | pizarras sin texto: 6 págs. (6, 7, 9, 10, 12, 13); símbolos distorsionados en las fórmulas; diapositivas impresas: 7 | 
| `ode25_26_lecture_9_notes.pdf` | `Lec09.pdf` | 14 | parcial | 6.8 MiB | pizarras sin texto: 6 págs. (6, 7, 9, 10, 13, 14); símbolos distorsionados en las fórmulas; diapositivas impresas: 8 | 

Fechas en las portadas: L01 — 4 de septiembre de 2025, L02 — 11 de septiembre de 2025, L03 — 18 de septiembre de 2025, L04 — 25 de septiembre de 2025, L05 — 2 de octubre de 2025, L06 — 2 de octubre de 2025, L07 — 16 de octubre de 2025, L08 — 23 de octubre de 2025, L09 — 30 de octubre de 2025. Las lecciones 5 y 6 tienen la misma fecha: véase `Registro de incidencias.md`.

**Los nombres normalizados están fijados** y ya no cambiarán: son los destinos de los enlaces `[[LecNN.pdf#page=N]]` y `[[LecNN#^sN]]`.

## Numeración de páginas y diapositivas

**El número de sección de una transcripción = el número de página del PDF.** Las transcripciones página a página de la parte 1 están en `Fuentes/Texto/Lec01-es.md` … `Lec09-es.md` (151 secciones para 151 páginas); las figuras extraídas, en `Источники/Рисунки/`; el registro de incidencias es `Registro de incidencias.md`. Las propias diapositivas impresas llevan un contador impreso de la forma `k / M`, que no coincide con el número de página: entre ellas se intercalan páginas manuscritas («pizarras») sin pie (apariciones paso a paso / anotaciones manuscritas). Cada sección de `Texto/LecNN-es.md` indica tanto el número impreso como el tipo de página. Los enlaces `^sN` y `#page=N` siempre se refieren a la página del PDF. En la lección 3 el contador del pie (12) es una unidad mayor que el número de diapositivas impresas (11 = 20 − 9 pizarras): probablemente una errata de la fuente, véase `Registro de incidencias.md`.

## Parte 2 — aplazada (lecciones 10–16 y preguntas)

El segundo archivo solo se desempaquetó hasta su índice (los nombres y tamaños se tomaron del directorio central del zip; el contenido no se leyó). Por indicación del usuario, las preguntas de examen y la segunda mitad de las lecciones se procesan **más tarde**.

| Nombre del archivo en la parte 2 | Tamaño | Uso previsto |
|---|---:|---|
| `ode25_26_lecture_10_notes.pdf` | 6.95 MiB | lección del curso — etapa 0/1 de la segunda tanda (más tarde) |
| `ode25_26_lecture_11_part1_notes.pdf` | 2.59 MiB | lección del curso — etapa 0/1 de la segunda tanda (más tarde) |
| `ode25_26_lecture_11_part2_notes.pdf` | 2.95 MiB | lección del curso — etapa 0/1 de la segunda tanda (más tarde) |
| `ode25_26_lecture_12_notes.pdf` | 6.29 MiB | lección del curso — etapa 0/1 de la segunda tanda (más tarde) |
| `ode25_26_lecture_13_notes.pdf` | 9.07 MiB | lección del curso — etapa 0/1 de la segunda tanda (más tarde) |
| `ode25_26_lecture_14_notes.pdf` | 3.10 MiB | lección del curso — etapa 0/1 de la segunda tanda (más tarde) |
| `ode25_26_lecture_15_notes.pdf` | 12.13 MiB | lección del curso — etapa 0/1 de la segunda tanda (más tarde) |
| `ode25_26_lecture_16_notes.pdf` | 7.61 MiB | lección del curso — etapa 0/1 de la segunda tanda (más tarde) |
| `Вопросы к экзамену.docx` | 0.02 MiB | lista de preguntas de examen, literal y con la numeración original (etapa 3, más tarde) |

## Archivos que no son PDF

- `Вопросы к экзамену.docx` («Preguntas de examen», parte 2) es el único archivo que no es PDF en los archivos comprimidos; se extraerá en la etapa 3 y se usará como lista literal de preguntas. Aún no se ha leído.
- `.gitattributes` en la raíz registra `difur.txt` como LFS; no tiene relación con las carpetas nuevas y no se modificó.
- Dentro de los archivos no hay `__MACOSX`, ni `.DS_Store`, ni carpetas anidadas.

## Limitaciones conocidas de la fuente

1. La capa de texto de las diapositivas impresas quedó distorsionada en la exportación (fuentes CM sin un mapa ToUnicode correcto): `⇢` en lugar de `⊂`, `!` en lugar de `→`, `8` en lugar de `∀`, `9` en lugar de `∃`, `⌘` en lugar de `≡`, `↵` en lugar de `α`, `@` en lugar de `∂`. La restauración se hace a partir de la imagen de la página; los puntos dudosos se marcan con `⟦ID⟧` y se anotan en `Registro de incidencias.md`.
2. Las «pizarras» manuscritas no tienen capa de texto (curvas vectoriales); se leyeron a partir del renderizado de la página.
3. Algunas figuras son inserciones rasterizadas; se extrajeron a `Источники/Рисунки/`.

---

## Parte 2 — procesada (lecciones 10–16, preguntas de examen)

La importación se hizo en la rama `import/diffeq-exam-part2` (creada desde `main` con la parte 1). El archivo `difur_part_2.txt` es un zip cifrado con AES (firma `PK\x03\x04`, versión 5.1, método 99). La contraseña se pasó mediante una variable de entorno desde un archivo temporal fuera del repositorio (permisos 600, eliminado justo después del desempaquetado); no llegó a comandos, registros, notas ni commits. Desempaquetado: `pyzipper`, directorio `/tmp/diffeq/extract/part2/`, comprobación de zip-slip, omisión de `__MACOSX`/`.DS_Store` (no hay ninguno en el archivo). El archivo no se modificó y no se incluye en commits.

Tamaño total de los PDF de la parte 2: **50.69 MiB (53.16 MB) > 50 MB**; la regla de `.gitignore` de la parte 1 (`diffeq/Источники/PDF/`) sigue vigente, así que los PDF no se incluyen en el repositorio. Las copias locales `Lec10.pdf` … `Lec16.pdf` están en `Источники/PDF/`.

| Nombre original en el archivo | Nombre normalizado | Págs. | Capa de texto | Tamaño | Sospechas |
|---|---|---:|---|---:|---|
| `ode25_26_lecture_10_notes.pdf` | `Lec10.pdf` | 14 | parcial | 6.95 MiB | pizarras sin texto: 7 págs. (5–7, 11–14); el pie dice «lección 9» ⟦T-L10P00⟧; diapositivas impresas: 7 |
| `ode25_26_lecture_11_part1_notes.pdf` | `Lec11a.pdf` | 7 | parcial | 2.59 MiB | pizarras sin texto: 2 págs. (5, 6); anotaciones manuscritas en la diapositiva impresa 7; diapositivas impresas: 5 |
| `ode25_26_lecture_11_part2_notes.pdf` | `Lec11b.pdf` | 11 | parcial | 2.95 MiB | pizarras sin texto: 4 págs. (6, 9–11); diapositivas impresas: 7 |
| `ode25_26_lecture_12_notes.pdf` | `Lec12.pdf` | 14 | parcial | 6.29 MiB | pizarras sin texto: 6 págs. (6, 9–12, 14); la cabecera de la subsección es ilegible ⟦S-L12P04⟧; diapositivas impresas: 8 |
| `ode25_26_lecture_13_notes.pdf` | `Lec13.pdf` | 17 | parcial | 9.07 MiB | pizarras sin texto: 9 págs. (5–7, 9, 10, 13–15, 17); imágenes rasterizadas decorativas en la pág. 2; diapositivas impresas: 8 |
| `ode25_26_lecture_14_notes.pdf` | `Lec14.pdf` | 9 | parcial | 3.10 MiB | pizarras sin texto: 3 págs. (6, 8, 9); la cita del día es una imagen rasterizada (pág. 2); diapositivas impresas: 6 |
| `ode25_26_lecture_15_notes.pdf` | `Lec15.pdf` | 35 | parcial | 12.13 MiB | pizarras sin texto: 12 págs. (9, 12–14, 17, 19, 21, 22, 25, 27, 28, 34); fecha y cita como en Lec14 ⟦S-L15P01⟧; diapositivas impresas: 23 |
| `ode25_26_lecture_16_notes.pdf` | `Lec16.pdf` | 17 | parcial | 7.61 MiB | pizarras sin texto: 10 págs. (7–16); la cabecera dice «Cap. 3» con la numeración 4.5.x ⟦S-L16P04⟧; diapositivas impresas: 7 |

Total de la parte 2: **124 páginas de PDF**, 53 pizarras manuscritas, 71 diapositivas impresas (algunas con anotaciones manuscritas). No hay páginas giradas ni invertidas. Fechas en las portadas: L10 — 06.11.2025, L11 — 13.11.2025 (ambos archivos), L12 — 20.11.2025, L13 — 04.12.2025, L14 — 11.12.2025, L15 — 11.12.2025, L16 — 18.12.2025.

La lección 11 se publicó en dos archivos, por lo que los nombres normalizados son `Lec11a.pdf` (parte 1) y `Lec11b.pdf` (parte 2): así el número de archivo coincide con el de la lección, y `Lec12` … `Lec16` no se desplazan. **Los nombres están fijados** y ya no cambiarán.

Transcripciones: `Fuentes/Texto/Lec10-es.md`, `Lec11a-es.md`, `Lec11b-es.md`, `Lec12-es.md` … `Lec16-es.md` (una sección `## Diapositiva N … ^sN` por página del PDF). Las figuras de la parte 2 están en `Источники/Рисунки/` (véase [README](../../Источники/Рисунки/README.md)).

### Archivos de la parte 2 que no son PDF

| Archivo | Tamaño | Cómo se usa |
|---|---:|---|
| `Вопросы к экзамену.docx` | 18.7 KiB | Lista literal de preguntas de examen titulada «Preguntas de examen (NMM-24, 3.er semestre). Ecuaciones diferenciales»: 63 puntos con numeración automática de Word (1–63). Se usa en la etapa 3 con la numeración original; el archivo no se copia al repositorio y la lista se traslada a `Examen/`. |
