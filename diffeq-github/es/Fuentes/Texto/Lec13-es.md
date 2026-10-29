---
title: Lección 13
type: transcripción-fuente
lecture: 13
date: 2025-12-04
tags:
- diffeq
- lección
- fuente
- parte-2
---
# Lección 13 — Solución general de una EDLH-n, método de Euler: polinomio característico, cuasimonomios, paso a un SFS real

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Fuentes/Texto/Lec13-es.md`](../../../../diffeq/es/Fuentes/Texto/Lec13-es.md). Edite la fuente, no este archivo.

> [!NOTE]
> **Fuente y numeración**
>
> Archivo `Источники/PDF/Lec13.pdf` (nombre original `ode25_26_lecture_13_notes.pdf`), **17 páginas de PDF**. La numeración `## Diapositiva N` y `^sN` sigue las páginas físicas del PDF; los mismos números se usan en `#page=N`.
> 8 diapositivas impresas (contador `k / 8`), 9 pizarras manuscritas (páginas 5–7, 9, 10, 13–15, 17).
> Fecha en la portada: 4 de diciembre de 2025. Véase también [MANIFEST](<../Manifiesto de fuentes.md>) y [Registro de incidencias](<../../Registro de incidencias.md>).

---

<a id="s1"></a>

## Diapositiva 1 — Ecuaciones diferenciales

*PDF: página 1 de `Lec13.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa (portada), 1 / 8.*

Ecuaciones diferenciales. Lección 13. 4 de diciembre de 2025. © D. E. Apushkinskaya (RUDN).

---

<a id="s2"></a>

## Diapositiva 2 — Cita del día:

*PDF: página 2 de `Lec13.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa, 2 / 8. Las dos ilustraciones de la cita (un dragón con gafas ante un portátil; un fotograma de película) son decorativas y no se extrajeron.*

- ¿Cómo sabré que él [~~el director de tesis~~ el dragón] me ha elegido?
- Intentará matarte.

(Avatar)

---

<a id="s3"></a>

## Diapositiva 3 — Objetivo de la lección:

*PDF: página 3 de `Lec13.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: diapositiva impresa, 3 / 8.*

- Demostraremos el teorema sobre la solución general de las ecuaciones lineales homogéneas de orden $`n`$.
- Daremos una serie de enunciados que justifican el método de Euler para resolver una ecuación lineal homogénea de orden $`n`$ con coeficientes constantes.

---

<a id="s4"></a>

## Diapositiva 4 — Solución general de una EDLH-n

*PDF: página 4 de `Lec13.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Cap. 3. ED lineales de orden superior / (EDLH-$`n`$). Tipo de página: diapositiva impresa, 4 / 8.*

**Teorema 3.2.4** Sea $`\varphi_1, \dots, \varphi_n`$ un sistema fundamental de soluciones de la EDLH-n.

Entonces para toda solución $`x(t)`$ de la EDLH-n existe un *único* conjunto de constantes $`c_1, \dots, c_n`$ tal que

```math
x(t) = c_1\varphi_1(t) + \dots + c_n\varphi_n(t).
```

**Corolario 3.2.3** Un SFS es una base del espacio lineal de soluciones de la EDLH-n.

**Conclusión:** Para hallar todas las soluciones de la EDLH-n basta con hallar un SFS.

---

<a id="s5"></a>

## Diapositiva 5 — Demostración del teorema 3.2.4 (comienzo)

*PDF: página 5 de `Lec13.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

Demostración (teorema 3.2.4)

Consideremos $`x(t)`$, una solución arbitraria de la EDLH-$`n`$, y tomemos un punto arbitrario $`t_0 \in (a,b)`$

Planteamos el sistema algebraico lineal con incógnitas $`c_1, \dots, c_n`$

```math
\begin{cases}
c_1\varphi_1(t_0) + \dots + c_n\varphi_n(t_0) = x(t_0)\\
c_1\varphi_1'(t_0) + \dots + c_n\varphi_n'(t_0) = x'(t_0)\\
\dots\dots\dots\dots\dots\dots\dots\dots\\
c_1\varphi_1^{(n-1)}(t_0) + \dots + c_n\varphi_n^{(n-1)}(t_0) = x^{(n-1)}(t_0)
\end{cases}
```

$`\Rightarrow`$ El determinante de la matriz de coeficientes de este sistema

```math
\begin{vmatrix} \varphi_1(t_0) & \dots & \varphi_n(t_0)\\ \varphi_1'(t_0) & \dots & \varphi_n'(t_0)\\ \dots & \dots & \dots\\ \varphi_1^{(n-1)}(t_0) & \dots & \varphi_n^{(n-1)}(t_0) \end{vmatrix} \neq 0 \;\Rightarrow
```

---

<a id="s6"></a>

## Diapositiva 6 — Demostración del teorema 3.2.4 (continuación)

*PDF: página 6 de `Lec13.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

$`\Rightarrow \exists`$ un único conjunto $`\tilde c_1, \tilde c_2, \dots, \tilde c_n`$ y

$`\tilde x(t) = \tilde c_1\varphi_1(t) + \dots + \tilde c_n\varphi_n(t)`$ es solución de la EDLH-$`n`$ por ser combinación lineal de soluciones

```math
\left.\begin{array}{l}
\tilde x(t_0) = \tilde c_1\varphi_1(t_0) + \dots + \tilde c_n\varphi_n(t_0) = x(t_0)\\
\tilde x'(t_0) = x'(t_0)\\
\dots\dots\dots\dots\\
\tilde x^{(n-1)}(t_0) = x^{(n-1)}(t_0)
\end{array}\right\}
\Rightarrow \text{por el teorema de unicidad} \;\Downarrow\; \tilde x(t) \equiv x(t)
```

$`\Rightarrow x(t) = \tilde c_1\varphi_1(t) + \dots + \tilde c_n\varphi_n(t)`$

Demostremos ahora que tal descomposición es única.

Supongamos que existen

---

<a id="s7"></a>

## Diapositiva 7 — Demostración del teorema 3.2.4 (final)

*PDF: página 7 de `Lec13.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

```math
\left.\begin{array}{l}
x(t) = c_1\varphi_1(t) + \dots + c_n\varphi_n(t)\\
x(t) = \tilde c_1\varphi_1(t) + \dots + \tilde c_n\varphi_n(t)
\end{array}\right\} \Rightarrow
```

```math
\left.\begin{array}{l}
\Rightarrow 0 = (c_1 - \tilde c_1)\varphi_1(t) + \dots + (c_n - \tilde c_n)\varphi_n(t)\\
\varphi_1, \varphi_2, \dots, \varphi_n \text{ son linealmente independientes}
\end{array}\right\} \Rightarrow
```

```math
\Rightarrow \left.\begin{array}{l} c_1 - \tilde c_1 = 0\\ c_2 - \tilde c_2 = 0\\ \quad\vdots\\ c_n - \tilde c_n = 0 \end{array}\right\}
\Rightarrow \text{la descomposición según } (\varphi_1, \dots, \varphi_n) \text{ es única} \;∎
```

---

<a id="s8"></a>

## Diapositiva 8 — §3. Método de Euler

*PDF: página 8 de `Lec13.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Cap. 3 / §3. Método de Euler. Tipo de página: diapositiva impresa, 5 / 8.*

```math
L(x) := x^{(n)} + a_1x^{(n-1)} + \dots + a_nx
```

```math
L(e^{\lambda t}) = \lambda^n e^{\lambda t} + a_1\lambda^{n-1}e^{\lambda t} + \dots + a_ne^{\lambda t} = e^{\lambda t}p_n(\lambda)
```

**Definición 3.3.1** $`p_n(\lambda) = \lambda^n + a_1\lambda^{n-1} + \dots + a_n`$ se llama *polinomio característico*.

**Lema 3.3.1**

```math
x(t) = e^{\lambda t} - \text{solución de la EDLH-n} \quad \Leftrightarrow \quad p_n(\lambda) = 0
```

**Lema 3.3.2** $`\lambda_0`$ es raíz de $`p_n(\lambda)`$ de multiplicidad $`m > 1`$ $`\quad\Rightarrow\quad`$ $`e^{\lambda t}, te^{\lambda t}, \dots, t^{m-1}e^{\lambda t}`$ son soluciones de la EDLH-n.

> [!WARNING]
> **⟦A-L13P08⟧ En el lema 3.3.2 la raíz se denota $`\lambda_0`$, mientras que en las funciones aparece $`\lambda`$ (sin índice). La diapositiva no dice explícitamente que $`a_1,\dots,a_n`$ sean constantes; esto se sigue solo del [objetivo de la lección](#s3) («con coeficientes constantes»). Se transcribe como en la diapositiva.**
>

---

<a id="s9"></a>

## Diapositiva 9 — Demostración del lema 3.3.2 (comienzo)

*PDF: página 9 de `Lec13.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

Demostración (lema 3.3.2):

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

*(los coeficientes $`a_1`$ y $`a_n`$ están rodeados con un círculo y unas flechas indican que se introducen bajo el signo $`\partial^k/\partial\lambda^k`$)*

```math
= \frac{\partial^k}{\partial\lambda^k}\bigl[L(e^{\lambda t})\bigr] = \frac{\partial^k}{\partial\lambda^k}\bigl(e^{\lambda t}\cdot p_n(\lambda)\bigr)
```

Recordemos la fórmula de Leibniz para la derivada $`k`$-ésima de un producto de dos funciones

```math
(u\cdot v)^{(k)} = \sum_{i=0}^{k} C_k^i\, u^{(i)}v^{(k-i)} = \sum_{i=0}^{k} \frac{k!}{i!(k-i)!}\, u^{(i)}v^{(k-i)}
```

---

<a id="s10"></a>

## Diapositiva 10 — Demostración del lema 3.3.2 (final)

*PDF: página 10 de `Lec13.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

Ejemplo: $`k = 1`$ $`\quad (u\cdot v)' = \sum\limits_{i=0}^{1} C_1^i\, u^{(i)}v^{(1-i)} =`$

```math
= C_1^0\, u\cdot v' + C_1^1\, u'\cdot v = \frac{1!}{0!\,1!}\, u\cdot v' + \frac{1!}{1!\,0!}\, u'v = uv' + u'v
```

```math
L(t^ke^{\lambda t}) = \sum_{i=0}^{k} C_k^i\,(p_n(\lambda))^{(i)}\cdot\frac{\partial^{(k-i)}}{\partial\lambda^{(k-i)}}(e^{\lambda t})
```

```math
p_n(\lambda) = \lambda^n + a_1\lambda^{n-1} + \dots + a_n
```

Por hipótesis $`\lambda_0`$ es raíz de $`p_n(\lambda)`$ de multiplicidad $`m > 1`$

$`\Rightarrow`$ si $`k \le m-1`$ y $`\lambda = \lambda_0`$

```math
p_n(\lambda_0) = p_n'(\lambda_0) = \dots = p_n^{(m-1)}(\lambda_0) = 0
```

$`\Rightarrow`$ para $`k \le m-1`$ $`\quad L(t^ke^{\lambda t}) = 0`$ ∎

---

<a id="s11"></a>

## Diapositiva 11 — Cuasimonomios y su independencia lineal

*PDF: página 11 de `Lec13.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Cap. 3 / §3. Método de Euler. Tipo de página: diapositiva impresa, 6 / 8, con anotaciones manuscritas.*

*Anotación manuscrita (en azul):* $`\lambda_1`$ es raíz de $`p_n(\lambda)`$ de multiplicidad $`k_1`$ $`\Rightarrow (\lambda_1, k_1)`$ $`\Rightarrow e^{\lambda_1 t}, te^{\lambda_1 t}, \dots, t^{k_1-1}e^{\lambda_1 t}`$

*Anotación manuscrita (en rojo):* $`\lambda_2`$ es raíz de $`p_n(\lambda)`$ de multiplicidad $`k_2`$ $`\Rightarrow (\lambda_2, k_2)`$ $`\Rightarrow e^{\lambda_2 t}, te^{\lambda_2 t}, \dots, t^{k_2-1}e^{\lambda_2 t}`$

**Definición 3.3.2** Una función $`t^ke^{\lambda t}`$ se llama *cuasimonomio*.

**Lema 3.3.3** Sea dado un conjunto de pares distintos $`(k_1, \lambda_1), \dots, (k_m, \lambda_m)`$, donde $`k_i \geqslant 0`$.

Entonces las funciones $`t^{k_1}e^{\lambda_1 t}, \dots, t^{k_m}e^{\lambda_m t}`$ son linealmente independientes en $`\mathbb{R}`$.

*Anotación manuscrita (bajo el lema):* **Idea de la demostración:** inducción sobre el número $`S`$, que es igual al número de valores distintos $`\lambda`$ del conjunto.

> [!NOTE]
> **La capa de texto del PDF da «$`k_i > 0`$», y la imagen de la diapositiva muestra $`k_i \geqslant 0`$. Se transcribe según la imagen.**
>

---

<a id="s12"></a>

## Diapositiva 12 — Paso a un SFS real

*PDF: página 12 de `Lec13.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Cap. 3 / §3. Método de Euler. Tipo de página: diapositiva impresa, 7 / 8, con anotaciones manuscritas.*

*Anotación manuscrita (sobre el lema):* **Observación** las raíces de $`p_n(\lambda)`$ pueden ser complejas $`\Rightarrow \lambda \in \mathbb{C} \Rightarrow`$ los enunciados de los lemas 3.3.1–3.3.3 siguen siendo válidos

**Lema 3.3.4** Sean $`y_1, \dots, y_n`$ un sistema fundamental de soluciones de la EDLH-n. Supongamos además que $`y_1 = \overline{y}_2`$. Pongamos

```math
\psi_1 = \frac{y_1 + y_2}{2}, \qquad \psi_2 = \frac{y_1 - y_2}{2i}.
```

Entonces $`\psi_1, \psi_2, y_3, \dots, y_n`$ también es un sistema fundamental de soluciones.

*Anotación manuscrita (bajo el lema):*

```math
\left.\begin{array}{l} y_1(t) = a(t) + ib(t)\\ y_2(t) = a(t) - ib(t) \end{array}\right\} \Rightarrow y_1 = \overline{y_2}
```

---

<a id="s13"></a>

## Diapositiva 13 — Demostración del lema 3.3.4 (comienzo)

*PDF: página 13 de `Lec13.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

Demostración (lema 3.3.4):

① $`\psi_1, \psi_2`$ son soluciones de la EDLH-$`n`$, pues son combinaciones lineales de soluciones

② Consideremos los wronskianos

```math
\Phi = \begin{pmatrix} y_1 & y_2 & \dots & y_n\\ y_1' & y_2' & \dots & y_n'\\ \dots & \dots & \dots & \dots\\ y_1^{(n-1)} & y_2^{(n-1)} & \dots & y_n^{(n-1)} \end{pmatrix}
\qquad
\Psi = \begin{pmatrix} \psi_1 & \psi_2 & y_3 & \dots & y_n\\ \psi_1' & \psi_2' & y_3' & \dots & y_n'\\ \dots & \dots & \dots & \dots & \dots\\ \psi_1^{(n-1)} & \psi_2^{(n-1)} & y_3^{(n-1)} & \dots & y_n^{(n-1)} \end{pmatrix}
```

$`y_1, \dots, y_n`$ es un SFS $`\Rightarrow \det\Phi \neq 0`$ $`\qquad`$ *(enmarcado)* Mostremos que $`\det\Psi \neq 0`$

Introducimos la matriz

```math
K = \begin{pmatrix} \frac12 & \frac{1}{2i} & \\ \frac12 & -\frac{1}{2i} & \mathbb{O} \\ & & \\ \mathbb{O} & & \begin{matrix} 1 & & \mathbb{O}\\ & \ddots & \\ \mathbb{O} & & 1 \end{matrix} \end{pmatrix}_{n\times n}
```

> [!NOTE]
> **La abreviatura «ЛОДУ-$`n`$» de esta pizarra significa lo mismo que ОЛДУ-$`n`$/ОДЛУ-$`n`$ en las diapositivas (⟦S-L12P05⟧); esta traducción las traduce todas como EDLH.**
>

---

<a id="s14"></a>

## Diapositiva 14 — Demostración del lema 3.3.4 (final)

*PDF: página 14 de `Lec13.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

```math
\det K = \det\begin{pmatrix} \frac12 & \frac{1}{2i}\\ \frac12 & -\frac{1}{2i} \end{pmatrix}\cdot 1 = -\frac{1}{4i} - \frac{1}{4i} = -\frac{1}{2i} \neq 0
```

```math
\det\Psi = \underbrace{\det\Phi}_{\neq 0}\cdot\underbrace{\det K}_{\neq 0} \neq 0
```

Es decir, $`\psi_1, \psi_2, y_3, \dots, y_n`$ son soluciones de la EDLH-$`n`$ y su wronskiano $`\neq 0`$

$`\Rightarrow \psi_1, \psi_2, y_3, \dots, y_n`$ son linealmente independientes

$`\Rightarrow \psi_1, \psi_2, y_3, \dots, y_n`$ forman un SFS ∎

> [!NOTE]
> **La igualdad $`\Psi = \Phi K`$ no se escribe explícitamente en la pizarra; solo se usa $`\det\Psi = \det\Phi\cdot\det K`$.**
>

---

<a id="s15"></a>

## Diapositiva 15 — Raíces del polinomio característico: cuatro casos

*PDF: página 15 de `Lec13.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

```math
L(x) = x^{(n)} + a_1x^{(n-1)} + \dots + a_nx = 0
```

```math
p_n(\lambda) = \lambda^n + a_1\lambda^{n-1} + \dots + a_n
```

**Raíces de $`p_n(\lambda)`$**

1. Todas las raíces $`\in \mathbb{R}`$, $`\lambda_i \neq \lambda_j`$ si $`i \neq j`$, y simples
2. Todas las raíces $`\in \mathbb{R}`$, pero entre ellas hay múltiples
3. Hay raíces $`\in \mathbb{C}`$, $`\begin{cases}\lambda_1 = \alpha + i\beta\\ \lambda_2 = \alpha - i\beta\end{cases}`$, pero no son múltiples
4. Hay raíces $`\in \mathbb{C}`$ y entre ellas hay múltiples

---

<a id="s16"></a>

## Diapositiva 16 — Justificación del método de Euler

*PDF: página 16 de `Lec13.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Sección: Cap. 3 / §3. Método de Euler. Tipo de página: diapositiva impresa, 8 / 8.*

1. Hallamos todas las raíces del polinomio característico $`p_n(\lambda)`$;
2. $`\forall i`$ $`\lambda_i \in \mathbb{R}`$ y $`\lambda_1 \neq \lambda_2 \neq \dots \neq \lambda_n`$.
   Entonces las funciones $`e^{\lambda_1 t}, \dots, e^{\lambda_n t}`$ forman un SFS.
3. $`\forall i`$ $`\lambda_i \in \mathbb{R}`$ y $`\lambda_0`$ es raíz de multiplicidad $`m > 1`$.
   Entonces las $`m`$ funciones $`e^{\lambda_0 t}, te^{\lambda_0 t}, t^2e^{\lambda_0 t}, \dots, t^{m-1}e^{\lambda_0 t}`$ son soluciones linealmente independientes de la ecuación.
4. $`\lambda_0 = \alpha \pm \beta i`$ es un par de raíces complejas de $`p_n(\lambda)`$.
   Entonces las funciones $`e^{\alpha t}\cos(\beta t)`$ y $`e^{\alpha t}\sin(\beta t)`$ son soluciones linealmente independientes de la ecuación.
5. $`\lambda_0 = \alpha \pm \beta i`$ es un par de raíces complejas de $`p_n(\lambda)`$ de multiplicidad $`m > 1`$.
   Entonces las $`2m`$ funciones $`e^{\alpha t}\cos(\beta t), e^{\alpha t}\sin(\beta t), te^{\alpha t}\cos(\beta t), te^{\alpha t}\sin(\beta t), \dots, t^{m-1}e^{\alpha t}\cos(\beta t), t^{m-1}e^{\alpha t}\sin(\beta t)`$ son soluciones linealmente independientes de la ecuación.

---

<a id="s17"></a>

## Diapositiva 17 — Un par de raíces complejas: soluciones reales

*PDF: página 17 de `Lec13.pdf` — los PDF se guardan localmente y no están en el repositorio.*

*Tipo de página: pizarra manuscrita.*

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
