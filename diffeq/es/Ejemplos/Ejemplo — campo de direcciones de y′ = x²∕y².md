---
id: example-direction-field-x2-y2
type: example
aliases: ["dy/dx = x^2/y^2", ejemplo de campo de direcciones]
tags: [ode/first-order]
sources: ["[[Lec01.pdf#page=18]]", "[[Lec01-es#^s18]]", "[[Lec01.pdf#page=19]]", "[[Lec01-es#^s19]]", "[[Lec01.pdf#page=20]]", "[[Lec01-es#^s20]]"]
prereqs: ["[[Campo de direcciones]]"]
used_in: []
status: verified
---
# Ejemplo — campo de direcciones de y′ = x²∕y²

> [!example] Ejemplo (diapositivas «Ejemplo»)
> $$
> \frac{dy}{dx}=\frac{x^2}{y^2}
> $$
> Cálculo manuscrito de la pendiente $k=f(x,y)$ en algunos puntos:
> - $x=5,\ y=0\ \Rightarrow\ k=f(5,0)=\dfrac{5^2}{0^2}=+\infty$;
> - $x=1,\ y=1\ \Rightarrow\ k=\dfrac11=1$;
> - $x=1,\ y=5\ \Rightarrow\ k=\dfrac{1}{25}$.
>
> Fig.: campo de direcciones de la ecuación (con varias curvas integrales dibujadas a mano). ([[Lec01.pdf#page=18|L1, diap. 18]])

^example

- La figura muestra que, donde las curvas integrales cortan el eje de abscisas $y=0$, sus tangentes son perpendiculares al eje $0y$. En particular, en esos puntos la velocidad de cambio de la solución crece hasta infinito. ([[Lec01.pdf#page=19|L1, diap. 19]])
- La figura muestra también que, al alejarse el punto $(x,y(x))$ ($x\to\infty$, $y(x)\to\infty$), la velocidad de cambio de la solución se estabiliza. ([[Lec01.pdf#page=20|L1, diap. 20]])
- En este caso hay motivos para suponer que las curvas integrales tienen una asíntota oblicua. ([[Lec01.pdf#page=20|L1, diap. 20]])

> [!warning] ⟦T-L01P19⟧ Probable errata: «eje $0y$» en lugar de «eje $0x$» (corrección aceptada, marcada)
> En la diapositiva: en $y=0$ las tangentes son «perpendiculares al eje $0y$». Pero en $y=0$ la pendiente es $k=+\infty$ ([[Lec01.pdf#page=18|L1, diap. 18]]), es decir, la tangente es vertical — **perpendicular al eje $0x$** (paralela al eje $0y$); así se ven también las curvas de la figura. ([[Lec01.pdf#page=19|L1, diap. 19]])
