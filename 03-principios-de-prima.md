---
titulo: "Principios de cálculo de primas"
curso: "Teoría del riesgo"
posicion: "Capítulo 03 de 20"
url: https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Principios de cálculo de primas

*Una mutual que cobra exactamente lo que espera pagar (75 000 al año) pierde casi la mitad de los años y, a la larga, se arruina. Con un 20 % de recargo cobra 90 000 y solo el 12,6 % de los años la prima no alcanza. El capítulo define las reglas que convierten una distribución de pérdida en un precio (valor esperado, varianza, desviación estándar, utilidad cero, exponencial y Esscher), demuestra sus propiedades y enseña, con contraejemplos, cuáles se rompen y por qué eso decide cuál usar. Los datos son ficticios.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html.

El material de Matemática está en proceso de curado: puede tener errores.

En los dos primeros capítulos, Eloísa Prado decidía: sabía cuánto estaba dispuesta a pagar por asegurar su auto. Ahora el problema es del otro lado. La mutual conoce la distribución de lo que va a pagar y tiene que ponerle un precio antes de saber qué va a pasar. Ese precio se calcula con una **regla**, y la regla se elige: distintas reglas dan distintos precios para la misma pérdida, y algunas tienen consecuencias que nadie aceptaría.

**Observación 3.1** (el caso de Mutual Ejemplo). **Mutual Ejemplo** es una mutual pequeña (ficticia) de 500 vehículos, propiedad de sus socios; **Belisario Montilla** es su único actuario y **Eloísa Prado**, una socia. El número de siniestros al año es Poisson de media 50 y cada monto es una gamma de forma 2 y escala 750, con media 1 500 dólares. La pérdida esperada del año es 75 000.

> **Imagínalo así.** Un comerciante que vende paraguas a precio de costo recupera, en promedio, lo que gasta. Pero el promedio no paga las cuentas de un mes malo: basta una racha de ventas flojas para quedarse sin caja. Cobrar un margen no es solo ganar: es tener con qué aguantar la variación. La prima de un seguro es igual, con la diferencia de que el «costo» de lo vendido se conoce después de venderlo.

## Prima pura y por qué no basta: con ella la ruina es segura (se demuestra en el capítulo 13)

Sea $X\ge0$ la pérdida que cubre un contrato. La **prima pura** (*pure premium*, *net premium*) es su valor esperado, $E[X]$: lo que se paga en promedio. Una **prima** (*premium*) es el precio $\pi$ que se cobra, y una regla que asigna un precio a cada distribución de pérdida se llama **principio de cálculo de primas** (*premium principle*).

**Definición 3.2** (principio de prima). Un principio de prima es una función $H$ que a cada variable de pérdida $X$ de una clase dada (las de cierto momento finito) le asigna un número $\pi[X]=H[X]\in[0,\infty]$ que depende **solo de la distribución** de $X$. La diferencia $\pi[X]-E[X]$ es el **recargo de seguridad** (*safety loading*) y $\theta=\pi[X]/E[X]-1$, el recargo relativo.

Que dependa solo de la distribución es un supuesto fuerte: dos pólizas con la misma distribución cuestan lo mismo, aunque una sea de una persona rica y otra de una pobre, y aunque una pérdida esté correlacionada con lo demás que tiene la aseguradora y la otra no.

*Diagrama: **De la pérdida al precio.** El principio $H$ recibe una distribución y devuelve un número. El precio se descompone en la prima pura $E[X]$ más un recargo; las cinco familias de reglas del capítulo se diferencian en cómo calculan el recargo.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#03-diagrama-1))

¿Por qué no cobrar $E[X]$? La **ley de los grandes números** (*law of large numbers*) dice que el promedio de muchas pérdidas independientes se acerca a $E[X]$, y de ahí podría parecer que la prima pura basta. El error está en que la mutual no vive del promedio: vive de una **reserva** (*surplus*, el dinero disponible) que sube con las primas y baja con los pagos, y que no puede bajar de cero.

$$
U(t)=u+ct-S(t),\tag{3.1}
$$

donde $u=20\,000$ es el capital inicial, $c=(1+\theta)\lambda\mu$ la prima anual, $S(t)$ el total pagado hasta $t$, $\lambda=50$ y $\mu=1\,500$. Con $\theta=0$ la diferencia $ct-S(t)$ tiene media cero: es un **paseo al azar sin deriva** (*driftless random walk*, ver [Procesos estocásticos](https://aaramirez.github.io/mate-procesos-estocasticos/02-paseo-al-azar.html)) cuyas oscilaciones crecen sin límite, y tarde o temprano una de ellas supera cualquier capital. La **ruina** (*ruin*, que la reserva baje de cero) es segura, con la demostración en el [cap. 13](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html).

*Diagrama: **Con prima pura, la reserva se pierde tarde o temprano.** Ocho carteras simuladas (semilla 2026) durante 20 años desde 20 000 de capital. Con $\theta=0$ (izquierda) las trayectorias se abren como un abanico centrado en el capital inicial y varias cruzan el cero. Con $\theta=0{,}20$ (derecha) la deriva de 15 000 al año las empuja hacia arriba: la ruina sigue siendo posible, pero ya solo al principio.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#03-diagrama-2))

Una simulación de 100 000 carteras (la del [cap. 13](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html)) muestra la diferencia: con $\theta=0$, se arruina el 12,8 % en 1 año, el 47,6 % en 5, el 71,8 % en 20 y el 85,7 % en 80. Con $\theta=0{,}20$ se arruina el 2,3 % en 1 año y entre el 4,14 % y el 4,18 % en los horizontes de 5 a 80 años, que es prácticamente la probabilidad de ruina exacta, 0,0414, del cap. 13. Con otra semilla las cifras varían en las décimas.

## Recargo de seguridad

La pregunta práctica no es si recargar, sino cuánto. Un criterio a un año: fijar $\theta$ para que la prima alcance con probabilidad alta, $P(S>(1+\theta)E[S])\le\varepsilon$, donde $S$ es el total del año.

**Proposición 3.3** (recargo para un nivel de insuficiencia). Si $S$ es aproximadamente normal, el recargo que deja $P(S>(1+\theta)E[S])=\varepsilon$ es $\theta=z_{1-\varepsilon}\,\sigma_S/E[S]$. Con $S$ **Poisson compuesta** (*compound Poisson*: la suma de un número Poisson de montos independientes), $\theta=z_{1-\varepsilon}\sqrt{E[X^2]}\big/(\mu\sqrt{\lambda})$, que decrece como $1/\sqrt{\lambda}$.

**Demostración · [Proposición 3.3](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#tr03-recargo).** $P(S>(1+\theta)E[S])=P\bigl((S-E[S])/\sigma_S>\theta E[S]/\sigma_S\bigr)$. Con la aproximación normal es $1-\Phi(\theta E[S]/\sigma_S)$; igualando a $\varepsilon$ resulta $\theta E[S]/\sigma_S=z_{1-\varepsilon}$. Para la Poisson compuesta, $E[S]=\lambda\mu$ y $\operatorname{Var}S=\lambda E[X^2]$ (se demuestra en el [cap. 7](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html)), así que $\sigma_S/E[S]=\sqrt{E[X^2]}/(\mu\sqrt\lambda)$. $\blacksquare$

∎

Con la cartera base, $\sigma_S=12\,990{,}38$ y $\sigma_S/E[S]=0{,}1732$. Para $\varepsilon=5\,\%$ la normal pide $\theta=0{,}285$; el cálculo exacto (con la **recursión de Panjer** (*Panjer recursion*, que calcula la distribución exacta de $S$ valor a valor) del [cap. 7](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html)) pide $0{,}296$, porque la cola de $S$ es algo más pesada que la normal. Para $\varepsilon=1\,\%$ son $0{,}403$ y $0{,}431$. Con el recargo de la mutual, $0{,}20$, la prima de 90 000 no alcanza con probabilidad $0{,}126$; con la prima y los 20 000 de capital juntos (110 000), $0{,}0062$.

*Diagrama: **Dónde cae la prima.** La densidad del total anual $S$ de la cartera base. La prima pura (verde, 75 000) está en el centro: casi la mitad de los años ($0{,}484$) lo pagado la supera. La prima de 90 000 deja a la derecha la cola sombreada de probabilidad $0{,}126$.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#03-diagrama-3))

*Diagrama: **El tamaño abarata el recargo.** El recargo que deja un 5 % de años en que la prima no alcanza cae del 100 % con 50 pólizas al 29,6 % con 500 y al 9,1 % con 5 000: aproximadamente como $1/\sqrt n$. Por eso una mutual chica es cara o frágil, y por eso las carteras pequeñas buscan **reaseguro** (*reinsurance*, el seguro de la aseguradora; cap. 11).* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#03-diagrama-4))

> **Laboratorio interactivo: Recargo de seguridad: mueve el recargo y mira la frecuencia con que la prima no alcanza**
>
> Elige el número de pólizas, el recargo θ y el capital inicial u. El laboratorio simula 2 000 años de la cartera con semilla (botón «Otra semilla»), dibuja el total anual con la prima marcada y compara la fracción de años en que no alcanza con la probabilidad exacta, calculada en el navegador con la recursión de Panjer. Antes de ver la cuenta, apuesta qué pasaría con 200 pólizas y pulsa «Comprobar». Después, con 500 pólizas y θ = 0,1: ¿cuánto capital inicial hace falta para quedar corto como mucho 1 año de cada 20?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#03-lab-1

## Principios del valor esperado, de la varianza y de la desviación estándar

Las tres reglas más simples suman a la prima pura un recargo proporcional a un momento de la pérdida:

**Definición 3.4** (principios de momentos). Con $\theta,\alpha,\beta\ge0$:

- **Valor esperado** (*expected value principle*): $\pi[X]=(1+\theta)E[X]$.
- **Varianza** (*variance principle*): $\pi[X]=E[X]+\alpha\operatorname{Var}X$.
- **Desviación estándar** (*standard deviation principle*): $\pi[X]=E[X]+\beta\sqrt{\operatorname{Var}X}$.

**Ejemplo 3.5** (un siniestro de la mutual). Para un monto gamma de forma 2 y escala 750, $E[X]=1\,500$ y $\operatorname{Var}X=2\cdot750^2=1\,125\,000$. Con $\theta=0{,}20$ la prima es $1\,800$; con $\alpha=10^{-4}$, $1\,500+112{,}5=1\,612{,}50$; con $\beta=0{,}2$, $1\,500+0{,}2\cdot1\,060{,}66=1\,712{,}13$.

Cada una responde a una idea distinta de «riesgo». El valor esperado lo mide por el tamaño de la pérdida media y no ve la dispersión: dos pérdidas con media 1 500, una casi segura y otra enormemente variable, cuestan lo mismo. La varianza y la desviación estándar sí ven la dispersión, pero tratan igual las desviaciones hacia arriba (que cuestan) y hacia abajo (que no).

La diferencia entre la varianza y la desviación estándar es de unidades. $\alpha$ tiene unidades de $1/\text{dólar}$ y $\beta$ no tiene unidades: si la misma pérdida se expresa en otra moneda, $\beta$ sirve y $\alpha$ hay que cambiarlo. Por eso la regla de la varianza sale cuadrática al escalar la pérdida.

*Diagrama: **Qué pasa al multiplicar la pérdida por $c$.** La prima de $cX$ según $c$. El valor esperado y la desviación estándar son rectas ($1\,800c$ y $1\,712{,}13c$): el precio se escala igual que la pérdida. La varianza es una parábola, $1\,500c+112{,}5c^2$: diez siniestros concentrados en uno cuestan $26\,250$, no $16\,125$.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#03-diagrama-5))

## Principio de utilidad cero y principio exponencial

El asegurador del [cap. 2](https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html) tiene utilidad $v$ y riqueza $w$, y no aceptaría un riesgo que le bajara su utilidad esperada. La prima mínima que lo deja indiferente es la del **principio de utilidad cero** (*zero utility principle*).

**Definición 3.6** (principio de utilidad cero). Sea $v$ creciente y cóncava. La prima de utilidad cero de $X$ para una riqueza $w$ es el número $\pi$ que cumple

$$
E\bigl[v(w+\pi-X)\bigr]=v(w).\tag{3.2}
$$

*Diagrama: **La prima que deja al asegurador igual.** La pérdida vale $L$ con probabilidad $p$. La prima hace que la riqueza final caiga en $w+\pi-L$ o en $w+\pi$; el punto medio ponderado de la cuerda queda a la altura de $v(w)$. Como $v$ es cóncava, la riqueza media final $w+\pi-pL$ tiene que estar a la derecha de $w$, es decir, $\pi>pL$.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#03-diagrama-6))

**Proposición 3.7** (la utilidad cero recarga). Si $v$ es estrictamente creciente, a lo sumo un $\pi$ cumple [(3.2)](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#eq:tr03-uc); si además es cóncava, ese $\pi$ cumple $\pi\ge E[X]$.

**Demostración · [Proposición 3.7](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#tr03-uc-pura).** El lado izquierdo crece estrictamente con $\pi$ porque $v$ crece: de ahí la unicidad. Por la desigualdad de Jensen ([cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html)), $v(w)=E[v(w+\pi-X)]\le v(w+\pi-E[X])$, y como $v$ es creciente, $w\le w+\pi-E[X]$. $\blacksquare$

∎

**Ejemplo 3.8** (el riesgo de Eloísa visto por un asegurador). Para la pérdida de 20 000 con probabilidad 0,05 (media 1 000), con $v=\ln$, la prima de utilidad cero es $1\,252{,}10$ si el asegurador tiene riqueza $50\,000$, $1\,108{,}13$ con $100\,000$ y $1\,009{,}62$ con un millón. Un asegurador rico pide casi la prima pura. Como Eloísa está dispuesta a pagar hasta $1\,260{,}89$ ([cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html), utilidad logarítmica), hay un precio que conviene a ambos.

La utilidad cero depende de $w$, y eso incomoda: ¿el precio de un seguro de auto debe cambiar si la mutual tuvo un año bueno? Con utilidad **exponencial**, $v(x)=-e^{-ax}$, no cambia.

**Teorema 3.9** (principio exponencial). Si $v(x)=-e^{-ax}$ con $a>0$ y la **generatriz de momentos** (*moment generating function*) $M_X(a)=E[e^{aX}]$ es finita, la prima de utilidad cero es

$$
\pi_a[X]=\frac1a\ln M_X(a),\tag{3.3}
$$

no depende de la riqueza $w$, es aditiva para pérdidas independientes, es creciente en $a$, cumple $\lim_{a\downarrow0}\pi_a[X]=E[X]$ y nunca supera la pérdida máxima.

**Demostración · [Teorema 3.9](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#tr03-exp).** **No depende de $w$.** [(3.2)](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#eq:tr03-uc) dice $-E[e^{-a(w+\pi-X)}]=-e^{-aw}$. Como $e^{-a(w+\pi)}$ es constante, $e^{-aw}e^{-a\pi}E[e^{aX}]=e^{-aw}$, y el factor $e^{-aw}$ se cancela: $e^{a\pi}=M_X(a)$.

**Aditiva.** Si $X$ e $Y$ son independientes, $M_{X+Y}(a)=E[e^{aX}e^{aY}]=M_X(a)M_Y(a)$; tomando logaritmo y dividiendo entre $a$, $\pi_a[X+Y]=\pi_a[X]+\pi_a[Y]$.

**Creciente en $a$ y límite.** Sea $K(a)=\ln M_X(a)$ la **generatriz de cumulantes** (*cumulant generating function*), que es convexa (lo prueba [Teorema 3.12](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#tr03-esscher), donde $K''=\operatorname{Var}_h\ge0$) con $K(0)=0$. Para una función convexa que vale 0 en 0, la pendiente de la cuerda $K(a)/a$ es creciente. Y $\lim_{a\downarrow0}K(a)/a=K'(0)=E[X]$.

**No excesiva.** Si $X\le m$, $M_X(a)\le e^{am}$ y $\pi_a[X]\le m$. $\blacksquare$

∎

El segundo orden de $K$ da $\pi_a[X]\approx E[X]+\tfrac a2\operatorname{Var}X$: es la aproximación de Arrow-Pratt, y muestra que el principio de la varianza, con $\alpha=a/2$, es el comienzo del exponencial. Para el siniestro gamma, $\pi_a=-2\ln(1-750a)/a$, solo definida para $a<1/750$; con $a=10^{-4}$ da $1\,559{,}23$, con $a=2\cdot10^{-4}$ da $1\,625{,}19$ y con $a=5\cdot10^{-4}$, $1\,880{,}01$. El recargo del 20 % equivale a $a\approx0{,}00042$.

*Diagrama: **La prima exponencial según la aversión.** Empieza en la prima pura y crece sin límite cuando $a$ se acerca a $1/750$, donde la generatriz deja de existir. La aproximación $E+\tfrac a2\operatorname{Var}$ (discontinua) es buena para aversiones pequeñas y después se queda muy corta.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#03-diagrama-7))

Sobre el **total** de la mutual, $S$ de Poisson compuesta, $\pi_a[S]=\lambda\,(M_X(a)-1)/a$. Con $a=10^{-4}$ es $84\,368$. Para igualar la prima de $90\,000$ hace falta $a=0{,}000151177$: ese valor es el **coeficiente de ajuste** (*adjustment coefficient*) de Lundberg, con el que el [cap. 13](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html) acota la probabilidad de ruina por $e^{-au}$. La aversión que iguala el precio de mercado es la misma que mide la seguridad de la cartera.

**Observación 3.10** (pérdidas pesadas). El principio exponencial exige que $M_X(a)$ exista. Con una severidad de cola pesada como la Pareto II (Lomax) con $\alpha=2{,}5$ del [cap. 5](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html), $M_X(a)=\infty$ para todo $a>0$: la prima exponencial es infinita aunque la media sea 1 500, igual que la de la gamma.

## Principio de Esscher

El cuarto camino no recarga sobre los momentos, sino sobre la **probabilidad**: se le da más peso a lo que más duele y se cobra la media con esas probabilidades nuevas. La **transformada de Esscher** (*Esscher transform*, *exponential tilting*) de parámetro $h$ de una densidad $f$ es

$$
f_h(x)=\frac{e^{hx}f(x)}{M_X(h)},\qquad M_X(h)=E\bigl[e^{hX}\bigr].\tag{3.4}
$$

**Definición 3.11** (principio de Esscher). Para $h\ge0$ con $M_X$ finita en un intervalo abierto que contiene $h$, $\pi_h[X]$ es la media de la pérdida bajo la densidad inclinada:

$$
\pi_h[X]=\frac{E[Xe^{hX}]}{E[e^{hX}]}=K'(h).\tag{3.5}
$$

*Diagrama: **Cómo se calcula.** Se parte de la densidad de la pérdida, se multiplica por $e^{hx}$ (lo que infla la cola), se divide por $M_X(h)$ para que vuelva a sumar 1 y se toma la media. Con $h=0$ todo se queda igual.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#03-diagrama-8))

**Teorema 3.12** (la prima de Esscher crece con h). Si $M_X$ es finita en un intervalo abierto que contiene $h$, entonces $\dfrac{d}{dh}\pi_h[X]=\operatorname{Var}_h(X)\ge0$, donde $\operatorname{Var}_h$ es la varianza bajo $f_h$. En particular $\pi_0=E[X]$ y $\pi_h\ge E[X]$ para $h>0$, con igualdad solo si $X$ es constante.

**Demostración · [Teorema 3.12](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#tr03-esscher).** En el interior del intervalo se puede derivar dentro de la esperanza: $M'(h)=E[Xe^{hX}]$ y $M''(h)=E[X^2e^{hX}]$. Entonces

$$
\frac{d}{dh}\frac{M'(h)}{M(h)}=\frac{M''(h)}{M(h)}-\left(\frac{M'(h)}{M(h)}\right)^{\!2}=E_h[X^2]-E_h[X]^2=\operatorname{Var}_h(X),
$$

que es $\ge0$ y solo vale 0 si $X$ es constante bajo $f_h$, que tiene el mismo soporte que $f$. $\blacksquare$

∎

Para la gamma, la densidad inclinada es otra gamma de forma 2 con escala $750/(1-750h)$, así que $\pi_h=1\,500/(1-750h)$: para $h=10^{-4},\,2\cdot10^{-4},\,5\cdot10^{-4}$ las primas son $1\,621{,}62$, $1\,764{,}71$ y $2\,400$. Para una exponencial de media $1/r$, $\pi_h=1/(r-h)$. Igual que el exponencial, necesita momentos exponenciales: no sirve con colas pesadas.

*Diagrama: **La densidad se inclina hacia la cola.** Con $h=0$ (negro) la densidad original; al subir $h$ la masa se corre a la derecha, y la media pasa de $1\,500$ a $1\,764{,}71$ y a $2\,400$. La prima de Esscher es la media de la curva inclinada.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#03-diagrama-9))

> **Laboratorio interactivo: Transformada de Esscher: mueve h y mira la distribución reponderada inclinarse hacia la cola**
>
> Con el deslizador de h (de 0 a 0,0014) sobre un siniestro gamma o exponencial, el laboratorio dibuja la densidad original y la inclinada y la prima π según h, junto a la prima exponencial con a = h. ¿En qué h la prima gamma dobla la prima pura? ¿Dónde deja de existir? ¿Cuál de las dos curvas crece más rápido?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#03-lab-2

### Práctica (en la terminal): La prima de Esscher de una pérdida gamma para varios $h$

En la carpeta `riesgo` del [cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html), con el entorno activado, descarga `tr.py`:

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

1. Guarda como `esscher.py`:

```
import numpy as np
import matplotlib.pyplot as plt
from scipy import integrate
from tr import SEV, MEDIA_X

def esscher(h, dist=SEV):
    # se integra con logaritmos para que e^(hx) no desborde
    f = lambda x, k: x ** k * np.exp(h * x + dist.logpdf(x))
    num = integrate.quad(f, 0, np.inf if h == 0 else 300_000, args=(1,), limit=200)[0]
    den = integrate.quad(f, 0, np.inf if h == 0 else 300_000, args=(0,), limit=200)[0]
    return num / den

print(" h          integral   fórmula 1500/(1-750h)   recargo")
for h in [0, 1e-4, 2e-4, 3e-4, 4e-4, 5e-4, 7e-4, 9e-4]:
    p = esscher(h)
    print(f"{h:8.4f} {p:10.2f} {1500 / (1 - 750 * h):12.2f} {max(p / MEDIA_X - 1, 0):16.1%}")

# la misma cuenta con simulación: media ponderada por e^(hx)
rng = np.random.default_rng(2026)
x = SEV.rvs(200_000, random_state=rng)
for h in [1e-4, 2e-4, 5e-4]:
    w = np.exp(h * x)
    print(f"simulación h={h}: {np.sum(x * w) / np.sum(w):.1f}")

hs = np.linspace(0, 1.1e-3, 200)
plt.plot(hs, 1500 / (1 - 750 * hs))
plt.axhline(MEDIA_X, color="gray", linestyle="--")
plt.xlabel("h")
plt.ylabel("prima de Esscher")
plt.savefig("esscher.png", dpi=120)
plt.show()
```

2. Córrelo.

```
# Windows
python esscher.py

# macOS y Linux
python3 esscher.py
```

**Qué observar:** en $h=0$ la prima es la prima pura, $1\,500{,}00$; crece con $h$ ($1\,621{,}62$ en $10^{-4}$, $2\,400{,}00$ en $5\cdot10^{-4}$, $4\,615{,}38$ en $9\cdot10^{-4}$), y la integral coincide con $1\,500/(1-750h)$. La simulación se aparta más cuanto mayor es $h$ (2 405 frente a 2 400 en $5\cdot10^{-4}$): los pesos $e^{hx}$ concentran casi todo en pocos valores grandes.

Ahora las cinco reglas juntas, sobre la misma pérdida.

> **Laboratorio interactivo: Elige una distribución de pérdida y compara las primas de cada principio en una sola gráfica**
>
> Con la lista se elige la pérdida (un siniestro gamma, exponencial o Pareto, el riesgo de Eloísa o el total anual de la cartera) y con los deslizadores el parámetro de cada principio. Las barras comparan el precio y la línea discontinua marca la prima pura. ¿Qué principios dejan de existir con la Pareto? ¿Con qué α cobra la varianza más de 20 000, la pérdida máxima, por el riesgo de Eloísa? ¿Puede pasar eso con la exponencial? ¿Qué a iguala la prima exponencial del total a 90 000?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#03-lab-3

## Propiedades deseables: no excesiva, aditiva, invariante a la escala, consistente

Una regla de precios debe evitar resultados absurdos. Las propiedades que se le piden a $\pi$ son estas:

**Definición 3.13** (propiedades de un principio)

- **No excesiva** (*no rip-off*): $\pi[X]\le\sup X$. Nadie paga por un seguro más que la pérdida máxima.
- **Aditiva** (*additivity*): $\pi[X+Y]=\pi[X]+\pi[Y]$ si $X$ e $Y$ son independientes. Juntar pólizas no cambia el precio.
- **Invariante a la escala** (*scale invariance*, homogeneidad positiva): $\pi[cX]=c\,\pi[X]$ si $c>0$. Cambiar de moneda no cambia nada.
- **Consistente** (*consistency*, invarianza por traslación): $\pi[X+c]=\pi[X]+c$. Un costo fijo se traslada tal cual.

Se suele pedir además el **recargo no negativo**, $\pi[X]\ge E[X]$, y la **monotonía** (*monotonicity*): si $X\le Y$ siempre, $\pi[X]\le\pi[Y]$.

La aditividad solo tiene sentido con independencia: si $X=Y$, el riesgo no se diversifica y no hay por qué esperarla.

> **Laboratorio interactivo: Propiedades a prueba: elige un principio y una propiedad y mira el contraejemplo cuando no la cumple**
>
> Elige principio y propiedad, **apuesta** si la cumple y pulsa «Comprobar». Si no la cumple, aparece un contraejemplo con un deslizador para moverlo y dos barras que muestran los dos lados de la desigualdad; si la cumple, el laboratorio la prueba con 300 pares de pérdidas discretas al azar y muestra la peor desviación. ¿Cuál es el único principio aditivo, homogéneo y monótono? ¿Para qué probabilidad la desviación estándar es excesiva?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#03-lab-4

**Proposición 3.14** (quién cumple qué). Los principios del valor esperado, de la varianza, de la desviación estándar, exponencial y de Esscher cumplen exactamente las propiedades marcadas en el diagrama siguiente. En particular: el valor esperado es aditivo, homogéneo y monótono, pero es excesivo y no consistente; la varianza es aditiva y consistente; la desviación estándar es homogénea y consistente, pero no aditiva; el exponencial y el de Esscher son no excesivos, aditivos y consistentes, pero no homogéneos, y el de Esscher no es monótono.

**Demostración · [Proposición 3.14](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#tr03-tabla).** **Aditividad.** $E$ es lineal, así que el valor esperado la cumple para cualquier par. Con independencia $\operatorname{Var}(X+Y)=\operatorname{Var}X+\operatorname{Var}Y$, así que la varianza la cumple; la desviación no, porque $\sqrt{s^2+t^2}<s+t$ si $s,t>0$. El exponencial es [Teorema 3.9](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#tr03-exp); Esscher cumple $K_{X+Y}=K_X+K_Y$ y por tanto $K'$ suma.

**Escala.** $E[cX]=cE[X]$ y $\sqrt{\operatorname{Var}(cX)}=c\sqrt{\operatorname{Var}X}$ dan el valor esperado y la desviación. La varianza crece con $c^2$. Para el exponencial, $\pi_a[cX]=c\,\pi_{ac}[X]$, que como $\pi_a$ crece estrictamente con $a$ (si $X$ no es constante) solo es $c\pi_a[X]$ si $c=1$. Para Esscher, $\pi_h[cX]=c\,\pi_{hc}[X]$, y $\pi_h$ crece estrictamente con $h$ por [Teorema 3.12](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#tr03-esscher).

**Consistencia.** $\operatorname{Var}(X+c)=\operatorname{Var}X$; $\ln M_{X+c}(a)=ac+\ln M_X(a)$ y $K'_{X+c}=c+K'_X$. En cambio $(1+\theta)(E[X]+c)$ excede en $\theta c$.

**No excesiva.** El exponencial es [Teorema 3.9](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#tr03-exp); Esscher es un promedio de valores de $X$ ponderados por $e^{hX}$, así que no pasa del mayor. Contraejemplos: sea $X$ igual a $20\,000$ con probabilidad $q$ y 0 si no. El valor esperado cobra $1{,}2\cdot20\,000q>20\,000$ si $q>0{,}834$; la varianza, $20\,000q+10^{-4}\cdot20\,000^2q(1-q)>20\,000$ si $q>0{,}5$; la desviación, $20\,000\bigl(q+0{,}2\sqrt{q(1-q)}\bigr)>20\,000$ si $q>25/26\approx0{,}962$.

**Monotonía.** El valor esperado y el exponencial la heredan de $E$ y de $M_X$. Varianza y desviación la violan: con $Y=20\,000$ fija se tiene $X\le Y$ pero $\pi[X]>\pi[Y]$ cuando $X$ es excesiva. Para Esscher ver [Ejemplo 3.15](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#tr03-nomono). $\blacksquare$

∎

**Ejemplo 3.15** (Esscher no es monótono). Dos estados de probabilidad $1/2$: en el primero $X=0$ e $Y=3\,000$; en el segundo $X=Y=10\,000$. Así $X\le Y$ siempre. Con $h=0{,}0005$, $\pi_h[X]=10\,000\,e^5/(1+e^5)=9\,933{,}07$, mientras que $\pi_h[Y]=9\,794{,}81$: la pérdida más pequeña cuesta más. La razón es que $X$ concentra su peso en un solo valor alto, e $Y$ reparte parte hacia abajo.

*Diagrama: **Las cinco reglas frente a cinco propiedades.** Ninguna las cumple todas; las que las cumplen casi todas (exponencial y Esscher) pagan con la escala y exigen colas ligeras. Por eso el principio de prima es una decisión, no una fórmula única.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#03-diagrama-10))

> **En la práctica.** En la práctica de tarificación, casi nadie cobra «un principio» puro. Las pólizas se calculan como prima pura estimada (cap. 8) por un factor de recargo que incluye gastos, margen y costo del capital. El principio exponencial reaparece en la teoría de la ruina y en la valoración de riesgos no cubribles; el de Esscher, en la valoración de reaseguro de catástrofes ([Jang y otros](https://arxiv.org/abs/2502.13325)) y en el cambio de medida de [finanzas cuantitativas](https://aaramirez.github.io/finanzas-cuantitativas/temario.html). En R, el paquete `actuar` calcula distribuciones agregadas sobre las que se aplican estas reglas.

## Ejercicios

**Ejercicio 3.1** ★☆☆. Para un siniestro exponencial de media 1 500, calcula las primas del valor esperado con $\theta=0{,}2$, de la varianza con $\alpha=10^{-4}$ y de la desviación con $\beta=0{,}2$. ¿Cuál recarga más y por qué difiere del caso gamma?

**Pista.** La exponencial tiene varianza igual al cuadrado de la media.

**Solución.** $\operatorname{Var}=2\,250\,000$ y desviación $1\,500$. Valor esperado: $1\,800$; varianza: $1\,500+225=1\,725$; desviación: $1\,500+300=1\,800$. La exponencial es más variable que la gamma de forma 2 (varianza doble), así que las reglas que miran la dispersión recargan más; la del valor esperado no se entera. La que más recarga es un empate: valor esperado y desviación estándar suman 300 cada una, porque en la exponencial la desviación es igual a la media y $\theta=\beta$. En la gamma, la desviación recargaba menos (212,13 frente a 300).

**Ejercicio 3.2** ★☆☆. Comprueba que la prima exponencial de la pérdida de Eloísa (20 000 con probabilidad 0,05) con $a=5\cdot10^{-5}$ es $1\,648{,}44$. ¿Qué parte es recargo?

**Pista.** $M_X(a)=0{,}95+0{,}05\,e^{20\,000a}$.

**Solución.** $e^{20\,000a}=e=2{,}71828$, $M=0{,}95+0{,}135914=1{,}085914$ y $\pi=\ln M/a=0{,}082421/5\cdot10^{-5}=1\,648{,}44$. El recargo es $648{,}44$, un 64,8 % sobre la prima pura de 1 000.

**Ejercicio 3.3** ★★☆. Demuestra, usando Jensen, que $\pi_a[X]\ge E[X]$ para el principio exponencial, con igualdad solo si $X$ es constante.

**Pista.** $x\mapsto e^{ax}$ es estrictamente convexa.

**Solución.** Por Jensen, $M_X(a)=E[e^{aX}]\ge e^{aE[X]}$, con igualdad solo si $X$ es constante casi seguramente por la convexidad estricta. Tomando logaritmo (creciente) y dividiendo entre $a>0$, $\pi_a[X]\ge E[X]$.

**Ejercicio 3.4** ★★☆. Para un siniestro exponencial de tasa $r=1/1\,500$, demuestra que $\pi_h=1/(r-h)$ y halla el $h$ que da un recargo del 20 %.

**Pista.** $e^{hx}re^{-rx}$ es proporcional a una exponencial de tasa $r-h$.

**Solución.** $f_h(x)\propto e^{-(r-h)x}$, que normalizada es exponencial de tasa $r-h$ (para $h<r$), de media $1/(r-h)$. Con recargo del 20 %, $1/(r-h)=1\,800$, o sea $h=1/1\,500-1/1\,800=1/9\,000\approx1{,}11\cdot10^{-4}$.

**Ejercicio 3.5** ★★☆. Con $n$ pólizas como las de la mutual (frecuencia 0,1 y severidad gamma), la aproximación normal da $\theta=z_{0{,}95}\sigma_S/E[S]$. ¿Cuántas pólizas hacen falta para que $\theta=0{,}20$ baste con $\varepsilon=5\,\%$?

**Pista.** $\sigma_S/E[S]=\sqrt{E[X^2]/(\lambda\mu^2)}$ con $\lambda=0{,}1n$ y $E[X^2]=3\,375\,000$.

**Solución.** $E[X^2]/\mu^2=3\,375\,000/2\,250\,000=1{,}5$, así que $\sigma_S/E[S]=\sqrt{15/n}$. $1{,}645\sqrt{15/n}\le0{,}20$ da $n\ge15\cdot(1{,}645/0{,}2)^2=1\,015$. El cálculo exacto de la mutual con 1 000 pólizas pide $\theta=0{,}207$: coincide.

**Ejercicio 3.6** ★★☆. Se cambia de dólares a otra moneda multiplicando las pérdidas por $c$. Demuestra que el principio de la varianza da el precio correcto si, y solo si, $\alpha$ se reemplaza por $\alpha/c$.

**Pista.** Calcula $\pi_\alpha[cX]$ y compáralo con $c\,\pi_\alpha[X]$.

**Solución.** $\pi_{\alpha'}[cX]=cE[X]+\alpha'c^2\operatorname{Var}X$ y se quiere $c\,\pi_\alpha[X]=cE[X]+c\alpha\operatorname{Var}X$. Si $\operatorname{Var}X>0$, la igualdad equivale a $\alpha'c^2=c\alpha$, es decir, $\alpha'=\alpha/c$. $\alpha$ tiene unidades de 1/dólar.

**Ejercicio 3.7** ★★★. Sea $X$ discreta con valores $x_1<\dots<x_m$ y probabilidades positivas. Demuestra que $\lim_{a\to\infty}\pi_a[X]=x_m$.

**Pista.** Saca $e^{ax_m}$ como factor común en $M_X(a)$.

**Solución.** $\ln M_X(a)=ax_m+\ln\sum_ip_ie^{a(x_i-x_m)}$. La suma tiende a $p_m$ (los demás términos se anulan), así que $\pi_a=x_m+\frac1a\ln\sum_i p_ie^{a(x_i-x_m)}\to x_m+0$. Con aversión infinita se cobra la pérdida máxima.

**Ejercicio 3.8** ★★★. Construye un ejemplo en que la prima de Esscher no sea monótona con $h=10^{-4}$: modifica [Ejemplo 3.15](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#tr03-nomono).

**Pista.** Con $h$ menor, escala los montos para que $h\cdot10\,000\cdot k$ siga grande.

**Solución.** La violación depende del producto $h\cdot x$, así que multiplicando por 5 los montos y usando $h=10^{-4}$ ($hb=5$) se reproduce: $X\in\{0,50\,000\}$, $Y\in\{15\,000,50\,000\}$, con $\pi[X]=49\,665{,}36$ y $\pi[Y]=48\,974{,}07$ (cinco veces los de la versión original).

## Con la IA

### Prompt para la IA: Ponme a prueba un principio

```
Propongo un principio de prima H (te lo escribo abajo). Antes de decirme nada, pídeme que apueste si es aditivo para independientes, invariante a la escala, consistente, monótono y no excesivo. Después, para cada apuesta equivocada, constrúyeme el contraejemplo más pequeño posible (dos valores) y explícame qué parte de la fórmula lo causa.
```

## La idea clave

Un principio de prima es una función de la distribución de la pérdida, y sus propiedades deciden cuál conviene. La prima pura no basta: cobrando 75 000 por lo que en promedio cuesta 75 000, la mutual pierde casi la mitad de los años y a la larga se arruina. El recargo compra seguridad, y se calcula con momentos (valor esperado, varianza, desviación), con utilidad (utilidad cero y exponencial) o reponderando la probabilidad (Esscher). Ninguna regla cumple todas las propiedades: hay que decidir qué absurdo se está dispuesto a tolerar.

*Un principio de prima es una función de la distribución de la pérdida, y sus propiedades deciden cuál conviene.*

## Pruébate

### Pruébate

- **¿Qué es la prima pura?**
  Respuesta: El valor esperado de la pérdida, sin recargo.
- **¿Por qué no basta cobrarla?**
  Respuesta: Con $\theta=0$ la reserva es un paseo sin deriva y tarde o temprano cruza el cero: la ruina es segura.
- **¿Cuándo no depende la prima de utilidad cero de la riqueza?**
  Respuesta: Cuando la utilidad es exponencial.
- **¿Qué es la prima de Esscher?**
  Respuesta: La media de la pérdida bajo la densidad inclinada $e^{hx}f(x)/M_X(h)$.
- **¿Por qué la prima de Esscher crece con $h$?**
  Respuesta: Su derivada es la varianza bajo la densidad inclinada, que no es negativa.
- **¿Qué regla de momentos no es invariante a la escala?**
  Respuesta: La de la varianza.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es el principio del valor esperado condicional, o la prima de Wang por distorsión de probabilidades?
   Pista: busca «Wang transform premium principle».
2. ¿Cómo se incorporan los gastos y el costo del capital a la prima comercial de un seguro de auto?
   Pista: busca «technical premium cost of capital loading».
3. ¿Qué es el principio de máxima pérdida y qué propiedades tiene?
   Pista: busca «maximal loss premium principle».
4. ¿Qué relación hay entre la prima de Esscher y el precio de una opción en un mercado incompleto?
   Pista: busca «Gerber Shiu Esscher transform option pricing».

## Para saber más

### Para saber más

- [Procesos estocásticos: el paseo al azar](https://aaramirez.github.io/mate-procesos-estocasticos/02-paseo-al-azar.html) · por qué un paseo sin deriva llega a cualquier nivel
- [Probabilidad: esperanza y momentos](https://aaramirez.github.io/mate-probabilidad/07-esperanza-y-momentos.html) · generatrices de momentos y de cumulantes
- [Ruin theory (Wikipedia)](https://en.wikipedia.org/wiki/Ruin_theory) · la reserva, el coeficiente de ajuste y la probabilidad de ruina, en inglés
- [Esscher transform (Wikipedia)](https://en.wikipedia.org/wiki/Esscher_transform) · la transformada y sus usos, en inglés
- [Exponential tilting (Wikipedia)](https://en.wikipedia.org/wiki/Exponential_tilting) · la inclinación exponencial en simulación y estadística, en inglés
- [actuar en CRAN](https://cran.r-project.org/web/packages/actuar/index.html) · el paquete de R de matemática actuarial
