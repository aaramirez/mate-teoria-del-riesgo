---
titulo: "El problema de la ruina y el modelo de Cramér-Lundberg"
curso: "Teoría del riesgo"
posicion: "Capítulo 13 de 20"
url: https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# El problema de la ruina y el modelo de Cramér-Lundberg

*La mutual empieza el año con 20 000 dólares de capital, cobra 90 000 en primas y paga siniestros que llegan cuando quieren. ¿Con qué probabilidad se queda algún día sin dinero? El modelo de Cramér-Lundberg contesta 0,0414, demuestra que la respuesta nunca pasa de una exponencial que cae con el capital, explica por qué sin recargo la ruina es segura y muestra cuánto se deja a deber cuando ocurre. Los datos son ficticios.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html.

El material de Matemática está en proceso de curado: puede tener errores.

Hasta ahora el riesgo se medía a un año: cuánto puede sumar el total $S$ y con qué probabilidad supera la prima. Pero una mutual no se liquida cada diciembre. El dinero que sobra un año queda para el siguiente, y lo que importa es si, en algún momento del camino, la caja se vacía. Ese es el **problema de la ruina** (*ruin problem*), y tiene una teoría exacta.

**Observación 13.1** (El caso de Mutual Ejemplo). **Mutual Ejemplo** es una mutual pequeña (ficticia) de 500 vehículos, propiedad de sus socios; **Belisario Montilla** es su actuario. Espera $\lambda=50$ siniestros al año, con montos gamma de forma 2 y escala 750 (media $\mu=1\,500$), cobra $c=90\,000$ al año (recargo $\theta=0{,}20$) y tiene un capital inicial de $u=20\,000$. La «severidad exponencial» de comparación tiene la misma media.

> **Imagínalo así.** Piensa en un tanque de agua con una llave que lo llena a ritmo constante y un desagüe que alguien abre a golpes, sin aviso, sacando de una vez una cantidad distinta cada vez. Si la llave apenas compensa lo que sale en promedio, el nivel sube y baja sin rumbo y tarde o temprano toca fondo. Si la llave da un poco más, el tanque tiende a llenarse, y el peligro está casi todo al principio, cuando hay poca agua.

## El proceso de excedente con llegadas de Poisson (el proceso de Poisson está en Procesos estocásticos)

Los siniestros llegan en instantes $T_1<T_2<\cdots$ de un **proceso de Poisson** (*Poisson process*) de tasa $\lambda$: las esperas $W_i=T_i-T_{i-1}$ son independientes y exponenciales de media $1/\lambda$, y el número $N(t)$ de siniestros hasta $t$ es Poisson de media $\lambda t$. Se demuestra en [el proceso de Poisson](https://aaramirez.github.io/mate-procesos-estocasticos/03-proceso-de-poisson.html), y el total pagado es el [proceso de Poisson compuesto](https://aaramirez.github.io/mate-procesos-estocasticos/04-poisson-compuesto-y-no-homogeneo.html).

**Definición 13.2** (proceso de excedente). Sean $u\ge0$ el capital inicial, $c>0$ la prima que entra por unidad de tiempo y $X_1,X_2,\dots$ montos positivos, independientes, de distribución común $F$ con media finita $\mu$, independientes del proceso de Poisson. El **proceso de excedente** (*surplus process*, también reserva) es

$$
U(t)=u+ct-S(t),\qquad S(t)=\sum_{i=1}^{N(t)}X_i .\tag{13.1}
$$

Se llama **modelo de Cramér-Lundberg** (*Cramér-Lundberg model*) o modelo clásico de riesgo.

La trayectoria es un diente de sierra: sube en línea recta con pendiente $c$ y cae de golpe $X_i$ en cada siniestro. Filip Lundberg lo introdujo en su tesis de 1903 y Harald Cramér lo retomó y lo desarrolló con rigor en la década de 1930.

*Diagrama: **Anatomía de una trayectoria.** La reserva parte de $u=20\,000$, sube a razón de la prima y cae en cada siniestro. Cuando cruza cero ocurre la ruina en el instante $T$; lo que queda bajo cero es el déficit.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#13-diagrama-1))

El modelo supone mucho: que la prima es constante, que no hay intereses ni gastos, que las llegadas no tienen estaciones y que un siniestro no provoca otro. Aun así deja ver la relación entre capital, recargo y forma de las pérdidas.

Hay una observación que convierte el problema en uno más simple. Entre dos siniestros la reserva **sube**, así que solo puede volverse negativa en el instante de un siniestro. Justo después del siniestro $n$,

$$
U(T_n)=u-\sum_{i=1}^{n}Y_i,\qquad Y_i=X_i-cW_i .\tag{13.2}
$$

Las $Y_i$ son independientes e idénticamente distribuidas: es un [paseo al azar](https://aaramirez.github.io/mate-procesos-estocasticos/02-paseo-al-azar.html), con $E[Y]=\mu-c/\lambda$.

*Diagrama: **Del tiempo continuo al paseo al azar.** Basta mirar la reserva en los siniestros. La pérdida neta acumulada $S_n=Y_1+\dots+Y_n$ es un paseo al azar y la ruina ocurre si su máximo supera $u$.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#13-diagrama-2))

> **Laboratorio interactivo: Trayectorias del excedente: mueve el capital inicial y el recargo y mira cuántas se arruinan**
>
> Elige $u$, $\theta$ y el tipo de monto. El dibujo muestra 40 trayectorias de cinco años (las que caen bajo cero se pintan aparte) y la lectura cuenta las ruinas en 2 000 trayectorias con semilla, junto a la probabilidad exacta sin plazo. Arranca en el caso de la mutual. Antes de moverlo, apuesta: ¿qué baja más la ruina, duplicar el capital a 40 000 o duplicar el recargo a 0,40?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#13-lab-1

## Probabilidad de ruina y la condición de beneficio neto

**Definición 13.3** (probabilidad de ruina). El **instante de ruina** (*time of ruin*) es $\tau=\inf\{t>0:U(t)<0\}$, con $\inf\emptyset=\infty$. La **probabilidad de ruina** (*ruin probability*) sin plazo y con plazo $t$ son

$$
\psi(u)=P(\tau<\infty\mid U(0)=u),\qquad\psi(u,t)=P(\tau\le t\mid U(0)=u).\tag{13.3}
$$

Se suele escribir la prima como $c=(1+\theta)\lambda\mu$, con $\theta$ el recargo relativo. Entonces $E[Y]=-\theta\mu$: con la cartera base, en cada siniestro la reserva gana en promedio $\theta\mu=300$ dólares, y $c-\lambda\mu=15\,000$ al año. La **condición de beneficio neto** (*net profit condition*) es $c>\lambda\mu$, es decir, $\theta>0$. Sin ella no hay nada que calcular:

**Teorema 13.4** (sin beneficio neto la ruina es segura). Si $c<\lambda\mu$, entonces $\psi(u)=1$ para todo $u\ge0$; si $c=\lambda\mu$ y además $E[X^2]<\infty$, también (la hipótesis de varianza finita solo acorta la demostración: un paseo de media cero que no sea constante oscila también sin ella). Si $c>\lambda\mu$, el máximo $\sup_nS_n$ es finito con probabilidad 1 y $\psi(u)\to0$ cuando $u\to\infty$.

La idea: con deriva a favor de las pérdidas o nula, el paseo $S_n$ sube por encima de cualquier nivel. Con deriva en contra, se va a $-\infty$ y solo puede haber subido hasta un máximo finito.

**Demostración · [Teorema 13.4](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#tr13-neto).** **Caso $\theta<0$.** Por la ley fuerte de los grandes números ([modos de convergencia](https://aaramirez.github.io/mate-probabilidades-avanzadas/05-modos-de-convergencia.html)), $S_n/n\to E[Y]=-\theta\mu>0$ con probabilidad 1, luego $S_n\to\infty$ y supera $u$.

**Caso $\theta=0$.** Aquí $E[Y]=0$ y $\sigma^2=\operatorname{Var}Y=\operatorname{Var}X+c^2/\lambda^2$ es positiva y finita. Fija $K>0$ y sea $A_n=\{S_n>K\sigma\sqrt n\}$. Por el teorema central del límite, $P(A_n)\to1-\Phi(K)>0$. Como $P(\limsup A_n)\ge\limsup P(A_n)$, el suceso $B=\{A_n\text{ ocurre para infinitos }n\}$ tiene probabilidad positiva. Ahora bien, $B$ no cambia si se permutan un número finito de las $Y_i$, porque a partir de cierto $n$ la suma $S_n$ no se entera. Por la **ley 0-1 de Hewitt-Savage** (*Hewitt-Savage zero-one law*), un suceso así, con variables independientes e idénticamente distribuidas, tiene probabilidad 0 o 1. Luego $P(B)=1$: con seguridad $S_n$ supera $K\sigma\sqrt n$ infinitas veces, y en particular supera $u$.

**Caso $\theta>0$.** $S_n/n\to-\theta\mu<0$, así que $S_n\to-\infty$ y $\sup_nS_n$ es el máximo de un número finito de términos positivos, finito. Entonces $\psi(u)=P(\sup_nS_n>u)\to0$. $\blacksquare$

∎

Con la **prima pura** ($\theta=0$), que el [cap. 3](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html) dejó como sospechosa, la ruina es segura aunque el capital sea de un millón. Lo que el teorema no dice es cuánto tarda. En una simulación de 100 000 carteras que parten de 20 000 se arruina el 12,8 % en 1 año, el 47,6 % en 5, el 71,8 % en 20 y el 85,7 % en 80. Las oscilaciones crecen como $\sqrt t$, despacio. Con un recargo negativo todo es más rápido.

*Diagrama: **Tres regímenes.** Las mismas llegadas y montos con $\theta=-0{,}1$, $0$ y $0{,}2$. Con recargo negativo la reserva baja; con cero se abre como un abanico; con 0,2 la mayoría sube y el riesgo queda al comienzo.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#13-diagrama-3))

> **Laboratorio interactivo: Condición de beneficio neto: baja el recargo a cero y mira todas las trayectorias arruinarse tarde o temprano**
>
> El laboratorio sigue 800 carteras durante 200 años y dibuja la fracción que ya quebró según el tiempo, en escala logarítmica. Sin recargo y con 20 000 de capital, cerca del 72 % quiebra en 20 años. Antes de tocar nada, apuesta: con el doble de capital, ¿esa fracción baja a la mitad o se queda bastante por encima? Pon $u=40\,000$ y pulsa «Bajar el recargo a cero». Después mueve $\theta$ a valores negativos y positivos: ¿cuál es la forma de la curva en cada régimen y dónde se detiene?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#13-lab-2

## El coeficiente de ajuste

Con $\theta>0$, ¿cuánto vale $\psi(u)$? La llave es un número que mide, en unidades de $1/\text{dólar}$, cuán segura es la combinación de prima y pérdidas. Sea $M_X(r)=E[e^{rX}]$ la **generatriz de momentos** (*moment generating function*) del monto.

**Definición 13.5** (coeficiente de ajuste). El **coeficiente de ajuste** (*adjustment coefficient*) o exponente de Lundberg es el número $R>0$ que cumple la **ecuación de Lundberg**

$$
\lambda\bigl(M_X(r)-1\bigr)=cr,\qquad\text{es decir,}\qquad M_X(r)=1+(1+\theta)\mu r .\tag{13.4}
$$

Equivale a $E[e^{rY}]=1$, porque $E[e^{-rcW}]=\lambda/(\lambda+cr)$ y así $E[e^{rY}]=\lambda M_X(r)/(\lambda+cr)$.

**Proposición 13.6** (existencia, unicidad y una cota). Sea $r_\infty=\sup\{r:M_X(r)<\infty\}>0$, supón que $M_X(r)\to\infty$ cuando $r\uparrow r_\infty$ (con $r_\infty$ finito o infinito) y $\theta>0$. Entonces existe un único $R\in(0,r_\infty)$ que cumple [(13.4)](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#eq:tr13-lundberg), y además $R\le 2\theta\mu/E[X^2]$.

**Demostración · [Proposición 13.6](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#tr13-existe).** Sea $h(r)=\lambda(M_X(r)-1)-cr$. Es $h(0)=0$, $h'(0)=\lambda\mu-c<0$ y $h''(r)=\lambda E[X^2e^{rX}]>0$: $h$ es estrictamente convexa, empieza bajando y, por ser convexa, cruza el cero a lo sumo una vez más.

Falta ver que $h\to\infty$. Si $r_\infty<\infty$ es porque $M_X\to\infty$ y $cr$ queda acotado. Si $r_\infty=\infty$, como $X>0$ hay $\delta>0$ con $P(X>\delta)=p>0$, así que $M_X(r)\ge pe^{r\delta}$, que crece más rápido que cualquier recta. En ambos casos $h$ se vuelve positiva y, por continuidad, hay una raíz.

**La cota.** Para $x\ge0$, $e^{rx}\ge1+rx+r^2x^2/2$. Tomando esperanza en $r=R$: $1+(1+\theta)\mu R=M_X(R)\ge1+\mu R+R^2E[X^2]/2$, de donde $\theta\mu\ge RE[X^2]/2$. $\blacksquare$

∎

**Ejemplo 13.7** (el coeficiente de la mutual). Para la gamma, $M_X(r)=(1-750r)^{-2}$ con $r<1/750$. Con $x=750r$ la ecuación es $(1+2{,}4x)(1-x)^2=1$, o sea $x\,(2{,}4x^2-3{,}8x+0{,}4)=0$. La raíz positiva menor que 1 es $x=(3{,}8-\sqrt{10{,}6})/4{,}8$, y

$$
R=\frac{3{,}8-\sqrt{10{,}6}}{3\,600}=0{,}000151177 .
$$

La cota $2\theta\mu/E[X^2]$ es $600/3\,375\,000=0{,}000177778$. Con severidad exponencial, $M_X(r)=1/(1-1\,500r)$ y $R=\theta/((1+\theta)\mu)=1/9\,000=0{,}000111111$: la misma media con más dispersión da un $R$ menor.

Ese $0{,}000151177$ ya apareció. En el [cap. 3](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html) era la aversión $a$ con la que la **prima exponencial** del total del año iguala los 90 000. No es casualidad: la prima exponencial de $S$ es $\frac1a\ln E[e^{aS}]=\lambda(M_X(a)-1)/a$, y pedir que valga $c$ es la ecuación [(13.4)](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#eq:tr13-lundberg). El coeficiente de ajuste es la aversión al riesgo que hace justo el precio que ya se cobra.

*Diagrama: **La ecuación de Lundberg como cruce.** La generatriz $M(r)$ sale de 1 con pendiente $\mu$, menor que la de la recta $(1+\theta)\mu$, y como es convexa la vuelve a cruzar una vez: en $R$.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#13-diagrama-4))

*Diagrama: **El recargo compra $R$.** El coeficiente crece con $\theta$: en $\theta=0$ es cero. La gamma, menos variable que la exponencial, tiene $R$ mayor, y la cota $2\theta\mu/E[X^2]$ es buena para recargos pequeños.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#13-diagrama-5))

> **Laboratorio interactivo: El coeficiente de ajuste: mira la raíz de la ecuación de Lundberg como cruce de dos curvas y muévela con el recargo**
>
> Mueve $\theta$ y mira la recta abrirse y $R$ correr a la derecha. El tercer deslizador prueba un $r$ cualquiera y dice el signo de $h(r)$. Cambia el monto a exponencial o fijo: con la misma media, ¿cuál tiene el $R$ más grande y por qué? Con $\theta=0$, ¿qué pasa con la raíz?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#13-lab-3

## La desigualdad de Lundberg por martingalas (demostración)

Lundberg no calculó $\psi(u)$: la acotó. Su cota es la herramienta más citada de la teoría.

**Teorema 13.8** (desigualdad de Lundberg). Si $\theta>0$ y $R$ existe, para todo $u\ge0$

$$
\psi(u)\le e^{-Ru}.\tag{13.5}
$$

La idea: con $E[e^{RY}]=1$, la cantidad $e^{RS_n}$ no sube ni baja en promedio. Empieza en 1, y en los caminos que se arruinan vale más que $e^{Ru}$; no puede haber muchos.

**Demostración · [Teorema 13.8](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#tr13-cota).** Sea $Z_n=e^{RS_n}$, con $S_n=Y_1+\dots+Y_n$ y $Z_0=1$. Como $Y_{n+1}$ es independiente del pasado y $E[e^{RY}]=1$,

$$
E[Z_{n+1}\mid Y_1,\dots,Y_n]=Z_n\,E[e^{RY_{n+1}}]=Z_n,
$$

así que $(Z_n)$ es una [martingala](https://aaramirez.github.io/mate-procesos-estocasticos/10-martingalas.html). Sea $\sigma=\min\{n:S_n>u\}$, el número del siniestro que arruina; es un tiempo de parada. Para $n$ fijo, $\sigma\wedge n$ está acotado y el teorema de parada opcional da $E[Z_{\sigma\wedge n}]=1$. Como $Z\ge0$,

$$
1\ge E\bigl[Z_\sigma\,\mathbf 1\{\sigma\le n\}\bigr]\ge e^{Ru}\,P(\sigma\le n),
$$

porque en la ruina $S_\sigma>u$. Al hacer $n\to\infty$, $P(\sigma\le n)\uparrow\psi(u)$. $\blacksquare$

∎

En tiempo continuo la misma idea dice que $e^{-RU(t)}$ es una martingala, porque $E\bigl[e^{-R(U(t+s)-U(t))}\bigr]=e^{-Rcs+\lambda s(M_X(R)-1)}=1$.

*Diagrama: **La demostración en cinco pasos.** Elegir $R$, ver que $e^{RS_n}$ es martingala, detener en la ruina, tirar la parte sin ruina y pasar al límite.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#13-diagrama-6))

La demostración deja además una fórmula exacta, que dice cuánto se pierde al acotar.

**Corolario 13.9** (la ruina y el déficit). Sea $D=-U(\tau)$ el déficit en la ruina. Entonces

$$
\psi(u)=\frac{e^{-Ru}}{E\bigl[e^{RD}\mid\tau<\infty\bigr]}.\tag{13.6}
$$

**Demostración · [Corolario 13.9](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#tr13-identidad).** De $E[Z_{\sigma\wedge n}]=1$ sale $1=E[Z_\sigma\mathbf 1\{\sigma\le n\}]+E[Z_n\mathbf 1\{\sigma>n\}]$. En el segundo término $S_n\le u$, así que $Z_n\le e^{Ru}$ está acotada, y como $S_n\to-\infty$, $Z_n\to0$: por convergencia dominada el término se anula. Queda $1=E[e^{RS_\sigma}\mathbf 1\{\sigma<\infty\}]$. En la ruina $S_\sigma=u+D$, de modo que $1=e^{Ru}\,\psi(u)\,E[e^{RD}\mid\tau<\infty]$. $\blacksquare$

∎

Como $D>0$, el denominador es mayor que 1, y la desigualdad es siempre estricta. Con los datos de la mutual:

| capital $u$ | 0 | 10 000 | 20 000 | 40 000 |
|---|---|---|---|---|
| cota $e^{-Ru}$ | 1 | 0,2205 | 0,0486 | 0,0024 |
| $\psi(u)$ exacta | 0,8333 | 0,1878 | 0,0414 | 0,0020 |

La cota sobra un 17 % en todo el tramo de la derecha. Sirve al revés: para asegurar $\psi(u)\le0{,}5\,\%$ basta con $u=\ln 200/R=35\,047$, y el capital exacto es 33 986.

### Práctica (en la terminal): El coeficiente de ajuste con brentq y la ruina por simulación

En la carpeta `riesgo` del [cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html), con el entorno activado, descarga `tr.py`:

```
# Windows
.\.venv\Scripts\Activate.ps1
curl.exe -O https://aaramirez.github.io/mate-teoria-del-riesgo/datos/tr.py

# macOS y Linux
source .venv/bin/activate
curl -O https://aaramirez.github.io/mate-teoria-del-riesgo/datos/tr.py
```

1. Guarda como `ruina.py`:

```
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import brentq
from tr import LAMBDA, MEDIA_X, FORMA, ESCALA, THETA, PRIMA

def M(r):                      # generatriz de momentos de la gamma
    return (1 - ESCALA * r) ** -FORMA

def lundberg(r):               # su raíz positiva es el coeficiente de ajuste
    return LAMBDA * (M(r) - 1) - PRIMA * r

R = brentq(lundberg, 1e-6, 0.999 / ESCALA)
print(f"R = {R:.9f}")

# ψ(u) por simulación: la ruina solo puede ocurrir cuando llega un siniestro
rng = np.random.default_rng(2026)
n_rep, n_sin = 20_000, 3_000          # 3 000 siniestros son unos 60 años
maximo = np.empty(n_rep)              # máximo de (pagos − primas) en cada trayectoria
for ini in range(0, n_rep, 2_000):
    W = rng.exponential(1 / LAMBDA, (2_000, n_sin))     # tiempos entre siniestros
    X = rng.gamma(FORMA, ESCALA, (2_000, n_sin))        # montos
    maximo[ini:ini + 2_000] = np.cumsum(X - PRIMA * W, axis=1).max(axis=1)

print("      u    simulada   exacta    cota e^(-Ru)")
us = [0, 5_000, 10_000, 20_000, 30_000, 40_000]
for u in us:
    exacta = 0.851792 * np.exp(-0.000151177 * u) - 0.018459 * np.exp(-0.00195993 * u)
    print(f"{u:7d} {(maximo > u).mean():10.4f} {exacta:9.4f} {np.exp(-R * u):10.4f}")

x = np.linspace(0, 40_000, 200)
plt.semilogy(x, [(maximo > v).mean() for v in x], label="simulada")
plt.semilogy(x, np.exp(-R * x), "--", label="cota de Lundberg")
plt.xlabel("capital inicial u")
plt.ylabel("probabilidad de ruina")
plt.legend()
plt.savefig("ruina.png", dpi=120)
plt.show()
```

2. Córrelo (tarda unos segundos).

```
# Windows
python ruina.py

# macOS y Linux
python3 ruina.py
```

**Qué observar:** `R = 0.000151177`, y en cada capital la simulación queda bajo la cota: $0{,}8317$ frente a 1 en $u=0$, $0{,}1863$ frente a $0{,}2205$ en 10 000, $0{,}0420$ frente a $0{,}0486$ en 20 000 y $0{,}0023$ frente a $0{,}0024$ en 40 000. En la cola hay pocas ruinas (46 de 20 000 en 40 000) y el ruido puede tapar el margen: la desigualdad habla de la probabilidad, no de una muestra.

> **Laboratorio interactivo: Compara la probabilidad de ruina simulada con la cota de Lundberg**
>
> Elige $\theta$, el monto, el número de trayectorias y el capital donde leer. Las tres curvas, en escala logarítmica, son la simulada, la exacta y la cota. Con 500 trayectorias, ¿la simulada supera alguna vez la cota? ¿Qué pasa con la razón exacta/cota al mover $u$? ¿Con cuánto recargo la ruina en 20 000 baja del 1 %?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#13-lab-4

## Siniestros exponenciales: la probabilidad de ruina exacta

Con montos exponenciales todo se calcula, porque el déficit tiene una distribución muy simple.

**Teorema 13.10** (ruina con montos exponenciales). Si $X$ es exponencial de media $\mu$ y $\theta>0$,

$$
\psi(u)=\frac{1}{1+\theta}\exp\!\left(-\frac{\theta\,u}{(1+\theta)\mu}\right).\tag{13.7}
$$

**Demostración · [Teorema 13.10](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#tr13-expo).** Mira el siniestro que arruina. Justo antes, la reserva vale $v\ge0$, y el monto cumple $X>v$; el déficit es $D=X-v$. La exponencial **no tiene memoria**: $P(X-v>y\mid X>v)=e^{-y/\mu}$, sea cual sea $v$. Luego, dada la ruina, $D$ es exponencial de media $\mu$, y $E[e^{RD}]=1/(1-\mu R)$. Con $R=\theta/((1+\theta)\mu)$ es $1-\mu R=1/(1+\theta)$, así que el denominador de [(13.6)](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#eq:tr13-identidad) vale $1+\theta$. $\blacksquare$

∎

Con $\theta=0{,}2$ es $\psi(u)=0{,}8333\,e^{-u/9\,000}$: 0,2743 en 10 000, 0,0903 en 20 000 y 0,0098 en 40 000, unas 2,2 veces más que con la gamma en 20 000. Ese factor es el precio de una dispersión mayor con la misma media.

**Ejemplo 13.11** (la gamma de la mutual, en forma cerrada). Con montos gamma de forma 2 también hay fórmula, con dos exponenciales:

$$
\psi(u)=0{,}851792\,e^{-0{,}000151177\,u}-0{,}018459\,e^{-0{,}00195993\,u}.\tag{13.8}
$$

El primer exponente es $R$. El segundo es la otra raíz de $2{,}4x^2-3{,}8x+0{,}4=0$ dividida entre 750: está fuera del dominio de $M_X$, pero aparece en la solución. La segunda exponencial se apaga pronto, y por eso $\psi(u)/e^{-Ru}$ se estabiliza en $0{,}8518$. En $u=0$ las dos suman $0{,}8333=1/1{,}2$.

Se obtiene con la transformada de Laplace de la fórmula de la sección siguiente (ejercicio 7). Que, en general, $\psi(u)$ se comporte como $C\,e^{-Ru}$ para $u$ grande es la **aproximación de Cramér-Lundberg** (*Cramér-Lundberg approximation*).

*Diagrama: **Exacta y cota, en escala logarítmica.** Las dos severidades dan casi rectas, con pendiente $-R$, por debajo de su cota. A más capital, más distancia en proporción entre la gamma y la exponencial.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#13-diagrama-7))

## La fórmula de Pollaczek-Khinchine y el déficit en la ruina

Para montos generales no hay fórmula cerrada, pero sí una representación que sirve para calcular y para demostrar. Se apoya en la **distribución de cola integrada** (*integrated tail distribution*, también de equilibrio), de densidad $\bar F(y)/\mu$:

$$
F_I(x)=\frac1\mu\int_0^x\bar F(y)\,dy,\qquad\bar F=1-F.\tag{13.9}
$$

Es una distribución porque $\int_0^\infty\bar F=\mu$.

**Teorema 13.12** (el déficit partiendo de cero). Si $\theta>0$, para todo $y\ge0$

$$
P(\tau<\infty,\ D>y\mid U(0)=0)=\frac{\lambda}{c}\int_y^\infty\bar F(x)\,dx=\frac{\bar F_I(y)}{1+\theta}.\tag{13.10}
$$

En particular $\psi(0)=1/(1+\theta)$, y dado que hay ruina, el déficit tiene distribución $F_I$.

La idea: escribir una ecuación para la probabilidad $G(u,y)$ de arruinarse con déficit mayor que $y$, según el primer siniestro, y evaluarla en los extremos $u=0$ y $u=\infty$.

**Demostración · [Teorema 13.12](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#tr13-deficit).** Condicionando en el instante $t$ y el monto del primer siniestro, con $s=u+ct$ la reserva justo antes,

$$
G(u,y)=\frac{\lambda}{c}\,e^{\lambda u/c}\int_u^\infty e^{-\lambda s/c}\left[\int_0^sG(s-x,y)\,dF(x)+\bar F(s+y)\right]ds.
$$

El primer término es el caso en que el siniestro no arruina y se sigue desde $s-x$; el segundo, el que arruina con déficit mayor que $y$. Así $G$ es absolutamente continua en $u$ y, derivando,

$$
\frac{\partial G}{\partial u}=\frac\lambda c\left[G(u,y)-\int_0^uG(u-x,y)\,dF(x)-\bar F(u+y)\right].
$$

Se integra de 0 a $z$. Por Fubini, $\int_0^z\!\int_0^uG(u-x)\,dF(x)\,du=\int_0^zG(v)F(z-v)\,dv$, de modo que las dos primeras integrales dan $\int_0^zG(v)\bar F(z-v)\,dv$. Queda

$$
G(z,y)=G(0,y)+\frac\lambda c\left[\int_0^zG(z-x,y)\,\bar F(x)\,dx-\int_y^{y+z}\bar F(x)\,dx\right].
$$

Se hace $z\to\infty$. $G(z,y)\le\psi(z)\to0$ por [Teorema 13.4](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#tr13-neto); la primera integral también tiende a 0 por convergencia dominada, porque $\bar F$ es integrable y $G(z-x,y)\to0$. Por tanto $0=G(0,y)-\frac\lambda c\int_y^\infty\bar F$. $\blacksquare$

∎

**Observación 13.13** (ψ(0) solo depende del recargo). $\psi(0)=1/(1+\theta)$ vale para **cualquier** severidad de media finita: exponencial, gamma o Pareto. Con $\theta=0{,}2$, sin capital la mutual se arruina 5 de cada 6 veces. La forma de la distribución decide cómo baja $\psi$ al crecer $u$, no dónde empieza.

Ahora se encadenan las veces que la reserva alcanza un mínimo nuevo. En términos de la pérdida neta $S(t)-ct$, cada vez que supera su récord anterior hay una **altura de escalera** (*ladder height*).

**Teorema 13.14** (fórmula de Pollaczek-Khinchine). Si $\theta>0$ y $p=1/(1+\theta)$, entonces $\psi(u)=P(L>u)$ con $L=Z_1+\dots+Z_K$, donde $K$ es geométrica, $P(K=n)=(1-p)p^n$, y las $Z_i$ son independientes, de distribución $F_I$ e independientes de $K$. Es decir,

$$
\psi(u)=(1-p)\sum_{n=1}^\infty p^n\,\overline{F_I^{*n}}(u).\tag{13.11}
$$

**Demostración · [Teorema 13.14](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#tr13-pk).** Sea $L=\sup_{t\ge0}(S(t)-ct)$, finito por [Teorema 13.4](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#tr13-neto); la ruina ocurre justo si $L>u$. Desde el inicio, la pérdida neta supera 0 con probabilidad $\psi(0)=p$, y por [(13.10)](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#eq:tr13-def0) la cantidad en que lo supera la primera vez, $Z_1$, tiene distribución $F_I$. Ese instante es un tiempo de parada (es un instante de siniestro), y las esperas y los montos posteriores son independientes del pasado e iguales en distribución a los originales: el proceso vuelve a empezar desde el nuevo récord. Por tanto cada récord es seguido de otro con probabilidad $p$, independientemente de la historia, y el exceso tiene de nuevo distribución $F_I$. El número de récords es geométrico y $L$ es la suma de las alturas. $\blacksquare$

∎

La fórmula la publicó Felix Pollaczek en 1930 para colas de espera, y Aleksandr Khinchin la reescribió en términos de probabilidades en 1932: es la misma matemática. Para calcular basta discretizar $F_I$ y usar la recursión de Panjer del [cap. 7](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html) con la geométrica, o simular $L$. Con la exponencial, $F_I=F$ y la suma geométrica de exponenciales da de nuevo [(13.7)](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#eq:tr13-expo) (ejercicio 4).

*Diagrama: **Las alturas de escalera.** La pérdida neta $S(t)-ct$, sus récords (línea discontinua) y los saltos $Z_i$ con que los bate. $L$ es la suma de todos.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#13-diagrama-8))

El déficit es cuánto se le queda debiendo la mutual a quien reclamó. Partiendo de 0 su distribución es $F_I$, de media $E[X^2]/(2\mu)$: **1 125** dólares para la gamma, 1 500 para la exponencial. Cuando $u$ crece, la distribución del déficit cambia poco a poco hasta un límite. Para la gamma, el monto es la suma de dos fases exponenciales y el déficit es una mezcla de «quedan dos fases» (gamma de forma 2) y «queda una» (exponencial): pesos $\tfrac12$ y $\tfrac12$ con $u=0$, y 32 % y 68 % con $u$ grande, con media 990.

*Diagrama: **La densidad del déficit.** Con $u=0$ es $\bar F/\mu$. Con capital grande se parece más a la exponencial. El monto de un siniestro queda a la derecha de ambas.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#13-diagrama-9))

> **Laboratorio interactivo: Déficit en la ruina: mira la distribución de cuánto queda bajo cero en el momento de la ruina**
>
> El laboratorio simula 20 000 trayectorias con la semilla dada y guarda el déficit de las que se arruinan; la curva es $\bar F(y)/\mu$. Con el monto fijo de 1 500 y $u=0$, el déficit es uniforme entre 0 y 1 500, con media 750. Antes de moverlo, apuesta: con ese monto fijo y $u=20\,000$, ¿el déficit medio sigue en 750, sube o baja? Compara también $u=0$ con $u=20\,000$ para la gamma y la exponencial.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#13-lab-5

## El modelo a tiempo discreto

Las cuentas no se cierran en cada siniestro: la mutual presenta un balance **anual**. El **modelo a tiempo discreto** (*discrete-time risk model*) mira la reserva al final de cada año:

$$
U_n=u+nc-(S_1+\dots+S_n),\qquad\tilde\psi(u)=P(U_n<0\ \text{para algún }n\ge1),\tag{13.12}
$$

con $S_k$ el total del año $k$, independientes e iguales. Vale un coeficiente de ajuste análogo, el $\tilde R>0$ con $E[e^{\tilde R(S_1-c)}]=1$, y la misma demostración da $\tilde\psi(u)\le e^{-\tilde Ru}$. Para la Poisson compuesta, $\ln E[e^{rS_1}]=\lambda(M_X(r)-1)$, y $\tilde R$ es exactamente el $R$ de antes.

Mirar solo al cierre pierde ruinas: una reserva puede ser negativa en marzo y positiva en diciembre. Con $u=20\,000$, la simulación de 200 000 historias de 100 años da $\tilde\psi=0{,}0123$, frente a $\psi=0{,}0414$: unas siete de cada diez ruinas no se ven en los balances. Sin capital la diferencia es todavía mayor, $0{,}157$ frente a $0{,}833$. En un solo año, $P(S_1>110\,000)=0{,}0062$ (la cifra del [cap. 3](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html)) y $\psi(u,1)$, con la reserva mirada en todo momento, 0,023.

*Diagrama: **Lo que no se ve en el balance.** La reserva cae bajo cero a mitad del segundo año y se recupera antes del cierre. En tiempo continuo es ruina; el modelo anual no la registra.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#13-diagrama-10))

**Observación 13.15** (si el total anual fuera normal). Si $S_1$ es normal de media $m$ y varianza $s^2$, $E[e^{r(S_1-c)}]=1$ da $\tilde R=2(c-m)/s^2$. Con $m=75\,000$ y $s^2=168\,750\,000$ son $0{,}000177778$, la cota $2\theta\mu/E[X^2]$ de arriba: la normal cree que la mutual es más segura de lo que es, porque recorta la cola derecha.

> **En la práctica.** Los reguladores no piden $\psi(u)$ sin plazo. La directiva europea de **Solvencia II** fija el capital de solvencia obligatorio como el valor en riesgo al 99,5 % de los fondos propios a **un año** (cap. 12 y cap. 20). La teoría de la ruina sigue sirviendo dentro de la empresa: para comparar programas de reaseguro por el $R$ que dejan, para entender qué hace el recargo a largo plazo y como base de los modelos de colas y de crédito que usan la misma ecuación. En R, el paquete `actuar` trae `adjCoef()` para el coeficiente de ajuste y `ruin()` para $\psi$ con montos y esperas de tipo fase.

## Ejercicios

**Ejercicio 13.1** ★☆☆. La mutual sube el recargo a $\theta=0{,}30$. Con montos exponenciales, halla $R$ y $\psi(20\,000)$ y compáralos con $\theta=0{,}20$.

**Pista.** $R=\theta/((1+\theta)\mu)$.

**Solución.** $R=0{,}3/(1{,}3\cdot1\,500)=0{,}000153846$ y $\psi(20\,000)=\frac1{1{,}3}e^{-3{,}0769}=0{,}769\cdot0{,}0461=0{,}0355$, frente a 0,0903. Con 10 puntos más de recargo la ruina baja a menos de la mitad.

**Ejercicio 13.2** ★☆☆. ¿Cuánto capital hace falta para que la cota de Lundberg garantice $\psi(u)\le1\,\%$ con montos gamma? ¿Y el capital exacto?

**Pista.** Despeja $u$ de $e^{-Ru}=0{,}01$ y usa que para $u$ grande $\psi\approx0{,}851792\,e^{-Ru}$.

**Solución.** $u=\ln100/R=30\,462$. Exacto: $0{,}851792\,e^{-Ru}=0{,}01$ da $u=\ln85{,}18/R=29\,401$. La cota pide unos 1 060 dólares de más.

**Ejercicio 13.3** ★★☆. Demuestra que, con $\theta>0$, la prima exponencial del total anual con aversión $a$ es menor que $c$ si, y solo si, $a<R$.

**Pista.** La prima es $\lambda(M_X(a)-1)/a$, y $h(a)=\lambda(M_X(a)-1)-ca$ es convexa con $h(0)=0=h(R)$.

**Solución.** $\pi_a<c$ equivale a $h(a)<0$ (multiplica por $a>0$). Por [Proposición 13.6](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#tr13-existe), $h$ es estrictamente convexa y sus únicos ceros son 0 y $R$: es negativa exactamente en $(0,R)$ y positiva después.

**Ejercicio 13.4** ★★☆. Comprueba la fórmula de Pollaczek-Khinchine en el caso exponencial: con $Z_i$ exponenciales de media $\mu$ y $K$ geométrica, calcula $P(L>u)$.

**Pista.** Usa la generatriz: $E[e^{-sL}]=(1-p)/(1-p\,E[e^{-sZ}])$.

**Solución.** $E[e^{-sZ}]=1/(1+\mu s)$ y $E[e^{-sL}]=\dfrac{(1-p)(1+\mu s)}{\mu s+1-p}=(1-p)+p\,\dfrac{1-p}{\mu s+1-p}$. Es un átomo en 0 de masa $1-p$ más, con peso $p$, una exponencial de tasa $(1-p)/\mu$. Luego $P(L>u)=p\,e^{-(1-p)u/\mu}$, con $p=1/(1+\theta)$ y $1-p=\theta/(1+\theta)$: es [(13.7)](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#eq:tr13-expo).

**Ejercicio 13.5** ★★☆. Calcula la media de $F_I$ y demuestra que es $E[X^2]/(2\mu)$. ¿Cuánto vale para montos fijos de 1 500?

**Pista.** $\int_0^\infty x\,\bar F(x)\,dx=E\bigl[\int_0^Xx\,dx\bigr]$.

**Solución.** La media de $F_I$ es $\frac1\mu\int_0^\infty x\bar F(x)\,dx$, y por Fubini $\int_0^\infty x\,P(X>x)\,dx=E[X^2/2]$. Con monto fijo, $E[X^2]=\mu^2$ y la media es $\mu/2=750$: el déficit desde 0 es uniforme en $[0;1\,500]$.

**Ejercicio 13.6** ★★★. Demuestra que si todas las pérdidas y la prima se multiplican por $k>0$, $\psi(ku)$ no cambia y $R$ se divide entre $k$. ¿Qué pasa si se duplica $\lambda$ y $c$?

**Pista.** Para la segunda parte, cambia el reloj.

**Solución.** El proceso escalado es $kU(t)$, que se vuelve negativo cuando lo hace $U(t)$, así que la probabilidad desde $ku$ es $\psi(u)$; y $M_{kX}(r/k)=M_X(r)$, así que la raíz es $R/k$. Con $\lambda'=2\lambda$ y $c'=2c$ el proceso es $U(2t)$: las ruinas sin plazo son las mismas y $R$ no cambia. Solo ocurren antes.

**Ejercicio 13.7** ★★★. Obtén [(13.8)](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#eq:tr13-gamma). Con $k=1/750$ y $x=s/k$, halla $\int_0^\infty e^{-su}\psi(u)\,du=(1-E[e^{-sL}])/s$.

**Pista.** $F_I$ es la mezcla a partes iguales de una exponencial y una gamma de forma 2, las dos de tasa $k$: $E[e^{-sZ}]=(2+x)/(2(1+x)^2)$.

**Solución.** $\bar F(y)/\mu=e^{-ky}(1+ky)/1\,500$, y de ahí la mezcla. Sustituyendo $p=5/6$ en $(1-E e^{-sL})/s=p(1-f)/(s(1-pf))$ con $f=E e^{-sZ}$ queda $\frac1k\cdot\dfrac{5(2x+3)}{12x^2+19x+2}$. El denominador tiene raíces $x_{1,2}=(-19\pm\sqrt{265})/24=-0{,}113382;\ -1{,}469951$. En fracciones parciales, $\sum_iA_i/(x-x_i)$ con $A_i=5(2x_i+3)/(24x_i+19)$, es decir, $0{,}851792$ y $-0{,}018459$. Como $\frac1k\cdot\frac1{x-x_i}=\frac1{s-kx_i}$ es la transformada de $e^{kx_iu}$, queda la fórmula, y $-kx_1=R$.

**Ejercicio 13.8** ★★★. Demuestra que $\tilde\psi(u)\le\psi(u)$ y da un ejemplo de trayectoria en que la diferencia se ve.

**Pista.** Compara los sucesos, no las probabilidades.

**Solución.** Si $U_n<0$ para algún entero $n$, entonces $U(t)<0$ para $t=n$, así que $\tau\le n<\infty$: el suceso de $\tilde\psi$ está contenido en el de $\psi$. La desigualdad es estricta porque hay trayectorias con probabilidad positiva como la del diagrama 10: un siniestro grande en marzo y primas suficientes antes de diciembre.

## Con la IA

### Prompt para la IA: Rompe el modelo

```
Tengo el modelo de Cramér-Lundberg con llegadas de Poisson, montos independientes y prima constante. Proponme una situación real de una mutual de autos que viole cada supuesto, una por una, y para cada una dime si la desigualdad de Lundberg todavía vale, si hay que cambiar R o si deja de existir. No me des la respuesta antes de que yo intente.
```

## La idea clave

Con colas ligeras, la probabilidad de ruina decae exponencialmente con el capital inicial. La reserva de la mutual es un paseo al azar con deriva: sin recargo la ruina es segura, y con recargo $\psi(0)=1/(1+\theta)$ para cualquier severidad. Lo que decide cómo baja $\psi$ con el capital es el coeficiente de ajuste $R$, la raíz de la ecuación de Lundberg, que es a la vez la aversión al riesgo que hace justa la prima que se cobra. Lundberg dice $\psi(u)\le e^{-Ru}$; la fórmula de Pollaczek-Khinchine escribe $\psi$ como la cola de una suma geométrica de alturas de escalera.

*Con colas ligeras, la probabilidad de ruina decae exponencialmente con el capital inicial.*

## Pruébate

### Pruébate

- **¿Cuándo es segura la ruina?**
  Respuesta: Cuando $c\le\lambda\mu$, es decir, $\theta\le0$ (con varianza finita).
- **¿Qué es el coeficiente de ajuste?**
  Respuesta: La raíz positiva de $\lambda(M_X(r)-1)=cr$.
- **¿Qué dice la desigualdad de Lundberg?**
  Respuesta: $\psi(u)\le e^{-Ru}$.
- **¿De qué depende $\psi(0)$?**
  Respuesta: Solo del recargo: $1/(1+\theta)$.
- **¿Qué distribución tiene el déficit si $u=0$?**
  Respuesta: La cola integrada $F_I$, de densidad $\bar F/\mu$.
- **¿Por qué el modelo anual da menos ruina?**
  Respuesta: No ve los cruces que se recuperan antes del cierre.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la función de Gerber-Shiu y qué reúne en una sola expresión?
   Pista: busca «Gerber-Shiu expected discounted penalty function».
2. ¿Qué pasa con la ruina si la mutual invierte su reserva en activos con riesgo?
   Pista: busca «ruin probability risky investments».
3. ¿Cuál es la ruina si la prima que sobra de cierto nivel se reparte como dividendo?
   Pista: busca «dividend barrier strategy ruin».
4. ¿Cómo cambian las cosas si las llegadas no son de Poisson?
   Pista: busca «Sparre Andersen model».

## Para saber más

### Para saber más

- [Procesos estocásticos: el proceso de Poisson](https://aaramirez.github.io/mate-procesos-estocasticos/03-proceso-de-poisson.html) · las llegadas del modelo
- [Procesos estocásticos: martingalas](https://aaramirez.github.io/mate-procesos-estocasticos/10-martingalas.html) · parada opcional, la herramienta de la desigualdad
- [Ruin theory (Wikipedia)](https://en.wikipedia.org/wiki/Ruin_theory) · el modelo, su historia y sus variantes, en inglés
- [Pollaczek-Khinchine formula (Wikipedia)](https://en.wikipedia.org/wiki/Pollaczek%E2%80%93Khinchine_formula) · la fórmula en colas de espera y en ruina, en inglés
- [Hewitt-Savage zero-one law (Wikipedia)](https://en.wikipedia.org/wiki/Hewitt%E2%80%93Savage_zero%E2%80%93one_law) · los sucesos permutables, en inglés
- [Solvencia II, artículo 101 de la directiva 2009/138/CE](https://www.legislation.gov.uk/eudr/2009/138/article/101) · la definición del capital de solvencia obligatorio, en inglés
- [actuar en CRAN](https://cran.r-project.org/web/packages/actuar/index.html) · coeficiente de ajuste y ruina en R
