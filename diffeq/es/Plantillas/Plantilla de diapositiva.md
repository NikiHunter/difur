---
type: plantilla
target: "Fuentes/Texto"
---
# Plantilla de sección de diapositiva

Se usa al añadir nuevas páginas de la fuente (etapa 1). Una sección = una página del PDF; las diapositivas **no se fusionan ni se reescriben**.

```markdown
## Diapositiva N — Título breve ^sN

![[LecNN.pdf#page=N&height=400]]

*Sección: … . Tipo de página: diapositiva impresa / pizarra manuscrita.*

**Figura (extraída):** ![[Имя_рисунка.png]]

Transcripción exacta del texto y las fórmulas. Tras cada afirmación de contenido, una referencia a la página de la fuente: [[LecNN#^sN|LNN, p. N]].

> [!warning] ⟦ID⟧ Descripción del punto dudoso; se duplica en [[Registro de incidencias]].

---
```

## Reglas

- `N` es el número de la **página física del PDF**; se usa también en `#page=N` y en `^sN`.
- El título es literal o próximo al de la diapositiva; los títulos inventados se marcan con `⟦A-…⟧`.
- Las fórmulas se cotejan con el renderizado de la página; las distorsiones de la capa de texto se registran en [[Registro de incidencias]].
- Todo lo que no está en la diapositiva se marca como `> [!gap]` o `> [!external]` y se anota en [[Lagunas|Lagunas]].
