---
title: Лекция 16
type: конспект-источник
lecture: 16
date: 2025-12-18
tags:
- диффуры
- лекция
- источник
- часть-2
---
# Лекция 16 — Формула Остроградского–Лиувилля, лемма о дифференцировании определителя, пример решения неоднородной системы

> [!NOTE]
> GitHub-версия, собрана скриптом `scripts/build_views.py` из хранилища Obsidian [`diffeq/ru/Источники/Текст/Lec16.md`](../../../../diffeq/ru/Источники/Текст/Lec16.md). Правьте исходник, а не этот файл.

> [!NOTE]
> **Источник и нумерация**
>
> Файл `Источники/PDF/Lec16.pdf` (исходное имя `ode25_26_lecture_16_notes.pdf`), **17 страниц PDF**. Нумерация `## Слайд N` и `^sN` — по физическим страницам PDF; они же используются в `#page=N`.
> Наборных слайдов 7 (счётчик `k / 7`), рукописных досок 10 (страницы 7–16).
> Дата на титуле: 18 декабря 2025. В шапке слайдов 4–7 стоит «Гл. 3. Линейные ДУ высших порядков», а нумерация утверждений — 4.5.x (глава 4) — ⟦S-L16P04⟧. См. также [MANIFEST](../MANIFEST.md) и [ISSUES](../../ISSUES.md).

---

<a id="s1"></a>

## Слайд 1 — Дифференциальные уравнения

*PDF: страница 1 файла `Lec16.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Тип страницы: Наборный слайд (титул), 1 / 7.*

Дифференциальные уравнения. лекция 16. 18 декабря 2025. © Д.Е. Апушкинская (РУДН).

---

<a id="s2"></a>

## Слайд 2 — Цитата дня:

*PDF: страница 2 файла `Lec16.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Тип страницы: Наборный слайд, 2 / 7.*

Осталась одна лекция

---

<a id="s3"></a>

## Слайд 3 — Цель лекции:

*PDF: страница 3 файла `Lec16.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Тип страницы: Наборный слайд, 3 / 7.*

- Докажем формулу Остроградского-Лиувилля.

---

<a id="s4"></a>

## Слайд 4 — §5. Формула Остроградского-Лиувилля

*PDF: страница 4 файла `Lec16.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Раздел: Гл. 3. Линейные ДУ высших порядков (так в шапке) / §5. Формула Остроградского-Лиувилля. Тип страницы: Наборный слайд, 4 / 7.*

```math
\frac{dx}{dt} = \mathbb{P}(t)x, \quad x \in \mathbb{R}^n, \quad \mathbb{P}(t) = \begin{pmatrix} p_{11}(t) & \dots & p_{1n}(t)\\ \dots & \dots & \dots\\ p_{n1}(t) & \dots & p_{nn}(t) \end{pmatrix},
```

```math
\mathbb{P}(t) \in C(a, b)
```

Рассмотрим $`n`$ решений системы $`\varphi_1(t), \dots, \varphi_n(t)`$ и определитель

```math
W(t) = \det(\varphi_1(t) \dots \varphi_n(t))
```

**Определение 4.5.1** *Следом* матрицы $`\mathbb{P}(t)`$ называется

```math
\operatorname{Sp}\mathbb{P}(t) = \operatorname{Tr}\mathbb{P}(t) = p_{11}(t) + \dots p_{nn}(t)
```

---

<a id="s5"></a>

## Слайд 5 — Теорема 4.5.1

*PDF: страница 5 файла `Lec16.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Раздел: Гл. 3 (так в шапке) / §5. Тип страницы: Наборный слайд, 5 / 7.*

**Теорема 4.5.1**

```math
W(t) = W(t_0)\,e^{\int_{t_0}^{t_1}\operatorname{Tr}\mathbb{P}(\tau)d\tau}, \qquad \forall t_0, t \in (a, b)
```

> [!WARNING]
> **⟦T-L16P05⟧ Верхний предел интеграла в показателе напечатан как $`t_1`$, хотя в левой части и в кванторе стоит $`t`$; в итоговой формуле на доске ([слайд 11](#s11)) верхний предел — $`t`$. Записано как на слайде.**
>

---

<a id="s6"></a>

## Слайд 6 — Замечание и лемма 4.5.1

*PDF: страница 6 файла `Lec16.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Раздел: Гл. 3 (так в шапке) / §5. Тип страницы: Наборный слайд, 6 / 7.*

**Замечание** Рассмотрим определитель

```math
\Delta(t) = \begin{vmatrix} a_{11}(t) & \dots & a_{1n}(t)\\ \dots & \dots & \dots\\ a_{n1}(t) & \dots & a_{nn}(t) \end{vmatrix}
```

**Лемма 4.5.1**

```math
\frac{d}{dt}\Delta(t) = \begin{vmatrix} \dot a_{11}(t) & \dots & \dot a_{1n}(t)\\ \dots & \dots & \dots\\ a_{n1}(t) & \dots & a_{nn}(t) \end{vmatrix} + \dots + \begin{vmatrix} a_{11}(t) & \dots & a_{1n}(t)\\ \dots & \dots & \dots\\ \dot a_{n1}(t) & \dots & \dot a_{nn}(t) \end{vmatrix}
```

---

<a id="s7"></a>

## Слайд 7 — Доказательство леммы 4.5.1; начало доказательства теоремы 4.5.1

*PDF: страница 7 файла `Lec16.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Тип страницы: Рукописная доска.*

Доказательство (леммы 4.5.1)

```math
\Delta(t) = \sum_{i_1\dots i_n} (-1)^{\sigma(i_1\dots i_n)}\, a_{1i_1}a_{2i_2}\dots a_{ni_n},
```

здесь $`\sigma`$ — четность перестановки

Тогда

```math
\dot\Delta(t) = \sum_{i_1\dots i_n} (-1)^{\sigma(i_1\dots i_n)}\bigl[\dot a_{1i_1}a_{2i_2}\dots a_{ni_n} +
```

```math
+ a_{1i_1}\dot a_{2i_2}\dots a_{ni_n} + \dots + a_{1i_1}a_{2i_2}\dots\dot a_{ni_n}\bigr] \qquad ∎
```

Доказательство (теоремы 4.5.1)

Будем далее в доказательстве опускать аргументы

Рассмотрим $`\varphi_1 = \begin{pmatrix}\varphi_{11}\\ \varphi_{21}\\ \vdots\\ \varphi_{n1}\end{pmatrix}, \dots, \varphi_n = \begin{pmatrix}\varphi_{1n}\\ \varphi_{2n}\\ \vdots\\ \varphi_{nn}\end{pmatrix} \Rightarrow`$

---

<a id="s8"></a>

## Слайд 8 — Доказательство теоремы 4.5.1: производная W

*PDF: страница 8 файла `Lec16.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Тип страницы: Рукописная доска.*

```math
W(t) = \det(\varphi_1 \dots \varphi_n)
```

```math
\frac{dW}{dt} \underset{\text{лемма 4.5.1}}{=} \begin{vmatrix} \dot\varphi_{11} & \dots & \dot\varphi_{1n}\\ \varphi_{21} & \dots & \varphi_{2n}\\ \dots & \dots & \dots\\ \varphi_{n1} & \dots & \varphi_{nn} \end{vmatrix} + \begin{vmatrix} \varphi_{11} & \dots & \varphi_{1n}\\ \dot\varphi_{21} & \dots & \dot\varphi_{2n}\\ \dots & \dots & \dots\\ \varphi_{n1} & \dots & \varphi_{nn} \end{vmatrix} + \dots + \begin{vmatrix} \varphi_{11} & \dots & \varphi_{1n}\\ \varphi_{21} & \dots & \varphi_{2n}\\ \dots & \dots & \dots\\ \dot\varphi_{n1} & \dots & \dot\varphi_{nn} \end{vmatrix}
```

```math
\underbrace{\frac{d}{dt}\varphi_1}_{\shortparallel\ \mathbb{P}\cdot\varphi_1} = \frac{d}{dt}\begin{pmatrix}\varphi_{11}\\ \varphi_{21}\\ \vdots\\ \varphi_{n1}\end{pmatrix}
```

```math
\mathbb{P}\cdot\varphi_1 = \begin{pmatrix} p_{11} & \dots & p_{1n}\\ p_{21} & \dots & p_{2n}\\ \dots & \dots & \dots\\ p_{n1} & \dots & p_{nn} \end{pmatrix}\begin{pmatrix}\varphi_{11}\\ \varphi_{21}\\ \vdots\\ \varphi_{n1}\end{pmatrix} = \begin{pmatrix} p_{11}\varphi_{11} + p_{12}\varphi_{21} + \dots + p_{1n}\varphi_{n1}\\ p_{21}\varphi_{11} + p_{22}\varphi_{21} + \dots + p_{2n}\varphi_{n1}\\ \dots\dots\dots\dots\\ p_{n1}\varphi_{11} + p_{n2}\varphi_{21} + \dots + p_{nn}\varphi_{n1} \end{pmatrix}
```

(первая строка результата выделена зелёным; ниже зелёным: $`\frac{d}{dt}\varphi_2`$, $`\frac{d}{dt}\varphi_3`$, …, $`\frac{d}{dt}\varphi_n`$)

---

<a id="s9"></a>

## Слайд 9 — Доказательство теоремы 4.5.1: преобразование первого определителя

*PDF: страница 9 файла `Lec16.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Тип страницы: Рукописная доска.*

```math
\begin{vmatrix} \dot\varphi_{11} & \dot\varphi_{12} & \dots & \dot\varphi_{1n}\\ \varphi_{21} & \varphi_{22} & \dots & \varphi_{2n}\\ \dots & \dots & \dots & \dots\\ \varphi_{n1} & \varphi_{n2} & \dots & \varphi_{nn} \end{vmatrix} = \begin{vmatrix} p_{11}\varphi_{11} + p_{12}\varphi_{21} + \dots + p_{1n}\varphi_{n1} & \dot\varphi_{12} & \dots & \dot\varphi_{1n}\\ \varphi_{21} & \varphi_{22} & \dots & \varphi_{2n}\\ \dots & \dots & \dots & \dots\\ \varphi_{n1} & \varphi_{n2} & \dots & \varphi_{nn} \end{vmatrix} \begin{matrix} \\ \cdot(-p_{12})\\ \dots\\ \cdot(-p_{1n}) \end{matrix}
```

(стрелками: $`\dot\varphi_{12} = p_{11}\varphi_{12} + p_{12}\varphi_{22} + \dots + p_{1n}\varphi_{n2}`$; $`\dot\varphi_{1n} = p_{11}\varphi_{1n} + p_{12}\varphi_{2n} + \dots + p_{1n}\varphi_{nn}`$)

Домножим 2 строку на $`(-p_{12})`$, …, $`n`$-ю строку на $`(-p_n)`$ и прибавляем все к первой строке

$`\Rightarrow`$ определитель не изменится!

$`\Rightarrow`$

> [!WARNING]
> **⟦T-L16P09⟧ В тексте «$`n`$-ю строку на $`(-p_n)`$», а справа от определителя у $`n`$-й строки стоит множитель $`(-p_{1n})`$. По смыслу — $`(-p_{1n})`$. Записано как на доске.**
>

---

<a id="s10"></a>

## Слайд 10 — Доказательство теоремы 4.5.1: dW/dt = Sp P · W

*PDF: страница 10 файла `Lec16.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Тип страницы: Рукописная доска.*

```math
\Rightarrow \begin{vmatrix} p_{11}\varphi_{11} & p_{11}\varphi_{12} & \dots & p_{11}\varphi_{1n}\\ \varphi_{21} & \varphi_{22} & \dots & \varphi_{2n}\\ \vdots & & & \vdots\\ \varphi_{n1} & \varphi_{n2} & \dots & \varphi_{nn} \end{vmatrix} = p_{11}W(t)
```

Итак, мы получили, что

```math
\begin{vmatrix} \dot\varphi_{11} & \dot\varphi_{12} & \dots & \dot\varphi_{1n}\\ \varphi_{21} & \varphi_{22} & \dots & \varphi_{2n}\\ \dots & \dots & \dots & \dots\\ \varphi_{n1} & \varphi_{n2} & \dots & \varphi_{nn} \end{vmatrix} = p_{11}W(t)
```

С оставшимися определителями поступим аналогично

```math
\Rightarrow \frac{dW}{dt} = p_{11}W + p_{22}W + \dots + p_{nn}W = (\operatorname{Sp}\mathbb{P}(t))\,W
```

```math
\Downarrow
```

```math
\frac{dW}{W} = \operatorname{Sp}\mathbb{P}\cdot dt \Rightarrow W(t) = C\,e^{\int_{t_0}^{t}\operatorname{Sp}\mathbb{P}(\tau)d\tau}
```

---

<a id="s11"></a>

## Слайд 11 — Окончание доказательства; замечания

*PDF: страница 11 файла `Lec16.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Тип страницы: Рукописная доска.*

Пусть $`t = t_0 \Rightarrow W(t_0) = C \Rightarrow`$

```math
\Rightarrow W(t) = W(t_0)\,e^{\int_{t_0}^{t}\operatorname{Sp}\mathbb{P}(\tau)d\tau}
```

**Замечание** Если $`\varphi_1, \dots, \varphi_n`$ линейно зависимы, то

```math
\exists\, t_0 :\ W(t_0) = 0 \;\Leftrightarrow\; W(t) = 0
```

**Замечание** Рассмотрим частный случай формулы Остроградского-Лиувилля (т.е. рассмотрим ОЛДУ-$`n`$)

```math
x^{(n)} + p_1(t)x^{(n-1)} + \dots + p_n(t)x = 0, \qquad x = x(t) \in \mathbb{R},
```

> [!NOTE]
> **Переход $`\dfrac{dW}{W} = \operatorname{Sp}\mathbb{P}\,dt`$ на [слайде 10](#s10) предполагает деление на $`W`$; случай $`W \equiv 0`$ отдельно разобран только в замечании выше.**
>

---

<a id="s12"></a>

## Слайд 12 — Частный случай для ОЛДУ-n: сведение к системе

*PDF: страница 12 файла `Lec16.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Тип страницы: Рукописная доска.*

$`p_1(t), \dots, p_n(t) \in C(a,b)`$

Превратим ОЛДУ-$`n`$ в систему

```math
\begin{cases}
\dot y_1 = y_2\\
\dot y_2 = y_3\\
\quad\vdots\\
\dot y_{n-1} = y_n\\
\dot y_n = -p_1(t)y_n - \dots - p_n(t)y_1
\end{cases}
```

```math
x(t) - \text{решение ОЛДУ-}n \;\Leftrightarrow\; \left.\begin{array}{l} y_1(t) = x(t)\\ y_2(t) = \dot x(t)\\ \quad\vdots\\ y_n(t) = x^{(n-1)}(t) \end{array}\right\} - \text{решение системы}
```

Пусть $`\varphi_1(t), \dots, \varphi_n(t)`$ — решения уравнения

---

<a id="s13"></a>

## Слайд 13 — Частный случай для ОЛДУ-n: формула Лиувилля

*PDF: страница 13 файла `Lec16.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Тип страницы: Рукописная доска.*

```math
W_{\text{ур-ия}}(t) = \det\begin{pmatrix} \varphi_1 & \varphi_2 & \dots & \varphi_n\\ \dot\varphi_1 & \dot\varphi_2 & \dots & \dot\varphi_n\\ \dots & \dots & \dots & \dots\\ \varphi_1^{(n-1)} & \varphi_2^{(n-1)} & \dots & \varphi_n^{(n-1)} \end{pmatrix}
```

Положим $`\tilde\varphi_i = \begin{pmatrix}\varphi_i\\ \dot\varphi_i\\ \vdots\\ \varphi_i^{(n-1)}\end{pmatrix} \Rightarrow W_{\text{системы}}(t) = \det(\tilde\varphi_1 \dots \tilde\varphi_n)`$

По формуле Остроградского-Лиувилля получим для ОЛДУ-$`n`$, что

```math
W_{\text{ур-ия}}(t) = W_{\text{ур-ия}}(t_0)\,e^{-\int_{t_0}^{t}p_1(t)dt}, \quad \text{т.к.}
```

$`\Rightarrow`$

---

<a id="s14"></a>

## Слайд 14 — Частный случай (окончание); пример: система с постоянной матрицей

*PDF: страница 14 файла `Lec16.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Тип страницы: Рукописная доска.*

```math
y = \begin{pmatrix}y_1\\ y_2\\ \vdots\\ y_n\end{pmatrix} \qquad \frac{dy}{dt} = \mathbb{P}(t)y, \text{ где } \mathbb{P}(t) = \begin{pmatrix} 0 & 1 & 0 & \dots & 0\\ 0 & 0 & 1 & \dots & 0\\ \dots & \dots & \dots & \dots & \dots\\ 0 & 0 & 0 & \dots & 1\\ -p_n & -p_{n-1} & \dots & & -p_1 \end{pmatrix}
```

```math
\Rightarrow \operatorname{Sp}\mathbb{P}(t) = -p_1
```

**Пример**

```math
\begin{cases} \dot y_1 = y_1 + 2y_2 + e^t\\ \dot y_2 = 2y_1 + y_2 \end{cases}
\qquad \mathbb{P}(t) = \mathbb{A} = \begin{pmatrix}1 & 2\\ 2 & 1\end{pmatrix}, \quad \mathbb{Q}(t) = \begin{pmatrix}e^t\\ 0\end{pmatrix}
```

```math
\det(\mathbb{A} - \lambda E) = 0 \qquad \begin{vmatrix} 1-\lambda & 2\\ 2 & 1-\lambda \end{vmatrix} = (1-\lambda)^2 - 4 = 0
```

```math
(1-\lambda)^2 = 4 \to 1-\lambda = \pm 2 \Rightarrow \lambda_1 = 3, \quad \lambda_2 = -1
```

---

<a id="s15"></a>

## Слайд 15 — Пример: собственные векторы, Φ и Φ⁻¹

*PDF: страница 15 файла `Lec16.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Тип страницы: Рукописная доска.*

```math
(\mathbb{A} - \lambda E)\begin{pmatrix}y_1\\ y_2\end{pmatrix} = 0
```

$`\boxed{\lambda = 3}`$ $`\quad \begin{pmatrix}-2 & 2\\ 2 & -2\end{pmatrix}\begin{pmatrix}y_1\\ y_2\end{pmatrix} = \begin{pmatrix}0\\ 0\end{pmatrix}`$ $`\quad y_1 = y_2 \Rightarrow \gamma_1 = \begin{pmatrix}1\\ 1\end{pmatrix}`$

$`\boxed{\lambda = -1}`$ $`\quad \begin{pmatrix}2 & 2\\ 2 & 2\end{pmatrix}\begin{pmatrix}y_1\\ y_2\end{pmatrix} = \begin{pmatrix}0\\ 0\end{pmatrix}`$ $`\quad y_1 = -y_2 \Rightarrow \gamma_2 = \begin{pmatrix}-1\\ 1\end{pmatrix}`$

```math
\Phi(t) = \left(\gamma_1e^{3t}\ \ \gamma_2e^{-t}\right) = \begin{pmatrix} e^{3t} & -e^{-t}\\ e^{3t} & e^{-t} \end{pmatrix}
```

```math
\Phi^{-1}(t) = \frac12\begin{pmatrix} e^{-3t} & e^{-3t}\\ -e^{t} & e^{t} \end{pmatrix}
```

```math
\varphi = \Phi\cdot\int\Phi^{-1}\cdot\mathbb{Q}\,dt \Rightarrow
```

---

<a id="s16"></a>

## Слайд 16 — Пример: частное и общее решение

*PDF: страница 16 файла `Lec16.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Тип страницы: Рукописная доска.*

```math
\Phi^{-1}\cdot\mathbb{Q} = \frac12\begin{pmatrix} e^{-3t} & e^{-3t}\\ -e^{t} & e^{t} \end{pmatrix}\cdot\begin{pmatrix}e^t\\ 0\end{pmatrix} = \frac12\begin{pmatrix} e^{-2t}\\ -e^{2t} \end{pmatrix}
```

```math
\int\Phi^{-1}\mathbb{Q}\,dt = \frac12\begin{pmatrix} \int e^{-2t}dt\\ -\int e^{2t}dt \end{pmatrix} = -\frac14\begin{pmatrix} e^{-2t}\\ e^{2t} \end{pmatrix}
```

```math
\Rightarrow \varphi(t) = \Phi\cdot\left(-\frac14\right)\begin{pmatrix}e^{-2t}\\ e^{2t}\end{pmatrix} = \left(-\frac14\right)\begin{pmatrix} e^{3t} & -e^{-t}\\ e^{3t} & e^{-t} \end{pmatrix}\begin{pmatrix}e^{-2t}\\ e^{2t}\end{pmatrix} =
```

```math
= \left(-\frac14\right)\begin{pmatrix} e^t - e^t\\ e^t + e^t \end{pmatrix} = -\frac14\begin{pmatrix}0\\ 2e^t\end{pmatrix} = -\frac12\begin{pmatrix}0\\ e^t\end{pmatrix}
```

```math
y(t) = \Phi\cdot C + \varphi(t) = c_1\begin{pmatrix}e^{3t}\\ e^{3t}\end{pmatrix} + c_2\begin{pmatrix}-e^{-t}\\ e^{-t}\end{pmatrix} - \frac12\begin{pmatrix}0\\ e^t\end{pmatrix}
```

---

<a id="s17"></a>

## Слайд 17 — The last but not least

*PDF: страница 17 файла `Lec16.pdf` — PDF хранятся локально и не входят в репозиторий.*

*Раздел: Гл. 3 (так в шапке) / §5. Тип страницы: Наборный слайд, 7 / 7 (шуточный слайд).*

```math
y = \frac{\ln\left(\frac{x}{m} - sa\right)}{r^2}
```

```math
yr^2 = \ln\left(\frac{x}{m} - sa\right)
```

```math
e^{yr^2} = \frac{x}{m} - sa
```

```math
me^{yr^2} = x - sam
```

```math
\boxed{me^{rry} = x - mas}
```
