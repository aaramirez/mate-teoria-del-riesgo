---
titulo: "Eventos extremos: análisis de datos y métodos estadísticos"
curso: "Teoría del riesgo"
posicion: "Capítulo 16 de 20"
url: https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Eventos extremos: análisis de datos y métodos estadísticos

*Con treinta años de daños a terceros, ¿qué siniestro se supera en promedio una vez cada cien años? Ajustando los máximos anuales salen 227 277 dólares; ajustando los 236 siniestros mayores que 10 000, salen 183 980, con un intervalo de confianza que va de 105 699 a 435 846. El capítulo enseña los dos métodos, cómo elegir el umbral, qué hace el estimador de Hill y por qué la incertidumbre crece tan deprisa al extrapolar.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html.

El material de Matemática está en proceso de curado: puede tener errores.

El [capítulo 15](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html) mostró que un máximo normalizado solo puede tender a una distribución de valores extremos generalizada, **GEV** (*generalized extreme value*), de un solo parámetro de forma $\xi$ (demostró que el límite es max-estable y citó la clasificación). Aquí se invierte el camino: hay **datos** y se quiere estimar la cola.

**Observación 16.1** (El caso de Mutual Ejemplo). **Mutual Ejemplo** es una mutual ficticia y pequeña de seguros de automóvil, propiedad de sus socios, y **Belisario Montilla** es su actuario, el único. El gremio de mutuales al que pertenece tiene una base de 3 030 **daños a terceros** pagados entre 1996 y 2025, en dólares de 2025. El [capítulo 5](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html) ajustó familias a toda la muestra y vio que el criterio de información de Akaike (AIC, *Akaike information criterion*) lo decide el cuerpo, no la cola.

Los datos son simulados, y el cap. 5 ya reveló cómo: un 92 % sale de una lognormal cortada en 10 000 y un 8 % es $10\,000$ más una Pareto generalizada con $\xi=0{,}4$ y $\beta=6\,000$. Así que en este capítulo no hay secreto que adivinar, sino algo mejor: **medir cuánto se acerca cada método a una verdad conocida**, cosa que con datos reales nunca se puede.

> **Imagínalo así.** Para saber cuánto puede crecer un río se puede mirar la peor crecida de cada año (treinta datos) o todas las que rebasan una marca en el puente (muchas más). Lo primero es más simple; lo segundo aprovecha mejor la información, pero obliga a decidir **a qué altura se pone la marca**.

## Máximos por bloques y ajuste de la GEV

El método de los **máximos por bloques** (*block maxima*) parte la serie en bloques iguales, aquí años, toma el máximo de cada uno y le ajusta una GEV por máxima verosimilitud. La justificación es el [cap. 15](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html): con bloques de unos 100 siniestros, el máximo está cerca de su límite.

*Diagrama: **Dos caminos.** Por bloques (arriba) o por excesos sobre un umbral (abajo); los dos terminan en un nivel de retorno.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#16-diagrama-1))

*Diagrama: **Qué datos usa cada uno.** Los máximos anuales usan 30 observaciones; el umbral de 10 000 usa 236.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#16-diagrama-2))

La densidad de la GEV, con $z=(x-\mu)/\sigma$ y $t(z)=(1+\xi z)^{-1/\xi}$, es $g(x)=\sigma^{-1}\,t(z)^{\xi+1}e^{-t(z)}$, y la log-verosimilitud de los máximos $m_1,\dots,m_k$ es $\ell=\sum_i\ln g(m_i)$. No hay solución en fórmula: se maximiza con un método numérico. El soporte depende de los parámetros, pero cuando $\xi>-1/2$ valen las propiedades usuales de la máxima verosimilitud (normalidad asintótica), y los errores estándar salen de la matriz de segundas derivadas ([Inferencia](https://aaramirez.github.io/mate-inferencia/03-metodos-de-estimacion.html)).

Los 30 máximos anuales van de 18 258 a 147 864, con mediana 31 343. El ajuste da:

| parámetro | estimación | error estándar |
|---|---|---|
| $\xi$ | 0,522 | 0,232 |
| $\mu$ | 28 009 | 2 298 |
| $\sigma$ | 10 347 | 2 215 |

El error de $\xi$ es casi la mitad del valor: con 30 datos se sabe que la cola es pesada, pero no **cuánto**. Aun así, se puede rechazar la cola de Gumbel ($\xi=0$): el estadístico de razón de verosimilitud vale 9,04 con un grado de libertad ($p=0{,}0026$). La elección importa: la Gumbel daría 98 760 para el nivel de 100 años, la GEV 227 277 y la verdad es 212 434.

*Diagrama: **Máximos anuales con dos modelos.** La GEV ajustada y la Gumbel: las barras rojas del eje son los 30 datos.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#16-diagrama-3))

El inconveniente es el desperdicio. El segundo peor siniestro de un año malo puede ser mayor que el máximo de un año tranquilo, y se tira.

## Excesos sobre un umbral y el teorema de Pickands-Balkema-de Haan

El método de los **excesos sobre un umbral**, **POT** (*peaks over threshold*), fija un nivel $u$ alto y modela $Y=X-u$ condicionado a $X>u$, con distribución $F_u(y)=P(X-u\le y\mid X>u)$.

**Definición 16.2** (Pareto generalizada). La **Pareto generalizada**, **GPD** (*generalized Pareto distribution*), de forma $\xi$ y escala $\beta>0$ es

$$
H_{\xi,\beta}(y)=1-\left(1+\xi y/\beta\right)^{-1/\xi}
$$

para $y\ge0$ con $1+\xi y/\beta>0$; y para $\xi=0$, $H_{0,\beta}(y)=1-e^{-y/\beta}$.

Con $\xi=1/\alpha>0$ es la Lomax del cap. 5; con $\xi=0$, la exponencial; con $\xi<0$, tiene tope en $\beta/(-\xi)$. ¿Por qué esta y no otra?

**Teorema 16.3** (los excesos tienden a una GPD). Sea $F$ en el dominio máximo de atracción, **MDA** (*maximum domain of attraction*, [cap. 15](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html)), de $G_\xi$, la GEV de $\mu=0$, $\sigma=1$, y sean $a_n>0$ y $b_n$ tales que $F(a_nx+b_n)^n\to G_\xi(x)$. Entonces, para todo $y\ge0$ con $1+\xi y>0$,

$$
\frac{\bar F(b_n+a_ny)}{\bar F(b_n)}\longrightarrow(1+\xi y)^{-1/\xi},
$$

es decir, los excesos sobre $b_n$, medidos en unidades $a_n$, tienden a una GPD de forma $\xi$.

**Demostración · [Teorema 16.3](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#tr16-pot).** Por hipótesis, $F(a_ny+b_n)^n\to G_\xi(y)$. El lema de excedencias del [cap. 15](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html) lo traduce en $n\bar F(a_ny+b_n)\to-\ln G_\xi(y)=(1+\xi y)^{-1/\xi}$. En $y=0$ el límite es 1, así que $n\bar F(b_n)\to1$. Dividiendo las dos expresiones se cancela $n$. Para $\xi=0$ el límite es $e^{-y}$. $\blacksquare$

∎

Ojo: estas $a_n,b_n$ son las que llevan a $G_\xi$, no siempre las del cap. 15. Si $a_n,b_n$ son las de allí, con límite Fréchet $\Phi_\alpha$ ($\xi=1/\alpha$) se usan $b_n+a_n$ y $\xi a_n$, y con límite Weibull inversa $\Psi_\alpha$ ($\xi=-1/\alpha$), $b_n-a_n$ y $|\xi|\,a_n$; con Gumbel no cambian.

Es la versión a lo largo de la sucesión de umbrales $b_n$. La versión completa vale para todo umbral.

**Teorema 16.4** (Pickands-Balkema-de Haan (se cita)). $F\in\mathrm{MDA}(G_\xi)$ si y solo si existe una función $\beta(u)>0$ tal que

$$
\sup_{y}\big|F_u(y)-H_{\xi,\beta(u)}(y)\big|\to0
$$

cuando $u\to x_F$, con $x_F$ el extremo superior del soporte y el supremo sobre $0\le y<x_F-u$.

Lo probaron Balkema y de Haan (1974) y Pickands (1975). Dice que, para un umbral alto, los excesos son **aproximadamente** GPD con la misma forma $\xi$ de los máximos. La GPD además es coherente consigo misma al subir el umbral.

**Teorema 16.5** (la GPD es estable por umbral). Si $Y$ tiene distribución $H_{\xi,\beta}$ y $v>0$ con $P(Y>v)>0$, entonces $Y-v$ dado $Y>v$ tiene distribución $H_{\xi,\,\beta+\xi v}$.

**Demostración · [Teorema 16.5](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#tr16-estable).** Para $\xi\ne0$,

$$
P(Y-v>y\mid Y>v)=\left(\frac{1+\xi(v+y)/\beta}{1+\xi v/\beta}\right)^{-1/\xi}=\left(\frac{\beta+\xi v+\xi y}{\beta+\xi v}\right)^{-1/\xi}=\left(1+\frac{\xi y}{\beta+\xi v}\right)^{-1/\xi}.
$$

Para $\xi=0$, el cociente es $e^{-(v+y)/\beta}/e^{-v/\beta}=e^{-y/\beta}$: la falta de memoria. $\blacksquare$

∎

Si el modelo vale desde $u_0$, sobre $u>u_0$ la escala es $\beta_u=\beta_{u_0}+\xi(u-u_0)$. Por eso la **escala modificada** $\beta_u-\xi u$ y la forma $\xi$ deben ser constantes: es la prueba de estabilidad.

*Diagrama: **Estabilidad por umbral.** Subir el umbral 20 000 deja la forma y cambia la escala de 6 000 a $6\,000+0{,}4\cdot20\,000=14\,000$.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#16-diagrama-10))

La verosimilitud de la GPD, con $n_u$ excesos $y_i$ y $\xi\ne0$, es $\ell(\xi,\beta)=-n_u\ln\beta-(1+1/\xi)\sum\ln(1+\xi y_i/\beta)$. Los laboratorios usan un atajo: con $\tau=\xi/\beta$ fijo, el máximo en $\xi$ es $\xi(\tau)=\frac1{n_u}\sum\ln(1+\tau y_i)$, así que basta buscar en una sola dimensión.

**Ejemplo 16.6** (los excesos sobre 10 000). Hay 236 siniestros por encima de 10 000, unos 7,87 al año. El ajuste da $\hat\xi=0{,}383$ (error estándar 0,094) y $\hat\beta=5\,608$ (624). Los verdaderos son 0,4 y 6 000. El cuantil 99,9 % de un siniestro, $u+\frac\beta\xi\big((n_u/(n\cdot0{,}001))^{\xi}-1\big)$, sale 73 076 (intervalo perfil de 55 000 a 114 000), contra 81 562 verdadero. El cap. 5 daba 52 363 con la lognormal y 180 583 con la Burr ajustadas a toda la muestra.

*Diagrama: **La cola ajustada.** Excesos observados sobre 10 000, la GPD ajustada, la verdadera y una exponencial de igual media.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#16-diagrama-4))

> **Laboratorio interactivo: Mueve el umbral sobre unos datos de siniestros y mira el ajuste de la Pareto generalizada y la estabilidad de sus parámetros**
>
> Los daños a terceros del gremio. Mueve $u$ de 4 000 a 30 000: arriba, la cola observada y la ajustada; abajo, $\xi$ y $\beta-\xi u$ con sus bandas. ¿Desde qué umbral se estabilizan? ¿Qué pasa con la banda cuando quedan pocos excesos?
>
> La escala modificada es β − ξu: si la Pareto generalizada vale desde cierto umbral, ni ella ni ξ cambian al subirlo.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#16-lab-1

## Elegir el umbral: el gráfico de exceso medio

El umbral pone a competir dos errores. Bajo, la GPD todavía no vale y el ajuste está **sesgado**. Alto, quedan pocos excesos y la **varianza** es grande.

*Diagrama: **Cómo se elige.** Tres comprobaciones antes de fijar un umbral.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#16-diagrama-9))

La primera usa la función de **exceso medio** $e(u)=E[X-u\mid X>u]$ del [cap. 5](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html).

**Proposición 16.7** (el exceso medio de una GPD es una recta). Si los excesos sobre $u_0$ son $H_{\xi,\beta}$ con $\xi<1$, entonces para $u>u_0$,

$$
e(u)=\frac{\beta+\xi\,(u-u_0)}{1-\xi} .
$$

**Demostración · [Proposición 16.7](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#tr16-emedio).** La media de $H_{\xi,\beta}$ es $\int_0^\infty(1+\xi y/\beta)^{-1/\xi}dy=\beta/(1-\xi)$ para $0<\xi<1$: la primitiva es $-\frac{\beta}{1-\xi}(1+\xi y/\beta)^{1-1/\xi}$, que se anula en el infinito. Vale también para $\xi=0$ (exponencial de media $\beta$) y para $\xi<0$ integrando hasta $\beta/(-\xi)$. Por [Teorema 16.5](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#tr16-estable), los excesos sobre $u$ son GPD de escala $\beta+\xi(u-u_0)$. $\blacksquare$

∎

Por eso el **gráfico de exceso medio** (*mean excess plot*), que dibuja el promedio muestral de $X-u$ entre los que superan $u$, se vuelve una recta a partir del umbral correcto. Su pendiente es $\xi/(1-\xi)$, así que $\xi=b/(1+b)$.

> **Laboratorio interactivo: Gráfico de exceso medio: busca el umbral desde el cual la línea se vuelve recta**
>
> Elige el umbral desde el que ajustas la recta y mira la pendiente y la forma que implica. Prueba con 2 000, 5 000 y 10 000: ¿puedes decir, solo con el gráfico, desde dónde es recta? Pulsa **Comprobar** para ver la verdad y repite con los dos juegos de datos simulados.
>
> La recta se ajusta por mínimos cuadrados, con peso igual al número de excesos, a los puntos desde u. Si la pendiente es b, la forma implicada es ξ = b/(1+b).
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#16-lab-2

En los daños a terceros, $e(u)$ vale 3 797 sin umbral, 6 661 en 5 000, 8 899 en 10 000, 14 161 en 20 000 y 18 473 en 30 000. El verdadero en 10 000 es 10 000: la muestra se queda un poco corta.

La lección es incómoda: en esta muestra la curva ya es casi recta desde 2 000, y la pendiente ajustada desde 2 000, 5 000 o 10 000 casi no cambia (0,52; 0,49 y 0,49). El gráfico **no distingue** el umbral; que la cola empieza en 10 000 lo sabemos solo porque los datos son simulados. Por eso es la primera comprobación y no la única.

*Diagrama: **El gráfico de exceso medio.** La curva observada es casi recta mucho antes de 10 000, donde empieza la recta verdadera; en los umbrales altos hay pocos datos.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#16-diagrama-5))

La segunda comprobación es la estabilidad de los parámetros.

*Diagrama: **Estabilidad.** La forma y la escala modificada contra el umbral, con bandas del 95 %.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#16-diagrama-6))

La tercera es la sensibilidad del resultado, que es lo que se usará:

| umbral | excesos | $\hat\xi$ | $\hat\beta$ | nivel a 100 años |
|---|---|---|---|---|
| 5 000 | 591 | 0,369 | 4 269 | 183 365 |
| 8 000 | 318 | 0,304 | 5 800 | 147 479 |
| 10 000 | 236 | 0,383 | 5 608 | 183 980 |
| 15 000 | 110 | 0,331 | 7 975 | 161 185 |
| 20 000 | 62 | 0,346 | 9 477 | 165 730 |

La forma oscila entre 0,30 y 0,38 y el nivel a 100 años entre 147 479 y 183 980. No hay un umbral «correcto» que la muestra señale con certeza: conviene dar el resultado con su rango.

## El estimador de Hill del índice de cola

Para colas de potencia ($\xi>0$) hay un estimador más sencillo, el **estimador de Hill** (*Hill estimator*, 1975). Con la muestra ordenada de mayor a menor, $X_{(1)}\ge X_{(2)}\ge\dots\ge X_{(n)}$,

$$
\hat\xi_{H}(k)=\frac1k\sum_{i=1}^{k}\ln\frac{X_{(i)}}{X_{(k+1)}}\tag{16.1}
$$

**Proposición 16.8** (Hill es máxima verosimilitud para la Pareto simple). Sea $Y_i$ Pareto simple por encima de $u$: $P(Y>y)=(u/y)^{1/\xi}$ para $y\ge u$. El estimador de máxima verosimilitud de $\xi$ es $\hat\xi=\frac1k\sum\ln(Y_i/u)$, que es insesgado, con varianza $\xi^2/k$.

**Demostración · [Proposición 16.8](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#tr16-hill-mv).** $W_i=\ln(Y_i/u)$ cumple $P(W>w)=P(Y>ue^{w})=e^{-w/\xi}$: es exponencial de media $\xi$. La verosimilitud es la de una muestra exponencial, $\ell=-k\ln\xi-\sum W_i/\xi$, con $\ell'=-k/\xi+\sum W_i/\xi^2=0$ en $\hat\xi=\bar W$, que es un máximo. Como media de $k$ exponenciales independientes, $E[\hat\xi]=\xi$ y $\operatorname{Var}(\hat\xi)=\xi^2/k$. $\blacksquare$

∎

En [(16.1)](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#eq:tr16-hill) el umbral es $X_{(k+1)}$. El **gráfico de Hill** (*Hill plot*) dibuja $\hat\xi_H(k)$ contra $k$ y se busca la **meseta**.

> **Laboratorio interactivo: El gráfico de Hill: busca la meseta**
>
> Cuatro muestras: los daños a terceros, una Pareto simple, una Pareto II y una exponencial. Mueve $k$ hasta la meseta que veas y pulsa **Comprobar**. ¿En cuál acierta? ¿Qué inventa en la exponencial? La explicación viene debajo.
>
> La banda es ξ ± 1,96 ξ/√k, con el ξ estimado: la de una cola exactamente de Pareto: no incluye el sesgo.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#16-lab-3

El problema es que solo la Pareto simple tiene esa meseta desde cualquier $k$.

**Proposición 16.9** (Hill está sesgado con una cola desplazada). Sea $X$ Lomax, $\bar F(x)=(\eta/(\eta+x))^{1/\xi}$, con $\eta>0$, y $u>0$. Entonces $E[\ln(X/u)\mid X>u]>\xi$.

**Demostración · [Proposición 16.9](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#tr16-sesgo).** Dado $X>u$, $V=\ln\dfrac{X+\eta}{u+\eta}$ es exponencial de media $\xi$, porque $P(V>v)=\bar F\big((u+\eta)e^v-\eta\big)/\bar F(u)=e^{-v/\xi}$. Y para $x>u$ se cumple $x/u>(x+\eta)/(u+\eta)$, porque $x(u+\eta)-u(x+\eta)=\eta(x-u)>0$. Luego $\ln(X/u)>V$ y la esperanza es mayor que $\xi$. $\blacksquare$

∎

Nuestra cola, $10\,000$ más una GPD de $\xi=0{,}4$ y $\beta=6\,000$, es proporcional a $(x+5\,000)^{-2{,}5}$: desplazada con $\eta=5\,000$. En el modelo verdadero, lo que Hill «estima» con umbral 10 000 es 0,529 en vez de 0,4; con 20 000, 0,468; con 50 000, 0,428. El sesgo desaparece, pero muy despacio.

| $k$ | 25 | 50 | 100 | 200 | 300 |
|---|---|---|---|---|---|
| $\hat\xi_H$ | 0,412 | 0,434 | 0,473 | 0,510 | 0,549 |
| error estándar, $\hat\xi_H/\sqrt k$ | 0,082 | 0,061 | 0,047 | 0,036 | 0,032 |

Con $k=200$ el intervalo ingenuo ($0{,}51\pm0{,}07$) **no contiene** la verdad: el error estándar mide la dispersión, no el sesgo.

*Diagrama: **Gráfico de Hill.** La estimación con su banda, el valor verdadero y lo que Hill estima de verdad en el modelo.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#16-diagrama-7))

## Niveles de retorno y períodos de retorno

El **nivel de retorno** (*return level*) $x_T$ es el monto que se supera en promedio una vez cada $T$ años; $T$ es el **período de retorno** (*return period*). No quiere decir que pase cada $T$ años exactos.

**Teorema 16.10** (nivel de retorno). 1. **Por máximos anuales** (GEV): el nivel que el máximo de un año supera con probabilidad $1/T$ es, con $y_T=-\ln(1-1/T)$ y $\xi\ne0$,

$$
x_T=\mu+\frac\sigma\xi\left(y_T^{-\xi}-1\right).
$$

2. **Por excesos**: si los siniestros sobre $u$ llegan como Poisson de $\lambda_u$ al año y sus excesos son GPD, independientes entre sí y del número de llegadas, el nivel que se supera en promedio una vez cada $T$ años, con $\lambda_uT>1$, es

$$
x_T=u+\frac\beta\xi\left((\lambda_uT)^{\xi}-1\right).\tag{16.2}
$$

**Demostración · [Teorema 16.10](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#tr16-retorno).** **1.** Hay que resolver $G(x)=1-1/T$, es decir $\exp\{-[1+\xi(x-\mu)/\sigma]^{-1/\xi}\}=e^{-y_T}$. Entonces $1+\xi(x-\mu)/\sigma=y_T^{-\xi}$, de donde sale $x$.

**2.** El número de siniestros por año que superan $x>u$ es Poisson de media $\lambda_u\,\bar H_{\xi,\beta}(x-u)$ (se conserva cada exceso con probabilidad $\bar H$). Se pide que esa media sea $1/T$: $(1+\xi(x-u)/\beta)^{-1/\xi}=1/(\lambda_uT)$, y se despeja. $\blacksquare$

∎

Los dos métodos están unidos.

**Proposición 16.11** (Poisson más GPD da GEV). Bajo las hipótesis del punto 2, el máximo anual $M$ cumple, para $x\ge u$, $P(M\le x)=G_{\xi,\mu,\sigma}(x)$ con $\sigma=\beta\lambda_u^{\xi}$ y $\mu=u+\dfrac\beta\xi(\lambda_u^{\xi}-1)$.

**Demostración · [Proposición 16.11](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#tr16-union).** $P(M\le x)$ es la probabilidad de que ningún siniestro supere $x$: $\exp\{-\lambda_u(1+\xi(x-u)/\beta)^{-1/\xi}\}$. Se quiere escribir $\lambda_u(1+\xi(x-u)/\beta)^{-1/\xi}=(1+\xi(x-\mu)/\sigma)^{-1/\xi}$, o sea $1+\xi(x-\mu)/\sigma=\lambda_u^{-\xi}\big(1+\xi(x-u)/\beta\big)$. Con $\sigma=\beta\lambda_u^\xi$, el lado izquierdo es $1+\xi(x-\mu)/(\beta\lambda_u^\xi)$; multiplicando todo por $\lambda_u^\xi$ queda $\lambda_u^\xi+\xi(x-\mu)/\beta=1+\xi(x-u)/\beta$, que se cumple si $\lambda_u^\xi-1=\xi(\mu-u)/\beta$. $\blacksquare$

∎

Con el ajuste sobre 10 000, la GEV implicada tiene $\xi=0{,}383$, $\mu=27\,631$ y $\sigma=12\,369$; el ajuste directo a los máximos daba 0,522, 28 009 y 10 347. La forma difiere menos que un error estándar de la estimación directa.

**La incertidumbre.** Dos formas de dar un intervalo. El **método delta** (*delta method*) linealiza: $\operatorname{Var}(\hat x_T)\approx\nabla x_T^\top\,\Sigma\,\nabla x_T$, con $\Sigma$ la matriz de covarianzas de $(\hat\xi,\hat\beta,\hat\lambda_u)$, y da $\hat x_T\pm1{,}96$ errores, simétrico. La **verosimilitud perfil** (*profile likelihood*) fija un valor candidato $q=x_T$, maximiza sobre el resto y conserva los $q$ cuyo máximo no cae más de $\chi^2_{1,\,0{,}95}/2=1{,}92$ (aquí con $\lambda_u$ fija en su estimación). Es asimétrico, como la incertidumbre.

> **Laboratorio interactivo: Nivel de retorno: elige el período y mira el nivel de siniestro y su banda de confianza crecer**
>
> Primero **apuesta** cuántas veces se ensancha la banda al pasar de 30 a 300 años; hasta entonces la gráfica llega solo a $T=30$. Después mueve $T$, cambia el umbral, compara la banda por perfil con la del método delta y revela la curva verdadera.
>
> Con solo 30 años de datos, la gráfica llega hasta T = 30 mientras no apuestes.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#16-lab-4

La tabla resume, con $u=10\,000$, lo que acabas de mover.

| $T$ | estimación | verdad | perfil 95 % | delta 95 % |
|---|---|---|---|---|
| 10 | 73 373 | 81 562 | 55 144–114 273 | 47 227–99 520 |
| 50 | 139 958 | 159 784 | 87 707–290 594 | 57 983–221 933 |
| 100 | 183 980 | 212 434 | 105 699–435 846 | 56 342–311 618 |
| 200 | 241 405 | 281 906 | 126 667–654 460 | 46 919–435 892 |

A 200 años el perfil va de la mitad de la estimación a casi el triple. La verdad está dentro en todos, pero esa banda no permite fijar un capital con precisión. La curva GEV de los máximos da 323 301 a 200 años, y la verdad es 281 906.

*Diagrama: **Curva de niveles de retorno.** Estimación POT con banda perfil, GEV, verdad y los 30 máximos observados.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#16-diagrama-8))

### Práctica (en la terminal): Ajusta en R con `evd::fpot` una Pareto generalizada a los siniestros daneses de incendio y calcula el nivel de retorno a 100 años

Los datos son `danishuni`, 2 167 incendios daneses de 1980 a 1990 (millones de coronas, a precios de 1985), que vienen dentro del paquete `fitdistrplus`, como en el cap. 5. Funciona en R instalado o en [webR](https://webr.r-wasm.org/latest/), sin instalar nada. Trabajas en la carpeta `riesgo` del [cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html); este guion no usa `tr.py`.

1. Si usas R instalado, instala los paquetes una vez.

```
Rscript -e "install.packages(c('evd','fitdistrplus'), repos='https://cloud.r-project.org')"
```

2. Guarda este guion como `retorno.R`. En webR, pégalo en el editor; antes instala con `webr::install(c("evd","fitdistrplus"))`.

```
# Cap. 16: Pareto generalizada a los incendios daneses y nivel de retorno a 100 años
library(evd)
library(fitdistrplus)                     # trae los datos danishuni
data(danishuni)
x <- danishuni$Loss                       # millones de coronas, a precios de 1985
anios <- length(unique(format(danishuni$Date, "%Y")))
npp <- length(x) / anios                  # incendios por año
cat("n =", length(x), " años =", anios, " por año =", round(npp, 2), " máximo =", round(max(x), 1), "\n\n")

# ajuste en dos pasos: primero forma y escala, y desde ellas el nivel de retorno como parámetro
ajustar <- function(u) {
  op <- list(maxit = 20000, reltol = 1e-14)
  f <- fpot(x, threshold = u, npp = npp, method = "Nelder-Mead", control = op)
  k <- f$estimate[["shape"]]; s <- f$estimate[["scale"]]; lam <- f$nat / anios
  inicio <- u + s / k * ((lam * 100)^k - 1)                # nivel superado una vez cada 100 años
  g <- fpot(x, threshold = u, npp = npp, mper = 100, start = list(rlevel = inicio, shape = k),
            method = "Nelder-Mead", control = op)
  list(f = f, g = g)
}

umbrales <- c(5, 10, 15, 20, 30)
res <- NULL
for (u in umbrales) {
  a <- ajustar(u)
  res <- rbind(res, data.frame(umbral = u, excesos = a$f$nat,
    forma = a$f$estimate[["shape"]], ee_forma = a$f$std.err[["shape"]],
    escala = a$f$estimate[["scale"]],
    nivel100 = a$g$estimate[["rlevel"]], ee_nivel = a$g$std.err[["rlevel"]]))
}
print(format(res, digits = 4), row.names = FALSE)

# intervalo de verosimilitud perfil para el umbral de 10 millones
g <- ajustar(10)$g
p <- profile(g, which = "rlevel", conf = 0.999)
ic <- confint(p, "rlevel", level = 0.95)
cat("\numbral 10: nivel a 100 años =", round(g$estimate[["rlevel"]], 1),
    "  intervalo perfil 95 % = (", round(ic[1], 1), ";", round(ic[2], 1), ")\n")

png("retorno.png", width = 900, height = 450)
par(mfrow = c(1, 2))
# exceso medio contra el umbral
us <- seq(1, 40, by = 0.5)
e <- sapply(us, function(u) mean(x[x > u] - u))
plot(us, e, type = "l", xlab = "umbral u", ylab = "exceso medio", main = "Exceso medio")
# nivel de retorno a 100 años contra el umbral
plot(res$umbral, res$nivel100, pch = 16, type = "b", ylim = c(0, max(res$nivel100)),
     xlab = "umbral u", ylab = "nivel a 100 años", main = "Sensibilidad al umbral")
abline(h = max(x), lty = 2)    # el mayor incendio observado
dev.off()
```

3. Córrelo.

```
Rscript retorno.R
```

**Qué observar:** lo sensible que es al umbral. El nivel a 100 años sale 802, 429, 490, 746 y 746 millones de coronas con umbrales 5, 10, 15, 20 y 30, mientras la forma se mueve entre 0,50 y 0,68 y el mayor incendio en 11 años fue de 263. Con umbral 10, el intervalo perfil va de unos 177 a unos 2 100. Y una trampa del cálculo: si se pide el nivel de retorno sin valores de partida, el optimizador por defecto avisa `optimization may not have succeeded` y devuelve cifras equivocadas (281 en vez de 802 con umbral 5). Un aviso de convergencia no se ignora.

> **En la práctica.** El par POT + GPD es habitual para la cola de siniestros grandes en la tarificación de reaseguro no proporcional y en riesgo operacional. En R: `evd`, `extRemes` e `ismev`; en Python, `scipy.stats.genpareto` (su parámetro `c` **sí** es $\xi$, a diferencia de `genextreme`). Antes de extrapolar, pregunta siempre qué umbral se usó, cuántos excesos había y cuánto cambia el resultado al moverlo. El [capítulo 17](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html) usa la GPD como severidad de un evento catastrófico.

## Ejercicios

**Ejercicio 16.1** ★☆☆. Con $u=10\,000$, $\lambda_u=7{,}867$, $\xi=0{,}3835$ y $\beta=5\,608$, calcula el nivel de retorno a 50 años.

**Pista.** Usa [(16.2)](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#eq:tr16-retorno).

**Solución.** $\lambda_uT=393{,}35$ y $393{,}35^{0{,}3835}=9{,}89$. $x_{50}=10\,000+\frac{5\,608}{0{,}3835}(9{,}89-1)\approx140\,000$ (la tabla da 139 958).

**Ejercicio 16.2** ★☆☆. El gráfico de exceso medio de una muestra tiene pendiente 0,6 en la zona recta. ¿Qué forma implica? ¿Existe la varianza?

**Pista.** La pendiente es $\xi/(1-\xi)$.

**Solución.** $\xi=0{,}6/1{,}6=0{,}375$. Como $\xi<1/2$, la varianza existe; el tercer momento no, porque $\xi>1/3$.

**Ejercicio 16.3** ★★☆. Si los excesos sobre 10 000 son GPD con $\xi=0{,}4$ y $\beta=6\,000$, ¿cuál es la distribución de los excesos sobre 25 000 y cuál su media?

**Pista.** Usa [Teorema 16.5](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#tr16-estable) y [Proposición 16.7](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#tr16-emedio).

**Solución.** $\beta'=6\,000+0{,}4\cdot15\,000=12\,000$, forma 0,4. Media $12\,000/0{,}6=20\,000$.

**Ejercicio 16.4** ★★☆. Demuestra que si $Y$ es $H_{\xi,\beta}$ con $\xi>0$, entonces $\ln(1+\xi Y/\beta)$ es exponencial de media $\xi$. ¿Para qué sirve?

**Pista.** Calcula $P(\ln(1+\xi Y/\beta)>w)$.

**Solución.** Es $P(Y>\beta(e^w-1)/\xi)=(e^{w})^{-1/\xi}=e^{-w/\xi}$. Con $\tau=\xi/\beta$ fijo, los $W_i=\ln(1+\tau y_i)$ son exponenciales de media $\xi$, y por eso el máximo en $\xi$ es su promedio. También permite comprobar el ajuste con un gráfico cuantil-cuantil exponencial.

**Ejercicio 16.5** ★★☆. ¿Con qué probabilidad se supera **al menos una vez** el nivel de 100 años en los próximos 30 años, según el método de excesos?

**Pista.** El número de excedencias en 30 años es Poisson.

**Solución.** La media es $30/100=0{,}3$, así que la probabilidad es $1-e^{-0{,}3}=0{,}259$. Un evento «de 100 años» tiene una probabilidad nada despreciable de ocurrir en la vida de una póliza larga.

**Ejercicio 16.6** ★★☆. Demuestra que el nivel de retorno de la GEV y el de excesos coinciden para $T$ grande.

**Pista.** $y_T=-\ln(1-1/T)\approx1/T$; usa [Proposición 16.11](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#tr16-union).

**Solución.** Con $\mu,\sigma$ de [Proposición 16.11](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#tr16-union), el nivel GEV es $u+\frac\beta\xi(\lambda^\xi-1)+\frac{\beta\lambda^\xi}{\xi}(y_T^{-\xi}-1)=u+\frac\beta\xi\big((\lambda/y_T)^\xi-1\big)$. Como $y_T=1/T+O(1/T^2)$, $\lambda/y_T\approx\lambda T$ y se recupera [(16.2)](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#eq:tr16-retorno).

**Ejercicio 16.7** ★★★. Demuestra que el estimador de Hill con muestra de una Pareto simple tiene distribución gamma, y halla el intervalo aproximado del 95 % para $\xi$ con $k=100$ y $\hat\xi=0{,}47$.

**Pista.** Suma de exponenciales independientes.

**Solución.** $\sum W_i$ es gamma de forma $k$ y escala $\xi$, así que $\hat\xi$ es gamma de forma $k$ y escala $\xi/k$: media $\xi$, varianza $\xi^2/k$. Por la normal, $0{,}47\pm1{,}96\cdot0{,}047$: de 0,38 a 0,56.

**Ejercicio 16.8** ★★★. Deduce el gradiente de $x_T$ respecto de $(\xi,\beta,\lambda_u)$ para el método delta.

**Pista.** Con $p=(\lambda_uT)^\xi$, $\partial p/\partial\xi=p\ln(\lambda_uT)$.

**Solución.** $\partial x_T/\partial\xi=-\frac{\beta}{\xi^2}(p-1)+\frac\beta\xi\,p\ln(\lambda_uT)$; $\partial x_T/\partial\beta=(p-1)/\xi$; $\partial x_T/\partial\lambda_u=\beta T^\xi\lambda_u^{\xi-1}$. Como $\hat\lambda_u=n_u/30$ con $n_u$ Poisson, $\operatorname{Var}(\hat\lambda_u)=\lambda_u/30$, y se toma independiente de $(\hat\xi,\hat\beta)$.

## Con la IA

### Prompt para la IA: Audita mi estimación de cola

```
Te paso el umbral que elegí, el número de excesos, la forma y la escala con sus errores, y el nivel de retorno que quiero informar. Antes de opinar, pregúntame qué gráficos miré. Después señala qué supuestos no he comprobado (independencia, estacionariedad, inflación, truncamiento), qué sensibilidad me falta y cómo redactarías el resultado con su incertidumbre. No inventes cifras.
```

## La idea clave

La cola no se extrapola con el ajuste del cuerpo. Se usan los máximos por bloques, con una GEV, o mejor todos los excesos sobre un umbral, con una Pareto generalizada, que el teorema de Pickands-Balkema-de Haan justifica. El umbral se elige por el exceso medio, la estabilidad de los parámetros y la sensibilidad del resultado. Hill es simple pero sesgado si la cola no es una potencia pura. Y el nivel de retorno de un período mayor que los datos se informa **con su intervalo**, que es ancho y asimétrico.

*Para extrapolar a la cola se modelan solo los excesos sobre un umbral alto.*

## Pruébate

### Pruébate

- **¿Qué distribución tienen, aproximadamente, los excesos sobre un umbral alto?**
  Respuesta: Una Pareto generalizada con la misma forma que la GEV de los máximos.
- **¿Qué forma tiene el exceso medio de una GPD?**
  Respuesta: Una recta, de pendiente $\xi/(1-\xi)$.
- **¿Qué pasa con $\xi$ y $\beta-\xi u$ si el modelo es correcto?**
  Respuesta: Permanecen constantes al subir el umbral.
- **¿Qué significa un período de retorno de 100 años?**
  Respuesta: Que el nivel se supera en promedio una vez cada 100 años, no que ocurra cada 100.
- **¿Por qué Hill se equivocó con $k=200$?**
  Respuesta: Porque la cola está desplazada y el estimador tiene sesgo que su error estándar no mide.
- **¿Qué intervalo conviene para un nivel de retorno?**
  Respuesta: El de verosimilitud perfil, que es asimétrico.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la desagrupación (*declustering*) y por qué hace falta antes de ajustar excesos de una serie diaria?
   Pista: busca «declustering extreme values».
2. ¿Cómo se ajusta una GEV cuando la posición cambia con el tiempo o con el clima?
   Pista: busca «non-stationary extreme value model».
3. ¿Qué es el estimador de momentos de Dekkers, Einmahl y de Haan y en qué mejora a Hill?
   Pista: busca «moment estimator extreme value index».
4. ¿Qué son los momentos ponderados por probabilidad y por qué se usan con muestras pequeñas?
   Pista: busca «probability weighted moments GEV».

## Para saber más

### Para saber más

- [Teorema de Pickands-Balkema-de Haan (Wikipedia)](https://en.wikipedia.org/wiki/Pickands%E2%80%93Balkema%E2%80%93De_Haan_theorem) · enunciado y artículos originales, en inglés
- [Distribución de Pareto generalizada (Wikipedia)](https://en.wikipedia.org/wiki/Generalized_Pareto_distribution) · parametrización y momentos, en inglés
- [SciPy: genpareto](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.genpareto.html) · la parametrización que usa Python
- [evd: paquete de R](https://cran.r-project.org/web/packages/evd/index.html) · fpot, fgev y sus perfiles
- [extRemes: paquete de R](https://cran.r-project.org/web/packages/extRemes/index.html) · ajuste de extremos con covariables
- [Período de retorno (Wikipedia)](https://en.wikipedia.org/wiki/Return_period) · definición y confusiones habituales, en inglés
