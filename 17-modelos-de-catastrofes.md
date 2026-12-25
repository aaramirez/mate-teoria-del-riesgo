---
titulo: "Modelos de catástrofes: curvas de excedencia, PML y bonos catastróficos"
curso: "Teoría del riesgo"
posicion: "Capítulo 17 de 20"
url: https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Modelos de catástrofes: curvas de excedencia, PML y bonos catastróficos

*Una tormenta no daña una vivienda: daña muchas a la vez. En la cartera de hogar en la costa de Mutual Ejemplo, 300 viviendas, la pérdida media es de 28 571 dólares al año, pero una vez cada 100 años un solo evento cuesta al menos 297 169 y el total del año supera los 330 000. El capítulo arma el catálogo de eventos, deduce las curvas de excedencia por ocurrencia y agregada, define el período de retorno y la pérdida máxima probable (PML, *probable maximum loss*), pone precio a una capa de reaseguro por evento y explica qué compra quien emite un bono catastrófico, y qué parte del riesgo le queda.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html.

El material de Matemática está en proceso de curado: puede tener errores.

Los modelos de los capítulos anteriores suponen que cada siniestro llega por su cuenta. La [teoría colectiva](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html) suma montos independientes, y la [ruina](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html) los deja llegar de uno en uno. Una catástrofe rompe ese supuesto: un mismo suceso causa cientos de siniestros en el mismo día. La salida es cambiar la unidad de cuenta: en lugar de la póliza, **el evento**.

**Observación 17.1** (El caso de Mutual Ejemplo). **Mutual Ejemplo** es una mutual ficticia y pequeña; **Belisario Montilla** es su actuario. Además de automóvil, asegura **300 viviendas en la costa** de 60 000 dólares cada una, 18 millones expuestos. Belisario modela los **eventos** (una tormenta con su marejada) como un proceso de Poisson de tasa $\lambda=0{,}5$ al año, y la pérdida de la cartera en cada evento, $X$, como una **Pareto generalizada** (GPD, *generalized Pareto distribution*) con forma $\xi=0{,}3$ y escala $\beta=40\,000$.

> **Imagínalo así.** Una cosecha y una granizada. Si cada agricultor perdiera un saco por su lado, el granero casi no lo notaría: unos pierden hoy, otros mañana, y el total del año es parecido siempre. Una granizada hace que todos pierdan la misma tarde. El promedio anual puede ser igual en los dos mundos; lo que cambia es la tarde en que hay que pagar todo junto.

## Por qué una catástrofe rompe la independencia: muchos siniestros por un solo evento

El motor de la diversificación es que la desviación de una suma de riesgos independientes crece como $\sqrt n$ mientras la media crece como $n$. Si los riesgos comparten una causa, ese motor se apaga.

**Proposición 17.2** (la varianza de una suma de riesgos correlacionados). Sean $X_1,\dots,X_n$ con la misma varianza $\sigma^2$ y correlación $\rho$ entre cada par. Entonces

$$
\operatorname{Var}\Bigl(\sum_{i=1}^n X_i\Bigr)=n\sigma^2\bigl[1+(n-1)\rho\bigr].\tag{17.1}
$$

**Demostración · [Proposición 17.2](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#tr17-correlacion).** La varianza de una suma es la suma de todas las covarianzas. Hay $n$ términos $\operatorname{Var}(X_i)=\sigma^2$ y $n(n-1)$ pares ordenados $i\ne j$ con $\operatorname{Cov}(X_i,X_j)=\rho\sigma^2$. Sumando, $n\sigma^2+n(n-1)\rho\sigma^2$. $\blacksquare$

∎

Con $\rho=0$ queda $n\sigma^2$. Con $\rho=0{,}1$ y $n=300$ la varianza se multiplica por $30{,}9$; la desviación, por $5{,}6$. Una correlación que parece pequeña no lo es cuando hay muchas pólizas. Y el segundo término, $n^2\rho\sigma^2$, no desaparece al agregar más viviendas: por casa, el riesgo tiene un piso $\rho\sigma^2$.

**Ejemplo 17.3** (las mismas 300 viviendas, con y sin evento). El caso da una pérdida esperada de $\lambda E[X]=0{,}5\cdot 57\,142{,}86=28\,571{,}43$ al año. Si cada vivienda tuviera por separado un siniestro total con probabilidad $q=28\,571/18\,000\,000=0{,}00159$, la media sería la misma y la desviación $\sqrt{300\,q(1-q)}\cdot60\,000=41\,371$. Con los eventos, la desviación es 75 593. Y la probabilidad de pagar más de 300 000 en un año pasa de $1{,}0\cdot10^{-5}$ a $0{,}0124$: más de mil veces.

*Diagrama: **La misma media, otro riesgo.** A la izquierda, daños independientes dispersos; a la derecha, un evento que golpea a un vecindario entero. La media anual es igual; la desviación casi se duplica.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#17-diagrama-1))

En una aseguradora de automóvil la dependencia más común es un factor compartido (un invierno lluvioso), que el [capítulo 7](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html) trata con una frecuencia mezclada. En una catástrofe la dependencia es extrema: el factor compartido decide casi todo.

## El catálogo de eventos: frecuencia de Poisson y severidad por evento a partir de peligro, vulnerabilidad y exposición

Un **modelo de catástrofes** (*catastrophe model*) no estima la pérdida de la cartera a partir de sus propios siniestros pasados, porque las catástrofes son pocas y la cartera cambia. Construye un **catálogo de eventos** (*event set*): una lista de eventos posibles, cada uno con su tasa anual, y para cada uno calcula la pérdida de la cartera actual. Se arma en cuatro piezas:

1. **Peligro** (*hazard*): qué eventos pueden ocurrir, con qué tasa y con qué intensidad en cada lugar (viento, altura del agua, aceleración del suelo).
2. **Exposición** (*exposure*): qué está asegurado y dónde: direcciones, valores, tipo de construcción.
3. **Vulnerabilidad** (*vulnerability*): qué porcentaje del valor se daña según la intensidad y la construcción.
4. **Módulo financiero**: deducibles, límites y capas de reaseguro sobre los daños.

*Diagrama: **Del catálogo de eventos a la curva de excedencia.** Peligro, exposición y vulnerabilidad dan el daño; el módulo financiero, la pérdida asegurada; la tabla de eventos, las curvas.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#17-diagrama-2))

Por ejemplo, un evento que dañe 40 de las 300 viviendas con un daño medio del 10 % del valor cuesta $40\cdot0{,}10\cdot60\,000=240\,000$ dólares. El catálogo repite ese cálculo para cada evento posible.

La frecuencia se modela como [Poisson](https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html): en un año ocurren $N\sim$ Poisson($\lambda$) eventos, con $\lambda=\sum_k\lambda_k$ la suma de las tasas del catálogo, y la pérdida de cada evento es un sorteo de $F$, donde $\bar F(x)=\sum_{\ell_k>x}\lambda_k/\lambda$. Así el total del año, $S=X_1+\dots+X_N$, es una [Poisson compuesta](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html).

**Observación 17.4** (Una severidad ajustada en lugar de un catálogo). Aquí no se simulan vientos ni casas: el catálogo se resume en su resultado, la distribución de la pérdida por evento, y se toma la Pareto generalizada del caso, $\bar F(x)=(1+\xi x/\beta)^{-1/\xi}$. Es la forma que el [capítulo 16](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html) justifica para los excesos grandes. Los modelos comerciales se estudian en [Ciencia de datos actuariales](https://aaramirez.github.io/actuaria/temario.html). Ojo: la GPD no tiene techo, y la cartera sí (18 millones). La probabilidad de que un evento supere los 18 millones es $7{,}7\cdot10^{-8}$, así que el error no importa aquí, pero en una cartera de cola más pesada habría que truncar.

## La tabla de pérdidas por evento y las curvas de excedencia de ocurrencia (OEP) y agregada (AEP)

La salida de un modelo es una **tabla de pérdidas por evento** (ELT, *event loss table*): para cada evento, su tasa $\lambda_k$ y su pérdida $\ell_k$. Al resumir la GPD del caso en ocho tramos queda así (la tasa es $\lambda$ por la probabilidad del tramo y la pérdida, la media dentro de él):

| tramo de pérdida (miles) | tasa al año | pérdida media | evento, una vez cada… |
|---|---|---|---|
| 0 a 10 | 0,1071 | 4 739 | 9 años |
| 10 a 25 | 0,1109 | 16 962 | 9 años |
| 25 a 50 | 0,1090 | 36 182 | 9 años |
| 50 a 100 | 0,0956 | 70 696 | 10 años |
| 100 a 150 | 0,0369 | 121 521 | 27 años |
| 150 a 250 | 0,0257 | 189 281 | 39 años |
| 250 a 400 | 0,0099 | 307 495 | 101 años |
| más de 400 | 0,0049 | 628 571 | 203 años |

Los últimos tramos son raros y concentran buena parte del dinero. De aquí salen dos curvas.

**Definición 17.5** (curvas de excedencia). Sea $N$ el número de eventos del año, $X_i$ la pérdida del evento $i$, $M=\max(X_1,\dots,X_N)$ (con $M=0$ si $N=0$) y $S=X_1+\dots+X_N$.

- La curva **OEP** (*occurrence exceedance probability*, probabilidad de excedencia por ocurrencia) es $\mathrm{OEP}(x)=P(M>x)$: que **algún** evento del año cueste más de $x$.
- La curva **AEP** (*aggregate exceedance probability*, probabilidad de excedencia agregada) es $\mathrm{AEP}(x)=P(S>x)$: que el **total** del año supere $x$.

**Teorema 17.6** (la OEP con llegadas de Poisson). Si $N\sim$ Poisson($\lambda$) y las pérdidas $X_i$ son independientes, de distribución $F$, e independientes de $N$, entonces para todo $x\ge0$

$$
\mathrm{OEP}(x)=1-e^{-\lambda\,\bar F(x)}.\tag{17.2}
$$

**Demostración · [Teorema 17.6](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#tr17-oep).** El suceso $\{M\le x\}$ dice que los $N$ eventos cumplen $X_i\le x$; si $N=0$ se cumple siempre. Dado $N=n$, por independencia, $P(M\le x\mid N=n)=F(x)^n$. Por probabilidad total,

$$
P(M\le x)=\sum_{n=0}^\infty e^{-\lambda}\frac{\lambda^n}{n!}F(x)^n=e^{-\lambda}\sum_{n=0}^\infty\frac{(\lambda F(x))^n}{n!}=e^{-\lambda(1-F(x))}=e^{-\lambda\bar F(x)}.
$$

Y $\mathrm{OEP}(x)=1-P(M\le x)$. $\blacksquare$

∎

Hay otra lectura: cada evento supera $x$ con probabilidad $\bar F(x)$, así que los eventos que superan $x$ forman una Poisson de tasa $\lambda\bar F(x)$ (un **adelgazamiento**, *thinning*, del [proceso de Poisson](https://aaramirez.github.io/mate-procesos-estocasticos/04-poisson-compuesto-y-no-homogeneo.html)), y la OEP es la probabilidad de que haya al menos uno. En la tabla de eventos es $1-\exp\bigl(-\sum_{\ell_k>x}\lambda_k\bigr)$.

*Diagrama: **De la tabla a la curva.** La escalera se arma sumando las tasas de los eventos con pérdida mayor que $x$; los puntos sobre la curva exacta están en los bordes de los tramos, donde las dos fórmulas coinciden.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#17-diagrama-3))

La AEP no tiene fórmula cerrada: es la cola de una Poisson compuesta, que se calcula con la [recursión de Panjer](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html) (aquí, con la pérdida discretizada en pasos de 1 000). Pero se puede comparar con la OEP sin calcular nada.

**Proposición 17.7** (la AEP domina a la OEP). Para todo $x\ge0$, $\mathrm{AEP}(x)\ge\mathrm{OEP}(x)$.

**Demostración · [Proposición 17.7](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#tr17-aep-oep).** Las pérdidas son no negativas, de modo que la suma no es menor que ninguno de sus sumandos: $S\ge M$ en todos los escenarios (con $N=0$, ambos son 0). Entonces $\{M>x\}\subseteq\{S>x\}$, y de ahí $P(M>x)\le P(S>x)$. $\blacksquare$

∎

La diferencia, $P(S>x,\,M\le x)$, es la de los años en que varios eventos suman más de $x$ sin que ninguno llegue solo. Para colas pesadas como esta se cumple además $\mathrm{AEP}(x)\approx\lambda\bar F(x)\approx\mathrm{OEP}(x)$ cuando $x$ es muy grande: un solo evento explica el exceso (la [subexponencialidad](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html)). La cercanía llega despacio.

*Diagrama: **Doce años simulados.** La OEP mira la barra más alta de cada año; la AEP, el total. Solo se separan en los años con dos o más eventos.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#17-diagrama-4))

*Diagrama: **Las dos curvas del caso,** en escala logarítmica de probabilidad. La separación horizontal es lo que se paga de más por sumar los eventos del año.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#17-diagrama-5))

> **Laboratorio interactivo: Catálogo en vivo: mueve la tasa de eventos y la severidad y mira separarse las curvas OEP y AEP**
>
> Con el caso, a 100 años la OEP marca 297 169 y la AEP 330 000. Antes de mover la tasa, **apuesta**: si pasa de 0,5 a 3 eventos al año, ¿la diferencia entre las dos curvas crece o se achica en dólares? Cambia después ξ y β, y mira los veinte años simulados.
>
> AEP por la recursión de Panjer; OEP por la fórmula exacta. El caso: λ = 0,5, ξ = 0,3, β = 40 000.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#17-lab-1

### Práctica (en la terminal): Simula en NumPy un catálogo de 10 000 años con eventos Poisson y severidades de Pareto generalizada y construye las curvas OEP y AEP

Trabajas en la carpeta `riesgo` del [cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html), con su entorno virtual activado.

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

1. Guarda este programa como `curvas.py`. Simula dos tasas de eventos: la del caso (0,5) y seis veces más (3).

```
"""Cap. 17: curvas OEP y AEP de la cartera de hogar por simulación. Uso: python curvas.py (escribe curvas.png)"""
import matplotlib.pyplot as plt
import numpy as np

import tr

ANIOS = 10_000
rng = np.random.default_rng(2026)

def catalogo(tasa):
    """Para cada año simulado, el mayor evento (OEP) y el total (AEP)."""
    n = rng.poisson(tasa, ANIOS)                       # eventos de cada año
    x = tr.CAT.ppf(rng.random(n.sum()))                # pérdida de cada evento
    anio = np.repeat(np.arange(ANIOS), n)              # a qué año pertenece
    maximo = np.zeros(ANIOS)
    np.maximum.at(maximo, anio, x)
    total = np.bincount(anio, x, minlength=ANIOS)
    return maximo, total

plt.figure(figsize=(9, 5))
for tasa, color in ((0.5, "C0"), (3.0, "C3")):
    maximo, total = catalogo(tasa)
    print(f"tasa {tasa}: pérdida anual promedio {total.mean():,.0f}  (teórica {tasa * tr.CAT.mean():,.0f})")
    print("   T     OEP exacta   OEP simulada   AEP simulada   AEP - OEP")
    for T in (10, 100, 250):
        exacta = tr.CAT.isf(-np.log(1 - 1 / T) / tasa)
        o, a = np.quantile(maximo, 1 - 1 / T), np.quantile(total, 1 - 1 / T)
        print(f"{T:4d}   {exacta:12,.0f}   {o:12,.0f}   {a:12,.0f}   {a - o:9,.0f}")
    p = np.arange(ANIOS, 0, -1) / ANIOS                # probabilidad de excedencia
    plt.semilogy(np.sort(maximo), p, color, label=f"OEP, tasa {tasa}")
    plt.semilogy(np.sort(total), p, color + "--", label=f"AEP, tasa {tasa}")

plt.xlim(0, 1_200_000)
plt.ylim(1e-3, 1)
plt.xlabel("pérdida del año")
plt.ylabel("probabilidad de superarla")
plt.legend()
plt.savefig("curvas.png", dpi=120)
plt.show()
```

2. Córrelo.

```
# Windows
python curvas.py

# macOS y Linux
python3 curvas.py
```

**Qué observar:** que la AEP queda siempre por encima de la OEP: a 100 años, 321 679 frente a 285 263 con tasa 0,5 (36 416 más) y 820 253 frente a 573 415 con tasa 3 (246 838 más). La diferencia crece cuando los eventos son frecuentes. Que la OEP simulada no es la exacta: a 250 años da 404 327 en lugar de 433 886, porque en 10 000 años solo hay unos 40 que la superan. La cola se estima con muy pocos datos, incluso en una simulación.

## Período de retorno, pérdida máxima probable (PML) y pérdida anual promedio

**Definición 17.8** (período de retorno, PML y pérdida anual promedio). El **período de retorno** (*return period*) de una pérdida $x$ es $T(x)=1/\mathrm{OEP}(x)$, o $1/\mathrm{AEP}(x)$ si se habla del total. La **pérdida máxima probable** (PML, *probable maximum loss*) a $T$ años es el $x_T$ con $\mathrm{OEP}(x_T)=1/T$ (o el análogo agregado). La **pérdida anual promedio** (AAL, *average annual loss*) es $E[S]=\lambda E[X]$.

Un evento «de 100 años» no ocurre cada 100 años: tiene probabilidad $0{,}01$ **en cada año**. En 100 años seguidos hay una probabilidad de $1-0{,}99^{100}=63\,\%$ de verlo al menos una vez, y en 30 años, de 26 %. La PML no es una pérdida máxima: es un cuantil, el [VaR](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html) de la pérdida anual con nivel $1-1/T$, y puede superarse.

**Proposición 17.9** (el nivel de retorno de la GPD con Poisson). Si la pérdida por evento es GPD con $\xi\ne0$, escala $\beta$ y $\lambda>-\ln(1-1/T)$, el PML por ocurrencia a $T$ años es

$$
x_T=\frac{\beta}{\xi}\left[\left(\frac{\lambda}{-\ln(1-1/T)}\right)^{\xi}-1\right].\tag{17.3}
$$

**Demostración · [Proposición 17.9](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#tr17-nivel).** Por [Teorema 17.6](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#tr17-oep) hay que resolver $1-e^{-\lambda\bar F(x)}=1/T$, es decir, $\bar F(x)=-\ln(1-1/T)/\lambda$. Con $\bar F(x)=(1+\xi x/\beta)^{-1/\xi}$, elevando ambos lados a $-\xi$, $1+\xi x/\beta=\bigl(\lambda/(-\ln(1-1/T))\bigr)^{\xi}$. Despejando $x$ sale la fórmula. La condición sobre $\lambda$ asegura que el lado derecho de $\bar F$ sea menor que 1; si no, la probabilidad de algún evento en el año ya es menor que $1/T$ y el nivel es 0. $\blacksquare$

∎

| período $T$ | PML por ocurrencia (OEP) | PML agregada (AEP) |
|---|---|---|
| 10 años | 79 396 | 89 000 |
| 50 años | 215 813 | 242 000 |
| 100 años | 297 169 | 330 000 |
| 200 años | 397 077 | 434 000 |
| 250 años | 433 886 | 472 000 |

Las AEP salen de Panjer con malla de 1 000, por eso son múltiplos de 1 000. A $T=250$ la AEP supera en 9 % a la OEP; a $T=10$, en 12 %.

**Proposición 17.10** (el área bajo las curvas). $\displaystyle\int_0^\infty\mathrm{AEP}(x)\,dx=E[S]$ (la AAL) y $\displaystyle\int_0^\infty\mathrm{OEP}(x)\,dx=E[M]$.

**Demostración · [Proposición 17.10](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#tr17-aal).** Para una variable $Y\ge0$, $Y=\int_0^\infty\mathbf 1\{x<Y\}\,dx$. Como el integrando es no negativo, se intercambian la esperanza y la integral (Tonelli): $E[Y]=\int_0^\infty P(Y>x)\,dx$. Se aplica a $Y=S$ y a $Y=M$. Además $E[S]=E[N]\,E[X]$, la identidad de Wald del [capítulo 7](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html). $\blacksquare$

∎

En el caso, la AAL es 28 571 y el área bajo la OEP, 25 913. La diferencia es lo que aportan los segundos y terceros eventos del año. Con la AAL se calcula la **prima pura de catástrofe**; con la PML se decide cuánto capital y cuánto reaseguro comprar.

> **Laboratorio interactivo: Período de retorno: elige 100, 200 o 250 años y lee el PML en cada curva**
>
> **Apuesta antes**: de 100 a 1 000 años el período se multiplica por 10; ¿el PML por ocurrencia se multiplica por 10, por unas 5 veces o por menos de 3? Hasta que apuestes, las curvas llegan a 250 años. Elige el período con los botones o el deslizador y lee la probabilidad de ver el nivel al menos una vez en 30 y en 50 años.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#17-lab-2

Como $-\ln(1-1/T)\approx1/T$, el nivel crece como $(\lambda T)^\xi$: con $\xi=0{,}3$, multiplicar $T$ por 10 multiplica el nivel por algo más que $10^{0{,}3}=2$.

## Reaseguro de catástrofes: capas de exceso de pérdida por evento, reinstalaciones y su prima

El [exceso de pérdida por siniestro](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html) no sirve contra una catástrofe: cada siniestro es pequeño y son muchos. El remedio es un **exceso de pérdida por evento** (*catastrophe excess of loss*, Cat XL): la retención y el límite se aplican a la suma de todos los siniestros del mismo evento.

Una **capa** $L$ en exceso de $M$ paga, por evento, $Y=\min\bigl((X-M)_+,L\bigr)$. La cartera de hogar compra $150\,000$ en exceso de $100\,000$. Su pérdida esperada por evento es

$$
E[Y]=\int_M^{M+L}\bar F(x)\,dx=10\,621{,}73,\tag{17.4}
$$

(la [capa entre deducible y límite](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html)), y al año, sin topes, $\lambda E[Y]=5\,310{,}87$. La capa se toca con probabilidad $1-e^{-\lambda\bar F(M)}=0{,}0745$ al año (una vez cada 13 años) y un solo evento la agota con $0{,}0147$ (una vez cada 68 años).

La reaseguradora no quiere pagar la capa infinitas veces en un año. El contrato fija el número de **reinstalaciones** (*reinstatements*) $k$: cada vez que la capa se consume, se repone, hasta $k$ veces, de modo que en el año se recupera a lo sumo $(k+1)L$. La reposición cuesta una **prima de reinstalación**, habitualmente en proporción al monto consumido: a razón del 100 % de la prima inicial $P$, se paga $P\cdot R/L$ por cada $R$ recuperados dentro de las $k$ primeras capas.

**Proposición 17.11** (la prima pura de una capa con reinstalaciones). Sea $S_L=Y_1+\dots+Y_N$ la suma de las pérdidas de capa del año, $R=\min(S_L,(k+1)L)$ lo recuperado y $\min(S_L,kL)$ lo que genera prima de reinstalación. Si la prima inicial $P$ iguala en media lo que la mutual paga con lo que recupera, entonces

$$
P=\frac{E\bigl[\min(S_L,(k+1)L)\bigr]}{1+E\bigl[\min(S_L,kL)\bigr]/L}.\tag{17.5}
$$

**Demostración · [Proposición 17.11](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#tr17-reinstalacion).** La mutual paga $P+P\min(S_L,kL)/L$ y recibe $R$. Igualando esperanzas, $P\bigl(1+E[\min(S_L,kL)]/L\bigr)=E[R]$, y se despeja $P$, porque el factor entre paréntesis es positivo. $\blacksquare$

∎

$S_L$ es una Poisson compuesta: se calcula con Panjer sobre la distribución de $Y$ discretizada. La **tasa en línea** (*rate on line*) es $P/L$.

| reinstalaciones $k$ | recobro esperado | prima inicial $P$ | tasa en línea | P(agotar el tope) |
|---|---|---|---|---|
| 0 | 5 236,09 | 5 236,09 | 3,49 % | 1,51 % |
| 1 | 5 310,22 | 5 131,11 | 3,42 % | 0,012 % |
| 2 | 5 310,85 | 5 129,27 | 3,42 % | menos de 0,001 % |

Con una reinstalación la cobertura es casi ilimitada: en el caso, dos eventos grandes en el mismo año son raros. Sin reinstalaciones se agota con probabilidad $0{,}0151$, algo más que la de que la agote un solo evento ($0{,}0147$), porque también dos medianos pueden sumar el límite. La prima de mercado incluye además gastos y el costo del capital de la reaseguradora.

*Diagrama: **Una reinstalación en un año con dos eventos.** El primero consume 120 000 de la capa y dispara una prima de reinstalación de 120/150 de $P$; el segundo la usa entera y quedan 30 000 de cobertura.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#17-diagrama-6))

> **Laboratorio interactivo: Capa por evento: fija prioridad, límite y reinstalaciones y mira la pérdida esperada de la capa y su prima**
>
> Arranca en la capa del caso, con una reinstalación y sin recargo: la prima inicial es 5 131,11. Baja $M$ a 50 000 y mira el precio; sube λ y mira cuándo las reinstalaciones empiezan a importar.
>
> Reinstalaciones al 100 % y a prorrata del monto recuperado. El caso: 150 000 en exceso de 100 000, una reinstalación, sin recargo.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#17-lab-3

## Bonos catastróficos: disparadores de indemnización, de índice y paramétricos, la pérdida esperada del inversionista y el riesgo de base

Un **bono catastrófico** (*catastrophe bond*, *cat bond*) traslada la cola al mercado de capitales. La aseguradora (la **patrocinadora**) acuerda con un **vehículo de propósito especial** que emite el bono; los inversionistas entregan el principal, que queda en una cuenta de garantía, y cobran un cupón. Si ocurre el **disparador** (*trigger*), el principal pasa a la patrocinadora; si no, vuelve a los inversionistas. Las primeras operaciones experimentales se hicieron a mediados de los noventa, después del huracán Andrew y del terremoto de Northridge.

*Diagrama: **El dinero del bono.** La garantía está ahí de antemano: la aseguradora no depende de la solvencia del inversionista.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#17-diagrama-7))

Hay varios tipos de disparador:

- **De indemnización** (*indemnity*): las pérdidas reales de la patrocinadora. Cubre lo que pierde, pero exige transparencia y el pago tarda lo que tarda la liquidación.
- **De índice de la industria** (*industry loss index*): las pérdidas de todo el mercado por el evento.
- **Paramétrico** (*parametric*): una medida física del peligro, como la velocidad del viento o la magnitud de un sismo, sin mirar los siniestros. Paga rápido, pero la medida puede no coincidir con el daño.

También hay disparadores de **pérdida modelada**, que corren el modelo con los datos del evento.

La diferencia entre lo que paga el disparador y lo que pierde la patrocinadora es el **riesgo de base** (*basis risk*).

**Proposición 17.12** (la pérdida esperada del inversionista). Sea un bono con disparador de indemnización que paga, por un evento, la fracción $\min\bigl((X-A)_+,E-A\bigr)/(E-A)$ del principal, con $A<E$. La fracción esperada por evento es

$$
\frac{1}{E-A}\int_A^E\bar F(x)\,dx .\tag{17.6}
$$

Si el disparador es todo o nada ($X>u$ pierde todo), la probabilidad anual de perder el principal es $1-e^{-\lambda\bar F(u)}$.

**Demostración · [Proposición 17.12](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#tr17-el).** La fracción por evento es $\bigl[(X\wedge E)-(X\wedge A)\bigr]/(E-A)$. Como $E[X\wedge d]=\int_0^d\bar F$, la esperanza de la diferencia es $\int_A^E\bar F$. Para el segundo caso, basta [Teorema 17.6](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#tr17-oep): perder el principal es el suceso $\{M>u\}$. $\blacksquare$

∎

En el caso, con un bono de todo o nada en $u=250\,000$ (el techo de la capa de reaseguro), la probabilidad anual de perder el principal es $1{,}47\,\%$. Con uno proporcional entre 250 000 y 400 000, la fracción esperada anual es cercana a $\lambda\cdot0{,}0087\approx 0{,}87\,\%$ del principal (ignora que no se puede perder más de una vez). El cupón debe superar esa pérdida esperada y pagar además el riesgo.

Para medir el riesgo de base, Belisario supone, **como hipótesis pedagógica**, que el disparador estima la pérdida con un error multiplicativo, $\hat X=X\,e^{\sigma Z-\sigma^2/2}$, con $Z$ normal estándar independiente de $X$, de media 1: $\sigma=0{,}25$ para un índice de mercado y $\sigma=0{,}5$ para uno paramétrico. El bono de $u=250\,000$ paga si $\hat X>u$.

| disparador | P anual de perder el principal | paga sin pérdida (al año) | pérdida sin pago (al año) |
|---|---|---|---|
| indemnización | 1,47 % | 0 | 0 |
| índice de mercado, σ = 0,25 | 1,55 % | 0,36 % | 0,28 % |
| paramétrico, σ = 0,5 | 1,74 % | 0,77 % | 0,49 % |

Con el paramétrico, de los eventos que superan 250 000 la mutual no cobra en uno de cada tres (33,4 %), y el 44 % de los pagos llegan sin que la pérdida haya pasado el umbral. Pagar más a menudo (1,74 % frente a 1,47 %) no compensa: paga en los años equivocados.

*Diagrama: **El riesgo de base dibujado.** Cada punto es un evento. Los dos cuadrantes cruzados son los dos errores: pérdida sin pago y pago sin pérdida.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#17-diagrama-8))

> **Laboratorio interactivo: Bono catastrófico: elige el disparador y el umbral y mira la probabilidad de que el inversionista pierda el principal**
>
> Con un umbral de 250 000 y disparador de indemnización, la probabilidad es 1,47 % al año. **Apuesta antes**: con el umbral en 150 000, ¿en qué tramo cae? Elige el tramo y pulsa «Revelar»; después compara los tres disparadores.
>
> Disparador binario: si un evento supera el umbral según el disparador, el inversionista pierde todo el principal. λ = 0,5 eventos al año.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#17-lab-4

> **Laboratorio interactivo: Riesgo de base: compara el pago de un disparador paramétrico con la pérdida real de la cartera de hogar en eventos simulados con semilla**
>
> Cada punto compara la pérdida real con la estimada. Lleva σ a 0 y los errores desaparecen; súbelo a 1 y cuenta los pagos que llegan sin pérdida.
>
> 4 000 eventos simulados (unos 8 000 años con λ = 0,5). La estimación paramétrica es la pérdida real por un factor lognormal de media 1.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#17-lab-5

## Incertidumbre primaria y secundaria: la cola del propio modelo

Un PML de 433 886 parece un número exacto. No lo es, y hay varias capas de duda:

- **Incertidumbre primaria** (*primary uncertainty*): qué eventos ocurrirán y cuántos. Es la que describen las curvas.
- **Incertidumbre secundaria** (*secondary uncertainty*): dado el evento, cuánto daño causa. Dos tormentas de igual intensidad no dañan igual.
- **Incertidumbre del modelo y de sus parámetros**: si $\xi$, $\beta$ o $\lambda$ son los correctos, o si el catálogo olvida un peligro (la marejada que no se modeló).

La secundaria se ve así: si el modelo diera solo la pérdida **media** de cada evento (la GPD del caso) y la pérdida real fuera $X\cdot W$, con $W$ lognormal de media 1 y $\sigma=0{,}5$, el PML de 100 años pasaría de 297 169 a 331 347 y el de 250 años de 433 886 a 503 399. Usar solo medias **subestima la cola**.

La tercera es la más grande. A 250 años:

| parámetro | valor bajo | caso | valor alto |
|---|---|---|---|
| forma $\xi$ (0,2; 0,3; 0,4) | 325 095 | 433 886 | 589 312 |
| escala $\beta$ (30 000; 40 000; 50 000) | 325 414 | 433 886 | 542 357 |
| tasa $\lambda$ (0,3; 0,5; 0,7) | 353 294 | 433 886 | 494 131 |

El [capítulo 16](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html) muestra que $\xi$ se estima con bandas anchas. Con pocos eventos en la historia, una diferencia de $0{,}1$ no se puede descartar.

*Diagrama: **La cola del propio modelo.** El abanico es la PML al variar $\xi$ entre 0,2 y 0,4: se abre justo en los períodos largos, que son los que deciden el capital.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#17-diagrama-9))

> **En la práctica.** En el mercado, los modelos de catástrofes los construyen empresas especializadas, como Verisk y Moody's RMS, y hay una plataforma abierta, [Oasis LMF](https://oasislmf.org/) (*Loss Modelling Framework*), que ejecuta modelos con un formato común. Las aseguradoras los usan para fijar la retención, comprar capas y calcular capital. Cuando dos modelos dan PML muy distintos para la misma cartera, la diferencia es la incertidumbre que ninguna curva sola muestra.

## Ejercicios

**Ejercicio 17.1** ★☆☆. Calcula la pérdida media por evento y la AAL del caso. ¿Cuál es la probabilidad de un año sin ningún evento?

**Pista.** La media de la GPD es $\beta/(1-\xi)$ y la de la Poisson, $\lambda$.

**Solución.** $E[X]=40\,000/0{,}7=57\,142{,}86$; AAL $=0{,}5\cdot57\,142{,}86=28\,571{,}43$; $P(N=0)=e^{-0{,}5}=0{,}6065$.

**Ejercicio 17.2** ★☆☆. Con $\bar F(100\,000)=0{,}15484$, halla la probabilidad anual de que un evento supere 100 000 y su período de retorno.

**Pista.** Usa [Teorema 17.6](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#tr17-oep).

**Solución.** $1-e^{-0{,}5\cdot0{,}15484}=0{,}0745$; $T=1/0{,}0745=13{,}4$ años.

**Ejercicio 17.3** ★★☆. Demuestra que la probabilidad de ver al menos una vez un nivel de período de retorno $T$ en $T$ años independientes tiende a $1-e^{-1}$ cuando $T\to\infty$.

**Pista.** Es $1-(1-1/T)^T$.

**Solución.** En $T$ años independientes la probabilidad de no verlo es $(1-1/T)^T\to e^{-1}$, así que la de verlo tiende a $1-e^{-1}=0{,}632$. Para $T=100$ es 0,634.

**Ejercicio 17.4** ★★☆. Calcula el PML por ocurrencia a 500 años con [(17.3)](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#eq:tr17-nivel) y compáralo con el de 100 años.

**Pista.** $-\ln(1-1/500)=0{,}002002$.

**Solución.** $\lambda/0{,}002002=249{,}75$; $249{,}75^{0{,}3}=5{,}24$; $x_{500}=133\,333\cdot4{,}24=565\,205$. Es 1,9 veces el de 100 años (297 169) con un período 5 veces mayor.

**Ejercicio 17.5** ★★☆. Demuestra que con pérdidas acotadas por $c$ la OEP es nula para $x\ge c$, pero la AEP puede no serlo.

**Pista.** Mira $\bar F(x)$ y piensa en dos eventos en el año.

**Solución.** Si $X\le c$, $\bar F(x)=0$ para $x\ge c$ y por [Teorema 17.6](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#tr17-oep) la OEP es 0. Pero $S$ puede ser $X_1+X_2>c$: con $P(X>c/2)>0$ y $P(N\ge2)>0$, $P(S>c)>0$. Por ejemplo, $X\equiv c$ y $N\ge2$ dan $S\ge 2c$.

**Ejercicio 17.6** ★★☆. La mutual compra la capa 150 000 en exceso de 100 000 sin reinstalaciones, a la prima pura de 5 236,09. ¿Por qué es menor que $\lambda E[Y]=5\,310{,}87$?

**Pista.** El contrato tiene un tope anual.

**Solución.** Sin reinstalaciones se recupera a lo sumo $L=150\,000$ en el año: $E[\min(S_L,L)]\le E[S_L]=\lambda E[Y]$, con desigualdad estricta porque $P(S_L>L)>0$. La diferencia, 74,78, es lo que la mutual retiene en los años en que dos o más eventos suman más que la capa.

**Ejercicio 17.7** ★★★. Demuestra que si $N\sim$ Poisson($\lambda$), el número de eventos con pérdida mayor que $x$ es Poisson de parámetro $\lambda\bar F(x)$, y deduce de ahí [Teorema 17.6](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#tr17-oep).

**Pista.** Calcula la generatriz de probabilidades de $N_x=\sum_{i\le N}\mathbf 1\{X_i>x\}$.

**Solución.** Con $p=\bar F(x)$, $E[z^{N_x}]=E\bigl[(1-p+pz)^N\bigr]=e^{\lambda(1-p+pz-1)}=e^{\lambda p(z-1)}$: es Poisson($\lambda p$). Entonces $P(M>x)=P(N_x\ge1)=1-e^{-\lambda\bar F(x)}$.

**Ejercicio 17.8** ★★★. Demuestra que la AEP y la OEP son asintóticamente iguales si $F$ es subexponencial. Usa que entonces $P(S>x)\sim\lambda\bar F(x)$.

**Pista.** Desarrolla $1-e^{-t}$ para $t$ pequeño.

**Solución.** $\mathrm{OEP}(x)=1-e^{-\lambda\bar F(x)}=\lambda\bar F(x)\,(1+o(1))$, porque $(1-e^{-t})/t\to1$ cuando $t\to0$ y $\bar F(x)\to0$. Con $\mathrm{AEP}(x)\sim\lambda\bar F(x)$, el cociente tiende a 1.

## Con la IA

### Prompt para la IA: Interroga mi informe de PML

```
Te doy las cifras de un modelo de catástrofes (tasa de eventos, severidad por evento, PML a 100 y 250 años por ocurrencia y agregada, AAL). Haz de comité de riesgo: pregúntame de a una las cosas que no sé y deberían saberse antes de comprar reaseguro (incertidumbre secundaria, supuesto de Poisson, peligros no modelados, sensibilidad a la forma de la cola). No inventes cifras ni des por buena una que no te haya dado.
```

## La idea clave

Una catástrofe es un evento que causa muchos siniestros a la vez, así que la diversificación dentro de la cartera casi no ayuda. El modelo cambia la unidad: un catálogo de eventos con sus tasas y sus pérdidas. La OEP, $1-e^{-\lambda\bar F(x)}$, mira el peor evento del año; la AEP, el total, y siempre queda por encima. El PML es un cuantil de esas curvas y la AAL el área bajo la AEP. La capa por evento transfiere una franja de la cola, el bono catastrófico la lleva al mercado, y con un disparador que no mide la propia pérdida aparece el riesgo de base. Y todo descansa en un modelo cuya cola se conoce mal.

*Una curva de excedencia traduce un catálogo de catástrofes en la probabilidad anual de superar cada pérdida, y el PML es solo un punto de ella.*

## Pruébate

### Pruébate

- **¿Qué pérdida mira la OEP?**
  Respuesta: La del evento más grande del año.
- **¿Cuál es mayor, la AEP o la OEP, en el mismo $x$?**
  Respuesta: La AEP, porque la suma no es menor que el máximo.
- **¿Qué significa un evento de 250 años?**
  Respuesta: Que la probabilidad anual de superarlo es 0,4 %.
- **¿Qué es la AAL?**
  Respuesta: La pérdida anual promedio, $\lambda E[X]$.
- **¿Para qué sirve una reinstalación?**
  Respuesta: Para reponer la capa consumida y cubrir un evento posterior del año, a cambio de una prima adicional.
- **¿Qué es el riesgo de base?**
  Respuesta: La diferencia entre lo que paga el disparador y lo que pierde la patrocinadora.
- **¿Por qué usar solo la pérdida media de cada evento subestima la cola?**
  Respuesta: Porque ignora la dispersión del daño dado el evento.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la escala Saffir-Simpson y qué mide de un huracán?
   Pista: busca «Saffir-Simpson hurricane wind scale».
2. ¿Qué es una retrocesión y quién la compra?
   Pista: busca «retrocession reinsurance».
3. ¿Qué significa que los eventos lleguen en racimos y qué distribución de frecuencia se usa entonces?
   Pista: busca «temporal clustering of extratropical cyclones».
4. ¿Qué es un *sidecar* de reaseguro y en qué se diferencia de un bono catastrófico?
   Pista: busca «reinsurance sidecar».
5. ¿Qué es un seguro paramétrico para agricultores y en qué se parece a este disparador?
   Pista: busca «parametric crop insurance».

## Para saber más

### Para saber más

- [Modelado de catástrofes (Wikipedia)](https://en.wikipedia.org/wiki/Catastrophe_modeling) · peligro, vulnerabilidad, exposición y las curvas de excedencia, en inglés
- [Bono catastrófico (Wikipedia)](https://en.wikipedia.org/wiki/Catastrophe_bond) · estructura, disparadores y primeras operaciones, en inglés
- [Oasis LMF](https://oasislmf.org/) · la plataforma abierta de modelos de catástrofes
- [Reaseguro (Wikipedia)](https://en.wikipedia.org/wiki/Reinsurance) · tipos de contrato, entre ellos el exceso de pérdida por evento, en inglés
- [SciPy: genpareto](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.genpareto.html) · la Pareto generalizada que usa la práctica
- [Poisson compuesto y no homogéneo](https://aaramirez.github.io/mate-procesos-estocasticos/04-poisson-compuesto-y-no-homogeneo.html) · el adelgazamiento de un proceso de Poisson
