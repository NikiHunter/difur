#!/usr/bin/env python3
"""Check the practice problems with sympy and write them into the vault in three languages.

    python3 scripts/build_practice.py          # verify every answer, then rewrite the notes
    python3 scripts/build_practice.py --check  # verify every answer and fail if a note is stale

The problems live in ``practice_problems.py``. They were written for this vault
(``added_by: claude``) in the style of the standard problem books; they are not
part of the lectures. Every answer is substituted back into its equation (and
initial conditions); a check that sympy cannot simplify to zero falls back to a
numeric evaluation at sample points.
"""

from __future__ import annotations

import argparse
import random
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from practice_problems import INDEX, PHRASES, TASKS, TOPICS, UI  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
VAULT = ROOT / "diffeq"
LANGS = ("ru", "en", "es")
x, y, t = sp.symbols("x y t", real=True)
C, C1, C2, C3, C4, k = sp.symbols("C C1 C2 C3 C4 k", real=True)
NS = {name: getattr(sp, name) for name in dir(sp) if not name.startswith("_")}
NS.update(x=x, y=y, t=t, C=C, C1=C1, C2=C2, C3=C3, C4=C4, k=k)


def ev(expr: str, **extra):
    return eval(expr, dict(NS, **extra))  # data come from practice_problems.py, not from users


def is_zero(expr, var_ranges: dict, consts=(C, C1, C2, C3, C4, k)) -> bool:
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
        for s in syms:
            lo, hi = var_ranges.get(str(s), (0.3, 0.9) if s in consts else (0.2, 0.7))
            vals[s] = sp.Float(rnd.uniform(lo, hi), 30)
        value = complex(sp.N(expr.subs(vals), 25))
        if abs(value) > 1e-12:
            return False
    return True


def check(problem: dict) -> None:
    """Raise AssertionError if an answer does not hold."""
    pid, rng = problem["id"], problem.get("range", {})
    for kind, *args in problem["check"]:
        if kind == "explicit":                       # ("explicit", residual in Y, solution, [(at, value), ...])
            residual, sol = args[0], ev(args[1])
            Y = sol
            assert is_zero(ev(residual, Y=Y), rng), f"{pid}: {args[1]} does not satisfy {residual}"
            for point, value in (args[2] if len(args) > 2 else []):
                got = ev(point, Y=Y)
                assert is_zero(got - ev(str(value)), rng), f"{pid}: initial condition {point} = {value} fails"
        elif kind == "integral":                     # ("integral", U, f): U_x + U_y f = 0 along y' = f
            U, f = ev(args[0]), ev(args[1])
            assert is_zero(sp.diff(U, x) + sp.diff(U, y) * f, rng), f"{pid}: {args[0]} is not an integral"
        elif kind == "exact":                        # ("exact", m, n, U[, mu]): U_x = mu m, U_y = mu n
            m, n, U = ev(args[0]), ev(args[1]), ev(args[2])
            mu = ev(str(args[3])) if len(args) > 3 else 1
            assert is_zero(sp.diff(U, x) - mu * m, rng) and is_zero(sp.diff(U, y) - mu * n, rng), f"{pid}: not exact"
            if len(args) > 4:
                assert is_zero(U.subs({x: args[4][0], y: args[4][1]}), rng), f"{pid}: point not on the curve"
        elif kind == "value":                        # ("value", expression, expected)
            assert is_zero(ev(args[0]) - ev(args[1]), rng), f"{pid}: {args[0]} != {args[1]}"
        elif kind == "limit":                        # ("limit", expression, var, point, side, expected)
            got = sp.limit(ev(args[0]), ev(args[1]), ev(args[2]), args[3])
            assert got == ev(args[4]), f"{pid}: limit is {got}, expected {args[4]}"
        elif kind == "picard":                       # ("picard", f(x, y), x0, y0, [iterates])
            f, x0, y0 = ev(args[0]), ev(args[1]), ev(args[2])
            phi, s = sp.sympify(y0), sp.Symbol("s")
            for expected in args[3]:
                phi = y0 + sp.integrate(f.subs({x: s, y: phi.subs(x, s)}), (s, x0, x))
                assert sp.expand(phi - ev(expected)) == 0, f"{pid}: Picard iterate {expected} is wrong, got {phi}"
        elif kind == "lipschitz":                    # ("lipschitz", f, (x0, x1), (y0, y1), L)
            f, (xa, xb), (ya, yb), L = ev(args[0]), args[1], args[2], ev(args[3])
            fy = sp.lambdify((x, y), sp.Abs(sp.diff(f, y)), "math")
            grid = [(xa + (xb - xa) * i / 200, ya + (yb - ya) * j / 200) for i in range(201) for j in range(201)]
            best = max(fy(a, b) for a, b in grid)
            assert abs(best - float(L)) < 1e-9, f"{pid}: max |f_y| = {best}, expected {L}"
        elif kind == "wronskian":                    # ("wronskian", [functions], expected)
            fs = [ev(e) for e in args[0]]
            W = sp.Matrix([[sp.diff(fn, x, i) for fn in fs] for i in range(len(fs))]).det()
            assert is_zero(W - ev(args[1]), rng), f"{pid}: W = {sp.simplify(W)}, expected {args[1]}"
        elif kind == "system":                       # ("system", A, f, X[, X0 at t=0])
            A, F, X = sp.Matrix(ev(args[0])), sp.Matrix(ev(args[1])), sp.Matrix(ev(args[2]))
            res = X.diff(t) - A * X - F
            assert all(is_zero(r, rng) for r in res), f"{pid}: the vector is not a solution"
            if len(args) > 3:
                assert all(is_zero(a - ev(str(b)), rng) for a, b in zip(X.subs(t, 0), args[3])), f"{pid}: X(0) fails"
        elif kind == "fundamental":                  # ("fundamental", A, Phi): Phi' = A Phi, det Phi != 0
            A, Phi = sp.Matrix(ev(args[0])), sp.Matrix(ev(args[1]))
            assert all(is_zero(r, rng) for r in Phi.diff(t) - A * Phi), f"{pid}: Phi' != A Phi"
            assert sp.simplify(Phi.det()) != 0, f"{pid}: det Phi = 0"
        elif kind == "liouville":                    # ("liouville", A, expected det of exp(A t))
            A = sp.Matrix(ev(args[0]))
            assert is_zero(sp.simplify((A * t).exp().det()) - ev(args[1]), rng), f"{pid}: Liouville fails"
        elif kind == "reduce":                       # ("reduce", order, ODE in u, last right-hand side)
            u = sp.Function("u")(x)
            p_, q_, f_ = (sp.Function(n)(x) for n in ("p", "q", "f"))
            ys = {f"y{i + 1}": sp.diff(u, x, i) for i in range(args[0])}
            ode = ev(args[1], u=u, p=p_, q=q_, f=f_)
            last = ev(args[2], p=p_, q=q_, f=f_, **ys)
            assert sp.simplify(sp.diff(u, x, args[0]) - last - ode) == 0, f"{pid}: reduction is wrong"
        else:
            raise ValueError(f"{pid}: unknown check {kind}")


def phrase(key: str, lang: str, formula: str) -> str:
    return PHRASES[key][lang].replace("{f}", formula)


def text(value, lang: str) -> str:
    return value[lang] if isinstance(value, dict) else value


def render_topic(topic: dict, lang: str) -> str:
    ui = UI[lang]
    out = ["---", "type: practice", f"id: practice-{topic['n']:02d}",
           f"tags: [practice, added-by-claude, {topic['tag']}]", "added_by: claude", "status: checked-with-sympy",
           "---", f"# {ui['prefix']} {topic['n']:02d} — {topic['title'][lang]}", "",
           "> [!info] " + ui["added_title"]]
    out += ["> " + line for line in ui["added_text"]]
    if topic.get("beyond"):
        out += [">", "> " + ui["beyond"]]
    out += ["", ui["theory"] + " " + ", ".join(f"[[{n}]]" for n in topic["links"][lang]) + ".", ""]
    if topic.get("intro"):
        out += [topic["intro"][lang], ""]
    for i, p in enumerate(topic["problems"], 1):
        task = text(p["task_text"], lang) if "task_text" in p else TASKS[p["task"]][lang]
        task = task.replace("{eq}", p.get("eq", "")).replace("{ic}", p.get("ic", ""))
        out += [f"## {ui['problem']} {topic['n']}.{i}", "", task, "",
                f"**{ui['answer']}** " + text(p["answer"], lang), "", f"> [!tip]- {ui['solution']}"]
        out += [f"> {j}. " + phrase(key, lang, formula) for j, (key, formula) in enumerate(p["steps"], 1)]
        if p.get("note"):
            out += [">", "> " + text(p["note"], lang)]
        out.append("")
    return "\n".join(out).rstrip("\n") + "\n"


def render_index(lang: str) -> str:
    ui, ix = UI[lang], INDEX[lang]
    out = ["---", "type: practice-index", "tags: [practice, added-by-claude]", "added_by: claude", "---",
           f"# {ix['title']}", "", "> [!info] " + ui["added_title"]]
    out += ["> " + line for line in ui["added_text"]]
    out += ["", *ix["intro"], "", f"| № | {ix['col_topic']} | {ix['col_count']} | {ix['col_course']} |", "|---:|---|---:|---|"]
    total = 0
    for topic in TOPICS:
        total += len(topic["problems"])
        name = f"{ui['prefix']} {topic['n']:02d} — {topic['title'][lang]}"
        out.append(f"| {topic['n']} | [[{name}\\|{topic['title'][lang]}]] | {len(topic['problems'])} | "
                   + (ix["beyond"] if topic.get("beyond") else ix["in_course"]) + " |")
    out += ["", ix["total"].format(n=total), "", *ix["outro"], ""]
    return "\n".join(out)


def outputs() -> dict[Path, str]:
    files = {}
    for lang in LANGS:
        folder = VAULT / lang / UI[lang]["folder"]
        for topic in TOPICS:
            files[folder / f"{UI[lang]['prefix']} {topic['n']:02d} — {topic['title'][lang]}.md"] = render_topic(topic, lang)
        files[folder / f"{INDEX[lang]['title']}.md"] = render_index(lang)
    return files


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true", help="verify and fail if a note is stale")
    args = ap.parse_args()
    n = 0
    for topic in TOPICS:
        for p in topic["problems"]:
            check(p)
            n += 1
    files, stale = outputs(), 0
    for path, content in files.items():
        old = path.read_text(encoding="utf-8") if path.exists() else None
        if old != content:
            if args.check:
                print(f"stale: {path.relative_to(ROOT)}")
                stale += 1
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8")
    for lang in LANGS:
        folder = VAULT / lang / UI[lang]["folder"]
        for extra in sorted(set(folder.glob("*.md")) - set(files)):
            print(f"extra: {extra.relative_to(ROOT)}")
            stale += 1
    print(f"{n} problems checked with sympy, {len(files)} notes, {stale} stale")
    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(main())
