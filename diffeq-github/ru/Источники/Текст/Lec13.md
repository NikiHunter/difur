---
title: Лекция 13
type: конспект-источник
lecture: 13
date: 2025-12-04
tags:
- диффуры
- лекция
- источник
- часть-2
---
# Лекция 13 — Общее решение ОЛДУ-n, метод Эйлера: характеристический многочлен, квазиодночлены, овеществление ФСР

> [!NOTE]
> GitHub-версия, собрана скриптом `scripts/build_views.py` из хранилища Obsidian [`diffeq/ru/Источники/Текст/Lec13.md`](../../../../diffeq/ru/Источники/Текст/Lec13.md). Правьте исходник, а не этот файл.

> [!NOTE]
> **Источник и нумерация**
>
> Файл `Источники/PDF/Lec13.pdf` (исходное имя `ode25_26_lecture_13_notes.pdf`), **17 страниц PDF**. Нумерация `## Слайд N` и `^sN` — по физическим страницам PDF; они же используются в `#page=N`.
> Наборных слайдов 8 (счётчик `k / 8`), рукописных досок 9 (страницы 5–7, 9, 10, 13–15, 17).
> Дата на титуле: 04 декабря 2025. См. также [MANIFEST](../MANIFEST.md) и [ISSUES](../../ISSUES.md).

---

<a id="s1"></a>

## Слайд 1 — Дифференциальные уравнения

*PDF: страница 1 файла `Lec13.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Тип страницы: Наборный слайд (титул), 1 / 8.*

Дифференциальные уравнения. лекция 13. 04 декабря 2025. © Д.Е. Апушкинская (РУДН).

---

<a id="s2"></a>

## Слайд 2 — Цитата дня:

*PDF: страница 2 файла `Lec13.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Тип страницы: Наборный слайд, 2 / 8. Две иллюстрации к цитате (дракон в очках за ноутбуком; кадр из фильма) — декоративные, не извлекались.*

- Как мне понять, что он [~~научный руководитель~~ дракон] выбрал меня?
- Он попытается тебя убить.

(Аватар)

---

<a id="s3"></a>

## Слайд 3 — Цель лекции:

*PDF: страница 3 файла `Lec13.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Тип страницы: Наборный слайд, 3 / 8.*

- Докажем теорему об общем решении линейных однородных уравнений порядка $`n`$.
- Приведем ряд утверждений, обосновывающих метод Эйлера решения однородного линейного уравнения порядка $`n`$ с постоянными коэффициентами.

---

<a id="s4"></a>

## Слайд 4 — Общее решение ОДЛУ-n

*PDF: страница 4 файла `Lec13.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Раздел: Гл. 3. Линейные ДУ высших порядков / (ОЛДУ-$`n`$). Тип страницы: Наборный слайд, 4 / 8.*

**Теорема 3.2.4** Пусть $`\varphi_1, \dots, \varphi_n`$ - фундаментальная система решений ОДЛУ-n.

Тогда для любого решения $`x(t)`$ ОДЛУ-n существует *единственный* набор констант $`c_1, \dots, c_n`$ такой, что

```math
x(t) = c_1\varphi_1(t) + \dots + c_n\varphi_n(t).
```

**Следствие 3.2.3** ФСР образует базис линейного пространства решений ОДЛУ-n.

**Вывод:** Для того, чтобы найти все решения ОДЛУ-n достаточно найти ФСР.

---

<a id="s5"></a>

## Слайд 5 — Доказательство теоремы 3.2.4 (начало)

*PDF: страница 5 файла `Lec13.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Тип страницы: Рукописная доска.*

Доказательство (теорема 3.2.4)

Рассмотрим $`x(t)`$ — произвольное решение ОЛДУ-$`n`$ и возьмем произвольную точку $`t_0 \in (a,b)`$

Составим линейную алгебраическую систему с неизвестными $`c_1, \dots, c_n`$

```math
\begin{cases}
c_1\varphi_1(t_0) + \dots + c_n\varphi_n(t_0) = x(t_0)\\
c_1\varphi_1'(t_0) + \dots + c_n\varphi_n'(t_0) = x'(t_0)\\
\dots\dots\dots\dots\dots\dots\dots\dots\\
c_1\varphi_1^{(n-1)}(t_0) + \dots + c_n\varphi_n^{(n-1)}(t_0) = x^{(n-1)}(t_0)
\end{cases}
```

$`\Rightarrow`$ Определитель матрицы коэффициентов этой системы

```math
\begin{vmatrix} \varphi_1(t_0) & \dots & \varphi_n(t_0)\\ \varphi_1'(t_0) & \dots & \varphi_n'(t_0)\\ \dots & \dots & \dots\\ \varphi_1^{(n-1)}(t_0) & \dots & \varphi_n^{(n-1)}(t_0) \end{vmatrix} \neq 0 \;\Rightarrow
```

---

<a id="s6"></a>

## Слайд 6 — Доказательство теоремы 3.2.4 (продолжение)

*PDF: страница 6 файла `Lec13.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Тип страницы: Рукописная доска.*

$`\Rightarrow \exists`$ единственный набор $`\tilde c_1, \tilde c_2, \dots, \tilde c_n`$ и

$`\tilde x(t) = \tilde c_1\varphi_1(t) + \dots + \tilde c_n\varphi_n(t)`$ — решение ОЛДУ-$`n`$ как линейная комбинация решений

```math
\left.\begin{array}{l}
\tilde x(t_0) = \tilde c_1\varphi_1(t_0) + \dots + \tilde c_n\varphi_n(t_0) = x(t_0)\\
\tilde x'(t_0) = x'(t_0)\\
\dots\dots\dots\dots\\
\tilde x^{(n-1)}(t_0) = x^{(n-1)}(t_0)
\end{array}\right\}
\Rightarrow \text{по теореме единственности} \;\Downarrow\; \tilde x(t) \equiv x(t)
```

$`\Rightarrow x(t) = \tilde c_1\varphi_1(t) + \dots + \tilde c_n\varphi_n(t)`$

Докажем теперь единственность такого разложения.

Пусть существуют

---

<a id="s7"></a>

## Слайд 7 — Доказательство теоремы 3.2.4 (окончание)

*PDF: страница 7 файла `Lec13.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Тип страницы: Рукописная доска.*

```math
\left.\begin{array}{l}
x(t) = c_1\varphi_1(t) + \dots + c_n\varphi_n(t)\\
x(t) = \tilde c_1\varphi_1(t) + \dots + \tilde c_n\varphi_n(t)
\end{array}\right\} \Rightarrow
```

```math
\left.\begin{array}{l}
\Rightarrow 0 = (c_1 - \tilde c_1)\varphi_1(t) + \dots + (c_n - \tilde c_n)\varphi_n(t)\\
\varphi_1, \varphi_2, \dots, \varphi_n \text{ — линейно-независимы}
\end{array}\right\} \Rightarrow
```

```math
\Rightarrow \left.\begin{array}{l} c_1 - \tilde c_1 = 0\\ c_2 - \tilde c_2 = 0\\ \quad\vdots\\ c_n - \tilde c_n = 0 \end{array}\right\}
\Rightarrow \text{разложение по } (\varphi_1, \dots, \varphi_n) \text{ единственно} \;∎
```

---

<a id="s8"></a>

## Слайд 8 — §3. Метод Эйлера

*PDF: страница 8 файла `Lec13.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Раздел: Гл. 3 / §3. Метод Эйлера. Тип страницы: Наборный слайд, 5 / 8.*

```math
L(x) := x^{(n)} + a_1x^{(n-1)} + \dots + a_nx
```

```math
L(e^{\lambda t}) = \lambda^n e^{\lambda t} + a_1\lambda^{n-1}e^{\lambda t} + \dots + a_ne^{\lambda t} = e^{\lambda t}p_n(\lambda)
```

**Определение 3.3.1** $`p_n(\lambda) = \lambda^n + a_1\lambda^{n-1} + \dots + a_n`$ называется *характеристическим многочленом*.

**Лемма 3.3.1**

```math
x(t) = e^{\lambda t} - \text{решение ОДЛУ-n} \quad \Leftrightarrow \quad p_n(\lambda) = 0
```

**Лемма 3.3.2** $`\lambda_0`$ - корень $`p_n(\lambda)`$ кратности $`m > 1`$ $`\quad\Rightarrow\quad`$ $`e^{\lambda t}, te^{\lambda t}, \dots, t^{m-1}e^{\lambda t}`$ - решения ОДЛУ-n.

> [!WARNING]
> **⟦A-L13P08⟧ В лемме 3.3.2 корень обозначен $`\lambda_0`$, а в функциях стоит $`\lambda`$ (без индекса). На слайде не сказано явно, что $`a_1,\dots,a_n`$ — постоянные; это следует только из [цели лекции](#s3) («с постоянными коэффициентами»). Записано как на слайде.**
>

---

<a id="s9"></a>

## Слайд 9 — Доказательство леммы 3.3.2 (начало)

*PDF: страница 9 файла `Lec13.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Тип страницы: Рукописная доска.*

Доказательство (лемма 3.3.2):

```math
\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k} = t^ke^{\lambda t}
```

```math
L(t^ke^{\lambda t}) = L\left(\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k}\right) =
```

```math
= \frac{d^n}{dt^n}\left(\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k}\right) + a_1\frac{d^{(n-1)}}{dt^{n-1}}\left(\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k}\right) + \dots + a_n\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k} =
```

```math
= \frac{\partial^k}{\partial\lambda^k}\left(\frac{d^n(e^{\lambda t})}{dt^n}\right) + a_1\frac{\partial^k}{\partial\lambda^k}\left(\frac{d^{(n-1)}(e^{\lambda t})}{dt^{n-1}}\right) + \dots + a_n\frac{\partial^k(e^{\lambda t})}{\partial\lambda^k} =
```

*(коэффициенты $`a_1`$ и $`a_n`$ обведены, стрелками показано внесение их под знак $`\partial^k/\partial\lambda^k`$)*

```math
= \frac{\partial^k}{\partial\lambda^k}\bigl[L(e^{\lambda t})\bigr] = \frac{\partial^k}{\partial\lambda^k}\bigl(e^{\lambda t}\cdot p_n(\lambda)\bigr)
```

Вспомним формулу Лейбница для вычисления $`k`$-той производной от произведения 2-х функций

```math
(u\cdot v)^{(k)} = \sum_{i=0}^{k} C_k^i\, u^{(i)}v^{(k-i)} = \sum_{i=0}^{k} \frac{k!}{i!(k-i)!}\, u^{(i)}v^{(k-i)}
```

---

<a id="s10"></a>

## Слайд 10 — Доказательство леммы 3.3.2 (окончание)

*PDF: страница 10 файла `Lec13.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Тип страницы: Рукописная доска.*

Пример: $`k = 1`$ $`\quad (u\cdot v)' = \sum\limits_{i=0}^{1} C_1^i\, u^{(i)}v^{(1-i)} =`$

```math
= C_1^0\, u\cdot v' + C_1^1\, u'\cdot v = \frac{1!}{0!\,1!}\, u\cdot v' + \frac{1!}{1!\,0!}\, u'v = uv' + u'v
```

```math
L(t^ke^{\lambda t}) = \sum_{i=0}^{k} C_k^i\,(p_n(\lambda))^{(i)}\cdot\frac{\partial^{(k-i)}}{\partial\lambda^{(k-i)}}(e^{\lambda t})
```

```math
p_n(\lambda) = \lambda^n + a_1\lambda^{n-1} + \dots + a_n
```

По условию $`\lambda_0`$ — корень $`p_n(\lambda)`$ кратности $`m > 1`$

$`\Rightarrow`$ если $`k \le m-1`$ и $`\lambda = \lambda_0`$

```math
p_n(\lambda_0) = p_n'(\lambda_0) = \dots = p_n^{(m-1)}(\lambda_0) = 0
```

$`\Rightarrow`$ при $`k \le m-1`$ $`\quad L(t^ke^{\lambda t}) = 0`$ ∎

---

<a id="s11"></a>

## Слайд 11 — Квазиодночлены и их линейная независимость

*PDF: страница 11 файла `Lec13.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Раздел: Гл. 3 / §3. Метод Эйлера. Тип страницы: Наборный слайд, 6 / 8, с рукописными вставками.*

*Рукописная вставка (синим):* $`\lambda_1`$ — корень $`p_n(\lambda)`$ кратности $`k_1`$ $`\Rightarrow (\lambda_1, k_1)`$ $`\Rightarrow e^{\lambda_1 t}, te^{\lambda_1 t}, \dots, t^{k_1-1}e^{\lambda_1 t}`$

*Рукописная вставка (красным):* $`\lambda_2`$ — корень $`p_n(\lambda)`$ кратности $`k_2`$ $`\Rightarrow (\lambda_2, k_2)`$ $`\Rightarrow e^{\lambda_2 t}, te^{\lambda_2 t}, \dots, t^{k_2-1}e^{\lambda_2 t}`$

**Определение 3.3.2** Функция $`t^ke^{\lambda t}`$ называется *квазиодночленом*.

**Лемма 3.3.3** Пусть имеется набор различных пар $`(k_1, \lambda_1), \dots, (k_m, \lambda_m)`$, где $`k_i \geqslant 0`$.

Тогда функции $`t^{k_1}e^{\lambda_1 t}, \dots, t^{k_m}e^{\lambda_m t}`$ линейно независимы на $`\mathbb{R}`$.

*Рукописная вставка (под леммой):* **Идея доказательства:** индукция по числу $`S`$, которое равно числу различных значений $`\lambda`$ в наборе.

> [!NOTE]
> **Текстовый слой PDF даёт «$`k_i > 0`$», на изображении слайда — $`k_i \geqslant 0`$. Записано по изображению.**
>

---

<a id="s12"></a>

## Слайд 12 — Овеществление ФСР

*PDF: страница 12 файла `Lec13.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Раздел: Гл. 3 / §3. Метод Эйлера. Тип страницы: Наборный слайд, 7 / 8, с рукописными вставками.*

*Рукописная вставка (над леммой):* **Замечание** корни $`p_n(\lambda)`$ могут быть комплексными $`\Rightarrow \lambda \in \mathbb{C} \Rightarrow`$ утверждения лемм 3.3.1–3.3.3 сохраняются

**Лемма 3.3.4** Пусть $`y_1, \dots, y_n`$ образуют фундаментальную систему решений ОДЛУ-n. Пусть также $`y_1 = \overline{y}_2`$. Положим

```math
\psi_1 = \frac{y_1 + y_2}{2}, \qquad \psi_2 = \frac{y_1 - y_2}{2i}.
```

Тогда $`\psi_1, \psi_2, y_3, \dots, y_n`$ тоже является фундаментальной системой решений.

*Рукописная вставка (под леммой):*

```math
\left.\begin{array}{l} y_1(t) = a(t) + ib(t)\\ y_2(t) = a(t) - ib(t) \end{array}\right\} \Rightarrow y_1 = \overline{y_2}
```

---

<a id="s13"></a>

## Слайд 13 — Доказательство леммы 3.3.4 (начало)

*PDF: страница 13 файла `Lec13.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Тип страницы: Рукописная доска.*

Доказательство (лемма 3.3.4):

① $`\psi_1, \psi_2`$ — решения ЛОДУ-$`n`$, т.к. они являются линейной комбинацией решений

② Рассмотрим Вронскианы

```math
\Phi = \begin{pmatrix} y_1 & y_2 & \dots & y_n\\ y_1' & y_2' & \dots & y_n'\\ \dots & \dots & \dots & \dots\\ y_1^{(n-1)} & y_2^{(n-1)} & \dots & y_n^{(n-1)} \end{pmatrix}
\qquad
\Psi = \begin{pmatrix} \psi_1 & \psi_2 & y_3 & \dots & y_n\\ \psi_1' & \psi_2' & y_3' & \dots & y_n'\\ \dots & \dots & \dots & \dots & \dots\\ \psi_1^{(n-1)} & \psi_2^{(n-1)} & y_3^{(n-1)} & \dots & y_n^{(n-1)} \end{pmatrix}
```

$`y_1, \dots, y_n`$ — ФСР $`\Rightarrow \det\Phi \neq 0`$ $`\qquad`$ *(в рамке)* Покажем, что $`\det\Psi \neq 0`$

Введем матрицу

```math
K = \begin{pmatrix} \frac12 & \frac{1}{2i} & \\ \frac12 & -\frac{1}{2i} & \mathbb{O} \\ & & \\ \mathbb{O} & & \begin{matrix} 1 & & \mathbb{O}\\ & \ddots & \\ \mathbb{O} & & 1 \end{matrix} \end{pmatrix}_{n\times n}
```

> [!NOTE]
> **Обозначение «ЛОДУ-$`n`$» на этой доске — то же, что ОЛДУ-$`n`$/ОДЛУ-$`n`$ на слайдах (⟦S-L12P05⟧).**
>

---

<a id="s14"></a>

## Слайд 14 — Доказательство леммы 3.3.4 (окончание)

*PDF: страница 14 файла `Lec13.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Тип страницы: Рукописная доска.*

```math
\det K = \det\begin{pmatrix} \frac12 & \frac{1}{2i}\\ \frac12 & -\frac{1}{2i} \end{pmatrix}\cdot 1 = -\frac{1}{4i} - \frac{1}{4i} = -\frac{1}{2i} \neq 0
```

```math
\det\Psi = \underbrace{\det\Phi}_{\neq 0}\cdot\underbrace{\det K}_{\neq 0} \neq 0
```

Т.е. $`\psi_1, \psi_2, y_3, \dots, y_n`$ — решения ЛОДУ-$`n`$ и их Вронскиан $`\neq 0`$

$`\Rightarrow \psi_1, \psi_2, y_3, \dots, y_n`$ — линейно-независимы

$`\Rightarrow \psi_1, \psi_2, y_3, \dots, y_n`$ — образуют ФСР ∎

> [!NOTE]
> **Равенство $`\Psi = \Phi K`$ на доске явно не записано; используется только $`\det\Psi = \det\Phi\cdot\det K`$.**
>

---

<a id="s15"></a>

## Слайд 15 — Корни характеристического многочлена: четыре случая

*PDF: страница 15 файла `Lec13.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Тип страницы: Рукописная доска.*

```math
L(x) = x^{(n)} + a_1x^{(n-1)} + \dots + a_nx = 0
```

```math
p_n(\lambda) = \lambda^n + a_1\lambda^{n-1} + \dots + a_n
```

**Корни $`p_n(\lambda)`$**

1. Все корни $`\in \mathbb{R}`$, $`\lambda_i \neq \lambda_j`$ если $`i \neq j`$ и простые
2. Все корни $`\in \mathbb{R}`$, но среди них есть кратные
3. Есть корни $`\in \mathbb{C}`$, $`\begin{cases}\lambda_1 = \alpha + i\beta\\ \lambda_2 = \alpha - i\beta\end{cases}`$ но они не кратные
4. Есть корни $`\in \mathbb{C}`$ и среди них есть кратные

---

<a id="s16"></a>

## Слайд 16 — Обоснование метода Эйлера

*PDF: страница 16 файла `Lec13.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Раздел: Гл. 3 / §3. Метод Эйлера. Тип страницы: Наборный слайд, 8 / 8.*

1. Найдем все корни характеристического многочлена $`p_n(\lambda)`$;
2. $`\forall i`$ $`\lambda_i \in \mathbb{R}`$ и $`\lambda_1 \neq \lambda_2 \neq \dots \neq \lambda_n`$.
   Тогда функции $`e^{\lambda_1 t}, \dots, e^{\lambda_n t}`$ образуют ФСР.
3. $`\forall i`$ $`\lambda_i \in \mathbb{R}`$ и $`\lambda_0`$ корень кратности $`m > 1`$.
   Тогда $`m`$ функций $`e^{\lambda_0 t}, te^{\lambda_0 t}, t^2e^{\lambda_0 t}, \dots, t^{m-1}e^{\lambda_0 t}`$ - линейно независимые решения уравнения.
4. $`\lambda_0 = \alpha \pm \beta i`$ - пара комплексных корней $`p_n(\lambda)`$.
   Тогда функции $`e^{\alpha t}\cos(\beta t)`$ и $`e^{\alpha t}\sin(\beta t)`$ - линейно независимые решения уравнения.
5. $`\lambda_0 = \alpha \pm \beta i`$ - пара комплексных корней $`p_n(\lambda)`$ кратности $`m > 1`$.
   Тогда $`2m`$ функций $`e^{\alpha t}\cos(\beta t), e^{\alpha t}\sin(\beta t), te^{\alpha t}\cos(\beta t), te^{\alpha t}\sin(\beta t), \dots, t^{m-1}e^{\alpha t}\cos(\beta t), t^{m-1}e^{\alpha t}\sin(\beta t)`$ - линейно независимые решения уравнения.

---

<a id="s17"></a>

## Слайд 17 — Пара комплексных корней: вещественные решения

*PDF: страница 17 файла `Lec13.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Тип страницы: Рукописная доска.*

```math
\begin{aligned}
\lambda_1 &= \alpha + i\beta & \qquad e^{\lambda_1 t} &= e^{(\alpha+i\beta)t} = e^{\alpha t}(\cos\beta t + i\sin\beta t)\\
\lambda_2 &= \alpha - i\beta & \qquad e^{\lambda_2 t} &= e^{(\alpha-i\beta)t} = e^{\alpha t}(\cos\beta t - i\sin\beta t)
\end{aligned}
```

```math
\left.\begin{array}{l} y_1 = e^{\alpha t}\cos\beta t + ie^{\alpha t}\sin\beta t\\ y_2 = e^{\alpha t}\cos\beta t - ie^{\alpha t}\sin\beta t \end{array}\right\} \Rightarrow
```

```math
\Rightarrow \quad \psi_1 = \frac{y_1 + y_2}{2} = e^{\alpha t}\cos\beta t, \qquad \psi_2 = \frac{y_1 - y_2}{2i} = e^{\alpha t}\sin\beta t
```
