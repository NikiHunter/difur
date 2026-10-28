#!/usr/bin/env python3
"""Rebuild the course-map canvases of the vault, one per language.

    python3 scripts/build_canvas.py          # rewrite diffeq/{ru,en,es}/<course map>.canvas
    python3 scripts/build_canvas.py --check  # fail if a canvas is out of date

Each canvas has a group with the slide transcriptions, a group with the exam
pages, and one group per section of the course holding its concept notes and
examples on a grid (no overlaps); arrows follow the ``prereqs`` of the notes.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
VAULT = ROOT / "diffeq"
LECS = ["Lec01", "Lec02", "Lec03", "Lec04", "Lec05", "Lec06", "Lec07", "Lec08", "Lec09",
        "Lec10", "Lec11a", "Lec11b", "Lec12", "Lec13", "Lec14", "Lec15", "Lec16"]

SECTIONS = [  # (chapter index, tag)
    (0, "ode/first-order"), (0, "ode/symmetric-form"), (0, "ode/first-order-methods"), (0, "ode/peano"),
    (1, "ode/normal-systems"), (1, "ode/lipschitz"), (1, "ode/picard"), (1, "ode/uniqueness"), (1, "ode/extension"),
    (2, "ode/linear-n"), (2, "ode/linear-homogeneous"), (2, "ode/constant-coefficients"), (2, "ode/linear-inhomogeneous"),
    (3, "ode/linear-systems"), (3, "ode/liouville"),
]
LANG = {
    "ru": dict(canvas="Карта курса.canvas", folders=("Понятия", "Задачи"), text="Источники/Текст/{lec}.md",
               sources="Источники — постраничные конспекты", exam_group="Экзамен и навигация",
               exam=["00 Старт.md", "Экзамен/План подготовки.md", "Экзамен/Покрытие.md", "Экзамен/Пробелы.md",
                     "Экзамен/Шпаргалка.md", "Экзамен/Чек-лист.md", "ISSUES.md", "Источники/MANIFEST.md"],
               chapters=["Глава 1 — ОДУ 1-го порядка", "Глава 2 — Системы ДУ", "Глава 3 — Линейные ДУ порядка n",
                         "Глава 4 — Линейные системы"],
               sections=["§1 Основные понятия", "§2 Симметричная форма", "§3 Интегрируемые типы", "§4 Теорема Пеано",
                         "§1–2 Нормальные системы", "§3 Условие Липшица", "§4 Теорема Пикара", "§5 Единственность",
                         "§6 Продолжимость", "§1 ЛДУ-n", "§2 ОЛДУ-n", "§3 Метод Эйлера", "§4 ЛНДУ-n",
                         "§1–4 Линейные системы", "§5 Остроградский — Лиувилль"]),
    "en": dict(canvas="Course map.canvas", folders=("Concepts", "Examples"), text="Sources/Text/{lec}-en.md",
               sources="Sources — slide-by-slide transcriptions", exam_group="Exam and navigation",
               exam=["00 Start.md", "Exam/Study plan.md", "Exam/Coverage.md", "Exam/Gaps.md", "Exam/Cheat sheet.md",
                     "Exam/Checklist.md", "Issues register.md", "Sources/Source manifest.md"],
               chapters=["Chapter 1 — First-order ODEs", "Chapter 2 — Systems of ODEs", "Chapter 3 — Linear ODEs of order n",
                         "Chapter 4 — Linear systems"],
               sections=["§1 Basic notions", "§2 Symmetric form", "§3 Integrable types", "§4 Peano's theorem",
                         "§1–2 Normal systems", "§3 Lipschitz condition", "§4 Picard's theorem", "§5 Uniqueness",
                         "§6 Extension of solutions", "§1 LDE-n", "§2 HLDE-n", "§3 Euler's method", "§4 ILDE-n",
                         "§1–4 Linear systems", "§5 Ostrogradsky–Liouville"]),
    "es": dict(canvas="Mapa del curso.canvas", folders=("Conceptos", "Ejemplos"), text="Fuentes/Texto/{lec}-es.md",
               sources="Fuentes — transcripciones diapositiva a diapositiva", exam_group="Examen y navegación",
               exam=["00 Inicio.md", "Examen/Plan de estudio.md", "Examen/Cobertura.md", "Examen/Lagunas.md",
                     "Examen/Hoja de fórmulas.md", "Examen/Lista de control.md", "Registro de incidencias.md",
                     "Fuentes/Manifiesto de fuentes.md"],
               chapters=["Capítulo 1 — EDO de primer orden", "Capítulo 2 — Sistemas de EDO",
                         "Capítulo 3 — EDO lineales de orden n", "Capítulo 4 — Sistemas lineales"],
               sections=["§1 Nociones básicas", "§2 Forma simétrica", "§3 Tipos integrables", "§4 Teorema de Peano",
                         "§1–2 Sistemas normales", "§3 Condición de Lipschitz", "§4 Teorema de Picard", "§5 Unicidad",
                         "§6 Prolongación de soluciones", "§1 EDL-n", "§2 EDLH-n", "§3 Método de Euler", "§4 EDLNH-n",
                         "§1–4 Sistemas lineales", "§5 Ostrogradski–Liouville"]),
}
W, H, GAP, COLS, HEAD = 320, 70, 24, 2, 70
GROUP_W = COLS * W + (COLS + 1) * GAP
TYPE_ORDER = {"definition": 0, "theorem": 1, "lemma": 1, "property": 2, "method": 3, "example": 4}


def front_matter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    return yaml.safe_load(text[4:text.index("\n---\n", 4)])


def target(link: str) -> str:
    return link.strip("[]").split("|")[0].split("#")[0].split("/")[-1]


def build(lang: str) -> str | None:
    cfg, tree = LANG[lang], VAULT / lang
    notes = {}
    for i, folder in enumerate(cfg["folders"]):
        for p in sorted((tree / folder).glob("*.md")):
            notes[p.stem] = (f"{folder}/{p.name}", front_matter(p), i)
    if not notes:
        return None
    nid = {n: "n_" + str(m["id"]) for n, (_, m, _) in notes.items()}
    nodes, edges, pos = [], [], {}
    src_cols = 9
    sw, sh = src_cols * 240 + (src_cols + 1) * GAP, HEAD + 2 * (60 + GAP) + GAP
    nodes.append({"id": "g_sources", "type": "group", "label": cfg["sources"], "x": 0, "y": 0,
                  "width": sw, "height": sh, "color": "0"})
    for i, lec in enumerate(LECS):
        r, c = divmod(i, src_cols)
        nodes.append({"id": lec.lower(), "type": "file", "file": f"{lang}/" + cfg["text"].format(lec=lec),
                      "x": GAP + c * (240 + GAP), "y": HEAD + r * (60 + GAP), "width": 240, "height": 60})
    ex_x, ew = sw + 4 * GAP, 4 * 260 + 5 * GAP
    nodes.append({"id": "g_exam", "type": "group", "label": cfg["exam_group"], "x": ex_x, "y": 0,
                  "width": ew, "height": sh, "color": "6"})
    for i, f in enumerate(cfg["exam"]):
        r, c = divmod(i, 4)
        nodes.append({"id": "x_" + str(i), "type": "file", "file": f"{lang}/{f}",
                      "x": ex_x + GAP + c * (260 + GAP), "y": HEAD + r * (60 + GAP), "width": 260, "height": 60})
    y0, ys = sh + 6 * GAP, {}
    for si, (chap, tag) in enumerate(SECTIONS):
        members = sorted((n for n, (_, m, _) in notes.items() if m["tags"][0] == tag),
                         key=lambda n: (notes[n][2], TYPE_ORDER.get(notes[n][1]["type"], 5), n))
        x, y = chap * (GROUP_W + 6 * GAP), ys.get(chap, y0)
        rows = (len(members) + COLS - 1) // COLS
        gh = HEAD + rows * (H + GAP) + GAP
        nodes.append({"id": "g_" + tag.replace("/", "_"), "type": "group",
                      "label": f"{cfg['chapters'][chap]}: {cfg['sections'][si]}", "x": x, "y": y,
                      "width": GROUP_W, "height": gh, "color": str(chap + 1)})
        for i, n in enumerate(members):
            r, c = divmod(i, COLS)
            nx, ny = x + GAP + c * (W + GAP), y + HEAD + r * (H + GAP)
            nodes.append({"id": nid[n], "type": "file", "file": f"{lang}/{notes[n][0]}",
                          "x": nx, "y": ny, "width": W, "height": H})
            pos[n] = (nx, ny)
        ys[chap] = y + gh + 3 * GAP
    missing = sorted(set(notes) - set(pos))
    if missing:
        raise SystemExit(f"{lang}: notes without a section tag: {missing}")
    for n, (_, m, _) in notes.items():
        for pr in m.get("prereqs") or []:
            a = target(pr)
            if a not in pos:
                continue
            (ax, ay), (bx, by) = pos[a], pos[n]
            if abs(ax - bx) > W:
                fs, ts = ("right", "left") if ax < bx else ("left", "right")
            else:
                fs, ts = ("bottom", "top") if ay < by else ("top", "bottom")
            edges.append({"id": f"e_{nid[a]}__{nid[n]}", "fromNode": nid[a], "fromSide": fs,
                          "toNode": nid[n], "toSide": ts, "toEnd": "arrow"})
    files = [x for x in nodes if x["type"] == "file"]
    for i, a in enumerate(files):
        for b in files[i + 1:]:
            if (a["x"] < b["x"] + b["width"] and b["x"] < a["x"] + a["width"]
                    and a["y"] < b["y"] + b["height"] and b["y"] < a["y"] + a["height"]):
                raise SystemExit(f"{lang}: overlapping nodes {a['id']} {b['id']}")
    return json.dumps({"nodes": nodes, "edges": edges}, ensure_ascii=False, indent=1) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true", help="fail if a canvas is stale")
    args = ap.parse_args()
    stale = 0
    for lang, cfg in LANG.items():
        out = build(lang)
        if out is None:
            continue
        path = VAULT / lang / cfg["canvas"]
        old = path.read_text(encoding="utf-8") if path.exists() else None
        if args.check:
            if old != out:
                print(f"stale: {path.relative_to(ROOT)}")
                stale += 1
        elif old != out:
            path.write_text(out, encoding="utf-8")
            print(f"wrote {path.relative_to(ROOT)}")
    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(main())
