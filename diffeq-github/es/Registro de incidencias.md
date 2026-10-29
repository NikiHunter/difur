---
type: registro-de-incidencias
status: abierto
---
# Registro de incidencias de la fuente (parte 1)

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Registro de incidencias.md`](<../../diffeq/es/Registro de incidencias.md>). Edite la fuente, no este archivo.

> [!NOTE]
> **Resumen de ambas partes (actualizado al importar la parte 2)**
>
> | Parte | Lecciones | Páginas de PDF | Marcadores | Por tipo |
> |---|---|---:|---:|---|
> | 1 | 1–9 | 151 | 28 | véase la tabla de la parte 1 más abajo |
> | 2 | 10–16 | 124 | 23 | `T` 8, `A` 7, `M` 4, `S` 4 |
> | etapa 2 | cotejo de 1–16 con los renderizados | — | 11 | `T` 8, `A` 1, `M` 1, `S` 1 |
>
> Más marcadores en la parte 2: `Lec15` (6), `Lec10` (5). La sección de la parte 2 es [Parte 2 (lecciones 10–16)](#parte-2-lecciones-1016).
>
> **Decisión del usuario (28.10.2026):** las correcciones evidentes se aceptan y se marcan; véase [Etapa 2: cotejo con los renderizados y decisiones](#etapa-2-cotejo-con-los-renderizados-y-decisiones). Resultado de los 62 marcadores: 46 resueltos, 12 abiertos, 4 cerrados sin corrección.

El registro cubre solo la **primera parte del archivo** (lecciones 1–9, 151 páginas de PDF). Cada punto dudoso de la transcripción lleva el marcador `ID`; todos los marcadores se enumeran abajo. Un marcador no es una afirmación, sino una **invitación a cotejar el PDF original**: en cada sección de `Texto/LecNN.md` la incrustación `![[LecNN.pdf#page=N&height=400]]` está justo debajo del título.

## Notación

| Prefijo | Significado |
|---|---|
| `A` | ambigüedad de una palabra o un símbolo manuscrito |
| `F` | fórmula distorsionada al extraer el texto y restaurada a partir del renderizado |
| `U` | la página está invertida / reflejada en el PDF |
| `S` | discrepancia de notación o de numeración, o errata de la fuente |
| `G` | laguna: la página no tiene texto |

## Problemas sistémicos de la fuente

1. **Fuentes CM sin un mapa ToUnicode correcto.** La capa de texto de las diapositivas impresas está distorsionada: `⇢` en lugar de `⊂`, `!` en lugar de `→`, `8` en lugar de `∀`, `9` en lugar de `∃`, `⌘` en lugar de `≡`, `↵` en lugar de `α`, `@` en lugar de `∂`, `6=` en lugar de `≠`, `!!!!` alrededor de determinantes y valores absolutos. Las fracciones, los límites de integración, los exponentes, los determinantes y las matrices se descomponen al extraerlos. Por eso **todas las fórmulas de las diapositivas impresas se cotejaron con el renderizado de la página**, no con la capa de texto; las 16 páginas más importantes figuran en la sección «Fórmulas verificadas» más abajo. Las demás restauraciones se marcan con `F-…`. Véase `⟦S-L05P08⟧`, `⟦S-L03P00⟧`, `⟦S-L02P07⟧`.
2. **Las pizarras manuscritas (57 páginas)** no tienen capa de texto: son curvas vectoriales. Las 57 se transcribieron a mano a partir de los renderizados; las pizarras con partes ilegibles recibieron marcadores `A`/`F`.
3. **Páginas invertidas.** `⟦U-L02P22⟧`, `⟦U-L02P23⟧`, `⟦U-L03P17⟧`–`⟦U-L03P20⟧`, `⟦U-L07P06⟧`: el manuscrito está invertido en el PDF (girado/reflejado). La transcripción se hizo a partir de renderizados alternativos, pero la precisión de algunos símbolos es menor de lo habitual. Si es posible, abra el PDF incrustado y compruébelo.
4. **Numeración.** El número de diapositiva de la transcripción = el número de página física del PDF. El contador impreso `k / M` no coincide con él porque las pizarras se intercalan entre las diapositivas impresas. En la lección 3 el contador (12) es una unidad mayor que el número de diapositivas impresas (11) — `⟦S-L03P00⟧`.
5. **Fechas.** Las lecciones 5 y 6 tienen la misma fecha: 2 de octubre de 2025. Puede ser una errata de la fuente; no se hicieron correcciones.
6. **Los PDF no se publican.** Los 9 archivos de la parte 1 ocupan ~57.7 MiB; el usuario prohibió publicarlos. La carpeta `Источники/PDF/` está en `.gitignore`, y las incrustaciones `![[LecNN.pdf#page=N&height=400]]` solo funcionan si hay copias locales. Tras clonar la bóveda, hay que colocar los PDF a mano.
7. **La parte 2 y las preguntas de examen no se procesaron** por indicación expresa del usuario. La lista de preguntas `Вопросы к экзамену.docx` está en el segundo archivo y aún no se ha leído; la etapa 3 (respuestas escritas) queda aplazada. Véase [Lagunas](Examen/Lagunas.md).

## Registro de marcadores

| ID | Tipo | Dónde | Descripción | Estado |
|---|---|---|---|---|
| `⟦A-L01P04⟧` | ambigüedad | [L01 p.04](Fuentes/Texto/Lec01-es.md#s4) | Esquema manuscrito «qué es una ecuación»: una palabra ilegible en la definición; se da una lectura prudente. | abierto |
| `⟦A-L01P05⟧` | ambigüedad | [L01 p.05](Fuentes/Texto/Lec01-es.md#s5) | La división en EDO y EDP: las abreviaturas de la pizarra se leen de forma tentativa. | abierto |
| `⟦A-L01P13⟧` | ambigüedad | [L01 p.13](Fuentes/Texto/Lec01-es.md#s13) | Ejemplo de pérdida de la unicidad: el exponente de la ecuación de la pizarra es ambiguo. | abierto |
| `⟦F-L03P06⟧` | fórmula / extracción | [L03 p.06](Fuentes/Texto/Lec03-es.md#s6) | La fórmula de la integral suave en la pizarra; los límites inferiores de integración se leen por el sentido. | abierto |
| `⟦F-L04P08⟧` | fórmula / extracción | [L04 p.08](Fuentes/Texto/Lec04-es.md#s8) | La capa de texto tiene f(x, φ(s)) en lugar del esperado f(s, φ(s)); restaurado según el lema 1.4.1. | abierto |
| `⟦F-L04P11⟧` | fórmula / extracción | [L04 p.11](Fuentes/Texto/Lec04-es.md#s11) | En el manuscrito la clase de regularidad de φ en el punto 1 se lee como C¹(G); el superíndice es ilegible. | abierto |
| `⟦F-L05P09⟧` | fórmula / extracción | [L05 p.09](Fuentes/Texto/Lec05-es.md#s9) | Las desigualdades intermedias de la base de la inducción del lema 1.4.2 están reconstruidas. | abierto |
| `⟦F-L05P10⟧` | fórmula / extracción | [L05 p.10](Fuentes/Texto/Lec05-es.md#s10) | La estimación de la integral en el paso de inducción del lema 1.4.2 está reconstruida. | abierto |
| `⟦F-L05P16⟧` | fórmula / extracción | [L05 p.16](Fuentes/Texto/Lec05-es.md#s16) | Las palabras finales de la pizarra («equicontinuidad») se leen por el sentido. | abierto |
| `⟦F-L05P17⟧` | fórmula / extracción | [L05 p.17](Fuentes/Texto/Lec05-es.md#s17) | Las flechas de convergencia y los signos «±» del cálculo están reconstruidos. | abierto |
| `⟦F-L05P18⟧` | fórmula / extracción | [L05 p.18](Fuentes/Texto/Lec05-es.md#s18) | Los tres términos de la estimación final están reconstruidos a partir del manuscrito. | abierto |
| `⟦F-L07P08⟧` | fórmula / extracción | [L07 p.08](Fuentes/Texto/Lec07-es.md#s8) | La norma ‖∂f/∂x‖≤M y la constante L=n·M están reconstruidas. | abierto |
| `⟦F-L08P02⟧` | fórmula / extracción | [L08 p.02](Fuentes/Texto/Lec08-es.md#s2) | La fórmula paródica de la «cita del día» está compuesta con fuentes poco comunes y no puede restaurarse; se conserva la salida literal del extractor. | abierto |
| `⟦F-L08P10⟧` | fórmula / extracción | [L08 p.10](Fuentes/Texto/Lec08-es.md#s10) | Los límites de integración de la estimación de φ_{m+1} están reconstruidos. | abierto |
| `⟦F-L08P12⟧` | fórmula / extracción | [L08 p.12](Fuentes/Texto/Lec08-es.md#s12) | La estimación factorial del lema 2.4.3 está reconstruida a partir del manuscrito. | abierto |
| `⟦F-L09P10⟧` | fórmula / extracción | [L09 p.10](Fuentes/Texto/Lec09-es.md#s10) | La estimación final de la diferencia de las integrales está reconstruida. | abierto |
| `⟦F-L09P14⟧` | fórmula / extracción | [L09 p.14](Fuentes/Texto/Lec09-es.md#s14) | El exponente del lema de Gronwall está reconstruido. | abierto |
| `⟦G-L06P04⟧` | laguna | [L06 p.04](Fuentes/Texto/Lec06-es.md#s4) | La página no contiene texto extraíble (una diapositiva de título vacía). | abierto |
| `⟦S-L02P07⟧` | discrepancia de notación | [L02 p.07](Fuentes/Texto/Lec02-es.md#s7) | En la pizarra las ecuaciones de la forma simétrica llevan las etiquetas (1.2.1.a)/(1.2.1.b), y en las diapositivas impresas, (1.2.2)/(1.2.3). | abierto |
| `⟦S-L03P00⟧` | discrepancia de notación | [L03 cabecera](Fuentes/Texto/Lec03-es.md) | El contador del pie es 12 con 11 diapositivas impresas (20 páginas menos 9 pizarras). | abierto |
| `⟦S-L05P08⟧` | discrepancia de notación | [L05 p.08](Fuentes/Texto/Lec05-es.md#s8) | h=min{a,b/m} en la diapositiva impresa frente a M=max|f| arriba y b/M en la pizarra; probablemente una errata. | abierto |
| `⟦U-L02P22⟧` | página invertida | [L02 p.22](Fuentes/Texto/Lec02-es.md#s22) | La última línea de la pizarra está invertida en el PDF; restaurada por el contexto. | abierto |
| `⟦U-L02P23⟧` | página invertida | [L02 p.23](Fuentes/Texto/Lec02-es.md#s23) | Toda la página está invertida en el PDF; transcrita a partir de un renderizado alternativo, algunos símbolos son dudosos. | abierto |
| `⟦U-L03P17⟧` | página invertida | [L03 p.17](Fuentes/Texto/Lec03-es.md#s17) | La página está invertida en el PDF; la demostración del teorema 1.3.4 se restauró a partir del renderizado. | abierto |
| `⟦U-L03P18⟧` | página invertida | [L03 p.18](Fuentes/Texto/Lec03-es.md#s18) | La página está invertida en el PDF; se omiten los términos tachados por el autor. | abierto |
| `⟦U-L03P19⟧` | página invertida | [L03 p.19](Fuentes/Texto/Lec03-es.md#s19) | La página está invertida en el PDF; los cálculos intermedios se restauraron por el sentido. | abierto |
| `⟦U-L03P20⟧` | página invertida | [L03 p.20](Fuentes/Texto/Lec03-es.md#s20) | La página está invertida en el PDF; los signos de los denominadores de los casos particulares deben comprobarse. | abierto |
| `⟦U-L07P06⟧` | página invertida | [L07 p.06](Fuentes/Texto/Lec07-es.md#s6) | La página está invertida en el PDF; el recordatorio sobre la matriz jacobiana se restauró a partir del renderizado. | abierto |

## Fórmulas verificadas

Las páginas siguientes se cotejaron con un renderizado visual a 1.6× y sus fórmulas figuran en la transcripción en forma corregida (a diferencia de la salida «en bruto» del extractor):

| Página | Qué se comprobó |
|---|---|
| L02 pp.4, 10, 12, 19 | teorema 1.1.3 (`⇕`), teoremas 1.2.1, 1.2.2, definiciones 1.2.5–1.2.6 con el determinante |
| L03 pp.5, 7, 14, 16 | la integral `U(x,y)=∫_{x₀}^x m(s)ds+∫_{y₀}^y n(t)dt`, la división entre `m₂(x)n₁(y)`, las dos fórmulas de `u(x,y)`, el teorema 1.3.4 del factor integrante |
| L04 pp.4, 9 | la fórmula de la solución general de una EDO lineal y la del problema de Cauchy; lema 1.4.1 |
| L05 pp.7, 8, 15 | la fórmula a trozos de la poligonal de Euler, `R`, `M=max_R|f|`, `h=min{a,b/M}`, lema 1.4.5 |
| L06 pp.10, 12 | `‖x‖`, `|x|`, `(1/√m)‖x‖≤|x|≤‖x‖`; matrices `A(m×n)`, `B(n×k)`, `C=AB`, `c_ij=Σ a_ip b_pj`, `|c_ij|≤n‖A‖‖B‖` |
| L09 p.12 | lema de Gronwall 2.5.1: `0≤u(t)≤λ+μ|∫_{t₀}^t u(s)ds| ⇒ u(t)≤λe^{μ|t−t₀|}` |

## Lo que quedó fuera de esta parte

> [!NOTE]
> **Actualización tras importar la parte 2**
>
> Las lecciones 10–16 y `Вопросы к экзамену.docx` ya están procesadas; véase [Parte 2 (lecciones 10–16)](#parte-2-lecciones-1016). Los puntos siguientes describen el estado al terminar la parte 1.

- Las lecciones 10–16 (segundo archivo) no se extrajeron ni se leyeron.
- `Вопросы к экзамену.docx` no se leyó.
- La etapa 2 (notas atómicas de `Conceptos/` y `Ejemplos/`) y la etapa 3 (respuestas escritas en `Preguntas/` con bloques incrustados) **no habían empezado**; el usuario pidió terminar primero la primera parte.

Véase también [MANIFEST](<Fuentes/Manifiesto de fuentes.md>), [Inicio](<00 Inicio.md>), [Mapa del curso](<../../diffeq/es/Mapa del curso.canvas>) (lienzo de Obsidian).

---

# Parte 2 (lecciones 10–16)
Este registro cubre la **segunda parte del archivo**: 8 PDF (la lección 11 en dos archivos `Lec11a`/`Lec11b`), **124 páginas**. Los marcadores siguen el esquema de la parte 1 (`⟦Tipo-LNNPmm⟧`, donde `mm` es la página del PDF; `00` se refiere a todo el archivo).
## Prefijos adicionales de la parte 2

| Prefijo | Significado |
|---|---|
| `T` | probable errata de la fuente (un índice, un límite, un signo en el texto) |
| `M` | incoherencia matemática o paso omitido |

Los prefijos `A` y `S` son como en la parte 1. En la parte 2 no hay puntos ilegibles (`U` en el sentido de «unreadable») ni figuras problemáticas: las 53 pizarras manuscritas se leyeron a partir de los renderizados y no hay páginas invertidas.
## Resumen de la parte 2
| Tipo | Cantidad |
|---|---:|
| `A` | 7 |
| `M` | 4 |
| `S` | 4 |
| `T` | 8 |

| Archivo | Marcadores |
|---|---:|
| `Lec15` | 6 |
| `Lec10` | 5 |
| `Lec11b` | 3 |
| `Lec12` | 3 |
| `Lec16` | 3 |
| `Lec14` | 2 |
| `Lec13` | 1 |

La mayoría de los problemas están en [Lec15](Fuentes/Texto/Lec15-es.md) (notación de matrices y vectores propios) y en [Lec10](Fuentes/Texto/Lec10-es.md) (índices en las demostraciones de los teoremas 2.5.1 y 2.6.1). Una característica sistémica de la parte 2 es la misma distorsión de la capa de texto por las fuentes CM que en la parte 1; **todas las fórmulas de la parte 2 se cotejaron con las imágenes de las páginas**, no con la capa de texto.
## Registro de marcadores de la parte 2

La columna «Mi decisión» se rellenó según la decisión del usuario del 28.10.2026: **las correcciones evidentes (confianza «alta») se aceptan y se marcan**; las notas de `Conceptos/` y `Ejemplos/` y las respuestas usan la versión corregida con el marcador `⟦ID⟧` y un callout `[!warning]` que también muestra la versión de la diapositiva; las transcripciones de `Fuentes/Texto/` se dejan como en las diapositivas. Los puntos no evidentes (confianza «media») siguen abiertos y las notas muestran ambas versiones.
| ID | Diapositiva | Tipo | Cómo está escrito | Alternativas | Qué es dudoso | Confianza | Estado | Mi decisión |
|---|---|---|---|---|---|---|---|---|
| `⟦T-L10P00⟧` | [Lec10 p.00](Fuentes/Texto/Lec10-es.md) | `T` | el pie «lección 9» en todas las diapositivas impresas | «lección 10» | la portada dice «lección 10», fecha 06.11.2025; el pie dice «lección 9» | alta | resuelto | aceptado: «lección 10» (el pie es una errata) |
| `⟦T-L10P05⟧` | [Lec10 p.05](Fuentes/Texto/Lec10-es.md#s5) | `T` | $`\varphi_2(t)=x_0+\int_{t_0}^t f(s,\varphi(s))ds`$; $`(t,\varphi(t))\in U`$ | $`\varphi_2(s)`$; $`\varphi_1`$/$`\varphi_2`$ | falta el índice de la solución bajo la integral y en las condiciones de pertenencia $`U`$ | alta | resuelto | aceptado: $`\varphi_2(s)`$, $`(t,\varphi_1(t))`$, $`(t,\varphi_2(t))`$ — [Teorema de unicidad](<Conceptos/Teorema de unicidad.md>) |
| `⟦A-L10P11⟧` | [Lec10 p.11](Fuentes/Texto/Lec10-es.md#s11) | `A` | «pues $`(t,\psi(t))\in G\ \forall t\in(a,b) \Rightarrow (b,\psi(b))\in G`$» | $`\forall t\in(a,b_1)`$ | el punto $`b`$ no pertenece a $`(a,b)`$; la conclusión se sigue de la línea 3 de la pizarra | media | abierto | se deja como en la pizarra; la nota lo explica |
| `⟦A-L10P12⟧` | [Lec10 p.12](Fuentes/Texto/Lec10-es.md#s12) | `A` | «$`\varphi_1`$ es solución del problema de Cauchy con datos iniciales $`(b,\beta)`$ en $`(a,b_2)\ni b`$»; «$`f\in C(a,b_2)`$» | $`(b-\delta,b_2)`$; $`f\in C(G)`$ | el intervalo de existencia $`\varphi_1`$ y el dominio de continuidad $`f`$ están escritos de forma imprecisa | media | abierto | se deja como en la pizarra; la nota lo explica |
| `⟦T-L10P13⟧` | [Lec10 p.13](Fuentes/Texto/Lec10-es.md#s13) | `T` | «Queda comprobar $`(b,b_1)`$», «En $`(b,b_1)`$» | $`(b,b_2)`$ | la prolongación se construyó en $`[b,b_2)`$ en la pizarra anterior | alta | resuelto | aceptado: $`(b,b_2)`$ — [Condiciones necesarias y suficientes para prolongar una solución](<Conceptos/Condiciones necesarias y suficientes para prolongar una solución.md>) |
| `⟦M-L11bP05⟧` | [Lec11b p.05](Fuentes/Texto/Lec11b-es.md#s5) | `M` | $`p_i\in C([a,b])`$; la solución en $`(\alpha,\beta)`$; el teorema en $`(a,b)`$ | un único intervalo $`(a,b)`$; $`q\in C`$ | los intervalos de las definiciones 3.1.1–3.1.2 y del teorema 3.1.1 no concuerdan; no se indica la continuidad de $`q`$ | media | abierto | se deja como en la diapositiva; la incoherencia se señala en [EDO lineal de orden n](<Conceptos/EDO lineal de orden n.md>) |
| `⟦T-L11bP07⟧` | [Lec11b p.07](Fuentes/Texto/Lec11b-es.md#s7) | `T` | $`\varphi^{(n-1)}(t_0)=x_0^{(n_1)}`$ | $`x_0^{(n-1)}`$ | errata en el superíndice | alta | resuelto | aceptado: $`x_0^{(n-1)}`$ — [Problema de Cauchy para una EDL-n](<Conceptos/Problema de Cauchy para una EDL-n.md>) |
| `⟦T-L11bP09⟧` | [Lec11b p.09](Fuentes/Texto/Lec11b-es.md#s9) | `T` | $`\dfrac{dy_n}{dt}=-p_n(t)y_1-\dots-p_n(t)y_n+q(t)`$ | $`-p_1(t)y_n`$ | contradice la última fila de la matriz $`\mathbb{P}(t)`$ en la misma pizarra | alta | resuelto | aceptado: $`-p_1(t)y_n`$ — [Teorema de existencia y unicidad para EDL-n](<Conceptos/Teorema de existencia y unicidad para EDL-n.md>) |
| `⟦S-L12P04⟧` | [Lec12 p.04–08](Fuentes/Texto/Lec12-es.md#s4) | `S` | cabecera: el título de la subsección se sale del borde, se ve «(ОЛДУ-$`n`$)» | — | el título de la subsección en la cabecera es ilegible; el texto dice «§2. Ecuación lineal homogénea de orden $`n`$» | alta | resuelto | aceptado: el título «§2. Ecuación lineal homogénea de orden $`n`$» |
| `⟦S-L12P05⟧` | [Lec12 p.05 (y Lec13)](Fuentes/Texto/Lec12-es.md#s5) | `S` | «ОЛДУ-$`n`$», «ОДЛУ-$`n`$», «ЛОДУ-$`n`$» | una sola notación | tres abreviaturas para una ED lineal homogénea de orden $`n`$ | alta | resuelto | aceptado: las notas usan una sola abreviatura (EDLH-$`n`$ en esta traducción); las citas de las diapositivas quedan como están |
| `⟦T-L12P10⟧` | [Lec12 p.10](Fuentes/Texto/Lec12-es.md#s10) | `T` | «(pues $`\Vert C_1\Vert +\dots+\Vert C_n\Vert \ge0`$)» | $`\neq 0`$ | en la diapositiva 9 la misma condición está escrita como $`\neq0`$ | alta | resuelto | aceptado: $`\neq0`$ — [Teorema de las propiedades del wronskiano](<Conceptos/Teorema de las propiedades del wronskiano.md>) |
| `⟦A-L13P08⟧` | [Lec13 p.08](Fuentes/Texto/Lec13-es.md#s8) | `A` | lema 3.3.2: la raíz $`\lambda_0`$, las funciones $`e^{\lambda t},\dots,t^{m-1}e^{\lambda t}`$; no se indica que $`a_i`$ sean constantes | $`e^{\lambda_0 t},\dots`$ | falta el índice de la raíz; «coeficientes constantes» solo aparece en el objetivo de la lección | media | abierto | se deja como en la diapositiva; las notas muestran ambas formas |
| `⟦A-L14P03⟧` | [Lec14 p.03](Fuentes/Texto/Lec14-es.md#s3) | `A` | «…ecuación de orden $`n`$ con coeficientes constantes» | sin «con coeficientes constantes» | en (3.4.1) y en el teorema 3.4.2 los coeficientes $`p_i(t)`$ son variables | media | abierto | se deja como en la diapositiva; se señala en [Método de Lagrange](<Conceptos/Método de Lagrange.md>) |
| `⟦M-L14P09⟧` | [Lec14 p.09](Fuentes/Texto/Lec14-es.md#s9) | `M` | $`\alpha_2'(t)=-\dfrac{x_1f(t)}{W[x_1x_2]}`$, $`\alpha_2=-\int\frac{x_1f}{W}dt+C_2`$ | $`+\dfrac{x_1f}{W}`$ | por la regla de Cramer, para $`W=x_1x_2'-x_2x_1'`$ el signo de $`\alpha_2'`$ es «+»; $`W[x_1,x_2]`$ no se define en la pizarra | media | resuelto | aceptado: $`\alpha_2'=+\dfrac{x_1f}{W}`$ para $`W=x_1x_2'-x_2x_1'`$ (def. 3.2.1, Lec12 p.07; confianza elevada a alta) — [Ejemplo — método de Lagrange para n = 2](<Ejemplos/Ejemplo — método de Lagrange para n = 2.md>) |
| `⟦S-L15P01⟧` | [Lec15 p.01–02](Fuentes/Texto/Lec15-es.md#s1) | `S` | la fecha 11.12.2025 y la cita del día coinciden con Lec14 | — | dos lecciones con la misma fecha (como Lec05/Lec06 en la parte 1) | alta | cerrado | se mantiene: no afecta al contenido |
| `⟦A-L15P05⟧` | [Lec15 p.05](Fuentes/Texto/Lec15-es.md#s5) | `A` | «$`x_1,\dots,x_n`$ son funciones independientes» | «funciones incógnitas» | por el contexto se oponen a las «funciones dadas» | media | abierto | se deja como en la diapositiva; la lectura probable «incógnitas» se indica en la nota |
| `⟦A-L15P13⟧` | [Lec15 p.13–14](Fuentes/Texto/Lec15-es.md#s13) | `A` | $`x(t)=(x_1,\dots,x_n)^T`$, $`\det x(t)=W(t)`$ | la matriz $`(x_1(t)\ \dots\ x_n(t))`$ | la matriz se escribe como un vector columna con la misma letra | alta | resuelto | aceptado: la matriz $`X(t)=(x_1(t)\ \dots\ x_n(t))`$ — [Teorema de las propiedades de las soluciones de un sistema lineal homogéneo](<Conceptos/Teorema de las propiedades de las soluciones de un sistema lineal homogéneo.md>) |
| `⟦M-L15P14⟧` | [Lec15 p.14](Fuentes/Texto/Lec15-es.md#s14) | `M` | de $`c_1^*x_1(t_0)+\dots+c_n^*x_n(t_0)=0`$ directamente «$`\Rightarrow`$ son linealmente dependientes» | + remisión a la unicidad | se omite un paso: igualdad en el punto $`\Rightarrow`$ identidad en $`(a,b)`$ | alta | resuelto | aceptado: el paso que falta (teorema 4.2.1 + corolario del teorema 4.1.1) se añade y se marca |
| `⟦M-L15P29⟧` | [Lec15 p.29](Fuentes/Texto/Lec15-es.md#s29) | `M` | «un vector $`\gamma\in\mathbb{R}^n`$, un número $`\lambda\in\mathbb{C}`$» | $`\gamma\in\mathbb{C}^n`$ | la diapositiva 32 usa $`\bar\gamma`$, es decir, $`\gamma`$ es complejo | media | abierto | se deja como en la diapositiva; la nota indica $`\gamma\in\mathbb{C}^n`$ como lectura probable |
| `⟦A-L15P35⟧` | [Lec15 p.35](Fuentes/Texto/Lec15-es.md#s35) | `A` | $`\gamma_m(t)=\sum_{i=0}^{k-1}a_{im}t^i`$ (componentes) frente al manuscrito $`\gamma_2=t\gamma_1`$, $`\gamma_3=t^2\gamma_1`$ | — | una misma letra para las componentes y para vectores distintos; el rango $`nk-k`$ sin demostración | media | abierto | se deja como en la diapositiva |
| `⟦S-L16P04⟧` | [Lec16 p.04–07](Fuentes/Texto/Lec16-es.md#s4) | `S` | la cabecera «Cap. 3. ED lineales de orden superior», numeración 4.5.x | «Cap. 4. Sistemas lineales de ED» | el capítulo de la cabecera no coincide con la numeración ni con el contenido (sistemas) | alta | resuelto | aceptado: el §5 pertenece al capítulo 4 |
| `⟦T-L16P05⟧` | [Lec16 p.05](Fuentes/Texto/Lec16-es.md#s5) | `T` | $`W(t)=W(t_0)e^{\int_{t_0}^{t_1}\mathrm{Tr}\,\mathbb{P}(\tau)d\tau}`$ | el límite superior $`t`$ | en la pizarra (diapositiva 11) el límite superior es $`t`$ | alta | resuelto | aceptado: el límite superior $`t`$ — [Fórmula de Ostrogradski–Liouville](<Conceptos/Fórmula de Ostrogradski–Liouville.md>) |
| `⟦T-L16P09⟧` | [Lec16 p.09](Fuentes/Texto/Lec16-es.md#s9) | `T` | «la fila $`n`$-ésima por $`(-p_n)`$» | $`(-p_{1n})`$ | a la derecha del determinante el factor es $`(-p_{1n})`$ | alta | resuelto | aceptado: $`(-p_{1n})`$ — [Fórmula de Ostrogradski–Liouville](<Conceptos/Fórmula de Ostrogradski–Liouville.md>) |

## Lo que no incluye la parte 2

- Las demostraciones del teorema 2.6.3 (solución completa y compacto) y del lema 3.3.3 (independencia lineal de los cuasimonomios) no están en las diapositivas (para el 3.3.3 solo se da la idea); véase [Lagunas](Examen/Lagunas.md).
- Los enunciados 2–5 de la «Justificación del método de Euler» ([Lec13 p.16](Fuentes/Texto/Lec13-es.md#s16)) y el caso de valores propios múltiples para sistemas ([Lec15 p.35](Fuentes/Texto/Lec15-es.md#s35)) se dan sin demostración.
- Al comprobar el renderizado (KaTeX 0.16), en las transcripciones de la **parte 1** se encontraron 4 fórmulas que no se analizan (doble subíndice/superíndice tras la salida en bruto del extractor): [Lec05 p.14](Fuentes/Texto/Lec05-es.md#s14) (`g_{n} _{p}`), [Lec06](Fuentes/Texto/Lec06-es.md) (`d^{m} ^{-1}`), [Lec07](Fuentes/Texto/Lec07-es.md) (`Lip_{x} ,_{lo} _{c}`, 2 lugares). Los archivos de la parte 1 no se modificaron; se recomienda cotejar estos puntos con el PDF.

---

# Etapa 2: cotejo con los renderizados y decisiones

Al redactar las notas de `Conceptos/` y `Ejemplos/`, cada fórmula utilizada de las **lecciones 1–16** se cotejó con la imagen de la página (PyMuPDF, 800–900 px; puntos dudosos a 1.6–2.2×). Resultados:

- se encontraron 11 puntos nuevos (tabla más abajo); 8 de ellos son lapsus en pizarras y diapositivas con una corrección inequívoca;
- se tomaron decisiones sobre los marcadores de la parte 1 (segunda tabla); las filas originales de la parte 1 de arriba no se modificaron;
- **las pizarras Lec02 pp.22–23, Lec03 pp.17–20 y Lec07 p.06 se renderizan con orientación normal en PyMuPDF** (rotación 0, matriz de transformación ordinaria). Los registros de la parte 1 para estas páginas se restauraron «por el sentido» y en algunos puntos son erróneos (por ejemplo, los casos particulares del teorema 1.3.4 en Lec03 p.20 y el final de la demostración del teorema 1.2.4 en Lec02 p.23); las notas usan cálculos reescritos a partir de la imagen. Los archivos `Источники/Текст/Lec01–09.md` no se modificaron.

Regla de formato: una corrección aceptada se muestra en la nota junto al marcador, y un callout `[!warning]` reproduce la versión de la diapositiva.

## Marcadores nuevos de la etapa 2

| ID | Diapositiva | Tipo | Cómo está escrito | Alternativas | Qué es dudoso | Confianza | Estado | Mi decisión |
|---|---|---|---|---|---|---|---|---|
| `⟦T-L01P19⟧` | [Lec01 p.19](Fuentes/Texto/Lec01-es.md#s19) | `T` | «las tangentes a las curvas integrales son perpendiculares al eje 0y» | «al eje 0x» (paralelas a 0y) | en $`y=0`$ la pendiente es $`k=+\infty`$ (p.18), la tangente es vertical | alta | resuelto | aceptado — [Ejemplo — campo de direcciones de y′ = x²∕y²](<Ejemplos/Ejemplo — campo de direcciones de y′ = x²∕y².md>) |
| `⟦T-L02P14⟧` | [Lec02 p.14](Fuentes/Texto/Lec02-es.md#s14) | `T` | $`x_0=\varphi^{-1}(x_0)`$ | $`\varphi^{-1}(y_0)`$ | se sigue de $`\varphi(\varphi^{-1}(y_0))=y_0`$ en la misma línea | alta | resuelto | aceptado — [Teorema de la función inversa para ecuaciones en forma simétrica](<Conceptos/Teorema de la función inversa para ecuaciones en forma simétrica.md>) |
| `⟦T-L02P21⟧` | [Lec02 p.21](Fuentes/Texto/Lec02-es.md#s21) | `T` | condición (3) del teorema de la función implícita: $`\frac{\partial F}{\partial y}(x_0,y_0)=0`$ | $`\neq0`$ | más abajo en la misma pizarra se comprueba $`\frac{\partial F}{\partial y}(x_0,y_0)\neq0`$ | alta | resuelto | aceptado — [Teorema de la integral suave](<Conceptos/Teorema de la integral suave.md>) |
| `⟦T-L02P23⟧` | [Lec02 p.23](Fuentes/Texto/Lec02-es.md#s23) | `T` | $`\frac{\partial u}{\partial x}=-\frac{\partial u}{\partial y}\cdot\frac mn`$ | sin el signo menos | por $`\frac{\partial u}{\partial x}n=\frac{\partial u}{\partial y}m`$; la línea siguiente usa «+» | alta | resuelto | aceptado — [Teorema de la integral suave](<Conceptos/Teorema de la integral suave.md>) |
| `⟦A-L03P06⟧` | [Lec03 p.06](Fuentes/Texto/Lec03-es.md#s6) | `A` | «la forma estándar de la integral general para ecuaciones de variables separables» | «separadas» | la observación está en la demostración del teorema 1.3.1 (variables separadas) | media | abierto | se deja como en la pizarra — [Ecuación con variables separadas](<Conceptos/Ecuación con variables separadas.md>) |
| `⟦M-L03P18⟧` | [Lec03 p.18–19](Fuentes/Texto/Lec03-es.md#s18) | `M` | en (S): $`f(w):=\frac{m w_y-n w_x}{n_x-m_y}`$, $`\mu=e^{\int f(w)dw}`$ | $`f(w):=\frac{n_x-m_y}{m w_y-n w_x}`$ | la comprobación al final de la demostración necesita la fracción inversa (también se obtiene en (N) y se usa en los casos particulares de la p.20) | alta | resuelto | aceptado — [Teorema de existencia de un factor integrante](<Conceptos/Teorema de existencia de un factor integrante.md>) |
| `⟦T-L05P12⟧` | [Lec05 p.12](Fuentes/Texto/Lec05-es.md#s12) | `T` | $`\lvert g'(t_m)-f(t,g(t))\rvert<\varepsilon`$ | $`g'(t)`$ | arriba, $`g'(t)=f(t_m,g(t_m))`$ para $`t\in[t_m,t_{m+1})`$ | alta | resuelto | aceptado — [Lema de la desigualdad para poligonales de Euler](<Conceptos/Lema de la desigualdad para poligonales de Euler.md>) |
| `⟦T-L05P17⟧` | [Lec05 p.17](Fuentes/Texto/Lec05-es.md#s17) | `T` | «de la continuidad uniforme se sigue la puntual» | «convergencia» | el paso deduce $`g_n(t)\to\varphi(t)`$ de $`g_n\rightrightarrows\varphi`$ | alta | resuelto | aceptado — [Teorema de Peano](<Conceptos/Teorema de Peano.md>) |
| `⟦T-L05P18⟧` | [Lec05 p.18](Fuentes/Texto/Lec05-es.md#s18) | `T` | $`\int_{t_0}^t(g_n'(t)-f(s,g_n(s)))ds`$ | $`g_n'(s)`$ | la variable de integración es $`s`$ | alta | resuelto | aceptado — [Teorema de Peano](<Conceptos/Teorema de Peano.md>) |
| `⟦T-L06P08⟧` | [Lec06 p.08](Fuentes/Texto/Lec06-es.md#s8) | `T` | $`\frac{dy_m}{dt}=f(t,y_1,\dots,y_{m-1})`$ | $`f(t,y_1,\dots,y_m)`$ | el segundo miembro de la ecuación de orden $`m`$ depende de $`y_1,\dots,y_m`$ | alta | resuelto | aceptado — [Reducción de una EDO de orden m a un sistema normal](<Conceptos/Reducción de una EDO de orden m a un sistema normal.md>) |
| `⟦S-L07P07⟧` | [Lec07 p.07](Fuentes/Texto/Lec07-es.md#s7) | `S` | el título «Criterio de lipschitzianidad (local) para funciones» | «condición suficiente» | el teorema 2.3.1 solo afirma «$`\Rightarrow`$» | alta | cerrado | se mantiene el título; las respuestas subrayan «$`\Rightarrow`$» — [Criterio de lipschitzianidad local](<Conceptos/Criterio de lipschitzianidad local.md>) |

## Decisiones sobre los marcadores de la parte 1

| ID | Resultado del cotejo y decisión | Estado |
|---|---|---|
| `⟦A-L01P04⟧` | no se usa en las notas | abierto |
| `⟦A-L01P05⟧` | la fórmula de las EDP no se incluyó en las notas | abierto |
| `⟦A-L01P13⟧` | los exponentes de $`\mathbb{R}`$ son ilegibles; [Ejemplo — falta de unicidad para y′ = 2√y](<Ejemplos/Ejemplo — falta de unicidad para y′ = 2√y.md>) sigue la transcripción | abierto |
| `⟦F-L03P06⟧` | los límites $`x_0`$, $`y_0`$ de la pizarra se leen con claridad; la fórmula es correcta | resuelto |
| `⟦F-L04P08⟧` | $`f(x,\varphi(s))`$ está impreso **en la propia diapositiva** (errata de la fuente, no solo de la capa de texto); se acepta $`f(s,\varphi(s))`$, marcado en [Solución de la ecuación integral](<Conceptos/Solución de la ecuación integral.md>) | resuelto |
| `⟦F-L04P11⟧` | la pizarra tiene claramente $`\varphi\in C^1(G)`$; se transcribe como en la pizarra | resuelto |
| `⟦F-L05P09⟧` | cotejado con el renderizado | resuelto |
| `⟦F-L05P10⟧` | cotejado con el renderizado | resuelto |
| `⟦F-L05P16⟧` | al final del punto 2 la pizarra dice «queda demostrada la acotación uniforme» (lapsus); se acepta «equicontinuidad», marcado en [Lema de la acotación uniforme y equicontinuidad de las poligonales de Euler](<Conceptos/Lema de la acotación uniforme y equicontinuidad de las poligonales de Euler.md>) | resuelto |
| `⟦F-L05P17⟧` | cotejado con el renderizado; el lapsus pasa a `⟦T-L05P17⟧` | resuelto |
| `⟦F-L05P18⟧` | cotejado con el renderizado; el lapsus pasa a `⟦T-L05P18⟧` | resuelto |
| `⟦F-L07P08⟧` | cotejado con el renderizado ($`L=n\cdot M`$; en las pizarras la dimensión se denota $`n`$) | resuelto |
| `⟦F-L08P02⟧` | fórmula humorística de la cita del día; no se usa en las notas | cerrado |
| `⟦F-L08P10⟧` | cotejado con el renderizado ($`R`$ viene dado por las desigualdades no estrictas $`\le`$) | resuelto |
| `⟦F-L08P12⟧` | cotejado con el renderizado | resuelto |
| `⟦F-L09P10⟧` | cotejado con el renderizado | resuelto |
| `⟦F-L09P14⟧` | cotejado con el renderizado | resuelto |
| `⟦G-L06P04⟧` | la página es la portada del capítulo «Capítulo 2. Sistemas de ecuaciones diferenciales»; no hay laguna | resuelto |
| `⟦S-L02P07⟧` | las notas usan la numeración impresa (1.2.2)/(1.2.3), marcado | resuelto |
| `⟦S-L03P00⟧` | no afecta a las notas | cerrado |
| `⟦S-L05P08⟧` | se acepta $`h=\min\{a,\frac bM\}`$, marcado en [Lema de las propiedades de las poligonales de Euler](<Conceptos/Lema de las propiedades de las poligonales de Euler.md>) | resuelto |
| `⟦U-L02P22⟧` | la página se renderiza con orientación normal; las notas se cotejaron con la imagen | resuelto |
| `⟦U-L02P23⟧` | lo mismo; la transcripción de la parte 1 de esta pizarra es errónea, [Teorema de la integral suave](<Conceptos/Teorema de la integral suave.md>) sigue la imagen | resuelto |
| `⟦U-L03P17⟧` | lo mismo para las pp.17–20; [Teorema de existencia de un factor integrante](<Conceptos/Teorema de existencia de un factor integrante.md>) y [Método del factor integrante](<Conceptos/Método del factor integrante.md>) siguen la imagen | resuelto |
| `⟦U-L03P18⟧` | véase `⟦U-L03P17⟧` | resuelto |
| `⟦U-L03P19⟧` | véase `⟦U-L03P17⟧` | resuelto |
| `⟦U-L03P20⟧` | véase `⟦U-L03P17⟧`; en la parte 1 las fracciones de los casos particulares están mal escritas | resuelto |
| `⟦U-L07P06⟧` | la página se renderiza con orientación normal; [Matriz jacobiana](<Conceptos/Matriz jacobiana.md>) se cotejó con la imagen | resuelto |

---

# Etapa 4: reparación de fórmulas en las transcripciones de la parte 1

Al preparar las traducciones y la vista de GitHub, las fórmulas de **38 diapositivas impresas** de las lecciones 1–9, que la parte 1 había tomado de la capa de texto distorsionada (fracciones como `dy dx`, `Lip_{x} ,_{lo} _{c}`, determinantes y sistemas rotos), se reescribieron en LaTeX correcto. La forma correcta procede de las imágenes de las páginas cotejadas en la etapa 2 (las mismas fórmulas figuran en las notas de `Conceptos/`). El texto ruso de las diapositivas no se modificó; las anotaciones manuscritas de estas diapositivas se añaden con palabras («Manuscrito: …»).

- Secciones reparadas: Lec01 pp. 7–12, 14, 15, 18; Lec02 pp. 6, 8, 20; Lec03 pp. 8, 10, 15; Lec04 p. 7; Lec05 pp. 4, 8, 11, 13, 14; Lec06 pp. 5, 6, 9, 13–16; Lec07 pp. 4, 5, 7; Lec08 pp. 4, 8, 11; Lec09 pp. 4, 5, 8, 11.
- Las cuatro fórmulas que KaTeX antes no analizaba (Lec05 p. 14, Lec06 p. 5, Lec07 pp. 5 y 7) ahora se muestran.
- En Lec05 p. 8 se restituye la notación de la diapositiva $`h=\min\{a,\frac bm\}`$ (en la parte 1 se había sustituido sin aviso por $`\frac bM`$); el marcador `⟦S-L05P08⟧` y la decisión sobre él no cambian.
