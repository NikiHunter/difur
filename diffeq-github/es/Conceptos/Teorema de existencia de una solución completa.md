---
id: complete-solution-existence
type: theorem
status: verified
tags:
- ode/extension
---
# Teorema de existencia de una solución completa

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Conceptos/Teorema de existencia de una solución completa.md`](<../../../diffeq/es/Conceptos/Teorema de existencia de una solución completa.md>). Edite la fuente, no este archivo.

<a id="thm"></a>

> **Teorema 2.6.2**
>
> Para todo punto $`(t_0,x_0)\in G`$ existe una única solución completa del problema de Cauchy con datos iniciales $`(t_0,x_0)`$. ([L11a, diap. 4](../Fuentes/Texto/Lec11a-es.md#s4))

<a id="proof"></a>

<details>
<summary><b>Demostración (pizarras)</b></summary>

Consideremos un punto arbitrario $`(t_0,x_0)\in G`$ $`\Rightarrow`$ por el [teorema de Picard](<Teorema de Picard.md>) en $`[t_0-h,t_0+h]`$ $`\exists`$ una solución del problema de Cauchy con datos iniciales $`(t_0,x_0)`$. Prolonguemos esta solución a la derecha y a la izquierda mientras sea posible $`\Rightarrow`$ una solución completa $`\exists`$.

Demostremos ahora la unicidad (por reducción al absurdo). Sea $`\varphi(t)`$ una solución completa en $`(a,b)\ni t_0`$, $`\varphi(t_0)=x_0`$; $`\tilde\varphi(t)`$ una solución completa en $`(\tilde a,\tilde b)\ni t_0`$, $`\tilde\varphi(t_0)=x_0`$. Supongamos que $`\tilde b>b`$ (esquema: $`t_0<b<\tilde b`$). ([L11a, diap. 5](../Fuentes/Texto/Lec11a-es.md#s5))

Ambas soluciones $`\varphi`$ y $`\tilde\varphi`$ están definidas en $`[t_0,b)`$; $`G`$ es un dominio de unicidad $`\Rightarrow`$ $`\varphi=\tilde\varphi`$ en $`[t_0,b)`$ $`\Rightarrow`$ $`\tilde\varphi`$ es una prolongación de $`\varphi`$ a la derecha más allá del punto $`b`$. ¡Pero $`\varphi`$ es una solución completa! $`\Rightarrow`$ $`\tilde b=b`$ $`\Rightarrow`$ $`\tilde\varphi=\varphi`$, $`t\in[t_0,b)`$, pues $`G`$ es un dominio de unicidad. La prolongación a la izquierda es análoga. ∎ ([L11a, diap. 6](../Fuentes/Texto/Lec11a-es.md#s6))

</details>

> [!IMPORTANT]
> **Lo que las diapositivas no justifican**
>
> El paso «prolonguemos esta solución a la derecha y a la izquierda mientras sea posible» se da sin demostrar que este proceso conduce a una solución en un intervalo maximal. Las condiciones sobre $`f`$ (probablemente las mismas que en el §6: $`f\in C(G)`$, $`f\in\mathrm{Lip}_{x,loc}(G)`$, [L10, diap. 9](../Fuentes/Texto/Lec10-es.md#s9)) no se repiten en el enunciado del teorema 2.6.2.
