---
title: "Лекция 15"
lecture: 15
date: 2025-12-11
source: "[[Lec15.pdf]]"
pdf_pages: 35
printed_slides: 23
type: конспект-источник
stage: 1
tags: [диффуры, лекция, источник, часть-2]
---

# Лекция 15 — Линейные системы ДУ: существование и единственность, однородные системы, фундаментальная матрица, неоднородные системы, методы Лагранжа и Эйлера

> [!info] Источник и нумерация
> Файл `Источники/PDF/Lec15.pdf` (исходное имя `ode25_26_lecture_15_notes.pdf`), **35 страниц PDF**. Нумерация `## Слайд N` и `^sN` — по физическим страницам PDF; они же используются в `#page=N`.
> Наборных слайдов 23 (счётчик `k / 23`), рукописных досок 12 (страницы 9, 12–14, 17, 19, 21, 22, 25, 27, 28, 34).
> Дата на титуле: 11 декабря 2025 — **та же, что у лекции 14**; цитата дня тоже совпадает — ⟦S-L15P01⟧. См. также [[Источники/MANIFEST|MANIFEST]] и [[ISSUES]].

---

## Слайд 1 — Дифференциальные уравнения ^s1

![[Lec15.pdf#page=1&height=400]]

*Тип страницы: Наборный слайд (титул), 1 / 23.*

Дифференциальные уравнения. лекция 15. 11 декабря 2025. © Д.Е. Апушкинская (РУДН).

---

## Слайд 2 — Цитата дня: ^s2

![[Lec15.pdf#page=2&height=400]]

*Тип страницы: Наборный слайд, 2 / 23. Та же картинка, что на [[Lec14#^s2|Lec14, слайд 2]] (декоративная, не извлекалась):* «Жизнь у нас интересная, но нервная. Поэтому мы весёлые, но злые.»

---

## Слайд 3 — Цель лекции: ^s3

![[Lec15.pdf#page=3&height=400]]

*Тип страницы: Наборный слайд, 3 / 23.*

- Приведем ряд утверждений о линейной однородной системе и фундаментальной матрице.
- Докажем теорему об общем решении линейной однородной системы.
- Приведем утверждение об общем виде фундаментальной матрицы.
- Докажем теорему об общем решении линейной неоднородной системы.
- Разберем методы Лагранжа и Эйлера для линейных неоднородных систем.

---

## Слайд 4 — Гл. 4. Линейные системы ДУ ^s4

![[Lec15.pdf#page=4&height=400]]

*Тип страницы: Наборный слайд (заголовок главы), 4 / 23.*

Гл. 4. Линейные системы ДУ

---

## Слайд 5 — §1. Существование и единственность ^s5

![[Lec15.pdf#page=5&height=400]]

*Раздел: Гл. 4. Линейные системы ДУ / §1. Существование и единственность. Тип страницы: Наборный слайд, 5 / 23.*

$$
\begin{aligned}
\frac{dx_1}{dt} &= p_{11}(t)x_1 + p_{12}(t)x_2 + \dots + p_{1n}(t)x_n + q_1(t)\\
\frac{dx_2}{dt} &= p_{21}(t)x_1 + p_{22}(t)x_2 + \dots + p_{2n}(t)x_n + q_2(t)\\
&\dots\dots\dots\dots\dots\dots\dots\dots\dots\dots\dots\dots\\
\frac{dx_n}{dt} &= p_{n1}(t)x_1 + p_{n2}(t)x_2 + \dots + p_{nn}(t)x_n + q_n(t)
\end{aligned}
$$

$x_1, \dots, x_n$ - независимые функции
$p_{11}, \dots, p_{nn}, q_1, \dots, q_n \in C[a, b]$ - заданные функции.

Это *линейная система* дифференциальных уравнений.

> [!warning] ⟦A-L15P05⟧ «$x_1,\dots,x_n$ - независимые функции» — по смыслу, вероятно, «неизвестные функции» (в противоположность «заданным» $p_{ij}, q_i$). Записано как на слайде.

---

## Слайд 6 — Векторная запись линейной системы ^s6

![[Lec15.pdf#page=6&height=400]]

*Раздел: Гл. 4 / §1. Тип страницы: Наборный слайд, 6 / 23.*

$$
\mathbb{P}(t) = \begin{pmatrix} p_{11}(t) & \dots & p_{1n}(t)\\ \dots & \dots & \dots\\ p_{n1}(t) & \dots & p_{nn}(t) \end{pmatrix}
$$

$$
Q(t) = \begin{pmatrix} q_1\\ \vdots\\ q_n \end{pmatrix}, \qquad x(t) = \begin{pmatrix} x_1\\ \vdots\\ x_n \end{pmatrix}
$$

$$
\frac{dx}{dt} = \mathbb{P}(t)x + Q(t) =: f(t, x)
$$

---

## Слайд 7 — Теорема существования и единственности ^s7

![[Lec15.pdf#page=7&height=400]]

*Раздел: Гл. 4 / §1. Тип страницы: Наборный слайд, 7 / 23.*

**Теорема 4.1.1** Пусть $\mathbb{P}(t), Q(t) \in C[a, b]$. Тогда

1. $\forall (t_0, x_0) \in (a, b) \times \mathbb{R}^n$ существует решение задачи Коши.
2. $G = (a, b) \times \mathbb{R}^n$ - область единственности.
3. Любое полное решение определено на $(a, b)$.

**Следствие** Пусть $\varphi_1$, $\varphi_2$ - решения линейной системы на $(a, b)$ и пусть существует $t_0 \in (a, b)$ такое, что $\varphi_1(t_0) = \varphi_2(t_0)$.
Тогда $\varphi_1 \equiv \varphi_2$ на $(a, b)$.

---

## Слайд 8 — §2. Линейные однородные системы ^s8

![[Lec15.pdf#page=8&height=400]]

*Раздел: Гл. 4 / §2. Линейные однородные системы. Тип страницы: Наборный слайд, 8 / 23.*

Наша система однородна, если $Q(t) \equiv 0$, т.е.

$$
\frac{dx}{dt} = \mathbb{P}(t)x, \qquad x \in \mathbb{R}^n, \quad \mathbb{P} \in C([a, b]).
$$

**Теорема 4.2.1** Множество решений линейной однородной системы образует линейное пространство.

---

## Слайд 9 — Доказательство теоремы 4.2.1 ^s9

![[Lec15.pdf#page=9&height=400]]

*Тип страницы: Рукописная доска.*

Доказательство (теорема 4.2.1):

① $x(t)$ — решение линейной однородной системы $\dfrac{dx}{dt} = \mathbb{P}(t)x$, $\quad x = \begin{pmatrix}x_1\\ \vdots\\ x_n\end{pmatrix}$, $\quad \alpha \in \mathbb{R}^1$

$$
\frac{d(\alpha x)}{dt} = \alpha\frac{dx}{dt} = \alpha(\mathbb{P}(t)x) = \mathbb{P}(t)(\alpha x) \Rightarrow
$$

$\Rightarrow (\alpha x)$ — решение

② $x_1, x_2$ — решения линейной однородной системы, т.е. $\dfrac{dx_1}{dt} = \mathbb{P}(t)x_1$, $\quad \dfrac{dx_2}{dt} = \mathbb{P}(t)x_2$

$$
\Rightarrow \frac{d(x_1+x_2)}{dt} = \frac{dx_1}{dt} + \frac{dx_2}{dt} = \mathbb{P}(t)x_1 + \mathbb{P}(t)x_2 =
$$

$$
= \mathbb{P}(t)[x_1 + x_2] \Rightarrow (x_1+x_2) \text{ — решение} \qquad ∎
$$

---

## Слайд 10 — Линейная независимость решений ^s10

![[Lec15.pdf#page=10&height=400]]

*Раздел: Гл. 4 / §2. Тип страницы: Наборный слайд, 9 / 23.*

**Определение 4.2.1** Вектор-функции $x_1(t), \dots, x_m(t)$ называются *линейно-зависимыми* на $(a, b)$, если $\exists\, c_1, \dots, c_m \in \mathbb{R}$ такие, что

$$
c_1x_1(t) + \dots + c_mx_m(t) \equiv 0 \quad \forall t \in (a, b),
$$

$$
|c_1| + \dots + |c_m| \neq 0.
$$

Вектор-функции $x_1(t), \dots, x_m(t)$ называются *линейно-независимыми* на $(a, b)$, если они не линейно-зависимы.

---

## Слайд 11 — Определитель W(t) и теорема 4.2.2 ^s11

![[Lec15.pdf#page=11&height=400]]

*Раздел: Гл. 4 / §2. Тип страницы: Наборный слайд, 10 / 23.*

**Определение 4.2.2** Пусть $x_1(t), \dots, x_n(t)$ - решения линейной однородной системы в $\mathbb{R}^n$.

$$
W(t) := \det(x_1(t), \dots, x_n(t)).
$$

**Теорема 4.2.2** Следующие три утверждения эквивалентны.

1. $x_1(t), \dots, x_n(t)$ линейно-зависимы на $(a, b)$;
2. $W(t) \equiv 0$ $\quad\forall t \in (a, b)$;
3. $\exists\, t_0 \in (a, b)$ такое, что $W(t_0) = 0$.

---

## Слайд 12 — Замечание: вронскиан уравнения и определитель системы ^s12

![[Lec15.pdf#page=12&height=400]]

*Тип страницы: Рукописная доска (разделена вертикальной чертой на две половины).*

**Замечание**

*Слева:* $x^{(n)} + p_1(t)x^{(n-1)} + \dots + p_n(t)x = 0$

$$
\mathcal{W}(t) = \begin{vmatrix} x_1(t) & x_2(t) & \dots & x_n(t)\\ x_1'(t) & x_2'(t) & \dots & x_n'(t)\\ \dots & \dots & \dots & \dots\\ x_1^{(n-1)}(t) & x_2^{(n-1)}(t) & \dots & x_n^{(n-1)}(t) \end{vmatrix}
$$

Вронскиан

*Справа:* $\dfrac{dx}{dt} = \mathbb{P}(t)x$, $\quad x = x(t) \in \mathbb{R}^n$

$$
W(t) = |x_1(t)\ x_2(t) \dots x_n(t)| = \left| \begin{pmatrix} x_{11}(t)\\ x_{12}(t)\\ \vdots\\ x_{1n}(t) \end{pmatrix} \begin{pmatrix} x_{21}(t)\\ x_{22}(t)\\ \vdots\\ x_{2n}(t) \end{pmatrix} \dots \begin{pmatrix} x_{n1}(t)\\ x_{n2}(t)\\ \vdots\\ x_{nn}(t) \end{pmatrix} \right|
$$

*Внизу, в красной рамке:* **Не путать!!!**

---

## Слайд 13 — Доказательство теоремы 4.2.2 (начало) ^s13

![[Lec15.pdf#page=13&height=400]]

*Тип страницы: Рукописная доска.*

Доказательство (теоремы 4.2.2)

*Схема в правом верхнем углу: ① ⇒ ② ⇒ ③ ⇒ ①; у стрелки ② ⇒ ③ подпись «очевидно».*

① $\Rightarrow$ ②

$x_1(t), \dots, x_n(t)$ — линейно зависимы $\Rightarrow$
$\Rightarrow \exists\, C_1, C_2, \dots, C_n :\ |C_1| + |C_2| + \dots + |C_n| \neq 0$

$$
c_1x_1(t) + \dots + c_nx_n(t) = 0
$$

$\Updownarrow$

$x(t)\cdot C = 0$, где $x(t) = \begin{pmatrix}x_1\\ x_2\\ \vdots\\ x_n\end{pmatrix}$, $\quad C = \begin{pmatrix}c_1\\ c_2\\ \vdots\\ c_n\end{pmatrix}$

$\Rightarrow \det x(t) = W(t) = 0$

③ $\Rightarrow$ ① $\quad \exists\, t_0 \in (a,b) :\ W(t_0) = 0$

$\Downarrow$

> [!warning] ⟦A-L15P13⟧ Здесь и на [[Lec15#^s14|слайде 14]] матрица со столбцами $x_1(t),\dots,x_n(t)$ обозначена той же буквой $x(t)$ и записана как столбец $(x_1,\dots,x_n)^T$; по смыслу (так как берётся $\det x(t)$) — это матрица $(x_1(t)\ \dots\ x_n(t))$. Записано как на доске.

---

## Слайд 14 — Доказательство теоремы 4.2.2 (окончание) ^s14

![[Lec15.pdf#page=14&height=400]]

*Тип страницы: Рукописная доска.*

рассмотрим $x(t_0)\cdot C = 0$, $\quad x(t_0) = \begin{pmatrix}x_1(t_0)\\ \vdots\\ x_n(t_0)\end{pmatrix}$, $\quad C = \begin{pmatrix}c_1\\ \vdots\\ c_n\end{pmatrix} \in \mathbb{R}^n$

$$
\det x(t_0) = W(t_0) = 0 \Rightarrow \exists\, C^* = \begin{pmatrix}c_1^*\\ \vdots\\ c_n^*\end{pmatrix} \neq 0 :
$$

$$
x(t_0)\cdot C^* = 0
$$

Но! $\quad x(t_0)\cdot C^* = c_1^*\cdot x_1(t_0) + c_2^*x_2(t_0) + \dots + c_n^*x_n(t_0) = 0$, $\quad C^* \neq \begin{pmatrix}0\\ \vdots\\ 0\end{pmatrix}$

$\Rightarrow x_1(t), x_2(t), \dots, x_n(t)$ линейно зависимы ∎

> [!warning] ⟦M-L15P14⟧ Переход от $c_1^*x_1(t_0)+\dots+c_n^*x_n(t_0)=0$ (в одной точке $t_0$) к линейной зависимости на всём $(a,b)$ на доске не обоснован: для решения $c_1^*x_1(t)+\dots+c_n^*x_n(t)$ нужно сослаться на единственность (следствие теоремы 4.1.1, [[Lec15#^s7|слайд 7]]), как это сделано для уравнений порядка $n$ ([[Lec12#^s12|Lec12, слайд 12]]). Записано как на доске; см. [[Экзамен/Пробелы|Пробелы]].

---

## Слайд 15 — Следствие теоремы 4.2.2 ^s15

![[Lec15.pdf#page=15&height=400]]

*Раздел: Гл. 4 / §2. Тип страницы: Наборный слайд, 11 / 23.*

**Следствие** Следующие три утверждения эквивалентны.

1. $x_1(t), \dots, x_n(t)$ линейно-независимы на $(a, b)$;
2. $W(t) \neq 0$ $\quad\forall t \in (a, b)$;
3. $\exists\, t_0 \in (a, b)$ такое, что $W(t_0) \neq 0$.

---

## Слайд 16 — Фундаментальная матрица ^s16

![[Lec15.pdf#page=16&height=400]]

*Раздел: Гл. 4 / §2. Тип страницы: Наборный слайд, 12 / 23.*

**Определение 4.2.3** Пусть $x_1(t), \dots, x_n(t)$ - линейно-независимые решения линейной однородной системы в $\mathbb{R}^n$. Матрица

$$
\Phi(t) = (x_1(t) \dots x_n(t))
$$

называется *фундаментальной матрицей*.

**Теорема 4.2.3** Фундаментальная матрица существует.

---

## Слайд 17 — Доказательство теоремы 4.2.3 ^s17

![[Lec15.pdf#page=17&height=400]]

*Тип страницы: Рукописная доска.*

Доказательство (теорема 4.2.3)

Рассмотрим $e_i = \begin{pmatrix}0\\ \vdots\\ 1\\ \vdots\\ 0\end{pmatrix} \to i$, $\quad 1 \le i \le n$

фиксируем $t_0 \in (a,b)$

По теореме существования решения з. Коши с н.д. $(t_0, e_i)$

$\Rightarrow \exists\, x_i(t) :\ x_i(t_0) = e_i$ *(обведено)*

Составим матрицу

$$
\Phi(t) = (x_1(t)\ x_2(t)\ \dots\ x_n(t))
$$

$$
\det\Phi(t_0) = W(t_0) = \det(e_1\ e_2 \dots e_n) = \det E = 1 \neq 0
$$

$\Rightarrow x_1(t), x_2(t), \dots, x_n(t)$ — линейно-независимы $\Rightarrow$
$\Rightarrow \Phi(t)$ — фундаментальная матрица ∎

---

## Слайд 18 — Общее решение линейной однородной системы ^s18

![[Lec15.pdf#page=18&height=400]]

*Раздел: Гл. 4 / §2. Тип страницы: Наборный слайд, 13 / 23.*

**Теорема 4.2.4** Пусть $\Phi(t)$ - фундаментальная матрица.

Для любого решения $x(t)$ линейной однородной системы $\exists$ единственный вектор $c \in \mathbb{R}^n$ такой, что

$$
x(t) = \Phi(t)\cdot c.
$$

---

## Слайд 19 — Доказательство теоремы 4.2.4 ^s19

![[Lec15.pdf#page=19&height=400]]

*Тип страницы: Рукописная доска.*

Доказательство (теорема 4.2.4):

Пусть $x(t)$ некое решение линейной однородной системы и пусть $t_0 \in (a,b)$

Рассмотрим линейную алгебраическую систему

$$
\Phi(t_0)\cdot C = x(t_0)
$$

$\det\Phi(t_0) = W(t_0) \neq 0 \Rightarrow \exists!$ решение $C^* \in \mathbb{R}^n$:

$$
\Phi(t_0)\cdot C^* = x(t_0)
$$

Рассмотрим $\varphi(t) = \Phi(t)\cdot C^*$

$$
\left.\begin{array}{l} \varphi(t_0) = \Phi(t_0)\cdot C^* = x(t_0)\\ \varphi(t) \text{ — решение линейной однородной системы} \end{array}\right\} \Rightarrow \text{В силу единственности } \varphi(t) \equiv x(t)\ \forall t \qquad ∎
$$

---

## Слайд 20 — Общий вид фундаментальной матрицы ^s20

![[Lec15.pdf#page=20&height=400]]

*Раздел: Гл. 4 / §2. Тип страницы: Наборный слайд, 14 / 23.*

**Теорема 4.2.5** Пусть $\Phi(t)$ - фундаментальная матрица.

Множество всех фундаментальных матриц совпадает со множеством матриц вида

$$
\{\Phi(t)\mathbb{A} : \mathbb{A} - \text{постоянная матрица размера} (n \times n), \det\mathbb{A} \neq 0\}
$$

---

## Слайд 21 — Доказательство теоремы 4.2.5 (начало) ^s21

![[Lec15.pdf#page=21&height=400]]

*Тип страницы: Рукописная доска.*

Доказательство (теорема 4.2.5):

① Пусть $\Phi_1(t)$ еще одна фундаментальная матрица

$$
\Phi_1(t) = (\varphi_1\ \varphi_2\ \dots\ \varphi_n)
$$

*(подпись красным:)* столбцы $\Phi_1$ — решения системы

По теореме 4.2.4 $\exists\, c_1, c_2, \dots c_n \in \mathbb{R}^n$ такие, что

$$
\varphi_1 = \Phi c_1, \quad \varphi_2 = \Phi c_2, \quad \dots, \quad \varphi_n = \Phi c_n
$$

Но тогда

$$
\Phi_1 = (\Phi c_1\ \ \Phi c_2\ \dots\ \Phi c_n) = \Phi\cdot\tilde C
$$

$$
\underbrace{\det\Phi_1}_{\neq 0} = \underbrace{\det\Phi}_{\neq 0}\cdot\det\tilde C \Rightarrow \det\tilde C \neq 0
$$

---

## Слайд 22 — Доказательство теоремы 4.2.5 (окончание) ^s22

![[Lec15.pdf#page=22&height=400]]

*Тип страницы: Рукописная доска.*

$\Rightarrow$ получим, что любая фундаментальная матрица $\Phi_1$ представима в виде

$$
\Phi_1 = \Phi\cdot\tilde C
$$

② Наоборот: рассмотрим матрицу $\Phi(t)\cdot\mathbb{A}$, где $\det\mathbb{A} \neq 0$, $\mathbb{A}$ — постоянная $(n\times n)$ матрица

$\Rightarrow$ Каждый столбец из $\Phi(t)\cdot\mathbb{A}$ является линейной комбинацией решений

$$
\det(\Phi\mathbb{A}) = \underbrace{\det\Phi}_{\neq 0}\cdot\underbrace{\det\mathbb{A}}_{\neq 0} \Rightarrow
$$

$\Rightarrow \det(\Phi\mathbb{A}) \neq 0 \Rightarrow \Phi\mathbb{A}$ — фундаментальная матрица ∎

---

## Слайд 23 — Теорема 4.2.6 (с доказательством) ^s23

![[Lec15.pdf#page=23&height=400]]

*Раздел: Гл. 4 / §2. Тип страницы: Наборный слайд, 15 / 23, с рукописными вставками.*

*Рукописная вставка вверху:* $\dfrac{dx}{dt} = \mathbb{P}(t)x$, $\quad x = x(t) \in \mathbb{R}^n$

**Теорема 4.2.6** $\Phi$ - фундаментальная матрица $\quad\Rightarrow\quad \dfrac{d\Phi}{dt} = \mathbb{P}(t)\Phi$

*Рукописное доказательство на слайде:*

**Доказательство** Пусть $\Phi = (\varphi_1, \varphi_2, \dots, \varphi_n)$

$$
\frac{d\Phi}{dt} = \left(\frac{d\varphi_1}{dt}\ \ \frac{d\varphi_2}{dt}\ \dots\ \frac{d\varphi_n}{dt}\right) =
$$

$$
= (\mathbb{P}(t)\varphi_1\ \ \mathbb{P}(t)\varphi_2\ \dots\ \mathbb{P}(t)\varphi_n) = \mathbb{P}(t)\Phi \qquad ∎
$$

---

## Слайд 24 — §3. Линейные неоднородные системы ^s24

![[Lec15.pdf#page=24&height=400]]

*Раздел: Гл. 4 / §3. Линейные неоднородные системы. Тип страницы: Наборный слайд, 16 / 23.*

$$
\frac{dx}{dt} = \mathbb{P}(t)x + Q(t), \quad Q(t) \in \mathbb{R}^n, \qquad (4.3.1)
$$

$$
\frac{dx}{dt} = \mathbb{P}(t)x \qquad (4.3.2)
$$

**Теорема 4.3.1** Пусть $\varphi(t)$ - решение системы (4.3.1), а $\Phi(t)$ - фундаментальная матрица однородной системы (4.3.2).

Тогда для любого решения $x(t)$ системы (4.3.1) *найдется единственный* вектор $c \in \mathbb{R}^n$ такой, что

$$
x(t) = \Phi(t)c + \varphi(t).
$$

---

## Слайд 25 — Доказательство теоремы 4.3.1 ^s25

![[Lec15.pdf#page=25&height=400]]

*Тип страницы: Рукописная доска.*

Доказательство (теорема 4.3.1)

Пусть $x(t)$ — произвольное решение линейной неоднородной системы $\dfrac{dx}{dt} = \mathbb{P}(t)x + Q(t)$

и пусть $\varphi(t)$ — частное решение линейной неоднородной системы $\dfrac{dx}{dt} = \mathbb{P}(t)x + Q(t)$

$$
\left.\begin{array}{l} \dfrac{dx}{dt} = \mathbb{P}(t)x + Q(t)\\[2mm] \dfrac{d\varphi}{dt} = \mathbb{P}(t)\varphi + Q(t) \end{array}\right\} \Rightarrow \frac{d(x-\varphi)}{dt} = \mathbb{P}(t)\cdot(x-\varphi)
$$

$$
\Rightarrow \exists!\, c \in \mathbb{R}^n :\quad x - \varphi = \Phi(t)c \qquad ∎
$$

---

## Слайд 26 — Метод Лагранжа (метод вариации произвольной постоянной) ^s26

![[Lec15.pdf#page=26&height=400]]

*Раздел: Гл. 4 / §3. Тип страницы: Наборный слайд, 17 / 23, с рукописной вставкой (в зелёной рамке).*

Будем искать частное решение системы (4.3.1) в виде

$$
\varphi(t) = \Phi(t)\cdot\alpha(t), \qquad \alpha \in C^1([a, b]) - \text{вектор-функция},
$$

а $\Phi(t)$ - фундаментальная матрица системы (4.3.2).

$$
\mathbb{P}\varphi + Q = \frac{d\varphi}{dt} = \frac{d\Phi}{dt}\alpha + \Phi\frac{d\alpha}{dt} = \mathbb{P}\Phi\alpha + \Phi\frac{d\alpha}{dt} = \mathbb{P}\varphi + \Phi\frac{d\alpha}{dt}
$$

$$
\Phi\frac{d\alpha}{dt} = Q \qquad \text{\it (рукописно, в рамке:)}\ \Phi^{-1}\Bigl(\Phi\frac{d\alpha}{dt}\Bigr) = \Phi^{-1}Q
$$

$$
\det\Phi(t) \neq 0 \quad\Rightarrow\quad \exists\,\Phi^{-1}(t) \in C([a, b]) \quad\Rightarrow\quad \frac{d\alpha}{dt} = \Phi^{-1}Q
$$

$$
\alpha = \int\Phi^{-1}Q\,dt \quad\Rightarrow\quad \varphi = \Phi\int\Phi^{-1}Q\,dt
$$

---

## Слайд 27 — Пример: линейное ДУ 1-го порядка (n = 1) ^s27

![[Lec15.pdf#page=27&height=400]]

*Тип страницы: Рукописная доска.*

**Пример** Рассмотрим линейное ДУ 1-го порядка $(n = 1)$

$$
\begin{cases} \dfrac{dx}{dt} = p(t)x + q(t), \quad t \in (a,b), \quad x \in \mathbb{R}\\[2mm] \dfrac{dx}{dt} = p(t)x \end{cases}
$$

$$
\frac{dx}{dt} = p(t)x \Rightarrow \frac{dx}{x} = p(t)dt \Rightarrow \ln|x| = \int p(t)dt \Rightarrow
$$

$$
\Rightarrow x = e^{\int p(t)dt}
$$

$$
\Rightarrow \Phi(t) = e^{\int p(t)dt} - \text{„фундаментальная матрица“}
$$

(подпись: это решение отлично от нуля)

$$
\underset{\text{частное решение}}{\varphi(t)} = \Bigl[\Phi\int\Phi^{-1}Q\,dt\Bigr] = \underbrace{e^{\int p(t)dt}}_{\Phi}\Bigl(\int\underbrace{e^{-\int p(t)dt}}_{\Phi^{-1}}\cdot\underbrace{q(t)}_{Q}dt\Bigr)
$$

---

## Слайд 28 — Пример (окончание) ^s28

![[Lec15.pdf#page=28&height=400]]

*Тип страницы: Рукописная доска.*

$$
\Rightarrow x(t) = \bigl[\Phi(t)\cdot c + \varphi(t)\bigr] =
$$

$$
= e^{\int p(t)dt}\cdot c + e^{\int p(t)dt}\Bigl(\int e^{-\int p(t)dt}\cdot q(t)\,dt\Bigr) =
$$

$$
= e^{\int p(t)dt}\Bigl[c + \int e^{-\int p(t)dt}\cdot q(t)\,dt\Bigr]
$$

---

## Слайд 29 — §4. Метод Эйлера ^s29

![[Lec15.pdf#page=29&height=400]]

*Раздел: Гл. 4 / §4. Метод Эйлера. Тип страницы: Наборный слайд, 18 / 23, с рукописной пометкой «$\dfrac{dx}{dt} = \mathbb{A}\cdot x$» и выделением $x(t) = \gamma e^{\lambda t}$.*

Метод Эйлера - это метод построения $\Phi(t)$ в случае когда $\mathbb{P}(t) = \mathbb{A} = (a_{ij})$, $a_{ij} \in \mathbb{R}$, постоянная матрица размера $(n \times n)$.

Рассмотрим вектор $\gamma \in \mathbb{R}^n$, число $\lambda \in \mathbb{C}$ и функцию $x(t) = \gamma e^{\lambda t}$.

Возникает вопрос: при каких значениях $\gamma$ и $\lambda$ функция $x(t)$ является решением системы?

$$
\frac{d}{dt}\left(\gamma e^{\lambda t}\right) = \gamma\frac{d}{dt}e^{\lambda t} = \lambda\gamma e^{\lambda t} = \mathbb{A}\gamma e^{\lambda t}
$$

$$
\gamma e^{\lambda t} - \text{решение} \;\Leftrightarrow\; \mathbb{A}\gamma = \lambda\gamma
$$

Нас интересуют ненулевые решения, т.е. $\gamma \neq 0$.

- $\lambda$ - собственное число матрицы $\mathbb{A}$,
- $\gamma$ - собственный вектор, соответствующий $\lambda$

> [!warning] ⟦M-L15P29⟧ Здесь $\gamma \in \mathbb{R}^n$, хотя $\lambda \in \mathbb{C}$; на [[Lec15#^s32|слайде 32]] для комплексного $\lambda$ берётся сопряжённый вектор $\bar\gamma$, т.е. $\gamma$ фактически комплексный. Записано как на слайде.

---

## Слайд 30 — Уравнение для нахождения собственных чисел A ^s30

![[Lec15.pdf#page=30&height=400]]

*Раздел: Гл. 4 / §4. Тип страницы: Наборный слайд, 19 / 23.*

$$
\mathbb{A}\gamma = \lambda\gamma = \lambda\mathbb{E}\gamma
$$

$$
\Updownarrow
$$

$$
(\mathbb{A} - \lambda\mathbb{E})\,\gamma = 0, \text{ т.к. } \gamma \neq 0
$$

$$
\Updownarrow
$$

$$
\det(\mathbb{A} - \lambda\mathbb{E}) = 0
$$

- $n$ корней с учетом кратности.
- Корни могут быть как вещественными, так и комплексными.
- Комплексный корень всегда присутствует вместе со своим комплексно-сопряженным.

---

## Слайд 31 — 1. Все собственные числа матрицы A вещественные и простые ^s31

![[Lec15.pdf#page=31&height=400]]

*Раздел: Гл. 4 / §4. Тип страницы: Наборный слайд, 20 / 23.*

$\lambda_1, \dots, \lambda_n$ - собственные числа матрицы $\mathbb{A}$, $\forall i, j$ $\lambda_i \in \mathbb{R}$, $\lambda_i \neq \lambda_j$, $i \neq j$.

Найдем соответствующие собственные вектора $\gamma_1, \dots, \gamma_n$.

Тогда

$$
\Phi(t) = \left(\gamma_1e^{\lambda_1t} \dots \gamma_ne^{\lambda_nt}\right)
$$

фундаментальная матрица.

---

## Слайд 32 — 2. Матрица A имеет простые комплексные собственные числа ^s32

![[Lec15.pdf#page=32&height=400]]

*Раздел: Гл. 4 / §4. Тип страницы: Наборный слайд, 21 / 23.*

$\lambda = a + bi$ и пусть $\gamma$ собственный вектор, соответствующий $\lambda$

$\exists\ \bar\lambda = a - bi$ и $\bar\gamma$ собственный вектор, соответствующий $\bar\lambda$

$$
\mathbb{A}\gamma = \lambda\gamma \quad\Rightarrow\quad \overline{\mathbb{A}\gamma} = \overline{\lambda\gamma} \quad\Rightarrow\quad \mathbb{A}\bar\gamma = \bar\lambda\bar\gamma
$$

Рассмотрим комплексные решения $\varphi(t) = \gamma e^{\lambda t}$ и $\overline{\varphi}(t) = \bar\gamma e^{\bar\lambda t}$

Введем функции:

$$
\psi_1 = \frac{\varphi + \bar\varphi}{2} = \operatorname{Re}\varphi, \qquad \psi_2 = \frac{\varphi - \bar\varphi}{2i} = \operatorname{Im}\varphi
$$

---

## Слайд 33 — 2. Простые комплексные собственные числа (продолжение) ^s33

![[Lec15.pdf#page=33&height=400]]

*Раздел: Гл. 4 / §4. Тип страницы: Наборный слайд, 22 / 23.*

$\psi_1$ и $\psi_2$ - вещественные решения

$$
\Phi(t) = (\varphi\ \bar\varphi\ \varphi_3\ \dots\ \varphi_n) - \text{фундаментальная матрица}
$$

Тогда

$$
\Psi(t) = (\psi_1\ \psi_2\ \varphi_3\ \dots\ \varphi_n)
$$

овеществленная фундаментальная матрица.

Так мы можем поступать со всеми комплексно-сопряженными решениями.

---

## Слайд 34 — Обоснование овеществления фундаментальной матрицы ^s34

![[Lec15.pdf#page=34&height=400]]

*Тип страницы: Рукописная доска.*

$$
\Psi(t) = (\psi_1\ \psi_2\ \varphi_3 \dots \varphi_n), \qquad \Phi(t) = (\varphi\ \bar\varphi\ \varphi_3 \dots \varphi_n)
$$

$$
\Psi(t) = \Phi(t)\underbrace{\begin{pmatrix} \frac12 & \frac{1}{2i} & \\ \frac12 & -\frac{1}{2i} & \mathbb{O}\\ & & \\ \mathbb{O} & & \begin{matrix}1 & & \mathbb{O}\\ & \ddots & \\ \mathbb{O} & & 1\end{matrix} \end{pmatrix}}_{C}
$$

$$
\psi_1 = \frac{\varphi + \bar\varphi}{2} \qquad \psi_2 = \frac{\varphi - \bar\varphi}{2i}
$$

$$
\det C = \begin{vmatrix} \frac12 & \frac{1}{2i}\\ \frac12 & -\frac{1}{2i} \end{vmatrix} = -\frac{1}{2i} \neq 0
$$

---

## Слайд 35 — 3. Матрица A имеет собственные числа кратности k > 1 ^s35

![[Lec15.pdf#page=35&height=400]]

*Раздел: Гл. 4 / §4. Тип страницы: Наборный слайд, 23 / 23, с рукописной вставкой (зелёным).*

*Рукописная вставка:* $\lambda_1$ — собственное число кратности 3; $\gamma_1(t)$ — собственный вектор; $\gamma_2(t) = t\gamma_1(t)$; $\gamma_3(t) = t^2\gamma_1(t)$

Мы ищем решение в виде:

$$
x(t) = \begin{pmatrix} \gamma_1(t)\\ \vdots\\ \gamma_n(t) \end{pmatrix} e^{\lambda t}, \qquad \gamma_m(t) = \sum_{i=0}^{k-1} a_{im}t^i
$$

Подставим решение в нашу систему и приравняем коэффициенты при одинаковых степенях. Получим систему (алгебраическую) из $nk$ уравнений с $nk$ неизвестными.

Ранг матрицы коэффициентов полученной алгебраической системы $= nk - k$.

Это означает, что $k$ неизвестных мы можем выбрать произвольно, а остальные определяются однозначно.

> [!warning] ⟦A-L15P35⟧ В наборной формуле $\gamma_1(t),\dots,\gamma_n(t)$ — компоненты одного вектора-решения (многочлены степени $\le k-1$), а в рукописной вставке $\gamma_1,\gamma_2,\gamma_3$ — разные векторы ($\gamma_2 = t\gamma_1$, $\gamma_3 = t^2\gamma_1$). Обозначения на слайде расходятся; утверждение о ранге $nk-k$ на слайдах не доказано. Записано как на слайде.
