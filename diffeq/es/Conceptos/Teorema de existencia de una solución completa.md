---
id: complete-solution-existence
type: theorem
aliases: [teorema 2.6.2]
tags: [ode/extension]
sources: ["[[Lec10.pdf#page=9]]", "[[Lec10-es#^s9]]", "[[Lec11a.pdf#page=4]]", "[[Lec11a-es#^s4]]", "[[Lec11a.pdf#page=5]]", "[[Lec11a-es#^s5]]", "[[Lec11a.pdf#page=6]]", "[[Lec11a-es#^s6]]"]
prereqs: ["[[Solución completa]]", "[[Teorema de Picard]]", "[[Teorema de unicidad]]"]
used_in: []
status: verified
---
# Teorema de existencia de una solución completa

> [!theorem] Teorema 2.6.2
> Para todo punto $(t_0,x_0)\in G$ existe una única solución completa del problema de Cauchy con datos iniciales $(t_0,x_0)$. ([[Lec11a.pdf#page=4|L11a, diap. 4]])

^thm

> [!proof]- Demostración (pizarras)
> Consideremos un punto arbitrario $(t_0,x_0)\in G$ $\Rightarrow$ por el [[Teorema de Picard|teorema de Picard]] en $[t_0-h,t_0+h]$ $\exists$ una solución del problema de Cauchy con datos iniciales $(t_0,x_0)$. Prolonguemos esta solución a la derecha y a la izquierda mientras sea posible $\Rightarrow$ una solución completa $\exists$.
>
> Demostremos ahora la unicidad (por reducción al absurdo). Sea $\varphi(t)$ una solución completa en $(a,b)\ni t_0$, $\varphi(t_0)=x_0$; $\tilde\varphi(t)$ una solución completa en $(\tilde a,\tilde b)\ni t_0$, $\tilde\varphi(t_0)=x_0$. Supongamos que $\tilde b>b$ (esquema: $t_0<b<\tilde b$). ([[Lec11a.pdf#page=5|L11a, diap. 5]])
>
> Ambas soluciones $\varphi$ y $\tilde\varphi$ están definidas en $[t_0,b)$; $G$ es un dominio de unicidad $\Rightarrow$ $\varphi=\tilde\varphi$ en $[t_0,b)$ $\Rightarrow$ $\tilde\varphi$ es una prolongación de $\varphi$ a la derecha más allá del punto $b$. ¡Pero $\varphi$ es una solución completa! $\Rightarrow$ $\tilde b=b$ $\Rightarrow$ $\tilde\varphi=\varphi$, $t\in[t_0,b)$, pues $G$ es un dominio de unicidad. La prolongación a la izquierda es análoga. ∎ ([[Lec11a.pdf#page=6|L11a, diap. 6]])

^proof

> [!gap] Lo que las diapositivas no justifican
> El paso «prolonguemos esta solución a la derecha y a la izquierda mientras sea posible» se da sin demostrar que este proceso conduce a una solución en un intervalo maximal. Las condiciones sobre $f$ (probablemente las mismas que en el §6: $f\in C(G)$, $f\in\mathrm{Lip}_{x,loc}(G)$, [[Lec10.pdf#page=9|L10, diap. 9]]) no se repiten en el enunciado del teorema 2.6.2.
