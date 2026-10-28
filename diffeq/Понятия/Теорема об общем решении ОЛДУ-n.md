---
id: homogeneous-general-solution
type: theorem
aliases: [теорема 3.2.4, следствие 3.2.3, общее решение ОДЛУ-n, ФСР — базис]
tags: [ode/linear-homogeneous]
sources: ["[[Lec13.pdf#page=4]]", "[[Lec13#^s4]]", "[[Lec13.pdf#page=5]]", "[[Lec13#^s5]]", "[[Lec13.pdf#page=6]]", "[[Lec13#^s6]]", "[[Lec13.pdf#page=7]]", "[[Lec13#^s7]]"]
prereqs: ["[[Фундаментальная система решений]]", "[[Теорема о свойствах определителя Вронского]]", "[[Теорема существования и единственности для ЛДУ-n]]", "[[Теорема о линейности оператора L]]"]
used_in: ["[[Метод Эйлера]]", "[[Теорема об общем решении ЛНДУ-n]]"]
status: verified
---
# Теорема об общем решении ОЛДУ-n

> [!theorem] Теорема 3.2.4
> Пусть $\varphi_1,\dots,\varphi_n$ — фундаментальная система решений ОДЛУ-$n$.
>
> Тогда для любого решения $x(t)$ ОДЛУ-$n$ существует *единственный* набор констант $c_1,\dots,c_n$ такой, что
> $$
> x(t)=c_1\varphi_1(t)+\dots+c_n\varphi_n(t).
> $$
> ([[Lec13.pdf#page=4|Л13, сл. 4]])

^thm

> [!theorem] Следствие 3.2.3
> ФСР образует базис линейного пространства решений ОДЛУ-$n$.
>
> **Вывод:** для того, чтобы найти все решения ОДЛУ-$n$, достаточно найти ФСР. ([[Lec13.pdf#page=4|Л13, сл. 4]])

^cor

> [!proof]- Доказательство (доски)
> Рассмотрим $x(t)$ — произвольное решение ОЛДУ-$n$ и возьмём произвольную точку $t_0\in(a,b)$. Составим линейную алгебраическую систему с неизвестными $c_1,\dots,c_n$:
> $$
> \begin{cases}c_1\varphi_1(t_0)+\dots+c_n\varphi_n(t_0)=x(t_0)\\ c_1\varphi_1'(t_0)+\dots+c_n\varphi_n'(t_0)=x'(t_0)\\ \dots\dots\dots\\ c_1\varphi_1^{(n-1)}(t_0)+\dots+c_n\varphi_n^{(n-1)}(t_0)=x^{(n-1)}(t_0)\end{cases}
> $$
> $\Rightarrow$ определитель матрицы коэффициентов этой системы
> $$
> \begin{vmatrix}\varphi_1(t_0)&\dots&\varphi_n(t_0)\\ \varphi_1'(t_0)&\dots&\varphi_n'(t_0)\\ \dots&\dots&\dots\\ \varphi_1^{(n-1)}(t_0)&\dots&\varphi_n^{(n-1)}(t_0)\end{vmatrix}\neq0\ \Rightarrow
> $$
> ([[Lec13.pdf#page=5|Л13, сл. 5]])
>
> $\Rightarrow$ $\exists$ единственный набор $\tilde c_1,\dots,\tilde c_n$, и $\tilde x(t)=\tilde c_1\varphi_1(t)+\dots+\tilde c_n\varphi_n(t)$ — решение ОЛДУ-$n$ как линейная комбинация решений;
> $$
> \left.\begin{array}{l}\tilde x(t_0)=\tilde c_1\varphi_1(t_0)+\dots+\tilde c_n\varphi_n(t_0)=x(t_0)\\ \tilde x'(t_0)=x'(t_0)\\ \dots\dots\\ \tilde x^{(n-1)}(t_0)=x^{(n-1)}(t_0)\end{array}\right\}\Rightarrow\ \text{по теореме единственности}\ \tilde x(t)\equiv x(t)
> $$
> $\Rightarrow$ $x(t)=\tilde c_1\varphi_1(t)+\dots+\tilde c_n\varphi_n(t)$. Докажем теперь единственность такого разложения. ([[Lec13.pdf#page=6|Л13, сл. 6]])
>
> Пусть существуют $x(t)=c_1\varphi_1(t)+\dots+c_n\varphi_n(t)$ и $x(t)=\tilde c_1\varphi_1(t)+\dots+\tilde c_n\varphi_n(t)$ $\Rightarrow$ $0=(c_1-\tilde c_1)\varphi_1(t)+\dots+(c_n-\tilde c_n)\varphi_n(t)$; $\varphi_1,\dots,\varphi_n$ — линейно независимы $\Rightarrow$ $c_1-\tilde c_1=0$, …, $c_n-\tilde c_n=0$ $\Rightarrow$ разложение по $(\varphi_1,\dots,\varphi_n)$ единственно. ∎ ([[Lec13.pdf#page=7|Л13, сл. 7]])

^proof

## Связи

- **Нужно знать:** [[Фундаментальная система решений]], [[Теорема о свойствах определителя Вронского]], [[Теорема существования и единственности для ЛДУ-n]], [[Теорема о линейности оператора L]]
- **Используется в:** [[Метод Эйлера]], [[Теорема об общем решении ЛНДУ-n]]

## Источники

- [[Lec13.pdf#page=4|Л13, сл. 4]] · [[Lec13#^s4|конспект Lec13, слайд 4]]
- [[Lec13.pdf#page=5|Л13, сл. 5]] · [[Lec13#^s5|конспект Lec13, слайд 5]]
- [[Lec13.pdf#page=6|Л13, сл. 6]] · [[Lec13#^s6|конспект Lec13, слайд 6]]
- [[Lec13.pdf#page=7|Л13, сл. 7]] · [[Lec13#^s7|конспект Lec13, слайд 7]]
