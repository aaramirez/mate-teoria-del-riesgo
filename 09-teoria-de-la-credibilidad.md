---
titulo: "Teoría de la credibilidad y sistemas bonus-malus"
curso: "Teoría del riesgo"
posicion: "Capítulo 09 de 20"
url: https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Teoría de la credibilidad y sistemas bonus-malus

*La flota B de Mutual Ejemplo tuvo 19 siniestros en 81 vehículos en 2024, cuando la tarifa esperaba 8. ¿Es un mal riesgo o mala suerte? La teoría de la credibilidad responde con un número: cuánto pesa su historia frente a la de la cartera. Con sus cinco años, la flota pesa un 66 % y paga 0,125 siniestros por vehículo, entre el 0,137 propio y el 0,101 de la media. El capítulo demuestra por qué y sigue hasta el bonus-malus. Los datos son ficticios.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html.

El material de Matemática está en proceso de curado: puede tener errores.

**Observación 9.1** (El caso de Mutual Ejemplo). **Mutual Ejemplo** es una mutual ficticia de la región que asegura 500 vehículos de sus socios. Belisario Montilla, su único actuario, tiene que decidir cuánto cobrar a cada una de sus seis flotas, de la A a la F, con cinco años de experiencia (2022-2026). Montos en dólares.

## El problema: un grupo pequeño con un año malo, ¿es mal riesgo o mala suerte?

Piensa en un restaurante con una sola reseña de una estrella. Nadie lo da por malo: una opinión no alcanza. Con quinientas reseñas de una estrella, sí. Entre una y quinientas la confianza crece poco a poco, y eso es la credibilidad: **cuánto creerle a la experiencia propia** frente a lo que se sabe de todos los demás.

En el seguro el dilema es constante. La tarifa de la mutual espera $0{,}10$ siniestros por vehículo y año. La flota B hizo 9 en 2022, 6 en 2023, 19 en 2024, 10 en 2025 y 10 en 2026. El 2024 es llamativo: con 81 vehículos se esperaban $8{,}1$ siniestros, y si el número fuera Poisson de esa media, la probabilidad de 19 o más sería del $0{,}075\,\%$. Pero sin ese año la flota hace $35$ siniestros en $312$ vehículos-año, $0{,}112$: casi normal.

*Diagrama: **La flota B año a año**: en 2024 el 19 salta por encima de los 0,10 de la tarifa; los demás años están cerca. La pregunta es cuánto de ese salto es la flota y cuánto es azar* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html#09-diagrama-1))

Cobrar solo la experiencia propia castiga (o premia) al azar. Cobrar solo la media de la cartera ignora que unas flotas sí son peores. La respuesta del actuario es un promedio ponderado:

$$
P=Z\,\bar X+(1-Z)\,\mu,\qquad 0\le Z\le 1,\tag{9.1}
$$

donde $\bar X$ es la frecuencia propia, $\mu$ la de la cartera y $Z$ el **factor de credibilidad** (*credibility factor*), el peso de lo propio. Toda la teoría trata de cómo elegir $Z$. Debe crecer con los años de datos (más experiencia, menos azar) y con las diferencias reales entre flotas (si todas fueran iguales, la media bastaría).

> **Laboratorio interactivo: Factor de credibilidad: mueve los años de experiencia y la varianza entre grupos y mira cuánto pesa la experiencia propia en la prima**
>
> Arrancas con la flota B (5 años, 393 vehículos-año). Sube los años de experiencia, o baja la diferencia entre flotas, y observa cómo Z acerca la prima a la frecuencia propia o a la media. ¿Con cuántos años la flota B pasaría el 80 % de credibilidad?
>
> Se fijan los valores de la cartera estimados con las seis flotas: μ = 0,1008 y s² = 0,1229. Tú cambias la flota, cuántos años la observas y cuánto difieren entre sí los grupos (√a; con los datos, √0,000621 = 0,0249).
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html#09-lab-1

## Credibilidad clásica (fluctuación limitada): el estándar de credibilidad completa y la regla de la raíz cuadrada

La primera respuesta, de principios del siglo XX, es la **fluctuación limitada** (*limited fluctuation credibility*): se cree del todo en la experiencia cuando hay tantos datos que el azar ya casi no la mueve. Se fija una precisión $k$ (error relativo admitido) y una probabilidad $p$, y se pide que

$$
P\bigl(|S-E[S]|\le k\,E[S]\bigr)\ge p,
$$

donde $S$ es la pérdida total del grupo. Ese umbral es el **estándar de credibilidad completa** (*full credibility standard*).

**Proposición 9.2** (el número de siniestros que exige la credibilidad completa). Sea $S=X_1+\dots+X_N$ con $N$ de Poisson de media $\lambda$, montos $X_i$ independientes de $N$ y entre sí, media $\mu_X$ y coeficiente de variación $c_X=\sigma_X/\mu_X$. Con la aproximación normal de $S$, la condición equivale a $\lambda\ge n_F=(z/k)^2(1+c_X^2)$, con $z=\Phi^{-1}\bigl((1+p)/2\bigr)$. Para la frecuencia sola, $n_F=(z/k)^2$.

**Demostración · [Proposición 9.2](https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html#tr09-completa).** En la Poisson compuesta, $E[S]=\lambda\mu_X$ y $\operatorname{Var}S=\lambda E[X^2]=\lambda\mu_X^2(1+c_X^2)$. Estandarizando, $P(|S-E[S]|\le kE[S])\approx 2\Phi\!\left(kE[S]/\sqrt{\operatorname{Var}S}\right)-1=2\Phi\!\left(k\sqrt{\lambda/(1+c_X^2)}\right)-1$. Que sea al menos $p$ es $k\sqrt{\lambda/(1+c_X^2)}\ge z$, es decir, $\lambda\ge (z/k)^2(1+c_X^2)$. Para el conteo $N$, $c_X=0$. $\blacksquare$

∎

Con la elección habitual, $p=90\,\%$ y $k=5\,\%$, $z=1{,}6449$ y $n_F=1\,082{,}22$ siniestros. Con los montos gamma de forma 2 de la cartera base ($c_X^2=0{,}5$) sube a $1\,623{,}33$. Ninguna flota llega: la mayor, la A, tiene 70 siniestros en cinco años.

¿Y si no hay tantos datos? La **regla de la raíz cuadrada** (*square-root rule*) da un peso parcial.

**Proposición 9.3** (regla de la raíz cuadrada). Si la media de $n$ observaciones tiene varianza proporcional a $1/n$ y con $n_F$ observaciones se alcanza el estándar, el mayor $Z$ para el que la contribución propia $Z\bar X_n$ no fluctúa más que la experiencia con credibilidad completa es $Z=\min\bigl(1,\sqrt{n/n_F}\bigr)$.

**Demostración · [Proposición 9.3](https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html#tr09-raiz).** Con $\operatorname{Var}\bar X_n=v/n$, la varianza admitida es la de $\bar X_{n_F}$, es decir, $v/n_F$. La parte propia de la prima es $Z\bar X_n$, con varianza $Z^2v/n$. Exigir $Z^2v/n\le v/n_F$ da $Z\le\sqrt{n/n_F}$; como además $Z\le1$, el mayor valor es $\min(1,\sqrt{n/n_F})$. $\blacksquare$

∎

Para la cartera base de la mutual, que espera 50 siniestros al año con montos gamma, $Z=\sqrt{50/1\,623{,}33}=0{,}1755$: la experiencia de un año pesa menos de un quinto y el resto debe venir de una tarifa externa (la del gremio de mutuales).

*Diagrama: **Dos formas de dar peso a los datos**: la regla de la raíz llega a 1 en 1 082 siniestros; la fórmula de Bühlmann, que se demuestra más abajo (con k de 198 vehículos-año, unos 19,8 siniestros), se acerca a 1 sin llegar nunca* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html#09-diagrama-2))

El método es simple y sigue en uso, pero tiene un defecto de fondo: no dice por qué el complemento es $1-Z$ aplicado a la media de la cartera, ni cuánto difieren los grupos entre sí. Con $k=5\,\%$ se trata igual a una cartera con flotas muy distintas que a una con flotas idénticas.

> **Laboratorio interactivo: Fluctuación limitada: mueve la precisión y el nivel de confianza y mira cuántos siniestros exige la credibilidad completa**
>
> La curva de la derecha comprueba sin aproximación normal que, con nF siniestros esperados, la probabilidad de caer a menos de k de la media es la pedida. ¿Cómo cambia nF si divides k por dos?
>
> Estándar de credibilidad completa: nF = (z/k)², multiplicado por 1 + CV² cuando también varía el monto (gamma de forma 2: CV² = 0,5). La curva de la derecha se calcula sin aproximación normal, sumando la Poisson (y, con montos, la gamma).
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html#09-lab-2

## La prima bayesiana: Poisson-gamma, normal-normal y las familias conjugadas en que la prima a posteriori es lineal (demostración)

El enfoque bayesiano empieza por un modelo. Cada flota tiene un riesgo $\Theta$ que no se ve, sorteado de una **distribución previa** (*prior*) que describe la cartera; dado $\Theta=\theta$, sus siniestros son independientes. Al observar datos, la previa se actualiza a la **distribución a posteriori** (*posterior*), y la **prima bayesiana** (*Bayes premium*) es la media a posteriori de la frecuencia: la mejor predicción en error cuadrático ([esperanza condicional](https://aaramirez.github.io/mate-probabilidades-avanzadas/04-esperanza-condicional.html)).

**Poisson-gamma.** Sea $\Theta\sim\text{Gamma}(\alpha,\beta)$ (forma $\alpha$, tasa $\beta$), y con $w$ vehículos-año el número de siniestros es Poisson de media $w\Theta$. Con $s$ siniestros observados, la posterior es proporcional a $\theta^{\alpha-1}e^{-\beta\theta}\cdot\theta^{s}e^{-w\theta}$, o sea $\text{Gamma}(\alpha+s,\beta+w)$, y

$$
E[\Theta\mid s]=\frac{\alpha+s}{\beta+w}=\underbrace{\frac{w}{w+\beta}}_{Z}\cdot\frac{s}{w}+\underbrace{\frac{\beta}{w+\beta}}_{1-Z}\cdot\frac{\alpha}{\beta}.\tag{9.2}
$$

La prima bayesiana **es** una fórmula de credibilidad con $k=\beta$. (La gamma como mezcla de la Poisson se estudia en el [cap. 6](https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html); la actualización conjugada en general, en [Estadística bayesiana](https://aaramirez.github.io/mate-estadistica-bayesiana/02-familias-conjugadas.html).) Las flotas se simularon con $\alpha=4$ y $\beta=40$: media $0{,}10$ y desviación entre flotas $0{,}05$. Belisario no lo sabe. Con esos valores, la flota B ($w=393$, $s=54$) tiene posterior $\text{Gamma}(58,433)$, media $0{,}1339$ y $Z=0{,}908$.

*Diagrama: **De la previa a la posterior de la flota B**: la previa es ancha, los datos son precisos y la posterior queda casi donde dicen los datos* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html#09-diagrama-3))

**Normal-normal.** Si $\Theta\sim N(m,\tau^2)$ y $X_i\mid\Theta\sim N(\Theta,\sigma^2)$, completando el cuadrado la posterior es normal con media $Z\bar X+(1-Z)m$ y $Z=n/(n+\sigma^2/\tau^2)$. Otra vez $k$ es el cociente entre el ruido dentro del grupo y la dispersión entre grupos.

No es casualidad. Ocurre en toda una familia.

**Teorema 9.4** (linealidad en las familias exponenciales conjugadas). Sea $X_i$ con densidad $f(x\mid\theta)=h(x)\,e^{\theta x-b(\theta)}$ respecto de una medida fija, $\theta$ en un intervalo abierto $I$, y la previa $\pi(\theta)\propto e^{n_0(x_0\theta-b(\theta))}$ con $n_0>0$, integrable y que tiende a $0$ en los extremos de $I$; supongamos además que, para todos los datos posibles, la posterior también es integrable y tiende a $0$ en los extremos. Sea $\mu(\theta)=E[X\mid\theta]=b'(\theta)$. Entonces $E[\mu(\Theta)]=x_0$ y

$$
E[\mu(\Theta)\mid x_1,\dots,x_n]=Z\bar x+(1-Z)\,x_0,\qquad Z=\frac{n}{n+n_0}.
$$

**Demostración · [Teorema 9.4](https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html#tr09-conjugada).** La idea: la derivada de la previa contiene a $\mu(\theta)$. En efecto, $\pi'(\theta)=n_0\bigl(x_0-b'(\theta)\bigr)\pi(\theta)$. Al integrar sobre $I$, el lado izquierdo es la diferencia de los valores de $\pi$ en los extremos, que es cero; luego $\int\bigl(x_0-b'(\theta)\bigr)\pi(\theta)\,d\theta=0$, es decir, $E[\mu(\Theta)]=x_0$. Ahora la posterior es proporcional a $\pi(\theta)\prod_ie^{\theta x_i-b(\theta)}=\exp\bigl\{(n_0x_0+n\bar x)\theta-(n_0+n)b(\theta)\bigr\}$, que tiene la misma forma con $n_0'=n_0+n$ y $x_0'=(n_0x_0+n\bar x)/(n_0+n)$. Como por hipótesis la posterior también se anula en los extremos, el paso anterior, aplicado a ella, da $E[\mu(\Theta)\mid x]=x_0'$, que es $Z\bar x+(1-Z)x_0$ con $Z=n/(n+n_0)$. $\blacksquare$

∎

Para la Poisson, $\theta=\ln\lambda$ y $b(\theta)=e^\theta$: la previa en $\lambda$ es gamma de forma $n_0x_0$ y tasa $n_0$, como en [(9.2)](https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html#eq:tr09-pg). Para la Bernoulli sale la beta-binomial, y para la normal de varianza conocida, la normal-normal.

**Observación 9.5**. Si la previa **no** es conjugada, la media a posteriori deja de ser lineal en los datos. Con dos tipos de conductores (80 % con $0{,}05$ y 20 % con $0{,}30$), diez años sin siniestros dan $0{,}055$, no $0{,}05$; tres siniestros en diez años dan $0{,}254$, porque casi seguro son del tipo malo.

## El modelo de Bühlmann: la mejor aproximación lineal a la prima bayesiana y Z = n / (n + k) (demostración)

En la práctica nadie conoce la previa. Hans Bühlmann propuso en 1967 una salida: quedarse con las **primas lineales** en los datos y elegir la mejor. Solo hacen falta tres números de la cartera:

**Definición 9.6** (parámetros estructurales). Sean $X_1,\dots,X_n$ independientes dado $\Theta$, con $\mu(\Theta)=E[X_i\mid\Theta]$ y $\sigma^2(\Theta)=\operatorname{Var}(X_i\mid\Theta)$. La **media colectiva** es $m=E[\mu(\Theta)]$; la **varianza dentro** de los grupos, $s^2=E[\sigma^2(\Theta)]$; la **varianza entre** grupos, $a=\operatorname{Var}(\mu(\Theta))$, y $k=s^2/a$.

*Diagrama: **El modelo jerárquico**: un sorteo da el riesgo de cada flota y, con ese riesgo, cada año produce sus siniestros* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html#09-diagrama-4))

**Teorema 9.7** (prima de Bühlmann). Entre todas las funciones $L=c_0+\sum_ic_iX_i$, la que minimiza $E\bigl[(\mu(\Theta)-L)^2\bigr]$ es $L^{\star}=Z\bar X+(1-Z)m$ con

$$
Z=\frac{n}{n+k},\qquad k=\frac{s^2}{a},
$$

y su error cuadrático medio es $a(1-Z)$.

**Demostración · [Teorema 9.7](https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html#tr09-buhlmann).** Se supone $a>0$ y momentos de segundo orden finitos. Condicionando en $\Theta$: $E[X_i]=m$, $\operatorname{Var}X_i=s^2+a$, $\operatorname{Cov}(X_i,X_j)=a$ si $i\ne j$ y $\operatorname{Cov}(X_i,\mu(\Theta))=a$. El error es el cuadrado de la media más la varianza:

$$
E\bigl[(\mu-L)^2\bigr]=\bigl(E[\mu-L]\bigr)^2+\operatorname{Var}\Bigl(\mu-\sum c_iX_i\Bigr).
$$

La varianza no depende de $c_0$, y el primer sumando se anula con $c_0=m\bigl(1-\sum c_i\bigr)$: eso fija $c_0$. Llamando $C=\sum c_i$, la varianza es

$$
a-2aC+aC^2+s^2\sum c_i^2=a(1-C)^2+s^2\sum c_i^2.
$$

Para $C$ fijo, la desigualdad de Cauchy-Schwarz da $\sum c_i^2\ge C^2/n$, con igualdad solo si todos los $c_i$ valen $C/n$: conviene tratar igual a todos los años. Queda $V(C)=a(1-C)^2+s^2C^2/n$, una parábola convexa, con mínimo donde $V'(C)=-2a(1-C)+2s^2C/n=0$, o sea $C=na/(na+s^2)=n/(n+k)=Z$. Por tanto $L^{\star}=Z\bar X+(1-Z)m$ y $V(Z)=a(1-Z)^2+s^2Z^2/n=a(1-Z)$, usando $s^2Z/n=a(1-Z)$. $\blacksquare$

∎

**Corolario 9.8** (mejor aproximación a la prima bayesiana). Si $B=E[\mu(\Theta)\mid X_1,\dots,X_n]$ es la prima bayesiana, entonces $L^{\star}$ es también la función lineal que minimiza $E[(B-L)^2]$.

**Demostración · [Corolario 9.8](https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html#tr09-proyeccion).** Como $B$ es la esperanza condicional, el error $\mu-B$ es ortogonal a toda función de los datos, en particular a $B-L$. Luego $E[(\mu-L)^2]=E[(\mu-B)^2]+E[(B-L)^2]$. El primer término no depende de $L$, así que minimizar cualquiera de los dos es lo mismo. $\blacksquare$

∎

El teorema dice además cuándo Bühlmann es exacto: cuando $B$ ya es lineal, como en las familias conjugadas del teorema [Teorema 9.4](https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html#tr09-conjugada). Y como $E[(X_{n+1}-L)^2]=s^2+E[(\mu-L)^2]$, la misma $L^{\star}$ es la mejor predicción lineal del año próximo. Con la previa de dos tipos ($m=0{,}10$, $a=0{,}01$, $k=10$), con diez años y tres siniestros Bühlmann cobra $0{,}20$ y Bayes $0{,}254$: la recta es la mejor, pero sigue siendo una recta.

> **Laboratorio interactivo: Bayes y Bühlmann lado a lado: con Poisson-gamma, mira coincidir la prima bayesiana y la de credibilidad; cambia la previa a una no conjugada y mira separarse**
>
> Arrancas con la flota B en 2024 (81 vehículos, 19 siniestros). Con la gamma las dos curvas son la misma. Con «dos tipos» la bayesiana es una S. ¿Para qué número de siniestros Bühlmann cobra de más y para cuál de menos?
>
> En las tres previas la media es 0,10. Se elige cómo se reparten los grupos y se compara la media a posteriori (la mejor predicción posible) con la mejor recta. Con la gamma, la recta es exacta.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html#09-lab-3

## Bühlmann-Straub con exposiciones distintas y la estimación empírica de los parámetros estructurales

Las flotas no tienen el mismo tamaño ni el mismo cada año. El modelo de **Bühlmann-Straub** (1970) toma observaciones $X_{ij}=$ siniestros por vehículo de la flota $i$ en el año $j$, con peso $w_{ij}$ (vehículos), y $\operatorname{Var}(X_{ij}\mid\Theta_i)=\sigma^2(\Theta_i)/w_{ij}$: una flota grande tiene menos ruido.

**Teorema 9.9** (prima de Bühlmann-Straub). Con $w_i=\sum_jw_{ij}$ y $\bar X_i=\sum_jw_{ij}X_{ij}/w_i$, la mejor prima lineal para la flota $i$ es $Z_i\bar X_i+(1-Z_i)m$, con $Z_i=w_i/(w_i+k)$ y $k=s^2/a$.

**Demostración · [Teorema 9.9](https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html#tr09-bs).** Es la demostración del teorema [Teorema 9.7](https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html#tr09-buhlmann) con $\operatorname{Var}X_{ij}=a+s^2/w_{ij}$. La varianza del error es $a(1-C)^2+s^2\sum_jc_j^2/w_{ij}$. Para $C$ fijo, Cauchy-Schwarz da $C^2=\bigl(\sum_j c_j/\sqrt{w_{ij}}\cdot\sqrt{w_{ij}}\bigr)^2\le\bigl(\sum_jc_j^2/w_{ij}\bigr)w_i$, con igualdad solo si $c_j\propto w_{ij}$. Entonces $c_j=Cw_{ij}/w_i$ y el dato relevante es $\bar X_i$. Queda $a(1-C)^2+s^2C^2/w_i$, mínimo en $C=w_i/(w_i+k)$. $\blacksquare$

∎

Falta conocer $s^2$, $a$ y $m$. La **credibilidad empírica** (*empirical Bayes credibility*) los estima con la propia cartera.

**Proposición 9.10** (estimadores insesgados). Con $I$ flotas y $n_i$ años cada una, $w=\sum w_i$ y $\bar X=\sum w_i\bar X_i/w$, son insesgados

$$
\hat s^2=\frac{\sum_i\sum_jw_{ij}(X_{ij}-\bar X_i)^2}{\sum_i(n_i-1)},\qquad \hat a=\frac{\sum_iw_i(\bar X_i-\bar X)^2-(I-1)\hat s^2}{w-\sum_iw_i^2/w}.\tag{9.3}
$$

**Demostración · [Proposición 9.10](https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html#tr09-estimadores).** Dado $\Theta_i$, $\sum_jw_{ij}(X_{ij}-\bar X_i)^2=\sum_jw_{ij}(X_{ij}-\mu_i)^2-w_i(\bar X_i-\mu_i)^2$. Sus esperanzas son $\sum_j\sigma_i^2=n_i\sigma_i^2$ y $\sigma_i^2$, así que la suma tiene esperanza $(n_i-1)\sigma^2(\Theta_i)$. Promediando sobre $\Theta_i$ y sumando en $i$, $E[\hat s^2]=s^2$. Para $\hat a$: $\operatorname{Var}\bar X_i=a+s^2/w_i$ y, como $\bar X$ es el promedio ponderado de flotas independientes, $\operatorname{Var}\bar X=\sum(w_i/w)^2(a+s^2/w_i)=a\sum w_i^2/w^2+s^2/w$. Entonces

$$
E\Bigl[\sum w_i(\bar X_i-\bar X)^2\Bigr]=\sum w_i\operatorname{Var}\bar X_i-w\operatorname{Var}\bar X=a\Bigl(w-\frac{\sum w_i^2}{w}\Bigr)+(I-1)s^2.
$$

Despejando y usando $E[\hat s^2]=s^2$ sale $E[\hat a]=a$. $\blacksquare$

∎

Como $\hat a$ puede salir negativa, se toma $\max(\hat a,0)$ y con $\hat a=0$ todas las $Z_i$ son cero; $\hat m$ quedaría en $0/0$, y entonces se usa la media ponderada $\bar X$. En los demás casos, para la media se usa el promedio **con los pesos de credibilidad**, $\hat m=\sum Z_i\bar X_i/\sum Z_i$, en lugar de $\bar X$, porque $\bar X$ da demasiada voz a las flotas grandes.

*Diagrama: **La credibilidad empírica paso a paso**, con los números de las seis flotas* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html#09-diagrama-5))

Belisario aplica los pasos: $\hat s^2=0{,}12292$, $\hat a=0{,}000621$, $k=197{,}99$ vehículos-año, $\bar X=0{,}1069$ y $\hat m=0{,}10082$. Los resultados:

| flota | vehículos-año | frecuencia propia | $Z$ | prima (frecuencia) | prima pura, dólares |
|---|---|---|---|---|---|
| A | 601 | 0,1165 | 0,752 | 0,1126 | 168,89 |
| B | 393 | 0,1374 | 0,665 | 0,1251 | 187,72 |
| C | 242 | 0,0496 | 0,550 | 0,0726 | 108,96 |
| D | 138 | 0,1087 | 0,411 | 0,1041 | 156,08 |
| E | 98 | 0,0816 | 0,331 | 0,0945 | 141,70 |
| F | 62 | 0,0806 | 0,238 | 0,0960 | 144,01 |

La prima pura multiplica la frecuencia por el monto medio, 1 500. La flota C, que fue muy buena, sube de $0{,}050$ a $0{,}073$; la B baja de $0{,}137$ a $0{,}125$; las chicas casi vuelven a la media.

*Diagrama: **El encogimiento hacia la media** (*shrinkage*): cuanto más chica la flota, más larga la flecha* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html#09-diagrama-6))

Hay una advertencia grande. Las flotas se simularon con $a=0{,}0025$ y $k=40$, y la estimación dio $k\approx198$. No es un error de cálculo: con **seis flotas** la varianza entre grupos se estima muy mal. Al repetir 5 000 veces la simulación con la verdad y las mismas exposiciones (semilla 2026), la mediana de $\hat k$ es $51$, la mitad central va de $28$ a $106$, el $2{,}5\,\%$ de las veces $\hat a\le0$ y en el $13\,\%$ se estima $198$ o más. Belisario puede usar el resultado, pero sabiendo que $Z$ es incierto.

*Diagrama: **Cuánto se equivoca el k estimado** con seis flotas cuando la verdad es 40* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html#09-diagrama-7))

> **En la práctica.** La misma idea vive hoy en la ciencia de datos: el `TargetEncoder` de scikit-learn, con `smooth="auto"`, hace un encogimiento bayesiano empírico parecido. La media de cada categoría $i$, con $n_i$ observaciones, pesa $n_i/(n_i+m)$ frente a la global, donde $m=\sigma_i^2/\tau^2$, $\sigma_i^2$ es la varianza de $y$ dentro de la categoría $i$ y $\tau^2$ la varianza global de $y$ ([guía de scikit-learn](https://scikit-learn.org/stable/modules/preprocessing.html#target-encoder)). No es el $k$ de Bühlmann, que usa la varianza dentro promedio y la varianza **entre** grupos. En seguros, `actuar::cm` en R calcula Bühlmann-Straub y los modelos jerárquicos, y la [monografía 13 de la Casualty Actuarial Society](https://casact.org/publications-research/publications/flagship-publications/cas-monographs/monograph-no-13) presenta la regresión penalizada *lasso* como una forma de dar credibilidad dentro de un modelo lineal generalizado ([cap. 8](https://aaramirez.github.io/mate-teoria-del-riesgo/08-primas-a-priori-con-glm.html)).

### Práctica (en la terminal): Estima Bühlmann-Straub con `actuar::cm` sobre `hachemeister` y calcula la prima de cada estado

El conjunto `hachemeister` trae el monto medio de los siniestros de cinco estados en 12 trimestres y el número de siniestros de cada uno. Necesitas R; sin instalarlo, pega el guion en [webR](https://webr.r-wasm.org/latest/) y corre antes `webr::install("actuar")`. Trabaja en la carpeta `riesgo` del [cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html).

1. Entra en la carpeta e instala el paquete.

```
# Windows (PowerShell)
cd $HOME\riesgo
Rscript -e "install.packages('actuar', repos='https://cloud.r-project.org')"

# macOS y Linux
cd ~/riesgo
Rscript -e "install.packages('actuar', repos='https://cloud.r-project.org')"
```

2. Guarda este guion como `credibilidad.R`.

```
library(actuar)
data(hachemeister)
head(hachemeister, 3)

ajuste <- cm(~state, hachemeister,
             ratios = ratio.1:ratio.12,
             weights = weight.1:weight.12)
summary(ajuste)

pesos <- rowSums(hachemeister[, paste0("weight.", 1:12)])
propia <- ajuste$means$state
prima <- predict(ajuste)
Z <- ajuste$weights$state / (ajuste$weights$state + ajuste$unbiased[2] / ajuste$unbiased[1])
tabla <- data.frame(estado = 1:5, peso = pesos, propia = round(propia, 1),
                    Z = round(Z, 3), prima = round(prima, 1),
                    distancia = round(abs(prima - propia), 1))
print(tabla, row.names = FALSE)
```

3. Córrelo.

```
Rscript credibilidad.R
```

**Qué observar:** la media colectiva es $1\,683{,}7$ y los estados con más exposición tienen $Z$ más alto: el 1, con $100\,155$, llega a $0{,}985$ y su prima ($2\,055{,}2$) queda a solo $5{,}8$ de su propia media; el 4, con $4\,152$, tiene $Z=0{,}728$ y se mueve $90$ hacia la media. La distancia depende también de lo lejos que esté la media propia de la colectiva: el 5, con menos exposición que el 1, se mueve menos porque ya está cerca. Con las flotas de la mutual en lugar de `hachemeister`, `cm` devuelve las mismas primas de la tabla.

## Sistemas *bonus-malus* como cadena de Markov: matriz de transición y distribución estacionaria (las cadenas de Markov están en Procesos estocásticos)

Con un conductor particular no hay seis flotas sino miles de pólizas, y la credibilidad se vuelve una escalera de premios y castigos. El **sistema *bonus-malus*** (*bonus-malus system*) asigna a cada póliza un nivel; la prima es un porcentaje de la prima base según el nivel, y el nivel del año siguiente depende del actual y de los siniestros del año. Francia usa uno de este tipo por ley: el coeficiente baja multiplicándose por $0{,}95$ cada año sin siniestros responsables, hasta un mínimo de $0{,}50$.

La mutual usa seis niveles con primas del 60, 70, 80, 90, 100 y 130 % de la base. Un año sin siniestros baja un nivel; un siniestro sube dos; dos o más llevan al 6; se entra en el 5. Si los siniestros de cada año son independientes, con distribución Poisson de media $\lambda$, el nivel es una [cadena de Markov](https://aaramirez.github.io/mate-procesos-estocasticos/08-distribucion-estacionaria.html).

*Diagrama: **Las reglas como grafo**: sin siniestros se baja (flechas rectas) y con uno se sube dos niveles (arcos); con dos o más se va al 6 desde cualquier nivel, flechas que no se dibujan para no cruzar las demás* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html#09-diagrama-8))

La **matriz de transición** (*transition matrix*) $Q$ tiene en la fila $i$ la probabilidad $p_0=e^{-\lambda}$ en el nivel $\max(i-1,1)$, $p_1=\lambda e^{-\lambda}$ en $\min(i+2,6)$ y el resto en el 6. Para $\lambda=0{,}10$: $p_0=0{,}9048$, $p_1=0{,}0905$ y $p_{2+}=0{,}0047$.

**Teorema 9.11** (existencia de la distribución estacionaria). La cadena del *bonus-malus* con $0<\lambda<\infty$ es finita, irreducible y aperiódica; por el teorema de convergencia de cadenas de Markov existe una única distribución $\pi$ con $\pi=\pi Q$, y la distribución al año $t$ tiende a $\pi$ desde cualquier nivel de entrada.

**Demostración · [Teorema 9.11](https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html#tr09-estacionaria).** Desde cualquier nivel se llega al 1 con varios años sin siniestros, y desde el 1 se va al 6 con un año de dos o más; del 6 se baja a todos. Así, la cadena es irreducible. Además, el nivel 1 se queda en sí mismo con probabilidad $p_0>0$, de modo que el período es 1. El teorema de existencia, unicidad y convergencia para cadenas finitas irreducibles y aperiódicas, demostrado en [Procesos estocásticos](https://aaramirez.github.io/mate-procesos-estocasticos/08-distribucion-estacionaria.html), concluye. $\blacksquare$

∎

La solución de $\pi=\pi Q$, $\sum\pi_i=1$ para $\lambda=0{,}10$ es

$$
\pi=(0{,}780;\ 0{,}082;\ 0{,}091;\ 0{,}022;\ 0{,}016;\ 0{,}009),
$$

y la prima media a largo plazo, $\sum\pi_ib_i$ con $b=(0{,}6,\dots,1{,}3)$, es el $64{,}6\,\%$ de la base. La convergencia es rápida: el segundo autovalor tiene módulo $0{,}606$, y la distancia en variación total a $\pi$ es $0{,}196$ al año 5 y $0{,}010$ al año 10.

*Diagrama: **La cartera converge**: la prima media cae hasta el 64,6 % y el 78 % termina en el nivel 1* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html#09-diagrama-9))

Este resultado trae un problema de negocio: si casi todos los buenos riesgos acaban pagando el 60 %, la prima base tiene que cubrirlo. Si la prima base de 180 se calibrara sin el sistema, el ingreso caería al $64{,}6\,\%$.

> **Laboratorio interactivo: *Bonus-malus*: diseña las reglas de subida y bajada de nivel y mira la cartera converger a la distribución estacionaria**
>
> Cambia cuántos niveles sube un siniestro y avanza año por año. La elasticidad de Loimaranta de la lectura (siguiente sección) mide la calidad del diseño. ¿Qué regla la sube más: castigar más o bajar más despacio?
>
> Seis niveles con primas del 60, 70, 80, 90, 100 y 130 %; todos entran en el nivel 5. Diseña las reglas y mira la cartera converger. Los conductores se suponen iguales, con siniestros Poisson.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html#09-lab-4

## La eficiencia de un *bonus-malus*: elasticidad de Loimaranta y el hambre de bonificación

Un buen sistema cobra más al que más riesgo tiene. La **elasticidad de Loimaranta** (*Loimaranta elasticity*) mide cuánto cambia la prima estacionaria cuando cambia la frecuencia:

$$
\eta(\lambda)=\frac{d\ln\bar P(\lambda)}{d\ln\lambda}=\frac{\lambda\,\bar P'(\lambda)}{\bar P(\lambda)},\qquad \bar P(\lambda)=\sum_i\pi_i(\lambda)\,b_i.
$$

El ideal es $\eta=1$: duplicar el riesgo duplica la prima. Con nuestras reglas, $\eta(0{,}10)=0{,}096$; en $\lambda=0{,}30$ sube a $0{,}337$ y no pasa de $0{,}37$. El sistema discrimina poco: con siniestros raros, casi todos pasan los años sin ninguno y acaban abajo.

El segundo problema es de conducta. El **hambre de bonificación** (*hunger for bonus*) es que al asegurado le conviene pagar de su bolsillo los siniestros pequeños para no subir de nivel. Sea $V_j$ el valor presente de las primas futuras de quien está en el nivel $j$, con factor de descuento $v=1/(1+i)$. Con prima base $P_0$, $V=(I-vQ)^{-1}(P_0b)$. Si ocurre un siniestro de monto $x$ (y ningún otro en el año), declararlo vale $vV_{\text{sube}}$ y pagarlo vale $x+vV_{\text{baja}}$. Conviene declarar solo si

$$
x>x^{\star}_j=v\bigl(V_{\text{sube}(j)}-V_{\text{baja}(j)}\bigr).\tag{9.4}
$$

> **Laboratorio interactivo: Hambre de bonificación: elige el monto de un siniestro pequeño y mira si al asegurado le conviene declararlo según su nivel**
>
> Apuesta antes de ver. Luego cambia el nivel, el descuento y la prima base. ¿Qué le pasa al umbral si el asegurado valora mucho el futuro (descuento 0 %)?
>
> Frecuencia 0,10, un solo siniestro este año, reglas −1/+2 del capítulo. Declarar lo paga el seguro y sube el nivel; no declarar lo pagas tú. Se compara el valor presente de las primas futuras.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html#09-lab-5

Belisario calcula con prima base de 180 dólares y descuento del $5\,\%$ anual (dos supuestos del ejemplo): los umbrales del nivel 1 al 6 son $65{,}53$, $129{,}42$, $178{,}97$, $249{,}74$, $185{,}85$ y $113{,}65$. El nivel 4 es el más hambriento, porque un siniestro lo lleva al tope. Si el asegurado retiene también los siniestros futuros que le convenga, los umbrales cambian; el **algoritmo de Lemaire** itera la fórmula hasta que se estabilizan, y aquí casi no se mueven (van de $65{,}33$ a $249{,}45$) porque los siniestros de menos de 250 dólares son raros con montos gamma de media 1 500.

*Diagrama: **Dos medidas del sistema**: la elasticidad por frecuencia (lejos del ideal) y el umbral de retención por nivel* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html#09-diagrama-10))

> **Un caso real.** Una mutual de la región que introduce un *bonus-malus* corre este riesgo: que caiga el número de siniestros **declarados** de poco monto y parezca que el riesgo bajó, cuando en parte son los asegurados pagando esos daños. Si luego se tarifica con la frecuencia declarada, la prima puede salir corta. Conviene guardar también los daños no declarados que se conozcan, por ejemplo por inspecciones.

## Ejercicios

**Ejercicio 9.1** ★☆☆. La flota D tiene 138 vehículos-año y 15 siniestros. Con $k=197{,}99$ y $\hat m=0{,}10082$, calcula su $Z$, su frecuencia de credibilidad y su prima pura.

**Pista.** $Z=w/(w+k)$ y la prima pura es la frecuencia por 1 500.

**Solución.** $Z=138/335{,}99=0{,}4107$. La frecuencia propia es $15/138=0{,}1087$; la de credibilidad, $0{,}4107\cdot0{,}1087+0{,}5893\cdot0{,}10082=0{,}1041$. La prima pura, $156{,}08$ dólares.

**Ejercicio 9.2** ★☆☆. Con $p=90\,\%$ y $k=10\,\%$, ¿cuántos siniestros exige la credibilidad completa de la frecuencia? ¿Y de la pérdida total con montos gamma de forma 2?

**Pista.** Dividir $k$ por dos cuadruplica $n_F$; aquí es al revés.

**Solución.** $(1{,}6449/0{,}1)^2=270{,}55$ siniestros, un cuarto de $1\,082$. Con montos, $270{,}55\cdot1{,}5=405{,}83$.

**Ejercicio 9.3** ★☆☆. Con la verdad de la simulación ($\alpha=4$, $\beta=40$), calcula la prima bayesiana de la flota B usando solo 2024 (81 vehículos, 19 siniestros).

**Pista.** La posterior es $\text{Gamma}(\alpha+s,\beta+w)$.

**Solución.** $\text{Gamma}(23,121)$, de media $23/121=0{,}1901$. Es $Z=81/121=0{,}669$ por $19/81=0{,}2346$ más $0{,}331$ por $0{,}10$.

**Ejercicio 9.4** ★★☆. Sea $X_i\mid\Theta$ exponencial de tasa $\Theta$ y $\Theta\sim\text{Gamma}(\alpha,\beta)$ con $\alpha>1$. Demuestra que la prima bayesiana $E[1/\Theta\mid x]$ es una fórmula de credibilidad y di cuál es $Z$.

**Pista.** La posterior es $\text{Gamma}(\alpha+n,\beta+\sum x_i)$ y, para $\Theta\sim\text{Gamma}(a,b)$, $E[1/\Theta]=b/(a-1)$.

**Solución.** La verosimilitud es $\Theta^ne^{-\Theta\sum x_i}$, así que la posterior es $\text{Gamma}(\alpha+n,\beta+\sum x_i)$ y $E[1/\Theta\mid x]=(\beta+\sum x_i)/(\alpha+n-1)$. Con $Z=n/(n+\alpha-1)$, esto es $Z\bar x+(1-Z)\,\beta/(\alpha-1)$, donde $\beta/(\alpha-1)=E[1/\Theta]$. Es credibilidad exacta con $k=\alpha-1$.

**Ejercicio 9.5** ★★☆. Usa el teorema [Teorema 9.7](https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html#tr09-buhlmann) para hallar el error cuadrático medio de la prima de la flota B con $a=0{,}000621$ y $Z=0{,}665$. ¿Cuántas veces mayor sería sin usar sus datos?

**Pista.** El error es $a(1-Z)$; sin datos, $Z=0$.

**Solución.** $0{,}000621\cdot0{,}335=0{,}000208$, una desviación de $0{,}0144$. Sin datos sería $a=0{,}000621$: casi tres veces más.

**Ejercicio 9.6** ★★☆. Un *bonus-malus* de tres niveles (70, 100 y 130 %): sin siniestros se baja un nivel; con al menos uno se va al 3. Calcula $\pi$ para $\lambda=0{,}1$ y la prima media.

**Pista.** Con $q=1-e^{-\lambda}$: $\pi_3=q$, $\pi_2=(1-q)\pi_3$.

**Solución.** Sea $p=e^{-\lambda}$. De $\pi_3=(1-p)(\pi_1+\pi_2+\pi_3)$ sale $\pi_3=1-p$; de $\pi_2=p\pi_3$, $\pi_2=p(1-p)$; y $\pi_1=1-\pi_2-\pi_3=p^2$. Con $p=0{,}9048$: $(0{,}8187;\ 0{,}0861;\ 0{,}0952)$ y la prima media es $0{,}783$.

**Ejercicio 9.7** ★★★. Para el sistema del ejercicio anterior, demuestra que $\eta(\lambda)=\lambda p(0{,}3+0{,}6p)/\bar P$ con $p=e^{-\lambda}$ y evalúala en $\lambda=0{,}1$.

**Pista.** Escribe $\bar P$ como polinomio en $p$ y usa $dp/d\lambda=-p$.

**Solución.** $\bar P=0{,}7p^2+p(1-p)+1{,}3(1-p)=1{,}3-0{,}3p-0{,}3p^2$. Luego $d\bar P/d\lambda=(-0{,}3-0{,}6p)(-p)=p(0{,}3+0{,}6p)$ y $\eta=\lambda\bar P'/\bar P$. En $0{,}1$: $0{,}1\cdot0{,}9048\cdot0{,}8429/0{,}783=0{,}097$.

**Ejercicio 9.8** ★★★. Si todas las flotas tienen la misma exposición $w_0$ y el mismo número de años, muestra que $\hat a=S^2-\hat s^2/w_0$, donde $S^2=\sum(\bar X_i-\bar X)^2/(I-1)$, y explica por qué resta $\hat s^2/w_0$.

**Pista.** Sustituye $w_i=w_0$ en [(9.3)](https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html#eq:tr09-estimadores): $w=Iw_0$ y $\sum w_i^2/w=w_0$.

**Solución.** El numerador es $w_0(I-1)S^2-(I-1)\hat s^2$ y el denominador $Iw_0-w_0=(I-1)w_0$; el cociente es $S^2-\hat s^2/w_0$. La dispersión observada de las medias mezcla la real, $a$, con el ruido de muestreo, $s^2/w_0$: hay que quitar el segundo para quedarse con la primera.

## Con la IA

### Prompt para la IA: Comprueba mi credibilidad empírica

```
Te paso una tabla con el número de grupos, los períodos, las exposiciones y los siniestros de cada uno. Calcula paso a paso ŝ², â, k, los Z y la media de credibilidad de Bühlmann-Straub, dime si â salió negativa y qué significa, y cuánto de fiable es k con tan pocos grupos. Propón cómo medir esa incertidumbre por simulación.
```

### Prompt para la IA: Diseña un bonus-malus conmigo

```
Quiero un sistema de 8 niveles con primas entre 50 y 150 % para una cartera con frecuencia media 0,12 y gran heterogeneidad. Propón reglas, calcula la distribución estacionaria, la elasticidad de Loimaranta y los umbrales de retención con prima base de 200 y descuento del 4 %, y dime qué perdería en ingresos frente a no tener sistema.
```

## La idea clave

La prima de credibilidad es la mejor aproximación lineal a la prima bayesiana: un promedio ponderado entre tu historia y la de la cartera. El peso $Z=w/(w+k)$ crece con la exposición $w$ y con la dispersión real entre grupos ($k=s^2/a$), y es exacto en las familias conjugadas. La fluctuación limitada da una regla distinta, $\sqrt{n/n_F}$, sin mirar la dispersión entre grupos. El *bonus-malus* es la versión en escalera: una cadena de Markov con distribución estacionaria, poca elasticidad y un incentivo a no declarar.

*Un grupo pequeño no se juzga por su año malo: se le cree en proporción a lo que sus datos pueden decir.*

## Pruébate

### Pruébate

- **¿Qué pasa con $Z$ si la exposición crece sin límite?**
  Respuesta: Tiende a 1: la experiencia propia basta.
- **¿Qué pasa si $a=0$?**
  Respuesta: $k$ es infinito y $Z=0$: todos los grupos son iguales y se cobra la media.
- **¿Cuándo coinciden Bayes y Bühlmann?**
  Respuesta: Cuando la media a posteriori es lineal en los datos, como en las familias exponenciales con previa conjugada.
- **¿Por qué la flota C sube su frecuencia?**
  Respuesta: Porque fue mejor de lo que sus 242 vehículos-año permiten creer: se le mezcla con la media, que es mayor.
- **¿Qué mide la elasticidad de Loimaranta?**
  Respuesta: El cambio porcentual de la prima estacionaria por cada 1 % de cambio en la frecuencia.
- **¿Por qué el nivel 4 retiene siniestros mayores?**
  Respuesta: Porque declararlo lo lleva del 4 al 6, el tope, y el costo futuro es el mayor.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es el modelo de regresión de Hachemeister y por qué permite que cada estado tenga su propia tendencia?
   Pista: busca «Hachemeister regression credibility model».
2. ¿Qué es un estimador de James-Stein y qué tiene que ver con el encogimiento de las flotas?
   Pista: busca «James-Stein estimator shrinkage».
3. ¿Cómo se calibran las primas de los niveles de un *bonus-malus* con criterio de Norberg?
   Pista: busca «Norberg optimal scale bonus-malus».
4. ¿Qué países regulan su *bonus-malus* por ley y cuáles lo dejan al mercado?
   Pista: busca «bonus-malus systems Lemaire international comparison».

## Para saber más

### Para saber más

- [Bühlmann, Experience rating and credibility (1967)](https://www.casact.org/sites/default/files/database/astin_vol4no3_199.pdf) · el artículo original de la credibilidad lineal, en inglés
- [Credibility theory](https://en.wikipedia.org/wiki/Credibility_theory) · panorama de los enfoques clásico, bayesiano y de Bühlmann, en inglés
- [Bühlmann model](https://en.wikipedia.org/wiki/B%C3%BChlmann_model) · las fórmulas de la prima lineal, en inglés
- [actuar: credibilidad](https://cran.r-project.org/web/packages/actuar/vignettes/credibility.pdf) · cómo cm calcula Bühlmann-Straub y los modelos jerárquicos, en inglés
- [Bonus–malus](https://en.wikipedia.org/wiki/Bonus%E2%80%93malus) · los sistemas y su historia, en inglés
- [Service-Public: coefficient de réduction-majoration](https://www.service-public.fr/particuliers/vosdroits/F2655) · el sistema legal francés, en francés
- [scikit-learn: TargetEncoder](https://scikit-learn.org/stable/modules/preprocessing.html) · el encogimiento empírico bayesiano en una biblioteca de aprendizaje automático, en inglés
