---
titulo: "Agregación del capital de solvencia: módulos, correlaciones y diversificación"
curso: "Teoría del riesgo"
posicion: "Capítulo 20 de 20"
url: https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Agregación del capital de solvencia: módulos, correlaciones y diversificación

*Mutual Ejemplo necesita 60 000 para sus inversiones, 15 000 por si falla quien le debe, 10 000 por vida, 20 000 por salud y 90 000 por sus seguros de automóvil. Sumados son 195 000. La fórmula estándar de Solvencia II dice que bastan 134 722, porque no todo sale mal a la vez. Este capítulo explica de dónde sale esa raíz cuadrada, cuándo es exacta, cuándo se queda corta y qué pasa si los fondos propios no alcanzan.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html.

El material de Matemática está en proceso de curado: puede tener errores.

El curso ha medido riesgos uno por uno: siniestros, reaseguro, ruina, extremos, y en los capítulos [18](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html) y [19](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html), las medidas que los resumen: el **VaR** (*value at risk*, valor en riesgo: un cuantil de la pérdida) y el **ES** (*expected shortfall*, la pérdida media más allá del cuantil). Queda la pregunta que un consejo de administración hace primero: ¿cuánto capital necesita **toda** la compañía? Sumar el capital de cada riesgo supone que todos salen mal a la vez. Restar por diversificación exige saber cómo dependen entre sí.

> **Imagínalo así.** Una familia con un fondo para emergencias no aparta dinero suficiente para pagar en el mismo mes una avería del auto, una operación y el techo nuevo, porque rara vez coinciden. Pero si una tormenta puede romper el techo y el auto a la vez, la cuenta cambia. Cuánto se ahorra depende de qué tan juntas vienen las malas noticias.

**Observación 20.1** (El caso de Mutual Ejemplo). Mutual Ejemplo es una mutual de 500 vehículos, propiedad de sus socios; Belisario Montilla es su actuario. En el año en curso (2027) sus capitales por módulo son: mercado 60 000, contraparte 15 000, vida 10 000 (el seguro de grupo), salud 20 000 (accidentes) y no vida 90 000, con fondos propios de 200 000. Son **montos dados** para este ejemplo: no se derivan de los capítulos anteriores. Los datos son ficticios, y una mutual de este tamaño probablemente quedaría fuera de la Directiva, que excluye a las aseguradoras muy pequeñas (artículo 4); aquí se usa como ejercicio.

## Del capital de un riesgo al de la compañía: el SCR como VaR al 99,5 % a un año

En la Unión Europea (UE), el régimen de **Solvencia II** (Directiva 2009/138/CE) pide a la aseguradora un **capital de solvencia obligatorio** (**SCR**, *Solvency Capital Requirement*). El artículo 101 lo define: debe corresponder al **valor en riesgo de los fondos propios básicos**, con un nivel del **99,5 %** a **un año**. En palabras: el capital que aguanta las pérdidas de un año salvo en uno de cada 200.

**Definición 20.2** (capital de solvencia). Sea $\Delta$ la pérdida de fondos propios en un año (lo que valían hoy menos lo que valdrán, descontado). Si $L=\Delta-E[\Delta]$ es la **pérdida no esperada**,

$$
\operatorname{SCR}=\operatorname{VaR}_{0,995}(L)=\operatorname{VaR}_{0,995}(\Delta)-E[\Delta].\tag{20.1}
$$

La Directiva pide que el SCR cubra las pérdidas **no esperadas**: la parte esperada ya está en las provisiones y en la prima. Además, la compañía debe tener **fondos propios admisibles** que lo cubran en todo momento.

*Diagrama: **El SCR en la distribución.** Desde la pérdida esperada hasta el cuantil del 99,5 %.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#20-diagrama-1))

Para la cartera de automóvil, el total $S$ tiene media 75 000 y cuantil 99,5 % de 111 200 ([cap. 7](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html)): solo por el azar de los siniestros, la pérdida no esperada sería 36 200. Un módulo real incluye además el riesgo de que las provisiones se queden cortas, las catástrofes y los errores de los parámetros; por eso los 90 000 del módulo de no vida son un dato aparte.

## La fórmula estándar de Solvencia II: módulos, submódulos y la raíz de una forma cuadrática con matriz de correlación

Calcular la distribución conjunta de todos los riesgos es difícil. La **fórmula estándar** (*standard formula*) la sustituye por una receta por piezas. El artículo 103 descompone:

$$
\operatorname{SCR}=\operatorname{BSCR}+\operatorname{SCR}_{\text{op}}+\operatorname{Adj},\tag{20.2}
$$

el **SCR básico** (**BSCR**, *Basic Solvency Capital Requirement*), el capital por **riesgo operacional** y un **ajuste** por la capacidad de absorber pérdidas de las provisiones y de los impuestos diferidos. El SCR básico junta al menos cinco módulos: **no vida**, **vida**, **salud**, **mercado** e **incumplimiento de la contraparte** (*counterparty default*). El reglamento delegado añade un módulo para los activos intangibles.

*Diagrama: **La estructura.** Cada módulo se arma de submódulos, que también se agregan.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#20-diagrama-2))

Los módulos se agregan con la **raíz de una forma cuadrática**:

**Definición 20.3** (agregación estándar). Con $s=(s_1,\dots,s_n)$ los capitales por módulo ($s_i\ge0$) y $R=(\rho_{ij})$ una matriz de correlación,

$$
\operatorname{SCR}_{\text{agr}}=\sqrt{\sum_{i=1}^n\sum_{j=1}^n\rho_{ij}\,s_i\,s_j}=\sqrt{s^\top Rs}.\tag{20.3}
$$

El anexo IV de la Directiva fija $R$ para los cinco módulos:

*Diagrama: **La matriz del anexo IV.** Vida y salud no se correlacionan con no vida; contraparte y no vida, sí y más que el resto.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#20-diagrama-3))

En este capítulo, $\operatorname{SCR}_{\text{agr}}$ es el SCR básico de los cinco módulos, sin riesgo operacional, ajuste ni intangibles; para abreviar lo llamamos SCR, como en los datos de la mutual. Con sus montos, $Rs=(93\,750;\,82\,500;\,33\,750;\,41\,250;\,112\,500)$, $s^\top Rs=18\,150$ millones y

$$
\operatorname{SCR}=\sqrt{18\,150\,000\,000}=134\,722,
$$

frente a 195 000 de la suma. La diversificación vale 60 278, un 30,9 % de la suma.

*Diagrama: **Del vector al número.** Los capitales, la matriz, el producto y la raíz.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#20-diagrama-4))

Dentro de cada módulo se repite la idea con submódulos (por ejemplo, en mercado: tipos de interés, acciones, inmuebles, diferencial de crédito, divisa y concentración) y con sus propias matrices. Y las cifras cambian. Desde el 30 de enero de 2027, el año del ejemplo, se aplican la Directiva (UE) 2025/2 y el Reglamento delegado (UE) 2026/269: entre otras cosas, baja del 50 % al 25 % la correlación entre el riesgo de diferencial y el de tipos de interés a la baja dentro del módulo de mercado, y la tasa de costo de capital del margen de riesgo pasa al 4,75 %. La matriz de los cinco módulos del anexo IV no cambia con esa Directiva.

*Diagrama: **El ahorro de la diversificación.** Los cinco módulos suman 195 000; la matriz descuenta 60 278.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#20-diagrama-5))

> **Laboratorio interactivo: Matriz de correlación: mueve las correlaciones entre módulos y mira el SCR total y el beneficio de diversificación**
>
> Hay un deslizador por cada par de módulos. Empiezan en la matriz del anexo IV, que da 134 722. ¿Qué correlación, subida en 0,25, encarece más el capital? Antes de mover nada, elige tu apuesta y pulsa «Comprobar». La lectura marca el valor propio menor: si se vuelve negativo, la matriz deja de ser posible.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#20-lab-1

## Por qué la fórmula es exacta para riesgos normales o elípticos y aproximada para los demás (demostración)

La raíz cuadrática no es arbitraria: es la desviación típica de una suma, y para ciertas familias de distribuciones el VaR es proporcional a la desviación.

**Definición 20.4** (distribución elíptica). Un vector $Y$ de $\mathbb R^k$ es **esférico** si $OY$ tiene la misma distribución que $Y$ para toda matriz ortogonal $O$. Un vector $X$ es **elíptico** (*elliptical*) si $X\stackrel{d}{=}\mu+AY$ con $Y$ esférico. Se llama $\Sigma=AA^\top$ a la matriz de dispersión; cuando las varianzas existen, es proporcional a la matriz de covarianzas. La normal multivariante y la $t$ multivariante son elípticas.

**Lema 20.5** (proyección de un esférico). Si $Y$ es esférico, para todo vector $a$ se cumple $a^\top Y\stackrel{d}{=}\lVert a\rVert\,Y_1$, con $Y_1$ la primera coordenada.

**Demostración · [Lema 20.5](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#tr20-lema).** Si $a=0$ es evidente. Si no, existe una matriz ortogonal $O$ cuya primera columna es $u=a/\lVert a\rVert$ (se completa a una base ortonormal). Entonces $O^\top u=e_1$ y $u^\top Y=(Oe_1)^\top Y=e_1^\top(O^\top Y)$. Como $O^\top$ es ortogonal, $O^\top Y\stackrel{d}{=}Y$, así que $u^\top Y\stackrel{d}{=}Y_1$. Se multiplica por $\lVert a\rVert$. $\blacksquare$

∎

**Teorema 20.6** (la raíz es exacta para elípticos). Sea $X=(X_1,\dots,X_n)$ elíptico, con $X_i$ la pérdida del módulo $i$ y $E|Y_1|<\infty$ (así $E[X]=\mu$), y sea $p>\frac12$. Con $s_i=\operatorname{VaR}_p(X_i-\mu_i)$ y $\rho_{ij}=\Sigma_{ij}/\sqrt{\Sigma_{ii}\Sigma_{jj}}$, si $\Sigma_{ii}>0$,

$$
\operatorname{VaR}_p\Bigl(\sum_i(X_i-\mu_i)\Bigr)=\sqrt{\sum_{i,j}\rho_{ij}\,s_i\,s_j}.\tag{20.4}
$$

**Demostración · [Teorema 20.6](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#tr20-exacta).** Escribe $X-\mu\stackrel{d}{=}AY$. La pérdida del módulo $i$ es $a_i^\top Y$, con $a_i^\top$ la fila $i$ de $A$. Por el lema, $X_i-\mu_i\stackrel{d}{=}\lVert a_i\rVert Y_1$ con $\lVert a_i\rVert^2=\Sigma_{ii}$. La suma es $(\mathbf 1^\top A)Y\stackrel{d}{=}\lVert A^\top\mathbf 1\rVert Y_1$, con $\lVert A^\top\mathbf 1\rVert^2=\mathbf 1^\top\Sigma\mathbf 1=\sum_{i,j}\Sigma_{ij}$.

$Y_1$ es simétrica (con $O=-I$), así que para $p>\frac12$ su cuantil $v=\operatorname{VaR}_p(Y_1)$ es no negativo, y el VaR es homogéneo ([cap. 19](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html)). Por tanto $s_i=\sqrt{\Sigma_{ii}}\,v$ y

$$
\operatorname{VaR}_p\Bigl(\sum(X_i-\mu_i)\Bigr)=v\sqrt{\sum_{i,j}\Sigma_{ij}}=\sqrt{\sum_{i,j}\rho_{ij}\,(\sqrt{\Sigma_{ii}}v)(\sqrt{\Sigma_{jj}}v)}=\sqrt{\sum_{i,j}\rho_{ij}s_is_j}.
$$

$\blacksquare$

∎

Dos consecuencias. La primera: con pérdidas elípticas el VaR **sí** es subaditivo, porque $\rho_{ij}\le1$ da $\sqrt{s^\top Rs}\le\sum s_i$. La segunda: la demostración no usó nada del VaR salvo que es homogéneo y depende de la distribución, así que vale también para el ES. Nótese además que la $t$ multivariante tiene dependencia en la cola y aun así cumple la fórmula: el problema no es la cola en sí, sino salirse de la familia elíptica.

*Diagrama: **Los capitales como vectores.** El ángulo entre dos módulos es el arco coseno de su correlación.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#20-diagrama-6))

Fuera de la familia no hay garantía. Con dos bonos de 100 independientes, cada uno con probabilidad de impago 0,004 (y midiendo el VaR sin restar la media), cada uno tiene $\operatorname{VaR}_{0,995}=0$ y la suma, 100: con dos capitales nulos, cualquier matriz da 0. Y la correlación lineal no basta para describir la dependencia: dos pérdidas lognormales comonótonas (suben juntas siempre) con dispersiones distintas tienen correlación lineal menor que 1, aunque su capital es exactamente la suma (ejercicio 6).

> **Laboratorio interactivo: Fórmula frente a simulación: con riesgos de colas pesadas, compara la raíz cuadrática con el cuantil 99,5 % simulado de la suma**
>
> Cada módulo se simula con su capital: normal, $t$ multivariante, lognormal (unida con una cópula normal o con una $t$, las dos calibradas a la correlación lineal de la matriz) o Pareto en no vida. Antes de simular, apuesta si la fórmula queda por encima o por debajo. El laboratorio corre 40 000 años con semilla y dibuja la suma, la fórmula y el cuantil simulado, con su error estándar. ¿En qué casos se queda corta la fórmula por más que el error de la simulación?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#20-lab-2

## Beneficio de diversificación y sus límites: matrices que no son semidefinidas positivas, correlación en la cola y riesgos que se suman

**Proposición 20.7** (nunca más que la suma). Si $s_i\ge0$ y $\rho_{ij}\le1$, entonces $\sqrt{s^\top Rs}\le\sum_is_i$, con igualdad si y solo si $\rho_{ij}=1$ para todo par con $s_i s_j>0$.

**Demostración · [Proposición 20.7](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#tr20-suma).** $\bigl(\sum s_i\bigr)^2-s^\top Rs=\sum_{i,j}(1-\rho_{ij})s_is_j$, una suma de términos no negativos (se supone $s^\top Rs\ge0$ para que la raíz exista). Es cero exactamente cuando todos son cero. $\blacksquare$

∎

El **beneficio de diversificación** es $D=\sum_is_i-\sqrt{s^\top Rs}$. Con correlaciones nulas, la mutual tendría $\sqrt{\sum s_i^2}=111\,467$; con todas iguales a 1, 195 000. Entre esos extremos, cada correlación que se supone es dinero: subir la de mercado con no vida de 0,25 a 0,5 cuesta 9 673 de capital.

Pero $R$ no puede ser cualquiera.

**Proposición 20.8** (una matriz de correlación es semidefinida positiva). La matriz de correlación de variables con varianzas finitas y positivas cumple $a^\top Ra\ge0$ para todo $a$.

**Demostración · [Proposición 20.8](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#tr20-psd).** Con $Z_i=(X_i-E[X_i])/\sigma(X_i)$, $E[Z_iZ_j]=\rho_{ij}$ y

$$
a^\top Ra=E\Bigl[\Bigl(\sum_ia_iZ_i\Bigr)^2\Bigr]\ge0.
$$

$\blacksquare$

∎

Una matriz que no cumple esto es **imposible**: ningún conjunto de riesgos tiene esas correlaciones. Ocurre al llenarla par por par, con juicio experto. Por ejemplo, $\rho_{12}=\rho_{13}=0{,}9$ y $\rho_{23}=0$: si el riesgo 1 sube casi igual que el 2 y que el 3, el 2 y el 3 no pueden ser independientes. Sus valores propios son $-0{,}27$; 1 y 2,27. Para tres riesgos, con $a=\rho_{12}$, $b=\rho_{13}$, $c=\rho_{23}$ entre $-1$ y 1, la condición es

$$
1+2abc-a^2-b^2-c^2\ge0 .\tag{20.5}
$$

Con $\rho=-0{,}9$ entre los tres, $\mathbf 1^\top R\,\mathbf 1=3-6\cdot0{,}9=-2{,}4$: la fórmula pediría la raíz de un número negativo. Con correlaciones no negativas la raíz existe siempre, lo que es peor, porque da un número sin avisar: con los capitales de mercado, contraparte y no vida y la matriz imposible de arriba, sale 152 529. La matriz del anexo IV sí es válida: sus valores propios son 0,40; 0,75; 0,75; 1,17 y 1,93.

*Diagrama: **Lo que se puede elegir.** Fijada una correlación, las otras dos deben caer dentro de una elipse.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#20-diagrama-7))

> **Laboratorio interactivo: Matriz imposible: elige correlaciones y mira cuándo deja de ser semidefinida positiva y el SCR pierde sentido**
>
> Arrastra el punto (o usa los deslizadores) para fijar $\rho_{12}$ y $\rho_{13}$, y elige $\rho_{23}$. Antes de revelar, apuesta si la matriz es posible; para apostar de nuevo con la región oculta, pulsa «Nueva apuesta». La región verde es la de las matrices válidas; la lectura da los valores propios, $s^\top Rs$ y el SCR. ¿Qué pasa con la región cuando $\rho_{23}$ se acerca a 1?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#20-lab-3

El segundo límite es la **correlación en la cola**. La correlación lineal resume la dependencia en todo el rango; lo que arruina es la dependencia en los extremos. El tercero es que **no todo se diversifica**: el capital operacional se suma fuera de la raíz, y los fondos segregados (*ring-fenced funds*) no pueden compensar riesgos de otras partes del negocio.

## Capital por modelo interno: simular la distribución conjunta de las pérdidas y leer el cuantil

La Directiva permite sustituir la fórmula estándar, entera o en parte, por un **modelo interno** (*internal model*) aprobado por el supervisor (artículo 112). Los artículos 120 a 125 exigen que se use en la gestión, cumpla normas de calidad estadística y de calibración, explique las ganancias y pérdidas, se valide y esté documentado. Cuando es posible, el SCR se lee directamente de la distribución simulada con el VaR al 99,5 % (artículo 122).

*Diagrama: **Un modelo interno.** De los factores de riesgo al cuantil, con validación.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#20-diagrama-8))

La parte difícil no es el cuantil sino la dependencia: con marginales y una **cópula** (*copula*, la función que une las distribuciones marginales en una conjunta) se arma la distribución de todos los riesgos. Las cópulas se estudian en [Matemática del riesgo financiero](https://aaramirez.github.io/mate-riesgo-financiero/temario.html).

## Dependencia en las colas y reparto del capital entre líneas de negocio: las cópulas y la asignación de Euler están en Matemática del riesgo financiero

**Definición 20.9** (dependencia en la cola superior). Para $U$ y $V$ los niveles (cuantiles) de dos riesgos, el coeficiente de **dependencia en la cola superior** (*upper tail dependence*) es $\lambda_U=\lim_{u\to1}P(V>u\mid U>u)$, cuando existe.

Con cópula gaussiana y correlación menor que 1, $\lambda_U=0$: en el límite extremo los riesgos se comportan como independientes. Con cópula $t$ de $\nu$ grados de libertad,

$$
\lambda_U=2\,t_{\nu+1}\Bigl(-\sqrt{\tfrac{(\nu+1)(1-\rho)}{1+\rho}}\Bigr),\tag{20.6}
$$

donde $t_{\nu+1}$ es la función de distribución de la $t$. Aquí $\rho$ es el parámetro de la cópula, que no es la correlación lineal de las pérdidas. Con $\nu=4$, $\lambda_U$ vale 0,14 si $\rho=0{,}25$ y 0,25 si $\rho=0{,}5$: aun con $\rho=0$ es positivo. Como la fórmula estándar solo usa correlaciones, no distingue una cópula de la otra. Eso no dice cuál de las dos pide más capital: el coeficiente describe el límite $u\to1$, no un cuantil concreto como el del 99,5 %.

*Diagrama: **La misma correlación lineal, distintas colas.** Dos lognormales con $\sigma=0{,}5$ y correlación lineal 0,5: con la cópula $t$ hay más puntos donde los dos riesgos están a la vez en su peor 10 %.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#20-diagrama-9))

> **Laboratorio interactivo: Dependencia en la cola: con la misma correlación lineal, mira cómo cambia el cuantil 99,5 % de la suma**
>
> Dos riesgos, el de no vida y el de mercado, con marginales lognormales de la misma $\sigma$. El laboratorio calibra la cópula gaussiana y la $t$ para que las dos tengan la correlación lineal que elijas y calcula el cuantil por integración numérica, sin azar. Apuesta cuál pide más capital con $\sigma=0{,}5$; después mira la esquina superior de cada nube, sube $\sigma$ hasta 1,5 y apuesta otra vez. ¿Qué pasa al subir los grados de libertad?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#20-lab-4

Con correlación lineal 0,25 y $\nu=4$, la integración da $112\,346$ (normal) y $118\,708$ ($t$) con $\sigma=0{,}5$; $115\,074$ y $116\,208$ con $\sigma=1$; y $125\,096$ y $119\,896$ con $\sigma=1{,}5$. Con marginales poco asimétricas pide más la $t$; con muy asimétricas, el orden se invierte. Influye que igualar la correlación lineal mueve los dos parámetros en sentidos opuestos: con $\sigma=1{,}5$, la normal necesita 0,506 y la $t$, 0,188.

### Práctica (en la terminal): NumPy: la fórmula estándar contra una simulación con marginales lognormales

En la carpeta `riesgo` del [cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html), con el entorno activado, descarga de nuevo `tr.py` (trae los capitales y la matriz) y guarda el guion como `scr_modulos.py`.

```
# Windows
.venv\Scripts\Activate.ps1
curl.exe -O https://aaramirez.github.io/mate-teoria-del-riesgo/datos/tr.py
python scr_modulos.py

# macOS y Linux
source .venv/bin/activate
curl -O https://aaramirez.github.io/mate-teoria-del-riesgo/datos/tr.py
python scr_modulos.py
```

```
# SCR de la fórmula estándar contra el cuantil 99,5 % de una simulación
import numpy as np
import matplotlib.pyplot as plt
from scipy import optimize, stats
from tr import SCR_MOD, CORR, MODULOS

rng = np.random.default_rng(2026)
N, p, gl = 500_000, 0.995, 4
formula = np.sqrt(SCR_MOD @ CORR @ SCR_MOD)

malla_t = np.sinh(np.linspace(-9, 9, 20_001))               # tabla t -> normal, fina en el centro
malla_z = np.where(malla_t < 0, stats.norm.ppf(stats.t.cdf(malla_t, gl)),
                   stats.norm.isf(stats.t.sf(malla_t, gl)))

def corr_t(r, sigma):
    """Correlación lineal de dos lognormales unidas con una cópula t de parámetro r (integral, sin azar)."""
    w = np.linspace(-9, 9, 801)
    t, dt = np.sinh(w), np.cosh(w) * (w[1] - w[0])
    otra = r * t[:, None] + np.sqrt((gl + t[:, None]**2) * (1 - r * r) / (gl + 1)) * t    # la segunda t, dada la primera
    g = lambda x: np.exp(sigma * np.interp(x, malla_t, malla_z)) - np.exp(sigma**2 / 2)
    cov = (stats.t.pdf(t, gl) * dt * g(t)) @ g(otra) @ (stats.t.pdf(t, gl + 1) * dt)
    return cov / (np.exp(sigma**2) * np.expm1(sigma**2))

def matriz(sigma, copula):
    """Matriz de la cópula para que la correlación lineal de las pérdidas sea CORR."""
    if copula == "normal":
        Rz = np.log1p(CORR * np.expm1(sigma**2)) / sigma**2
    else:                                  # se busca el parámetro r de cada correlación: 0; 0,25 y 0,5
        r = {c: optimize.brentq(lambda x: corr_t(x, sigma) - c, -0.9, 0.99) for c in (0, 0.25, 0.5)}
        Rz = np.vectorize(lambda c: r.get(c, 1.0))(CORR)
    np.fill_diagonal(Rz, 1)
    return Rz

def simula(sigma, copula):
    """Pérdidas lognormales: cada módulo solo tiene capital SCR_MOD[i] y la correlación lineal es CORR."""
    z995 = 2.5758293035489004
    escala = SCR_MOD / (np.exp(sigma * z995) - np.exp(sigma**2 / 2))     # e^mu
    Rz = matriz(sigma, copula)
    if np.linalg.eigvalsh(Rz)[0] < 0:
        raise ValueError(f"con sigma = {sigma} no hay cópula {copula} con esas correlaciones")
    Z = rng.standard_normal((N, 5)) @ np.linalg.cholesky(Rz).T
    if copula == "t":                      # un factor común para todos: colas que caen juntas
        T = Z / np.sqrt(rng.chisquare(gl, N) / gl)[:, None]
        Z = np.interp(T, malla_t, malla_z)     # pasa de t a normal (mismo cuantil), por tabla
    L = escala * (np.exp(sigma * Z) - np.exp(sigma**2 / 2))   # pérdida inesperada (media 0)
    return L

def capital(S):
    """Cuantil p simulado y su error estándar (cuánto cambiaría con otra semilla)."""
    e = np.sqrt(p * (1 - p) / N)
    abajo, q, arriba = np.quantile(S, [p - e, p, p + e])
    return q, (arriba - abajo) / 2

print(f"fórmula estándar: {formula:,.0f}; suma de módulos: {SCR_MOD.sum():,.0f}")
print(f"{'sigma':>5} {'cópula':>7} {'capital simulado':>17} {'error':>6} {'fórmula / simulado':>19} {'corr. muestral mercado-no vida':>30}")
sigmas = (0.1, 0.5, 1.0, 1.5)
res = {}
for copula in ("normal", "t"):
    for s in sigmas:
        L = simula(s, copula)
        res[copula, s], error = capital(L.sum(axis=1))
        corr = np.corrcoef(L[:, 0], L[:, 4])[0, 1]
        print(f"{s:5.2f} {copula:>7} {res[copula, s]:17,.0f} {error:6,.0f} {formula / res[copula, s]:19.3f} {corr:30.3f}")
    print("   capital de cada módulo por separado (sigma 1,5):", np.round(np.quantile(L, p, axis=0), -2))

for copula in ("normal", "t"):
    plt.plot(sigmas, [res[copula, s] for s in sigmas], "o-", label=f"simulado, cópula {copula}")
plt.axhline(formula, color="k", ls="--", label="fórmula estándar")
plt.xlabel("sigma de las lognormales")
plt.ylabel("capital al 99,5 %")
plt.legend()
plt.savefig("scr_simulado.png", dpi=120)
plt.show()
```

1. Con la semilla 2026, el guion imprime 131 372; 122 549; 127 312 y 138 998 con la cópula normal y $\sigma=0{,}1$; 0,5; 1; 1,5, y 143 269; 132 777; 129 913 y 134 847 con la cópula $t$. El error estándar va de unos 460 a 1 340.
2. Cada módulo por separado reproduce su capital (mercado cerca de 60 000, no vida cerca de 90 000): lo único que cambia es la forma de unirlos.
3. La cópula $t$ necesita otro parámetro para dar la misma correlación lineal: lo busca `corr_t`. Las matrices salen semidefinidas positivas en los ocho casos; con $\sigma=1{,}6$, la de la cópula normal ya no lo sería. La correlación muestral de la última columna oscila por el azar, más con colas pesadas.

**Qué observar:** la fórmula estándar pide 134 722. Se queda corta, por más que el error, con la cópula $t$ y $\sigma=0{,}1$ (un 6 %) y con la cópula normal y $\sigma=1{,}5$ (un 3 %). Con $t$ y $\sigma=1{,}5$ empata (cociente 0,999), y en los otros casos pide de más, hasta un 10 %. Con la misma correlación lineal, la $t$ pide más capital que la normal con $\sigma=0{,}1$; 0,5 y 1 (con 1, por poco), y menos con 1,5.

**Reparto del capital.** El SCR es de la compañía, pero cada línea quiere saber cuánto «consume». La **asignación de Euler** reparte $\operatorname{SCR}$ en partes $c_i=s_i(Rs)_i/\operatorname{SCR}$, que suman el total porque la raíz es homogénea de grado 1. Para la mutual: mercado 41 753, contraparte 9 186, vida 2 505, salud 6 124 y no vida 75 155. Vida pide 10 000 solo y 2 505 dentro del conjunto. La teoría de la asignación (y por qué esa regla y no otra) está en [Matemática del riesgo financiero](https://aaramirez.github.io/mate-riesgo-financiero/temario.html).

## Del SCR al índice de solvencia y al capital mínimo (MCR)

El **índice de solvencia** (*solvency ratio*) es el cociente entre los fondos propios admisibles y el SCR. Con 200 000 de fondos propios, la mutual tiene $200\,000/134\,722=148{,}5\,\%$.

Hay un segundo umbral, más bajo: el **capital mínimo obligatorio** (**MCR**, *Minimum Capital Requirement*). El artículo 129 pide calcularlo con una fórmula lineal sencilla, sobre provisiones, primas y otras variables, calibrada al VaR al **85 %** a un año, con un piso absoluto en euros, y que **no baje del 25 % ni suba del 45 % del SCR**. Para la mutual, ese corredor va de 33 680 a 60 625; el valor exacto requeriría las variables de la fórmula lineal, que aquí no hay.

Las consecuencias (artículos 138 y 139) se escalonan: si no se cubre el SCR, se informa al supervisor y se presenta en dos meses un **plan de recuperación**, con seis meses para restablecer la cobertura (ampliables en tres); si no se cubre el MCR, un **plan de financiamiento a corto plazo** en un mes y tres meses para restablecerlo, y el supervisor puede llegar a retirar la autorización (artículo 144).

*Diagrama: **La escalera.** Los fondos propios frente a los dos umbrales.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#20-diagrama-10))

> **Laboratorio interactivo: Índice de solvencia: mueve los fondos propios y los módulos y mira cuándo baja del 100 %**
>
> Empieza con 200 000 de fondos propios y los cinco módulos de la mutual. Sube un módulo, por ejemplo mercado, o baja los fondos. La lectura indica el índice, el corredor del MCR y qué pasaría. ¿Cuánto tendría que crecer el capital de no vida para que el índice cayera a 100 %?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#20-lab-5

> **En la práctica.** El cálculo de la fórmula estándar lo hacen sistemas que reúnen posiciones, provisiones y primas y producen las plantillas de reporte al supervisor. Los modelos internos son proyectos grandes, con validación independiente. **EIOPA** (*European Insurance and Occupational Pensions Authority*, la autoridad europea de seguros y pensiones) publica guías y datos agregados del sector. Desde 2027, la revisión de Solvencia II cambia partes de la fórmula, así que las herramientas y las calibraciones deben actualizarse.

## Ejercicios

**Ejercicio 20.1** ★☆☆. Con dos módulos, $s=(30\,000,\,40\,000)$, calcula el SCR agregado con $\rho=0$; 0,5 y 1.

**Pista.** Es $\sqrt{s_1^2+s_2^2+2\rho s_1s_2}$.

**Solución.** $\rho=0$: 50 000. $\rho=0{,}5$: $\sqrt{900+1\,600+1\,200}\cdot10^3=60\,828$. $\rho=1$: 70 000.

**Ejercicio 20.2** ★☆☆. La mutual pierde fondos propios hasta 160 000. ¿Cuál es su índice de solvencia? ¿Cubre el SCR y el MCR?

**Pista.** Divide entre 134 722; el MCR está como máximo en 60 625.

**Solución.** $160\,000/134\,722=118{,}8\,\%$. Cubre el SCR y, con margen, el MCR en cualquier punto del corredor.

**Ejercicio 20.3** ★★☆. Comprueba que las asignaciones de Euler $c_i=s_i(Rs)_i/\sqrt{s^\top Rs}$ suman el SCR y calcula la de vida.

**Pista.** $\sum_is_i(Rs)_i=s^\top Rs$. $(Rs)_{\text{vida}}=33\,750$.

**Solución.** $\sum c_i=s^\top Rs/\operatorname{SCR}=\operatorname{SCR}$. Vida: $10\,000\cdot33\,750/134\,722=2\,505$.

**Ejercicio 20.4** ★★☆. Para tres riesgos con la misma correlación $\rho$ entre cada par, ¿para qué $\rho$ es válida la matriz? Generaliza a $n$ riesgos.

**Pista.** Los valores propios de $(1-\rho)I+\rho\,\mathbf{11}^\top$ son $1-\rho$ (repetido) y $1+(n-1)\rho$.

**Solución.** Deben ser no negativos: $-\frac1{n-1}\le\rho\le1$. Con $n=3$, $\rho\ge-0{,}5$. Con muchos riesgos no puede haber correlaciones muy negativas entre todos.

**Ejercicio 20.5** ★★☆. Demuestra que si $X$ es elíptico, el ES de la suma centrada es $\sqrt{s^\top Rs}$ con $s_i=\operatorname{ES}_p(X_i-\mu_i)$.

**Pista.** En la demostración de [Teorema 20.6](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#tr20-exacta) solo se usó que la medida es homogénea positiva y depende de la distribución.

**Solución.** $X_i-\mu_i\stackrel{d}{=}\sqrt{\Sigma_{ii}}Y_1$ da $s_i=\sqrt{\Sigma_{ii}}\operatorname{ES}_p(Y_1)$, con $\operatorname{ES}_p(Y_1)\ge E[Y_1]=0$, y la suma es $\sqrt{\mathbf 1^\top\Sigma\mathbf 1}\,Y_1$. Sustituyendo sale la raíz.

**Ejercicio 20.6** ★★★. Sean $X_1=e^{\sigma_1Z}$ y $X_2=e^{\sigma_2Z}$ con la misma $Z$ normal estándar. Calcula su correlación lineal, evalúala con $\sigma_1=0{,}5$ y $\sigma_2=1{,}5$ y explica por qué su capital es, sin embargo, la suma.

**Pista.** $E[e^{aZ}]=e^{a^2/2}$.

**Solución.** $\operatorname{Cov}=e^{(\sigma_1^2+\sigma_2^2)/2}(e^{\sigma_1\sigma_2}-1)$ y $\operatorname{Var}(X_i)=e^{\sigma_i^2}(e^{\sigma_i^2}-1)$, así que $\rho=(e^{\sigma_1\sigma_2}-1)/\sqrt{(e^{\sigma_1^2}-1)(e^{\sigma_2^2}-1)}=0{,}72$. Ambas son funciones crecientes de $Z$ (comonótonas), y los cuantiles de una suma comonótona se suman, así que el VaR de la suma centrada es la suma de los VaR centrados ([cap. 19](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html), ejercicio 8). Una correlación de 0,72 en la raíz daría menos.

**Ejercicio 20.7** ★★★. Sea $R$ con $s^\top Rs<0$ para algún $s$. Demuestra que no existen variables de varianza finita con correlaciones $R$ y explica qué significa para una matriz con correlaciones no negativas que no sea semidefinida positiva.

**Pista.** Usa [Proposición 20.8](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#tr20-psd).

**Solución.** Por la proposición, toda matriz de correlación cumple $a^\top Ra\ge0$; si algún $a$ da negativo, no es la de ningún conjunto de variables. Con entradas no negativas, $s^\top Rs\ge0$ para todo $s\ge0$, de modo que la fórmula devuelve un número aunque $R$ sea imposible: el $a$ que la delata tiene signos mezclados. Hay que comprobar los valores propios, no solo que la raíz exista.

## Con la IA

### Prompt para la IA: Revisa mis supuestos de dependencia

```
Voy a darte mis capitales por módulo y la matriz de correlación que uso. Antes de calcular, pregúntame de dónde sale cada número, comprueba que la matriz sea semidefinida positiva y propón tres escenarios de dependencia en la cola que la fórmula no captura. Después enséñame a verificar tus cuentas en Python sin darme los resultados de antemano.
```

## La idea clave

El SCR es el VaR al 99,5 % a un año de la pérdida no esperada de fondos propios. La fórmula estándar agrega los capitales por módulo como si fueran desviaciones típicas, con $\sqrt{s^\top Rs}$: es exacta para pérdidas elípticas y solo aproxima para las demás. La diversificación ahorra hasta que las correlaciones valen lo que se supone; una matriz imposible o una dependencia en la cola que la correlación no ve rompen la cuenta. El índice de solvencia compara los fondos propios con el SCR, y el MCR marca el umbral inferior.

*La fórmula estándar suma capitales como desviaciones estándar: la diversificación es real, pero solo tan grande como la correlación que se supone.*

## Pruébate

### Pruébate

- **¿Qué es el SCR según la Directiva?**
  Respuesta: El VaR al 99,5 % a un año de los fondos propios básicos.
- **¿Cuál es la fórmula de agregación?**
  Respuesta: $\sqrt{s^\top Rs}$.
- **¿Para qué distribuciones es exacta?**
  Respuesta: Para las elípticas, como la normal y la $t$ multivariante.
- **¿Cuándo la agregación es igual a la suma?**
  Respuesta: Cuando todas las correlaciones entre módulos con capital valen 1.
- **¿Qué condición debe cumplir una matriz de correlación?**
  Respuesta: Ser semidefinida positiva.
- **¿Entre qué valores está el MCR?**
  Respuesta: Entre el 25 % y el 45 % del SCR, y con un piso absoluto.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es el margen de riesgo de las provisiones técnicas y cómo se calcula?
   Pista: busca «Solvency II risk margin cost of capital».
2. ¿Cómo se calcula el riesgo de acciones con su «ajuste simétrico»?
   Pista: busca «Solvency II symmetric adjustment equity».
3. ¿Qué capital pide el Test de Solvencia Suizo (FINMA, el supervisor de Suiza) y con qué medida de riesgo?
   Pista: busca «Swiss Solvency Test expected shortfall FINMA».
4. ¿Cómo se proyecta la corrección de una matriz imposible a la matriz de correlación válida más cercana?
   Pista: busca «nearest correlation matrix Higham».

## Para saber más

### Para saber más

- [Directiva 2009/138/CE (Solvencia II)](https://publications.europa.eu/resource/celex/32009L0138) · artículos 101 a 105, 129, 138 y 139, y el anexo IV
- [Directiva (UE) 2025/2](https://publications.europa.eu/resource/celex/32025L0002) · la revisión, aplicable desde el 30 de enero de 2027
- [Reglamento delegado (UE) 2015/35](https://publications.europa.eu/resource/celex/32015R0035) · el detalle de módulos, submódulos y modelos internos (documento muy largo)
- [Reglamento delegado (UE) 2026/269](https://publications.europa.eu/resource/celex/32026R0269) · los cambios al reglamento delegado desde 2027
- [EIOPA: Solvencia II](https://www.eiopa.europa.eu/browse/regulation-and-policy/solvency-ii_en) · la autoridad europea de seguros
- [Coeficientes de dependencia en la cola](https://openturns.github.io/openturns/1.22/theory/data_analysis/tail_dependence.html) · definiciones y casos, en inglés
- [Cópula t y dependencia en la cola](https://arxiv.org/abs/0710.3959) · artículo con la fórmula para la cópula t
- [Matemática del riesgo financiero (temario)](https://aaramirez.github.io/mate-riesgo-financiero/temario.html) · cópulas y asignación de capital
