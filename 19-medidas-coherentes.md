---
titulo: "Teoría de riesgo coherente"
curso: "Teoría del riesgo"
posicion: "Capítulo 19 de 20"
url: https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Teoría de riesgo coherente

*Mutual Ejemplo puede tener dos bonos de 100 con un 4 % de probabilidad de impago cada uno. Por separado, el valor en riesgo al 95 % de cada bono es cero. Juntos, es 100. Una medida de capital que dice que diversificar crea riesgo está pidiendo algo raro. Este capítulo escribe las propiedades que una medida razonable debe cumplir, muestra por qué el VaR no las cumple y demuestra que el expected shortfall sí, y que toda medida coherente es el peor valor esperado entre una familia de escenarios.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html.

El material de Matemática está en proceso de curado: puede tener errores.

El [cap. 18](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html) calculó el **valor en riesgo** (**VaR**, *value at risk*): un cuantil de la pérdida. Es un número útil, pero usarlo para repartir capital exige más que calcularlo: hay que preguntarse qué propiedades debe tener cualquier número que diga «esto necesita tanto dinero de respaldo». En 1999, Artzner, Delbaen, Eber y Heath contestaron con cuatro axiomas. Este capítulo los enuncia, los prueba contra las medidas que ya conoces y construye todas las que los cumplen.

En todo el capítulo, $L$ es una **pérdida** (positiva cuando se pierde dinero) y una **medida de riesgo** (*risk measure*) $\rho$ es una función que asigna a cada pérdida un número: el capital que pide.

> **Imagínalo así.** Una empresa de mudanzas cobra un depósito según el riesgo de cada carga. Si junta dos cargas en el mismo camión, el depósito total no debería subir: el camión no se vuelve más peligroso por llevar ambas. Si la regla de cálculo pidiera más por el camión lleno que por dos camiones separados, los clientes partirían sus envíos para pagar menos, sin que el riesgo real hubiera bajado.

**Observación 19.1** (El caso de Mutual Ejemplo). Mutual Ejemplo es una mutual de 500 vehículos, propiedad de sus socios; Belisario Montilla es su actuario. En el año en curso (2027) la cartera de automóvil tiene un total anual $S$ con media 75 000, y su cuantil del 99,5 % es 111 200 ([cap. 7](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html)). Además de asegurar, la mutual invierte sus reservas. Los datos son ficticios; los dos bonos de este capítulo son un ejemplo de manual, no una inversión de la mutual.

## Posiciones aceptables y conjuntos de aceptación

Antes de poner un número, conviene decidir un sí o un no: ¿la mutual puede tener esta posición sin capital adicional? Trabajamos con un número finito de estados $\omega_1,\dots,\omega_n$ (lo que puede pasar en el año), de modo que una posición es un vector $L=(L(\omega_1),\dots,L(\omega_n))$.

**Definición 19.2** (conjunto de aceptación). Un **conjunto de aceptación** (*acceptance set*) $\mathcal A$ es el conjunto de las pérdidas que se consideran aceptables. A partir de él se define

$$
\rho_{\mathcal A}(L)=\inf\{m\in\mathbb R:\ L-m\in\mathcal A\},\tag{19.1}
$$

el menor capital seguro $m$ que, restado de la pérdida en todos los estados, la vuelve aceptable. Al revés, una medida $\rho$ define $\mathcal A_\rho=\{L:\rho(L)\le 0\}$.

Restar $m$ a la pérdida es lo mismo que sumar $m$ de dinero a la posición. La medida puede ser negativa: entonces sobra capital y se puede retirar. Artzner y coautores escriben las posiciones como patrimonios finales, donde lo bueno es positivo; aquí se escriben como pérdidas, así que varios signos cambian de lugar respecto del artículo.

*Diagrama: **De una posición a su capital.** Si la pérdida ya es aceptable no se pide nada; si no, la medida de riesgo es el mínimo dinero seguro que la hace aceptable.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#19-diagrama-1))

**Proposición 19.3** (ida y vuelta). Si $\rho(L+c)=\rho(L)+c$ para toda constante $c$, entonces $\rho_{\mathcal A_\rho}=\rho$.

**Demostración · [Proposición 19.3](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#tr19-ida-vuelta).** $\rho_{\mathcal A_\rho}(L)=\inf\{m:\rho(L-m)\le 0\}=\inf\{m:\rho(L)-m\le0\}=\inf\{m: m\ge\rho(L)\}=\rho(L)$. $\blacksquare$

∎

Es decir, con esa propiedad, dar la medida o dar la lista de posiciones aceptables es lo mismo.

## Los cuatro axiomas: monotonía, invariancia por traslación, homogeneidad y subaditividad

**Definición 19.4** (medida coherente). Una medida de riesgo $\rho$ es **coherente** (*coherent risk measure*) si cumple:

- **M, monotonía** (*monotonicity*): si $L_1\le L_2$ en todos los estados, $\rho(L_1)\le\rho(L_2)$.
- **T, invariancia por traslación** (*translation invariance*): $\rho(L+c)=\rho(L)+c$ para toda constante $c$.
- **H, homogeneidad positiva** (*positive homogeneity*): $\rho(\lambda L)=\lambda\,\rho(L)$ para $\lambda\ge0$.
- **S, subaditividad** (*subadditivity*): $\rho(L_1+L_2)\le\rho(L_1)+\rho(L_2)$.

Cada uno dice algo que un supervisor o un actuario puede defender. M: si una posición pierde al menos lo mismo en todos los escenarios, no puede pedir menos capital. T: una deuda segura de 30 cuesta 30 de capital, ni más ni menos. H: duplicar la posición duplica el riesgo (se discute: una posición enorme puede ser difícil de vender, y por eso las **medidas convexas** de Föllmer y Schied reemplazan H y S por convexidad). S: fusionar no crea riesgo, y si la subaditividad fallara, una empresa bajaría su capital partiéndose en filiales.

*Diagrama: **Los cuatro axiomas.** Cada cuadro es una condición que puede fallar por separado.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#19-diagrama-3))

De M y T sale que $\rho(c)=\rho(0)+c$, y de H, $\rho(0)=0$; así $\rho(c)=c$ para una pérdida segura.

> **Laboratorio interactivo: Axiomas a prueba: elige una medida de riesgo y comprueba con carteras de ejemplo cuál de los cuatro axiomas cumple**
>
> Antes de pulsar «Comprobar», marca qué axiomas crees que cumple la medida elegida. El laboratorio evalúa cada condición con el par de carteras que escojas, sobre 20 estados igual de probables, y con 2 000 pares al azar con semilla para buscar un contraejemplo. Que un par pase no demuestra nada; que uno falle, sí refuta. ¿Qué medidas fallan la monotonía, la propiedad que parecía más obvia?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#19-lab-1

| medida | M | T | H | S |
|---|---|---|---|---|
| valor esperado $E[L]$ | sí | sí | sí | sí |
| $E[L]+k\,\sigma(L)$, con $k>0$ | no | sí | sí | sí |
| $E[L]+a\operatorname{Var}(L)$ | no | sí | no | no |
| exponencial $\frac1a\ln E[e^{aL}]$ ([cap. 3](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html)) | sí | sí | no | no |
| $\operatorname{VaR}_p$ | sí | sí | sí | no |
| $\operatorname{ES}_p$ | sí | sí | sí | sí |
| máximo $\max_\omega L(\omega)$ | sí | sí | sí | sí |

El valor esperado es coherente y aun así no sirve como capital: no cobra nada por la incertidumbre. La coherencia es un mínimo, no una garantía de prudencia. Que la desviación típica falle la monotonía se ve con $L_1$ igual a 0 o 100 con probabilidad 1/2 y $L_2=100$ seguro: $L_1\le L_2$, pero con $k=2$, $\rho(L_1)=50+2\cdot50=150>100=\rho(L_2)$.

**Teorema 19.5** (coherencia y conjuntos de aceptación). Sea $n$ finito.

1. Si $\rho$ es coherente, $\mathcal A_\rho$ es un cono convexo que contiene todas las pérdidas $L\le0$ y ninguna constante positiva.
2. Si $\mathcal A$ es un cono convexo cerrado con esas dos propiedades, $\rho_{\mathcal A}$ es coherente.

**Demostración · [Teorema 19.5](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#tr19-conjuntos).** (1) Un **cono convexo** es un conjunto cerrado por sumas y por multiplicación por $\lambda\ge0$. Si $\rho(L_1),\rho(L_2)\le0$, S da $\rho(L_1+L_2)\le0$; y H, $\rho(\lambda L)=\lambda\rho(L)\le0$. Si $L\le0$, M da $\rho(L)\le\rho(0)=0$. Una constante $c>0$ tiene $\rho(c)=c>0$.

(2) Primero, $\mathcal A$ es monótono: si $L\in\mathcal A$ y $L'\le L$, entonces $L'-L\le0$ está en $\mathcal A$ y, por la suma, $L'=L+(L'-L)\in\mathcal A$. Segundo, $\rho_{\mathcal A}$ es finita: si $m\ge\max L$, entonces $L-m\le0\in\mathcal A$; y si $L-m\in\mathcal A$ con $\min L-m=c>0$, como $c\le L-m$ la monotonía pondría la constante $c$ en $\mathcal A$, lo que no puede ser. Luego $m\ge\min L$, y como $\mathcal A$ es cerrado el ínfimo se alcanza. Ahora los axiomas. **M:** si $L_1\le L_2$ y $L_2-m\in\mathcal A$, entonces $L_1-m\le L_2-m$ está en $\mathcal A$. **T:** $L+c-m\in\mathcal A$ equivale a $L-(m-c)\in\mathcal A$. **H:** para $\lambda>0$, $L-m\in\mathcal A$ si y solo si $\lambda L-\lambda m\in\mathcal A$; para $\lambda=0$, $\rho_{\mathcal A}(0)=\inf\{m:-m\in\mathcal A\}=0$. **S:** si $L_1-m_1$ y $L_2-m_2$ están en $\mathcal A$, su suma también. $\blacksquare$

∎

## Un contraejemplo: el VaR no es subaditivo

Recordemos la definición: $\operatorname{VaR}_p(L)=\inf\{x:P(L\le x)\ge p\}$, el menor monto que la pérdida no supera con probabilidad al menos $p$.

**Proposición 19.6** (lo que sí cumple el VaR). $\operatorname{VaR}_p$ cumple M, T y H.

**Demostración · [Proposición 19.6](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#tr19-var-mth).** Si $L_1\le L_2$, el suceso $\{L_2\le x\}$ está contenido en $\{L_1\le x\}$, así que $P(L_1\le x)\ge P(L_2\le x)$: todo $x$ que sirve para $L_2$ sirve para $L_1$. Para T, $P(L+c\le x)=P(L\le x-c)$, y el conjunto de valores admisibles se desplaza en $c$. Para H con $\lambda>0$, $P(\lambda L\le x)=P(L\le x/\lambda)$, y el conjunto se escala en $\lambda$; con $\lambda=0$ la pérdida es 0 y su VaR es 0. $\blacksquare$

∎

**Teorema 19.7** (el VaR no es subaditivo). Existen pérdidas $L_1,L_2$ independientes e idénticamente distribuidas con $\operatorname{VaR}_{0,95}(L_1+L_2)>\operatorname{VaR}_{0,95}(L_1)+\operatorname{VaR}_{0,95}(L_2)$.

**Demostración · [Teorema 19.7](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#tr19-var-no-s).** Dos bonos de 100, cada uno con probabilidad de impago 0,04, independientes; $L_i=100$ si el bono $i$ impaga y 0 si no. Para uno solo, $P(L_i\le0)=0{,}96\ge0{,}95$, así que $\operatorname{VaR}_{0,95}(L_i)=0$. Para la suma, $P(L_1+L_2\le0)=0{,}96^2=0{,}9216<0{,}95$, mientras que $P(L_1+L_2\le100)=1-0{,}04^2=0{,}9984\ge0{,}95$. Así $\operatorname{VaR}_{0,95}(L_1+L_2)=100>0+0$. $\blacksquare$

∎

*Diagrama: **Los dos bonos.** Un bono impaga tan rara vez que el 95 % de los años no se pierde nada; dos bonos impagan al menos uno el 7,84 % de los años, y eso ya no cabe en el 5 % de cola.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#19-diagrama-4))

El VaR mira un solo punto de la distribución y es ciego a lo que hay más allá de él. Eso tiene una consecuencia peor que la del par de bonos: **premia la concentración**. Una sola posición grande que impaga el 4 % de las veces tiene VaR al 95 % cero; repartida en muchos bonos pequeños, deja de tenerlo. Con 100 bonos de 1 dólar e impagos independientes al 4 %, el $\operatorname{VaR}_{0,95}$ es 7, frente a 0 del bono único de 100. Un gestor que solo mire el VaR preferiría el bono único, que es exactamente la posición más peligrosa.

> **Laboratorio interactivo: Dos bonos con riesgo de impago: mira el VaR de la cartera superar la suma de los VaR individuales**
>
> Mueve la probabilidad de impago, el nivel y la dependencia entre los dos bonos. Antes de revelar, apuesta: ¿el VaR de los dos bonos juntos será mayor que la suma de los VaR de cada uno? La gráfica dibuja la función de distribución de un bono y, tras la apuesta, la de la suma, con la línea del nivel; donde la línea las corta está el VaR. ¿En qué franja de probabilidad falla la subaditividad para un nivel dado?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#19-lab-2

Cuando las pérdidas son conjuntamente normales, o en general elípticas, el VaR sí es subaditivo para $p>0{,}5$: lo demuestra el [cap. 20](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html). El problema aparece con saltos, colas muy pesadas o dependencias raras, que es justo lo que abunda en seguros y crédito.

## *Expected shortfall* y TVaR como medidas coherentes (demostración)

Si el defecto del VaR es no mirar más allá del cuantil, la cura es promediar todo lo que hay más allá.

**Definición 19.8** (expected shortfall). Sea $E|L|<\infty$ y $p\in[0,1)$. El ***expected shortfall*** (**ES**, déficit esperado) al nivel $p$ es el promedio de los cuantiles por encima de $p$:

$$
\operatorname{ES}_p(L)=\frac{1}{1-p}\int_p^1\operatorname{VaR}_u(L)\,du .\tag{19.2}
$$

Se llama también **TVaR** (*tail value at risk*) o **CVaR** (*conditional value at risk*), aunque algunos textos usan TVaR para $E[L\mid L>\operatorname{VaR}_p]$, que no es lo mismo cuando hay saltos.

*Diagrama: **El ES como altura media de la cola.** El VaR es la altura de la curva de cuantiles en 0,995; el ES es su altura media de ahí a 1. Para el total anual de Mutual Ejemplo, 111 200 frente a 116 207.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#19-diagrama-5))

La pieza que lo demuestra todo es un problema de mínimo.

**Teorema 19.9** (Rockafellar y Uryasev). Sea $0<p<1$, $q=\operatorname{VaR}_p(L)$ y, para $c\in\mathbb R$, $g_L(c)=c+\dfrac{E[(L-c)_+]}{1-p}$. Entonces

$$
\operatorname{ES}_p(L)=\min_{c\in\mathbb R}g_L(c),\tag{19.3}
$$

y el mínimo se alcanza en $c=q$.

**Demostración · [Teorema 19.9](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#tr19-ru).** Sea $Q(u)=\operatorname{VaR}_u(L)$ y $U$ uniforme en $(0,1)$. La función cuantil cumple $Q(U)\stackrel{d}{=}L$, así que $E[(L-c)_+]=\int_0^1(Q(u)-c)_+\,du$.

Para $c=q=Q(p)$: como $Q$ es creciente, $Q(u)\le q$ si $u\le p$ y $Q(u)\ge q$ si $u>p$, de modo que la integral es $\int_p^1(Q(u)-q)\,du$. Entonces $g_L(q)=q+\frac{1}{1-p}\int_p^1Q(u)\,du-q=\operatorname{ES}_p(L)$.

Para cualquier otro $c$: $(Q(u)-c)_+\ge Q(u)-c$ para $u>p$ y $(Q(u)-c)_+\ge0$ para $u\le p$. Por tanto $E[(L-c)_+]\ge\int_p^1(Q(u)-c)\,du$, y

$$
g_L(c)\ge c+\operatorname{ES}_p(L)-c=\operatorname{ES}_p(L).
$$

$\blacksquare$

∎

**Corolario 19.10** (la fórmula con átomos). Para $0<p<1$, con $q=\operatorname{VaR}_p(L)$,

$$
\operatorname{ES}_p(L)=q+\frac{E[(L-q)_+]}{1-p}=\frac{E\bigl[L\,\mathbf 1\{L>q\}\bigr]+q\,\bigl(P(L\le q)-p\bigr)}{1-p}.\tag{19.4}
$$

Si $P(L=q)=0$ y $F$ es continua en $q$, es $E[L\mid L>q]$.

**Demostración · [Corolario 19.10](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#tr19-formula).** La primera igualdad es $g_L(q)$. Para la segunda, $E[(L-q)_+]=E[L\mathbf 1\{L>q\}]-qP(L>q)$, y $q+\bigl(E[L\mathbf 1\{L>q\}]-qP(L>q)\bigr)/(1-p)$ junta los términos con $q(1-p-P(L>q))=q(P(L\le q)-p)$. Si $F$ es continua en $q$, $P(L\le q)=p$ y $P(L>q)=1-p$. $\blacksquare$

∎

El término $q\,(P(L\le q)-p)$ es la parte del salto que cae dentro de la cola: si el átomo en $q$ tiene probabilidad repartida a ambos lados del nivel $p$, solo cuenta la porción de arriba. Los dos bonos lo muestran. Para un bono y $p=0{,}95$, $q=0$, $P(L\le0)=0{,}96$, y el ES es $(100\cdot0{,}04+0\cdot0{,}01)/0{,}05=80$. La media de la pérdida cuando $L\ge q$ es $E[L\mid L\ge0]=4$ y cuando $L>q$ es 100: ninguna de las dos es el ES. Para la suma, $q=100$, $\operatorname{ES}=103{,}2$, y $E[L\mid L>q]=200$.

**Teorema 19.11** (el ES es coherente). Para cada $p\in[0,1)$, $\operatorname{ES}_p$ cumple M, T, H y S sobre las pérdidas integrables.

**Demostración · [Teorema 19.11](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#tr19-es-coherente).** Si $p=0$, $\operatorname{ES}_0(L)=\int_0^1\operatorname{VaR}_u(L)\,du=E[L]$, que es lineal y monótona: cumple los cuatro. Para $0<p<1$ se usa [(19.3)](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#eq:tr19-ru). **S:** sean $c_i=\operatorname{VaR}_p(L_i)$. Como $(a+b)_+\le a_++b_+$,

$$
(L_1+L_2-c_1-c_2)_+\le(L_1-c_1)_++(L_2-c_2)_+,
$$

de modo que $g_{L_1+L_2}(c_1+c_2)\le g_{L_1}(c_1)+g_{L_2}(c_2)$. El ES de la suma es el mínimo sobre todos los $c$, que no supera el valor en $c_1+c_2$: $\operatorname{ES}_p(L_1+L_2)\le\operatorname{ES}_p(L_1)+\operatorname{ES}_p(L_2)$.

**M:** si $L_1\le L_2$, $(L_1-c)_+\le(L_2-c)_+$, así que $g_{L_1}\le g_{L_2}$ y también sus mínimos. **T:** $g_{L+k}(c)=g_L(c-k)+k$, y el mínimo sube en $k$. **H:** para $\lambda>0$, $g_{\lambda L}(\lambda c)=\lambda g_L(c)$; para $\lambda=0$ es evidente que ambos lados son 0. $\blacksquare$

∎

Además, $\operatorname{ES}_p\ge\operatorname{VaR}_p$, $\operatorname{ES}_0=E[L]$ y $\operatorname{ES}_p$ crece con $p$. Para algunas distribuciones hay fórmula cerrada:

- **Normal** $N(\mu,\sigma^2)$: $\operatorname{ES}_p=\mu+\sigma\,\varphi(z_p)/(1-p)$. Con $p=0{,}975$, el factor es 2,338, casi el 2,326 del $\operatorname{VaR}_{0,99}$.
- **Exponencial** de media $\mu$: $\operatorname{ES}_p=\operatorname{VaR}_p+\mu$, porque la cola no tiene memoria.
- **Pareto II** $(\alpha, s)$, con $\alpha>1$: $\operatorname{ES}_p=\operatorname{VaR}_p+(s+\operatorname{VaR}_p)/(\alpha-1)$, el cuantil más el exceso medio $e(q)$ del [cap. 5](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html).

Para un solo siniestro con media 1 500, a $p=0{,}995$: la gamma de la cartera da VaR 5 573 y ES 6 412 (cociente 1,15); la Pareto de cola pesada, 16 482 y 28 971 (cociente 1,76). El ES distingue las colas donde el VaR solo mueve un punto. En el total anual de la cartera base, $\operatorname{VaR}_{0,995}=111\,200$ y $\operatorname{ES}_{0,995}=116\,207$.

Estimar el ES con una muestra de $n$ pérdidas es promediar las $n(1-p)$ peores, ponderando la fracción que corresponda si no es entero.

*Diagrama: **Del dato al ES.** Ordenar, tomar el cuantil y sumar lo que las peores exceden ese cuantil.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#19-diagrama-6))

> **Laboratorio interactivo: *Expected shortfall*: mueve el nivel y mira el promedio de la cola por encima del VaR**
>
> Elige entre el total anual de la cartera, un siniestro (gamma o Pareto) y la suma de los dos bonos. La curva es la función cuantil y el área sombreada, la cola; la línea de su altura media es el ES. La lectura compara el ES con $E[L\mid L\ge\text{VaR}]$ y $E[L\mid L>\text{VaR}]$: con una distribución continua coinciden las tres, con átomos no. ¿Cuánto se separan los cocientes ES/VaR entre la gamma y la Pareto al subir el nivel?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#19-lab-3

### Práctica (en la terminal): NumPy: VaR y *expected shortfall* al 97,5 % de dos créditos y de su suma

En la carpeta `riesgo` del [cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html), con el entorno activado, guarda el guion como `dos_creditos.py` y ejecútalo. No usa datos del curso, así que no necesitas `tr.py`.

```
# Windows
.venv\Scripts\Activate.ps1
python dos_creditos.py

# macOS y Linux
source .venv/bin/activate
python dos_creditos.py
```

```
# VaR y expected shortfall al 97,5 % de dos créditos y de su suma
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(2026)
N, p, expo, nivel = 100_000, 0.02, 100, 0.975

L1 = expo * (rng.random(N) < p)          # pérdida del crédito 1: 100 si impaga
L2 = expo * (rng.random(N) < p)          # pérdida del crédito 2, independiente
suma = L1 + L2

def var(x, nivel):
    x = np.sort(x)
    return x[int(np.ceil(nivel * len(x))) - 1]      # cuantil inferior

def es(x, nivel):
    q = var(x, nivel)
    return q + np.maximum(x - q, 0).mean() / (1 - nivel)

def media_desde_var(x, nivel):
    return x[x >= var(x, nivel)].mean()             # la que NO es el ES con átomos

print("             VaR      ES   E[L | L >= VaR]")
for nombre, x in (("crédito 1", L1), ("crédito 2", L2), ("suma", suma)):
    print(f"{nombre:10s} {var(x, nivel):5.0f} {es(x, nivel):8.2f} {media_desde_var(x, nivel):8.2f}")
print("VaR(suma) - VaR1 - VaR2 =", var(suma, nivel) - var(L1, nivel) - var(L2, nivel))
print("ES(suma)  - ES1  - ES2  =", round(es(suma, nivel) - es(L1, nivel) - es(L2, nivel), 2))
print("P(al menos un impago) =", round(float((suma > 0).mean()), 4))

niveles = np.linspace(0.90, 0.999, 300)
for nombre, f in (("VaR", var), ("ES", es)):
    plt.figure()
    plt.plot(niveles, [f(suma, a) for a in niveles], label=f"{nombre} de la suma")
    plt.plot(niveles, [f(L1, a) + f(L2, a) for a in niveles], label="suma de los individuales")
    plt.xlabel("nivel p")
    plt.legend()
    plt.savefig(f"{nombre.lower()}_dos_creditos.png", dpi=120)
plt.show()
```

1. Con la semilla 2026, la tabla da VaR 0 para cada crédito y 100 para la suma; los ES salen 81,56, 80,80 y 101,48. Los valores exactos son 80, 80 y 101,6.
2. Cambia `p` a 0,03 y luego a 0,01 y explica con $1-(1-p)^2$ por qué el VaR deja de fallar.

**Qué observar:** que el ES de la suma nunca supera la suma de los ES (aquí queda 60,88 por debajo) y que el VaR sí puede superarla (100 contra 0), mientras que $E[L\mid L\ge\text{VaR}]$ de un crédito solo vale 2, muy lejos del ES.

En los mercados, el Comité de Basilea propuso en mayo de 2012 pasar del VaR al ES para el riesgo de mercado (en 2013 publicó un segundo documento consultivo); el marco vigente pide el ES al 97,5 % a una cola para los modelos internos (MAR33). El seguro europeo, en cambio, se calibra con VaR al 99,5 % ([cap. 20](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html)).

## Teorema de representación: el máximo sobre escenarios generalizados

¿Cómo son todas las medidas coherentes? Hay una respuesta sorprendentemente simple: cada una es el peor valor esperado entre una lista de distribuciones de probabilidad, los **escenarios generalizados** (*generalized scenarios*).

**Teorema 19.12** (representación de medidas coherentes). Con $n$ estados finitos, $\rho$ es coherente si y solo si existe un conjunto $\mathcal Q$ de vectores de probabilidad $q=(q_1,\dots,q_n)$ tal que

$$
\rho(L)=\max_{q\in\mathcal Q}\ E_q[L]=\max_{q\in\mathcal Q}\sum_{i=1}^nq_i\,L(\omega_i).\tag{19.5}
$$

**Demostración · [Teorema 19.12](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#tr19-representacion).** ($\Leftarrow$) Cada $E_q$ es lineal, monótona y cumple $E_q[L+c]=E_q[L]+c$. El máximo de funciones así es monótono, invariante por traslación, homogéneo positivo y, como el máximo de una suma no supera la suma de máximos, subaditivo.

($\Rightarrow$) Fija una pérdida $L_0$ y define sobre la recta $\{tL_0\}$ el funcional $\ell(tL_0)=t\,\rho(L_0)$. Para $t\ge0$, $\ell(tL_0)=\rho(tL_0)$ por H. Para $t<0$, S y $\rho(0)=0$ dan $0\le\rho(tL_0)+\rho(-tL_0)$, o sea $\rho(tL_0)\ge-\rho(-tL_0)=-(-t)\rho(L_0)=t\rho(L_0)$. Así $\ell\le\rho$ sobre la recta. Como $\rho$ es **sublineal** (H y S), el teorema de Hahn-Banach extiende $\ell$ a un funcional lineal sobre $\mathbb R^n$ con $\ell\le\rho$ en todas partes: $\ell(L)=\sum_iq_iL_i$, y $\ell(L_0)=\rho(L_0)$.

Ahora $q$ es un vector de probabilidad. Sea $e_i$ la pérdida de 1 en el estado $i$ y 0 en los demás. Como $-e_i\le0$, M da $\rho(-e_i)\le0$, así que $-q_i=\ell(-e_i)\le0$. Además, $\sum q_i=\ell(\mathbf 1)\le\rho(1)=1$ y $-\sum q_i=\ell(-\mathbf 1)\le\rho(-1)=-1$: suman 1. Juntando los $q$ obtenidos para cada $L_0$ se forma $\mathcal Q$: cada uno cumple $E_q[L]\le\rho(L)$ para toda $L$, y para $L_0$ hay igualdad. $\blacksquare$

∎

Así, elegir una medida coherente es elegir qué distribuciones se toman en serio. Cuantas más, más prudente: agregar escenarios solo puede subir $\rho$. El ES es el caso más importante, y su familia se describe con exactitud.

**Teorema 19.13** (el ES como peor escenario). Sea $P$ la distribución de referencia y $E|L|<\infty$. Entonces

$$
\operatorname{ES}_p(L)=\max\Bigl\{E[ZL]:\ Z\ge0,\ E[Z]=1,\ Z\le\tfrac{1}{1-p}\Bigr\}.\tag{19.6}
$$

**Demostración · [Teorema 19.13](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#tr19-es-escenarios).** **Cota.** Para cualquier $c$ y cualquier $Z$ admisible,

$$
E[ZL]=c+E[Z(L-c)]\le c+E[Z(L-c)_+]\le c+\frac{E[(L-c)_+]}{1-p}=g_L(c).
$$

Tomando el mínimo en $c$, $E[ZL]\le\operatorname{ES}_p(L)$.

**Se alcanza.** Si $p=0$, $Z\le1$ y $E[Z]=1$ obligan a $Z=1$, y $E[ZL]=E[L]=\operatorname{ES}_0(L)$. Si $0<p<1$, con $q=\operatorname{VaR}_p(L)$, sea $Z=\frac{1}{1-p}$ donde $L>q$, $Z=\kappa$ donde $L=q$ y $Z=0$ donde $L<q$, con $\kappa=\frac{P(L\le q)-p}{(1-p)\,P(L=q)}$ (y $\kappa=0$ si $P(L=q)=0$, en cuyo caso $P(L\le q)=p$). Se tiene $0\le\kappa\le\frac1{1-p}$, porque $P(L<q)\le p\le P(L\le q)$. Además $E[Z]=\bigl(P(L>q)+P(L\le q)-p\bigr)/(1-p)=1$, y $E[ZL]$ es el miembro derecho de [(19.4)](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#eq:tr19-atomo). $\blacksquare$

∎

Es otra demostración de la subaditividad, porque el ES es un máximo de funcionales lineales. Leído en palabras: el ES es el peor promedio que se obtiene concentrando la probabilidad en los estados malos sin que ninguno pese más de $1/(1-p)$ veces lo que pesa en la realidad. Al relajar H aparecen las penalizaciones: la prima exponencial del [cap. 3](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html) es $\max_Q\{E_Q[L]-H(Q\mid P)/a\}$, con $H$ la entropía relativa (ejercicio 7).

*Diagrama: **Escenarios.** Cada escenario da un valor esperado; la medida de riesgo es el mayor.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#19-diagrama-7))

> **Laboratorio interactivo: Escenarios generalizados: agrega escenarios y mira la medida como el peor valor esperado entre ellos**
>
> Hay cinco estados del año, con la pérdida de dos carteras. Mueve los pesos para construir un escenario y agrégalo: la medida es el máximo de las esperanzas. Antes de agregar el escenario «estrés», apuesta qué medidas subirán: la de A, la de B o la de las dos juntas. Comprueba que $\rho(A+B)\le\rho(A)+\rho(B)$ con cualquier lista y que el botón del ES calcula exactamente el peor escenario con densidad acotada.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#19-lab-4

## Noción geométrica del riesgo y medidas basadas en cuantiles: espectrales y de distorsión

Con dos estados, una posición es un punto del plano y el conjunto de aceptación, una región. El [Teorema 19.5](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#tr19-conjuntos) dice que es un cono convexo; el de representación, que es una intersección de semiplanos $\{q\cdot L\le0\}$, uno por escenario. Medir el riesgo es geometría: cuánto hay que desplazar el punto por la diagonal $(1,1)$ hasta que entre en el cono.

*Diagrama: **El riesgo como distancia diagonal.** El punto $(35;25)$ necesita 32,5 de capital: ahí toca la frontera del primer escenario.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#19-diagrama-2))

Las curvas de nivel de $\rho$ son copias de la frontera desplazadas sobre la diagonal. La región aceptable del VaR, en cambio, puede no ser convexa. Es la unión de las regiones $\{L: L(\omega_i)\le0 \text{ para todo } i\in A\}$ sobre los conjuntos de estados $A$ con $P(A)\ge p$: cada una es convexa, pero la unión no tiene por qué serlo, y entonces mezclar dos posiciones aceptables puede sacarlas de la región.

Cuando $\rho$ depende solo de la distribución de $L$ (es **invariante en ley**, *law invariant*), se puede escribir con los cuantiles.

**Definición 19.14** (medidas espectrales y de distorsión). Una **medida espectral** (*spectral risk measure*, Acerbi, 2002) es $\rho_\phi(L)=\int_0^1\phi(u)\,\operatorname{VaR}_u(L)\,du$, con $\phi\ge0$, creciente e integral 1. Una **función de distorsión** (*distortion function*) es $g:[0,1]\to[0,1]$ creciente con $g(0)=0$ y $g(1)=1$, y para $L\ge0$ define

$$
\rho_g(L)=\int_0^\infty g\bigl(P(L>x)\bigr)\,dx .\tag{19.7}
$$

Con $g(s)=s$ se obtiene $E[L]$. Una $g$ por encima de la identidad infla la probabilidad de las pérdidas grandes: es como cobrar con una distribución más pesada. Ejemplos: el ES usa $g(s)=\min(s/(1-p),1)$; el VaR, $g(s)=\mathbf 1\{s>1-p\}$; la **transformada de riesgos proporcionales** (Wang, 1996) usa $g(s)=s^{1/\gamma}$ con $\gamma\ge1$, y la **transformada de Wang** (2000), $g(s)=\Phi\bigl(\Phi^{-1}(s)+\lambda\bigr)$.

*Diagrama: **Funciones de distorsión.** Las cóncavas suben pronto y dan más peso a la cola; la del VaR es un escalón.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#19-diagrama-8))

*Diagrama: **Pesos sobre los cuantiles.** La media pesa todo igual, el ES solo la cola, una espectral crece suavemente y el VaR apuesta todo a un punto.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#19-diagrama-9))

**Teorema 19.15** (distorsión cóncava es coherente). Si $g$ es cóncava y continua en 0, $\rho_g$ es coherente sobre las pérdidas $L\ge0$ con $\rho_g(L)<\infty$, y es una mezcla de ES.

**Demostración · [Teorema 19.15](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#tr19-distorsion-coherente).** **Un ES es una distorsión.** Sea $t\in(0,1]$ y $p=1-t$. Si $t=1$, $\int_0^\infty P(L>x)\,dx=E[L]=\operatorname{ES}_0(L)$. Si $t<1$, sea $q=\operatorname{VaR}_p(L)$. Para $x<q$, $P(L>x)\ge t$, y para $x\ge q$, $P(L>x)\le t$. Entonces

$$
\int_0^\infty\min\Bigl(\frac{P(L>x)}{t},1\Bigr)dx=q+\frac1t\int_q^\infty P(L>x)\,dx=q+\frac{E[(L-q)_+]}{t}=\operatorname{ES}_{p}(L).
$$

**$g$ lineal a trozos.** Si $g$ es cóncava con quiebres $0=t_0<t_1<\dots<t_m=1$ y pendientes $m_1\ge m_2\ge\dots\ge m_m\ge0$, entonces $g(s)=\sum_{k=1}^{m}(m_k-m_{k+1})\,t_k\,\min(s/t_k,1)$, con $m_{m+1}=0$: ambos lados valen 0 en 0, y en $(t_{j-1},t_j)$ la derivada del derecho es $\sum_{k\ge j}(m_k-m_{k+1})=m_j$. Los pesos $w_k=(m_k-m_{k+1})t_k$ son no negativos y suman $g(1)=1$. Luego $\rho_g=\sum_kw_k\operatorname{ES}_{1-t_k}$, una media de medidas coherentes, que es coherente.

**$g$ general.** Las interpoladas lineales $g_j$ de $g$ en los puntos $i2^{-j}$ son cóncavas, crecen con $j$ (por la concavidad) y convergen a $g$ en todo $[0,1]$. Por convergencia monótona, $\rho_{g_j}(L)\uparrow\rho_g(L)$ y los axiomas, que son desigualdades e igualdades, pasan al límite. $\blacksquare$

∎

Con el total anual de la cartera base (media 75 000), la transformada de riesgos proporcionales con $\gamma=1{,}1$ da 76 167 y con $\gamma=1{,}5$, 80 299; la de Wang con $\lambda=0{,}5$, 81 611; la doble potencia $g(s)=1-(1-s)^5$, 90 487; y el ES al 99 %, 112 651.

Las medidas espectrales son además **aditivas para riesgos comonótonos** (*comonotonic*), los que suben y bajan juntos, porque los cuantiles de una suma comonótona se suman (ejercicio 8): no hay rebaja por diversificación cuando no hay nada que diversificar. Kusuoka probó (2001), con condiciones técnicas sobre el espacio y la continuidad, que toda medida coherente invariante en ley es un supremo de medidas espectrales.

> **Laboratorio interactivo: Elige una función de distorsión y mira qué peso da a cada parte de la cola**
>
> Escoge una distorsión y su parámetro, sobre el total anual de la cartera o sobre un siniestro. A la izquierda se dibuja $g$ y, a la derecha, el peso que recibe cada franja de la distribución. Antes de revelar, apuesta qué parte del peso total va al 5 % peor de los casos. La lectura da $\rho_g$, el cociente frente a la media y si $g$ es cóncava; si no lo es, avisa que la medida puede no ser subaditiva.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#19-lab-5

## Riesgo en mercados incompletos (la completitud del mercado está en Finanzas cuantitativas)

Si un riesgo pudiera copiarse exactamente comprando activos, su precio sería el costo de la copia y no habría nada que discutir. Un seguro no se puede copiar: el número de choques no cotiza. El mercado es **incompleto** (*incomplete market*), y hay muchas distribuciones compatibles con la ausencia de **arbitraje** (*arbitrage*: ganar sin riesgo y sin poner dinero), no una.

**Ejemplo 19.16** (una acción y un pago de seguro). Una acción vale hoy 100 y mañana 120, 100 u 80, sin interés. Un contrato paga 0, 30 o 10 en esos tres estados. Las probabilidades que hacen de la acción un juego justo son $q=(q;\,1-2q;\,q)$ con $0\le q\le\frac12$, y el precio del contrato bajo cada una es $30(1-2q)+10q=30-50q$: cualquier valor entre 5 y 30. El precio 30 se logra guardando 30 en efectivo, que cubre los tres estados; el 5 es lo más caro que se puede armar sin pagar nunca más que el contrato: vender en corto un cuarto de acción (25) y guardar 30 en efectivo cuesta 5 y deja $0$, $5$ y $10$.

*Diagrama: **Un mercado incompleto.** La familia de probabilidades compatibles es un segmento; los precios van de 5 a 30.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#19-diagrama-10))

El extremo superior, $\sup_{q\in\mathcal M}E_q[L]$, es el costo de **superreplicar** (*superhedging*) y es una medida coherente, con $\mathcal M$ como escenarios ([Teorema 19.12](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#tr19-representacion)). Para un asegurador es demasiado caro: nadie compra cobertura al precio del peor caso. Lo que se hace es elegir una medida coherente más estrecha, que acepte algún riesgo residual; a eso apuntan las **cotas de buenos tratos** (*good-deal bounds*), que Jaschke y Küchler relacionaron con las medidas coherentes (2001). La teoría de la completitud y de la fijación de precios se estudia en [Finanzas cuantitativas](https://aaramirez.github.io/finanzas-cuantitativas/temario.html).

> **En la práctica.** El ES es la medida de los modelos internos de mercado de los bancos (Basilea) y el VaR al 99,5 % la de Solvencia II. Una aseguradora puede calcular los dos: el VaR para cumplir y el ES para decidir reaseguro, porque el ES mira la forma de la cola. La transformada de riesgos proporcionales se propuso para fijar primas por capas, donde la cola pesa más.

## Ejercicios

**Ejercicio 19.1** ★☆☆. Una pérdida vale 0 con probabilidad 0,85, 50 con 0,10 y 200 con 0,05. Calcula $\operatorname{VaR}_{0,9}$, $\operatorname{ES}_{0,9}$ y $E[L\mid L\ge\operatorname{VaR}_{0,9}]$.

**Pista.** $P(L\le50)=0{,}95$. Usa [(19.4)](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#eq:tr19-atomo).

**Solución.** $\operatorname{VaR}_{0,9}=50$. $E[(L-50)_+]=150\cdot0{,}05=7{,}5$ y $\operatorname{ES}_{0,9}=50+7{,}5/0{,}1=125$. La media desde el VaR es $(50\cdot0{,}1+200\cdot0{,}05)/0{,}15=100$: no coincide con el ES.

**Ejercicio 19.2** ★☆☆. Muestra con dos pérdidas que $E[L]+2\sigma(L)$ no es monótona.

**Pista.** Una de las dos puede ser constante.

**Solución.** $L_2=100$ seguro y $L_1$ igual a 0 o 100 con probabilidad $\frac12$. $L_1\le L_2$, pero $\rho(L_1)=50+2\cdot50=150>\rho(L_2)=100$.

**Ejercicio 19.3** ★★☆. En la suma de los dos bonos con $p=0{,}95$, escribe la densidad $Z$ del [Teorema 19.13](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#tr19-es-escenarios) y comprueba que $E[ZL]=103{,}2$.

**Pista.** $q=100$, $P(L=100)=0{,}0768$, $P(L\le100)=0{,}9984$.

**Solución.** $Z=20$ donde $L=200$ (probabilidad 0,0016) y $\kappa=(0{,}9984-0{,}95)/(0{,}05\cdot0{,}0768)=12{,}604$ donde $L=100$. $E[Z]=20\cdot0{,}0016+12{,}604\cdot0{,}0768=1$ y $E[ZL]=200\cdot0{,}032+100\cdot0{,}968=103{,}2$.

**Ejercicio 19.4** ★★☆. Con 100 bonos de 1 dólar e impagos independientes al 4 %, $\operatorname{VaR}_{0,95}=7$ y $\operatorname{ES}_{0,95}=8{,}53$; con un bono único de 100, VaR 0 y ES 80. ¿Qué cartera prefiere cada medida y por qué?

**Pista.** Compara las esperanzas: son iguales.

**Solución.** Las dos carteras tienen pérdida esperada 4. El VaR prefiere la concentrada (0 contra 7); el ES prefiere con mucho la diversificada (8,53 contra 80), porque en la concentrada el 4 % de los casos pierde todo y eso cae en la cola del 5 %.

**Ejercicio 19.5** ★★☆. Para una pérdida exponencial de media 1 500, calcula $\operatorname{VaR}_{0,99}$ y $\operatorname{ES}_{0,99}$.

**Pista.** $\operatorname{VaR}_p=\mu\ln\frac1{1-p}$.

**Solución.** $\operatorname{VaR}_{0,99}=1\,500\ln100=6\,908$ y, por la falta de memoria, $\operatorname{ES}_{0,99}=6\,908+1\,500=8\,408$.

**Ejercicio 19.6** ★★☆. Demuestra que $\operatorname{ES}_p$ es creciente en $p$ y que $\operatorname{ES}_0=E[L]$.

**Pista.** El promedio de una función creciente sobre $[p,1]$ sube al recortar el extremo izquierdo.

**Solución.** Con $Q$ creciente, sea $A(p)=\frac1{1-p}\int_p^1Q$. Para $p<p'$, $\int_p^1Q=\int_p^{p'}Q+\int_{p'}^1Q\le(p'-p)Q(p')+\int_{p'}^1Q$, y como $Q(p')\le A(p')$, queda $(1-p)A(p)\le(p'-p)A(p')+(1-p')A(p')=(1-p)A(p')$. En $p=0$, $\int_0^1Q(u)\,du=E[Q(U)]=E[L]$.

**Ejercicio 19.7** ★★★. Con $n$ estados y $p_i>0$, demuestra que $\frac1a\ln E_P[e^{aL}]=\max_q\{E_q[L]-\frac1aH(q\mid p)\}$, donde $H(q\mid p)=\sum q_i\ln(q_i/p_i)$. ¿Qué $q$ alcanza el máximo?

**Pista.** Jensen aplicado al logaritmo, sobre los $i$ con $q_i>0$.

**Solución.** $aE_q[L]-H=\sum q_i\ln\frac{p_ie^{aL_i}}{q_i}\le\ln\sum_{q_i>0}p_ie^{aL_i}\le\ln E_P[e^{aL}]$. Hay igualdad si $p_ie^{aL_i}/q_i$ es constante, es decir, $q_i=p_ie^{aL_i}/E_P[e^{aL}]$: la medida inclinada de Esscher con $h=a$ del [cap. 3](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html).

**Ejercicio 19.8** ★★★. $X$ e $Y$ son comonótonas si $X=Q_X(U)$ e $Y=Q_Y(U)$ con la misma uniforme $U$. Demuestra que toda medida espectral es aditiva sobre ellas.

**Pista.** Una función creciente y continua por la izquierda de $U$ es su propia función cuantil.

**Solución.** $X+Y=(Q_X+Q_Y)(U)$, y $Q_X+Q_Y$ es creciente y continua por la izquierda, así que es la función cuantil de $X+Y$: $\operatorname{VaR}_u(X+Y)=\operatorname{VaR}_u(X)+\operatorname{VaR}_u(Y)$. Al integrar contra $\phi$, $\rho_\phi(X+Y)=\rho_\phi(X)+\rho_\phi(Y)$.

## Con la IA

### Prompt para la IA: Ayúdame a auditar una medida de riesgo

```
Te voy a describir la regla con la que calculo el capital de una cartera. Sin decirme de entrada si es coherente, pídeme que proponga para cada axioma una prueba; si no encuentro un contraejemplo, ayúdame a construirlo o a demostrar que no existe. Luego explica qué cambiaría si usara el expected shortfall en su lugar.
```

## La idea clave

Una medida de riesgo coherente es monótona, invariante por traslación, homogénea y subaditiva; equivale a un cono de posiciones aceptables y al peor valor esperado entre varios escenarios. El VaR cumple tres axiomas y falla el cuarto con pérdidas tan sencillas como dos bonos; el ES los cumple todos, porque es un mínimo convexo, y también lo hacen las distorsiones cóncavas, que son mezclas de ES.

*Una medida de riesgo coherente premia la diversificación; el VaR no siempre lo hace.*

## Pruébate

### Pruébate

- **¿Cuáles son los cuatro axiomas?**
  Respuesta: Monotonía, invariancia por traslación, homogeneidad positiva y subaditividad.
- **¿Cuánto vale $\rho(c)$ para una pérdida segura $c$ en una medida coherente?**
  Respuesta: $c$.
- **¿Qué axioma falla el VaR?**
  Respuesta: La subaditividad.
- **¿Qué problema de mínimo calcula el ES?**
  Respuesta: $\min_c\{c+E[(L-c)_+]/(1-p)\}$, alcanzado en el VaR.
- **¿Por qué con átomos el ES no es $E[L\mid L>\operatorname{VaR}]$?**
  Respuesta: Porque solo la parte del átomo que cae en la cola de probabilidad $1-p$ debe contarse.
- **¿Qué dice el teorema de representación?**
  Respuesta: Que toda medida coherente es el máximo de esperanzas sobre un conjunto de probabilidades.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué significa que una medida de riesgo sea elicitable y por qué el ES no lo es por sí solo?
   Pista: busca «elicitability expected shortfall».
2. ¿Cómo se hace un *backtesting* de un modelo que entrega ES si solo se observan pérdidas diarias?
   Pista: busca «backtesting expected shortfall Acerbi Szekely».
3. ¿Qué es la medida de riesgo de Choquet y cómo se relaciona con las distorsiones?
   Pista: busca «Choquet integral distortion risk measure».
4. ¿Cuándo el VaR sí es subaditivo en la cola para colas pesadas?
   Pista: busca «VaR subadditivity regularly varying tail».

## Para saber más

### Para saber más

- [Artzner, Delbaen, Eber y Heath, Coherent Measures of Risk](https://people.math.ethz.ch/~delbaen/ftp/preprints/CoherentMF.pdf) · el artículo de los axiomas y de la representación (versión de autor, PDF)
- [Acerbi y Tasche, On the coherence of Expected Shortfall](https://arxiv.org/abs/cond-mat/0104295) · por qué la definición del ES con saltos importa
- [Rockafellar y Uryasev, Conditional value-at-risk for general loss distributions](https://sites.math.washington.edu/~rtr/papers/rtr179-CVaR1.pdf) · el mínimo que define el ES, en el caso general
- [Wang, Premium calculation by transforming the layer premium density](https://www.casact.org/library/astin/vol26no1/71.pdf) · la transformada de riesgos proporcionales aplicada a primas
- [Basilea, MAR33: modelos internos](https://www.bis.org/committees/bcbs/basel-framework/81333/chapter.pdf) · el ES al 97,5 % en el marco de riesgo de mercado
- [Basilea, documento consultivo de 2012](https://www.bis.org/publ/bcbs219.htm) · la propuesta de pasar del VaR al ES
- [Basilea, segundo documento consultivo, de 2013](https://www.bis.org/publ/bcbs265.htm) · la versión siguiente de la propuesta
- [Medida de riesgo coherente (Wikipedia)](https://en.wikipedia.org/wiki/Coherent_risk_measure) · resumen de los axiomas y ejemplos, en inglés
- [Riesgo financiero (temario)](https://aaramirez.github.io/mate-riesgo-financiero/temario.html) · VaR a fondo, cópulas y asignación de capital
