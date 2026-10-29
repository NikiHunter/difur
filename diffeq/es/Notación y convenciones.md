---
type: notation
tags: [diffeq, navigation]
---
# Notación y convenciones

## Dos vistas

| | Obsidian (`diffeq/`) | GitHub (`diffeq-github/`) |
|---|---|---|
| Cómo abrir | Obsidian → **Open folder as vault** → `diffeq` | navegar por el repositorio en GitHub |
| Enlaces | `[[wikienlaces]]` a notas, títulos y bloques `^id`; incrustaciones `![[…]]` | enlaces relativos y anclas; los bloques incrustados se despliegan en su sitio |
| Fórmulas | `$…$` y `$$…$$` | `` $`…`$ `` y bloques ```` ```math ```` |
| Definiciones y teoremas | callouts `[!definition]`, `[!theorem]`, … | citas con una etiqueta en negrita |
| Demostraciones y soluciones | callouts plegados `[!proof]-`, `[!tip]-` | bloques `<details>` |
| Páginas del PDF | `![[Lec01.pdf#page=N]]` (hacen falta los PDF locales) | un enlace a la sección de la transcripción `#sN` |

La fuente es `diffeq/`; `python3 scripts/build_views.py` regenera la vista de GitHub. Hay que editar la fuente.

## Referencias a las diapositivas

- `[[Lec05.pdf#page=8|L5, diap. 8]]` es la página 8 de `Lec05.pdf`. El número de diapositiva es el de la **página física del PDF**, no el contador del pie.
- `[[Lec05-es#^s8]]` es la misma diapositiva en la transcripción `Fuentes/Texto/Lec05-es.md` (en ruso `Lec05`, en inglés `Lec05-en`).
- La lección 11 se publicó en dos archivos: `Lec11a` (parte 1) y `Lec11b` (parte 2).

## Marcadores de incidencias `⟦ID⟧`

Un marcador contiene el tipo, la lección y la página del PDF: por ejemplo, `⟦T-L05P17⟧` es el tipo `T`, lección 5, página 17 (la página `00` significa todo el archivo). Cada marcador se describe en el [[Registro de incidencias]]; las ediciones rusa e inglesa tienen sus propios registros con los mismos marcadores.

| Tipo | Significado |
|---|---|
| `A` | ambigüedad de una palabra o un símbolo manuscrito |
| `F` | fórmula distorsionada por la capa de texto y restaurada a partir de la imagen |
| `U` | la página está invertida o reflejada en el PDF |
| `S` | discrepancia de notación o de numeración, o errata de la fuente |
| `G` | la página no tiene texto |
| `T` | errata probable (un índice, un límite, un signo) |
| `M` | incoherencia matemática o paso omitido |

Una corrección aceptada se muestra en la nota junto al marcador, y la versión de la diapositiva se cita en un callout `[!warning]`. Las transcripciones se dejan como en las diapositivas.

## Callouts y estados

| Callout | Significado |
|---|---|
| `[!definition]`, `[!theorem]`, `[!lemma]` | enunciados de las diapositivas |
| `[!proof]-` | una demostración de las pizarras (plegada) |
| `[!gap]` | lo que no está en las diapositivas |
| `[!external]` | un complemento fuera del material de las clases (`needs-check`) |
| `[!warning]` | una errata de la diapositiva y la corrección aceptada |

La propiedad `status`: `verified` significa cotejado con las imágenes de las páginas; `needs-check`, que la nota tiene marcadores abiertos.

## Traducción

Esta edición es una traducción de la bóveda rusa. Las fórmulas, los identificadores de bloque y las referencias a las diapositivas no cambian, así que cada nota remite a las mismas páginas del PDF. Cada respuesta de examen conserva el enunciado ruso de la pregunta en la propiedad `original`; el examen es en ruso. Las abreviaturas rusas se traducen así: ОДУ → EDO, ЛДУ-n → EDL-n, ОЛДУ-n (en las diapositivas también ОДЛУ-n, ЛОДУ-n) → EDLH-n, ЛНДУ-n → EDLNH-n, ФСР → SFS, (Н)/(Д) → (N)/(S). Todos los términos están en el [[Glosario]].

## Añadidos de Claude

Las notas con la etiqueta `#added-by-claude` y la propiedad `added_by: claude` no proceden de las clases: los [[Práctica — índice|problemas de práctica]] (114 problemas con respuestas comprobadas con sympy). Las ediciones inglesa y española son traducciones de la bóveda rusa.

## Idiomas

| Русский | English | Español |
|---|---|---|
| [[00 Старт]] | [[00 Start]] | [[00 Inicio]] |
| [[Глоссарий]] | [[Glossary]] | [[Glosario]] |
| [[Практикум — оглавление]] | [[Practice — contents]] | [[Práctica — índice]] |
