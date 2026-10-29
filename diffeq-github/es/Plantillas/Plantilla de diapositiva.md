---
type: plantilla
---
# Plantilla de sección de diapositiva

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Plantillas/Plantilla de diapositiva.md`](<../../../diffeq/es/Plantillas/Plantilla de diapositiva.md>). Edite la fuente, no este archivo.

Se usa al añadir nuevas páginas de la fuente (etapa 1). Una sección = una página del PDF; las diapositivas **no se fusionan ni se reescriben**.

```markdown
<a id="sN"></a>

## Diapositiva N — Título breve

*PDF: página 1 de `LecNN.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: … . Tipo de página: diapositiva impresa / pizarra manuscrita.*

**Figura (extraída):** ![Имя_рисунка.png](../../../diffeq/Источники/Рисунки/Имя_рисунка.png)

Transcripción exacta del texto y las fórmulas. Tras cada afirmación de contenido, una referencia a la página de la fuente: LNN, p. N.

> [!WARNING]
> **⟦ID⟧ Descripción del punto dudoso; se duplica en [Registro de incidencias](<../Registro de incidencias.md>).**
>

---
```

## Reglas

- `N` es el número de la **página física del PDF**; se usa también en `#page=N` y en `^sN`.
- El título es literal o próximo al de la diapositiva; los títulos inventados se marcan con `⟦A-…⟧`.
- Las fórmulas se cotejan con el renderizado de la página; las distorsiones de la capa de texto se registran en [Registro de incidencias](<../Registro de incidencias.md>).
- Todo lo que no está en la diapositiva se marca como `> [!gap]` o `> [!external]` y se anota en [Lagunas](../Examen/Lagunas.md).
