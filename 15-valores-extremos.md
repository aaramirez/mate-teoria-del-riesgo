---
titulo: "Fluctuaciones de los máximos y teoría de valores extremos"
curso: "Teoría del riesgo"
posicion: "Capítulo 15 de 20"
url: https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Fluctuaciones de los máximos y teoría de valores extremos

*La suma de muchos siniestros se parece a una normal. ¿A qué se parece el mayor de todos? Para una cartera de 50 siniestros al año, el más grande supera 30 000 dólares en 6 de cada 100 años si la cola es de Pareto y prácticamente nunca si es gamma, con la misma media. El capítulo demuestra que, centrado y escalado, un máximo con límite tiene un límite max-estable y explica por qué eso lo reduce a una familia de un parámetro, la de valores extremos generalizada (ese último paso se cita), y muestra qué distribuciones caen en cada caso.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html.

El material de Matemática está en proceso de curado: puede tener errores.

Hasta aquí el curso ha sumado: el total del año es $S=X_1+\dots+X_N$ ([cap. 7](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html)). Pero una aseguradora pequeña no suele caer por la suma de muchos siniestros corrientes, sino por **uno** muy grande. Este capítulo estudia el **máximo** (*maximum*), $M_n=\max(X_1,\dots,X_n)$, y la **teoría de valores extremos** (EVT, *extreme value theory*), que dice qué forma toma cuando $n$ es grande: la de la distribución de valores extremos generalizada, **GEV** (*generalized extreme value*), de un solo parámetro de forma.

**Observación 15.1** (El caso de Mutual Ejemplo). **Mutual Ejemplo** es una mutual ficticia y pequeña de seguros de automóvil, propiedad de sus socios, con 500 vehículos y unos 50 siniestros al año. **Belisario Montilla** es su actuario, el único. El daño propio de sus autos se modela como una gamma de forma 2 y escala 750 (media 1 500 dólares); para comparar colas se usan además una exponencial y una Pareto II de la misma media.

La pregunta de Belisario es: **¿de qué tamaño será el siniestro más grande del año?** La respuesta depende de la cola mucho más que de la media.

> **Imagínalo así.** Una represa no se diseña con la altura media del río, sino con la de su peor crecida. Y la peor crecida de un siglo no se deduce mirando más días corrientes: hace falta saber cómo se comporta **el mayor de cada año**. Quien estudia máximos descarta casi todos los datos a propósito.

## Probabilidades límite para máximos normalizados

Sean $X_1,X_2,\dots$ independientes con la misma función de distribución $F$. El máximo es menor o igual que $x$ exactamente cuando **todos** lo son, así que

$$
P(M_n\le x)=F(x)^n .\tag{15.1}
$$

La fórmula es exacta, pero poco útil como aproximación. Sea $x_F=\sup\{x:F(x)<1\}$ el **extremo derecho** (*right endpoint*) de la distribución, que puede ser infinito.

**Proposición 15.2** (sin normalizar, el máximo degenera). $M_n$ converge en probabilidad a $x_F$ (es decir, se va a $+\infty$ si $x_F=\infty$).

**Demostración · [Proposición 15.2](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-degenera).** Si $x<x_F$, entonces $F(x)<1$ y $P(M_n\le x)=F(x)^n\to0$. Si $x\ge x_F$, $F(x)^n=1$ para todo $n$. Por lo tanto toda la masa termina en $x_F$. $\blacksquare$

∎

*Diagrama: **El máximo se escapa.** La distribución del máximo de $n$ exponenciales de media 1 conserva la forma, pero se corre hacia $\ln n$.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#15-diagrama-2))

Lo mismo ocurre con las sumas: $S_n$ no tiene límite, pero $(S_n-n\mu)/(\sigma\sqrt n)$ sí, y es la normal ([Probabilidades avanzadas](https://aaramirez.github.io/mate-probabilidades-avanzadas/08-teorema-central-del-limite.html)). Aquí se hace igual: se resta un **centrado** $b_n$ y se divide por una **escala** $a_n>0$.

**Definición 15.3** (dominio máximo de atracción). $F$ está en el **dominio máximo de atracción** (*maximum domain of attraction*) de una distribución no degenerada $G$, y se escribe $F\in\mathrm{MDA}(G)$, si existen $a_n>0$ y $b_n$ tales que

$$
P\!\left(\frac{M_n-b_n}{a_n}\le x\right)=F(a_nx+b_n)^n\;\longrightarrow\;G(x)
$$

en todo punto de continuidad de $G$. «No degenerada» quiere decir que $G$ no concentra toda la masa en un punto.

La herramienta que hace casi todo el trabajo es esta.

**Lema 15.4** (contar excedencias). Sea $u_n$ una sucesión y $0\le\tau<\infty$. Entonces $F(u_n)^n\to e^{-\tau}$ **si y solo si** $n\,\bar F(u_n)\to\tau$, donde $\bar F=1-F$.

**Demostración · [Lema 15.4](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-tau).** Sea $p_n=\bar F(u_n)$, de modo que $F(u_n)^n=(1-p_n)^n$. Si $np_n\to\tau$, entonces $p_n\to0$ y, como $\ln(1-p)=-p\,(1+o(1))$ cuando $p\to0$, $n\ln(1-p_n)=-np_n(1+o(1))\to-\tau$. Al revés: si $(1-p_n)^n\to e^{-\tau}>0$ y $p_n$ no tendiera a 0, habría una subsucesión con $p_n\ge\varepsilon>0$ y allí $(1-p_n)^n\le(1-\varepsilon)^n\to0$, imposible. Luego $p_n\to0$, $n\ln(1-p_n)=-np_n(1+o(1))\to-\tau$ y por tanto $np_n\to\tau$. $\blacksquare$

∎

$n\bar F(u_n)$ es el número **esperado** de observaciones que superan $u_n$. El lema dice que el máximo queda bajo $u_n$ con la probabilidad con que una Poisson de media $\tau$ vale cero. De aquí salen tres límites, uno por cada tipo de cola; intenta encontrarlos a mano antes de ver la demostración.

> **Laboratorio interactivo: Normalizar el máximo: mueve las constantes de centrado y escala y mira cuándo la distribución del máximo deja de degenerarse**
>
> Elige la distribución y cómo crecen $b_m$ y $a_m$ con el tamaño del bloque $m$. Las cuatro curvas son exactas para $m$ de 10 a 100 000. Antes de leer el teorema que sigue, empieza sin normalizar y busca la pareja que las hace juntarse: la figura de arriba da una pista para la exponencial; la uniforme y la Pareto piden otra idea. Luego mueve el factor de escala y el desplazamiento: ¿cambia el tipo del límite?
>
> La curva es F(aₘx + bₘ) elevada a m, exacta. Hay límite si las curvas se acercan, al crecer m, a una sola que sube de 0 a 1 poco a poco; el veredicto lo comprueba además con bloques de 10⁸ y 10¹².
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#15-lab-1

**Teorema 15.5** (los límites de la exponencial, la Pareto y la uniforme). 1. Exponencial de escala $\eta$: $(M_n-\eta\ln n)/\eta\to$ **Gumbel**, $\Lambda(x)=\exp(-e^{-x})$, para todo $x$.
2. Pareto II (Lomax) de parámetros $\alpha,\eta$: $(M_n+\eta)/(\eta\,n^{1/\alpha})\to$ **Fréchet**, $\Phi_\alpha(x)=\exp(-x^{-\alpha})$ para $x>0$ y 0 para $x\le0$.
3. Uniforme en $(0,1)$: $n\,(M_n-1)\to$ **Weibull inversa**, $\Psi_1(x)=e^{x}$ para $x<0$ y 1 para $x\ge0$.

**Demostración · [Teorema 15.5](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-tres).** En cada caso basta calcular $n\bar F(a_nx+b_n)$ y aplicar [Lema 15.4](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-tau).

**Exponencial.** $a_n=\eta$, $b_n=\eta\ln n$. Para $n$ grande, $a_nx+b_n>0$ y $n\bar F=n\,e^{-(x+\ln n)}=e^{-x}$. El límite es $\exp(-e^{-x})$.

**Pareto.** $a_n=\eta\,n^{1/\alpha}$, $b_n=-\eta$, y $\bar F(y)=(\eta/(\eta+y))^\alpha$. Si $x>0$, $a_nx+b_n=\eta(n^{1/\alpha}x-1)>0$ para $n$ grande y

$$
n\,\bar F(a_nx+b_n)=n\left(\frac{\eta}{\eta\,n^{1/\alpha}x}\right)^{\alpha}=x^{-\alpha}.
$$

Si $x\le0$, $a_nx+b_n<0$, así que $F=0$ y el límite es 0, que coincide con $\Phi_\alpha(x)$.

**Uniforme.** $a_n=1/n$, $b_n=1$. Si $x<0$, $1+x/n\in(0,1)$ para $n$ grande y $n\bar F=n(-x/n)=-x$, luego el límite es $e^{x}$. Si $x\ge0$, $F(1+x/n)=1$. $\blacksquare$

∎

*Diagrama: **Centrar basta para la exponencial.** Las distribuciones de $M_n-\ln n$ caen casi encima de la de Gumbel.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#15-diagrama-3))

## El teorema de Fisher-Tippett-Gnedenko

Los tres límites anteriores no son casualidad: **no hay otros**. La idea del resultado está en Fisher y Tippett (1928), y Gnedenko dio en 1943 las condiciones rigurosas. Un resultado sobre la convergencia en distribución sostiene la demostración; se usa aquí sin probarlo (la convergencia débil se estudia en [Probabilidades avanzadas](https://aaramirez.github.io/mate-probabilidades-avanzadas/05-modos-de-convergencia.html)).

**Lema 15.6** (convergencia de tipos (se cita)). Si $Y_n$ converge en distribución a $G$ no degenerada tras normalizarse como $(Y_n-b_n)/a_n$, y también a $H$ no degenerada como $(Y_n-\beta_n)/\alpha_n$, entonces $H(x)=G(Ax+B)$ para ciertas constantes $A>0$ y $B$.

En palabras: cambiar de regla de medir no cambia la forma del límite, solo su posición y su escala.

**Definición 15.7** (distribución max-estable). $G$ es **max-estable** (*max-stable*) si para cada entero $k\ge1$ hay $A_k>0$ y $B_k$ con $G(x)^k=G(A_kx+B_k)$: el máximo de $k$ copias independientes tiene la misma forma que una sola.

**Teorema 15.8** (Fisher-Tippett-Gnedenko; la clasificación se cita). Si $F\in\mathrm{MDA}(G)$, entonces $G$ es max-estable y, salvo un cambio de posición y escala, es una de estas tres: la de Gumbel $\Lambda$, la de Fréchet $\Phi_\alpha$ o la de Weibull inversa $\Psi_\alpha(x)=\exp(-(-x)^\alpha)$ para $x<0$ (y 1 para $x\ge0$), con $\alpha>0$.

**Demostración · [Teorema 15.8](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-ftg).** **Primer paso (completo): $G$ es max-estable.** Fija $k$ y parte $nk$ datos en $k$ bloques de $n$. El máximo total es el máximo de $k$ máximos independientes, así que

$$
P\!\left(\frac{M_{nk}-b_n}{a_n}\le x\right)=\big[F(a_nx+b_n)^n\big]^k\to G(x)^k .
$$

Por otra parte, $M_{nk}$ es el máximo de una muestra de tamaño $nk$, y $(M_{nk}-b_{nk})/a_{nk}\to G$. La sucesión $M_{nk}$ tiene, pues, dos normalizaciones con límites no degenerados, $G^k$ y $G$. Por [Lema 15.6](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-tipos), $G(x)^k=G(A_kx+B_k)$.

**Segundo paso (se cita).** Las soluciones no degeneradas de esa ecuación funcional son exactamente las tres familias. La resolución se apoya en que $k\mapsto(A_k,B_k)$ respeta el producto de enteros ($G^{kj}=(G^k)^j$), y eso obliga a $A_k=k^{-\xi}$ para un número real $\xi$: el caso $\xi=0$ da Gumbel, $\xi>0$ Fréchet y $\xi<0$ Weibull inversa. La prueba completa está en el libro de Embrechts, Klüppelberg y Mikosch. $\blacksquare$

∎

*Diagrama: **El argumento de los bloques.** La misma variable, leída de dos formas, da $G^k$ y $G$ con otras constantes.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#15-diagrama-5))

*Diagrama: **Suma y máximo.** La analogía con el teorema central del límite: aquí el límite no es único, pero solo tiene un parámetro de forma.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#15-diagrama-4))

Nótese lo que el teorema **no** dice: no asegura que exista el límite. Dice que, si existe, está en la familia.

*Diagrama: **De los datos al límite.** Partir en bloques, quedarse con el máximo, normalizar y comparar.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#15-diagrama-1))

> **Laboratorio interactivo: Toma máximos de bloques de una distribución que elijas y mira su histograma normalizado acercarse a una GEV**
>
> Cinco distribuciones, el tamaño del bloque de 1 a 100 000 y hasta 5 000 bloques. El histograma es la simulación (semilla 2026), la línea discontinua es la densidad exacta para ese $m$ y la continua es el límite. Compara la exponencial con la normal: ¿cuál llega antes?
>
> El máximo de m datos se sortea de una vez con su cuantil: es exacto y no hay que generar los m datos. Se normaliza con las constantes del capítulo.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#15-lab-2

## Las tres familias, Gumbel, Fréchet y Weibull, y la distribución GEV

Las tres se escriben con una sola fórmula, propuesta por Jenkinson en 1955 para estudiar máximos meteorológicos.

**Definición 15.9** (distribución de valores extremos generalizada). La **GEV** (*generalized extreme value distribution*) de forma $\xi$, posición $\mu$ y escala $\sigma>0$ es

$$
G_{\xi,\mu,\sigma}(x)=\exp\!\left\{-\left[1+\xi\,\frac{x-\mu}{\sigma}\right]^{-1/\xi}\right\},\qquad 1+\xi\,\frac{x-\mu}{\sigma}>0,\tag{15.2}
$$

y para $\xi=0$ se toma el límite $G_{0,\mu,\sigma}(x)=\exp\{-e^{-(x-\mu)/\sigma}\}$.

El signo de $\xi$ decide la cola:

| forma | familia | soporte | cola derecha |
|---|---|---|---|
| $\xi>0$ | Fréchet | $x>\mu-\sigma/\xi$ | pesada, como $x^{-1/\xi}$ |
| $\xi=0$ | Gumbel | toda la recta | exponencial |
| $\xi<0$ | Weibull inversa | $x<\mu-\sigma/\xi$ | termina en un extremo |

**Observación 15.10** (Ojo con el signo en SciPy)

`scipy.stats.genextreme` usa el parámetro $c=-\xi$. Una cola pesada ($\xi>0$) aparece como $c<0$. La distribución de Weibull del [cap. 5](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html), de mínimos y en $x>0$, es la imagen especular de la Weibull inversa: no es la misma variable.

**Proposición 15.11** (las familias clásicas dentro de la GEV). Si $Y$ tiene distribución $\Phi_\alpha$, entonces $Y\sim G_{1/\alpha,\,1,\,1/\alpha}$. Si $Y$ tiene distribución $\Psi_\alpha$, entonces $Y\sim G_{-1/\alpha,\,-1,\,1/\alpha}$.

**Demostración · [Proposición 15.11](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-conversion).** En el primer caso $\xi=1/\alpha=\sigma$ y $\mu=1$, así que $1+\xi(x-\mu)/\sigma=x$ y [(15.2)](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#eq:tr15-gev) da $\exp(-x^{-\alpha})$ para $x>0$. En el segundo, $\xi=-1/\alpha$, $\sigma=1/\alpha$, $\mu=-1$: $1+\xi(x-\mu)/\sigma=1-(x+1)=-x$ y $-1/\xi=\alpha$, lo que da $\exp(-(-x)^\alpha)$ para $x<0$. $\blacksquare$

∎

*Diagrama: **Un parámetro, tres formas.** Densidades GEV con $\mu=0$, $\sigma=1$ y $\xi=-0{,}5$, $0$ y $0{,}5$.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#15-diagrama-6))

La max-estabilidad de la GEV se puede comprobar a mano, y además dice **cómo** cambian los parámetros.

**Teorema 15.12** (la GEV es max-estable). Para todo $k\ge1$, $G_{\xi,\mu,\sigma}(x)^k=G_{\xi,\mu_k,\sigma_k}(x)$, con $\sigma_k=\sigma k^{\xi}$ y $\mu_k=\mu+\sigma\,(k^\xi-1)/\xi$ si $\xi\ne0$; y $\sigma_k=\sigma$, $\mu_k=\mu+\sigma\ln k$ si $\xi=0$.

**Demostración · [Teorema 15.12](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-estable).** Sea $z=(x-\mu)/\sigma$. Si $\xi\ne0$,

$$
G(x)^k=\exp\{-k\,(1+\xi z)^{-1/\xi}\}=\exp\{-[k^{-\xi}(1+\xi z)]^{-1/\xi}\}.
$$

Se quiere $k^{-\xi}(1+\xi z)=1+\xi\,(x-\mu_k)/\sigma_k$. Con $\sigma_k=\sigma k^\xi$ y $\mu_k=\mu+\sigma(k^\xi-1)/\xi$,

$$
1+\xi\,\frac{x-\mu_k}{\sigma k^\xi}=\frac{\sigma k^\xi+\xi(x-\mu)-\sigma(k^\xi-1)}{\sigma k^\xi}=k^{-\xi}\,(1+\xi z).
$$

El soporte se transforma igual. Si $\xi=0$, $G(x)^k=\exp\{-ke^{-z}\}=\exp\{-e^{-(z-\ln k)}\}$, que es Gumbel con posición $\mu+\sigma\ln k$. $\blacksquare$

∎

Si el máximo **mensual** es GEV, el máximo **anual** lo es con la misma forma: con $\xi=0{,}4$ y $k=12$, la escala se multiplica por $12^{0{,}4}=2{,}70$. La forma no cambia al agregar en el tiempo; la posición y la escala sí.

La media de la GEV existe si $\xi<1$ y la varianza si $\xi<1/2$: la regla de la Pareto del cap. 5 con $\alpha=1/\xi$.

> **Laboratorio interactivo: Un solo parámetro: mueve ξ en la GEV y mira pasar de Weibull a Gumbel y a Fréchet**
>
> La densidad y la cola en escala logarítmica, junto a la de Gumbel. Mueve $\xi$ de −1 a 1 y observa el extremo del soporte, los momentos que existen y el valor superado una vez cada 100 y cada 1 000 períodos.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#15-lab-3

Dicho en la moneda de la mutual: ¿qué distribución tiene **el mayor siniestro del año**? Con un número de siniestros Poisson hay respuesta exacta.

**Proposición 15.13** (el máximo de un número Poisson de siniestros). Si $N$ es Poisson de media $\lambda$ e independiente de los montos, entonces $P(\max_{i\le N}X_i\le y)=e^{-\lambda\bar F(y)}$ para $y\ge0$ (con el máximo de ningún siniestro igual a 0).

**Demostración · [Proposición 15.13](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-poisson).** Condicionando en $N$, $P(\max\le y)=E[F(y)^N]=\sum_{n\ge0}e^{-\lambda}\dfrac{(\lambda F(y))^n}{n!}=e^{-\lambda(1-F(y))}$. $\blacksquare$

∎

**Ejemplo 15.14** (el mayor siniestro del año con tres colas). Con $\lambda=50$ y severidades de media 1 500:

| severidad | mediana del máximo | cuantil 99 % | P(máx > 10 000) | P(máx > 30 000) |
|---|---|---|---|---|
| gamma (2; 750) | 4 696 | 8 248 | 0,0012 | $9\cdot10^{-15}$ |
| exponencial | 6 418 | 12 768 | 0,062 | $1\cdot10^{-7}$ |
| Pareto II (2,5; 2 250) | 10 208 | 65 498 | 0,515 | 0,062 |

Con la Pareto, además, la fórmula es **exactamente** una GEV desplazada: $\exp(-50\,(2\,250/(2\,250+y))^{2{,}5})$ es $G_{\xi,\mu,\sigma}$ con $\xi=0{,}4$, $\mu=2\,250\,(50^{0{,}4}-1)\approx8\,509$ y $\sigma=0{,}4\cdot2\,250\cdot50^{0{,}4}\approx4\,304$.

*Diagrama: **El siniestro mayor del año de la mutual.** Misma media, tres colas: la probabilidad de pasar de 10 000 va de 0,1 % a más de 50 %.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#15-diagrama-10))

### Práctica (en la terminal): Simula en NumPy máximos de bloques de normales, exponenciales y Pareto y ajusta una GEV con `scipy.stats.genextreme`

En la carpeta `riesgo` del [cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html), con el entorno activado. Este guion no necesita `tr.py`. Tarda menos de un minuto.

1. Activa el entorno.

```
# Windows
cd $HOME\riesgo
.venv\Scripts\activate

# macOS y Linux
cd ~/riesgo
source .venv/bin/activate
```

2. Guarda esto como `maximos.py`.

```
# Cap. 15: máximos de bloques y ajuste de una GEV
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

rng = np.random.default_rng(2026)
BLOQUES = 5000
casos = {
    "normal estándar": lambda forma: rng.standard_normal(forma),
    "exponencial media 1 500": lambda forma: rng.exponential(1500, forma),
    "Pareto II (2,5; 2 250)": lambda forma: 2250 * rng.pareto(2.5, forma),  # pareto() de NumPy es Lomax
}

fig, ejes = plt.subplots(1, 3, figsize=(12, 3.5))
for eje, (nombre, sortear) in zip(ejes, casos.items()):
    for m in (30, 365, 3000):
        maximos = sortear((BLOQUES, m)).max(axis=1)
        c, mu, sigma = stats.genextreme.fit(maximos, 0.0, loc=np.median(maximos), scale=maximos.std())
        print(f"{nombre:24s} m = {m:4d}:  c = {c:+.3f}  ->  xi = -c = {-c:+.3f}   mu = {mu:9.2f}  sigma = {sigma:8.2f}")
    # histograma y densidad ajustada para el bloque más grande
    tope = np.quantile(maximos, 0.99)
    z = np.linspace(maximos.min(), tope, 300)
    eje.hist(maximos, bins=60, range=(maximos.min(), tope), density=True, alpha=0.5)
    eje.plot(z, stats.genextreme.pdf(z, c, mu, sigma))
    eje.set_title(nombre)

plt.tight_layout()
plt.savefig("maximos.png", dpi=110)
plt.show()
```

3. Córrelo.

```
# Windows
python maximos.py

# macOS y Linux
python3 maximos.py
```

**Qué observar:** el signo del parámetro de forma. En la Pareto, $\xi$ sale 0,397, 0,391 y 0,434, cerca del teórico 0,4 ($c$ negativo en SciPy). En la exponencial, entre −0,004 y 0,012, el cero de Gumbel. En la normal es **negativo** (−0,134, −0,073, −0,067) aunque el límite es Gumbel: con bloques finitos el máximo de normales se parece más a una Weibull inversa, y la convergencia es tan lenta que ni con 3 000 datos por bloque se llega a cero.

## Dominios máximos de atracción y su caracterización

¿Qué $F$ caen en cada familia? La respuesta mira solo la **cola** cerca de $x_F$.

**Definición 15.15** (variación regular). Una cola es de **variación regular** (*regularly varying*) de índice $-\alpha$ si, para todo $x>0$, $\bar F(tx)/\bar F(t)\to x^{-\alpha}$ cuando $t\to\infty$.

Una potencia multiplicada por algo que varía lentamente (una constante, un logaritmo) cumple la definición: Pareto, Burr, t de Student.

**Teorema 15.16** (dominio de Fréchet). Sea $F$ continua con $x_F=\infty$. Si $\bar F$ es de variación regular de índice $-\alpha$, entonces $F\in\mathrm{MDA}(\Phi_\alpha)$ con $b_n=0$ y $a_n=F^{-1}(1-1/n)$. (Gnedenko demostró además el recíproco.)

**Demostración · [Teorema 15.16](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-mda-frechet).** Por continuidad, $\bar F(a_n)=1/n$, y $a_n\to\infty$ porque $x_F=\infty$. Para $x>0$,

$$
n\,\bar F(a_nx)=n\,\bar F(a_n)\cdot\frac{\bar F(a_nx)}{\bar F(a_n)}\;\longrightarrow\;1\cdot x^{-\alpha},
$$

y [Lema 15.4](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-tau) da $F(a_nx)^n\to e^{-x^{-\alpha}}$. Para $x\le0$, $F(a_nx)\le F(0)<1$, así que $F(a_nx)^n\to0=\Phi_\alpha(x)$. $\blacksquare$

∎

**Teorema 15.17** (dominio de Weibull inversa). Sea $F$ continua con $x_F<\infty$. Si $t\mapsto\bar F(x_F-1/t)$ es de variación regular de índice $-\alpha$, entonces $F\in\mathrm{MDA}(\Psi_\alpha)$ con $b_n=x_F$ y $a_n=x_F-F^{-1}(1-1/n)$.

**Demostración · [Teorema 15.17](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-mda-weibull).** Sea $\kappa(t)=\bar F(x_F-1/t)$. Se tiene $\kappa(1/a_n)=\bar F(x_F-a_n)=1/n$ y $a_n\to0$. Para $x<0$, $x_F+a_nx=x_F-1/t_n$ con $t_n=1/(a_n(-x))$, es decir $t_n=(1/a_n)\cdot(-x)^{-1}$. Entonces

$$
n\,\bar F(x_F+a_nx)=\frac{\kappa\big((1/a_n)(-x)^{-1}\big)}{\kappa(1/a_n)}\;\longrightarrow\;\big((-x)^{-1}\big)^{-\alpha}=(-x)^{\alpha}.
$$

Por [Lema 15.4](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-tau) el límite es $\exp(-(-x)^\alpha)$. Para $x\ge0$, $F(x_F+a_nx)=1$. $\blacksquare$

∎

Para Gumbel la caracterización completa es más delicada. Basta, en casi todos los casos útiles, una condición de von Mises sobre la **tasa de fallo** (*hazard rate*) $h=f/\bar F$, con $f$ la densidad, o mejor sobre su inverso $a(t)=\bar F(t)/f(t)$.

**Teorema 15.18** (condición de von Mises para Gumbel). Sea $F$ con densidad positiva y $x_F=\infty$, y $a(t)=\bar F(t)/f(t)$ derivable. Si $a'(t)\to0$, entonces $F\in\mathrm{MDA}(\Lambda)$ con $b_n=F^{-1}(1-1/n)$ y $a_n=a(b_n)$.

**Demostración · [Teorema 15.18](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-vonmises).** Como $-\dfrac{d}{dt}\ln\bar F(t)=1/a(t)$,

$$
\frac{\bar F(b_n+a_nx)}{\bar F(b_n)}=\exp\!\left(-\int_{b_n}^{b_n+a_nx}\frac{dt}{a(t)}\right)=\exp\!\left(-\int_0^x\frac{a(b_n)}{a(b_n+s\,a(b_n))}\,ds\right),
$$

con $t=b_n+s\,a_n$. Falta ver que el cociente tiende a 1 uniformemente en $|s|\le K$. Como $a'\to0$, se tiene $a(t)/t\to0$, así que $b_n+s\,a(b_n)=b_n(1+o(1))\to\infty$. Por el teorema del valor medio, $|a(b_n+s\,a_n)-a(b_n)|\le|s|\,a_n\cdot\sup|a'|$, con el supremo en el intervalo entre ambos puntos, que se va a infinito; el supremo tiende a 0. Luego $a(b_n+sa_n)/a(b_n)\to1$, la integral tiende a $x$ y $n\bar F(b_n+a_nx)=\bar F(b_n+a_nx)/\bar F(b_n)\to e^{-x}$. Se aplica [Lema 15.4](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-tau). $\blacksquare$

∎

**Observación 15.19** (Un solo diagnóstico). La misma función $a=1/h$ sirve para las tres familias: en las distribuciones «regulares» de este capítulo, $a'(t)\to\xi$ cuando $t\to x_F$ (es la condición general de von Mises). Para la Lomax, $a(t)=(\eta+t)/\alpha$ y $a'=1/\alpha$; para la uniforme, $a(t)=1-t$ y $a'=-1$; para la exponencial, $a'=0$.

*Diagrama: **Decidir el dominio.** Cuatro preguntas en orden.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#15-diagrama-9))

## Qué distribuciones caen en cada dominio

Antes de ver las respuestas, pon a prueba los criterios de la sección anterior.

> **Laboratorio interactivo: Juego de dominios: elige una distribución, predice su dominio de atracción y compruébalo con su cola**
>
> Once distribuciones. Mira la cola, **apuesta** su dominio y comprueba: la prueba de $(1/h)'$ (o, en las discretas, el cociente de colas consecutivas) aparece solo entonces. ¿Cuáles te engañan? El teorema y el mapa que siguen ordenan las respuestas.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#15-lab-4

**Teorema 15.20** (las severidades usuales). La Lomax con parámetro $\alpha$ está en $\mathrm{MDA}(\Phi_\alpha)$. La gamma de forma 2, la normal y la lognormal están en $\mathrm{MDA}(\Lambda)$.

**Demostración · [Teorema 15.20](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-ejemplos).** **Lomax.** $\bar F(tx)/\bar F(t)=\big((\eta+t)/(\eta+tx)\big)^\alpha\to x^{-\alpha}$; se usa [Teorema 15.16](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-mda-frechet).

**Gamma de forma 2, escala $\eta$.** $\bar F=(1+t/\eta)e^{-t/\eta}$ y $f=t\,e^{-t/\eta}/\eta^2$, luego $a(t)=\eta+\eta^2/t$ y $a'(t)=-\eta^2/t^2\to0$.

**Normal estándar.** $a(t)=\bar\Phi(t)/\varphi(t)$. Como $\varphi'=-t\varphi$, $a'(t)=-1+t\,a(t)$. Ahora $\bar\Phi(t)\le\int_t^\infty(s/t)\varphi(s)\,ds=\varphi(t)/t$. Por abajo, $-\dfrac{d}{ds}\dfrac{s\varphi(s)}{1+s^2}=\varphi(s)\,\dfrac{s^4+2s^2-1}{(1+s^2)^2}\le\varphi(s)$, y al integrar de $t$ a $\infty$ da $\bar\Phi(t)\ge t\varphi(t)/(1+t^2)$. Así $t^2/(1+t^2)\le t\,a(t)\le1$, de donde $a'\to0$.

**Lognormal** de parámetros $\mu_\ell,\sigma_\ell$. Con $z=(\ln t-\mu_\ell)/\sigma_\ell$ y $M(z)=\bar\Phi(z)/\varphi(z)$, se tiene $a(t)=\sigma_\ell\,t\,M(z)$ y $a'(t)=\sigma_\ell M(z)+M'(z)$. Las cotas anteriores dan $M(z)\to0$ y $M'(z)=zM(z)-1\to0$. $\blacksquare$

∎

La lognormal es de **cola pesada** (no tiene generatriz) y aun así cae en Gumbel. El índice $\xi$ mide cuántos momentos existen, no si la cola es pesada en el sentido del cap. 5: Gumbel agrupa desde la normal hasta la lognormal. La Weibull de forma $\tau$ del cap. 5 también está en Gumbel: $a(t)$ es proporcional a $t^{1-\tau}$ y su derivada a $t^{-\tau}\to0$.

Las discretas pueden no tener límite.

**Proposición 15.21** (la geométrica no está en ningún dominio). Si $\bar F(y)=q^{\lfloor y\rfloor+1}$ para $y\ge0$, con $0<q<1$, no hay $a_n,b_n$ que den un límite no degenerado.

**Demostración · [Proposición 15.21](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-geo).** Si lo hubiera, sería una GEV ([Teorema 15.8](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-ftg)), continua y estrictamente creciente en su soporte, y por [Lema 15.4](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-tau) $n\bar F(a_nx+b_n)\to-\ln G(x)$ en el interior del soporte. Elige $x_1<x_2$ allí con $r=\ln G(x_1)/\ln G(x_2)$ estrictamente entre 1 y $1/q$, lo que es posible por continuidad. Entonces $\bar F(a_nx_1+b_n)/\bar F(a_nx_2+b_n)\to r$. Pero ese cociente es siempre una potencia entera de $1/q$, y esas potencias no tienen puntos de acumulación dentro de $(1,1/q)$. Contradicción. $\blacksquare$

∎

La Poisson falla por lo mismo, y peor: $\bar F(k)/\bar F(k-1)\to0$. El máximo de una muestra Poisson grande oscila, casi siempre, entre dos enteros consecutivos.

*Diagrama: **El mapa de los tres dominios.** Ejemplos de cada uno, y los que no tienen límite.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#15-diagrama-7))

*Diagrama: **Cuánto tarda en llegar.** Distancia máxima al límite según el tamaño del bloque: la exponencial llega enseguida y la normal muy despacio.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#15-diagrama-8))

> **En la práctica.** La GEV es el modelo con que se estudian los máximos anuales de viento, lluvia o caudal, y los reaseguradores la usan para el mayor evento del año. En software: `evd`, `extRemes` e `ismev` en R y `scipy.stats.genextreme` en Python. La limitación es la misma en todos: las constantes $a_n$ y $b_n$ no se conocen, y por eso en la práctica se **estima** directamente la posición, la escala y la forma del máximo de cada bloque, como hace el [capítulo 16](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html). El [capítulo 17](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html) usa máximos para la curva de excedencia de ocurrencia.

## Ejercicios

**Ejercicio 15.1** ★☆☆. La severidad exponencial de media 1 500, con 50 siniestros exactos en un año. Halla la probabilidad de que el mayor no pase de 10 000, de forma exacta y con la aproximación de Gumbel.

**Pista.** $F(y)^{50}$; el límite usa $a_n=\eta$ y $b_n=\eta\ln n$.

**Solución.** $\bar F(10\,000)=e^{-20/3}=0{,}001273$, así que $F^{50}=(1-0{,}001273)^{50}=0{,}9383$. Gumbel: $x=10\,000/1\,500-\ln50=6{,}6667-3{,}9120=2{,}7546$ y $\exp(-e^{-x})=\exp(-0{,}06364)=0{,}9383$.

**Ejercicio 15.2** ★☆☆. El máximo mensual de una severidad es GEV con $\xi=0{,}4$, $\mu=2\,000$ y $\sigma=900$. ¿Cuáles son los parámetros del máximo anual?

**Pista.** Usa [Teorema 15.12](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-estable) con $k=12$.

**Solución.** $12^{0{,}4}=2{,}702$. $\sigma_{12}=900\cdot2{,}702=2\,432$ y $\mu_{12}=2\,000+900\cdot1{,}702/0{,}4=5\,829$. La forma sigue en 0,4.

**Ejercicio 15.3** ★★☆. Demuestra que si $X$ tiene distribución de Gumbel estándar, el máximo de $k$ copias menos $\ln k$ tiene la misma distribución que $X$.

**Pista.** Calcula $\Lambda(x+\ln k)^k$.

**Solución.** $\Lambda(x+\ln k)^k=\exp(-k\,e^{-x-\ln k})=\exp(-e^{-x})=\Lambda(x)$.

**Ejercicio 15.4** ★★☆. Demuestra que la Cauchy, con $\bar F(x)\approx1/(\pi x)$ para $x$ grande, está en el dominio de Fréchet y halla $a_n$.

**Pista.** ¿Cuál es el índice de variación regular? ¿Cuál es $F^{-1}(1-1/n)$?

**Solución.** $x\bar F(x)\to1/\pi$, así que $\bar F(tx)/\bar F(t)\to x^{-1}$: índice $-1$. $\bar F(a)=1/n$ da $a_n=1/\tan(\pi/n)\approx n/\pi$. Luego $M_n\pi/n\to\Phi_1$.

**Ejercicio 15.5** ★★☆. La fracción de daño de un siniestro es una beta de parámetros 2 y 3, con densidad $12x(1-x)^2$ en $(0,1)$. Halla su dominio de atracción y la forma $\xi$.

**Pista.** $\bar F(x)=(1-x)^3(1+3x)$.

**Solución.** $x_F=1$ y $\bar F(1-1/t)=t^{-3}(4-3/t)$, de variación regular con índice $-3$. Por [Teorema 15.17](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-mda-weibull) está en el dominio de $\Psi_3$, con $\xi=-1/3$.

**Ejercicio 15.6** ★★☆. ¿Qué dominio tiene $\min(X_1,\dots,X_n)$? Muestra cómo reducir los mínimos a máximos.

**Pista.** $\min X_i=-\max(-X_i)$.

**Solución.** Si $(\max(-X_i)-b_n)/a_n\to G$, entonces $(\min X_i+b_n)/a_n\to Y'$ con $P(Y'\le y)=1-G(-y)$. Los límites de los mínimos son los reflejados de la GEV. Para la Lomax (soporte $x>0$), $-X$ tiene extremo 0 y cola lineal, así que el mínimo, escalado por $n$, tiende a una exponencial.

**Ejercicio 15.7** ★★★. Demuestra que si $F\in\mathrm{MDA}(\Lambda)$ con constantes $a_n,b_n$ y $X$ se multiplica por $c>0$ y se desplaza $d$, el resultado también está en $\mathrm{MDA}(\Lambda)$. ¿Con qué constantes?

**Pista.** Escribe el máximo de $cX_i+d$.

**Solución.** $\max(cX_i+d)=cM_n+d$. Entonces $(cM_n+d-(cb_n+d))/(ca_n)=(M_n-b_n)/a_n\to\Lambda$: basta $a_n'=ca_n$ y $b_n'=cb_n+d$.

**Ejercicio 15.8** ★★★. Halla $a_n,b_n$ de la Pareto del hilo para $\lambda=50$ y comprueba la GEV del [Ejemplo 15.14](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-anual) a partir de [Proposición 15.11](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-conversion).

**Pista.** El máximo de Poisson es $\exp(-\lambda(\eta/(\eta+y))^\alpha)$.

**Solución.** $\exp(-50(2\,250/(2\,250+y))^{2{,}5})=\Phi_{2{,}5}\big((y+2\,250)/(2\,250\cdot50^{0{,}4})\big)$: $a=2\,250\cdot50^{0{,}4}=10\,759$ y $b=-2\,250$. Como $\Phi_\alpha=G_{1/\alpha,1,1/\alpha}$, la posición es $b+a=8\,509$ y la escala $a/\alpha=4\,304$.

## Con la IA

### Prompt para la IA: Revisa mi dominio de atracción

```
Te doy una distribución (fórmula de la cola o de la densidad). Pídeme primero que diga qué dominio creo que tiene y por qué. Después comprueba mi argumento paso a paso: el extremo derecho, la variación regular o la derivada del inverso de la tasa de fallo, y las constantes de normalización. Si me equivoco, dime en qué paso, sin darme la solución completa de una vez.
```

## La idea clave

El máximo de muchas observaciones, sin más, se va al extremo de la distribución. Centrado y escalado, si tiene un límite, ese límite es max-estable y por tanto es una GEV: Fréchet cuando la cola es una potencia, Gumbel cuando decae más deprisa (de la exponencial a la lognormal) y Weibull inversa cuando hay un tope. La forma $\xi$ es lo único que se hereda de la distribución original; la posición y la escala dependen del tamaño del bloque. Las constantes salen de contar cuántas observaciones se esperan por encima del umbral. Y la convergencia puede ser muy lenta, como en la normal.

*Como la normal para las sumas, la GEV es el único límite posible para los máximos.*

## Pruébate

### Pruébate

- **¿Qué distribución tiene el máximo de $n$ variables independientes con función $F$?**
  Respuesta: $F(x)^n$.
- **¿Qué signo de $\xi$ da una cola pesada de potencia?**
  Respuesta: Positivo (Fréchet).
- **¿Qué parámetro usa SciPy en lugar de $\xi$?**
  Respuesta: $c=-\xi$ en `genextreme`.
- **¿En qué dominio está la lognormal?**
  Respuesta: En el de Gumbel, aunque su cola sea pesada.
- **¿Qué le pasa a la forma al pasar de máximos mensuales a anuales?**
  Respuesta: No cambia; cambian la posición y la escala.
- **¿Tiene límite el máximo de una muestra geométrica?**
  Respuesta: No: los saltos de la cola no se hacen pequeños.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es una función de variación lenta y qué dice el teorema de representación de Karamata?
   Pista: busca «slowly varying function».
2. ¿Cómo cambian los resultados si las observaciones son dependientes, por ejemplo una serie de tiempo?
   Pista: busca «extremal index».
3. ¿Qué es la teoría de valores extremos multivariante y para qué sirve una cópula de valores extremos?
   Pista: busca «extreme value copula».
4. ¿Qué son las distribuciones de los récords de una sucesión?
   Pista: busca «record value theory».

## Para saber más

### Para saber más

- [Teorema de Fisher-Tippett-Gnedenko (Wikipedia)](https://en.wikipedia.org/wiki/Fisher%E2%80%93Tippett%E2%80%93Gnedenko_theorem) · el enunciado y las referencias originales, en inglés
- [Distribución de valores extremos generalizada (Wikipedia)](https://en.wikipedia.org/wiki/Generalized_extreme_value_distribution) · parametrizaciones y momentos, en inglés
- [Teoría de valores extremos (Wikipedia)](https://en.wikipedia.org/wiki/Extreme_value_theory) · panorama y aplicaciones, en inglés
- [SciPy: genextreme](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.genextreme.html) · la parametrización con c=-\xi
- [evd: paquete de R](https://cran.r-project.org/web/packages/evd/index.html) · distribuciones y ajuste de valores extremos
