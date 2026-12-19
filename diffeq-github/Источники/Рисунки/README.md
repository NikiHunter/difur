---
type: указатель-рисунков
---
# Рисунки части 1

> [!NOTE]
> GitHub-версия, собрана скриптом `scripts/build_views.py` из хранилища Obsidian [`diffeq/Источники/Рисунки/README.md`](../../../diffeq/Источники/Рисунки/README.md). Правьте исходник, а не этот файл.

Здесь лежат изображения, извлечённые из PDF лекций 1–9. Имена содержат номер лекции и номер страницы PDF (`сNN`), чтобы их можно было сопоставить с разделами `Текст/LecNN.md`.

## Растровые вставки исходных PDF

| Файл | Страница | Что изображено |
|---|---|---|
| `Lec01_с18_рис.png` | Lec01, с. 18 | встроенная иллюстрация к примеру |
| `Lec01_с19_рис.png` | Lec01, с. 19 | встроенная иллюстрация к примеру |

Это единственные крупные растровые изображения, обнаруженные в части 1 (`/tmp/diffeq/figures_raw/Lec01_p18_x175.png` и `Lec01_p19_x183.png`); извлечены без перекодирования.

## Вырезанные фрагменты рукописных досок

Остальные иллюстрации в PDF — **векторные кривые**, а не отдельные файлы, поэтому они вырезаны из отрендеренных страниц (масштаб 1.5×). Обрезка приблизительная: рядом с рисунком может попасть часть рукописного текста.

| Файл | Страница | Что изображено |
|---|---|---|
| `Lec01_с16_поле_направлений.png` | Lec01, с. 16 | поле направлений |
| `Lec02_с11_окрестность.png` | Lec02, с. 11 | окрестность `U(x₀,y₀)` внутри области `G` |
| `Lec02_с13_график.png` | Lec02, с. 13 | график `y=φ(x)` в окрестности `U(x₀,y₀)` |
| `Lec05_с05_прямоугольник_R.png` | Lec05, с. 5 | прямоугольник `R` с точкой `(t₀,x₀)` |
| `Lec05_с06_ломаная_Эйлера.png` | Lec05, с. 6 | ломаная Эйлера на `[t₀,t₀+h]` |
| `Lec07_с08_область_U.png` | Lec07, с. 8 | область `G` и окрестность `U` |
| `Lec07_с11_компакт_K.png` | Lec07, с. 11 | компакт `K` внутри области `G` |
| `Lec07_с13_последовательности.png` | Lec07, с. 13 | две последовательности точек, сходящиеся к `(t₀,x₀)` |
| `Lec08_с06_прямоугольник_R.png` | Lec08, с. 6 | прямоугольник `R` внутри `G` |

Полный и неизменённый вид каждой страницы доступен через встраивание `![[LecNN.pdf#page=N&height=400]]` в соответствующем разделе конспекта. См. также [MANIFEST](../../ru/Источники/MANIFEST.md) и [ISSUES](../../ru/ISSUES.md).

---

# Рисунки части 2

Вырезаны из страниц PDF (масштаб 2×) — все иллюстрации части 2 являются векторными рукописными кривыми. Обрезка приблизительная. Имена: `LecNN_sMM_figK.png`, где `MM` — номер страницы PDF (= `^sMM`).

| Файл | Страница | Что изображено |
|---|---|---|
| `Lec10_s05_fig1.png` | Lec10, с. 5 | окрестность $`U(t_0,x_0)`$ с точкой $`(t_0,x_0)`$; на оси $`t`$ — интервалы $`(a_1,b_1)`$ и $`(a_2,b_2)`$ |
| `Lec10_s14_fig1.png` | Lec10, с. 14 | область $`G`$, на её границе точка $`(b,\varphi(b))`$ |
| `Lec10_s14_fig2.png` | Lec10, с. 14 | область $`G`$; кривая, колеблющаяся всё чаще при $`t\to b`$ |
| `Lec11b_s06_fig1.png` | Lec11b, с. 6 | слева — произвольная область $`G`$; справа — полоса $`G=(\alpha,\beta)\times\mathbb{R}`$ |

Не извлекались: мелкие схемы-оси (Lec10 с. 11–12, Lec11a с. 5) — описаны в тексте транскрипции; декоративные растровые картинки цитат дня (Lec13 с. 2, Lec14 с. 2, Lec15 с. 2).

---

# Изоклины / Isoclines / Isoclinas

Поля направлений и изоклины к заданиям 1–4 контрольной № 1 и к задачам 1–14 и 135 задачника Филиппова построены скриптом `scripts/build_figures.py` (matplotlib): серые штрихи — поле направлений, цветные линии — изоклины $`f(x,y)=k`$ (синие при $`k<0`$, серые при $`k=0`$, красные при $`k>0`$, темнее с ростом $`|k|`$), чёрные — интегральные кривые, пунктир — изоклина или прямая, которая сама является интегральной кривой, зелёные точки — линия перегибов $`y''=0`$.

The direction fields and isoclines for tasks 1–4 of test 1 and for problems 1–14 and 135 of Filippov's problem book are drawn by `scripts/build_figures.py` (matplotlib): grey strokes are the direction field, coloured lines are the isoclines $`f(x,y)=k`$ (blue for $`k<0`$, grey for $`k=0`$, red for $`k>0`$, darker for larger $`|k|`$), black lines are integral curves, a dashed line is an isocline or a line that is itself an integral curve, and green dots are the inflection curve $`y''=0`$.

Los campos de direcciones y las isoclinas de los ejercicios 1–4 de la prueba 1 y de los problemas 1–14 y 135 del libro de Filippov se dibujan con `scripts/build_figures.py` (matplotlib): los trazos grises son el campo de direcciones, las líneas de color son las isoclinas $`f(x,y)=k`$ (azules si $`k<0`$, grises si $`k=0`$, rojas si $`k>0`$, más oscuras cuanto mayor es $`|k|`$), las negras son curvas integrales, una línea discontinua es una isoclina o una recta que es a la vez curva integral, y los puntos verdes forman la curva de inflexión $`y''=0`$.

The labels are formulas only, so the same picture serves all three languages.

| Файл / File / Archivo | RU | EN | ES |
|---|---|---|---|
| `isoclines-kr1-demo-1.png` … `isoclines-kr1-demo-4.png` | [КР1 — демоверсия](<../../ru/Контрольные/КР1 — демоверсия.md>) | [Test 1 — demo version](<../../en/Tests/Test 1 — demo version.md>) | [Prueba 1 — versión de demostración](<../../es/Pruebas/Prueba 1 — versión de demostración.md>) |
| `isoclines-kr1-v3-1.png` … `isoclines-kr1-v3-4.png` | [КР1 — вариант 3](<../../ru/Контрольные/КР1 — вариант 3.md>) | [Test 1 — variant 3](<../../en/Tests/Test 1 — variant 3.md>) | [Prueba 1 — variante 3](<../../es/Pruebas/Prueba 1 — variante 3.md>) |
| `isoclines-filippov-01.png` … `isoclines-filippov-14.png` | [Филиппов §1 — Изоклины](<../../ru/Филиппов/Филиппов §1 — Изоклины.md>) | [Filippov §1 — Isoclines](<../../en/Filippov/Filippov §1 — Isoclines.md>) | [Filippov §1 — Isoclinas](<../../es/Filippov/Filippov §1 — Isoclinas.md>) |
| `isoclines-filippov-135a.png` … `isoclines-filippov-135d.png` | [Филиппов §4 — Однородные уравнения](<../../ru/Филиппов/Филиппов §4 — Однородные уравнения.md>) | [Filippov §4 — Homogeneous equations](<../../en/Filippov/Filippov §4 — Homogeneous equations.md>) | [Filippov §4 — Ecuaciones homogéneas](<../../es/Filippov/Filippov §4 — Ecuaciones homogéneas.md>) |
