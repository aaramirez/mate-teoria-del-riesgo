---
titulo: "Teoría de la ruina para distribuciones con colas pesadas"
curso: "Teoría del riesgo"
posicion: "Capítulo 14 de 20"
url: https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Teoría de la ruina para distribuciones con colas pesadas

*Con la misma media, la misma prima y el mismo capital de 80 000, la mutual se arruina una vez de cada 8 700 si los siniestros son exponenciales y una de cada 20 si son Pareto. Con colas pesadas no existe el coeficiente de ajuste, la desigualdad de Lundberg desaparece y la ruina ya no decae como una exponencial sino como una potencia del capital. La causa es un solo siniestro enorme. Los datos son ficticios.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html.

El material de Matemática está en proceso de curado: puede tener errores.

El [capítulo 13](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html) terminó con una respuesta limpia: la ruina cae como $e^{-Ru}$. Esa respuesta necesita que los siniestros enormes sean tan raros que la generatriz de momentos exista. Muchas carteras reales no cumplen eso, y entonces cambian el orden de magnitud, la forma del peligro y las herramientas.

**Observación 14.1** (El caso de Mutual Ejemplo). **Mutual Ejemplo** es una mutual pequeña (ficticia) de 500 vehículos, propiedad de sus socios; **Belisario Montilla** es su actuario. Espera $\lambda=50$ siniestros al año de media $\mu=1\,500$ y cobra $90\,000$ (recargo $\theta=0{,}20$). Para este capítulo, Belisario compara tres severidades de la misma media: la gamma de la cartera base, una **exponencial** y una **Pareto II (Lomax)** con $\alpha=2{,}5$ y escala $2\,250$, de varianza finita y sesgo infinito.

> **Imagínalo así.** En una fiesta, el peso total de los invitados depende de todos: uno muy pesado apenas mueve el total. La riqueza total de los invitados es otra cosa: si entra la persona más rica del país, el total es prácticamente su riqueza. Los siniestros de colas ligeras se parecen a los pesos; los de colas pesadas, a las fortunas. Y una aseguradora con fortunas en la cartera no se arruina de a poco.

## Por qué Lundberg falla con Pareto y lognormal

El [modelo](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html) es el mismo: la reserva $U(t)=u+ct-S(t)$, con $S$ Poisson compuesta, y $\psi(u)$ la probabilidad de que alguna vez sea negativa. Lo que cambia es la severidad.

**Definición 14.2** (cola pesada). Una distribución en $[0,\infty)$ es de **cola pesada** (*heavy-tailed*) si $M_X(r)=E[e^{rX}]=\infty$ para todo $r>0$. Si $M_X(r)<\infty$ para algún $r>0$ es de cola ligera.

**Proposición 14.3** (Pareto y lognormal son pesadas). La Pareto II y la lognormal tienen $M_X(r)=\infty$ para todo $r>0$.

**Demostración · [Proposición 14.3](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#tr14-mgf).** **Pareto.** Para cualquier $x$, $M_X(r)\ge E[e^{rX}\mathbf 1\{X>x\}]\ge e^{rx}\,\bar F(x)$, con $\bar F(x)=(1+x/\sigma)^{-\alpha}$. Una exponencial crece más rápido que cualquier potencia, así que la cota tiende a $\infty$.

**Lognormal.** $X=e^{G}$ con $G$ normal de media $m$ y desviación $s$, y $M_X(r)=\int e^{re^{y}}\varphi(y)\,dy$, con $\varphi$ la densidad de $G$. El exponente del integrando es $re^{y}-(y-m)^2/(2s^2)$ (más una constante), que tiende a $\infty$ porque $e^y$ crece más rápido que $y^2$. La integral diverge. $\blacksquare$

∎

Sin generatriz no hay ecuación de Lundberg: $R$ no existe. Se podría pensar que todavía vale alguna cota exponencial más débil. No vale ninguna.

**Teorema 14.4** (no hay cota exponencial). Con severidad Pareto y $\theta>0$, para todo $a>0$ se cumple $\psi(u)\,e^{au}\to\infty$.

**Demostración · [Teorema 14.4](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#tr14-sin-cota).** Por Pollaczek-Khinchine ([cap. 13](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html)), $\psi(u)=P(Z_1+\dots+Z_K>u)$, con $P(K\ge1)=p=1/(1+\theta)$ y $Z_i$ de distribución $F_I$. Basta el primer sumando: $\psi(u)\ge p\,\bar F_I(u)$. Para la Pareto, $\bar F_I(u)=(1+u/\sigma)^{-(\alpha-1)}$ (se calcula más abajo), y $e^{au}(1+u/\sigma)^{-(\alpha-1)}\to\infty$. $\blacksquare$

∎

*Diagrama: **El mismo recargo y la misma media.** En escala logarítmica, gamma y exponencial son rectas; la Pareto se curva hacia arriba y queda órdenes de magnitud por encima. La línea discontinua es la aproximación que se construye en este capítulo.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#14-diagrama-1))

*Diagrama: **Cuatro colas de media 1 500.** La lognormal se dibuja con $\sigma=1$, una elección ilustrativa. Cerca de la media casi no se distinguen; a 30 000 dólares las diferencias son de muchos órdenes de magnitud.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#14-diagrama-2))

> **Laboratorio interactivo: Mismo recargo y misma media, severidad exponencial o Pareto: mira cómo decae la ruina con el capital en escala logarítmica**
>
> Mueve el recargo, la forma $\alpha$ de la Pareto (con la media fija en 1 500) y el capital donde leer. Las curvas exactas de exponencial y gamma se comparan con la de Pareto, calculada con la recursión de Panjer. Con $\theta=0{,}2$ y 40 000 de capital, la Pareto se arruina unas 15 veces lo que la exponencial. Antes de mover el recargo, apuesta: con $\theta=0{,}6$, ¿esa desventaja de la Pareto se achica o se agranda? ¿Se endereza su curva? ¿Y con $\alpha=5$?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#14-lab-1

> **Laboratorio interactivo: Contraejemplo: intenta calcular el coeficiente de ajuste con una Pareto y mira la generatriz de momentos crecer sin límite**
>
> Elige el monto y un valor de $r$ y **apuesta** con los botones si $E[e^{r\min(X,T)}]$, al alejar el corte $T$, se estabiliza o crece sin límite. Solo entonces aparecen la gráfica, con su orden de magnitud según $T$, y la lectura, con la raíz aparente. Prueba con la gamma. Con $r=10^{-6}$, ¿se nota la explosión antes de diez millones? ¿Qué te dice eso sobre ajustar una generatriz con pocos datos?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#14-lab-2

¿Y si se corta la cola? Un monto $\min(X,T)$ está acotado, así que su generatriz es finita y hay una raíz $R_T$. El problema es que depende de $T$ y no se estabiliza: con $T=10\,000$ es $0{,}000085$; con $50\,000$, $0{,}000044$; con un millón, $0{,}0000086$. No hay un número al que converja, salvo cero.

*Diagrama: **La raíz aparente de una Pareto cortada.** Baja hacia cero al alejar el corte; la de la gamma no depende de él una vez que el corte es grande.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#14-diagrama-3))

Que un corte arregle el problema no es solo teoría: es lo que hace un **reaseguro de exceso de pérdida por siniestro** (*per-risk excess of loss*, [cap. 11](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html)). Si la mutual retiene a lo sumo $5\,000$ de cada siniestro y, como hipótesis para comparar, el recargo sobre lo retenido sigue siendo 0,20, entonces $R=0{,}000124$ y $\psi(40\,000)\le0{,}0069$, frente al $0{,}145$ sin reaseguro.

## Distribuciones subexponenciales: el máximo domina la suma

¿Qué tienen en común las colas que rompen a Lundberg? Una propiedad de las sumas. Sean $X_1,X_2$ independientes de distribución $F$. El máximo supera $x$ con probabilidad $1-F(x)^2\sim2\bar F(x)$. La suma supera $x$ al menos con esa probabilidad. La pregunta es cuánto más.

**Definición 14.5** (distribución subexponencial). Una distribución $F$ en $[0,\infty)$ con $\bar F(x)>0$ para todo $x$ es **subexponencial** (*subexponential*) si

$$
\lim_{x\to\infty}\frac{P(X_1+X_2>x)}{P(X_1>x)}=2 .\tag{14.1}
$$

La clase la introdujo V. P. Chistyakov en 1964, estudiando procesos de ramificación. El 2 dice que la suma es grande, casi solo, cuando lo es uno de los dos.

**Teorema 14.6** (la Pareto es subexponencial). Sea $\bar F(x)=(1+x/\sigma)^{-\alpha}$ con $\alpha>0$. Entonces $F$ cumple [(14.1)](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#eq:tr14-subexp).

La idea: si la suma supera $x$, o uno de los dos es casi tan grande como $x$, o los dos son una fracción apreciable de $x$; lo segundo es mucho más raro.

**Demostración · [Teorema 14.6](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#tr14-pareto-sub).** **Por abajo.** $\{X_1+X_2>x\}\supset\{\max>x\}$, así que $P(X_1+X_2>x)\ge2\bar F(x)-\bar F(x)^2$, y el cociente tiene límite inferior al menos 2.

**Por arriba.** Fija $0<\delta<1/2$. Si $X_1+X_2>x$, ocurre alguno de: $X_1>(1-\delta)x$; $X_2>(1-\delta)x$; o $X_1>\delta x$ y $X_2>\delta x$. (Si ninguno de los dos pasa de $(1-\delta)x$, cada uno tiene que superar $\delta x$ para que la suma pase de $x$.) Por tanto

$$
P(X_1+X_2>x)\le2\bar F((1-\delta)x)+\bar F(\delta x)^2 .
$$

Para la Pareto, $\bar F(tx)/\bar F(x)\to t^{-\alpha}$. Entonces $\bar F((1-\delta)x)/\bar F(x)\to(1-\delta)^{-\alpha}$, y $\bar F(\delta x)^2/\bar F(x)=\bigl[\bar F(\delta x)/\bar F(x)\bigr]\,\bar F(\delta x)\to\delta^{-\alpha}\cdot0=0$. El límite superior del cociente es a lo sumo $2(1-\delta)^{-\alpha}$. Como $\delta$ es arbitrario, es a lo sumo 2. $\blacksquare$

∎

*Diagrama: **La demostración en un dibujo.** La zona donde la suma pasa de $x$ queda cubierta por tres franjas. La tercera, «los dos grandes», tiene probabilidad del orden de $\bar F(x)^2$.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#14-diagrama-4))

Con la mutual, el cociente vale $2{,}77$ en $x=5\,000$, $2{,}42$ en $20\,000$, $2{,}08$ en $100\,000$ y $2{,}008$ en un millón.

**Ejemplo 14.7** (la exponencial no lo es). Con media $\mu$, $X_1+X_2$ es gamma de forma 2 y $P(X_1+X_2>x)=(1+x/\mu)e^{-x/\mu}$. El cociente es $1+x/\mu\to\infty$: una suma grande es casi siempre la obra de dos sumandos medianos. En $x=20\,000$ vale $14{,}3$.

La Pareto no es la única: la lognormal, la Weibull con forma menor que 1 y la Burr también son subexponenciales; aquí no se demuestra, y la lista está en el artículo de colas pesadas de «Para saber más».

**Teorema 14.8** (n sumandos). Para la Pareto y todo $n\ge1$, $\;P(X_1+\dots+X_n>x)\sim n\,\bar F(x)\sim P(\max_iX_i>x)$.

**Demostración · [Teorema 14.8](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#tr14-n).** Por inducción, con $n=1$ trivial. Sea $T=X_1+\dots+X_{n-1}$, independiente de $X_n$, con $P(T>x)\sim(n-1)\bar F(x)$. La misma cobertura de antes da

$$
P(T+X_n>x)\le P(T>(1-\delta)x)+\bar F((1-\delta)x)+P(T>\delta x)\,\bar F(\delta x),
$$

y dividiendo entre $\bar F(x)$ el límite superior es a lo sumo $(n-1)(1-\delta)^{-\alpha}+(1-\delta)^{-\alpha}$, que tiende a $n$ con $\delta\to0$. Por abajo, $P(T+X_n>x)\ge P(T>x)+\bar F(x)-P(T>x)\bar F(x)\sim n\bar F(x)$. Y $P(\max>x)=1-F(x)^n\sim n\bar F(x)$. $\blacksquare$

∎

**Corolario 14.9** (el máximo explica la suma grande). Bajo el teorema, $P(\max_iX_i>x\mid X_1+\dots+X_n>x)\to1$.

**Demostración · [Corolario 14.9](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#tr14-max).** El suceso $\{\max>x\}$ está contenido en $\{\text{suma}>x\}$, así que la condicional es $P(\max>x)/P(\text{suma}>x)$, cociente de dos cantidades equivalentes a $n\bar F(x)$. $\blacksquare$

∎

Ojo con lo que dice: habla de las sumas **extremas**, con $n$ fijo y $x\to\infty$. En una suma típica el mayor no domina. Con $n=50$ montos, en simulación:

| parte de la suma que pone el mayor | exponencial | Pareto $\alpha=2{,}5$ |
|---|---|---|
| en todas las sumas | 9,0 % | 16,8 % |
| en el 1 % de sumas más altas | 9,0 % | 49,4 % |
| en el 0,1 % más altas | 9,0 % | 73,2 % |

Para la exponencial es exactamente $H_n/n$, con $H_n=1+\tfrac12+\dots+\tfrac1n$, y no depende de cuánto valga la suma: las proporciones de cada sumando son independientes del total.

*Diagrama: **Quién pone la suma.** Con montos exponenciales, los peores años son iguales que los demás en composición. Con Pareto, los peores años son los de un siniestro gigante.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#14-diagrama-5))

> **Laboratorio interactivo: Suma de siniestros Pareto: mira la fracción de la suma que aporta el mayor**
>
> Elige la distribución, el número $n$ de sumandos, su parámetro y qué parte de las sumas más altas mirar. El histograma compara todas las sumas con las más altas. Antes de moverlo, apuesta: con $n=200$ y Pareto, ¿el mayor pone más o menos de la cuarta parte en el 1 % peor? ¿Qué pasa con $\alpha=1{,}2$?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#14-lab-3

## La distribución de la cola integrada

La fórmula de Pollaczek-Khinchine escribe la ruina con la distribución $F_I$, de densidad $\bar F/\mu$: es $F_I$, y no $F$, la que manda. Para calcularla:

**Proposición 14.10** (la cola integrada de la Pareto y la exponencial). Si $X$ es Pareto II con $\alpha>1$ y escala $\sigma$, $F_I$ es Pareto II con forma $\alpha-1$ y la misma escala. Si $X$ es exponencial, $F_I=F$.

**Demostración · [Proposición 14.10](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#tr14-fi).** Para la Pareto, $\mu=\sigma/(\alpha-1)$ y

$$
\bar F_I(x)=\frac1\mu\int_x^\infty\Bigl(1+\frac t\sigma\Bigr)^{-\alpha}dt=\frac1\mu\cdot\frac{\sigma}{\alpha-1}\Bigl(1+\frac x\sigma\Bigr)^{-(\alpha-1)}=\Bigl(1+\frac x\sigma\Bigr)^{-(\alpha-1)} .
$$

Para la exponencial, $\bar F_I(x)=\frac1\mu\int_x^\infty e^{-t/\mu}dt=e^{-x/\mu}$. $\blacksquare$

∎

**Observación 14.11** (una cola más pesada todavía). Integrar **engorda** la cola: se pierde una potencia. Con $\alpha=2{,}5$, $F_I$ es Pareto con forma $1{,}5$ y escala $2\,250$: su media es $4\,500=E[X^2]/(2\mu)$, tres veces la de $X$, y su varianza es **infinita**. Por eso el déficit de una ruina (que desde $u=0$ tiene distribución $F_I$) puede ser mucho mayor que un siniestro típico. Si $\alpha\le2$, $E[X^2]=\infty$ y el déficit medio desde cero es infinito.

Como $F_I$ es otra Pareto, es subexponencial: el teorema anterior se le aplica con $\alpha-1=1{,}5$. La subexponencialidad que importa en la ruina es la de $F_I$.

*Diagrama: **La cola y la cola integrada.** En dos escalas logarítmicas la Pareto es una recta a la larga; integrar le resta 1 a la pendiente. En la exponencial integrar no cambia nada.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#14-diagrama-6))

## Asintótica de la probabilidad de ruina en el caso subexponencial

Falta un ingrediente técnico: controlar de una vez todas las sumas $F_I^{*n}$.

**Lema 14.12** (de Kesten). Si $G$ es subexponencial, para todo $\varepsilon>0$ hay una constante $K$ tal que, para todo $n\ge1$ y todo $x\ge0$, $\;\overline{G^{*n}}(x)\le K(1+\varepsilon)^n\,\bar G(x)$.

Se enuncia sin demostración. Dice que el factor entre la cola de la suma y la de un sumando crece a lo sumo geométricamente, con una razón tan cercana a 1 como se quiera.

**Teorema 14.13** (asintótica subexponencial). Sea $\theta>0$ y $F_I$ subexponencial. Entonces

$$
\psi(u)\sim\frac{1}{\theta}\,\bar F_I(u)\qquad(u\to\infty).\tag{14.2}
$$

El resultado es de Paul Embrechts y Noël Veraverbeke (1982). La idea: cada término de la fórmula de Pollaczek-Khinchine aporta $n$ veces la cola de un sumando, y $n$ tiene una media conocida.

**Demostración · [Teorema 14.13](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#tr14-asint).** Con $p=1/(1+\theta)$,

$$
\frac{\psi(u)}{\bar F_I(u)}=\sum_{n=1}^\infty(1-p)\,p^n\,\frac{\overline{F_I^{*n}}(u)}{\bar F_I(u)} .
$$

Cada cociente tiende a $n$ (es [Teorema 14.8](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#tr14-n) para la Pareto; en general, la definición de subexponencial). Elige $\varepsilon$ con $p(1+\varepsilon)<1$, posible porque $p<1$. Por el lema de Kesten cada término está acotado por $(1-p)K\,[p(1+\varepsilon)]^n$, que suma una serie finita. Por convergencia dominada se puede pasar el límite dentro de la serie:

$$
\lim_{u\to\infty}\frac{\psi(u)}{\bar F_I(u)}=\sum_{n=1}^\infty(1-p)\,p^n\,n=\frac{p}{1-p}=\frac1\theta .\qquad\blacksquare
$$

∎

*Diagrama: **La demostración.** Pollaczek-Khinchine, un límite por término, una cota uniforme y una serie geométrica.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#14-diagrama-7))

Para la mutual con Pareto, $\psi(u)\approx5\,(1+u/2\,250)^{-1{,}5}$: una **potencia**. A la larga, duplicar el capital divide la ruina por $2^{1{,}5}=2{,}8$, mientras que con la exponencial eleva al cuadrado el factor $e^{-u/9\,000}$. Ahora la advertencia, que es la parte más importante del teorema: es una afirmación sobre el **límite**.

| capital $u$ | $\psi(u)$ numérica | $5\,\bar F_I(u)$ | cociente | exponencial |
|---|---|---|---|---|
| 10 000 | 0,450 | 0,394 | 1,14 | 0,274 |
| 20 000 | 0,293 | 0,161 | 1,82 | 0,090 |
| 40 000 | 0,145 | 0,061 | 2,36 | 0,0098 |
| 80 000 | 0,050 | 0,023 | 2,23 | 0,00011 |
| 160 000 | 0,0134 | 0,0082 | 1,65 | $1{,}6\cdot10^{-8}$ |
| 320 000 | 0,0037 | 0,0029 | 1,27 |  |
| 1 280 000 | 0,00039 | 0,00037 | 1,06 |  |
| 5 120 000 | 0,000047 | 0,000046 | 1,01 |  |

La columna numérica sale de la recursión de Panjer con la geométrica (entre dos discretizaciones que la encierran, una por abajo y otra por arriba). Con los capitales de la mutual, la aproximación **se queda muy corta**: en 40 000, la ruina verdadera es 2,4 veces la asintótica. Que en 10 000 parezca buena es casualidad, porque el cociente viene subiendo desde $0{,}17$ en $u=0$ y pasa por 1 de camino. Hay que llegar a millones para que coincidan. Para decidir capital, se calcula $\psi$ numéricamente; la fórmula sirve para saber la **forma** de la cola.

*Diagrama: **Cuánto tarda en converger.** El cociente sube hasta cerca de 2,4 antes de bajar. La convergencia a 1 es lenta.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#14-diagrama-8))

### Práctica (en la terminal): Ruina con siniestros Pareto frente a la aproximación subexponencial

En la carpeta `riesgo` del [cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html), con el entorno activado, descarga `tr.py`:

```
# Windows
.\.venv\Scripts\Activate.ps1
curl.exe -O https://aaramirez.github.io/mate-teoria-del-riesgo/datos/tr.py

# macOS y Linux
source .venv/bin/activate
curl -O https://aaramirez.github.io/mate-teoria-del-riesgo/datos/tr.py
```

1. Guarda como `pareto_ruina.py`:

```
import numpy as np
import matplotlib.pyplot as plt
from tr import THETA, SIGMA_PARETO, ALFA_PARETO

p = 1 / (1 + THETA)                  # probabilidad de superar otra vez el récord
a_I = ALFA_PARETO - 1                # la cola integrada de la Pareto es otra Pareto

def cola_I(u):
    return (1 + u / SIGMA_PARETO) ** -a_I

# Pollaczek-Khinchine: L = suma geométrica de alturas de escalera, y ψ(u) = P(L > u)
rng = np.random.default_rng(2026)
n = 2_000_000
K = rng.geometric(1 - p, n) - 1                      # cuántos récords
Z = SIGMA_PARETO * (rng.random(K.sum()) ** (-1 / a_I) - 1)
L = np.bincount(np.repeat(np.arange(n), K), Z, minlength=n)

print("       u   simulada  subexponencial  cociente  exponente local")
us = [10_000, 20_000, 40_000, 80_000, 160_000, 320_000]
antes = None
for u in us:
    sim = (L > u).mean()
    asint = cola_I(u) / THETA
    pend = "" if antes is None else f"{np.log(sim / antes) / np.log(2):8.2f}"
    antes = sim
    print(f"{u:8d} {sim:10.5f} {asint:15.5f} {sim / asint:9.2f} {pend}")

x = np.logspace(3, 5.7, 100)
L.sort()
plt.loglog(x, 1 - np.searchsorted(L, x) / n, label="simulada")
plt.loglog(x, cola_I(x) / THETA, "--", label="F_I(u)/θ")
plt.loglog(x, np.exp(-x / 9000) / (1 + THETA), ":", label="exponencial de igual media")
plt.ylim(1e-4, 1.2)
plt.xlabel("capital inicial u")
plt.ylabel("probabilidad de ruina")
plt.legend()
plt.savefig("pareto_ruina.png", dpi=120)
plt.show()
```

2. Córrelo (tarda menos de un minuto).

```
# Windows
python pareto_ruina.py

# macOS y Linux
python3 pareto_ruina.py
```

**Qué observar:** la simulada es $0{,}44989$, $0{,}29257$, $0{,}14510$, $0{,}05051$, $0{,}01350$ y $0{,}00368$. El **exponente local** (cuánto baja $\ln\psi$ al duplicar $u$) es $-0{,}62$, $-1{,}01$, $-1{,}52$, $-1{,}90$ y $-1{,}88$: se mantiene acotado, como en una potencia, y a la larga tiende a $-1{,}5$. En una exponencial crecería en valor absoluto en proporción a $u$. En la gráfica de dos escalas logarítmicas la simulada termina casi recta y la exponencial se desploma.

> **Laboratorio interactivo: Cola integrada: mueve el capital y compara la aproximación subexponencial con la ruina simulada**
>
> El deslizador recorre $u$ de mil a un millón, en escala logarítmica. Se comparan la probabilidad numérica, la simulada con 100 000 réplicas y $\bar F_I(u)/\theta$; abajo, el cociente. ¿Desde qué capital difieren menos del 10 % y ya no vuelven a separarse? ¿Un recargo mayor acelera la convergencia? ¿Y una $\alpha$ más alta?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#14-lab-4

## Ruina por un único siniestro grande

El teorema se puede leer con un argumento de una línea, que no es una demostración pero explica de dónde sale $\bar F_I(u)/\theta$. Mientras no pasa nada raro, la reserva sigue su deriva media: en el instante $t$ vale cerca de $u+\theta\lambda\mu t$ (en la mutual, $u+15\,000\,t$). La ruina ocurre si llega un siniestro mayor que esa altura. Los siniestros mayores que $x$ llegan a razón de $\lambda\bar F(x)$ por año, así que el número esperado de «golpes mortales» es

$$
\int_0^\infty\lambda\,\bar F(u+\theta\lambda\mu t)\,dt=\frac{\lambda}{\theta\lambda\mu}\int_u^\infty\bar F(x)\,dx=\frac{\bar F_I(u)}{\theta} .\tag{14.3}
$$

Es la fórmula del teorema. A esto se le llama **principio del gran salto** (*single big jump principle*, o principio de catástrofe): el suceso raro ocurre por una sola causa extrema, no por la acumulación de muchas moderadas.

*Diagrama: **Dos maneras de arruinarse.** Con montos exponenciales y 40 000 de capital, la reserva se desgasta durante muchos siniestros y cruza el cero con un déficit pequeño. Con Pareto, la reserva sube y un solo siniestro la hunde.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#14-diagrama-9))

*Diagrama: **El gran salto.** La reserva típica es una recta. Los siniestros son puntos a la altura de su monto. La ruina requiere un punto por encima de la recta.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#14-diagrama-10))

La versión exacta del gran salto en el lenguaje de las alturas de escalera se calcula: la probabilidad de que **un solo** escalón supere $u$ es $\bar F_I(u)/(\theta+\bar F_I(u))$ (ejercicio 6). Con la Pareto, de las ruinas con $u=10\,000$, el 63 % tiene un escalón así; con 40 000, el 40 %; con 160 000, el 60 %. Con capitales enormes tiende al 100 %. En el rango práctico, buena parte de las ruinas todavía mezcla un siniestro grande con un desgaste previo.

> **En la práctica.** Que la cartera tenga cola pesada cambia la gestión. Aumentar el capital compra poco: con $\alpha=2{,}5$ y capitales muy grandes, el doble de capital apenas divide la ruina por 2,8. Lo que funciona es **cortar la cola**: reaseguro de exceso de pérdida por siniestro, límites de cobertura o exclusiones ([cap. 11](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html)). Antes hay que saber cuán pesada es la cola, y eso se estima con la teoría de valores extremos ([cap. 15](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html) y [cap. 16](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html)), porque el cuerpo de los datos casi no dice nada sobre ella ([cap. 5](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html)).

## Ejercicios

**Ejercicio 14.1** ★☆☆. Con $\alpha=2{,}5$, $\sigma=2\,250$ y $\theta=0{,}2$, calcula la aproximación $\bar F_I(u)/\theta$ en $u=100\,000$. ¿En qué $u$ vale 0,01?

**Pista.** Despeja $(1+u/2\,250)^{-1{,}5}=0{,}01\,\theta$.

**Solución.** $1+100\,000/2\,250=45{,}44$ y $5\cdot45{,}44^{-1{,}5}=5/306{,}4=0{,}0163$. Para 0,01: $(1+u/\sigma)^{-1{,}5}=0{,}002$, o sea $1+u/\sigma=0{,}002^{-2/3}=63{,}0$ y $u=139\,500$. La numérica en 100 000 es mayor que la aproximación, así que el capital real para 1 % es más.

**Ejercicio 14.2** ★☆☆. Comprueba con la definición que una distribución con $\bar F(x)=e^{-x/\mu}$ no es subexponencial y calcula el cociente en $x=30\,000$ con $\mu=1\,500$.

**Pista.** Mira [Ejemplo 14.7](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#tr14-exp-no).

**Solución.** El cociente es $1+x/\mu=1+20=21$, y tiende a infinito, no a 2.

**Ejercicio 14.3** ★★☆. Demuestra que si $\bar F(x)\sim C x^{-\alpha}$ entonces $F$ es subexponencial.

**Pista.** La demostración de [Teorema 14.6](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#tr14-pareto-sub) solo usó una propiedad de la cola.

**Solución.** Si $\bar F(x)\sim Cx^{-\alpha}$, entonces $\bar F(tx)/\bar F(x)\to t^{-\alpha}$ para todo $t>0$ y $\bar F(x)\to0$. Con eso la cota superior $2(1-\delta)^{-\alpha}$ y la inferior 2 salen igual que antes.

**Ejercicio 14.4** ★★☆. Demuestra que, para montos exponenciales, la esperanza de $\max_iX_i/\sum_iX_i$ es $H_n/n$. Usa que las proporciones $X_i/S$ son independientes de $S$.

**Pista.** Independencia: $E[\max]=E[\max/S]\cdot E[S]$. Y $E[\max]=\mu H_n$.

**Solución.** Como $\max/S$ depende solo de las proporciones, es independiente de $S$, y $E[\max]=E[(\max/S)\,S]=E[\max/S]\,n\mu$. El máximo de $n$ exponenciales es la suma de esperas independientes de medias $\mu/n,\mu/(n-1),\dots,\mu$ (por falta de memoria), así que $E[\max]=\mu H_n$. Por tanto $E[\max/S]=H_n/n$.

**Ejercicio 14.5** ★★☆. La mutual quiere reaseguro que retenga $\min(X,M)$ con $M=10\,000$. Halla la media retenida $E[\min(X,M)]$ con la Pareto.

**Pista.** $E[\min(X,M)]=\int_0^M\bar F=\mu\,F_I(M)$.

**Solución.** $\mu F_I(M)=1\,500\,\bigl(1-(1+10\,000/2\,250)^{-1{,}5}\bigr)=1\,500\,(1-0{,}0787)=1\,381{,}9$. La reaseguradora paga en promedio $118$ por siniestro.

**Ejercicio 14.6** ★★★. Demuestra que la probabilidad de que algún escalón $Z_i$ supere $u$ es $\bar F_I(u)/(\theta+\bar F_I(u))$, y deduce que su cociente con $\bar F_I(u)/\theta$ tiende a 1.

**Pista.** Dado $K=n$, la probabilidad de que ninguno supere $u$ es $F_I(u)^n$. Usa la generatriz de la geométrica.

**Solución.** $P(\max Z_i\le u)=\sum_n(1-p)p^nF_I(u)^n=\dfrac{1-p}{1-pF_I(u)}$. El complemento es $\dfrac{p\,\bar F_I}{1-p+p\,\bar F_I}$, y dividiendo entre $p$, con $(1-p)/p=\theta$, queda $\bar F_I/(\theta+\bar F_I)$. Dividido por $\bar F_I/\theta$ es $\theta/(\theta+\bar F_I)\to1$. Con el teorema, también se sigue que la fracción de ruinas con un escalón mayor que $u$ tiende a 1.

**Ejercicio 14.7** ★★★. Demuestra que si $F_I$ es subexponencial y $\theta>0$, $\psi(u)$ no puede ser $o(\bar F_I(u))$, sin usar el teorema.

**Pista.** Basta una cota inferior de la suma geométrica.

**Solución.** $\psi(u)\ge P(K\ge1,\,Z_1>u)=p\,\bar F_I(u)$. Luego $\psi/\bar F_I\ge p>0$ siempre, subexponencial o no. El teorema mejora la constante de $p$ a $p/(1-p)$.

**Ejercicio 14.8** ★★★. Si $\alpha$ pasa de 2,5 a 1,8 (misma media de 1 500), ¿cómo cambian la escala, el exponente de la ruina y la existencia de la varianza de $X$?

**Pista.** $\sigma=\mu(\alpha-1)$ y el exponente es $\alpha-1$.

**Solución.** $\sigma=1\,200$; la asintótica es $5\,(1+u/1\,200)^{-0{,}8}$, que decae mucho más despacio; y $\operatorname{Var}X=\infty$ porque $\alpha\le2$. La cola integrada ya ni siquiera tiene media, y el déficit esperado desde $u=0$ es infinito.

## Con la IA

### Prompt para la IA: Cuestiona una estimación de cola

```
Tengo una mutual de autos con 500 siniestros observados y quiero decidir si la severidad tiene cola pesada o ligera, porque de eso depende si uso el coeficiente de ajuste. Hazme preguntas sobre cómo se recogieron los datos (deducibles, límites, inflación), proponme dos gráficos que distinguirían los dos casos y explícame qué no se puede concluir con tan pocos datos. No elijas tú la distribución.
```

## La idea clave

Con colas pesadas, la ruina no llega por acumulación de siniestros sino por uno solo enorme. Si la generatriz de momentos no existe, no hay coeficiente de ajuste ni cota exponencial. En una cola subexponencial la suma grande la explica su mayor sumando, y la ruina se comporta como $\bar F_I(u)/\theta$: decae como una potencia del capital, con un exponente menor en uno que el de la cola del monto. La aproximación indica la forma, pero converge despacio; para el capital concreto hay que calcular.

*Con colas pesadas, la ruina no llega por acumulación de siniestros sino por uno solo enorme.*

## Pruébate

### Pruébate

- **¿Cuándo es pesada una cola?**
  Respuesta: Cuando $E[e^{rX}]=\infty$ para todo $r>0$.
- **¿Qué significa que una distribución sea subexponencial?**
  Respuesta: Que $P(X_1+X_2>x)/P(X>x)\to2$: la suma grande es cosa de un sumando.
- **¿Qué distribución es la cola integrada de una Pareto de forma $\alpha$?**
  Respuesta: Una Pareto de forma $\alpha-1$ con la misma escala.
- **¿Qué dice la asintótica?**
  Respuesta: $\psi(u)\sim\bar F_I(u)/\theta$.
- **¿Sirve la asintótica con 40 000 de capital?**
  Respuesta: No: se queda 2,4 veces corta.
- **¿Qué recorta la cola?**
  Respuesta: Un reaseguro de exceso de pérdida por siniestro o un límite de cobertura.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Cómo se demuestra el lema de Kesten?
   Pista: busca «Kesten's bound subexponential convolution».
2. ¿Qué son los términos de segundo orden de la asintótica subexponencial y cuánto mejoran la aproximación?
   Pista: busca «second order subexponential asymptotics ruin».
3. ¿Cómo se simula con poca varianza una probabilidad de ruina muy pequeña con colas pesadas?
   Pista: busca «Asmussen-Kroese estimator».
4. ¿Qué cambia si el interés de la reserva invertida entra en el modelo?
   Pista: busca «heavy tails ruin interest force».

## Para saber más

### Para saber más

- [Heavy-tailed distribution (Wikipedia)](https://en.wikipedia.org/wiki/Heavy-tailed_distribution) · colas pesadas, subexponenciales y el principio del gran salto, en inglés
- [Pareto distribution (Wikipedia)](https://en.wikipedia.org/wiki/Pareto_distribution) · la Pareto II o Lomax y sus parientes, en inglés
- [Ruin theory (Wikipedia)](https://en.wikipedia.org/wiki/Ruin_theory) · el modelo de ruina y sus extensiones, en inglés
- [Probabilidades avanzadas: modos de convergencia](https://aaramirez.github.io/mate-probabilidades-avanzadas/05-modos-de-convergencia.html) · los límites que usan las demostraciones
- [actuar en CRAN](https://cran.r-project.org/web/packages/actuar/index.html) · distribuciones de severidad y agregadas en R
