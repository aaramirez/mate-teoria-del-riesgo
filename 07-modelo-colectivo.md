---
titulo: "Teoría colectiva del riesgo"
curso: "Teoría del riesgo"
posicion: "Capítulo 07 de 20"
url: https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Teoría colectiva del riesgo

*La cartera de automóvil de Mutual Ejemplo tiene unos 50 siniestros al año de 1 500 dólares de media. El total anual vale en promedio 75 000, pero en uno de cada 200 años supera 111 200, y la curva normal dice 108 461. El modelo colectivo trata el total como una suma de un número aleatorio de montos aleatorios, calcula su distribución exacta con la recursión de Panjer y con la transformada rápida de Fourier, y muestra cuánto se equivocan las aproximaciones.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html.

El material de Matemática está en proceso de curado: puede tener errores.

El [modelo individual](https://aaramirez.github.io/mate-teoria-del-riesgo/04-modelo-individual.html) recorre las pólizas una por una. Cuando lo que interesa es el total de una cartera grande, es más cómodo olvidarse de quién tuvo el siniestro y contar **cuántos siniestros hubo** y **cuánto costó cada uno**. Ese cambio de punto de vista es el **modelo colectivo** (*collective risk model*), y con él la distribución del total se calcula exactamente, sin suponer que es normal.

**Observación 7.1** (El caso de Mutual Ejemplo). Mutual Ejemplo es una mutual de 500 vehículos, propiedad de sus socios; Belisario Montilla es su actuario y Reaseguros Ejemplo, su reaseguradora. En el año en curso (2027) espera $\lambda=50$ siniestros, con montos gamma de forma 2 y escala 750 (media 1 500, desviación 1 060,66) y cobra 90 000 en primas, 180 por póliza. Los datos son ficticios.

> **Imagínalo así.** Una panadería no anota qué cliente compró cada pan: cuenta cuántas ventas hubo en el día y cuánto dejó cada una. El total depende de dos sorteos, cuántas veces suena la caja y cuánto marca cada vez, y la caja no necesita saber los nombres. Una aseguradora con muchas pólizas puede llevar la cuenta del mismo modo.

## El modelo colectivo: S = X₁ + … + X_N

**Definición 7.2** (suma aleatoria). Sea $N$ una variable entera no negativa, el número de siniestros del año, y $X_1,X_2,\dots$ montos positivos, independientes entre sí, con la misma distribución $F$ e independientes de $N$. El **total agregado** (*aggregate claim amount*) es

$$
S=X_1+X_2+\dots+X_N,\qquad S=0\ \text{si}\ N=0.\tag{7.1}
$$

La distribución de $S$ se llama **compuesta** (*compound distribution*): compuesta Poisson si $N$ es Poisson, compuesta binomial negativa si $N$ es binomial negativa.

Las hipótesis pesan. Que los montos sean independientes entre sí falla cuando un mismo evento, una granizada o un choque en cadena, golpea a muchas pólizas a la vez: eso se trata en [catástrofes](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html). Que $N$ y $X$ sean independientes falla si los días de lluvia traen más choques y más caros. Y que todos los montos vengan de la misma $F$ supone una cartera homogénea; la [tarificación](https://aaramirez.github.io/mate-teoria-del-riesgo/08-primas-a-priori-con-glm.html) separa a los conductores por perfil.

*Diagrama: **El modelo colectivo en un año.** Primero se sortea cuántos siniestros hay ($N=4$ en el dibujo) y luego cada monto, todos con la misma distribución. A la derecha, el modelo individual: una casilla por póliza, casi todas en cero.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#07-diagrama-1))

Para la cartera base, $N\sim\text{Poisson}(50)$ y $X\sim\text{gamma}(2;750)$. El resto del capítulo calcula la distribución de $S$ completa y de ella las probabilidades que importan: ¿qué tan probable es que el total supere la prima de 90 000?

*Diagrama: **La distribución del total anual.** Calculada con la recursión de Panjer en una malla de 50 dólares. La media es 75 000; en el 12,6 % de los años el total supera la prima de 90 000 y en 1 de cada 200 supera 111 200.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#07-diagrama-2))

## Media, varianza, sesgo y generatriz de momentos de una suma aleatoria (demostración)

Antes de la distribución completa, sus primeros momentos, que se obtienen **condicionando en $N$** ([esperanza condicional](https://aaramirez.github.io/mate-probabilidades-avanzadas/04-esperanza-condicional.html)). Sea $\mu=E[X]$ y $\sigma^2=\operatorname{Var}(X)$. La **función generatriz de momentos** (*moment generating function*) es $M_X(r)=E[e^{rX}]$, y la **generatriz de probabilidades** (*probability generating function*) de $N$ es $P_N(z)=E[z^N]$.

**Teorema 7.3** (momentos de una suma aleatoria). Si existen los momentos que aparecen:

1. $E[S]=E[N]\,\mu$.
2. $\operatorname{Var}(S)=E[N]\,\sigma^2+\operatorname{Var}(N)\,\mu^2$.
3. $M_S(r)=P_N\bigl(M_X(r)\bigr)$, para los $r$ donde el miembro derecho es finito.
4. Si $\kappa_3$ es el tercer momento central (el tercer cumulante), $\kappa_3(S)=E[N]\,\kappa_3(X)+3\operatorname{Var}(N)\,\mu\,\sigma^2+\kappa_3(N)\,\mu^3$.

**Demostración · [Teorema 7.3](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#tr07-momentos).** Dado $N=n$, $S$ es una suma de $n$ variables independientes, así que $E[S\mid N]=N\mu$ y $\operatorname{Var}(S\mid N)=N\sigma^2$. Por la propiedad de la torre, $E[S]=E\bigl[E[S\mid N]\bigr]=E[N]\mu$. Por la descomposición de la varianza,

$$
\operatorname{Var}(S)=E\bigl[\operatorname{Var}(S\mid N)\bigr]+\operatorname{Var}\bigl(E[S\mid N]\bigr)=E[N]\sigma^2+\operatorname{Var}(N)\mu^2.
$$

Para la generatriz, la independencia da $E[e^{rS}\mid N=n]=M_X(r)^n$, y al promediar sobre $N$ queda $E\bigl[M_X(r)^N\bigr]=P_N(M_X(r))$.

Para el tercer momento, sea $K(r)=\ln M(r)$ la generatriz de cumulantes, con $K'(0)=E$, $K''(0)=\operatorname{Var}$ y $K'''(0)=\kappa_3$. Como $P_N(z)=E[e^{N\ln z}]=M_N(\ln z)$, el punto 3 dice $K_S(r)=K_N\bigl(K_X(r)\bigr)$. Derivando tres veces,

$$
K_S'''=K_N'''\,(K_X')^3+3K_N''\,K_X'\,K_X''+K_N'\,K_X''',
$$

y al evaluar en $r=0$, donde $K_X(0)=0$, sale la fórmula. $\blacksquare$

∎

La varianza tiene dos fuentes. La primera, $E[N]\sigma^2$, se debe a que los montos varían; la segunda, $\operatorname{Var}(N)\mu^2$, a que el número de siniestros varía. Con $N$ Poisson, $\operatorname{Var}(N)=E[N]=\lambda$ y las dos se funden en $\operatorname{Var}(S)=\lambda E[X^2]$. Aquí $E[X^2]=3\,375\,000$, así que $\operatorname{Var}(S)=50\cdot3\,375\,000=168\,750\,000$ y la desviación es 12 990: un 17,3 % de la media. En esa suma, los montos aportan 56,25 millones y el número de siniestros 112,5 millones: **dos tercios del riesgo vienen de cuántos, no de cuánto**.

*Diagrama: **Condicionar en N.** Se fija el número de siniestros, se calculan la media y la varianza condicionales y luego se promedia sobre $N$. La varianza total suma la parte de los montos y la del número.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#07-diagrama-3))

> **Laboratorio interactivo: Suma aleatoria: simula con semilla N y luego los montos y compara la media y la varianza de S con las fórmulas**
>
> Elige la distribución de N (Poisson o binomial negativa) y la de los montos, mueve λ y el monto medio, y el laboratorio simula 4 000 años: en cada uno sortea N, suma N montos y guarda el total. Antes de cambiar a la binomial negativa, apuesta cuánto crecerá la desviación. ¿Con montos fijos, qué parte de la varianza queda?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#07-lab-1

## La Poisson compuesta y su cierre bajo sumas independientes

Con $N\sim\text{Poisson}(\lambda)$, $P_N(z)=e^{\lambda(z-1)}$, y el punto 3 del teorema da

$$
M_S(r)=\exp\bigl(\lambda(M_X(r)-1)\bigr).\tag{7.2}
$$

Los cumulantes son entonces $\kappa_k(S)=\lambda E[X^k]$. Se escribe $S\sim\text{CP}(\lambda,F)$. El coeficiente de **asimetría** (*skewness*) es $\gamma=\lambda E[X^3]/(\lambda E[X^2])^{3/2}=E[X^3]/\bigl(\sqrt\lambda\,E[X^2]^{3/2}\bigr)$, que decrece como $1/\sqrt\lambda$: en la cartera base $\gamma=0{,}231$, con 200 siniestros al año sería la mitad. La demostración de la [versión en tiempo continuo](https://aaramirez.github.io/mate-procesos-estocasticos/04-poisson-compuesto-y-no-homogeneo.html) no se repite aquí.

La Poisson compuesta tiene una propiedad que la hace cómoda: **sumar carteras independientes deja el mismo tipo de objeto**.

**Teorema 7.4** (cierre de la Poisson compuesta). Sean $S_i\sim\text{CP}(\lambda_i,F_i)$ independientes, $i=1,\dots,m$. Entonces $S=S_1+\dots+S_m\sim\text{CP}(\lambda,F)$ con

$$
\lambda=\sum_{i=1}^m\lambda_i,\qquad F=\sum_{i=1}^m\frac{\lambda_i}{\lambda}F_i.\tag{7.3}
$$

**Demostración · [Teorema 7.4](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#tr07-cierre).** Se usa la función característica $\varphi_Y(t)=E[e^{itY}]$, que existe siempre (la generatriz de momentos no existe para montos de cola pesada como la Pareto) y determina la distribución. Para una Poisson compuesta, $\varphi_{S_i}(t)=\exp\bigl(\lambda_i(\varphi_{X_i}(t)-1)\bigr)$, con la misma cuenta del teorema de momentos. Por independencia,

$$
\varphi_S(t)=\prod_{i}e^{\lambda_i(\varphi_{X_i}(t)-1)}=\exp\Bigl(\lambda\Bigl(\sum_i\tfrac{\lambda_i}{\lambda}\varphi_{X_i}(t)-1\Bigr)\Bigr).
$$

La suma $\sum(\lambda_i/\lambda)\varphi_{X_i}$ es la función característica de la mezcla $F=\sum(\lambda_i/\lambda)F_i$. Así, $\varphi_S$ es la de una $\text{CP}(\lambda,F)$. $\blacksquare$

∎

La lectura es intuitiva: hay $\lambda$ siniestros esperados en total, y cada uno es «de la cartera $i$» con probabilidad $\lambda_i/\lambda$. Si la cartera base se parte en dos grupos de 30 y 20 siniestros esperados con los mismos montos, se recupera la original: media 75 000 y desviación 12 990. El cierre permite sumar carteras, meses o pólizas y seguir usando las mismas fórmulas; también es el motor del reaseguro por capas del [cap. 11](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html).

*Diagrama: **Dos carteras, una Poisson compuesta.** La suma tiene la tasa sumada y un monto mezclado con pesos $\lambda_i/\lambda$.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#07-diagrama-4))

> **Laboratorio interactivo: Cierre de la Poisson compuesta: suma dos carteras y mira que el resultado es otra Poisson compuesta con la severidad mezclada**
>
> Fija la tasa y el monto de dos carteras (la B puede ser exponencial). El laboratorio calcula cada total con Panjer, los suma por convolución y, aparte, calcula la Poisson compuesta con la tasa sumada y el monto mezclado. Las dos curvas deben coincidir hasta el error de redondeo. ¿Qué forma toma la mezcla cuando las medias de A y B son muy distintas?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#07-lab-2

## Poisson compuesta con parámetro aleatorio y la binomial negativa compuesta

La tasa de siniestros no es la misma todos los años: el precio del combustible, el clima o el estado de las calles mueven a **todas** las pólizas a la vez. Se modela con una tasa aleatoria $\Lambda$: dado $\Lambda$, $S$ es $\text{CP}(\Lambda,F)$. Es la **heterogeneidad común** que el [cap. 6](https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html) llamó riesgo común, a diferencia del riesgo propio de cada conductor, que sí se diversifica; aquí se le añaden los montos.

**Teorema 7.5** (binomial negativa compuesta). Si $\Lambda$ tiene distribución gamma de forma $r$ y media $\lambda$, y dado $\Lambda$, $S\sim\text{CP}(\Lambda,F)$, entonces $S$ es binomial negativa compuesta:

$$
M_S(s)=\Bigl(\frac{p}{1-q\,M_X(s)}\Bigr)^{r},\qquad p=\frac{r}{r+\lambda},\ \ q=1-p.\tag{7.4}
$$

**Demostración · [Teorema 7.5](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#tr07-bn).** Condicionando, $E[e^{sS}\mid\Lambda]=e^{\Lambda(M_X(s)-1)}$. La generatriz de $\Lambda$, gamma de forma $r$ y escala $\lambda/r$, es $M_\Lambda(t)=(1-\lambda t/r)^{-r}$ para $t<r/\lambda$. Evaluada en $t=M_X(s)-1$,

$$
M_S(s)=\Bigl(1-\frac{\lambda}{r}\bigl(M_X(s)-1\bigr)\Bigr)^{-r}=\Bigl(\frac{r}{r+\lambda-\lambda M_X(s)}\Bigr)^{r}=\Bigl(\frac{p}{1-qM_X(s)}\Bigr)^{r}.
$$

El miembro derecho es $P_N(M_X(s))$ con $N$ binomial negativa de parámetros $r$ y $p$, de modo que $S$ tiene la distribución de una suma aleatoria con esa $N$. $\blacksquare$

∎

Por el teorema de momentos, con $\operatorname{Var}(N)=\lambda+\lambda^2/r$,

$$
\operatorname{Var}(S)=\lambda E[X^2]+\operatorname{Var}(\Lambda)\,\mu^2,\qquad\operatorname{Var}(\Lambda)=\lambda^2/r.\tag{7.5}
$$

Con $r=25$ (la tasa varía con desviación 10 alrededor de 50), la desviación del total pasa de 12 990 a 19 843, el cuantil del 99,5 % de 111 200 a 134 050 y $P(S>110\,000)$ de 0,62 % a 4,9 %: ocho veces más. Y el problema **no se diversifica**: si la cartera crece, $\sqrt{\operatorname{Var}(S)}/E[S]$ de la Poisson cae hacia cero, pero el de la mezcla tiende a $1/\sqrt r=0{,}2$. Con $\lambda=5\,000$, la Poisson da 0,017 y la binomial negativa 0,201. Un riesgo común a todas las pólizas no lo elimina ningún número de pólizas.

*Diagrama: **Con y sin tasa aleatoria.** La misma media, 75 000, pero la binomial negativa compuesta es mucho más ancha: el cuantil del 99,5 % salta de 111 200 a 134 050.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#07-diagrama-5))

## La recursión de Panjer (demostración)

¿Cómo calcular la distribución completa de $S$? La definición, $P(S\le x)=\sum_nP(N=n)F^{*n}(x)$, pide la convolución $n$-ésima de $F$ para cada $n$, un trabajo enorme. La **recursión de Panjer** (*Panjer recursion*, 1981) la evita cuando $N$ pertenece a la clase $(a,b,0)$ del [cap. 6](https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html), es decir, $p_n=(a+b/n)\,p_{n-1}$ para $n\ge1$: Poisson ($a=0$, $b=\lambda$), binomial ($a<0$) y binomial negativa ($0<a<1$).

Primero se **discretiza** el monto: con paso $h$, $X$ toma los valores $0,h,2h,\dots$ con probabilidades $f_j=F(jh+h/2)-F(jh-h/2)$ (con $f_0=F(h/2)$). El total toma también múltiplos de $h$, con probabilidades $g_s=P(S=sh)$.

**Lema 7.6** (la simetría de los montos). Si $f^{*n}$ es la distribución de la suma de $n$ montos discretizados, para $n\ge1$ y $s\ge0$,

$$
\sum_{j=0}^{s}j\,f_j\,f^{*(n-1)}_{s-j}=\frac sn\,f^{*n}_s.
$$

**Demostración · [Lema 7.6](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#tr07-simetria).** El miembro izquierdo es $E\bigl[X_1\,\mathbf 1\{X_1+\dots+X_n=s\}\bigr]$ (en unidades de $h$), al separar $X_1=j$ del resto. Por simetría, ese número es igual para $X_2,\dots,X_n$. La suma de los $n$ es $E\bigl[(X_1+\dots+X_n)\mathbf 1\{\cdot=s\}\bigr]=s\,f^{*n}_s$, de donde cada uno vale $s\,f^{*n}_s/n$. $\blacksquare$

∎

**Teorema 7.7** (recursión de Panjer). Si $N$ es de la clase $(a,b,0)$ y $f_j$ es una severidad en los enteros no negativos, entonces $g_0=P_N(f_0)$ y, para $s\ge1$,

$$
g_s=\frac{1}{1-a f_0}\sum_{j=1}^{s}\Bigl(a+\frac{b\,j}{s}\Bigr)f_j\,g_{s-j}.\tag{7.6}
$$

**Demostración · [Teorema 7.7](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#tr07-panjer).** $g_0=\sum_np_n f_0^n=P_N(f_0)$, porque el total es cero solo si todos los montos son cero. Para $s\ge1$, usando $f^{*0}_s=0$,

$$
g_s=\sum_{n\ge1}p_n f^{*n}_s=\sum_{n\ge1}\Bigl(a+\frac bn\Bigr)p_{n-1}f^{*n}_s.
$$

Ahora $f^{*n}_s=\sum_{j=0}^sf_j f^{*(n-1)}_{s-j}$ (la convolución) y, por el lema, $\frac1n f^{*n}_s=\sum_{j=0}^s\frac js f_j f^{*(n-1)}_{s-j}$. Entonces

$$
\Bigl(a+\frac bn\Bigr)f^{*n}_s=\sum_{j=0}^{s}\Bigl(a+\frac{bj}{s}\Bigr)f_j\,f^{*(n-1)}_{s-j}.
$$

Se sustituye y se intercambian las sumas (todo es absolutamente convergente, con $\sum_np_{n-1}f^{*(n-1)}_{s-j}=g_{s-j}$):

$$
g_s=\sum_{j=0}^{s}\Bigl(a+\frac{bj}{s}\Bigr)f_j\,g_{s-j}=a f_0\,g_s+\sum_{j=1}^{s}\Bigl(a+\frac{bj}{s}\Bigr)f_j\,g_{s-j}.
$$

El término $j=0$ contiene $g_s$, con coeficiente $af_0<1$: se despeja. $\blacksquare$

∎

Para la Poisson queda $g_s=\frac{\lambda}{s}\sum_{j=1}^{s}j f_j g_{s-j}$ con $g_0=e^{-\lambda(1-f_0)}$. Cada paso usa solo los anteriores, así que la distribución hasta $M$ se calcula exacta en un número finito de operaciones (del orden de $M$ por la longitud de la severidad). Con $h=50$, severidad hasta 20 000 y $M=6\,000$ (es decir, hasta 300 000 dólares) la masa es 1 y la media 74 999,998: la única aproximación es la discretización del monto. Dos cuidados: con $\lambda$ muy grande $g_0$ se hace tan pequeño que desborda hacia cero (con $\lambda=1\,000$ ya lo es, y hay que escalar), y la fórmula de la binomial puede ser numéricamente inestable.

*Diagrama: **La recursión, paso a paso.** Discretizar, arrancar en $g_0$, avanzar de $s$ en $s$ hasta acumular casi toda la probabilidad y leer cuantiles y colas.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#07-diagrama-6))

> **Laboratorio interactivo: Panjer en vivo: mueve λ y la severidad y mira construirse la distribución agregada**
>
> Elige la tasa, la forma del monto (gamma, exponencial o Pareto) y su media; con «avance de la recursión» o con el botón miras cómo aparece $g_s$ paso a paso, desde cero hasta la derecha. Con los valores iniciales (λ = 50, gamma, 1 500) el cuantil del 99,5 % es 111 200 y $P(S>90\,000)$, 12,6 %. ¿Qué pasa con la cola al pasar a Pareto con la misma media?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#07-lab-3

## La transformada rápida de Fourier: raíces de la unidad, relleno con ceros y aliasing

Hay otra ruta, que no recorre los pasos uno a uno. La **transformada discreta de Fourier** de una severidad en $n$ puntos es $\hat f_k=\sum_{j=0}^{n-1}f_j\,\omega^{-jk}$, con $\omega=e^{2\pi i/n}$: la generatriz de probabilidades evaluada en las **raíces de la unidad**. El algoritmo que la calcula en $O(n\log n)$ operaciones es la **FFT** (*fast Fourier transform*, transformada rápida de Fourier).

Como $\hat f_k$ es $P_X(\omega^{-k})$ y el punto 3 del teorema de momentos dice $P_S=P_N(P_X)$, la transformada de $S$ se obtiene aplicando $P_N$ a cada $\hat f_k$. Para la Poisson, $\hat g_k=e^{\lambda(\hat f_k-1)}$. Invertir esa transformada devuelve la distribución.

El **procedimiento**:

1. Discretizar la severidad, $f_0,\dots,f_m$.
2. **Rellenar con ceros** (*zero padding*) hasta $n$ puntos, con $n$ una potencia de 2 mucho mayor que $m$.
3. Calcular $\hat f$ con la FFT.
4. Calcular $\hat g_k=P_N(\hat f_k)$, punto a punto.
5. Invertir con la FFT inversa: $\tilde g$.

El resultado no es exactamente $g$. La transformada trabaja en una circunferencia: la posición $n$ es la misma que la 0. Lo que cae más allá del final de la malla vuelve a entrar por el principio. Ese error se llama **aliasing** (*solapamiento*: unos totales muy grandes se hacen pasar por totales pequeños).

**Teorema 7.8** (el error por aliasing). Sea $f$ con soporte en $\{0,\dots,n-1\}$, $g_s$ la distribución exacta de $S$ (en unidades de $h$) y $\tilde g$ el resultado de la FFT de tamaño $n$. Entonces, para $0\le s<n$,

$$
\tilde g_s=\sum_{m=0}^{\infty}g_{s+mn}=g_s+g_{s+n}+g_{s+2n}+\dots\tag{7.7}
$$

En particular, el error es no negativo y $\sum_{s=0}^{n-1}|\tilde g_s-g_s|=P(S\ge nh)$.

**Demostración · [Teorema 7.8](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#tr07-alias).** La función característica discreta de $S$ es $\sum_{s\ge0}g_s\omega^{-ks}=E[\omega^{-kS}]$ (con $S$ en unidades), que converge absolutamente y vale $P_N\bigl(E[\omega^{-kX}]\bigr)=P_N(\hat f_k)=\hat g_k$, porque $f$ cabe en los $n$ puntos. La inversa calcula, para $0\le t<n$,

$$
\tilde g_t=\frac1n\sum_{k=0}^{n-1}\omega^{kt}\,\hat g_k=\sum_{s\ge0}g_s\,\frac1n\sum_{k=0}^{n-1}\omega^{k(t-s)}.
$$

La suma interior es una serie geométrica de razón $\omega^{t-s}$: si $t-s$ es múltiplo de $n$, cada término vale 1 y el promedio es 1; si no, la suma es $(1-\omega^{n(t-s)})/(1-\omega^{t-s})=0$. Por lo tanto sobreviven exactamente los $s\equiv t\pmod n$, es decir, $s=t+mn$. El error es $\tilde g_t-g_t=\sum_{m\ge1}g_{t+mn}\ge0$, y al sumar sobre $t$ aparecen todos los $s\ge n$ una sola vez: $P(S\ge nh)$. $\blacksquare$

∎

El teorema convierte un error misterioso en una probabilidad que se puede controlar: basta que $nh$ deje fuera casi toda la cola. Con $h=50$ y $n=2\,048$, $nh=102\,400$ y $P(S\ge102\,400)=2{,}3\,\%$: esa probabilidad reaparece sumada al principio, donde no corresponde, y la media que calcula la FFT es 72 646 en lugar de 75 000. Con $n=4\,096$ (204 800) el error cae al nivel del redondeo. La **cota de Chernoff**, $P(S\ge x)\le e^{-rx}M_S(r)$ para $r>0$, sirve para elegir $n$ sin conocer $g$.

*Diagrama: **El camino de la FFT.** Se rellena con ceros, se transforma, se aplica $P_N$ punto a punto y se invierte. El relleno es la distancia entre la severidad y el final de la malla.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#07-diagrama-7))

*Diagrama: **Aliasing con 2 048 puntos.** La cola que queda a la derecha de $nh=102\,400$ (en rojo) reaparece a la izquierda: la curva de la FFT se separa de la exacta.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#07-diagrama-8))

> **Laboratorio interactivo: FFT frente a Panjer: mueve el tamaño de la malla y el relleno con ceros y mira la masa de la cola volver al inicio por aliasing**
>
> Con el deslizador eliges $n=2^k$, con $k$ de 9 a 13, y con la lista el paso $h$. El laboratorio calcula las dos distribuciones y marca en rojo lo que volvió al principio. Empieza en $n=2\,048$, donde todavía se nota: sube $n$ hasta que la suma de diferencias caiga a cero. ¿Coincide con $P(S\ge nh)$? ¿Qué pasa al duplicar $h$ con el mismo $n$?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#07-lab-4

### Práctica (en la terminal): La Poisson compuesta con `numpy.fft` sobre la severidad discretizada, comparada con Panjer

Trabajas en la carpeta `riesgo` del [cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html), con el entorno activado. El programa compara la FFT con Panjer para varios tamaños de malla y cronometra las dos con λ grande.

```
# Windows
cd $HOME\riesgo
.venv\Scripts\activate
curl.exe -O https://aaramirez.github.io/mate-teoria-del-riesgo/datos/tr.py

# macOS y Linux
cd ~/riesgo
source .venv/bin/activate
curl -O https://aaramirez.github.io/mate-teoria-del-riesgo/datos/tr.py
```

1. Guarda este programa como `fft_panjer.py`.

```
"""Cap. 7: la Poisson compuesta con numpy.fft frente a la recursión de Panjer.
Uso: python fft_panjer.py   (en la carpeta riesgo, con el entorno activado; escribe fft_panjer.png)"""
import time

import matplotlib.pyplot as plt
import numpy as np

import tr

h = 50
f = tr.discretizar(tr.SEV, h, 400)          # severidad gamma(2; 750) en 0, 50, …, 20 000

def agregada_fft(lam, f, n):
    relleno = np.zeros(n)
    relleno[:len(f)] = f                     # ceros hasta n puntos
    fhat = np.fft.fft(relleno)
    return np.real(np.fft.ifft(np.exp(lam * (fhat - 1))))

print("λ = 50: Panjer contra FFT según el número de puntos n")
g = tr.panjer_poisson(50, f, 10000)      # más allá del mayor n, para sumar la cola desde nh
for n in (1024, 2048, 3000, 4096, 8192):
    ff = agregada_fft(50, f, n)
    m = min(n, len(g))
    print(f"  n = {n:5d}: diferencia total {np.abs(ff[:m] - g[:m]).sum():.2e}, P(S >= n·h) = {g[n:].sum():.2e}")

print("\nTiempos (segundos) con λ grande")
for lam, m, n in ((50, 6000, 8192), (200, 12000, 16384), (700, 30000, 32768)):
    t0 = time.perf_counter()
    g = tr.panjer_poisson(lam, f, m)
    t1 = time.perf_counter()
    ff = agregada_fft(lam, f, n)
    t2 = time.perf_counter()
    q = np.searchsorted(g.cumsum(), 0.995) * h
    qf = np.searchsorted(ff.cumsum(), 0.995) * h
    print(f"  λ = {lam}: Panjer {t1 - t0:.4f}, FFT {t2 - t1:.4f}; percentil 99,5: {q} y {qf}")

g = tr.panjer_poisson(50, f, 3000)
ff = agregada_fft(50, f, 2048)
x = np.arange(3001) * h
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(x, g, label="Panjer (exacta)")
ax.plot(x[:2048], ff, "--", label="FFT con n = 2048")
ax.axvline(2048 * h, color="red", lw=1)
ax.set_xlabel("total anual S")
ax.legend()
plt.tight_layout()
plt.savefig("fft_panjer.png", dpi=120)
plt.show()
```

2. Córrelo.

```
# Windows
python fft_panjer.py

# macOS y Linux
python3 fft_panjer.py
```

**Qué observar:** que con $n=1\,024$ y $n=2\,048$ la diferencia total es exactamente $P(S\ge nh)$ (0,97 y 0,023), como dice el teorema, y que desde $n=4\,096$ las dos coinciden hasta el redondeo: la diferencia queda cerca de $10^{-14}$, el ruido de la aritmética de la máquina, y la cola es todavía menor. La cola se suma directamente, con Panjer calculado más allá de $n$: restar de 1 la probabilidad acumulada le agregaría la pizca de severidad que se corta en 20 000 dólares y parecería que el teorema falla. Con λ grande la FFT es varias veces más rápida (en una computadora de prueba, con λ = 700, más de diez veces) y da el mismo percentil del 99,5 %. Los tiempos cambian de una máquina a otra.

## Aproximaciones: normal, gamma trasladada y normal-potencia

Antes de estas máquinas, y todavía para cuentas rápidas, se aproximaba $S$ por una distribución con los mismos momentos. Con $m=E[S]$, $\sigma_S$ su desviación y $\gamma$ su asimetría:

- **Normal.** $S\approx N(m,\sigma_S^2)$. Usa el [teorema central del límite](https://aaramirez.github.io/mate-probabilidades-avanzadas/08-teorema-central-del-limite.html); el error es del orden de $1/\sqrt\lambda$ y la curva es simétrica, aunque $S$ no lo es. Cuantil: $m+z_p\,\sigma_S$.
- **Gamma trasladada** (*translated gamma*). $S\approx k+G$, con $G$ gamma de forma $\alpha$ y escala $\eta$ (la notación del [cap. 5](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html)). Iguala media, varianza y asimetría.
- **Normal-potencia** (*normal power*, NP). Corrige el cuantil normal con la asimetría: $x_p\approx m+\sigma_S\bigl(z_p+\frac\gamma6(z_p^2-1)\bigr)$, el primer término de la expansión de Cornish y Fisher.

**Proposición 7.9** (los parámetros de la gamma trasladada). La distribución $k+G$, con $G$ gamma de forma $\alpha$ y escala $\eta$, tiene la media $m$, la desviación $\sigma_S$ y la asimetría $\gamma>0$ de $S$ si

$$
\alpha=\frac{4}{\gamma^2},\qquad\eta=\frac{\sigma_S\,\gamma}{2},\qquad k=m-\frac{2\sigma_S}{\gamma}.\tag{7.8}
$$

**Demostración · [Proposición 7.9](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#tr07-gamma).** La traslación no cambia la varianza ni el tercer momento central. La asimetría de la gamma es $2/\sqrt\alpha$, así que $\gamma=2/\sqrt\alpha$ da $\alpha=4/\gamma^2$. La varianza es $\alpha\eta^2=\sigma_S^2$, de donde $\eta=\sigma_S/\sqrt\alpha=\sigma_S\gamma/2$. Por último, la media es $k+\alpha\eta=m$, con $\alpha\eta=2\sigma_S/\gamma$. $\blacksquare$

∎

Con la cartera base, $\gamma=0{,}2309$, así que $\alpha=75$, $\eta=1\,500$ y $k=-37\,500$. Los resultados frente a la exacta:

| percentil | exacta (Panjer) | normal | gamma trasladada | normal-potencia |
|---|---|---|---|---|
| 95 % | 97 200 | 96 367 | 97 185 | 97 220 |
| 99 % | 107 350 | 105 220 | 107 406 | 107 426 |
| 99,5 % | 111 200 | 108 461 | 111 270 | 111 278 |
| 99,9 % | 119 300 | 115 143 | 119 448 | 119 418 |

La normal se queda corta en la cola: en el 99,5 % le faltan 2 739 dólares y en $P(S>110\,000)$ da 0,35 % cuando la exacta es 0,62 %, casi la mitad. Las dos que usan la asimetría yerran en decenas de dólares. No es casualidad de esta cartera, pero tampoco una garantía: las dos se pueden equivocar con montos de cola pesada, donde la asimetría ni siquiera existe (con una Pareto de $\alpha=2{,}5$ el tercer momento es infinito).

*Diagrama: **Las colas en escala logarítmica.** La normal cae demasiado rápido y subestima los totales altos; las otras dos van casi encima de la exacta.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#07-diagrama-9))

> **Laboratorio interactivo: Compara la exacta con la normal y la gamma trasladada en el percentil que elijas**
>
> Elige el percentil, la tasa de siniestros y la forma del monto. La gráfica dibuja $P(S>x)$ en escala logarítmica con las cuatro curvas, y la lectura da cada cuantil y su error. Con λ = 50 y 99,5 %, la normal queda 2 739 dólares abajo. Prueba λ = 10 y λ = 200: ¿cuánto se reduce el error relativo de la normal?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#07-lab-5

### Práctica (en la terminal): `actuar::aggregateDist`: la distribución agregada por Panjer, por simulación y por aproximación normal

Necesitas R con el paquete `actuar`, instalado en tu máquina (desde la consola de R, `install.packages("actuar")`) o en [webR](https://webr.r-wasm.org/latest/) en el navegador, sin instalar nada (ahí el paquete se instala con la misma orden). Copia el guion en la consola o guárdalo como `agregada.R`.

```
# Windows, macOS y Linux
Rscript -e "install.packages('actuar', repos='https://cloud.r-project.org')"
Rscript agregada.R
```

```
# Distribución agregada de la cartera base: recursión, simulación, normal y gamma trasladada
library(actuar)
set.seed(2026)

lambda <- 50
h <- 50
fx <- discretize(pgamma(x, shape = 2, scale = 750), from = 0, to = 20000,
                 step = h, method = "rounding")

rec <- aggregateDist("recursive", model.freq = "poisson", model.sev = fx,
                     lambda = lambda, x.scale = h, maxit = 10000)
sim <- aggregateDist("simulation", nb.simul = 100000,
                     model.freq = expression(data = rpois(50)),
                     model.sev = expression(data = rgamma(2, scale = 750)))

media <- lambda * 1500
varianza <- lambda * 2 * 3 * 750^2
sesgo <- lambda * 2 * 3 * 4 * 750^3 / varianza^1.5
nor <- aggregateDist("normal", moments = c(media, varianza))

p <- c(0.99, 0.995)
alfa <- 4 / sesgo^2
escala <- sqrt(varianza) * sesgo / 2
corrimiento <- media - 2 * sqrt(varianza) / sesgo

tabla <- rbind(
  recursion = quantile(rec, p),
  simulacion = quantile(sim, p),
  normal = quantile(nor, p),
  gamma_trasladada = corrimiento + qgamma(p, shape = alfa, scale = escala)
)
colnames(tabla) <- c("99 %", "99,5 %")
print(round(tabla))
cat("error frente a la recursion en 99,5 %:\n")
print(round(tabla[, 2] - tabla[1, 2]))
cat("media de la recursion:", round(mean(rec)), " P(S > 90000):", round(1 - rec(90000), 4), "\n")

curve(1 - rec(x), from = 75000, to = 135000, log = "y", n = 1000,
      xlab = "total anual", ylab = "P(S > x)")
curve(1 - pnorm(x, media, sqrt(varianza)), add = TRUE, col = "red")
curve(1 - pgamma(x - corrimiento, shape = alfa, scale = escala), add = TRUE, col = "blue", lty = 2)
```

1. El parámetro `maxit` importa: sin él la recursión de `actuar` se detiene a los 500 pasos (25 000 dólares) y avisa que no terminó.
2. Cambia `nb.simul` a 10 000 y mira cuánto se mueve la estimación simulada.

**Qué observar:** en el 99,5 %, la recursión da 111 200, la simulación 111 208, la gamma trasladada 111 270 y la normal 108 461, es decir, la normal es la que más se aleja (2 739 menos). `P(S > 90 000)` sale 0,1259.

## Comparación del modelo individual y del colectivo

El [individual](https://aaramirez.github.io/mate-teoria-del-riesgo/04-modelo-individual.html) es más fiel a una cartera concreta: cada póliza tiene su probabilidad $q_i$ y su monto, y en un año cada una tiene a lo sumo un siniestro. El colectivo permite varios siniestros por póliza y se calcula más rápido. Para acercarlos se toma $\lambda_i=q_i$ por póliza (misma media) y se usa el cierre: $\lambda=\sum q_i$, con el monto mezclado. La media coincide y la varianza del colectivo es **mayor**: $\sum q_iE[X_i^2]$ frente a $\sum\bigl(q_iE[X_i^2]-q_i^2E[X_i]^2\bigr)$. La diferencia, $\sum q_i^2E[X_i]^2$, es pequeña si las $q_i$ son pequeñas.

Con el seguro de vida de grupo del cap. 4 (30 conductores de los socios, $\lambda=0{,}85$):

|  | media | desviación | $P(S=0)$ | cuantil 99 % |
|---|---|---|---|---|
| individual (exacto) | 19 000 | 22 930 | 0,4214 | 90 000 |
| colectivo (Poisson) | 19 000 | 23 452 | 0,4274 | 100 000 |

El colectivo es un poco más **conservador**: da una cola más pesada. Con las 500 pólizas de automóvil ocurre lo mismo: si cada una tuviera a lo sumo un siniestro (probabilidad 0,10), el total sería una binomial compuesta, con desviación 12 550 y cuantil del 99,5 % de 109 850, frente a 12 990 y 111 200 de la Poisson. La otra aproximación habitual, $\lambda_i=-\ln(1-q_i)$, iguala la probabilidad de no tener siniestros en lugar de la media.

*Diagrama: **Individual contra colectivo en el grupo de 30.** Las barras casi coinciden; el colectivo, con la misma media, tiene la cola un poco más pesada.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#07-diagrama-10))

> **En la práctica.** Con severidades y frecuencias ajustadas a datos, el modelo colectivo alimenta el capital: la prima, la retención del reaseguro y la probabilidad de ruina de los capítulos siguientes salen de la distribución de $S$. Las aproximaciones sirven para revisar de cabeza un número; para decidir con el 99,5 % se calcula la distribución.

## Ejercicios

**Ejercicio 7.1** ★☆☆. Si la mutual creciera a 800 pólizas con la misma frecuencia ($\lambda=80$) y los mismos montos, ¿cuál sería $E[S]$ y su desviación? ¿Cómo cambia el coeficiente de variación respecto de la cartera actual?

**Pista.** $\operatorname{Var}(S)=\lambda E[X^2]$ con $E[X^2]=3\,375\,000$.

**Solución.** $E[S]=80\cdot1\,500=120\,000$ y $\operatorname{Var}(S)=270\,000\,000$, desviación 16 432. El coeficiente de variación baja de $12\,990/75\,000=0{,}173$ a $0{,}137$: un factor $\sqrt{50/80}$.

**Ejercicio 7.2** ★☆☆. Dos carteras independientes: A, con $\lambda=30$ y montos gamma(2; 750), y B, con $\lambda=10$ y montos exponenciales de media 3 000. ¿Qué Poisson compuesta es la suma? Calcula su media y su desviación.

**Pista.** El cierre: $\lambda=40$; los momentos de la mezcla son el promedio ponderado de los momentos.

**Solución.** $\lambda=40$, $F=\tfrac34F_A+\tfrac14F_B$. $E[X]=(30\cdot1\,500+10\cdot3\,000)/40=1\,875$, así que $E[S]=75\,000$. $E[X^2]=(30\cdot3\,375\,000+10\cdot18\,000\,000)/40=7\,031\,250$, $\operatorname{Var}(S)=281\,250\,000$ y desviación 16 771.

**Ejercicio 7.3** ★★☆. Los montos valen 1 000 con probabilidad 0,6 y 2 000 con 0,4, y $N\sim\text{Poisson}(1)$. Calcula con Panjer $g_0,\dots,g_3$ y $P(S>3\,000)$.

**Pista.** $h=1\,000$, $f_1=0{,}6$, $f_2=0{,}4$, $g_s=\frac1s\sum_j j f_j g_{s-j}$.

**Solución.** $g_0=e^{-1}=0{,}367879$; $g_1=f_1g_0=0{,}220728$; $g_2=\frac12(f_1g_1+2f_2g_0)=0{,}213370$; $g_3=\frac13(f_1g_2+2f_2g_1)=0{,}101535$. Suman 0,903512, así que $P(S>3\,000)=0{,}0965$.

**Ejercicio 7.4** ★★☆. Con $\lambda=100$ y montos gamma(2; 750), calcula los parámetros de la gamma trasladada.

**Pista.** La asimetría escala como $1/\sqrt\lambda$: parte de $\gamma=0{,}2309$ con $\lambda=50$.

**Solución.** $\gamma=0{,}2309/\sqrt2=0{,}1633$, $\sigma_S=\sqrt{100\cdot3\,375\,000}=18\,371$. Entonces $\alpha=4/\gamma^2=150$, $\eta=\sigma_S\gamma/2=1\,500$ y $k=150\,000-2\cdot18\,371/0{,}1633=-75\,000$.

**Ejercicio 7.5** ★★☆. Usa la cota de Chernoff, $P(S\ge x)\le\exp\bigl(\lambda(M_X(r)-1)-rx\bigr)$, con $\lambda=50$, $M_X(r)=(1-750r)^{-2}$ y $r=0{,}0004$, para acotar el aliasing con $n=4\,096$ y $h=50$.

**Pista.** $x=nh=204\,800$.

**Solución.** $750r=0{,}3$, $M_X=1/0{,}49=2{,}0408$, $\lambda(M_X-1)=52{,}04$ y $rx=81{,}92$. La cota es $e^{52{,}04-81{,}92}=e^{-29{,}88}\approx1{,}1\cdot10^{-13}$: el error por aliasing queda por debajo de ese número.

**Ejercicio 7.6** ★★☆. Prueba que si $S\sim\text{CP}(\lambda,F)$ los cumulantes son $\kappa_k=\lambda E[X^k]$ y que la asimetría es del orden $1/\sqrt\lambda$.

**Pista.** $K_S(r)=\lambda(M_X(r)-1)$ y $M_X(r)=\sum_kE[X^k]r^k/k!$.

**Solución.** $K_S(r)=\ln M_S(r)=\lambda\bigl(M_X(r)-1\bigr)=\sum_{k\ge1}\lambda E[X^k]\,r^k/k!$, así que el coeficiente de $r^k/k!$, el cumulante, es $\lambda E[X^k]$. Luego $\gamma=\kappa_3/\kappa_2^{3/2}=\lambda E[X^3]/(\lambda E[X^2])^{3/2}=\lambda^{-1/2}E[X^3]/E[X^2]^{3/2}$.

**Ejercicio 7.7** ★★★. Demuestra la recursión de Panjer para la binomial compuesta: con $N\sim\text{Bin}(m,q)$, ¿cuáles son $a$, $b$ y $g_0$? Comprueba la condición $1-af_0>0$.

**Pista.** Calcula $p_n/p_{n-1}=\frac{m-n+1}{n}\cdot\frac{q}{1-q}$ y escríbelo como $a+b/n$.

**Solución.** $p_n/p_{n-1}=-\frac{q}{1-q}+\frac{(m+1)q/(1-q)}{n}$, así que $a=-q/(1-q)<0$ y $b=(m+1)q/(1-q)$. $g_0=P_N(f_0)=(1-q+qf_0)^m$. Como $a<0$, $1-af_0\ge1>0$. La recursión es entonces [(7.6)](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#eq:tr07-panjer) con esos valores; es la que calcula las 500 pólizas de la comparación.

**Ejercicio 7.8** ★★★. Sea $\Lambda$ una tasa aleatoria cualquiera con media $\lambda$ y varianza finita, y $S\mid\Lambda\sim\text{CP}(\Lambda,F)$. Demuestra que $\operatorname{Var}(S)=\lambda E[X^2]+\operatorname{Var}(\Lambda)\mu^2$ y que, si $\operatorname{Var}(\Lambda)=c\lambda^2$, el coeficiente de variación tiende a $\sqrt c$.

**Pista.** Descompón la varianza condicionando en $\Lambda$.

**Solución.** $\operatorname{Var}(S)=E[\Lambda E[X^2]]+\operatorname{Var}(\Lambda\mu)=\lambda E[X^2]+\mu^2\operatorname{Var}(\Lambda)$. Entonces $\operatorname{Var}(S)/(\lambda\mu)^2=E[X^2]/(\lambda\mu^2)+\operatorname{Var}(\Lambda)/\lambda^2\to c$, y su raíz es $\sqrt c$. Con la gamma, $c=1/r$.

## Con la IA

### Prompt para la IA: Explícame mi distribución agregada

```
Tengo una Poisson compuesta con λ y una severidad que te describo. Explícame, sin darme el resultado hecho, cómo discretizar la severidad, cuántos puntos necesito para que la recursión de Panjer llegue al cuantil que me interesa y cómo elegir n para la FFT usando una cota de la cola. Después revisa mi código y señala errores de índices.
```

## La idea clave

El total de una cartera es $S=X_1+\dots+X_N$. Sus momentos salen de condicionar en $N$, y con $N$ Poisson las carteras independientes se suman en otra Poisson compuesta. Cuando $N$ es de la clase $(a,b,0)$, la distribución entera se calcula paso a paso con Panjer; la FFT la calcula toda de una vez, con un error igual a la probabilidad de la cola que no cabe en la malla. La normal queda corta en la cola derecha; la gamma trasladada y la normal-potencia, que usan la asimetría, casi aciertan.

*Con la recursión de Panjer, la distribución de una suma aleatoria se calcula exacta en un número finito de pasos.*

## Pruébate

### Pruébate

- **¿Cuál es la varianza de una Poisson compuesta?**
  Respuesta: $\lambda E[X^2]$.
- **¿De dónde salen las dos partes de la varianza de una suma aleatoria?**
  Respuesta: De los montos, $E[N]\sigma^2$, y del número de siniestros, $\operatorname{Var}(N)\mu^2$.
- **¿Qué es la suma de dos Poisson compuestas independientes?**
  Respuesta: Otra, con la tasa sumada y el monto mezclado con pesos $\lambda_i/\lambda$.
- **¿Qué pide Panjer sobre $N$?**
  Respuesta: Que sea de la clase $(a,b,0)$: Poisson, binomial o binomial negativa.
- **¿Cuál es el error por aliasing de la FFT?**
  Respuesta: La probabilidad de que $S$ sea al menos $nh$, sumada de vuelta al principio de la malla.
- **¿Qué aproximación usa la asimetría?**
  Respuesta: La gamma trasladada y la normal-potencia.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Por qué la FFT necesita solo del orden de $n\log n$ operaciones en lugar de $n^2$?
   Pista: busca «Cooley-Tukey algorithm».
2. ¿Qué es la inclinación exponencial (*exponential tilting*) y cómo reduce el aliasing sin agrandar la malla?
   Pista: busca «exponential tilting FFT aggregate loss».
3. Cuando $g_0$ desborda a cero, se puede escalar la recursión o partir $\lambda$ en trozos y convolucionar los resultados. ¿Cuál de las dos acumula menos error y cuál cuesta menos?
   Pista: busca «Panjer recursion underflow scaling».
4. ¿Qué es la recursión de De Pril para el modelo individual?
   Pista: busca «De Pril recursion individual risk model».
5. ¿Cómo se estiman con simulación cuantiles muy extremos sin millones de réplicas?
   Pista: busca «importance sampling compound Poisson tail».

## Para saber más

### Para saber más

- [Panjer (1981), Recursive evaluation of a family of compound distributions](https://www.casact.org/library/astin/vol12no1/22.pdf) · el artículo original de la recursión (PDF)
- [Embrechts y Frei, Panjer recursion versus FFT for compound distributions](http://hdl.handle.net/20.500.11850/20787) · cuándo conviene cada método y cómo controlar el aliasing
- [actuar: modelos de riesgo](https://cran.r-project.org/web/packages/actuar/vignettes/risk.pdf) · la documentación de aggregateDist, con los cinco métodos
- [numpy.fft](https://numpy.org/doc/stable/reference/routines.fft.html) · la convención de signos y de normalización de la FFT
- [Poisson compuesto (Procesos estocásticos)](https://aaramirez.github.io/mate-procesos-estocasticos/04-poisson-compuesto-y-no-homogeneo.html) · la versión en el tiempo, con el proceso de Poisson compuesto
- [Teorema central del límite](https://aaramirez.github.io/mate-probabilidades-avanzadas/08-teorema-central-del-limite.html) · por qué y cuándo la normal aproxima una suma
- [Distribución de Poisson compuesta (Wikipedia)](https://en.wikipedia.org/wiki/Compound_Poisson_distribution) · cumulantes, ejemplos y relación con Tweedie, en inglés
