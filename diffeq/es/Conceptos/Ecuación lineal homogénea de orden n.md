---
id: homogeneous-linear-ode-n
type: definition
aliases: [EDLH-n, operador L, EDL-n homogénea, ОЛДУ-n, ОДЛУ-n, ЛОДУ-n]
tags: [ode/linear-homogeneous]
sources: ["[[Lec12.pdf#page=4]]", "[[Lec12-es#^s4]]", "[[Lec12.pdf#page=5]]", "[[Lec12-es#^s5]]", "[[Lec14.pdf#page=4]]", "[[Lec14-es#^s4]]"]
prereqs: ["[[EDO lineal de orden n]]"]
used_in: ["[[Ecuación lineal no homogénea de orden n]]", "[[Ecuación lineal homogénea con coeficientes constantes]]", "[[Wronskiano]]", "[[Teorema de la linealidad del operador L]]", "[[Sistema fundamental de soluciones]]"]
status: verified
---
# Ecuación lineal homogénea de orden n

> [!definition] EDLH-$n$ y el operador $L$ (diapositiva «§2. Ecuación lineal homogénea de orden $n$»)
> $$
> x^{(n)}+p_1(t)x^{(n-1)}+\dots+p_n(t)x=0,\qquad p_1,\dots,p_n\in C((a,b)).
> $$
> Consideremos el operador $L:C^n((a,b))\to C((a,b))$,
> $$
> L(x):=x^{(n)}+p_1(t)x^{(n-1)}+\dots+p_n(t)x,\qquad x\in C^n((a,b));
> $$
> $$
> x(t)\ \text{es solución de la EDLH-}n\ \Leftrightarrow\ L(x(t))\equiv0.
> $$
> ([[Lec12.pdf#page=4|L12, diap. 4]])

^def

> [!warning] ⟦S-L12P05⟧ Tres abreviaturas (corrección aceptada: en las notas se usa «EDLH-$n$»)
> Las diapositivas llaman a la misma ecuación «ОЛДУ-$n$», «ОДЛУ-$n$» ([[Lec12.pdf#page=5|L12, diap. 5]]) y «ЛОДУ-$n$» ([[Lec14.pdf#page=4|L14, diap. 4]]). Las notas usan una sola abreviatura (aquí «EDLH-$n$»); las citas de las diapositivas se dejan como están. ([[Lec12.pdf#page=4|L12, diap. 4]])

> [!warning] ⟦S-L12P04⟧ Cabecera de las diapositivas 4–8
> El título de la subsección en la cabecera se sale del borde y solo se ve «(ОЛДУ-$n$)»; el título de la diapositiva 4 es «§2. Ecuación lineal homogénea de orden $n$». Aquí se usa ese título. ([[Lec12.pdf#page=4|L12, diap. 4]])
