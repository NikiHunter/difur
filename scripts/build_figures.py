#!/usr/bin/env python3
"""Draw direction fields with isoclines and integral curves (matplotlib).

    python3 scripts/build_figures.py          # write every figure
    python3 scripts/build_figures.py NAME...  # only the figures whose file names start with NAME

The figures go to ``diffeq/Источники/Рисунки/`` (the vault's attachment folder) and are
embedded in the notes on test 1 in all three languages. Each one shows

* the direction field of y′ = f(x, y) — short grey line elements;
* isoclines f(x, y) = k, coloured by the sign of k (blue k < 0, grey k = 0, red k > 0,
  darker for larger |k|) and labelled with k;
* integral curves in black: explicit solutions y = φ(x) (drawn only where they satisfy the
  equation numerically, so a wrong branch never appears), level curves U(x, y) = C of an
  integral, or curves integrated numerically from seed points; a dashed black line on top
  of an isocline marks an isocline that is itself an integral curve.

Labels are formulas only, so the same picture serves the Russian, English and Spanish notes.
"""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "diffeq" / "Источники" / "Рисунки"

SURFACE, INK, INK2, MUTED, AXIS = "#fcfcfb", "#0b0b0b", "#52514e", "#898781", "#c3c2b7"
FIELD = "#a9a8a0"
NEG = ["#86b6ef", "#3987e5", "#1c5cab", "#0d366b"]    # blue arm, |k| growing
POS = ["#f0a09f", "#e34948", "#b83332", "#7d1f1f"]    # red arm, |k| growing
ZERO = MUTED                                           # neutral midpoint

NP = {name: getattr(np, name) for name in ("sqrt", "exp", "log", "sin", "cos", "tan", "arctan", "cbrt", "abs", "pi")}
NP.update(ln=np.log, tg=np.tan)

FIGS = [
    dict(name="isoclines-kr1-demo-1.png", f="sqrt(y**2 + 9)/x", title=r"$x\,y'=\sqrt{y^2+9}$",
         win=(-4, 4, -5, 5), ks=[-4, -2, -1, 1, 2, 4],
         curves=[f"{c}*x/2 - 9/(2*{c}*x)" for c in (0.3, 1, 3, -0.3, -1, -3)], vcurves=[0]),
    dict(name="isoclines-kr1-demo-2.png", f="y/x - exp(y/x)", title=r"$x\,y'=y-x\,e^{y/x}$",
         win=(-4, 4, -4, 4), ks=[-6, -3, -1.5], hlines=[(0, -1)],
         implicit=("exp(-y/x) - log(abs(x))", [-1, -0.5, 0, 0.5, 1, 2])),
    dict(name="isoclines-kr1-demo-3.png", f="y*tan(x) + y**4*cos(x)", title=r"$y'-y\,\mathrm{tg}\,x=y^4\cos x$",
         win=(-1.4, 1.4, -2, 2), ks=[-2, -1, 0, 1, 2],
         curves=[f"1/(cos(x)*cbrt({c} - 3*tan(x)))" for c in (-6, -3, -1, 1, 3, 6)], iso_integral=["0*x"]),
    dict(name="isoclines-kr1-demo-4.png", f="(1 + y**2*sin(2*x))/(2*y*cos(x)**2)",
         title=r"$(1+y^2\sin 2x)\,dx-2y\cos^2x\,dy=0$", win=(-1.3, 1.3, -3, 3), ks=[-2, -1, 0, 1, 2],
         implicit=("x - y**2*cos(x)**2", [-1.5, -1, -0.5, 0, 0.5, 1])),
    dict(name="isoclines-kr1-v3-1.png", f="1/(x + 2*y)", title=r"$(x+2y)\,y'=1,\ y(0)=-1$", win=(-4, 4, -4, 4),
         ks=[-2, -1, -0.5, 0.5, 1, 2], implicit=("(x + 2*y + 2)*exp(-y)", [-3, -1, -0.3, 0.3, 1, 3]),
         iso_integral=["-x/2 - 1"], points=[(0, -1, None)]),
    dict(name="isoclines-kr1-v3-2.png", f="(2*x*y - y**2)/x**2", title=r"$(y^2-2xy)\,dx+x^2\,dy=0$",
         win=(-3, 3, -3, 3), ks=[-3, -1, 0, 0.75, 1],
         curves=[f"x**2/(x + {c})" for c in (-2, -1, -0.5, 0.5, 1, 2)], iso_integral=["0*x", "x"], vcurves=[0]),
    dict(name="isoclines-kr1-v3-3.png", f="y/(2*x + y + 4*log(y))", title=r"$y\,dx=(2x+y+4\ln y)\,dy$",
         win=(-4, 4, 0.02, 4), ks=[-1, -0.5, 0.5, 1, 2],
         implicit=("(x + y + 2*log(y) + 1)/y**2", [-1, -0.3, 0, 0.3, 1])),
    dict(name="isoclines-kr1-v3-4.png", f="(1 - x*y**3)/(x**2*y**2)", title=r"$xy^2(xy'+y)=1$",
         win=(-3, 3, -3, 3), ks=[-2, -1, 0, 1, 2],
         implicit=("2*x**3*y**3 - 3*x**2", [-12, -4, -1, 1, 4, 12])),
]


def ev(expr: str, x, y=None):
    with np.errstate(all="ignore"):
        value = eval(expr, dict(NP), {"x": x, "y": y})  # data come from FIGS, not from users
    return np.broadcast_to(np.asarray(value, dtype=float), np.shape(x)).copy()


def colour(k: float, ks: list[float]) -> str:
    if k == 0:
        return ZERO
    side = sorted(abs(v) for v in ks if v != 0 and (v > 0) == (k > 0))
    ramp = POS if k > 0 else NEG
    i = side.index(abs(k))
    step = 1 if len(side) == 1 else round(i * (len(ramp) - 1) / (len(side) - 1))
    return ramp[step]


def all_levels(spec) -> list[float]:
    """Every isocline level of a figure, including the ones drawn by hand, for one colour scale."""
    extra = [k for _, k in spec.get("vlines", []) + spec.get("hlines", [])]
    return spec["ks"] + extra + [p[2] for p in spec.get("points", []) if p[2] is not None]


def klabel(k: float) -> str:
    return f"k={k:g}"


def field(ax, spec, xr, yr) -> None:
    x0, x1, y0, y1 = spec["win"]
    gx, gy = np.meshgrid(np.linspace(x0, x1, 22)[1:-1], np.linspace(y0, y1, 22)[1:-1])
    f = ev(spec["f"], gx, gy)
    ok = np.isfinite(f) | np.isinf(f)
    dx, dy = np.where(np.isinf(f), 0.0, 1.0 / xr), np.where(np.isinf(f), np.sign(f) / yr, f / yr)
    norm = np.hypot(dx, dy)
    half = 0.017                                         # half a line element, in axis fractions
    ux, uy = dx / norm * half * xr, dy / norm * half * yr
    for cx, cy, ex, ey, good in zip(gx.flat, gy.flat, ux.flat, uy.flat, ok.flat):
        if good and np.isfinite(ex) and np.isfinite(ey):
            ax.plot([cx - ex, cx + ex], [cy - ey, cy + ey], color=FIELD, lw=0.9, solid_capstyle="round", zorder=1)


def label_spot(cs, spec, placed: list[np.ndarray]):
    """A point of the contour for its label: inside the window, off-centre, away from other labels."""
    x0, x1, y0, y1 = spec["win"]
    paths = [path.vertices for path in cs.get_paths() if len(path.vertices)]
    if not paths:
        return None
    pts = (np.concatenate(paths) - [x0, y0]) / [x1 - x0, y1 - y0]
    pts = pts[np.all((pts > 0.07) & (pts < 0.93), axis=1)]
    if not len(pts):
        return None
    score = -np.abs(np.hypot(*(pts - 0.5).T) - 0.32)
    for q in placed:
        score -= 3 * np.clip(0.16 - np.hypot(*(pts - q).T), 0, None)
    best = pts[np.argmax(score)]
    placed.append(best)
    return best * [x1 - x0, y1 - y0] + [x0, y0]


def isoclines(ax, spec) -> None:
    x0, x1, y0, y1 = spec["win"]
    gx, gy = np.meshgrid(np.linspace(x0, x1, 801), np.linspace(y0, y1, 801))
    f = ev(spec["f"], gx, gy)
    cap = 3 * max(abs(k) for k in spec["ks"]) + 1
    f = np.ma.masked_where(~np.isfinite(f) | (np.abs(f) > cap), f)
    placed: list[np.ndarray] = []
    allks = all_levels(spec)
    for k in spec["ks"]:
        cs = ax.contour(gx, gy, f, levels=[k], colors=[colour(k, allks)], linewidths=1.6,
                        linestyles="solid", zorder=3)
        spot = label_spot(cs, spec, placed)
        if spot is not None:
            ax.clabel(cs, fmt={k: klabel(k)}, inline=True, fontsize=8, colors=INK2, manual=[tuple(spot)])
    for xv, k in spec.get("vlines", []):                # isoclines x = const (contours miss extreme levels)
        ax.axvline(xv, color=colour(k, allks), lw=1.6, zorder=3)
        ax.text(xv + 0.03 * (x1 - x0), y1 - 0.06 * (y1 - y0), klabel(k), color=INK2, fontsize=8, zorder=6)
    for yv, k in spec.get("hlines", []):                # isoclines y = const
        ax.axhline(yv, color=colour(k, allks), lw=1.6, zorder=3)
        ax.text(x1 - 0.12 * (x1 - x0), yv + 0.02 * (y1 - y0), klabel(k), color=INK2, fontsize=8, zorder=6)
    for px, py, k in spec.get("points", []):
        if k is None:                                    # a marked initial point
            ax.plot([px], [py], "o", ms=8, color=INK, mec=SURFACE, mew=2, zorder=7)
        else:
            ax.plot([px], [py], "o", ms=8, color=colour(k, allks), mec=SURFACE, mew=2, zorder=7)
            ax.annotate(klabel(k), (px, py), xytext=(8, -14), textcoords="offset points", color=INK2, fontsize=8)


def explicit(ax, spec, expr: str, **style) -> None:
    """Draw y = expr(x) where it is a solution: the numeric slope must agree with f."""
    x0, x1, y0, y1 = spec["win"]
    xs = np.linspace(x0, x1, 4001)
    ys = ev(expr, xs)
    slope = np.gradient(ys, xs)
    f = ev(spec["f"], xs, ys)
    bad = ~np.isfinite(ys) | (ys < y0 - 1) | (ys > y1 + 1)
    with np.errstate(all="ignore"):                      # compare directions, so steep pieces survive
        bad |= ~(np.abs(np.arctan(slope) - np.arctan(f)) <= 0.03) & ~np.isinf(f)
    bad[1:] |= np.abs(np.diff(ys)) > 0.25 * (y1 - y0)
    ax.plot(xs, np.ma.masked_where(bad, ys), **style)


def integrate(spec, seed, xr, yr) -> list[np.ndarray]:
    """Arc-length RK4 through a seed point, both ways, until the curve leaves the window."""
    x0, x1, y0, y1 = spec["win"]

    def direction(px, py, prev):
        f = float(ev(spec["f"], np.array(px), np.array(py)))
        d = np.array([0.0, np.sign(f)]) if np.isinf(f) else np.array([1.0 / xr, f / yr])
        d = d / np.hypot(*d) * np.array([xr, yr])
        return -d if prev is not None and d @ prev < 0 else d

    pieces = []
    for sign in (1, -1):
        pt, prev, path = np.array(seed, float), None, [np.array(seed, float)]
        h = 0.004 * sign
        for _ in range(3000):
            k1 = direction(*pt, prev)
            k2 = direction(*(pt + h / 2 * k1), k1)
            k3 = direction(*(pt + h / 2 * k2), k1)
            k4 = direction(*(pt + h * k3), k1)
            step = h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            if not np.all(np.isfinite(step)):
                break
            pt, prev = pt + step, k1
            path.append(pt)
            if not (x0 <= pt[0] <= x1 and y0 <= pt[1] <= y1):
                break
        pieces.append(np.array(path))
    return pieces


def draw(spec) -> Path:
    x0, x1, y0, y1 = spec["win"]
    xr, yr = x1 - x0, y1 - y0
    fig, ax = plt.subplots(figsize=(6.2, 6.4), dpi=110)
    fig.patch.set_facecolor(SURFACE)
    ax.set_facecolor(SURFACE)
    ax.set_xlim(x0, x1)
    ax.set_ylim(y0, y1)
    if x0 < 0 < x1:
        ax.axvline(0, color=AXIS, lw=0.8, zorder=0)
    if y0 < 0 < y1:
        ax.axhline(0, color=AXIS, lw=0.8, zorder=0)
    field(ax, spec, xr, yr)
    isoclines(ax, spec)
    curve = dict(color=INK, lw=1.7, zorder=5)
    for expr in spec.get("curves", []):
        explicit(ax, spec, expr, **curve)
    for expr in spec.get("bold", []):
        explicit(ax, spec, expr, **dict(curve, lw=2.6))
    for expr in spec.get("iso_integral", []):
        explicit(ax, spec, expr, **dict(curve, lw=1.7, ls=(0, (4, 3))))
    for xv in spec.get("vcurves", []):
        ax.axvline(xv, color=INK, lw=1.7, ls=(0, (4, 3)), zorder=5)
    if "implicit" in spec:
        expr, levels = spec["implicit"]
        gx, gy = np.meshgrid(np.linspace(x0, x1, 801), np.linspace(y0, y1, 801))
        U = ev(expr, gx, gy)
        ax.contour(gx, gy, np.ma.masked_invalid(U), levels=sorted(levels), colors=[INK], linewidths=1.7,
                   linestyles="solid", zorder=5)
    for seed in spec.get("seeds", []):
        for piece in integrate(spec, seed, xr, yr):
            ax.plot(piece[:, 0], piece[:, 1], **curve)
    ax.set_xlim(x0, x1)
    ax.set_ylim(y0, y1)
    ax.set_title(spec["title"], color=INK, fontsize=13, pad=10)
    ax.set_xlabel("$x$", color=INK2)
    ax.set_ylabel("$y$", color=INK2, rotation=0, labelpad=10)
    ax.tick_params(colors=MUTED, labelcolor=INK2, labelsize=9)
    for side in ax.spines.values():
        side.set_color(AXIS)
    signs = sorted({(k > 0) - (k < 0) for k in all_levels(spec)})
    handles = [Line2D([], [], color=FIELD, lw=0.9, label="$y'=f(x,y)$")]
    handles += [Line2D([], [], color={-1: NEG[2], 0: ZERO, 1: POS[2]}[s], lw=1.6,
                       label={-1: "$f=k<0$", 0: "$f=k=0$", 1: "$f=k>0$"}[s]) for s in signs]
    handles.append(Line2D([], [], color=INK, lw=1.7, label=r"$y=\varphi(x)$"))
    fig.legend(handles=handles, loc="lower center", ncol=len(handles), frameon=False, fontsize=9,
               labelcolor=INK2, handlelength=1.8, columnspacing=1.2)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    path = OUT / spec["name"]
    fig.savefig(path, facecolor=SURFACE, metadata={"Software": None})
    plt.close(fig)
    return path


def main() -> int:
    wanted = sys.argv[1:]
    for spec in FIGS:
        if not wanted or any(spec["name"].startswith(w) for w in wanted):
            print(draw(spec).relative_to(ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
