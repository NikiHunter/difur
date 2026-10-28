---
title: "Лекция 3"
lecture: 3
date: 2025-09-18
source: "[[Lec03.pdf]]"
pdf_pages: 20
printed_slides: 12
type: конспект-источник
stage: 1
tags: [диффуры, лекция, источник, часть-1]
---

# Лекция 3 — Интегрируемые типы: разделённые и разделяющиеся переменные, уравнения в полных дифференциалах, интегрирующий множитель

> [!info] Источник и нумерация
> Файл `Источники/PDF/Lec03.pdf`, **20 страниц PDF**. Нумерация `## Слайд N` и `^sN` — по физическим страницам PDF; они же используются в `#page=N`.
> В нижнем колонтитуле наборных слайдов указано «12» — это счётчик набранных слайдов; рукописные доски вставлены между ними и собственной нумерации не имеют, поэтому счётчик не совпадает с числом страниц PDF (20).
> [!warning] ⟦S-L03P00⟧ Счётчик колонтитула равен 12, но наборных слайдов фактически 11 (20 страниц минус 9 досок). Расхождение зафиксировано в [[ISSUES]].
> Дата на титуле: 2025-09-18. См. также [[Источники/MANIFEST|MANIFEST]] и [[ISSUES]].

> [!warning] Как читать формулы
> Текстовый слой PDF использует шрифты Computer Modern, поэтому математические символы извлекаются с искажениями. Все формулы, помеченные `⟦F-…⟧`, восстановлены по визуальному рендеру страницы и требуют сверки со встроенным PDF. Рукописные доски расшифрованы вручную.

---

## Слайд 1 — Дифференциальные уравнения ^s1

![[Lec03.pdf#page=1&height=400]]

*Тип страницы: Наборный слайд.*

лекция 3 18 сентября 2025

---

## Слайд 2 — Цитата дня: ^s2

![[Lec03.pdf#page=2&height=400]]

*Раздел: Глава 1. ОДУ 1-го порядка. Тип страницы: Наборный слайд.*

Несколько ученых попросили доказать, что все нечетные целые числа большие чем 2 являются простыми.

Математик: 3 простое, 5 простое, 7 простое, и индукцией - каждое нечетное целое число большее 2 - простое.

Физик: 3 простое, 5 простое, 7 простое, 9 - экспериментальная ошибка, 11 простое. Чтобы убедиться, прверим несколько случайно выбранных чисел: 17 простое, 23 простое.

Инженер: 3 простое, 5 простое, 7 простое, 9 - приближение к простому, 11 простое.

---

## Слайд 3 — Цель лекции: ^s3

![[Lec03.pdf#page=3&height=400]]

*Раздел: Глава 1. ОДУ 1-го порядка. Тип страницы: Наборный слайд.*

Поговорим об интегрируемых типах ДУ первого порядка.

---

## Слайд 4 — §3. Интегрируемые типы ДУ 1 порядка ^s4

![[Lec03.pdf#page=4&height=400]]

*Раздел: Глава 1. ОДУ 1-го порядка / §3. Интегрируемые типы ДУ 1 порядка. Тип страницы: Наборный слайд.*

1 Уравнения с разделенными переменными 2 Уравнения с разделяющимися переменными 3 Уравнения в полных дифференциалах 4 Интегрирующий множитель

---

## Слайд 5 — Уравнения с разделенными переменными ^s5

![[Lec03.pdf#page=5&height=400]]

*Раздел: Глава 1. ОДУ 1-го порядка / §3. Интегрируемые типы ДУ 1 порядка. Тип страницы: Наборный слайд.*

$$G=(a,b)\times(\alpha,\beta)\subset\mathbb{R}^2,\quad m\in C(a,b),\; n\in C(\alpha,\beta),\quad (x_0,y_0)\in G,\quad m^2(x_0)+n^2(y_0)\neq0.$$

Уравнение с разделёнными переменными: $m(x)dx+n(y)dy=0$.

**Теорема 1.3.1.** Выражение
$$U(x,y)=\int_{x_0}^{x}m(s)ds+\int_{y_0}^{y}n(t)dt$$
является гладким интегралом.

---

## Слайд 6 — Доказательство теоремы 1.3.1 (доска) ^s6

![[Lec03.pdf#page=6&height=400]]

*Тип страницы: Рукописная доска (текстового слоя нет).*

**Доказательство (теорема 1.3.1).** $U(x,y)=\displaystyle\int_{x_0}^{x}m(s)ds+\int_{y_0}^{y}n(t)dt\in C^1(G)$, т.к. $m,n\in C(G)$.

Ликбез: $\int f(t)dt=F(t)+C$, $F'(t)=f(t)$; $\int_a^x f(t)dt=F(x)-F(a)\Rightarrow\dfrac{d}{dx}(F(x)-F(a))=F'(x)=f(x)$.

$\Rightarrow\dfrac{\partial u}{\partial x}=m(x)$, $\dfrac{\partial u}{\partial y}=n(y)$ $\Rightarrow$ $\begin{vmatrix}\partial u/\partial x & \partial u/\partial y\\ m & n\end{vmatrix}=\begin{vmatrix}m & n\\ m & n\end{vmatrix}=0$.

$\left|\dfrac{\partial u}{\partial x}\right|+\left|\dfrac{\partial u}{\partial y}\right|=|m(x)|+|n(y)|\ne0$ по условию, т.к. $m^2+n^2\ne0$.

**Замечание.** $\displaystyle\int_{x_0}^{x}m(s)ds+\int_{y_0}^{y}n(t)dt=C$ — общий интеграл; это стандартная форма интеграла Ур-ия с разделёнными переменными.

> [!warning] ⟦F-L03P06⟧ Математическая запись на этой странице восстановлена из искажённого текстового слоя и может содержать ошибки; сверьте её со встроенным PDF.

---

## Слайд 7 — Уравнения с разделяющимися переменными ^s7

![[Lec03.pdf#page=7&height=400]]

*Раздел: Глава 1. ОДУ 1-го порядка / §3. Интегрируемые типы ДУ 1 порядка. Тип страницы: Наборный слайд.*

$$G=(a,b)\times(\alpha,\beta)\subset\mathbb{R}^2,\quad m_1,m_2\in C(a,b),\quad n_1,n_2\in C(\alpha,\beta).$$

Исходное уравнение: $m_1(x)n_1(y)dx+m_2(x)n_2(y)dy=0$.

Рассмотрим уравнение
$$\frac{m_1(x)}{m_2(x)}dx+\frac{n_2(y)}{n_1(y)}dy=0$$
на множестве $G\setminus\{(x,y):m_2(x)n_1(y)=0\}$.

При делении на $m_2(x)n_1(y)$ мы могли потерять решения. Поэтому проверим отдельно два «кандидата» в решения: $m_2(x)\equiv0$ и $n_1(y)\equiv0$.

---

## Слайд 8 — Уравнения в полных дифференциалах ^s8

![[Lec03.pdf#page=8&height=400]]

*Раздел: Глава 1. ОДУ 1-го порядка / §3. Интегрируемые типы ДУ 1 порядка. Тип страницы: Наборный слайд.*

$$
m(x,y)dx+n(x,y)dy=0,\qquad m,n\in C(G) \qquad (1.3.1)
$$

**Определение 1.3.1.** Уравнение (1.3.1) называется уравнением в полных дифференциалах, если $\exists$ функция $u(x,y)\in C^1(G)$ такая, что

$$
\frac{\partial u}{\partial x}=m,\qquad\frac{\partial u}{\partial y}=n.
$$

**Теорема 1.3.2.** Функция $u(x,y)\in C^1(G)$ такая, что $\dfrac{\partial u}{\partial x}=m$ и $\dfrac{\partial u}{\partial y}=n$, является интегралом уравнения в полных дифференциалах (1.3.1).

---

## Слайд 9 — Доказательство теоремы 1.3.2 (доска) ^s9

![[Lec03.pdf#page=9&height=400]]

*Тип страницы: Рукописная доска (текстового слоя нет).*

**Доказательство (теорема 1.3.2).** $\begin{vmatrix}\partial u/\partial x & \partial u/\partial y\\ m & n\end{vmatrix}=\begin{vmatrix}m & n\\ m & n\end{vmatrix}\equiv0$ на $G$.

**Замечание.** $du=\dfrac{\partial u}{\partial x}dx+\dfrac{\partial u}{\partial y}dy$ — полный дифференциал функции $u$.

---

## Слайд 10 — Уравнения в полных дифференциалах ^s10

![[Lec03.pdf#page=10&height=400]]

*Раздел: Глава 1. ОДУ 1-го порядка / §3. Интегрируемые типы ДУ 1 порядка. Тип страницы: Наборный слайд.*

**Теорема 1.3.3.** Пусть $G=(a,b)\times(\alpha,\beta)\subset\mathbb{R}^2$ и пусть $m,n\in C^1(G)$. Тогда

$$
m(x,y)dx+n(x,y)dy=0\ \text{— уравнение в полных дифференциалах}\quad\Updownarrow\quad\frac{\partial m}{\partial y}=\frac{\partial n}{\partial x}\quad\text{в}\quad G.
$$

---

## Слайд 11 — Доказательство теоремы 1.3.3, необходимость (доска) ^s11

![[Lec03.pdf#page=11&height=400]]

*Тип страницы: Рукописная доска (текстового слоя нет).*

**Доказательство (теорема 1.3.3).** Ⓝ Наше уравнение — уравнение в полных дифференциалах $\Rightarrow\exists\,u\in C^1(G)$: $\dfrac{\partial u}{\partial x}=m$ и $\dfrac{\partial u}{\partial y}=n$.

$\dfrac{\partial m}{\partial y}=\dfrac{\partial}{\partial y}\left(\dfrac{\partial u}{\partial x}\right)=\dfrac{\partial^2u}{\partial x\partial y}\in C(G)$, т.к. $m\in C^1$; $\dfrac{\partial n}{\partial x}=\dfrac{\partial}{\partial x}\left(\dfrac{\partial u}{\partial y}\right)=\dfrac{\partial^2u}{\partial y\partial x}\in C(G)$, т.к. $n\in C^1$ $\Rightarrow\dfrac{\partial m}{\partial y}=\dfrac{\partial n}{\partial x}$ ✓.

Ⓓ $\dfrac{\partial m}{\partial y}=\dfrac{\partial n}{\partial x}$; нам надо построить $u$. Пусть сначала выполняется $\dfrac{\partial u}{\partial x}=m$: $u(x,y)=\displaystyle\int_{x_0}^{x}m(s,y)ds+\varphi(y)$ $\Rightarrow$ $\dfrac{\partial u}{\partial y}(x,y)=\dfrac{\partial}{\partial y}\left(\displaystyle\int_{x_0}^{x}m(s,y)ds\right)+\varphi'(y)$. Рисунок: прямоугольник $[a,b]\times[\alpha,\beta]$ с точкой $x_0$.

---

## Слайд 12 — Доказательство теоремы 1.3.3, достаточность (доска) ^s12

![[Lec03.pdf#page=12&height=400]]

*Тип страницы: Рукописная доска (текстового слоя нет).*

Ликбез: $\displaystyle\int_c^d f(x,y)dx$, $f\in C$, $\dfrac{\partial f}{\partial y}\in C$ $\Rightarrow\dfrac{\partial}{\partial y}\left(\displaystyle\int_c^d f(x,y)dx\right)=\displaystyle\int_c^d\dfrac{\partial f}{\partial y}(x,y)dx$.

$\displaystyle\int_{x_0}^{x}\dfrac{\partial}{\partial y}m(s,y)ds+\varphi'(y)=\int_{x_0}^{x}\dfrac{\partial n}{\partial x}(s,y)ds+\varphi'(y)=n(x,y)-n(x_0,y)+\varphi'(y)$.

Итак, для получения $\dfrac{\partial u}{\partial y}=n(x,y)$ нам нужно $\varphi'(y)=n(x_0,y)$ $\Rightarrow$ $\varphi(y)=\displaystyle\int_{y_0}^{y}n(x_0,t)dt$, $y_0\in(\alpha,\beta)$.

$\Rightarrow U(x,y)\equiv\displaystyle\int_{x_0}^{x}m(s,y)ds+\int_{y_0}^{y}n(x_0,t)dt$, $x_0\in(a,b)$, $y_0\in(\alpha,\beta)$.

---

## Слайд 13 — Альтернативная формула интеграла (доска) ^s13

![[Lec03.pdf#page=13&height=400]]

*Тип страницы: Рукописная доска (текстового слоя нет).*

Если бы мы начали с вертикальной прямой, то
$$U(x,y)=\int_{x_0}^{x}m(s,y_0)ds+\int_{y_0}^{y}n(x,t)dt.$$

---

## Слайд 14 — Уравнения в полных дифференциалах ^s14

![[Lec03.pdf#page=14&height=400]]

*Раздел: Глава 1. ОДУ 1-го порядка / §3. Интегрируемые типы ДУ 1 порядка. Тип страницы: Наборный слайд.*

Решение задачи Коши с начальными данными $(x_0,y_0)\in G$ для уравнения (1.3.1) находится по формулам
$$u(x,y)=\int_{x_0}^{x}m(s,y)ds+\int_{y_0}^{y}n(x_0,t)dt$$
или
$$u(x,y)=\int_{x_0}^{x}m(s,y_0)ds+\int_{y_0}^{y}n(x,t)dt,$$
где $x_0\in(a,b)$, $y_0\in(\alpha,\beta)$.

---

## Слайд 15 — Интегрирующий множитель ^s15

![[Lec03.pdf#page=15&height=400]]

*Раздел: Глава 1. ОДУ 1-го порядка / §3. Интегрируемые типы ДУ 1 порядка. Тип страницы: Наборный слайд.*

$$
m(x,y)dx+n(x,y)dy=0,\qquad m,n\in C^1(G) \qquad (1.3.1)
$$

(в наборе $C(G)$, верхний индекс $1$ дописан от руки)

**Определение 1.3.2.** Функция $\mu(x,y)$ называется интегрирующим множителем, если $\mu\in C^1(G)$, $\mu\neq0$ и

$$
\mu m\,dx+\mu n\,dy=0
$$

является уравнением в полных дифференциалах.

---

## Слайд 16 — Существование интегрирующего множителя ^s16

![[Lec03.pdf#page=16&height=400]]

*Раздел: Глава 1. ОДУ 1-го порядка / §3. Интегрируемые типы ДУ 1 порядка. Тип страницы: Наборный слайд.*

Рассмотрим частный случай. Пусть функция $w\in C^1(G)$.

**Теорема 1.3.4.** Существует интегрирующий множитель $\mu(w(x,y))$ $\Updownarrow$ функция
$$\frac{m\,\partial w/\partial y-n\,\partial w/\partial x}{\partial n/\partial x-\partial m/\partial y}$$
зависит только от $w$.

---

## Слайд 17 — Доказательство теоремы 1.3.4, необходимость (доска) ^s17

![[Lec03.pdf#page=17&height=400]]

*Тип страницы: Рукописная доска (текстового слоя нет).*

**Доказательство (теорема 1.3.4).** Ⓝ Пусть $\exists\,\mu(w)$ — интегрирующий множитель; $\mu m\,dx+\mu n\,dy=0$ — уравнение в полных дифференциалах $\Rightarrow$
$$\frac{\partial(\mu m)}{\partial y}=\frac{\partial(\mu n)}{\partial x}$$
$$\Rightarrow\;\mu\frac{\partial m}{\partial y}+m\frac{\partial\mu}{\partial w}\frac{\partial w}{\partial y}=\mu\frac{\partial n}{\partial x}+n\frac{\partial\mu}{\partial w}\frac{\partial w}{\partial x}\quad(w=w(x,y)),$$
где $\dfrac{\partial\mu}{\partial y}=\dfrac{\partial\mu}{\partial w}\cdot\dfrac{\partial w}{\partial y}=:\mu'(w)w_y$ и $\dfrac{\partial\mu}{\partial x}=\dfrac{\partial\mu}{\partial w}\cdot\dfrac{\partial w}{\partial x}=:\mu'(w)w_x$.

$\Rightarrow\dfrac{\mu'(w)}{\mu(w)}=\dfrac{\partial n/\partial x-\partial m/\partial y}{m\,\partial w/\partial y-n\,\partial w/\partial x}$ — функция только от $w$.

> [!warning] ⟦U-L03P17⟧ Страница в PDF перевёрнута; транскрипция выполнена по перевёрнутому рендеру и формулировке теоремы 1.3.4. Отдельные индексы производных требуют проверки.

---

## Слайд 18 — Доказательство теоремы 1.3.4, достаточность (доска) ^s18

![[Lec03.pdf#page=18&height=400]]

*Тип страницы: Рукописная доска (текстового слоя нет).*

Ⓓ Пусть $\dfrac{m\,\partial w/\partial y-n\,\partial w/\partial x}{\partial n/\partial x-\partial m/\partial y}=f(w)$ — функция, зависящая только от $w$. Утверждаем, что $\mu(w)=e^{\int f(w)dw}$ — интегрирующий множитель.

Проверим, что $\mu(w)\ne0$ (т.к. мы определили $\mu(w)=e^{\int f(w)dw}$) ✓.

$\mu(w)\in C^1(G)$, т.к. $m,n\in C^1(G)$, $w\in C^1(G)$ $\Rightarrow f(w)\in C(G)$ $\Rightarrow\mu(w)\in C^1(G)$ ✓.

Остаётся только проверить, что $\dfrac{\partial(\mu m)}{\partial y}=\dfrac{\partial(\mu n)}{\partial x}$. Так как $\mu'(w)=e^{\int f(w)dw}f(w)=\mu(w)f(w)$, получаем $\mu' m+\mu m_y-\mu' n-\mu n_x=\mu\left[f(w)\left(m\dfrac{\partial w}{\partial y}-n\dfrac{\partial w}{\partial x}\right)-\left(\dfrac{\partial n}{\partial x}-\dfrac{\partial m}{\partial y}\right)\right]=0$ ✓.

> [!warning] ⟦U-L03P18⟧ Страница в PDF перевёрнута; запись восстановлена по перевёрнутому рендеру, зачёркнутые на доске слагаемые опущены.

---

## Слайд 19 — Доказательство теоремы 1.3.4, продолжение (доска) ^s19

![[Lec03.pdf#page=19&height=400]]

*Тип страницы: Рукописная доска (текстового слоя нет).*

Продолжение проверки точности: подставляя $\mu'(w)=\mu(w)f(w)$ и $f(w)=\dfrac{m w_y-n w_x}{n_x-m_y}$ в $\dfrac{\partial(\mu m)}{\partial y}-\dfrac{\partial(\mu n)}{\partial x}$, получаем тождественный нуль; выделенный кружком множитель $\dfrac{1}{\mu}\dfrac{d\mu}{dw}=f(w)$ — функция только от $w$.

Проверим, что $\mu(w)$ — интегрирующий множитель: $\mu(w)\ne0$ ✓ (т.к. $\mu(w)=e^{\int f(w)dw}$).

> [!warning] ⟦U-L03P19⟧ Страница в PDF перевёрнута; промежуточные выкладки восстановлены по смыслу и требуют проверки по исходному PDF.

---

## Слайд 20 — Частные случаи теоремы 1.3.4 (доска) ^s20

![[Lec03.pdf#page=20&height=400]]

*Тип страницы: Рукописная доска (текстового слоя нет).*

**В частных случаях теорема 1.3.4 имеет рабочую форму:**

1) $w=x$ $\Rightarrow f(x)=\dfrac{\partial m/\partial y-\partial n/\partial x}{-n}=\dfrac{\partial n/\partial x-\partial m/\partial y}{n}$ $\Rightarrow\mu=\mu(x)=e^{\int f(x)dx}$.

2) $w=y$ $\Rightarrow f(y)=\dfrac{m}{\partial n/\partial x-\partial m/\partial y}$ $\Rightarrow\mu=\mu(y)=e^{\int f(y)dy}$.

> [!warning] ⟦U-L03P20⟧ Страница в PDF перевёрнута; знаки в знаменателях восстановлены по перевёрнутому рендеру и требуют проверки.

---
