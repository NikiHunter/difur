#!/usr/bin/env python3
"""Rebuild the trilingual glossary of the vault, one note per language.

    python3 scripts/build_glossary.py          # rewrite diffeq/{ru,en,es}/<glossary>.md
    python3 scripts/build_glossary.py --check  # fail if a glossary is out of date

Concept notes with the same ``id`` in the three trees are the same term, so the
glossary needs no word list of its own: every row links the note in all three
languages. The abbreviations table at the top is fixed text.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
VAULT = ROOT / "diffeq"
ORDER = {"ru": ("ru", "en", "es"), "en": ("en", "ru", "es"), "es": ("es", "en", "ru")}
FOLDER = {"ru": "Понятия", "en": "Concepts", "es": "Conceptos"}
COL = {"ru": "Русский", "en": "English", "es": "Español"}
TYPES = {
    "ru": {"definition": "определение", "theorem": "теорема", "lemma": "лемма", "method": "метод", "property": "свойство"},
    "en": {"definition": "definition", "theorem": "theorem", "lemma": "lemma", "method": "method", "property": "property"},
    "es": {"definition": "definición", "theorem": "teorema", "lemma": "lema", "method": "método", "property": "propiedad"},
}
ABBR = [  # (ru, en, es, meaning ru, meaning en, meaning es)
    ("ОДУ", "ODE", "EDO", "обыкновенное дифференциальное уравнение", "ordinary differential equation",
     "ecuación diferencial ordinaria"),
    ("ДУ", "DE", "ED", "дифференциальное уравнение", "differential equation", "ecuación diferencial"),
    ("ЛДУ-n", "LDE-n", "EDL-n", "линейное ДУ порядка n", "linear DE of order n", "ED lineal de orden n"),
    ("ОЛДУ-n (на слайдах также ОДЛУ-n, ЛОДУ-n)", "HLDE-n", "EDLH-n", "однородное линейное ДУ порядка n",
     "homogeneous linear DE of order n", "ED lineal homogénea de orden n"),
    ("ЛНДУ-n", "ILDE-n", "EDLNH-n", "линейное неоднородное ДУ порядка n", "inhomogeneous linear DE of order n",
     "ED lineal no homogénea de orden n"),
    ("ФСР", "FSS", "SFS", "фундаментальная система решений", "fundamental system of solutions",
     "sistema fundamental de soluciones"),
    ("з. Коши, н.д.", "—", "—", "задача Коши, начальные данные", "Cauchy problem, initial data",
     "problema de Cauchy, datos iniciales"),
    ("(Н) / (Д)", "(N) / (S)", "(N) / (S)", "необходимость / достаточность", "necessity / sufficiency",
     "necesidad / suficiencia"),
    ("Sp", "Sp, tr", "Sp, tr", "след матрицы", "trace of a matrix", "traza de una matriz"),
]
TEXT = {
    "ru": dict(title="Глоссарий", intro="Термины курса на трёх языках. Первая колонка ведёт к заметке на русском, "
               "остальные — к той же заметке на английском и испанском. Таблица собрана скриптом "
               "`scripts/build_glossary.py` по свойству `id` заметок `Понятия/`.", abbr="Сокращения",
               meaning="Значение", terms="Термины", type="Тип", see="См. также [[Обозначения и соглашения]] и [[00 Старт]]."),
    "en": dict(title="Glossary", intro="The terms of the course in three languages. The first column links to the English "
               "note, the other columns to the same note in Russian and Spanish. The table is built by "
               "`scripts/build_glossary.py` from the `id` of the `Concepts/` notes.", abbr="Abbreviations",
               meaning="Meaning", terms="Terms", type="Type", see="See also [[Notation and conventions]] and [[00 Start]]."),
    "es": dict(title="Glosario", intro="Los términos del curso en tres idiomas. La primera columna enlaza con la nota en "
               "español; las demás, con la misma nota en inglés y en ruso. La tabla la genera "
               "`scripts/build_glossary.py` a partir del `id` de las notas de `Conceptos/`.", abbr="Abreviaturas",
               meaning="Significado", terms="Términos", type="Tipo", see="Véase también [[Notación y convenciones]] y [[00 Inicio]]."),
}


def notes(lang: str) -> dict[str, tuple[str, str]]:
    out = {}
    for path in sorted((VAULT / lang / FOLDER[lang]).glob("*.md")):
        text = path.read_text(encoding="utf-8")
        meta = yaml.safe_load(text[4:text.index("\n---\n", 4)])
        out[str(meta["id"])] = (path.stem, meta["type"])
    return out


def build(lang: str, by_lang: dict) -> str:
    t, cols = TEXT[lang], ORDER[lang]
    out = ["---", "type: glossary", "generated: true", "tags: [diffeq, navigation]", "---", f"# {t['title']}", "",
           t["intro"], "", f"## {t['abbr']}", "", "| " + " | ".join(COL[c] for c in cols) + f" | {t['meaning']} |",
           "|---|---|---|---|"]
    idx = {"ru": 0, "en": 1, "es": 2}
    for row in ABBR:
        out.append("| " + " | ".join(row[idx[c]] for c in cols) + f" | {row[3 + idx[lang]]} |")
    out += ["", f"## {t['terms']}", "", "| " + " | ".join(COL[c] for c in cols) + f" | {t['type']} |", "|---|---|---|---|"]
    ids = sorted(by_lang[lang], key=lambda i: by_lang[lang][i][0].casefold())
    for i in ids:
        out.append("| " + " | ".join(f"[[{by_lang[c][i][0]}]]" for c in cols) + f" | {TYPES[lang][by_lang[lang][i][1]]} |")
    out += ["", t["see"], ""]
    return "\n".join(out)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true", help="fail if a glossary is stale")
    args = ap.parse_args()
    by_lang = {lang: notes(lang) for lang in ORDER}
    missing = {lang: set(by_lang["ru"]) ^ set(by_lang[lang]) for lang in ("en", "es")}
    if any(missing.values()):
        raise SystemExit(f"concept ids differ between languages: {missing}")
    stale = 0
    for lang in ORDER:
        path = VAULT / lang / f"{TEXT[lang]['title']}.md"
        new = build(lang, by_lang)
        old = path.read_text(encoding="utf-8") if path.exists() else None
        if old != new:
            if args.check:
                print(f"stale: {path.relative_to(ROOT)}")
                stale += 1
            else:
                path.write_text(new, encoding="utf-8")
                print(f"wrote {path.relative_to(ROOT)}")
    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(main())
