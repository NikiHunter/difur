---
id: filippov-theory
type: filippov-theory
tags:
- filippov
- added-by-claude
- ode/first-order-methods
added_by: claude
---
# Filippov — teoría

> [!NOTE]
> Versión para GitHub, generada por `scripts/build_views.py` a partir de la bóveda de Obsidian [`diffeq/es/Filippov/Filippov — teoría.md`](<../../../diffeq/es/Filippov/Filippov — teoría.md>). Edite la fuente, no este archivo.

Idiomas: [RU](<../../ru/Филиппов/Филиппов — теория.md>) · [EN](<../../en/Filippov/Filippov — theory.md>) · **ES**

> [!NOTE]
> **Resumen de Claude — no procede de las clases**
>
> Teoría breve para los problemas resueltos del libro de problemas de A. F. Filippov: solo lo que necesitan las soluciones, con mis propias palabras. Los pasos de las soluciones enlazan con las secciones de esta nota. La teoría completa con demostraciones está en la base de conocimientos del curso (las otras ramas de este repositorio).

Navegación: [índice](<Filippov — índice.md>) · [§1](<Filippov §1 — Isoclinas.md>) · [§2](<Filippov §2 — Ecuaciones de variables separables.md>) · [§4](<Filippov §4 — Ecuaciones homogéneas.md>) · [§5](<Filippov §5 — Ecuaciones lineales de primer orden.md>) · [§6](<Filippov §6 — Ecuaciones exactas y factor integrante.md>)

## Campo de direcciones e isoclinas

La ecuación $`y'=f(x,y)`$ asigna a cada punto $`(x,y)`$ una dirección de pendiente $`f(x,y)`$: el **campo de direcciones**. Una curva integral es tangente al campo en cada uno de sus puntos.

Una **isoclina** es una curva $`f(x,y)=k`$: a lo largo de ella la pendiente del campo es la misma e igual a $`k`$. Para esbozar las soluciones:
1. Trazar varias isoclinas y, sobre cada una, trazos cortos de pendiente $`k`$.
2. Marcar la isoclina $`k=0`$ (tangentes horizontales) y las curvas donde $`f=\infty`$ (tangentes verticales).
3. Buscar isoclinas que sean ellas mismas curvas integrales: una isoclina recta $`y=ax+b`$ con $`k=a`$ es una solución.
4. Ver dónde $`y'>0`$ (las soluciones crecen) y dónde $`y'<0`$ (decrecen), dónde están los extremos y los puntos de inflexión (véase [Extremos y puntos de inflexión de las soluciones](#extremos-y-puntos-de-inflexión-de-las-soluciones)) y si el campo tiene simetrías.
5. Trazar curvas tangentes a los trazos, recordando la [unicidad](#existencia-y-unicidad): donde se cumple, las curvas integrales no se cortan.

Si la ecuación no está resuelta respecto de $`y'`$, $`F(x,y,y')=0`$, las isoclinas son las curvas $`F(x,y,k)=0`$.

## Extremos y puntos de inflexión de las soluciones

Sea $`f`$ diferenciable. A lo largo de una solución $`y'=f(x,y)`$, luego
```math
y''=f'_x+f'_y\,y'=f'_x+f\,f'_y.
```
- Los **extremos** de las soluciones están en la isoclina $`f(x,y)=0`$. En un punto así $`y''=f'_x`$: si $`f'_x<0`$ es un máximo, si $`f'_x>0`$ un mínimo (si $`f'_x=0`$ hacen falta derivadas de orden superior).
- Los **puntos de inflexión** están en la curva $`f'_x+f\,f'_y=0`$, donde $`y''`$ cambia de signo. Si esa curva es ella misma una curva integral, no da puntos de inflexión: las demás soluciones no la cortan.
- Para una ecuación $`F(x,y,y')=0`$: $`y''=-\dfrac{F'_x+F'_y\,y'}{F'_{y'}}`$.

## Ecuaciones de variables separables

La forma $`y'=f(x)\,g(y)`$ o $`M_1(x)M_2(y)\,dx+N_1(x)N_2(y)\,dy=0`$.

1. Dividir entre $`g(y)`$ (respectivamente entre $`N_1(x)M_2(y)`$): $`\dfrac{dy}{g(y)}=f(x)\,dx`$ — las variables quedan separadas.
2. Integrar: $`\displaystyle\int\frac{dy}{g(y)}=\int f(x)\,dx+C`$ — la integral general.
3. Comprobar si se perdieron soluciones al dividir (véase [Soluciones perdidas y singulares](#soluciones-perdidas-y-singulares)).
4. En un problema de Cauchy, sustituir la condición inicial y hallar $`C`$.

Conviene escribir la constante de la forma que simplifique la respuesta: $`\ln|y|=\ln|x|+\ln C`$ en lugar de $`\ln|y|=\ln|x|+C`$.

## Soluciones perdidas y singulares

Dividir entre una expresión que puede anularse hace perder soluciones.
- Las raíces $`y=b`$ de $`g(b)=0`$ son soluciones constantes de $`y'=f(x)g(y)`$. Se comprueban aparte: a menudo están incluidas en la respuesta general para $`C=0`$ (o tras renombrar la constante); si no, se escriben aparte.
- En la forma simétrica $`M\,dx+N\,dy=0`$ hay que comprobar también las rectas $`x=a`$: la recta $`x=a`$ es una curva integral si $`N(a,y)\equiv0`$ (entonces $`dx=0`$ y la ecuación se cumple).
- Una **solución singular** es una solución en cada punto de la cual falla la unicidad (por el punto pasa otra solución). Ejemplo: $`y'=3\sqrt[3]{y^2}`$ e $`y=0`$ (problema 55).

## Existencia y unicidad

**Teorema.** Si $`f(x,y)`$ y $`f'_y(x,y)`$ son continuas en un dominio $`D`$, por cada punto $`(x_0,y_0)\in D`$ pasa exactamente una solución del problema de Cauchy $`y'=f(x,y)`$, $`y(x_0)=y_0`$ (en algún intervalo alrededor de $`x_0`$).

Consecuencias:
- en un dominio así las curvas integrales no se cortan ni se tocan;
- si $`f'_y`$ no está acotada cerca de un punto (como la de $`\sqrt[3]{y^2}`$ en $`y=0`$), la unicidad puede fallar: por el punto pasan varias soluciones, y las soluciones se pueden «pegar».

## Reducción a variables separables mediante un cambio

El cambio $`z=ax+by+c`$ transforma la ecuación $`y'=f(ax+by+c)`$ en una de variables separables:
```math
z'=a+b\,y'=a+b\,f(z),\qquad \frac{dz}{a+b\,f(z)}=dx.
```
Las raíces $`a+b\,f(z_0)=0`$ dan soluciones rectas $`ax+by+c=z_0`$.

El mismo recurso funciona cuando en la ecuación aparece una sola combinación, como $`y-x`$ o $`x+2y`$ (problemas 62–65), y cuando un cambio $`z=\varphi(y)`$ hace la ecuación separable (problema 67: $`z=y^3`$).

## Ecuaciones homogéneas

Una ecuación $`y'=f\!\left(\dfrac yx\right)`$ se llama **homogénea**. También lo es una ecuación $`M\,dx+N\,dy=0`$ en la que $`M`$ y $`N`$ son funciones homogéneas del mismo grado: $`M(tx,ty)=t^mM(x,y)`$, $`N(tx,ty)=t^mN(x,y)`$.

1. Cambio $`y=ux`$, $`y'=u+xu'`$: $`u+xu'=f(u)`$, es decir, $`x\,u'=f(u)-u`$ — las variables se separan: $`\dfrac{du}{f(u)-u}=\dfrac{dx}{x}`$.
2. Las raíces $`f(u_0)=u_0`$ dan soluciones-rayo $`y=u_0x`$: comprobar si se perdieron.
3. Comprobar la recta $`x=0`$ (dividimos entre $`x`$) en la forma simétrica.
4. Volver a $`y`$: $`u=\dfrac yx`$.

A veces conviene más $`x=vy`$ (cuando $`\dfrac xy`$ se expresa más fácilmente).

## Ecuaciones reducibles a homogéneas

```math
y'=f\!\left(\frac{a_1x+b_1y+c_1}{a_2x+b_2y+c_2}\right).
```
- Si las rectas $`a_1x+b_1y+c_1=0`$ y $`a_2x+b_2y+c_2=0`$ se cortan en un punto $`(x_0,y_0)`$, la traslación $`x=X+x_0`$, $`y=Y+y_0`$ elimina los términos independientes: resulta una ecuación homogénea para $`Y(X)`$.
- Si las rectas son paralelas ($`a_1b_2=a_2b_1`$), entonces $`a_2x+b_2y`$ es proporcional a $`a_1x+b_1y`$, y el cambio $`z=a_1x+b_1y`$ da una [ecuación de variables separables](#reducción-a-variables-separables-mediante-un-cambio).
- La misma traslación ayuda cuando las fracciones de la ecuación tienen un denominador común de la forma $`x-x_0`$ (problemas 119, 120).

## Ecuaciones homogéneas generalizadas

Una ecuación es **homogénea generalizada** si el cambio $`y=z^m`$ la vuelve homogénea. El número $`m`$ se halla así: se asigna a $`x`$ y $`dx`$ la dimensión $`1`$, a $`y`$ y $`dy`$ la dimensión $`m`$ (entonces $`y'`$ tiene dimensión $`m-1`$), y se exige que todos los términos de la ecuación tengan la misma dimensión.

Conocido $`m`$, conviene hacer directamente el cambio $`y=u\,x^m`$: equivale a $`y=z^m`$, $`z=vx`$ con $`u=v^m`$, y las variables se separan enseguida. Si no existe un $`m`$ adecuado, la ecuación no es homogénea generalizada.

## Rayos y curvas integrales de una ecuación homogénea

Para $`y'=f\!\left(\dfrac yx\right)`$ la dirección del campo a lo largo de un rayo $`y=kx`$ es constante, de modo que las isoclinas son rayos. La tangente del ángulo desde el rayo $`y=kx`$ hasta una curva integral que lo corta es
```math
\operatorname{tg}\theta=\frac{f(k)-k}{1+k\,f(k)}
```
(la tangente de una diferencia de ángulos: el rayo tiene pendiente $`k`$, la curva tiene pendiente $`f(k)`$).
- Si $`f(k_0)=k_0`$, el rayo $`y=k_0x`$ es una curva integral.
- El signo de $`f(k)-k`$ indica hacia dónde giran las curvas respecto de los rayos.
- Cerca de ese rayo $`x\,u'=f(u)-u\approx\lambda\,(u-k_0)`$, donde $`\lambda=f'(k_0)-1`$, es decir, $`u-k_0\approx C|x|^{\lambda}`$. Si $`f'(k_0)>1`$, infinitas soluciones son tangentes al rayo en el origen; si $`f'(k_0)<1`$, ninguna (problema 134).

## Ecuaciones lineales de primer orden

```math
y'+p(x)\,y=q(x).
```
**Variación de la constante.**
1. Resolver la ecuación homogénea $`y'+p(x)\,y=0`$: $`y=C\,e^{-\int p\,dx}`$.
2. Tomar $`C=C(x)`$ y sustituir: $`C'(x)\,e^{-\int p\,dx}=q(x)`$ (los términos con $`C`$ siempre se cancelan: es una comprobación de los cálculos).
3. Hallar $`C(x)=\displaystyle\int q\,e^{\int p\,dx}\,dx+C_1`$.
4. La respuesta $`y=e^{-\int p\,dx}\Bigl(C_1+\displaystyle\int q\,e^{\int p\,dx}\,dx\Bigr)`$: la solución general de la homogénea más una solución particular de la no homogénea.

Otros recursos:
- un **factor integrante** $`\mu=e^{\int p\,dx}`$: $`(\mu y)'=\mu q`$;
- **lineal en $`x`$**: si $`x`$ aparece linealmente en la ecuación, se pasa a la función $`x(y)`$, $`\dfrac{dx}{dy}=\dfrac{1}{y'}`$ (problemas 145–150);
- las soluciones de una ecuación lineal existen en todo el intervalo donde $`p`$ y $`q`$ son continuas y nunca se pierden: no dividimos entre $`y`$.

## Ecuación de Bernoulli

```math
y'+p(x)\,y=q(x)\,y^n,\qquad n\neq0,\ 1.
```
Se divide entre $`y^n`$ y se hace el cambio $`z=y^{1-n}`$, $`z'=(1-n)\,y^{-n}y'`$: resulta la ecuación lineal
```math
z'+(1-n)\,p(x)\,z=(1-n)\,q(x).
```
Si $`n>0`$, la solución $`y=0`$ se pierde al dividir: se escribe aparte.

## Ecuación de Riccati

```math
y'=a(x)\,y^2+b(x)\,y+c(x).
```
En general no se resuelve por cuadraturas. Si se conoce una solución particular $`y_1`$, el cambio $`y=y_1+z`$ da una ecuación de Bernoulli con $`n=2`$:
```math
z'=\bigl(2a\,y_1+b\bigr)\,z+a\,z^2,
```
y después $`w=\dfrac1z`$ da una ecuación lineal. La solución particular se busca por tanteo según la forma de los coeficientes: $`y_1=\dfrac ax`$, $`y_1=ax+b`$, $`y_1=ae^{x}`$, etc. La propia $`y_1`$ ($`z=0`$) se escribe aparte si la fórmula general no la contiene.

## Condiciones dadas por límites o acotación

Si la condición no se da en un punto, sino mediante un límite o la acotación de la solución:
1. Se halla la solución general.
2. Se busca el $`C`$ para el que se cumple la condición: normalmente todas las soluciones salvo una son no acotadas por un término como $`C\,e^{x^2}`$ o $`C\,x^{-a}`$.
3. Para una ecuación lineal $`y'=p(x)\,y+q(x)`$ con $`P(x)=\displaystyle\int_{x_0}^{x}p(t)\,dt\to+\infty`$, la solución general es $`y=e^{P(x)}\Bigl(C+\displaystyle\int_{x_0}^{x}q(t)\,e^{-P(t)}\,dt\Bigr)`$; solo la solución con $`C=-\displaystyle\int_{x_0}^{+\infty}q(t)\,e^{-P(t)}\,dt`$ no se va al infinito:
```math
y=-e^{P(x)}\int_x^{+\infty}q(t)\,e^{-P(t)}\,dt.
```
4. Los límites del tipo «integral dividida entre una potencia» se hallan cómodamente con la regla de L'Hôpital.

## Ecuaciones integrales

Una ecuación en la que la función incógnita aparece bajo una integral con límite superior variable se reduce a una ecuación diferencial:
1. Derivar respecto de $`x`$, usando $`\dfrac{d}{dx}\displaystyle\int_0^x g(t)\,dt=g(x)`$ y $`\dfrac{d}{dx}\displaystyle\int_0^x(x-t)\,y(t)\,dt=\int_0^x y(t)\,dt`$.
2. Las condiciones iniciales se obtienen poniendo $`x=0`$ en la ecuación original y en las derivadas: una integral de $`0`$ a $`0`$ vale cero.
3. Resolver el problema de Cauchy y comprobar la respuesta sustituyéndola en la ecuación original.

## Ecuaciones exactas

Una ecuación $`M(x,y)\,dx+N(x,y)\,dy=0`$ es **exacta** si su primer miembro es $`dU`$ para alguna función $`U(x,y)`$. Entonces la integral general es $`U(x,y)=C`$.

**Criterio** (en un dominio simplemente conexo): $`\dfrac{\partial M}{\partial y}=\dfrac{\partial N}{\partial x}`$.

**Cómo hallar $`U`$:**
1. $`U=\displaystyle\int M\,dx+\varphi(y)`$ — se integra en $`x`$ tratando $`y`$ como constante.
2. De $`U'_y=N`$ se obtiene $`\varphi'(y)`$ y luego $`\varphi(y)`$.
3. La respuesta es $`U(x,y)=C`$.

## Factor integrante

Una función $`\mu(x,y)\neq0`$ es un **factor integrante** si $`\mu M\,dx+\mu N\,dy=0`$ es exacta, es decir, $`(\mu M)'_y=(\mu N)'_x`$.
- $`\mu=\mu(x)`$ existe si $`\dfrac{M'_y-N'_x}{N}`$ depende solo de $`x`$; entonces $`\dfrac{\mu'}{\mu}=\dfrac{M'_y-N'_x}{N}`$.
- $`\mu=\mu(y)`$ existe si $`\dfrac{N'_x-M'_y}{M}`$ depende solo de $`y`$; entonces $`\dfrac{\mu'}{\mu}=\dfrac{N'_x-M'_y}{M}`$.
- $`\mu=x^\alpha y^\beta`$: se sustituye en $`(\mu M)'_y=(\mu N)'_x`$ y se igualan los coeficientes de las mismas potencias (problema 212).
- **Reconocer diferenciales exactas**: agrupar los términos en expresiones de la [tabla](#tabla-de-diferenciales-exactas) y buscar un factor que convierta el resto en una diferencial (problemas 195–211).

Multiplicar por $`\mu`$ puede hacer perder soluciones (donde $`\mu=\infty`$, por ejemplo $`x=0`$ para $`\mu=\dfrac1{x^2}`$) o añadir otras falsas (donde $`\mu=0`$): esas curvas se comprueban por sustitución.

## Tabla de diferenciales exactas

| Expresión | Diferencial |
|---|---|
| $`x\,dy+y\,dx`$ | $`d(xy)`$ |
| $`\dfrac{x\,dy-y\,dx}{x^2}`$ | $`d\!\left(\dfrac yx\right)`$ |
| $`\dfrac{y\,dx-x\,dy}{y^2}`$ | $`d\!\left(\dfrac xy\right)`$ |
| $`\dfrac{x\,dy-y\,dx}{x^2+y^2}`$ | $`d\left(\operatorname{arctg}\dfrac yx\right)`$ |
| $`\dfrac{x\,dy-y\,dx}{xy}`$ | $`d\left(\ln\left\lvert\dfrac yx\right\rvert\right)`$ |
| $`\dfrac{x\,dy+y\,dx}{xy}`$ | $`d\left(\ln\lvert xy\rvert\right)`$ |
| $`x\,dx+y\,dy`$ | $`\dfrac12\,d\left(x^2+y^2\right)`$ |
| $`\dfrac{x\,dx+y\,dy}{x^2+y^2}`$ | $`\dfrac12\,d\ln\left(x^2+y^2\right)`$ |
| $`2xy\,dx+x^2\,dy`$ | $`d\left(x^2y\right)`$ |

## Trayectorias ortogonales e isogonales

1. Escribir la ecuación diferencial de la familia $`\Phi(x,y,C)=0`$: derivar respecto de $`x`$ y eliminar $`C`$; se obtiene $`y'=f(x,y)`$.
2. **Trayectorias ortogonales**: la pendiente de la trayectoria es $`-\dfrac1f`$, es decir, se resuelve $`y'=-\dfrac{1}{f(x,y)}`$.
3. **Trayectorias isogonales** (con un ángulo $`\alpha`$): si el ángulo desde la tangente a la curva hasta la tangente a la trayectoria se mide en sentido antihorario, la pendiente de la trayectoria es $`\dfrac{f+\operatorname{tg}\alpha}{1-f\operatorname{tg}\alpha}`$; si se mide en sentido horario, es $`\dfrac{f-\operatorname{tg}\alpha}{1+f\operatorname{tg}\alpha}`$.
4. Resolver la ecuación obtenida.

## La recta tangente en problemas geométricos

La tangente a la curva $`y=y(x)`$ en el punto $`(x,y)`$: $`Y-y=y'(X-x)`$.
- Corta al eje $`Ox`$ en $`X=x-\dfrac{y}{y'}`$ y al eje $`Oy`$ en $`Y=y-xy'`$.
- La distancia del origen a la tangente es $`\dfrac{|y-xy'|}{\sqrt{1+y'^2}}`$.
- La longitud del segmento de tangente desde el punto de tangencia hasta el eje $`Ox`$ es $`\left|\dfrac{y}{y'}\right|\sqrt{1+y'^2}`$.

La condición del problema se escribe con estas magnitudes y se obtiene una ecuación para $`y'`$.

## Cómo comprobar la respuesta

- **Solución explícita** $`y=\varphi(x)`$: sustituir $`\varphi`$ y $`\varphi'`$ en la ecuación; debe resultar una identidad.
- **Integral general** $`U(x,y)=C`$: diferenciar, $`U'_x\,dx+U'_y\,dy=0`$, y verificar que esta ecuación es proporcional a la original: $`M\,U'_y-N\,U'_x\equiv0`$.
- **Problema de Cauchy**: comprobar además la condición inicial.
- **Soluciones perdidas**: se comprueban una por una por sustitución.

Todas las respuestas de estas notas están comprobadas así con sympy: `python3 scripts/check_solutions.py`.
