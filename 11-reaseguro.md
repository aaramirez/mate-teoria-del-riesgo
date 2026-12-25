---
titulo: "El reaseguro: formas y primas"
curso: "Teoría del riesgo"
posicion: "Capítulo 11 de 20"
url: https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# El reaseguro: formas y primas

*A Mutual Ejemplo, Reaseguros Ejemplo le ofrece tres formas de quitarse riesgo por la misma prima pura de 4 121 dólares al año. Con una cuota parte la desviación típica que la mutual conserva baja de 12 990 a 12 277; con un exceso de pérdida por siniestro, a 11 697; con un *stop loss* sobre el total anual, a 8 040. El capítulo define los contratos, calcula sus primas y varianzas y demuestra por qué el *stop loss* gana esa comparación, y por qué no siempre se compra. Los datos son ficticios.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html.

El material de Matemática está en proceso de curado: puede tener errores.

Los capítulos anteriores calcularon cuánto puede costar un año: la distribución del total de la cartera está en el [modelo colectivo](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html). Si ese total es demasiado incierto para el capital que hay, la aseguradora puede **comprar un seguro para sí misma**. Ese contrato se llama reaseguro, y este capítulo responde tres preguntas: qué formas tiene, cuánto cuesta cada una y cuánta incertidumbre deja.

**Observación 11.1** (El caso de Mutual Ejemplo). **Mutual Ejemplo** es una mutual ficticia de 500 vehículos, propiedad de sus socios; **Belisario Montilla** es su actuario y **Reaseguros Ejemplo**, la reaseguradora que le hace ofertas. En 2027 espera $\lambda=50$ siniestros, con montos gamma de forma 2 y escala 750 (media 1 500), pérdida esperada de 75 000, prima de 90 000 y capital de 20 000.

> **Imagínalo así.** Una panadería pequeña que hace un pedido enorme para una boda no lo rechaza: pide a otra panadería que hornee una parte. Puede pasarle la mitad de cada tanda, o solo lo que exceda de lo que su horno aguanta. El cliente sigue tratando con la primera, que responde por todo, y las dos se reparten el trabajo y el precio.

## Principios de la división de los riesgos y el pleno de retención

El **reaseguro** (*reinsurance*) es un contrato por el que una aseguradora, la **cedente** (*ceding company*), transfiere a otra, la reaseguradora, una parte de las pérdidas de sus pólizas a cambio de una prima. El asegurado no es parte de ese contrato: la cedente sigue debiéndole el pago completo. Lo que la cedente conserva se llama **retención** (*retention*) y lo que traspasa, **cesión** (*cession*).

**Definición 11.2** (reparto de una pérdida). Sea $X\ge0$ una pérdida (un siniestro, o el total $S$ del año). Un **contrato de reaseguro** es una regla que la divide en una parte retenida $R$ y una cedida $Z$ con

$$
X=R+Z,\qquad 0\le R\le X,\qquad 0\le Z\le X.\tag{11.1}
$$

Su **prima pura** es $E[Z]$ y la prima que cobra la reaseguradora es esa cantidad más un recargo.

La regla más importante sale de [(11.1)](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#eq:tr11-reparto) sin ninguna cuenta: **el reaseguro no cambia la pérdida total, solo decide quién paga cada dólar**. Como la suma es exacta en cada año posible, también $E[X]=E[R]+E[Z]$. Lo que sí cambia es la **forma** de lo que queda en cada balance.

Dividir sirve porque el azar de una cartera es pequeño respecto de su tamaño solo cuando hay muchas pérdidas parecidas. Una póliza mucho mayor que las demás aporta por sí sola una gran parte de la varianza, porque la varianza crece con el **cuadrado** del monto. La práctica tradicional es fijar un **pleno de retención** (*retention limit*): el monto máximo que la aseguradora conserva de cada riesgo, y ceder lo que pase de ahí. Cuánto debe valer el pleno es la pregunta del [capítulo 12](https://aaramirez.github.io/mate-teoria-del-riesgo/12-solvencia-y-retencion.html).

**Ejemplo 11.3** (cuánto pesa una póliza grande). En el seguro de vida de grupo de los conductores (30 personas), el [modelo individual](https://aaramirez.github.io/mate-teoria-del-riesgo/04-modelo-individual.html) suma $q_i(1-q_i)S_i^2$ por persona. Cinco conductores con $q=0{,}05$ y 40 000 asegurados aportan $5\cdot0{,}05\cdot0{,}95\cdot40\,000^2=380$ millones; los otros 25, con 10 000 y 20 000, aportan $29{,}4+116{,}4=145{,}8$ millones. **Cinco pólizas de treinta explican el 72 % de la varianza.** Recortar esas cinco es mucho más eficaz que recortar todas por igual.

*Diagrama: **Elegir un reaseguro, paso a paso.** Primero se mide el riesgo bruto, luego se define qué se quiere proteger (la suma por riesgo, el número de grandes siniestros o el total del año), se cotiza y se compara lo que queda con el capital.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#11-diagrama-1))

Las formas se agrupan en dos familias. En el reaseguro **proporcional** (*proportional*), la cedente y la reaseguradora se reparten prima y siniestros en una misma proporción. En el **no proporcional** (*non-proportional*), la reaseguradora paga solo lo que supere cierto umbral, y su prima se calcula aparte.

*Diagrama: **Las cuatro formas del capítulo.** A la izquierda, lo que se reparte en proporción; a la derecha, lo que se cede solo por encima de un umbral, por siniestro o sobre el total del año.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#11-diagrama-2))

> **Laboratorio interactivo: Elige el contrato y la retención y mira cómo se corta la distribución de lo retenido y lo cedido**
>
> Arranca con un exceso de pérdida de prioridad 3 000 sobre la cartera base: prima pura 4 121,02 y desviación retenida 11 696,67. Cambia de contrato y de retención y compara las tres distribuciones del año: la bruta, la retenida y la cedida. ¿Con qué contrato la cola retenida se corta en seco?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#11-lab-1

## Reaseguro proporcional: cuota parte y excedente

En la **cuota parte** (*quota share*) la cedente conserva la fracción $\alpha\in[0,1]$ de **cada** siniestro y cede $1-\alpha$: $R=\alpha X$, $Z=(1-\alpha)X$, y también en esa proporción se reparte la prima. A cambio, la reaseguradora suele pagar a la cedente una **comisión** (*ceding commission*) que cubre gastos de adquisición.

**Proposición 11.4** (la cuota parte encoge sin cambiar la forma). Con $R=\alpha S$, $\alpha>0$: $E[R]=\alpha E[S]$, $\operatorname{Var}(R)=\alpha^2\operatorname{Var}(S)$, y el coeficiente de variación y la asimetría de $R$ son los de $S$. Además $P(R>\alpha x)=P(S>x)$.

**Demostración · [Proposición 11.4](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#tr11-cuota).** $E[\alpha S]=\alpha E[S]$ y $\operatorname{Var}(\alpha S)=\alpha^2\operatorname{Var}(S)$. El coeficiente de variación es $\sqrt{\operatorname{Var}}/E$, y los factores $\alpha$ se cancelan; la asimetría es $E[(R-E R)^3]/\operatorname{Var}(R)^{3/2}$, donde se cancela $\alpha^3$. Por último, $\alpha S>\alpha x$ si y solo si $S>x$. $\blacksquare$

∎

La cuota parte es la forma más simple de administrar, y la proporción $\operatorname{sd}/E$ (17,3 % en la cartera) queda intacta: reduce el **tamaño** del riesgo, no su forma. Sirve para quien necesita liberar capital ya, o no tiene datos para tarificar la cola.

El **excedente** (*surplus*) usa la suma asegurada de cada póliza. Se fija un pleno $M$ y, si la póliza asegura $S_i$, se cede la fracción

$$
c_i=\frac{\min\bigl((S_i-M)_+,\;nM\bigr)}{S_i},\tag{11.2}
$$

donde $n$ es el número de **plenos** (*lines*) que admite el contrato y $(y)_+=\max(y,0)$. Esa misma fracción se aplica a la prima y a los siniestros de la póliza. Las pólizas pequeñas ($S_i\le M$) se quedan enteras.

**Proposición 11.5** (el excedente iguala las sumas retenidas). La suma retenida de la póliza $i$ es $S_i(1-c_i)=S_i-\min\bigl((S_i-M)_+,nM\bigr)$. Si $S_i\le(n+1)M$, vale $\min(S_i,M)$; si todas las sumas son iguales, el excedente es una cuota parte.

**Demostración · [Proposición 11.5](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#tr11-excedente).** La primera igualdad es [(11.2)](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#eq:tr11-excedente) multiplicada por $S_i$. Si $S_i\le M$ el mínimo es cero y queda $S_i$. Si $M<S_i\le(n+1)M$, entonces $S_i-M\le nM$, el mínimo es $S_i-M$ y queda $M$. Con sumas iguales, $c_i$ es el mismo para todas y $R=(1-c)X$. $\blacksquare$

∎

**Ejemplo 11.6** (el grupo de conductores con pleno de 10 000). Las pólizas de 10 000 no ceden nada; las de 20 000 ceden la mitad; las de 40 000, el 75 %. La pérdida esperada bruta es 19 000 y se ceden 10 500; la desviación retenida baja de 22 930 a 9 069. Si el contrato admite solo 2 plenos, las pólizas de 40 000 ceden 20 000 (la mitad), se retienen 20 000 de cada una y la desviación retenida es 12 390.

*Diagrama: **El excedente, póliza por póliza.** Cada barra es la suma asegurada: la parte de abajo se retiene y la de arriba se cede. Con pleno de 10 000, la fracción cedida depende del tamaño.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#11-diagrama-4))

> **Laboratorio interactivo: Excedente: fija el pleno y mira la proporción cedida de cada póliza según su suma asegurada**
>
> Arranca en un pleno de 10 000 sobre los tres grupos del seguro de vida (10 000, 20 000 y 40 000). Mueve el pleno y el número de plenos y mira qué fracción cede cada grupo y cuánto baja la desviación retenida. ¿Qué pleno deja sin ceder a las pólizas de 20 000?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#11-lab-2

## Reaseguro no proporcional: exceso de pérdida y *stop loss*

Aquí la reaseguradora no comparte los siniestros pequeños: entra solo cuando se supera un umbral.

**Definición 11.7** (exceso de pérdida y stop loss). El **exceso de pérdida** (*excess of loss*, XL) por siniestro, de **prioridad** $M$, deja a la cedente $X_i\wedge M=\min(X_i,M)$ de cada siniestro y cede $(X_i-M)_+$. El ***stop loss*** de prioridad $d$ se aplica al total del año: la cedente retiene $S\wedge d$ y cede $(S-d)_+$.

Una **capa** (*layer*) de $L$ en exceso de $M$, que se escribe «$L$ xs $M$», paga $\min\bigl((X-M)_+,L\bigr)$: la reaseguradora también tiene un tope. Los contratos de catástrofes se venden así, por evento, y se estudian en [modelos de catástrofes](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html). En este capítulo los topes no se consideran.

La diferencia entre las dos formas es **qué** se protege. El XL corta cada siniestro grande; un año con muchos siniestros medianos pasa entero a la cedente. El *stop loss* mira el total: cubre tanto un siniestro enorme como una acumulación de pequeños.

*Diagrama: **Cuánto retiene la cedente según la pérdida bruta.** La cuota parte es una recta con pendiente menor que uno; el XL (sobre un siniestro) y el *stop loss* (sobre el total) se aplanan en su prioridad.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#11-diagrama-3))

*Diagrama: **El exceso de pérdida corta la distribución de un siniestro.** La parte de la densidad gamma por debajo de la prioridad se queda entera; la masa que la supera se acumula en $M$ para la cedente, y lo que sobra es de la reaseguradora.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#11-diagrama-5))

## Prima de reaseguro según la modalidad

La reaseguradora cobra la pérdida cedida esperada más un recargo, con los [principios de prima](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html) del capítulo 3. En los contratos proporcionales, lo usual es ceder la **parte de la prima original**: con cuota parte se ceden $(1-\alpha)\cdot90\,000$ y la reaseguradora devuelve una comisión. En los no proporcionales la prima se calcula con la cola de la pérdida, que es donde la cuenta se vuelve interesante.

**Proposición 11.8** (prima pura de un exceso de pérdida). Con siniestros i.i.d. de media finita e independientes de $N$, la prima pura anual del XL de prioridad $M$ es $E[N]\,E[(X-M)_+]$, con

$$
E[(X-M)_+]=\int_M^\infty\bar F(x)\,dx .\tag{11.3}
$$

Para la severidad gamma de forma 2 y escala $\beta$, $E[(X-M)_+]=e^{-M/\beta}(M+2\beta)$.

**Demostración · [Proposición 11.8](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#tr11-prima-xl).** La cedida anual es $\sum_{i\le N}(X_i-M)_+$, y por el teorema de momentos de una suma aleatoria del [capítulo 7](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html) su media es $E[N]E[(X-M)_+]$. Para la fórmula, $(x-M)_+=\int_M^\infty\mathbf 1\{t<x\}\,dt$; al tomar esperanzas y cambiar el orden (todo es positivo) queda $\int_M^\infty P(X>t)\,dt$. Para la gamma de forma 2, $\bar F(x)=e^{-x/\beta}(1+x/\beta)$ (derivando se recupera la densidad $xe^{-x/\beta}/\beta^2$), y

$$
\int_M^\infty e^{-x/\beta}\Bigl(1+\frac x\beta\Bigr)dx=\beta e^{-M/\beta}+\beta e^{-M/\beta}\Bigl(\frac M\beta+1\Bigr)=e^{-M/\beta}(M+2\beta).\qquad\blacksquare
$$

∎

Con $\beta=750$ y $M=3\,000$: $e^{-4}\cdot4\,500=82{,}42$ por siniestro y $50\cdot82{,}42=4\,121{,}02$ al año. Con la prioridad en 2 000 son 12 159,60 y en 5 000 apenas 413,61: la cola de una gamma cae muy rápido.

**Proposición 11.9** (prima pura del stop loss). Sea $\pi(d)=E[(S-d)_+]$, con $E[S]$ finita. Entonces $\pi(d)=\int_d^\infty P(S>x)\,dx$, es decreciente y convexa, con derivada por la derecha $\pi'(d)=-P(S>d)$. En una malla de paso $h$ con $S$ concentrada en múltiplos de $h$,

$$
\pi(d+h)=\pi(d)-h\,P(S>d).\tag{11.4}
$$

**Demostración · [Proposición 11.9](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#tr11-prima-sl).** La primera igualdad es [(11.3)](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#eq:tr11-exceso) con $S$. La integral de $x\mapsto P(S>x)\ge0$ desde $d$ es decreciente en $d$; como $P(S>x)$ es no creciente y continua por la derecha, la derivada por la derecha es $-P(S>d)$, que crece con $d$, y por eso $\pi$ es convexa. Si $S$ solo toma múltiplos de $h$, $P(S>x)=P(S>d)$ para $x\in[d,d+h)$, y $\pi(d)-\pi(d+h)=\int_d^{d+h}P(S>x)\,dx=hP(S>d)$. $\blacksquare$

∎

La recursión [(11.4)](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#eq:tr11-recursion) calcula las primas de todas las prioridades con una sola pasada, empezando en $\pi(0)=E[S]=75\,000$. Con la distribución exacta de la cartera (Panjer en una malla de 50 dólares):

| prioridad $d$ | $P(S>d)$ | prima pura $\pi(d)$ |
|---|---|---|
| 75 000 | 0,4839 | 5 179,68 |
| 90 000 | 0,1259 | 913,73 |
| 100 000 | 0,0331 | 197,35 |

Una prioridad 15 000 sobre la media cuesta menos de una quinta parte que una en la media. Con un recargo del 25 %, el XL de prioridad 3 000 costaría $1{,}25\cdot4\,121{,}02=5\,151{,}27$.

*Diagrama: **Prima y riesgo retenido según la prioridad del *stop loss*.** La prima pura cae con la prioridad y la desviación retenida sube hasta la bruta, 12 990.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#11-diagrama-7))

> **Laboratorio interactivo: *Stop loss*: mueve la prioridad y mira la prima de reaseguro y la varianza retenida en una misma gráfica**
>
> Arranca en $d=90\,000$: prima pura 913,73 y desviación retenida 11 348. Mueve la prioridad y el recargo de la reaseguradora. ¿Dónde se gana más reducción de riesgo por cada dólar de recargo, cerca de la media o en la cola?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#11-lab-3

## Varianza de los siniestros a cargo del cedente y del reasegurador

La suma de las esperanzas es exacta; la de las varianzas, no. Como $X=R+Z$,

$$
\operatorname{Var}(X)=\operatorname{Var}(R)+\operatorname{Var}(Z)+2\operatorname{Cov}(R,Z).\tag{11.5}
$$

**Teorema 11.10** (las covarianzas de cada contrato). Supongamos segundos momentos finitos.

1. Cuota parte: $\operatorname{Cov}(\alpha S,(1-\alpha)S)=\alpha(1-\alpha)\operatorname{Var}(S)$.
2. XL por siniestro sobre una Poisson compuesta de parámetro $\lambda$: $\operatorname{Var}(R)=\lambda E[(X\wedge M)^2]$, $\operatorname{Var}(Z)=\lambda E[(X-M)_+^2]$ y $\operatorname{Cov}(R,Z)=\lambda M\,E[(X-M)_+]$.
3. *Stop loss*: $\operatorname{Cov}(S\wedge d,(S-d)_+)=E[(S-d)_+]\,\bigl(d-E[S\wedge d]\bigr)$.

En los tres casos la covarianza es no negativa, así que $\operatorname{Var}(R)+\operatorname{Var}(Z)\le\operatorname{Var}(S)$.

**Demostración · [Teorema 11.10](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#tr11-cov).** (1) Sale de la bilinealidad de la covarianza. (2) $R=\sum(X_i\wedge M)$ y $Z=\sum(X_i-M)_+$ son sumas aleatorias de los mismos $N$. Para una Poisson compuesta con un vector $(U_i,V_i)$ por siniestro, condicionando en $N$: $E[\operatorname{Cov}(R,Z\mid N)]=E[N]\operatorname{Cov}(U,V)$ y $\operatorname{Cov}\bigl(E[R\mid N],E[Z\mid N]\bigr)=\operatorname{Var}(N)E[U]E[V]$; la suma es $\lambda E[UV]$ porque $E[N]=\operatorname{Var}(N)=\lambda$. Con $U=V$ sale cada varianza. Para la covarianza, $(x\wedge M)(x-M)_+$ vale $M(x-M)$ si $x>M$ y cero si no: es $M(x-M)_+$. (3) $(s\wedge d)(s-d)_+=d\,(s-d)_+$ por la misma razón, así que $E[RZ]=dE[Z]$ y se resta $E[R]E[Z]$. Como $E[S\wedge d]\le d$, el signo es el que se afirma. $\blacksquare$

∎

Por eso las varianzas de las dos partes no suman la total: lo que falta es $2\operatorname{Cov}(R,Z)$. La covarianza es positiva porque lo retenido y lo cedido suben juntos: las dos partes pierden en los **mismos** años malos. Con la cartera base y tres prioridades:

| contrato | desv. retenida | desv. cedida | prima pura cedida |
|---|---|---|---|
| XL, $M=2\,000$ | 9 898 | 4 706 | 12 159,60 |
| XL, $M=3\,000$ | 11 697 | 2 685 | 4 121,02 |
| XL, $M=5\,000$ | 12 803 | 832 | 413,61 |
| *stop loss*, $d=75\,000$ | 7 237 | 7 920 | 5 179,68 |
| *stop loss*, $d=90\,000$ | 11 348 | 3 302 | 913,73 |

¿Qué pasa si se comparan los contratos con la **misma** prima pura? Entonces la cedida esperada es igual, y la comparación es solo de forma.

**Ejemplo 11.11** (tres contratos de 4 121 dólares de prima pura). El XL de $M=3\,000$ cuesta 4 121,02 y retiene una desviación de 11 697. La cuota parte de igual prima conserva $\alpha=1-4\,121{,}02/75\,000=0{,}9451$ y retiene 12 277. El *stop loss* de igual prima tiene $d\approx77\,359$ y retiene **8 040**. La reaseguradora, en cambio, asume una desviación de 714 con la cuota parte, 2 685 con el XL y 7 121 con el *stop loss*.

*Diagrama: **Tres distribuciones retenidas con la misma prima pura.** La de cuota parte es casi la bruta comprimida; el XL recorta un poco la cola; el *stop loss* deja un tope en $d$, donde se acumula la probabilidad.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#11-diagrama-6))

*Diagrama: **La varianza repartida.** En cada barra, retenida, cedida y dos veces la covarianza suman la bruta, 168,75 millones.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#11-diagrama-8))

**Proposición 11.12** (el XL es el mejor contrato por siniestro). Sea la cartera Poisson compuesta. Entre los contratos que se aplican a cada siniestro, $R_i=r(X_i)$ con $0\le r(x)\le x$, y que tienen la misma prima pura que el XL de prioridad $M$, el XL minimiza $\operatorname{Var}(R)$.

**Demostración · [Proposición 11.12](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#tr11-xl-optimo).** Por el [Teorema 11.10](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#tr11-cov), $\operatorname{Var}(R)=\lambda E[r(X)^2]$. La prima pura igual significa $E[r(X)]=E[X\wedge M]$. Como $E[r^2]=E[(r-M)^2]+2M\,E[r]-M^2$, con $E[r]$ fija basta minimizar $E[(r(X)-M)^2]$. Si $x\le M$: $0\le r(x)\le x\le M$, así que $M-r(x)\ge M-x\ge0$ y $(r(x)-M)^2\ge(x-M)^2=(x\wedge M-M)^2$. Si $x>M$: $(x\wedge M-M)^2=0\le(r(x)-M)^2$. Se toma esperanza. $\blacksquare$

∎

> **Laboratorio interactivo: Cuota parte frente a exceso de pérdida con la misma prima: compara las varianzas retenidas**
>
> Elige la prioridad del XL: el laboratorio calcula la cuota parte de igual prima pura y muestra las dos distribuciones retenidas y sus varianzas. ¿La ventaja del XL crece o se encoge al subir la prioridad?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#11-lab-4

### Práctica (en la terminal): Simula en NumPy la cartera con exceso de pérdida por siniestro y calcula la prima pura del reasegurador

Trabajas en la carpeta `riesgo` del [cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html), con su entorno virtual activado; si llegas directo, créala como dice el cap. 1. El programa sortea 200 000 años de la cartera base y compara con las fórmulas.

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

1. Guarda este programa como `reaseguro_xl.py`.

```
"""Cap. 11: exceso de pérdida por siniestro, simulado.
Uso: python reaseguro_xl.py   (en la carpeta riesgo; escribe reaseguro_xl.png)"""
import matplotlib.pyplot as plt
import numpy as np

from tr import ESCALA, FORMA, LAMBDA, MEDIA_X

rng = np.random.default_rng(2026)
anios = 200_000
n = rng.poisson(LAMBDA, anios)                 # siniestros de cada año
x = rng.gamma(FORMA, ESCALA, n.sum())          # todos los montos, seguidos
anio = np.repeat(np.arange(anios), n)          # a qué año pertenece cada uno

def por_anio(montos):
    return np.bincount(anio, weights=montos, minlength=anios)

bruto = por_anio(x)
print(f"bruto: media {bruto.mean():.0f}, desviación {bruto.std():.0f}")
print(f"{'M':>6}{'prima sim':>12}{'prima exacta':>14}{'desv. retenida':>16}{'desv. cedida':>14}")
ms = [1500, 2000, 3000, 5000]
ds = []
for m in ms:
    cedido = por_anio(np.maximum(x - m, 0))
    exacta = LAMBDA * np.exp(-m / ESCALA) * (m + FORMA * ESCALA)   # E N · E(X − M)+
    ret = bruto - cedido
    ds.append(ret.std())
    print(f"{m:>6}{cedido.mean():>12.1f}{exacta:>14.1f}{ret.std():>16.0f}{cedido.std():>14.0f}")

plt.plot(ms, ds, "o-", label="XL por siniestro")
plt.axhline(bruto.std(), ls="--", color="gray", label="sin reaseguro")
plt.xlabel("prioridad M")
plt.ylabel("desviación típica retenida")
plt.legend()
plt.tight_layout()
plt.savefig("reaseguro_xl.png", dpi=120)
plt.show()
```

2. Córrelo.

```
# Windows
python reaseguro_xl.py

# macOS y Linux
python3 reaseguro_xl.py
```

**Qué observar:** al bajar la prioridad, la desviación retenida cae (12 796, 11 691, 9 893 y 8 353 dólares con $M$ de 5 000, 3 000, 2 000 y 1 500), y la prima pura sube (416,5; 4 118,4; 12 144,6 y 20 273,6). Los valores simulados quedan cerca de los exactos (413,6; 4 121,0; 12 159,6 y 20 300,3): la diferencia es el error de Monte Carlo, que cambia con la semilla. La desviación cedida también crece al bajar $M$: lo que se quita la mutual lo recibe la reaseguradora.

## Teorema: el *stop loss* minimiza la varianza retenida para una prima dada (demostración)

La tabla del ejemplo de los tres contratos no es casualidad. El resultado general lo estudió Karl Borch en 1960, y Paul Kahn lo extendió en 1961 a una clase más amplia de contratos.

**Teorema 11.13** (optimalidad del stop loss). Sea $S\ge0$ con $E[S^2]<\infty$, $d>0$ y $P=E[(S-d)_+]$. Para **cualquier** reparto $S=R+Z$ con $0\le R\le S$ y $E[Z]=P$,

$$
\operatorname{Var}(R)\ge\operatorname{Var}(S\wedge d),\tag{11.6}
$$

con igualdad si y solo si $R=S\wedge d$ con probabilidad 1.

El reparto puede depender de todo lo que ocurra en el año: cada siniestro por separado, su orden, su número. Por eso la cuota parte y el XL quedan cubiertos.

**Demostración · [Teorema 11.13](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#tr11-optimo).** Como $E[R]=E[S]-P=E[S\wedge d]$, las dos variables retenidas tienen la misma media $m$. Para cualquier $Y$ con $E[Y]=m$, $\operatorname{Var}(Y)=E[(Y-d)^2]-(m-d)^2$, y el último término es el mismo para $R$ y para $S\wedge d$. Basta entonces ver que $(R-d)^2\ge(S\wedge d-d)^2$ en cada resultado.

- Si $S\le d$: $0\le R\le S\le d$, así que $d-R\ge d-S\ge0$ y $(R-d)^2\ge(S-d)^2$.
- Si $S>d$: $S\wedge d=d$ y el miembro derecho es cero.

Tomando esperanzas sale [(11.6)](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#eq:tr11-optimo). Para la igualdad, la diferencia $(R-d)^2-(S\wedge d-d)^2\ge0$ tiene esperanza cero, así que es cero casi siempre: cuando $S\le d$ exige $d-R=d-S$, es decir, $R=S$; cuando $S>d$ exige $R=d$. En los dos casos, $R=S\wedge d$. $\blacksquare$

∎

*Diagrama: **La demostración en una recta.** En el caso $S\le d$ la retenida de cualquier contrato está más lejos de $d$ que la del *stop loss*; en el caso $S>d$, el *stop loss* está justo en $d$.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#11-diagrama-10))

El argumento es el mismo que el del [deducible óptimo](https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html) del capítulo 2, aplicado al total de la cartera: el *stop loss* es un deducible que se compra la aseguradora.

*Diagrama: **La frontera de cada contrato.** Desviación retenida contra prima pura cedida. La curva del *stop loss* queda por debajo de las otras para toda prima, como dice el teorema.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#11-diagrama-9))

¿Por qué entonces se venden cuotas partes y XL? Porque el teorema supone que la prima es la **pérdida esperada** (o una función de ella). La reaseguradora mira lo que ella asume, y con el *stop loss* asume la parte más variable: en el ejemplo, una desviación de 7 121 contra 714 de la cuota parte. Si su recargo crece con esa desviación, el *stop loss* sale caro y la elección cambia. Además, el total del año se conoce tarde y depende de la tarificación de la cedente (es más fácil ganar un *stop loss* cobrando primas bajas), lo que es un problema de **riesgo moral** (*moral hazard*). Por eso la compra real combina varias formas.

> **En la práctica.** La cuenta de este capítulo se hace con la cartera propia: una severidad ajustada (capítulo 5), una frecuencia (capítulo 6) y la distribución del total (capítulo 7). En R, el paquete `actuar` calcula la distribución compuesta y los momentos limitados $E[X\wedge M]$; en Python basta `scipy.stats` más Panjer.

## Ejercicios

**Ejercicio 11.1** ★☆☆. Con cuota parte de $\alpha=0{,}7$, calcula la desviación típica retenida y la cedida de la cartera base.

**Pista.** Usa [Proposición 11.4](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#tr11-cuota) con $\operatorname{sd}(S)=12\,990$.

**Solución.** Retenida $0{,}7\cdot12\,990{,}38=9\,093{,}27$ y cedida $0{,}3\cdot12\,990{,}38=3\,897{,}11$. Las dos desviaciones suman la bruta porque la cuota parte hace $R$ y $Z$ proporcionales; las varianzas, en cambio, suman menos (la covarianza es positiva).

**Ejercicio 11.2** ★☆☆. Con pleno de 5 000 y sin límite de plenos, ¿qué fracción cede cada grupo del seguro de vida y cuál es la pérdida esperada retenida?

**Pista.** [(11.2)](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#eq:tr11-excedente) con $M=5\,000$.

**Solución.** Ceden $50\,\%$, $75\,\%$ y $87{,}5\,\%$. Cada póliza retiene 5 000, y la retenida esperada es $(15\cdot0{,}02+10\cdot0{,}03+5\cdot0{,}05)\cdot5\,000=4\,250$. La desviación retenida es 4 535.

**Ejercicio 11.3** ★★☆. Calcula la prima pura anual de un XL de prioridad 1 500 para la cartera base.

**Pista.** [Proposición 11.8](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#tr11-prima-xl) con $\beta=750$.

**Solución.** $e^{-2}(1\,500+1\,500)=406{,}01$ por siniestro y $50\cdot406{,}01=20\,300{,}29$ al año.

**Ejercicio 11.4** ★★☆. Demuestra que $\operatorname{Var}(S\wedge d)$ es no decreciente en $d$.

**Pista.** Calcula la derivada de $E[(S\wedge d)^2]$ y de $E[S\wedge d]$ usando $\bar F_S(x)=P(S>x)$.

**Solución.** $E[S\wedge d]=\int_0^d\bar F_S$ y $E[(S\wedge d)^2]=\int_0^d2x\bar F_S(x)\,dx$. Derivando (por la derecha), la varianza tiene derivada $2d\,\bar F_S(d)-2E[S\wedge d]\,\bar F_S(d)=2\bar F_S(d)\,(d-E[S\wedge d])\ge0$, porque $S\wedge d\le d$. $\blacksquare$

**Ejercicio 11.5** ★★☆. Comprueba con [Teorema 11.10](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#tr11-cov) que para el XL de $M=3\,000$ las tres partes suman la varianza bruta, sabiendo $\operatorname{Var}(R)=136\,812\,105$ y $\operatorname{Var}(Z)=7\,211\,783$.

**Pista.** La covarianza es $\lambda M E[(X-M)_+]$.

**Solución.** $\operatorname{Cov}=50\cdot3\,000\cdot82{,}42=12\,363\,056$. $136\,812\,105+7\,211\,783+2\cdot12\,363\,056=168\,750\,000$.

**Ejercicio 11.6** ★★★. Sea $X$ una severidad y $0\le r(x)\le x$ no decreciente. Demuestra que entre los contratos proporcionales $r(x)=\alpha x$ y el XL de igual $E[r(X)]$, el XL tiene menor varianza, y di cuándo coinciden.

**Pista.** Es un caso de [Proposición 11.12](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#tr11-xl-optimo).

**Solución.** $r(x)=\alpha x$ cumple $0\le r\le x$, así que [Proposición 11.12](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#tr11-xl-optimo) da $E[(X\wedge M)^2]\le\alpha^2E[X^2]$ con $\alpha E[X]=E[X\wedge M]$, y como las medias son iguales, también la varianza por siniestro es menor o igual. La igualdad exige $\alpha x=x\wedge M$ casi siempre: solo si $\alpha=1$ (entonces $M$ no corta nada) o si $X$ toma un único valor positivo (más el cero).

**Ejercicio 11.7** ★★★. Muestra con un ejemplo de tres puntos que, si la prima incluye un recargo proporcional a la desviación de lo cedido, el *stop loss* puede no ser el mejor contrato.

**Pista.** Toma $S\in\{0,50,100\}$, cada valor con probabilidad $\tfrac13$, un *stop loss* con $d=50$ y la prima $E[Z]+\operatorname{sd}(Z)$. Busca la cuota parte que cuesta lo mismo.

**Solución.** Con el *stop loss* de $d=50$, $Z=(S-50)_+$ vale $0$, $0$ o $50$: $E[Z]=16{,}67$, $\operatorname{sd}(Z)=23{,}57$ y la prima es $40{,}24$. La cedente retiene $S\wedge50$, de desviación $23{,}57$.

Una cuota parte que ceda la fracción $c$ tiene $Z=cS$. Como $E[S]=50$ y $\operatorname{sd}(S)=40{,}82$, cuesta $c\,(50+40{,}82)$, e igualando a $40{,}24$ sale $c=0{,}443$. Retiene $(1-c)S$, de desviación $0{,}557\cdot40{,}82=22{,}74$.

Con la misma prima, la cuota parte deja **menos** desviación retenida que el *stop loss* ($22{,}74<23{,}57$): este deja de ser el mejor. El motivo es que el recargo cobra la forma de lo cedido, y la cola que asume el *stop loss* es la más cara por cada dólar esperado. (Con solo dos puntos, $0$ y $100$, no sirve: todo contrato retiene $0$ o una cantidad fija y los dos coinciden.)

**Ejercicio 11.8** ★★☆. Usando [(11.4)](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html#eq:tr11-recursion) y $\pi(90\,000)=913{,}73$, aproxima $\pi(90\,050)$ sabiendo que $P(S>90\,000)=0{,}125923$.

**Pista.** El paso de la malla es $h=50$.

**Solución.** $\pi(90\,050)=913{,}73-50\cdot0{,}125923=907{,}43$.

## Con la IA

### Prompt para la IA: Compara dos ofertas de reaseguro

```
Tengo una cartera Poisson compuesta y dos ofertas: una cuota parte y un exceso de pérdida por siniestro con la misma prima pura. Pídeme los datos que te faltan (frecuencia, severidad, recargos y comisión), calcula la media y la desviación de lo retenido en cada una y explica qué recargo del reasegurador haría cambiar mi elección. No inventes datos: pregúntame.
```

## La idea clave

El reaseguro divide cada pérdida en una parte retenida y una cedida cuya suma es exacta. La cuota parte reduce el tamaño del riesgo sin cambiar su forma; el excedente iguala las sumas aseguradas; el exceso de pérdida corta cada siniestro grande y el *stop loss*, el total del año. A igual prima pura, el *stop loss* deja la menor varianza retenida y el XL es el mejor de los contratos por siniestro. Lo que decide la compra es además cuánto cobra la reaseguradora por asumir la forma que se le entrega.

*El reaseguro no cambia el riesgo total, cambia quién lo lleva y con qué forma.*

## Pruébate

### Pruébate

- **¿Qué distingue un reaseguro proporcional de uno no proporcional?**
  Respuesta: En el proporcional se reparten prima y siniestros en la misma proporción; en el otro, la reaseguradora paga solo sobre un umbral.
- **¿Qué cambia la cuota parte en la forma de la distribución?**
  Respuesta: Nada: reduce la escala; el coeficiente de variación y la asimetría quedan iguales.
- **¿Qué pólizas no ceden nada en un excedente?**
  Respuesta: Las de suma asegurada menor o igual que el pleno.
- **¿Cómo se calcula la prima pura de un XL?**
  Respuesta: Número esperado de siniestros por $E[(X-M)_+]$.
- **¿Las varianzas de la cedente y la reaseguradora suman la bruta?**
  Respuesta: No; falta dos veces la covarianza, que es positiva.
- **¿Qué minimiza el stop loss y bajo qué condición?**
  Respuesta: La varianza retenida, entre los contratos de igual prima pura.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la comisión de sobrebeneficio en un reaseguro proporcional?
   Pista: busca «profit commission reinsurance».
2. ¿Qué es una reinstalación en un exceso de pérdida y cómo afecta la prima?
   Pista: busca «reinstatement premium excess of loss».
3. ¿Qué es el reaseguro facultativo y en qué se diferencia del obligatorio?
   Pista: busca «facultative treaty reinsurance».
4. ¿Qué mide el «rate on line» y por qué se usa en capas altas?
   Pista: busca «rate on line reinsurance».

## Para saber más

### Para saber más

- [Reinsurance (Wikipedia)](https://en.wikipedia.org/wiki/Reinsurance) · formas proporcionales y no proporcionales y para qué se compran
- [Some remarks on a recent paper by Borch (Kahn, ASTIN Bulletin, copia de la Casualty Actuarial Society)](https://casact.org/sites/default/files/database/astin_vol1no5_265.pdf) · la extensión del resultado de Borch sobre el stop loss
- [Variance Contracts (arXiv)](https://arxiv.org/abs/2008.07103) · contratos óptimos cuando la prima depende de la varianza
- [El paquete actuar en CRAN, el repositorio de R](https://cran.r-project.org/web/packages/actuar/index.html) · distribuciones compuestas y momentos limitados
