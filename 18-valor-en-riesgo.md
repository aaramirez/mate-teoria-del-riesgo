---
titulo: "Métodos de medición de riesgo: valor en riesgo y pérdida máxima"
curso: "Teoría del riesgo"
posicion: "Capítulo 18 de 20"
url: https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Métodos de medición de riesgo: valor en riesgo y pérdida máxima

*Mutual Ejemplo tiene 200 000 dólares invertidos en dos fondos. ¿Cuánto puede perder en un día? Con la misma historia de 1 000 días, un método responde 3 624 dólares al 99 %, otro 4 356 y un tercero alrededor de 4 100. El capítulo define el valor en riesgo como un cuantil, calcula el VaR por varianza-covarianza, por simulación histórica y por Monte Carlo, define la pérdida máxima sobre un conjunto de escenarios y muestra qué cambia al alargar el horizonte y qué preguntas no contesta ninguna de las dos cifras.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html.

El material de Matemática está en proceso de curado: puede tener errores.

Los capítulos anteriores construyeron distribuciones de pérdidas: la del total de siniestros, la del máximo, la de una catástrofe. Quien decide el capital no puede llevarse una curva entera: quiere **un número**. El número más usado en banca y en seguros es el **valor en riesgo**.

**Observación 18.1** (El caso de Mutual Ejemplo). **Mutual Ejemplo** es una mutual ficticia y pequeña de seguros de automóvil; **Belisario Montilla** es su actuario. Para respaldar sus reservas invierte **200 000 dólares**: el 60 % (120 000) en un fondo de acciones y el 40 % (80 000) en uno de bonos. Tiene 1 000 días de rendimientos diarios de ambos (datos simulados). La pérdida de un día es $L=-(120\,000\,r_A+80\,000\,r_B)$; una pérdida negativa es una ganancia.

> **Imagínalo así.** El nivel de un dique. No se construye para la mayor crecida imaginable, sino para una que se supera una vez cada cien años. El dique dice hasta dónde aguanta; no dice cuánta agua entra el año que la crecida lo supera.

## El valor en riesgo como cuantil de la pérdida

**Definición 18.2** (valor en riesgo). Sea $L$ la pérdida de un período (positiva si se pierde) y $F$ su distribución. El **valor en riesgo** (VaR, *value at risk*) de nivel $p\in(0,1)$ es el cuantil

$$
\operatorname{VaR}_p(L)=\inf\{x:\ P(L\le x)\ge p\}.\tag{18.1}
$$

Si $F$ es continua y estrictamente creciente, $\operatorname{VaR}_p=F^{-1}(p)$ y $P(L>\operatorname{VaR}_p)=1-p$. Con $p=0{,}99$ y horizonte de un día, el VaR es la pérdida que solo se supera en 1 de cada 100 días. Siempre van juntos tres datos: el monto, el **nivel** $p$ y el **horizonte**. «El VaR es 3 624» no dice nada sin los otros dos.

**Proposición 18.3** (propiedades del cuantil). Para todo nivel $p$: (a) si $L_1\le L_2$ siempre, $\operatorname{VaR}_p(L_1)\le\operatorname{VaR}_p(L_2)$; (b) para toda constante $c$, $\operatorname{VaR}_p(L+c)=\operatorname{VaR}_p(L)+c$; (c) para $\lambda>0$, $\operatorname{VaR}_p(\lambda L)=\lambda\operatorname{VaR}_p(L)$; (d) si $g$ es creciente y continua, $\operatorname{VaR}_p(g(L))=g(\operatorname{VaR}_p(L))$.

**Demostración · [Proposición 18.3](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#tr18-propiedades).** Sea $q=\operatorname{VaR}_p(L)$; por la continuidad por la derecha de $F$, el ínfimo se alcanza y $q$ es el menor $x$ con $P(L\le x)\ge p$. (a) Si $L_1\le L_2$, $P(L_1\le x)\ge P(L_2\le x)$, así que todo $x$ que sirve para $L_2$ sirve para $L_1$, y el menor para $L_1$ no es mayor. (b) y (c) son casos de (d) con $g(x)=x+c$ y $g(x)=\lambda x$. (d) Como $g$ es creciente, $L\le q$ implica $g(L)\le g(q)$, de donde $P(g(L)\le g(q))\ge p$. Si $y<g(q)$, el conjunto $\{x:g(x)\le y\}$ está contenido en $\{x<q\}$ y, por continuidad de $g$, es un intervalo cerrado a la izquierda de $q$, con un máximo $x_y<q$; entonces $P(g(L)\le y)=P(L\le x_y)<p$. Si el conjunto es vacío, la probabilidad es 0. Luego el menor valor que sirve es $g(q)$. $\blacksquare$

∎

El VaR mira **un punto** de la distribución. No mide qué tan grandes son las pérdidas que lo superan.

*Diagrama: **El VaR en el dibujo.** El 99 % de la probabilidad queda a la izquierda; el VaR es la frontera de la cola sombreada.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#18-diagrama-1))

**Ejemplo 18.4** (un siniestro, dos colas). Un siniestro de auto del hilo (gamma, media 1 500) tiene $\operatorname{VaR}_{0{,}99}=4\,978{,}76$. Con la [severidad Pareto II](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html) de la misma media ($\alpha=2{,}5$, escala 2 250), $\operatorname{VaR}_p=2\,250\,[(1-p)^{-1/2{,}5}-1]$, que da $11\,946{,}54$: 2,4 veces más. Al 99,9 % las cifras son 6 925 y 33 410: casi 5 veces.

La cola pesada también cambia el total del año. Con 50 siniestros esperados y severidad Pareto, el VaR al 99,5 % del total $S$ (por Panjer o la [transformada rápida de Fourier](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html)) es 172 100, mientras la aproximación normal da 141 922. Con la gamma la distancia era mucho menor: 111 200 frente a 108 461. Al 95 % con Pareto la normal (117 735) queda **por encima** del valor exacto (116 050): el error de la normal cambia de signo según el nivel.

> **Laboratorio interactivo: Mueve el nivel de confianza sobre una distribución de pérdidas y mira el VaR y la cola que deja fuera**
>
> Arranca en los 1 000 días del caso: a 99 % el VaR es 4 355,78 y, cuando se supera, la pérdida media es 6 176,91. Antes de cambiar la distribución, apuesta: en un siniestro Pareto, cuando la pérdida supera el VaR al 99 %, ¿cuánto más que el VaR se pierde en promedio: cerca de un 20 %, de un 40 % o más de un 70 %? Compáralo con el gamma y sube después a 99,9 %.
>
> El VaR deja fuera una fracción 1 − p de los casos y no dice cuán lejos llegan.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#18-lab-1

## VaR delta-normal y el método de varianza-covarianza

El método más rápido supone que los rendimientos de los factores de riesgo son normales y que la cartera responde de forma lineal. Si $w$ es el vector de montos expuestos a cada factor y $r$ el de rendimientos, $L=-w^\top r$. Cuando la cartera no es lineal (opciones, por ejemplo) se la aproxima por sus sensibilidades, las **deltas** (*delta*): $\Delta V\approx\delta^\top\Delta f$, y $\delta$ hace de $w$.

**Teorema 18.5** (VaR delta-normal). Si $r\sim N(\mu,\Sigma)$ y $L=-w^\top r$, entonces

$$
\operatorname{VaR}_p(L)=-w^\top\mu+z_p\sqrt{w^\top\Sigma w},\tag{18.2}
$$

donde $z_p=\Phi^{-1}(p)$.

**Demostración · [Teorema 18.5](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#tr18-delta-normal).** Una combinación lineal de un vector normal es normal: $L\sim N(m,s^2)$ con $m=-w^\top\mu$ y $s^2=w^\top\Sigma w$. Si $s>0$, $(L-m)/s\sim N(0,1)$ y, por [Proposición 18.3](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#tr18-propiedades)(b) y (c), $\operatorname{VaR}_p(L)=m+s\,\operatorname{VaR}_p(Z)=m+s\,z_p$. Si $s=0$, $L=m$ y la fórmula sigue valiendo. $\blacksquare$

∎

Para un horizonte corto la media diaria es muy pequeña frente a la desviación y se suele tomar $\mu=0$. En el caso, las desviaciones diarias son $1{,}2268\,\%$ (acciones) y $0{,}3544\,\%$ (bonos), la correlación $0{,}2141$, y los montos dan desviaciones en dólares de $1\,472$ y $283$:

$$
\sigma_L^2=1\,472{,}1^2+283{,}5^2+2(0{,}2141)(1\,472{,}1)(283{,}5),\qquad\sigma_L=1\,557{,}63 .
$$

Con $z_{0{,}99}=2{,}3263$, $\operatorname{VaR}_{0{,}99}=3\,623{,}59$. Usando la media observada (se perdieron 10,71 dólares al día en promedio) sube a $3\,634{,}30$.

*Diagrama: **Delta-normal paso a paso:** posiciones, volatilidades y correlación dan una sola desviación, y el cuantil es un múltiplo de ella.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#18-diagrama-3))

El VaR por separado de cada fondo es 3 424,66 (acciones) y 659,47 (bonos): suman 4 084, más que los 3 624 de la cartera. Con normales, $\sigma_{a+b}\le\sigma_a+\sigma_b$ (la correlación no pasa de 1), así que el VaR delta-normal nunca penaliza diversificar. Eso **no** vale en general: el [capítulo 19](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html) da un VaR que sí lo hace. El reparto del VaR entre posiciones, con 3 370,11 para las acciones y 253,48 para los bonos (suman 3 623,59), es la asignación de Euler, que estudia la [Matemática del riesgo financiero](https://aaramirez.github.io/mate-riesgo-financiero/temario.html).

> **Laboratorio interactivo: Delta-normal paso a paso: pesos, volatilidades y correlaciones se combinan en la varianza de la cartera y en el VaR**
>
> Arranca en el caso (VaR 3 623,59). **Apuesta antes**: con correlación −1, ¿con qué peso en acciones el VaR casi desaparece? Mueve el peso de las acciones y la correlación y mira la tabla de pasos.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#18-lab-2

## Simulación histórica

La **simulación histórica** (*historical simulation*) no supone ninguna forma: aplica a la cartera de hoy los rendimientos de cada día pasado, obtiene 1 000 pérdidas posibles y lee su cuantil. Los días quedan juntos, así que la correlación y las colas vienen incluidas.

En el caso, el VaR al 99 % es $4\,355{,}78$ (la interpolación lineal entre la 10.ª y la 11.ª mayor pérdida), un 20 % más que el normal. La razón está en las colas: la curtosis en exceso de las pérdidas es 3,17 (una normal tiene 0). La peor pérdida fue 8 240, más de cinco desviaciones.

| nivel | histórico | delta-normal |
|---|---|---|
| 95 % | 2 534,74 | 2 562,07 |
| 97,5 % | 3 210,69 | 3 052,90 |
| 99 % | 4 355,78 | 3 623,59 |
| 99,5 % | 5 569,18 | 4 012,19 |
| 99,9 % | 7 791,61 | 4 813,44 |

*Diagrama: **Los datos contra dos modelos.** La normal no alcanza el pico del centro ni los días extremos; una t de Student con 4,25 grados de libertad sigue mejor ambos.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#18-diagrama-5))

El precio del método es la **falta de datos**: a 99 % hay solo 10 observaciones por encima. ¿Cuánto puede equivocarse? Las observaciones ordenadas dan un intervalo sin suponer distribución.

**Proposición 18.6** (intervalo para un cuantil con estadísticos de orden). Sean $L_{(1)}\le\dots\le L_{(n)}$ las pérdidas ordenadas de una muestra independiente de una distribución continua y $q_p$ su cuantil. Entonces $P(L_{(k)}\le q_p)=P(B\ge k)$, con $B\sim$ Binomial($n,p$), y

$$
P\bigl(L_{(j)}\le q_p<L_{(k)}\bigr)=P(j\le B<k).\tag{18.3}
$$

**Demostración · [Proposición 18.6](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#tr18-orden).** El $k$-ésimo menor es $\le q_p$ exactamente cuando al menos $k$ observaciones son $\le q_p$. Cada una cae ahí con probabilidad $F(q_p)=p$, de forma independiente: su número $B$ es Binomial($n,p$). La segunda igualdad resta las dos probabilidades. $\blacksquare$

∎

Con $n=1\,000$ y $p=0{,}99$, $P(984\le B<996)=0{,}945$: el cuantil verdadero está entre la 984.ª y la 996.ª pérdida ordenada, es decir, entre $3\,695$ y $6\,401$. La cifra «4 355,78» tiene esa incertidumbre, y supone además que los días son independientes, lo que en los mercados reales se rompe: la volatilidad llega en rachas.

*Diagrama: **Las 25 peores pérdidas** y la banda del intervalo. El VaR histórico es un punto entre dos barras, y la banda es ancha.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#18-diagrama-6))

## Simulación estocástica (Monte Carlo)

La **simulación de Monte Carlo** elige un **modelo** para los factores, sortea muchos escenarios, calcula la pérdida de cada uno y lee el cuantil. Sirve cuando no hay fórmula: carteras no lineales, horizontes con decisiones intermedias o distribuciones que no son normales.

Belisario ajusta una t de Student a las pérdidas (4,25 grados de libertad) y simula los dos rendimientos como una **t bivariada** con la misma matriz de covarianzas de los datos: $r=Y/\sqrt{W/\nu}$, con $Y\sim N(0,\Sigma(\nu-2)/\nu)$ y $W\sim\chi^2_\nu$ independiente. El factor $(\nu-2)/\nu$ hace que la covarianza de $r$ sea $\Sigma$. Como la t bivariada es **elíptica**, la pérdida también es una t escalada y el cuantil exacto del modelo es $4\,111{,}55$. Con 1 000 simulaciones (NumPy, semilla 2026) se obtiene 4 249; con 10 000, 4 037; con 100 000, 4 099; con un millón, 4 107.

El error de muestreo del cuantil es aproximadamente $\sqrt{p(1-p)/N}\,/f(q_p)$, con $f$ la densidad en el cuantil (se cita; es el teorema central del límite para cuantiles). Para dividir el error por 10 hay que multiplicar $N$ por 100. El error de **modelo** no se arregla con más simulaciones.

Una t ajustada directamente a las pérdidas, sin fijar la covarianza, da 4 166,83. Son dos cifras para el mismo modelo «t», 4 112 y 4 167, frente a los 4 356 del histórico.

*Diagrama: **Convergencia.** Doce series con semillas distintas: con pocas simulaciones el VaR oscila miles de dólares; con 100 000, decenas.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#18-diagrama-7))

*Diagrama: **Los tres métodos del VaR** lado a lado: difieren en de dónde sale la distribución de la pérdida.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#18-diagrama-2))

> **Laboratorio interactivo: Una cartera con colas pesadas: compara el VaR normal, el histórico y el de Monte Carlo**
>
> El VaR normal es 3 623,59 y el histórico 4 355,78. **Apuesta antes**: si bajas los grados de libertad de 4,25 a 2,5 (colas más pesadas, misma covarianza), ¿el VaR del Monte Carlo sube o baja al 99 %? ¿Y al 99,9 %? Compruébalo con los dos deslizadores. Sube después los grados de libertad hasta 40 y mira acercarse a la normal.
>
> La t bivariada usa la misma matriz de covarianzas que los datos. Escala logarítmica: así se ve la cola.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#18-lab-3

Colas más pesadas no suben el VaR a todos los niveles. Como la covarianza queda fija, al bajar $\nu$ la escala de la t, proporcional a $\sqrt{(\nu-2)/\nu}$, se encoge. Al 99 % ese efecto gana y el cuantil exacto del modelo baja de 4 112 (con $\nu=4{,}25$) a 3 729 (con $\nu=2{,}5$); al 99,9 %, más adentro de la cola, gana la cola y sube de 7 659 a 9 628.

### Práctica (en la terminal): Calcula con NumPy y `pandas` el VaR al 99 % de una cartera de dos acciones con precios públicos por los tres métodos

Los precios son cierres diarios de Apple y Microsoft, del repositorio público de datos de ejemplo de [scikit-learn](https://github.com/scikit-learn/examples-data/tree/master/financial-data), sin registro. No están ajustados por divisiones de acciones, así que el guion usa solo de marzo de 2005 en adelante, después de la última. Trabajas en la carpeta `riesgo` del [cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html) (este guion no usa `tr.py`).

```
# Windows
cd $HOME\riesgo
.venv\Scripts\activate

# macOS y Linux
cd ~/riesgo
source .venv/bin/activate
```

1. Guarda este programa como `var_acciones.py`.

```
"""Cap. 18: VaR diario 99 % de una cartera de dos acciones por tres métodos. Uso: python var_acciones.py"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

BASE = "https://raw.githubusercontent.com/scikit-learn/examples-data/master/financial-data/"
MONTOS = np.array([100_000, 100_000])          # dólares en AAPL y en MSFT
NIVEL = 0.99

def precios(simbolo):
    """Precios de cierre, leídos una vez de la red y guardados junto al programa."""
    archivo = f"{simbolo}.csv"
    try:
        datos = pd.read_csv(archivo)
    except FileNotFoundError:
        datos = pd.read_csv(BASE + archivo)
        datos.to_csv(archivo, index=False)
    return datos.set_index("date")["close"]

p = pd.DataFrame({s: precios(s) for s in ("AAPL", "MSFT")})
# Los cierres no están ajustados por divisiones de acciones: se empieza después de la última de cada una.
p = p.loc["2005-03-01":"2007-12-31"]
r = p.pct_change().dropna()
perdida = -(r.values @ MONTOS)                  # pérdida diaria en dólares, con pesos fijos
print(f"{len(r)} días, del {r.index[0]} al {r.index[-1]}")
print("desviación diaria:", r.std().round(5).to_dict(), " correlación:", round(r.corr().iloc[0, 1], 3))

# 1) delta-normal: varianza-covarianza y media cero
cov = r.cov().values
sd = np.sqrt(MONTOS @ cov @ MONTOS)
normal = stats.norm.ppf(NIVEL) * sd

# 2) simulación histórica: el cuantil de las pérdidas observadas
historico = np.quantile(perdida, NIVEL)

# 3) Monte Carlo con t de Student bivariada (colas pesadas), con la misma covarianza
gl, _, _ = stats.t.fit(perdida)
rng = np.random.default_rng(2026)
n = 200_000
z = rng.multivariate_normal([0, 0], cov * (gl - 2) / gl, n)
x = z / np.sqrt(rng.chisquare(gl, n) / gl)[:, None]
monte_carlo = np.quantile(-(x @ MONTOS), NIVEL)

print(f"delta-normal   {normal:9,.0f}")
print(f"histórico      {historico:9,.0f}   (promedio de los peores: {perdida[perdida >= historico].mean():,.0f})")
print(f"Monte Carlo t  {monte_carlo:9,.0f}   (grados de libertad ajustados: {gl:.2f})")
print(f"peor día       {perdida.max():9,.0f}   el {r.index[perdida.argmax()]}")

plt.hist(perdida, bins=60, density=True, alpha=0.5)
u = np.linspace(perdida.min(), perdida.max(), 300)
plt.plot(u, stats.norm.pdf(u, 0, sd), label="normal")
for v, nombre, estilo in ((normal, "VaR normal", ":"), (historico, "VaR histórico", "-"), (monte_carlo, "VaR Monte Carlo", "--")):
    plt.axvline(v, linestyle=estilo, color="black", label=nombre)
plt.xlabel("pérdida del día (dólares)")
plt.ylabel("densidad")
plt.legend()
plt.savefig("var.png", dpi=120)
plt.show()
```

2. Córrelo.

```
# Windows
python var_acciones.py

# macOS y Linux
python3 var_acciones.py
```

**Qué observar:** el VaR es 7 057 (delta-normal), 7 967 (histórico) y 7 688 (Monte Carlo con t de 6,82 grados de libertad). El **histórico** es el más alto y el normal el más bajo: los días de pérdidas fuertes son más frecuentes de lo que dice una normal con la misma desviación (el peor, 10 009, fue el 14 de abril de 2005). La t queda en medio porque copia las colas pesadas pero suaviza los días observados. Con otra ventana de fechas las tres cifras cambian: ninguna es «el» VaR.

## La pérdida máxima: definición y modelación

El VaR es un cuantil de la pérdida. Otra pregunta es: entre los escenarios que consideramos plausibles, ¿cuál es el peor?

**Definición 18.7** (pérdida máxima). Sea $A$ un conjunto de escenarios de los factores de riesgo (la **región de confianza**, *trust region*) con $P(r\in A)=p$. La **pérdida máxima** (PM, *maximum loss*) sobre $A$ es $\operatorname{PM}_A=\sup_{r\in A}L(r)$.

Es la idea de *Maximum Loss* de Studer y Lüthi. Lo que la distingue del VaR: es un máximo sobre escenarios, da el **escenario** que la produce y depende del conjunto elegido. No es la pérdida máxima probable (PML) de las [catástrofes](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html), que es un cuantil. Con factores normales, la región natural es el elipsoide que contiene probabilidad $p$.

**Teorema 18.8** (pérdida máxima de una cartera lineal normal). Sea $r\sim N(0,\Sigma)$ con $\Sigma$ definida positiva, $L=-w^\top r$ con $w\ne0$ y $A=\{r: r^\top\Sigma^{-1}r\le c^2\}$, donde $c^2$ es el cuantil $p$ de una $\chi^2_d$ y $d$ el número de factores. Entonces $P(r\in A)=p$,

$$
\operatorname{PM}_A=c\sqrt{w^\top\Sigma w},\qquad r^\star=-\frac{c\,\Sigma w}{\sqrt{w^\top\Sigma w}}.\tag{18.4}
$$

**Demostración · [Teorema 18.8](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#tr18-pm-elipse).** Con $\Sigma=BB^\top$ y $r=Bz$, $z\sim N(0,I_d)$ y $r^\top\Sigma^{-1}r=z^\top z\sim\chi^2_d$, lo que da $P(r\in A)=p$. Ahora $L=-(B^\top w)^\top z$ con $\|z\|\le c$. Por Cauchy-Schwarz, $-(B^\top w)^\top z\le\|B^\top w\|\,\|z\|\le c\,\|B^\top w\|$, y $\|B^\top w\|^2=w^\top\Sigma w$. La igualdad se alcanza con $z^\star=-c\,B^\top w/\|B^\top w\|$, es decir, $r^\star=Bz^\star=-c\,\Sigma w/\sqrt{w^\top\Sigma w}$. $\blacksquare$

∎

En el caso, $d=2$ y $p=0{,}99$: $c=3{,}0349$, $\operatorname{PM}=3{,}0349\cdot1\,557{,}63=4\,727{,}18$. El escenario que la produce es un día de $-3{,}66\,\%$ en acciones y $-0{,}41\,\%$ en bonos. El VaR delta-normal, $2{,}3263\,\sigma_L=3\,623{,}59$, es un 23 % menor (dicho al revés, la PM es un 30 % mayor).

*Diagrama: **La elipse y el peor escenario.** La recta de pérdida igual al VaR corta la elipse; la pérdida máxima está en el punto donde la recta paralela más lejana la toca.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#18-diagrama-4))

**Corolario 18.9** (la pérdida máxima no baja del VaR). En las condiciones de [Teorema 18.8](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#tr18-pm-elipse) y para $p>1/2$, $c\ge z_p$: la PM es mayor o igual que el VaR delta-normal de nivel $p$, y $c$ crece con $d$.

**Demostración · [Corolario 18.9](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#tr18-pm-var).** Sea $Z$ normal estándar en $\mathbb R^d$ y $Z_1$ su primera coordenada. La bola $\{\|Z\|\le c\}$ está contenida en $\{Z_1\le c\}$, así que $p=P(\|Z\|\le c)\le\Phi(c)$, de donde $c\ge z_p$. Además, al agregar una coordenada, $\|Z\|^2$ solo puede crecer, de modo que su cuantil $p$ no disminuye. $\blacksquare$

∎

*Diagrama: **Más factores, región más grande.** El radio $c$ crece con la dimensión; el multiplicador del VaR no.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#18-diagrama-9))

Ese crecimiento es la crítica principal: con 50 factores $c=8{,}73$, así que la PM depende de cuántos factores se escriban, aunque la cartera solo dependa de uno.

## Comparación entre VaR y pérdida máxima, y su uso en situaciones financieras

|  | VaR | pérdida máxima |
|---|---|---|
| Qué es | un cuantil de $L$ | el peor $L$ sobre un conjunto |
| Depende de | la distribución de $L$ | el conjunto elegido $A$ |
| Da un escenario | no | sí |
| Con más factores sin exposición | no cambia | crece |
| Uso típico | límites, capital, reporte | pruebas de tensión, límites de escenario |

La cifra cambia con el **horizonte**. La regla más usada es la de la raíz cuadrada.

**Proposición 18.10** (regla de la raíz del tiempo). Si las pérdidas diarias $L_1,\dots,L_h$ son independientes, normales de media cero y varianza $\sigma^2$, entonces $\operatorname{VaR}_p(L_1+\dots+L_h)=\sqrt h\,\operatorname{VaR}_p(L_1)$.

**Demostración · [Proposición 18.10](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#tr18-raiz).** La suma es $N(0,h\sigma^2)$, de modo que su cuantil es $z_p\sigma\sqrt h$, y $z_p\sigma=\operatorname{VaR}_p(L_1)$. $\blacksquare$

∎

Con $h=10$ da $11\,458{,}80$. La regla falla si hay colas pesadas, autocorrelación o volatilidad en rachas; en los datos del caso, el cuantil histórico de las sumas de 10 días consecutivos (ventanas solapadas) es $11\,581$, frente a $13\,774$ que daría escalar el histórico de un día por $\sqrt{10}$.

Pero una cartera se puede liquidar, o romper un límite, **antes** del día $h$. Interesa el peor punto del recorrido.

**Proposición 18.11** (el peor punto del recorrido). Sean $X_1,\dots,X_h$ independientes y simétricas y $S_k=X_1+\dots+X_k$. Para todo $x$,

$$
P\Bigl(\max_{k\le h}S_k\ge x\Bigr)\le 2\,P(S_h\ge x).\tag{18.5}
$$

**Demostración · [Proposición 18.11](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#tr18-levy).** Sea $\tau$ el primer $k$ con $S_k\ge x$. El suceso $\{\tau=k\}$ depende solo de $X_1,\dots,X_k$, y $S_h-S_k$ depende solo de las posteriores; por simetría, $P(S_h-S_k\ge0)\ge1/2$. Si $\tau=k$ y $S_h-S_k\ge0$, entonces $S_h\ge S_k\ge x$. Los sucesos con distinto $k$ son disjuntos, así que

$$
P(S_h\ge x)\ge\sum_{k=1}^hP(\tau=k)\,P(S_h-S_k\ge0)\ge\tfrac12P(\tau\le h).
$$

$\blacksquare$

∎

Para pérdidas normales, igualando $2P(S_h\ge x)=1-p$ sale la cota $x=\Phi^{-1}\!\bigl(\tfrac{1+p}{2}\bigr)\sigma\sqrt h$ para el cuantil $p$ del recorrido: a 10 días, $12\,687{,}66$. Una simulación de un millón de recorridos de 10 días da 11 934: en tiempo discreto la cota es holgada. Es la versión del **principio de reflexión** del [paseo al azar](https://aaramirez.github.io/mate-procesos-estocasticos/02-paseo-al-azar.html).

> **Laboratorio interactivo: Pérdida máxima frente a VaR: míralas sobre la misma distribución y cómo cambian con el horizonte**
>
> Arranca en un día, 99 % y dos factores: VaR 3 623,59 y PM 4 727,18. **Apuesta antes**: el **peor día** es el cuantil $p$ de la mayor pérdida diaria dentro del horizonte; al pasar de 1 a 20 días, ¿se multiplica igual que el VaR? Responde con los botones para verlo. Sube el número de factores a 30 y mira qué cifra cambia.
>
> Modelo normal de media cero. El dibujo de la izquierda es siempre de un día y dos factores (los dos fondos).
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#18-lab-4

Y el **peor día** de los $h$ crece mucho menos: como los días son independientes, $P(\text{todos}\le x)=F(x)^h$ y su cuantil es $F^{-1}(p^{1/h})$, que a 10 días da $4\,811$. La pérdida máxima con el elipsoide de la suma de 10 días escala también con $\sqrt h$: $14\,949$.

| horizonte | VaR | recorrido (cota) | peor día | PM |
|---|---|---|---|---|
| 1 día | 3 624 | 4 012 | 3 624 | 4 727 |
| 5 días | 8 103 | 8 972 | 4 481 | 10 570 |
| 10 días | 11 459 | 12 688 | 4 811 | 14 949 |
| 20 días | 16 205 | 17 943 | 5 123 | 21 141 |

*Diagrama: **Cuatro preguntas sobre el mismo horizonte.** El VaR, el peor recorrido y la PM crecen como $\sqrt h$; el peor día aislado, casi nada.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#18-diagrama-8))

¿Para qué se usan? El VaR, para fijar **límites** a una mesa o a una cartera, para comparar riesgos en una misma unidad y para el capital: el capital de solvencia obligatorio de Solvencia II, el [SCR](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html) (*Solvency Capital Requirement*), es el VaR de los fondos propios al 99,5 % en un año ([artículo 101](https://www.legislation.gov.uk/eudr/2009/138/article/101)). La pérdida máxima y las **pruebas de tensión** (*stress tests*), para preguntar qué pasa en un escenario concreto, con nombre, aunque su probabilidad no se sepa. Ninguna de las dos dice cuánto se pierde **más allá**: de eso se ocupa el [*expected shortfall*](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html), el promedio de la cola.

> **En la práctica.** Los sistemas de riesgo de bancos y aseguradoras calculan el VaR cada día, con los tres métodos según la cartera, y lo comparan con lo que ocurrió (**validación retrospectiva**, *backtesting*): si las pérdidas superan el VaR mucho más del $1-p$ de los días, el modelo se revisa. En banca, el marco de riesgo de mercado del Comité de Basilea se apoya, para los modelos internos, en el [*expected shortfall*](https://www.bis.org/bcbs/publ/d457.htm). En Python se hace con NumPy, SciPy y `pandas`, como en la práctica.

## Ejercicios

**Ejercicio 18.1** ★☆☆. Calcula el VaR delta-normal al 95 % y al 99,9 % del caso.

**Pista.** $z_{0{,}95}=1{,}6449$, $z_{0{,}999}=3{,}0902$, $\sigma_L=1\,557{,}63$.

**Solución.** $1{,}6449\cdot1\,557{,}63=2\,562$ y $3{,}0902\cdot1\,557{,}63=4\,813$.

**Ejercicio 18.2** ★☆☆. El VaR diario al 99 % de una cartera es 3 624. Con la regla de la raíz, ¿cuánto es a 5 y a 20 días?

**Pista.** Multiplica por $\sqrt h$.

**Solución.** $3\,624\sqrt5=8\,103$ y $3\,624\sqrt{20}=16\,207$ (la tabla usa la cifra sin redondear, 16 205).

**Ejercicio 18.3** ★★☆. Con dos fondos de desviaciones en dólares $a$ y $b$ y correlación $\rho$, demuestra que el VaR delta-normal de la suma no supera la suma de los VaR, y di cuándo hay igualdad.

**Pista.** Compara $a^2+b^2+2\rho ab$ con $(a+b)^2$.

**Solución.** Como $\rho\le1$, $a^2+b^2+2\rho ab\le(a+b)^2$, así que $\sigma_{a+b}\le a+b$ (con $a,b\ge0$) y $z_p\sigma_{a+b}\le z_pa+z_pb$ si $p\ge1/2$. Hay igualdad si $\rho=1$ o si $a$ o $b$ es cero.

**Ejercicio 18.4** ★★☆. Demuestra que para una pérdida exponencial de media $\mu$, $\operatorname{VaR}_p=-\mu\ln(1-p)$, y calcula al 99 % con $\mu=1\,500$.

**Pista.** Resuelve $1-e^{-x/\mu}=p$.

**Solución.** $F$ es continua y estrictamente creciente en $x\ge0$, así que $\operatorname{VaR}_p=F^{-1}(p)=-\mu\ln(1-p)$. Con $p=0{,}99$, $1\,500\cdot4{,}605=6\,908$.

**Ejercicio 18.5** ★★☆. ¿Cuántos de los 1 000 días se espera que superen un VaR al 97,5 %? Si se observan 40, ¿qué harías? Calcula la desviación de ese conteo.

**Pista.** El número de excedencias es Binomial($1\,000;\,0{,}025$).

**Solución.** Se esperan 25, con desviación $\sqrt{1000\cdot0{,}025\cdot0{,}975}=4{,}94$. Observar 40 está a 3 desviaciones: el modelo subestima el riesgo (o los días no son independientes) y conviene revisarlo.

**Ejercicio 18.6** ★★☆. Para la cartera del caso, ¿qué parte en acciones $\omega$ minimiza el VaR delta-normal, con 200 000 en total y $\sigma_A=1{,}2268\,\%$, $\sigma_B=0{,}3544\,\%$, $\rho=0{,}2141$?

**Pista.** Minimiza $\omega^2\sigma_A^2+(1-\omega)^2\sigma_B^2+2\rho\,\omega(1-\omega)\sigma_A\sigma_B$.

**Solución.** La derivada se anula en $\omega^\star=\dfrac{\sigma_B^2-\rho\sigma_A\sigma_B}{\sigma_A^2+\sigma_B^2-2\rho\sigma_A\sigma_B}$. Con los datos (en %²), numerador $0{,}1256-0{,}0931=0{,}0325$ y denominador $1{,}5050+0{,}1256-0{,}1862=1{,}4444$: $\omega^\star\approx0{,}022$. Casi todo en bonos.

**Ejercicio 18.7** ★★★. Demuestra que si $(X_1,X_2)$ es elíptico, $X=\mu+R\,B\,U$ (con $U$ uniforme en el círculo, $R\ge0$ independiente y $BB^\top=\Sigma$), entonces $\operatorname{VaR}_p(-w^\top X)=-w^\top\mu+k_p\sqrt{w^\top\Sigma w}$ con $k_p$ independiente de $w$.

**Pista.** Por la simetría del círculo, $a^\top U$ tiene la misma ley que $\|a\|\,U_1$.

**Solución.** $-w^\top X=-w^\top\mu-R\,(B^\top w)^\top U$. Por invariancia a rotaciones, $(B^\top w)^\top U\overset{d}{=}\|B^\top w\|U_1$, y $-U_1\overset{d}{=}U_1$. Luego $-w^\top X\overset{d}{=}-w^\top\mu+\sqrt{w^\top\Sigma w}\,RU_1$. Por [Proposición 18.3](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#tr18-propiedades), el VaR es $-w^\top\mu+k_p\sqrt{w^\top\Sigma w}$ con $k_p=\operatorname{VaR}_p(RU_1)$.

**Ejercicio 18.8** ★★★. Demuestra que si los factores son normales y la cartera lineal, la pérdida máxima sobre la banda $\{r:|w^\top r|\le z\sqrt{w^\top\Sigma w}\}$ con $z=\Phi^{-1}\bigl(\tfrac{1+p}{2}\bigr)$ no cambia al agregar factores sin exposición. ¿Qué tiene probabilidad $p$ esa banda?

**Pista.** La variable $w^\top r$ es normal con varianza $w^\top\Sigma w$.

**Solución.** $P(|w^\top r|\le z\sigma_L)=2\Phi(z)-1=p$. En la banda, $L=-w^\top r\le z\sigma_L$, con igualdad en el borde: $\operatorname{PM}=z\sigma_L$. Un factor sin exposición tiene peso 0 y no cambia $w^\top r$. La región depende de la cartera, a diferencia del elipsoide: la PM no es única, sino relativa a la región.

## Con la IA

### Prompt para la IA: Interroga mi cifra de VaR

```
Te doy un VaR (monto, nivel, horizonte, método y ventana de datos). Haz de auditor: pregúntame, de a una, lo que falta para saber si la cifra se puede creer (supuestos sobre la distribución, independencia, cuántas excedencias se observaron, qué pasa más allá del VaR y qué escenarios no están en los datos). No inventes cifras.
```

## La idea clave

El VaR de nivel $p$ es el cuantil $p$ de la pérdida, y siempre se da con su horizonte. Con normales y cartera lineal es $z_p\sigma_L$; la simulación histórica lee el cuantil de los datos, sin modelo pero con pocos puntos en la cola; Monte Carlo lo saca de un modelo que se elige. En el caso dan 3 624, 4 356 y unos 4 100: la diferencia está en las colas. La pérdida máxima es el peor escenario de una región, depende de cómo se elige, y con factores normales es $c\,\sigma_L$, nunca menor que el VaR. Alargar el horizonte escala con $\sqrt h$ solo si se cumplen supuestos fuertes. Ninguna cifra dice cuánto se pierde cuando se supera.

*El VaR dice cuánto se puede perder en un día malo, pero no cuánto en uno peor.*

## Pruébate

### Pruébate

- **¿Qué tres datos acompañan a una cifra de VaR?**
  Respuesta: El monto, el nivel de confianza y el horizonte.
- **¿Qué supone el método delta-normal?**
  Respuesta: Factores normales y cartera lineal (o linealizada).
- **¿Por qué el VaR histórico del caso supera al normal?**
  Respuesta: Porque los datos tienen colas más pesadas que una normal.
- **¿Qué hace más simulaciones y qué no?**
  Respuesta: Reducen el error de muestreo; no corrigen un modelo equivocado.
- **¿Cuándo vale la regla de la raíz del tiempo?**
  Respuesta: Con pérdidas independientes, normales, de media cero y varianza constante.
- **¿En qué se diferencian VaR y pérdida máxima?**
  Respuesta: El VaR es un cuantil; la PM, el peor resultado dentro de un conjunto de escenarios.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la volatilidad en racimos y cómo la describe un modelo GARCH?
   Pista: busca «volatility clustering GARCH».
2. ¿Qué es la prueba de Kupiec para validar un VaR?
   Pista: busca «Kupiec proportion of failures test».
3. ¿Qué es la simulación histórica filtrada?
   Pista: busca «filtered historical simulation».
4. ¿Qué es la liquidez de mercado y por qué alarga el horizonte del VaR?
   Pista: busca «liquidity horizon».
5. ¿Qué es la delta de una opción y qué añade la gamma?
   Pista: busca «delta-gamma approximation».

## Para saber más

### Para saber más

- [Valor en riesgo (Wikipedia)](https://en.wikipedia.org/wiki/Value_at_risk) · definición, métodos y críticas, en inglés
- [Studer: Risk measurement with maximum loss](https://econpapers.repec.org/RePEc:spr:mathme:v:50:y:1999:i:1:p:121-134) · el artículo de la pérdida máxima
- [Comité de Basilea: requisitos de capital por riesgo de mercado](https://www.bis.org/bcbs/publ/d457.htm) · el marco que usa expected shortfall
- [Directiva Solvencia II, artículo 101](https://www.legislation.gov.uk/eudr/2009/138/article/101) · el VaR al 99,5 % a un año
- [SciPy: multivariate_t](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.multivariate_t.html) · la t multivariada en Python
- [NumPy: quantile](https://numpy.org/doc/stable/reference/generated/numpy.quantile.html) · las definiciones de cuantil muestral
- [Principio de reflexión (Wikipedia)](https://en.wikipedia.org/wiki/Reflection_principle_%28Wiener_process%29) · el máximo de un recorrido, en inglés
