---
type: template
target: "Sources/Text"
---
# Slide section template

Used when adding new source pages (stage 1). One section = one PDF page; slides are **not merged or rewritten**.

```markdown
## Slide N — Short title ^sN

![[LecNN.pdf#page=N&height=400]]

*Section: … . Page type: Typeset slide / Handwritten board.*

**Figure (extracted):** ![[Имя_рисунка.png]]

An exact transcription of the text and formulas. After each substantive statement, a reference to the source page: [[LecNN#^sN|LNN, p. N]].

> [!warning] ⟦ID⟧ A description of the doubtful place; duplicated in [[Issues register]].

---
```

## Rules

- `N` is the number of the **physical PDF page**; it is also used in `#page=N` and in `^sN`.
- The title is verbatim or close to the slide title; invented titles are marked `⟦A-…⟧`.
- Formulas are checked against the page rendering; distortions of the text layer are recorded in [[Issues register]].
- Everything that is not on the slide is formatted as `> [!gap]` or `> [!external]` and entered in [[Gaps|Gaps]].
