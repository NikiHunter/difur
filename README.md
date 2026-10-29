# DIFUR tasks — ИДЗ, КР1, Филиппов / Assignments, test 1, Filippov / Tareas, prueba 1, Filippov

Worked solutions of the individual assignments (15 tasks × 10 variants = 150 problems), of test 1 and of 129 problems from A. F. Filippov's problem book (§§ 1, 2, 4, 5, 6, step by step, every step linked to a short theory note) for the ordinary differential equations course (RUDN, groups NMMbd-01-25 … NMMbd-04-25, semester 3, 2026–2027), in Russian, English and Spanish. This branch holds only the tasks; the lecture material (slide transcriptions, concept notes, exam answers) lives in the course knowledge base on the other branches of this repository.

| | Русский | English | Español |
|---|---|---|---|
| Contents: 150 solved problems | [ИДЗ — оглавление](<diffeq-github/ru/ИДЗ/ИДЗ — оглавление.md>) | [Assignments — contents](<diffeq-github/en/Assignments/Assignments — contents.md>) | [Tareas — índice](<diffeq-github/es/Tareas/Tareas — índice.md>) |
| Test 1, demo version | [КР1 — демоверсия](<diffeq-github/ru/Контрольные/КР1 — демоверсия.md>) | [Test 1 — demo version](<diffeq-github/en/Tests/Test 1 — demo version.md>) | [Prueba 1 — versión de demostración](<diffeq-github/es/Pruebas/Prueba 1 — versión de demostración.md>) |
| Test 1, variant 3 | [КР1 — вариант 3](<diffeq-github/ru/Контрольные/КР1 — вариант 3.md>) | [Test 1 — variant 3](<diffeq-github/en/Tests/Test 1 — variant 3.md>) | [Prueba 1 — variante 3](<diffeq-github/es/Pruebas/Prueba 1 — variante 3.md>) |
| Preparing for the retake | [КР1 — подготовка к пересдаче](<diffeq-github/ru/Контрольные/КР1 — подготовка к пересдаче.md>) | [Test 1 — preparing for the retake](<diffeq-github/en/Tests/Test 1 — preparing for the retake.md>) | [Prueba 1 — preparación para la recuperación](<diffeq-github/es/Pruebas/Prueba 1 — preparación para la recuperación.md>) |
| Filippov: 129 problems, step by step | [Филиппов — оглавление](<diffeq-github/ru/Филиппов/Филиппов — оглавление.md>) | [Filippov — contents](<diffeq-github/en/Filippov/Filippov — contents.md>) | [Filippov — índice](<diffeq-github/es/Filippov/Filippov — índice.md>) |
| Filippov: the short theory the steps link to | [Филиппов — теория](<diffeq-github/ru/Филиппов/Филиппов — теория.md>) | [Filippov — theory](<diffeq-github/en/Filippov/Filippov — theory.md>) | [Filippov — teoría](<diffeq-github/es/Filippov/Filippov — teoría.md>) |

Every note starts with a switch to the same note in the other two languages.

## Two views: Obsidian and GitHub

| | [`diffeq/`](diffeq/) — Obsidian vault (the source) | [`diffeq-github/`](diffeq-github/) — GitHub view (generated) |
|---|---|---|
| How to open | Obsidian → **Open folder as vault** → `diffeq` | browse this repository |
| Links | `[[wikilinks]]` | relative links |
| Formulas | `$...$` and `$$...$$` | `` $`...`$ `` and ```` ```math ```` |
| Folded solutions, warnings | callouts `[!tip]-`, `[!warning]` | `<details>` blocks and GitHub alerts |

`diffeq/` is the source. After editing it, rebuild the GitHub view with `python3 scripts/build_views.py`; never edit `diffeq-github/` by hand.

## How the solutions are checked

```bash
python3 scripts/check_solutions.py            # sympy checks + the same formulas in all three languages
python3 scripts/check_vault.py --katex DIR    # links, YAML, math delimiters; DIR has node_modules/katex (omit to skip)
python3 scripts/build_views.py --check        # the GitHub view is up to date
python3 -m unittest discover -s scripts       # tests of the Obsidian → GitHub conversion
```

- `check_solutions.py` substitutes every answer back into its equation, system or initial conditions (484 checks; the checks are in `solutions_checks.py` for the assignments and test 1 and in `filippov_checks.py` for Filippov's problems, which also check isoclines, second derivatives, integrating factors and limits). It also fails if a numbered section of a note has no check, or if a translation changes any formula: every section must contain exactly the same formulas in Russian, English and Spanish.
- `scripts/build_figures.py` redraws the 26 figures — 8 for test 1 and 18 for Filippov's problems 1–14 and 135 (direction field, isoclines coloured by the sign of $k$, integral curves, inflection curves) — into `diffeq/Источники/Рисунки/`.
- Two problem statements look like typos and are flagged in the notes: assignment 3, variant 1 ($\cos^2\frac xy$, solved in both readings) and test 1, variant 3, task 3 ($x\,dx$, solved for $y\,dx$). Check them against the original PDF. The statement of Filippov's problem 16 is cut off in the list the solutions were made from; it is solved in general and for the equations of problems 1–14.

Requirements: Python 3.10+ with PyYAML and sympy; matplotlib and NumPy only to redraw the figures; Node.js with KaTeX only for `--katex`.

## Кратко по-русски

Решения всех 150 индивидуальных заданий 2026–2027 уч. г. (15 заданий × 10 вариантов, в каждом — обязательная проверка) и контрольной № 1: демоверсия, вариант 3 и памятка к пересдаче с разобранными примерами. Каждый ответ проверен в sympy. Плюс 129 задач из задачника А. Ф. Филиппова (§ 1, 2, 4, 5, 6) с пошаговыми решениями: каждый шаг ссылается на раздел краткой теории в той же папке. Открыть в Obsidian: «Open folder as vault» → папка `diffeq`; на GitHub — папка `diffeq-github`. Лекционных материалов в этой ветке нет: они в базе знаний курса в других ветках репозитория.

## En español

Soluciones de las 150 tareas individuales del curso 2026–2027 (15 tareas × 10 variantes, cada una con su comprobación obligatoria) y de la prueba 1: la versión de demostración, la variante 3 y una guía para la recuperación con ejemplos resueltos. Cada respuesta está comprobada con sympy. Además, 129 problemas del libro de A. F. Filippov (§§ 1, 2, 4, 5, 6) resueltos paso a paso: cada paso enlaza con una sección de la teoría breve de la misma carpeta. Para abrirlo en Obsidian: «Open folder as vault» → carpeta `diffeq`; en GitHub, la carpeta `diffeq-github`. Esta rama no contiene material de las clases: está en la base de conocimientos del curso, en las demás ramas del repositorio.

Solutions by Claude (Anthropic), added for the repository owner.
