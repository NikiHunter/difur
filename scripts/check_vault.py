#!/usr/bin/env python3
"""Check the Obsidian vault ``diffeq/`` (Russian, English and Spanish trees).

    python3 scripts/check_vault.py                 # all checks except KaTeX
    python3 scripts/check_vault.py --katex DIR     # also render every formula with KaTeX
                                                   # (DIR: a folder with node_modules/katex)

Checks:

* YAML front matter parses;
* every ``[[wikilink]]`` resolves to a note, heading or block id, and links to
  lecture PDFs stay within the page count (taken from the local PDF or, if the
  PDFs are absent, from the MANIFEST table);
* note basenames are unique in the vault, so Obsidian never has to guess;
* every issue marker ``⟦ID⟧`` used in a language tree has a row in that
  tree's issue register and vice versa;
* ``$``/``$$`` and ``\\begin``/``\\end`` are balanced;
* every paragraph of a concept note, example or exam answer cites a slide
  (``[[LecNN.pdf#page=N|…]]``) or embeds a block;
* the English and Spanish trees mirror the Russian one: same note ids, types,
  block ids and slide references;
* every file referenced by a canvas exists.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
VAULT = ROOT / "diffeq"

LANGS = {
    "ru": {"concepts": "Понятия", "examples": "Задачи", "questions": "Вопросы", "practice": "Практикум",
           "templates": "Шаблоны", "issues": "ISSUES.md", "links": "Связи", "scheme": "Схема ответа",
           "cards": "Карточки"},
    "en": {"concepts": "Concepts", "examples": "Examples", "questions": "Questions", "practice": "Practice",
           "templates": "Templates", "issues": "Issues register.md", "links": "Links", "scheme": "Answer outline",
           "cards": "Flashcards"},
    "es": {"concepts": "Conceptos", "examples": "Ejemplos", "questions": "Preguntas", "practice": "Práctica",
           "templates": "Plantillas", "issues": "Registro de incidencias.md", "links": "Relaciones",
           "scheme": "Esquema de la respuesta", "cards": "Tarjetas"},
}
MANIFEST = VAULT / "ru" / "Источники" / "MANIFEST.md"
PDF_DIR = VAULT / "Источники" / "PDF"

LINK = re.compile(r"!?\[\[(.+?)\]\]")
REF = re.compile(r"\[\[Lec\w+\.pdf#page=\d+|!\[\[[^\]]+#\^")
PAGE_REF = re.compile(r"\[\[(Lec\w+)\.pdf#page=(\d+)")
MARKER = re.compile(r"⟦([^⟧]+)⟧")
ROW = re.compile(r"^\| `⟦([^⟧]+)⟧`", re.M)
NAV = re.compile(r"^(См\.|See|Véase|Пример(ы)?( со слайдов)?:|Examples?( from the slides)?:|Ejemplos?( de las diapositivas)?:"
                 r"|!\[\[[^\]]+\.png\]\]$|\^[\w-]+$)")


class Report:
    def __init__(self) -> None:
        self.errors: dict[str, list[str]] = defaultdict(list)

    def add(self, kind: str, msg: str) -> None:
        self.errors[kind].append(msg)

    def print(self, stats: str) -> int:
        print(stats)
        for kind, items in self.errors.items():
            print(f"## {kind}: {len(items)}")
            for item in items[:40]:
                print("   ", item)
        if not self.errors:
            print("ALL CHECKS PASSED")
        return 1 if self.errors else 0


def strip_code(text: str) -> str:
    text = re.sub(r"```.*?```", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    text = re.sub(r"`[^`\n]*`", "``", text)
    return re.sub(r"%%.*?%%", "", text, flags=re.S)


def front_matter(text: str) -> tuple[dict | None, str]:
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 4)
    return yaml.safe_load(text[4:end]) or {}, text[end + 4:]


class Vault:
    def __init__(self, root: Path) -> None:
        self.root = root
        self.files = sorted(p.relative_to(root).as_posix() for p in root.rglob("*")
                            if p.is_file() and ".obsidian" not in p.parts)
        self.by_name: dict[str, list[str]] = defaultdict(list)
        for f in self.files:
            name = f.rsplit("/", 1)[-1]
            self.by_name[name[:-3] if name.endswith(".md") else name].append(f)
        self._text: dict[str, str] = {}
        self.pdf_pages = self._pdf_pages()

    def text(self, f: str) -> str:
        if f not in self._text:
            self._text[f] = (self.root / f).read_text(encoding="utf-8")
        return self._text[f]

    def md(self, prefix: str = "") -> list[str]:
        return [f for f in self.files if f.endswith(".md") and f.startswith(prefix)]

    def _pdf_pages(self) -> dict[str, int]:
        pages = {}
        if MANIFEST.exists():
            for m in re.finditer(r"\| `[^`]+` \| `(Lec\w+\.pdf)` \| (\d+) \|", MANIFEST.read_text(encoding="utf-8")):
                pages[m.group(1)] = int(m.group(2))
        try:
            import fitz  # optional
            for pdf in PDF_DIR.glob("*.pdf"):
                pages[pdf.name] = fitz.open(pdf).page_count
        except ImportError:
            pass
        return pages

    def resolve(self, target: str, source: str) -> str | None:
        if target == "":
            return source
        for cand in (target, target + ".md"):
            if cand in self.files:
                return cand
            hits = [f for f in self.files if f.endswith("/" + cand)]
            if len(hits) == 1:
                return hits[0]
        name = target.rsplit("/", 1)[-1]
        hits = self.by_name.get(name, [])
        if "/" not in target and len(hits) == 1:
            return hits[0]
        return None

    def headings(self, f: str) -> set[str]:
        return {re.sub(r"\s+\^[\w-]+$", "", line.lstrip("#").strip())
                for line in strip_code(self.text(f)).split("\n") if re.match(r"#{1,6} ", line)}

    def blocks(self, f: str) -> set[str]:
        return set(re.findall(r"\s\^([\w-]+)\s*$", self.text(f), flags=re.M))


def check_links(v: Vault, r: Report) -> int:
    n = 0
    for name, paths in v.by_name.items():
        md = [p for p in paths if p.endswith(".md")]
        if len(md) > 1:
            r.add("duplicate-basename", f"{name}: {md}")
    for f in v.md():
        meta_text = v.text(f)
        try:
            front_matter(meta_text)
        except yaml.YAMLError as exc:
            r.add("yaml", f"{f}: {exc}")
        for m in LINK.finditer(strip_code(meta_text)):
            n += 1
            raw = m.group(1).replace("\\|", "|")
            target = raw.split("|", 1)[0]
            path, _, sub = target.partition("#")
            if path.endswith(".pdf"):
                pages = v.pdf_pages.get(path.rsplit("/", 1)[-1])
                pm = re.match(r"page=(\d+)", sub)
                if pages is None:
                    r.add("broken-file", f"{f}: [[{m.group(1)}]]")
                elif sub and (not pm or not 1 <= int(pm.group(1)) <= pages):
                    r.add("pdf-page", f"{f}: [[{m.group(1)}]] (pages={pages})")
                continue
            res = v.resolve(path, f)
            if res is None:
                r.add("broken-file", f"{f}: [[{m.group(1)}]]")
            elif sub.startswith("^"):
                if sub[1:] not in v.blocks(res):
                    r.add("broken-block", f"{f}: [[{m.group(1)}]]")
            elif sub and res.endswith(".md") and sub.split("#")[-1].strip() not in v.headings(res):
                r.add("broken-heading", f"{f}: [[{m.group(1)}]]")
    for f in v.files:
        if f.endswith(".canvas"):
            for node in json.loads(v.text(f))["nodes"]:
                if node.get("type") == "file" and node["file"] not in v.files:
                    r.add("canvas-file", f"{f}: {node['file']}")
    return n


def check_markers(v: Vault, r: Report) -> tuple[int, int]:
    used_total = rows_total = 0
    for lang, cfg in LANGS.items():
        reg = f"{lang}/{cfg['issues']}"
        if reg not in v.files:
            continue
        rows = set(ROW.findall(v.text(reg)))
        used: dict[str, set[str]] = defaultdict(set)
        for f in v.md(lang + "/"):
            if f == reg or f.startswith(f"{lang}/{cfg['templates']}/"):
                continue
            for mk in MARKER.findall(v.text(f)):
                if mk != "ID" and "…" not in mk:
                    used[mk].add(f)
        for mk in sorted(set(used) - rows):
            r.add("marker-no-row", f"{lang}: {mk} in {sorted(used[mk])[:3]}")
        for mk in sorted(rows - set(used)):
            r.add("row-no-marker", f"{lang}: {mk}")
        used_total += len(used)
        rows_total += len(rows)
    return used_total, rows_total


def formulas(v: Vault, r: Report) -> list[tuple[str, str, bool]]:
    out = []
    for f in v.md():
        body = re.sub(r"^(?:> ?)+", "", strip_code(v.text(f)), flags=re.M)
        if body.count("$$") % 2:
            r.add("math-$$", f)
        b, e = len(re.findall(r"\\begin\{", body)), len(re.findall(r"\\end\{", body))
        if b != e:
            r.add("math-begin-end", f"{f}: {b} begin / {e} end")
        out += [(f, d, True) for d in re.findall(r"\$\$(.+?)\$\$", body, flags=re.S)]
        for line in re.sub(r"\$\$.+?\$\$", "", body, flags=re.S).split("\n"):
            if line.replace("\\$", "").count("$") % 2:
                r.add("math-$", f"{f}: {line[:80]}")
            out += [(f, i, False) for i in re.findall(r"(?<!\\)\$(.+?)(?<!\\)\$", line)]
    return out


def katex(items, node_dir: Path, r: Report) -> None:
    js = node_dir / "check_katex.js"
    js.write_text(
        "const k=require('katex');let d='';process.stdin.on('data',c=>d+=c).on('end',()=>{const out=[];"
        "for(const [f,t,disp] of JSON.parse(d)){try{k.renderToString(t,{displayMode:disp,throwOnError:true,"
        "strict:'ignore'})}catch(e){out.push(f+': '+e.message.slice(0,140))}}console.log(JSON.stringify(out))});")
    res = subprocess.run(["node", str(js)], input=json.dumps(items), capture_output=True, text=True, cwd=node_dir)
    for line in json.loads(res.stdout or "[]"):
        r.add("katex", line)


def paragraphs_without_refs(text: str, stop: list[str]) -> list[str]:
    _, body = front_matter(text)
    for heading in stop:
        body = body.split(f"\n## {heading}")[0]
    bad = []
    for p in re.split(r"\n\s*\n", body):
        s = p.strip()
        if not s or s.startswith("#") or NAV.match(s):
            continue
        if s.startswith(("> [!external]", "> [!gap]", "%%")):
            continue
        if not REF.search(s):
            bad.append(s[:70])
    return bad


def check_references(v: Vault, r: Report) -> None:
    for lang, cfg in LANGS.items():
        for kind in ("concepts", "examples"):
            for f in v.md(f"{lang}/{cfg[kind]}/"):
                for s in paragraphs_without_refs(v.text(f), [cfg["links"], cfg["cards"]]):
                    r.add("concept-no-ref", f"{f}: {s!r}")
        for f in v.md(f"{lang}/{cfg['questions']}/"):
            for s in paragraphs_without_refs(v.text(f), [cfg["scheme"]]):
                r.add("answer-no-ref", f"{f}: {s!r}")


def note_index(v: Vault, lang: str) -> dict[str, tuple[str, dict]]:
    cfg, out = LANGS[lang], {}
    for kind in ("concepts", "examples", "questions"):
        for f in v.md(f"{lang}/{cfg[kind]}/"):
            meta, _ = front_matter(v.text(f))
            if meta and meta.get("id"):
                out[str(meta["id"])] = (f, meta)
    return out


def check_parity(v: Vault, r: Report) -> int:
    ru = note_index(v, "ru")
    for lang in ("en", "es"):
        if not v.md(lang + "/"):
            continue
        other = note_index(v, lang)
        for nid in sorted(set(ru) - set(other)):
            r.add("translation-missing", f"{lang}: {nid} ({ru[nid][0]})")
        for nid in sorted(set(other) - set(ru)):
            r.add("translation-extra", f"{lang}: {nid} ({other[nid][0]})")
        for nid in sorted(set(ru) & set(other)):
            (fr, mr), (fo, mo) = ru[nid], other[nid]
            if mr.get("type") != mo.get("type"):
                r.add("translation-type", f"{fo}: {mo.get('type')} != {mr.get('type')}")
            if v.blocks(fr) != v.blocks(fo):
                r.add("translation-blocks", f"{fo}: {sorted(v.blocks(fr) ^ v.blocks(fo))}")
            pr, po = set(PAGE_REF.findall(v.text(fr))), set(PAGE_REF.findall(v.text(fo)))
            if pr != po:
                r.add("translation-refs", f"{fo}: {sorted(pr ^ po)[:6]}")
    return len(ru)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--katex", type=Path, help="folder with node_modules/katex; renders every formula")
    args = ap.parse_args()
    v, r = Vault(VAULT), Report()
    nlinks = check_links(v, r)
    used, rows = check_markers(v, r)
    items = formulas(v, r)
    if args.katex:
        katex(items, args.katex, r)
    check_references(v, r)
    notes = check_parity(v, r)
    return r.print(f"files={len(v.files)} md={len(v.md())} links={nlinks} formulas={len(items)} "
                   f"markers={used} issue-rows={rows} ru-notes={notes}")


if __name__ == "__main__":
    sys.exit(main())
