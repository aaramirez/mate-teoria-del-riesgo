---
titulo: "Distribuciones de la cuantía de la reclamación"
curso: "Teoría del riesgo"
posicion: "Capítulo 05 de 20"
url: https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Distribuciones de la cuantía de la reclamación

*Cuatro familias ajustan los mismos 3 030 daños a terceros, con medias parecidas, y sin embargo la probabilidad que dan a un siniestro de más de 50 000 dólares cambia en cientos de veces. El capítulo presenta las familias de la severidad, qué momentos tiene cada una, qué dice la función de exceso medio sobre la cola, cómo cambian el pago esperado y su distribución con un deducible, un límite y un coaseguro, y cómo se ajusta una familia por máxima verosimilitud sin dejarse engañar por el cuerpo de los datos.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html.

El material de Matemática está en proceso de curado: puede tener errores.

El total que paga una aseguradora en un año es una suma de dos azares: **cuántos** siniestros ocurren y **cuánto** cuesta cada uno. Este capítulo se ocupa del segundo, la **severidad** (*severity*), el monto $X$ de un siniestro. El [capítulo 6](https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html) se ocupa del primero y el [capítulo 7](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html) los junta.

**Observación 5.1** (El caso de Mutual Ejemplo). **Mutual Ejemplo** es una mutual ficticia y pequeña de seguros de automóvil, con 500 vehículos asegurados y propiedad de sus socios. **Belisario Montilla** es su actuario, el único. El daño propio de sus autos se modela como una **gamma de forma 2 y escala 750** (media 1 500 dólares). Aparte, el gremio de mutuales al que pertenece tiene una base de 3 030 **daños a terceros** pagados entre 1996 y 2025, en dólares de 2025, que es el tema de casi todo el capítulo. Son dos cosas distintas: la primera tiene cola ligera; la segunda, pesada.

Belisario tiene que responder una pregunta: **¿cuánto puede costar el siniestro grande?** La media de la base de terceros es 3 797 dólares y la mediana 2 017, pero el máximo es 147 864. La media no avisa. Para avisar hace falta una **distribución** completa, y elegir la familia es la decisión del capítulo.

La analogía es la de las alturas y las fortunas. Si reúne a mil personas, la más alta no cambiará el promedio de estatura: nadie mide tres metros. Si reúne a mil personas y entra la más rica del país, el promedio de su patrimonio salta. Las estaturas tienen **cola ligera**; las fortunas, **cola pesada**. Un siniestro de terceros se parece más a lo segundo.

## Exponencial, gamma, lognormal y Weibull

Una severidad es una variable aleatoria $X>0$. Su **función de distribución** es $F(x)=P(X\le x)$ y su **función de supervivencia** (*survival function*) $\bar F(x)=1-F(x)=P(X>x)$, la que mira la cola. La media es $\mu=E[X]$.

**Definición 5.2** (las cuatro familias básicas). Con parámetros positivos, de escala $\eta$:

- **Exponencial** (*exponential*): $\bar F(x)=e^{-x/\eta}$; media $\eta$.
- **Gamma** de forma $\alpha$: densidad $f(x)=\dfrac{x^{\alpha-1}e^{-x/\eta}}{\Gamma(\alpha)\,\eta^\alpha}$; media $\alpha\eta$, varianza $\alpha\eta^2$.
- **Lognormal** (*lognormal*): $\ln X\sim N(\mu_\ell,\sigma_\ell^2)$; media $e^{\mu_\ell+\sigma_\ell^2/2}$.
- **Weibull** de forma $\tau$: $\bar F(x)=e^{-(x/\eta)^\tau}$; media $\eta\,\Gamma(1+1/\tau)$.

*Diagrama: Cómo se relacionan las familias de la severidad: cada flecha es un caso particular (va de la familia general a la particular), una transformación o una mezcla* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html#05-diagrama-1))

La exponencial es el caso $\alpha=1$ de la gamma y el caso $\tau=1$ de la Weibull. La gamma suma $\alpha$ exponenciales independientes cuando $\alpha$ es entero, así que la gamma de forma 2 de Mutual Ejemplo es la suma de dos exponenciales de media 750. Una Weibull es una potencia de una exponencial, y la lognormal es la exponencial de una normal ([Probabilidad](https://aaramirez.github.io/mate-probabilidad/09-modelos-continuos.html) las presenta).

*Diagrama: Cuatro densidades con la misma media de 1 500: la forma del cuerpo cambia mucho, la media no lo delata* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html#05-diagrama-2))

**Proposición 5.3** (momentos de la lognormal y de la Weibull). Para todo $k>0$: si $X$ es lognormal, $E[X^k]=e^{k\mu_\ell+k^2\sigma_\ell^2/2}$; si es Weibull, $E[X^k]=\eta^k\,\Gamma(1+k/\tau)$.

**Demostración · [Proposición 5.3](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html#tr05-momentos-ln).** En el primer caso $E[X^k]=E[e^{kY}]$ con $Y=\ln X\sim N(\mu_\ell,\sigma_\ell^2)$, que es la generatriz de momentos de una normal evaluada en $k$: $e^{k\mu_\ell+k^2\sigma_\ell^2/2}$. En el segundo, $T=(X/\eta)^\tau$ cumple $P(T>t)=P(X>\eta t^{1/\tau})=e^{-t}$: es exponencial de media 1. Luego $X=\eta T^{1/\tau}$ y

$$
E[X^k]=\eta^k\int_0^\infty t^{k/\tau}e^{-t}\,dt=\eta^k\,\Gamma(1+k/\tau).\qquad\blacksquare
$$

∎

Con la gamma de Mutual Ejemplo, la media es $2\cdot750=1\,500$ y la desviación $\sqrt{2}\cdot750=1\,060{,}66$. Su cuantil 99 % es 4 979 y el 99,9 % es 6 925: la cola se apaga deprisa.

## Pareto simple, Pareto generalizada y Burr

Las cuatro anteriores tienen colas que caen más deprisa que cualquier potencia de $x$, aunque no al mismo ritmo: la exponencial y la gamma caen como una exponencial; la Weibull, como una exponencial estirada $e^{-(x/\eta)^\tau}$; la lognormal, más despacio que todas ellas, como $e^{-(\ln x)^2/(2\sigma_\ell^2)}$. Para los siniestros grandes hacen falta a veces colas que caigan como una **potencia**.

**Definición 5.4** (las familias de Pareto y de Burr)

- **Pareto simple** (*single-parameter Pareto*, Pareto I): $\bar F(x)=(x_0/x)^\alpha$ para $x\ge x_0$. Modela los montos por encima de un umbral conocido $x_0$.
- **Pareto II o Lomax**: $\bar F(x)=\eta^\alpha(\eta+x)^{-\alpha}$.
- **Burr XII**: $\bar F(x)=\left[1+(x/\eta)^{c}\right]^{-k}$, que agrega un segundo parámetro de forma.
- **Pareto generalizada** (GPD, *generalized Pareto distribution*): $\bar F(x)=(1+\xi x/\beta)^{-1/\xi}$ para $\xi\ne0$, y $e^{-x/\beta}$ si $\xi=0$. Vale para $x\ge0$ y, si $\xi<0$, solo hasta $x\le-\beta/\xi$.

La Lomax es la GPD con $\xi=1/\alpha$ y $\beta=\eta/\alpha$: se comprueba sustituyendo. La Burr con $c=1$ es la Lomax. El [capítulo 16](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html) explica por qué la GPD es **la** distribución de los excesos sobre un umbral alto; aquí solo es una familia más.

¿De dónde sale una cola de potencia? Una respuesta: de la **heterogeneidad**. Cada siniestro grande tiene su propia escala, que no conocemos.

**Proposición 5.5** (la Pareto es una mezcla de exponenciales). Sea $\Theta$ una tasa aleatoria con distribución gamma de forma $\alpha$ y tasa $\eta$, y sea $X\mid\Theta=\theta$ exponencial de tasa $\theta$. Entonces $X$ es Lomax de parámetros $\alpha$ y $\eta$.

**Demostración · [Proposición 5.5](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html#tr05-mezcla).** $P(X>x)=E[P(X>x\mid\Theta)]=E[e^{-\Theta x}]$, que es la generatriz de $\Theta$ en $-x$. Con la densidad gamma,

$$
E[e^{-\Theta x}]=\int_0^\infty e^{-\theta x}\,\frac{\eta^\alpha\theta^{\alpha-1}e^{-\eta\theta}}{\Gamma(\alpha)}\,d\theta=\frac{\eta^\alpha}{(\eta+x)^{\alpha}}\int_0^\infty\frac{(\eta+x)^\alpha\theta^{\alpha-1}e^{-(\eta+x)\theta}}{\Gamma(\alpha)}\,d\theta=\left(\frac{\eta}{\eta+x}\right)^{\alpha}.
$$

La última integral vale 1 porque es la de una densidad gamma. $\blacksquare$

∎

Esta mezcla volverá en el [capítulo 6](https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html) con la frecuencia (Poisson con parámetro gamma) y en el [capítulo 9](https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html) como modelo de credibilidad.

## Colas ligeras y pesadas: momentos que existen y que no

La frontera usual la marca la **función generatriz de momentos** (*moment generating function*) $M_X(r)=E[e^{rX}]$.

**Definición 5.6** (cola ligera y cola pesada). $X$ tiene **cola ligera** (*light tail*) si $M_X(r)<\infty$ para algún $r>0$, y **cola pesada** (*heavy tail*) si $M_X(r)=\infty$ para todo $r>0$.

La exponencial y la gamma son ligeras ($M_X(r)=(1-\eta r)^{-\alpha}$ para $r<1/\eta$). La Weibull es ligera si $\tau\ge1$ y pesada si $\tau<1$. La Pareto y la Burr son pesadas. El caso que sorprende es la lognormal.

**Teorema 5.7** (la lognormal tiene todos los momentos y cola pesada). Si $X$ es lognormal, $E[X^k]<\infty$ para todo $k>0$, pero $M_X(r)=\infty$ para todo $r>0$.

**Demostración · [Teorema 5.7](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html#tr05-ln-pesada).** La finitud de los momentos es [Proposición 5.3](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html#tr05-momentos-ln). Para la generatriz, con $Y=\ln X$,

$$
M_X(r)=\int_{-\infty}^{\infty}\frac{1}{\sqrt{2\pi}\,\sigma_\ell}\exp\!\left(re^{y}-\frac{(y-\mu_\ell)^2}{2\sigma_\ell^2}\right)dy .
$$

El exponente es $re^y-(y-\mu_\ell)^2/(2\sigma_\ell^2)$. Como $e^y$ crece más rápido que cualquier polinomio, para $r>0$ el exponente tiende a $+\infty$ cuando $y\to\infty$: el integrando no tiende a cero y la integral diverge. $\blacksquare$

∎

Con las colas de potencia ni siquiera los momentos están garantizados.

**Teorema 5.8** (existencia de momentos de la Pareto). Si $X$ es Lomax de parámetros $\alpha$ y $\eta$ y $k>0$, entonces $E[X^k]<\infty$ **si y solo si** $k<\alpha$. En ese caso $E[X^k]=\eta^k\,\dfrac{\Gamma(k+1)\,\Gamma(\alpha-k)}{\Gamma(\alpha)}$.

**Demostración · [Teorema 5.8](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html#tr05-momentos-pareto).** La densidad es $f(x)=\alpha\eta^\alpha(\eta+x)^{-\alpha-1}$. Con el cambio $t=x/(\eta+x)$, es decir $x=\eta t/(1-t)$, se tiene $\eta+x=\eta/(1-t)$ y $dx=\eta\,dt/(1-t)^2$. Entonces

$$
E[X^k]=\int_0^\infty x^k\,\alpha\eta^\alpha(\eta+x)^{-\alpha-1}dx=\alpha\eta^k\int_0^1 t^k(1-t)^{\alpha-k-1}\,dt .
$$

La integral es finita cerca de $t=0$ siempre que $k>-1$, y cerca de $t=1$ si y solo si $\alpha-k-1>-1$, es decir $k<\alpha$. En ese caso es la función beta

$$
B(k+1,\alpha-k)=\frac{\Gamma(k+1)\,\Gamma(\alpha-k)}{\Gamma(\alpha+1)}.
$$

Como $\Gamma(\alpha+1)=\alpha\Gamma(\alpha)$, queda la fórmula. $\blacksquare$

∎

De aquí salen los tres números que un actuario mira primero: $E[X]=\eta/(\alpha-1)$ si $\alpha>1$; $\operatorname{Var}(X)=\dfrac{\eta^2\alpha}{(\alpha-1)^2(\alpha-2)}$ si $\alpha>2$; y el sesgo existe si $\alpha>3$. La severidad pesada del hilo, con $\alpha=2{,}5$ y escala 2 250, tiene media 1 500, igual que la gamma, desviación 3 354 (tres veces mayor) y **sesgo infinito**. Los capítulos [14](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html) y [18](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html) la usan.

> **Laboratorio interactivo: Superpone las colas de varias familias en escala logarítmica y mira cuál decae más lento**
>
> Todas las familias tienen la media que elijas. Marca las que quieras y **apuesta antes**: a 30 000 dólares, ¿cuál da más probabilidad de excedencia? Hasta que reveles, las curvas solo llegan a 5 000 dólares. Cambia α de la Pareto y τ de la Weibull, y pasa del eje lineal al logarítmico.
>
> Todas tienen la media que elijas. En escala logarítmica, una cola exponencial es una recta; una cola de potencia se curva hacia la horizontal.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html#05-lab-1

*Diagrama: La cola P(X > x) en escala logarítmica para familias de media 1 500: la recta empinada es la exponencial y las que se aplanan son de cola pesada* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html#05-diagrama-3))

*Diagrama: Qué momentos existen según el índice de cola α: media si α > 1, varianza si α > 2, sesgo si α > 3* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html#05-diagrama-4))

Con $\alpha\le2$ la varianza teórica es infinita, pero la **muestral** siempre es un número. Ahí está la trampa: el programa no avisa.

> **Laboratorio interactivo: Momentos que no existen: con una Pareto de α cercano a 2, mira la varianza muestral saltar sin estabilizarse**
>
> Ocho muestras independientes de una Pareto, todas con la misma media teórica de 1 500. Cada línea es la media o la desviación muestral de la primera $n$ observaciones. Baja α hasta 1,8 y sube $n$. ¿Se estabiliza alguna? ¿Y con la gamma? Con «Otra semilla» se repite el experimento.
>
> Todas las muestras tienen media teórica 1 500. La desviación teórica de la Pareto solo existe si α > 2.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html#05-lab-2

> **En la práctica.** Cuando un informe dice «la desviación estándar de los siniestros es 6 188», conviene preguntar de qué cola es. En la base de terceros, los nueve siniestros de más de 50 000 (un 0,3 %) pesan tanto en la varianza que quitar uno la cambia de forma visible. Si el índice de cola es cercano a 2, la desviación muestral es un número sin valor de predicción.

## La función de exceso medio e(d)

Si un siniestro ya superó $d$, ¿cuánto más va a costar en promedio? Esa es la **función de exceso medio** (*mean excess function*, o *mean residual life*), $e(d)=E[X-d\mid X>d]$. Es la forma más rápida de mirar una cola.

**Lema 5.9** (el exceso medio como integral de la cola). Si $E[X]<\infty$ y $\bar F(d)>0$, entonces $e(d)=\dfrac{\int_d^\infty\bar F(x)\,dx}{\bar F(d)}$.

**Demostración · [Lema 5.9](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html#tr05-lema-e).** Para $X>d$, $X-d=\int_d^\infty\mathbf 1\{x<X\}\,dx$. Como el integrando es no negativo, se intercambia la esperanza y la integral (Tonelli): $E[(X-d)_+]=\int_d^\infty P(X>x)\,dx=\int_d^\infty\bar F(x)\,dx$. Y $E[X-d\mid X>d]=E[(X-d)_+]/P(X>d)$. $\blacksquare$

∎

**Teorema 5.10** (exceso medio de la exponencial, la Pareto y la gamma de forma 2). Exponencial de escala $\eta$: $e(d)=\eta$, constante. Lomax con $\alpha>1$: $e(d)=\dfrac{\eta+d}{\alpha-1}$, lineal creciente. Gamma de forma 2 y escala $\eta$: $e(d)=\dfrac{\eta(2\eta+d)}{\eta+d}$, decreciente hacia $\eta$.

**Demostración · [Teorema 5.10](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html#tr05-e-formas).** Exponencial: $\int_d^\infty e^{-x/\eta}dx=\eta e^{-d/\eta}$, y al dividir por $\bar F(d)=e^{-d/\eta}$ queda $\eta$. Pareto: $\int_d^\infty\left(\tfrac{\eta}{\eta+x}\right)^{\alpha}dx=\dfrac{\eta^\alpha(\eta+d)^{1-\alpha}}{\alpha-1}$, y al dividir por $\eta^\alpha(\eta+d)^{-\alpha}$ queda $(\eta+d)/(\alpha-1)$. Gamma de forma 2: $\bar F(x)=(1+x/\eta)e^{-x/\eta}$ y, con $t=x/\eta$, $\int_d^\infty\bar F=\eta\int_{d/\eta}^\infty(1+t)e^{-t}dt=\eta(2+d/\eta)e^{-d/\eta}$. Al dividir por $(1+d/\eta)e^{-d/\eta}$ resulta $\eta(2\eta+d)/(\eta+d)$. $\blacksquare$

∎

La regla de lectura: **$e(d)$ que crece** significa que cuanto más grande es ya el siniestro, más grande se espera que sea lo que falta: cola pesada. Constante, exponencial. Decreciente, cola más ligera que la exponencial. En la GPD con $\xi<1$, $e(d)=(\beta+\xi d)/(1-\xi)$, también lineal (se obtiene como en la Lomax).

*Diagrama: Las formas de e(d) de cinco familias y el exceso medio observado en los daños a terceros* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html#05-diagrama-5))

En la base de terceros el exceso medio empírico crece: 3 797 sin umbral, 6 661 sobre 5 000, 8 899 sobre 10 000, 14 161 sobre 20 000 y 18 473 sobre 30 000. Es una cola pesada.

## Deducibles, límites y coaseguro: la pérdida por pago y por siniestro

Las pólizas rara vez pagan $X$ entero. Un **deducible** (*deductible*) $d$ deja a cargo del asegurado los primeros $d$ dólares; un **límite** (*policy limit*) $u_{\max}$ pone un techo a la pérdida cubierta; el **coaseguro** (*coinsurance*) paga solo una fracción $\kappa$ de lo cubierto. Dos variables distintas salen de ahí, y confundirlas es el error más frecuente:

- **Por siniestro** (*per loss*): $Y_L=(X-d)_+$, que vale 0 si el siniestro no llega al deducible.
- **Por pago** (*per payment*): $Y_P=X-d$, **condicionada a** $X>d$. Solo cuenta los siniestros que se pagan.

Se escribe $X\wedge d=\min(X,d)$, de modo que $X=(X\wedge d)+(X-d)_+$: lo que retiene el asegurado más lo que paga la aseguradora.

*Diagrama: La pérdida por siniestro como función del monto: cero hasta el deducible, pendiente κ hasta el límite y plana después* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html#05-diagrama-6))

**Proposición 5.11** (la esperanza limitada). $E[X\wedge d]=\int_0^d\bar F(x)\,dx$, y por tanto $E[(X-d)_+]=E[X]-E[X\wedge d]$ y $e(d)=E[(X-d)_+]/\bar F(d)$. La **razón de eliminación de pérdidas** (LER, *loss elimination ratio*) es $E[X\wedge d]/E[X]$.

**Demostración · [Proposición 5.11](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html#tr05-lev).** Como $X\wedge d=\int_0^d\mathbf 1\{x<X\}\,dx$, por Tonelli $E[X\wedge d]=\int_0^d P(X>x)\,dx$. La segunda igualdad es la identidad $X=(X\wedge d)+(X-d)_+$ y la tercera es [Lema 5.9](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html#tr05-lema-e). $\blacksquare$

∎

Para la gamma de forma 2 y escala $\eta$ da $E[X\wedge d]=\eta\left[2-e^{-d/\eta}(2+d/\eta)\right]$. Con la cartera base de Mutual Ejemplo ($\eta=750$):

| deducible | E[X∧d] | LER | por siniestro | por pago | P(X>d) |
|---|---|---|---|---|---|
| 250 | 246,07 | 16,4 % | 1 253,93 | 1 312,50 | 0,955 |
| 500 | 473,17 | 31,5 % | 1 026,83 | 1 200,00 | 0,856 |
| 1 000 | 841,01 | 56,1 % | 658,99 | 1 071,43 | 0,615 |

Con un deducible de 500, la mutual paga en promedio 1 026,83 por **siniestro** y 1 200 por **pago**: el 14,4 % de los siniestros no genera pago. El pago medio **baja** al subir el deducible porque $e(d)$ de la gamma decrece. Con la Pareto de la misma media, en cambio, el pago medio es 1 833,33 con $d=500$ y 2 166,67 con $d=1\,000$: **sube** con el deducible.

*Diagrama: La esperanza limitada es el área bajo la cola hasta d: con un deducible de 500, la zona retenida y la que paga la mutual* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html#05-diagrama-7))

> **Laboratorio interactivo: Mueve el deducible y mira la distribución del pago y su exceso medio**
>
> Elige la severidad del auto (gamma) o la Pareto y mueve $d$. El histograma muestra los pagos simulados, con la media por siniestro y por pago marcadas; la segunda curva es $e(d)$. ¿Con cuál severidad sube el pago medio al subir el deducible?
>
> 20 000 siniestros simulados. Las barras incluyen solo los que superan el deducible (los pagos).
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html#05-lab-3

Con límite y coaseguro, el pago por siniestro es $Y_L=\kappa\,[(X\wedge u_{\max})-(X\wedge d)]$. Su esperanza es $\kappa\,(E[X\wedge u_{\max}]-E[X\wedge d])$, y por pago se divide por $\bar F(d)$.

**Proposición 5.12** (la capa entre el deducible y el límite). Si $0\le d<u_{\max}$,

$$
E[Y_L]=\kappa\int_d^{u_{\max}}\bar F(x)\,dx,\qquad E[Y_L^2]=2\kappa^2\int_d^{u_{\max}}(x-d)\,\bar F(x)\,dx .
$$

**Demostración · [Proposición 5.12](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html#tr05-capa).** La primera sale de [Proposición 5.11](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html#tr05-lev) aplicada dos veces. Para la segunda, con $Z=(X\wedge u_{\max})-(X\wedge d)$, se tiene $Z^2=\int_0^{Z}2z\,dz=\int_0^{u_{\max}-d}2z\,\mathbf 1\{Z>z\}\,dz$. Para $0\le z<u_{\max}-d$, $Z>z$ equivale a $X>d+z$. Por Tonelli, $E[Z^2]=\int_0^{u_{\max}-d}2z\,\bar F(d+z)\,dz$, y el cambio $x=d+z$ da la fórmula. $\blacksquare$

∎

Con $d=500$, $u_{\max}=4\,000$ y $\kappa=0{,}8$, la mutual paga en promedio 800,22 por siniestro (desviación 753,08) y 935,17 por pago. Sin deducible ni coaseguro y con el mismo límite, 1 473,45: el límite de 4 000 casi no recorta la gamma.

Un detalle que la práctica olvida: **la inflación**. Si los montos suben un 10 % y el deducible queda fijo, el pago esperado sube **más** del 10 %.

**Proposición 5.13** (inflación con deducible fijo). Si $X'=(1+i)X$, entonces $E[(X'-d)_+]=(1+i)\,E\!\left[\left(X-\tfrac{d}{1+i}\right)_+\right]$.

**Demostración · [Proposición 5.13](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html#tr05-inflacion).** $((1+i)X-d)_+=(1+i)\left(X-\frac{d}{1+i}\right)_+$ porque $1+i>0$; se toma esperanza. $\blacksquare$

∎

Con $d=500$ y 10 % de inflación, el pago por siniestro de la gamma pasa de 1 026,83 a 1 172,82: sube un 14,2 %, porque más siniestros superan el deducible y los que ya lo superaban crecen.

> **Laboratorio interactivo: Límite y coaseguro: agrega un tope y un porcentaje y mira la pérdida por pago y por siniestro**
>
> Mueve el deducible, el límite y el porcentaje que paga la mutual, y agrega inflación. La figura muestra la función de pago y la cola de la severidad; la lectura da las dos esperanzas y la parte de la pérdida que queda fuera.
>
> El área sombreada entre d y u máx, multiplicada por κ, es el pago esperado por siniestro. La inflación multiplica los montos; d y u máx quedan fijos.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html#05-lab-4

## Ajuste por máxima verosimilitud y comparación de familias

Se tienen $x_1,\dots,x_n$ y una familia con parámetros $\phi$. La **máxima verosimilitud** (MV, *maximum likelihood*) elige el $\phi$ que maximiza $\ell(\phi)=\sum_i\ln f(x_i;\phi)$ ([Inferencia](https://aaramirez.github.io/mate-inferencia/03-metodos-de-estimacion.html)). En dos familias hay fórmula.

**Proposición 5.14** (máxima verosimilitud de la exponencial y la lognormal). Para la exponencial, $\hat\eta=\bar x$. Para la lognormal, con $y_i=\ln x_i$, $\hat\mu_\ell=\bar y$ y $\hat\sigma_\ell^2=\frac1n\sum(y_i-\bar y)^2$.

**Demostración · [Proposición 5.14](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html#tr05-mv).** Exponencial: $\ell=-n\ln\eta-\sum x_i/\eta$; $\ell'(\eta)=-n/\eta+\sum x_i/\eta^2=0$ da $\eta=\bar x$, y $\ell'$ cambia de positiva a negativa, así que es un máximo. Lognormal: la densidad es $\frac{1}{x\sigma_\ell\sqrt{2\pi}}e^{-(\ln x-\mu_\ell)^2/(2\sigma_\ell^2)}$, así que $\ell=-\sum y_i-\frac n2\ln(2\pi\sigma_\ell^2)-\frac{1}{2\sigma_\ell^2}\sum(y_i-\mu_\ell)^2$. El primer sumando no depende de los parámetros: es la verosimilitud normal de los logaritmos, cuyo máximo está en la media y la varianza (dividida por $n$) de los $y_i$. $\blacksquare$

∎

Las demás se resuelven con un método numérico. Con datos **truncados** (la base solo registra siniestros por encima del deducible $d$), cada observación aporta $f(x_i)/\bar F(d)$; con datos **censurados** en el límite $u_{\max}$ (se sabe que superó, no cuánto), aporta $\bar F(u_{\max})$. Ignorarlo sesga el ajuste.

Para comparar familias con distinto número $p$ de parámetros se usa el **criterio de información de Akaike** (AIC, *Akaike information criterion*), $\mathrm{AIC}=2p-2\hat\ell$: menor es mejor.

*Diagrama: El camino de ajustar una severidad: mirar la cola, ajustar varias familias, comparar AIC y gráficos, y decidir por la pregunta* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html#05-diagrama-8))

> **Laboratorio interactivo: Ajuste por máxima verosimilitud: ajusta cuatro familias a la misma muestra y compáralas en gráficos cuantil-cuantil**
>
> La muestra son los daños a terceros del gremio (o una simulada de la familia que elijas, con semilla 2026). El laboratorio ajusta gamma, lognormal, Weibull y Pareto II, muestra el AIC y el cuantil 99,9 % de cada una y sus gráficos cuantil-cuantil. **Apuesta** cuál ganará antes de revelar.
>
> Ejes en escala logarítmica. Un punto debajo de la diagonal dice que el modelo predice un monto mayor que el observado; arriba, menor.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html#05-lab-5

En los 3 030 daños a terceros:

| familia | parámetros | AIC | cuantil 99 % | cuantil 99,9 % |
|---|---|---|---|---|
| lognormal | 2 | **55 248** | 23 710 | 52 363 |
| Burr XII | 3 | 55 293 | 38 316 | 180 583 |
| Pareto II (Lomax) | 2 | 55 680 | 23 867 | 50 315 |
| Weibull | 2 | 55 957 | 19 118 | 29 779 |
| exponencial | 1 | 56 008 | 17 486 | 26 229 |
| gamma | 2 | 56 010 | 17 542 | 26 332 |
| **observado** |  |  | **27 009** | **67 815** |

Gana la lognormal por 45 puntos. Pero mira las dos últimas columnas: la Burr, casi empatada en AIC, da un cuantil 99,9 % tres veces y media mayor. Sus formas $c\approx1{,}83$ y $k\approx0{,}81$ equivalen a un índice de cola $ck\approx1{,}49$: **varianza infinita**. Dos modelos que ajustan casi igual dicen cosas opuestas sobre el siniestro grande.

**Observación 5.15** (El modelo verdadero). Los datos son simulados: un 92 % sale de una lognormal cortada en 10 000 y un 8 % de 10 000 más una GPD con $\xi=0{,}4$ y $\beta=6\,000$. El cuantil 99,9 % verdadero es 81 562: la lognormal lo **subestima** en un tercio y la Burr lo **sobreestima** en más del doble. El [capítulo 16](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html) ajusta solo la cola con la GPD y recupera un $\xi$ cercano a 0,38.

La razón es aritmética: la verosimilitud es una suma sobre **todas** las observaciones y 2 794 de las 3 030 (el 92 %) están por debajo de 10 000. El AIC lo decide el cuerpo, no la cola.

*Diagrama: Gráficos cuantil-cuantil de cuatro familias sobre los daños a terceros: donde los puntos se alejan de la diagonal, el modelo se equivoca* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html#05-diagrama-9))

Un **gráfico cuantil-cuantil** (QQ, *quantile-quantile plot*) pone el cuantil teórico $F^{-1}\!\left(\frac{i-1/2}{n}\right)$ frente a la observación ordenada $x_{(i)}$. Si el modelo es bueno, los puntos siguen la diagonal. Los extremos de la derecha son los que importan.

*Diagrama: La cola empírica de los daños a terceros y las de tres ajustes, en ejes logarítmicos: coinciden en el cuerpo y se separan donde importa* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html#05-diagrama-10))

### Práctica (en la terminal): Ajusta con `fitdistrplus` en R una lognormal, una gamma y una Pareto a un conjunto público de siniestros y compara sus AIC

Los datos son `danishuni`, 2 167 incendios daneses de 1980 a 1990 (millones de coronas, a precios de 1985), que vienen **dentro** del paquete `fitdistrplus`. No hace falta `CASdatasets`, que no está en **CRAN** (*Comprehensive R Archive Network*, el repositorio oficial de paquetes de R). La Pareto II se toma de `actuar`. Corre en R instalado o en [webR](https://webr.r-wasm.org/latest/) (sin instalar nada), donde funcionan los dos paquetes. Trabajas en la carpeta `riesgo` del [cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html); este guion no usa `tr.py`.

1. Si usas R instalado, instala los paquetes una vez.

```
Rscript -e "install.packages(c('fitdistrplus','actuar'), repos='https://cloud.r-project.org')"
```

2. Guarda este guion como `severidad.R`. En webR, pégalo en el editor y ejecútalo; antes instala con `webr::install(c("fitdistrplus","actuar"))`.

```
# Cap. 5: lognormal, gamma y Pareto para los incendios daneses (danishuni, millones de coronas)
library(fitdistrplus)
library(actuar)            # dpareto, ppareto, qpareto (Pareto II: shape y scale)

data(danishuni)
x <- danishuni$Loss
cat("n =", length(x), " media =", round(mean(x), 3), " mediana =", round(median(x), 3),
    " máximo =", round(max(x), 1), "\n")

f_ln <- fitdist(x, "lnorm")
f_ga <- fitdist(x, "gamma", lower = c(0, 0))
f_pa <- fitdist(x, "pareto", start = list(shape = 2, scale = 2), lower = c(0, 0))
ajustes <- list(lognormal = f_ln, gamma = f_ga, Pareto = f_pa)

for (nm in names(ajustes)) {
  a <- ajustes[[nm]]
  cat(nm, ":", paste(names(a$estimate), round(a$estimate, 4), collapse = "  "),
      "  logver =", round(a$loglik, 1), "  AIC =", round(a$aic, 1), "\n")
}

# estos datos solo registran incendios de 1 millón o más: la Pareto simple parte justo de ahí
alfa <- length(x) / sum(log(x))
ll <- sum(dpareto1(x, alfa, min = 1, log = TRUE))
cat("mínimo =", round(min(x), 3), "  Pareto simple desde 1: alfa =", round(alfa, 4), "  logver =", round(ll, 1),
    "  AIC =", round(2 - 2 * ll, 1), "  P(X > 20) =", round(ppareto1(20, alfa, min = 1, lower.tail = FALSE), 5),
    "  cuantil 99 % =", round(qpareto1(0.99, alfa, min = 1), 2), "\n")

# la cola: probabilidad de superar 10, 20 y 50 millones, y cuantil 99 %
for (u in c(10, 20, 50)) {
  cat("P(X >", u, "): empírica", round(mean(x > u), 5),
      " lognormal", round(plnorm(u, f_ln$estimate[1], f_ln$estimate[2], lower.tail = FALSE), 5),
      " gamma", round(pgamma(u, f_ga$estimate[1], f_ga$estimate[2], lower.tail = FALSE), 5),
      " Pareto", round(ppareto(u, f_pa$estimate[1], scale = f_pa$estimate[2], lower.tail = FALSE), 5), "\n")
}
cat("cuantil 99 %: empírico", round(unname(quantile(x, 0.99)), 2),
    " lognormal", round(qlnorm(0.99, f_ln$estimate[1], f_ln$estimate[2]), 2),
    " gamma", round(qgamma(0.99, f_ga$estimate[1], f_ga$estimate[2]), 2),
    " Pareto", round(qpareto(0.99, f_pa$estimate[1], scale = f_pa$estimate[2]), 2), "\n")

png("severidad.png", width = 900, height = 450)
par(mfrow = c(1, 2))
qqcomp(ajustes, legendtext = names(ajustes), main = "Cuantil-cuantil", xlogscale = TRUE, ylogscale = TRUE)
# cola en escala log-log
o <- sort(x); s <- 1 - (seq_along(o) - 0.5) / length(o)
plot(o, s, log = "xy", pch = 16, cex = 0.5, xlab = "monto", ylab = "P(X > monto)", main = "Cola")
u <- exp(seq(log(1), log(max(x)), length.out = 200))
lines(u, plnorm(u, f_ln$estimate[1], f_ln$estimate[2], lower.tail = FALSE), col = "blue")
lines(u, pgamma(u, f_ga$estimate[1], f_ga$estimate[2], lower.tail = FALSE), col = "darkgreen")
lines(u, ppareto(u, f_pa$estimate[1], scale = f_pa$estimate[2], lower.tail = FALSE), col = "red")
lines(u, ppareto1(u, alfa, min = 1, lower.tail = FALSE), col = "red", lty = 2)
legend("bottomleft", c("lognormal", "gamma", "Pareto", "Pareto simple"),
       col = c("blue", "darkgreen", "red", "red"), lty = c(1, 1, 1, 2))
dev.off()
```

3. Córrelo.

```
Rscript severidad.R
```

**Qué observar:** que la lognormal gana a la gamma y a la Pareto II (AIC 8 120 frente a 9 538 y 9 250), pero da a un incendio de más de 20 millones una probabilidad de 0,0010 cuando se observó 0,0166. Que la Pareto simple desde 1 millón, con un solo parámetro, baja el AIC a 6 708: los datos solo registran pérdidas de un millón o más, y los otros tres modelos ignoran esa truncación. Que aun así su cuantil 99 % (37,5) supera al observado (26,0): ningún modelo es la cola.

## Ejercicios

**Ejercicio 5.1** ★☆☆. En la Pareto del hilo ($\alpha=2{,}5$, $\eta=2\,250$), calcula la media, la desviación y la probabilidad de superar 10 000. Compárala con la gamma de la cartera base, que vale $2{,}3\cdot10^{-5}$.

**Pista.** Usa [Teorema 5.8](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html#tr05-momentos-pareto) y $\bar F(x)=(\eta/(\eta+x))^\alpha$.

**Solución.** $E[X]=2\,250/1{,}5=1\,500$. $\operatorname{Var}=2\,250^2\cdot2{,}5/(1{,}5^2\cdot0{,}5)=11\,250\,000$, desviación 3 354. $\bar F(10\,000)=(2\,250/12\,250)^{2{,}5}=0{,}01446$: unas 620 veces la de la gamma, con la misma media.

**Ejercicio 5.2** ★☆☆. Con el deducible de 500 y la gamma base, calcula la LER y el pago esperado por siniestro y por pago a partir de $E[X\wedge 500]=473{,}17$ y $P(X>500)=0{,}8557$.

**Pista.** LER $=E[X\wedge d]/E[X]$; por pago se divide por $P(X>d)$.

**Solución.** LER $=473{,}17/1\,500=31{,}5\,\%$. Por siniestro, $1\,500-473{,}17=1\,026{,}83$. Por pago, $1\,026{,}83/0{,}8557=1\,200$.

**Ejercicio 5.3** ★★☆. Demuestra que si $e(d)=\eta$ para todo $d\ge0$ y $X$ es continua, entonces $X$ es exponencial de media $\eta$.

**Pista.** Define $G(d)=\int_d^\infty\bar F$. ¿Qué ecuación diferencial cumple?

**Solución.** Por [Lema 5.9](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html#tr05-lema-e), $G(d)=\eta\,\bar F(d)$. Como $G'(d)=-\bar F(d)$, resulta $G'=-G/\eta$, cuya solución es $G(d)=G(0)e^{-d/\eta}$, con $G(0)=E[X]=\eta$. Entonces $\bar F(d)=G(d)/\eta=e^{-d/\eta}$.

**Ejercicio 5.4** ★★☆. Calcula $E[X\wedge d]$ de la Lomax con $\alpha>1$ y comprueba el valor 389,89 para $d=500$ con los parámetros del hilo.

**Pista.** Integra $\bar F$ de 0 a $d$.

**Solución.** $\int_0^d(\eta/(\eta+x))^\alpha dx=\dfrac{\eta}{\alpha-1}\left[1-\left(\dfrac{\eta}{\eta+d}\right)^{\alpha-1}\right]$. Con $\eta=2\,250$, $\alpha=2{,}5$, $d=500$: $1\,500\,[1-(2\,250/2\,750)^{1{,}5}]=1\,500\cdot0{,}25993=389{,}89$.

**Ejercicio 5.5** ★★☆. ¿Por qué el pago medio **por pago** de la gamma baja al subir el deducible y el de la Pareto sube? Calcula ambos con $d=1\,000$.

**Pista.** El pago medio por pago es $e(d)$.

**Solución.** $e(d)$ de la gamma de forma 2 es $750\cdot2\,500/1\,750=1\,071{,}43$, decreciente; el de la Pareto es $(2\,250+1\,000)/1{,}5=2\,166{,}67$, creciente. En la gamma la cola se comporta como exponencial de escala 750 y haber llegado a 1 000 deja poco por venir; en la Pareto, haber llegado a $d$ indica que el siniestro es de los grandes.

**Ejercicio 5.6** ★★☆. Demuestra que si $X$ es Lomax de parámetros $\alpha,\eta$, el exceso $X-d$ dado $X>d$ es Lomax de parámetros $\alpha,\eta+d$.

**Pista.** Calcula $P(X-d>y\mid X>d)$.

**Solución.** $\dfrac{\bar F(d+y)}{\bar F(d)}=\left(\dfrac{\eta+d}{\eta+d+y}\right)^{\alpha}$: la misma forma con escala $\eta+d$. La media es $(\eta+d)/(\alpha-1)$, que confirma [Teorema 5.10](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html#tr05-e-formas).

**Ejercicio 5.7** ★★★. Demuestra que la Weibull con $\tau<1$ tiene cola pesada y con $\tau\ge1$ cola ligera.

**Pista.** Escribe $M_X(r)=\int_0^\infty e^{ry}f(y)\,dy$ y mira el exponente $ry-(y/\eta)^\tau$.

**Solución.** $E[e^{rX}]=1+\int_0^\infty re^{ry}\bar F(y)\,dy=1+r\int_0^\infty e^{ry-(y/\eta)^\tau}dy$. Si $\tau<1$, $ry-(y/\eta)^\tau\to\infty$ para todo $r>0$ y diverge. Si $\tau>1$, el exponente tiende a $-\infty$ más rápido que $-y$, así que converge para todo $r$. Si $\tau=1$, converge cuando $r<1/\eta$.

**Ejercicio 5.8** ★★★. Una base registra solo siniestros mayores que el deducible $d$, con severidad exponencial de escala $\eta$. Halla el estimador de MV de $\eta$. ¿Qué pasa si se ignora la truncación?

**Pista.** La densidad observada es $f(x)/\bar F(d)$ para $x>d$.

**Solución.** La densidad condicional es $\frac1\eta e^{-(x-d)/\eta}$: el exceso es exponencial de escala $\eta$ (no tiene memoria), y $\hat\eta=\bar x-d$. Ignorando la truncación se obtendría $\bar x=\hat\eta+d$, que sobrestima la escala en exactamente $d$.

## Con la IA

### Prompt para la IA: Revisa mi elección de familia

```
Te doy una muestra resumida (n, media, mediana, máximo, el exceso medio a varios umbrales) y los AIC de cuatro familias ajustadas. Dime qué familia recomendarías y por qué, qué pregunta de negocio cambiaría tu respuesta, qué no puedes saber con estos datos y qué comprobaciones harías sobre truncación y censura. No inventes cifras que no te haya dado.
```

## La idea clave

La severidad se describe con $\bar F$, y la pregunta es cuán rápido cae. La exponencial, la gamma y la Weibull con $\tau\ge1$ son de cola ligera; la lognormal tiene todos los momentos pero cola pesada; la Pareto solo tiene momentos de orden menor que $\alpha$. El exceso medio $e(d)$ lo delata: constante en la exponencial, creciente en las colas pesadas. Con deducible, límite y coaseguro se distingue la pérdida por siniestro de la pérdida por pago, y todo sale de integrar la cola. La máxima verosimilitud ajusta bien el cuerpo, donde están casi todos los datos, y por eso el AIC no decide lo que pasa en el extremo.

*La familia de la severidad se elige por la cola, porque es la cola la que arruina a la aseguradora.*

## Pruébate

### Pruébate

- **¿Qué significa que $X$ tenga cola pesada?**
  Respuesta: Que $E[e^{rX}]=\infty$ para todo $r>0$.
- **¿Para qué $\alpha$ tiene varianza finita la Lomax?**
  Respuesta: Para $\alpha>2$.
- **¿Cuánto vale $e(d)$ de una exponencial de media 1 500?**
  Respuesta: 1 500, para todo $d$.
- **¿En qué se diferencian la pérdida por siniestro y por pago?**
  Respuesta: La primera cuenta ceros; la segunda condiciona a $X>d$ y es $(X-d)_+$ dividido por $P(X>d)$ en esperanza.
- **¿Por qué la lognormal gana por AIC y aun así subestima la cola?**
  Respuesta: Porque el AIC lo decide el cuerpo, donde está el 92 % de los datos.
- **¿Qué pasa con el pago por siniestro si hay inflación y el deducible no cambia?**
  Respuesta: Sube más que la inflación.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es un estimador de Kaplan-Meier y cuándo sirve con pérdidas censuradas?
   Pista: busca «Kaplan-Meier estimator».
2. ¿Qué mide el estadístico de Kolmogorov-Smirnov y en qué se diferencia del de Anderson-Darling para la cola?
   Pista: busca «Anderson-Darling test».
3. ¿Qué es una distribución compuesta por empalme (*spliced*) y por qué se usa en severidad?
   Pista: busca «composite lognormal-Pareto model».
4. ¿Qué es un índice de precios de construcción o de reparación y cómo se usa para traer siniestros viejos a moneda de hoy?
   Pista: busca «claims inflation indexation».

## Para saber más

### Para saber más

- [actuar: modelado de la pérdida (viñeta, CRAN)](https://cran.r-project.org/web/packages/actuar/vignettes/modeling.pdf) · las familias, la esperanza limitada y el ajuste en R
- [fitdistrplus: viñeta](https://cran.r-project.org/web/packages/fitdistrplus/vignettes/fitdistrplus_vignette.html) · el ajuste, los gráficos y los datos danishuni de la práctica
- [Distribución de Lomax (Wikipedia)](https://en.wikipedia.org/wiki/Lomax_distribution) · la Pareto II, en inglés
- [Distribución de Burr (Wikipedia)](https://en.wikipedia.org/wiki/Burr_distribution) · la familia de dos formas, en inglés
- [SciPy: burr12](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.burr12.html) · la parametrización que usa Python
- [Distribuciones de cola pesada (Wikipedia)](https://en.wikipedia.org/wiki/Heavy-tailed_distribution) · definiciones y subclases, en inglés
- [Probabilidad: modelos continuos](https://aaramirez.github.io/mate-probabilidad/09-modelos-continuos.html) · exponencial, gamma y lognormal desde cero
