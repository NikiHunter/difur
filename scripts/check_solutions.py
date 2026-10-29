#!/usr/bin/env python3
"""Check the solutions of the individual assignments, of test 1 and of the Filippov problems with sympy,
in three languages.

    python3 scripts/check_solutions.py

The answers are written in the notes ``diffeq/{ru,en,es}/…``; the checks behind them are in
``solutions_checks.py`` (assignments, test 1) and ``filippov_checks.py`` (Filippov's problem book), one
entry per numbered section of a note (``## Вариант N`` / ``## Variant N`` / ``## Variante N``,
``## Задание N`` / ``## Task N`` / ``## Ejercicio N``, ``### Пример N.M`` / ``### Example N.M`` /
``### Ejemplo N.M``, ``## Задача N`` / ``## Problem N`` / ``## Problema N``). The script fails if

* a check does not hold (a check that sympy cannot simplify to zero falls back to a numeric
  evaluation at sample points);
* a section has no check, or a check has no section, in any language;
* a translation changes a formula: every section (and the text before the first section) must
  contain the same formulas in all three languages.
"""

from __future__ import annotations

import random
import re
import sys
from collections import Counter
from pathlib import Path

import sympy as sp
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from filippov_checks import CHECKS as FILIPPOV_CHECKS  # noqa: E402
from solutions_checks import CHECKS as ASSIGNMENT_CHECKS  # noqa: E402

CHECKS = {**ASSIGNMENT_CHECKS, **FILIPPOV_CHECKS}

ROOT = Path(__file__).resolve().parents[1]
VAULT = ROOT / "diffeq"
FOLDERS = {"ru": ["ИДЗ", "Контрольные", "Филиппов"], "en": ["Assignments", "Tests", "Filippov"],
           "es": ["Tareas", "Pruebas", "Filippov"]}
SECTION = re.compile(r"^#{2,3} (?:Вариант|Задание|Пример|Задача|Variant|Task|Example|Problem"
                     r"|Variante|Ejercicio|Ejemplo|Problema) ([\d.]+)[ \t]*$", re.M)
MATH = re.compile(r"\$\$.+?\$\$|(?<![\\$])\$(?!\$)[^$\n]+?(?<!\\)\$", re.S)
CODE = re.compile(r"`[^`\n]*`")

x, y, t, p, s = sp.symbols("x y t p s", real=True)
C, C1, C2, C3, C4, C5, C6, a, k = sp.symbols("C C1 C2 C3 C4 C5 C6 a k", real=True)
CONSTS = (C, C1, C2, C3, C4, C5, C6, a, k)
NS = {name: getattr(sp, name) for name in dir(sp) if not name.startswith("_")}
NS.update(x=x, y=y, t=t, p=p, s=s, C=C, C1=C1, C2=C2, C3=C3, C4=C4, C5=C5, C6=C6, a=a, k=k)


def ev(expr, **extra):
    return sp.sympify(eval(str(expr), dict(NS, **extra)))  # data come from solutions_checks.py, not from users


def zero(expr, rng) -> bool:
    """Symbolic simplification first, then a numeric check at random points."""
    expr = sp.sympify(expr)
    try:
        if sp.simplify(expr) == 0 or sp.simplify(sp.expand_log(sp.powsimp(expr, force=True), force=True)) == 0:
            return True
    except Exception:  # noqa: BLE001 - sympy may fail on exotic expressions; fall back to numbers
        pass
    rnd = random.Random(1)
    syms = sorted(expr.free_symbols, key=str)
    for _ in range(6):
        vals = {}
        for sym in syms:
            lo, hi = rng.get(str(sym), (0.3, 0.9) if sym in CONSTS else (0.2, 0.7))
            vals[sym] = sp.Float(rnd.uniform(lo, hi), 30)
        try:
            value = complex(sp.N(expr.subs(vals), 25))
        except TypeError:                               # e.g. an undefined function f(x) left over
            return False
        if abs(value) > 1e-12:
            return False
    return True


def check(where: str, kind: str, *args) -> None:
    """Raise AssertionError if the check does not hold."""
    args, rng = (args[:-1], args[-1]) if args and isinstance(args[-1], dict) and all(
        isinstance(v, tuple) for v in args[-1].values()) and args[-1] else (args, {})
    if kind == "ode":                                   # residual, y(x)[, (x0, y0), ...]
        Y = ev(args[1])
        ders = {f"y{i}": sp.diff(Y, x, i) for i in range(1, 7)}
        assert zero(ev(args[0], y=Y, **ders), rng), f"{where}: y = {args[1]} does not satisfy {args[0]}"
        for x0, value in args[2:]:
            assert zero(Y.subs(x, ev(x0)) - ev(value), rng), f"{where}: y({x0}) != {value}"
    elif kind == "curve":                               # residual, X(s), Y(s), s
        par = NS[args[3]]
        X, Y = ev(args[1]), ev(args[2])
        res = ev(args[0], x=X, y=Y, y1=sp.diff(Y, par) / sp.diff(X, par))
        assert zero(res, rng), f"{where}: the curve ({args[1]}, {args[2]}) is not a solution"
    elif kind == "inv":                                 # residual, X(y)
        X = ev(args[1])
        X1, X2 = sp.diff(X, y), sp.diff(X, y, 2)
        res = ev(args[0], x=X, y1=1 / X1, y2=-X2 / X1**3)
        assert zero(res, rng), f"{where}: x = {args[1]} is not a solution"
    elif kind in ("int", "notint"):                     # M, N, U
        M, N, U = (ev(e) for e in args[:3])
        holds = zero(M * sp.diff(U, y) - N * sp.diff(U, x), rng)
        assert holds == (kind == "int"), f"{where}: {args[2]} = C {'is not' if kind == 'int' else 'is'} an integral"
    elif kind == "exact":                               # M, N, U[, mu]
        M, N, U = (ev(e) for e in args[:3])
        mu = ev(args[3]) if len(args) > 3 else 1
        assert zero(sp.diff(U, x) - mu * M, rng), f"{where}: U_x != mu*M for U = {args[2]}"
        assert zero(sp.diff(U, y) - mu * N, rng), f"{where}: U_y != mu*N for U = {args[2]}"
    elif kind == "iso":                                 # residual, Y(x, k) or residual, X(s), Y(s)
        X, Y = (x, ev(args[1])) if len(args) == 2 else (ev(args[1]), ev(args[2]))
        assert zero(ev(args[0], x=X, y=Y, y1=k), rng), f"{where}: {args[1:]} is not the isocline y' = k"
    elif kind == "d2":                                  # residual F(x, y, y1), y''(x, y[, y1])[, curve y(x)]
        q = sp.Symbol("q")                              # y'' = -(F_x + F_y y') / F_y' along the solutions
        F, G = ev(args[0], y1=q), ev(args[1], y1=q)
        D = -(sp.diff(F, x) + sp.diff(F, y) * q) / sp.diff(F, q) - G
        roots = sp.solve(F, q)
        if len(roots) == 1:
            D, G = D.subs(q, roots[0]), G.subs(q, roots[0])
        assert zero(D, rng), f"{where}: y'' != {args[1]} for {args[0]} = 0"
        for curve in args[2:]:
            assert zero(G.subs(y, ev(curve)), rng), f"{where}: y'' = {args[1]} does not vanish on y = {curve}"
    elif kind == "zero":                                # expression that vanishes identically
        assert zero(ev(args[0]), rng), f"{where}: {args[0]} != 0"
    elif kind == "lim":                                 # expression, point, limit[, "+" or "-"]
        got = sp.limit(ev(args[0]), x, ev(args[1]), *args[3:])
        assert sp.simplify(got - ev(args[2])) == 0, f"{where}: lim {args[0]} = {got}, not {args[2]}"
    elif kind == "sys":                                 # residuals, {name: solution}[, {name: value at t=0}]
        names = {}
        for name, e in args[1].items():
            X = ev(e)
            names[name] = X
            names.update({f"{name}{i}": sp.diff(X, t, i) for i in range(1, 4)})
        for res in args[0]:
            assert zero(ev(res, **names), rng), f"{where}: {res} != 0"
        for name, value in (args[2] if len(args) > 2 else {}).items():
            assert zero(names[name].subs(t, 0) - ev(value), rng), f"{where}: {name}(0) != {value}"
    else:
        raise ValueError(f"{where}: unknown check {kind}")


def formulas_by_section(text: str) -> dict[str, Counter]:
    """The formulas of each numbered section; the key ``""`` is the text before the first one."""
    codes = [m.span() for m in CODE.finditer(text)]
    cuts = [(0, "")] + [(m.start(), m.group(1)) for m in SECTION.finditer(text)] + [(len(text), None)]
    out = {}
    for (start, name), (end, _) in zip(cuts, cuts[1:]):
        out[name] = Counter(m.group(0) for m in MATH.finditer(text, start, end)
                            if not any(a <= m.start() < b for a, b in codes))
    return out


def read_notes() -> tuple[dict[str, dict[str, tuple[str, dict]]], list[str]]:
    notes: dict[str, dict[str, tuple[str, dict]]] = {}
    problems = []
    for lang, folders in FOLDERS.items():
        for folder in folders:
            for f in sorted((VAULT / lang / folder).glob("*.md")):
                text = f.read_text(encoding="utf-8")
                meta = yaml.safe_load(text.split("\n---", 1)[0][4:]) if text.startswith("---\n") else {}
                nid = (meta or {}).get("id")
                if nid in notes.get(lang, {}):
                    problems.append(f"{f.relative_to(ROOT)}: duplicate id {nid!r}")
                notes.setdefault(lang, {})[nid] = (str(f.relative_to(ROOT)), formulas_by_section(text))
    return notes, problems


def main() -> int:
    notes, problems = read_notes()
    ids = set().union(*(set(by_id) for by_id in notes.values()))
    for nid in sorted(ids, key=str):
        langs = {lang: notes[lang][nid] for lang in FOLDERS if nid in notes.get(lang, {})}
        for lang in sorted(set(FOLDERS) - set(langs)):
            problems.append(f"{nid}: no {lang} note")
        ru_path, ru_sections = langs.get("ru", ("", {}))
        for lang, (path, sections) in langs.items():
            numbered = set(sections) - {""}
            if nid in CHECKS:
                for sec in sorted(numbered - set(CHECKS[nid])):
                    problems.append(f"{path}: section {sec} has no check")
                for sec in sorted(set(CHECKS[nid]) - numbered):
                    problems.append(f"{path}: check {sec} has no section")
            elif numbered:
                problems.append(f"{path}: numbered sections but no checks for id {nid!r}")
            if lang != "ru" and ru_sections:
                for sec in sorted(set(sections) | set(ru_sections)):
                    if sections.get(sec, Counter()) != ru_sections.get(sec, Counter()):
                        diff = (sections.get(sec, Counter()) - ru_sections.get(sec, Counter())) + \
                               (ru_sections.get(sec, Counter()) - sections.get(sec, Counter()))
                        problems.append(f"{path}: formulas of section {sec or 'intro'!r} differ from {ru_path}: "
                                        f"{list(diff)[:3]}")
    for nid in sorted(set(CHECKS) - ids):
        problems.append(f"{nid}: checks but no note")
    n = 0
    for nid, entries in CHECKS.items():
        for sec, checks in entries.items():
            for kind, *args in checks:
                try:
                    check(f"{nid} §{sec}", kind, *args)
                except AssertionError as exc:
                    problems.append(str(exc))
                n += 1
    for line in problems:
        print("FAIL:", line)
    print(f"{n} checks in {sum(len(e) for e in CHECKS.values())} sections, "
          f"{sum(len(v) for v in notes.values())} notes in {len(notes)} languages, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
