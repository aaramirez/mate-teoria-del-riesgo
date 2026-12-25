---
titulo: "Primas a priori: tarificación con modelos lineales generalizados"
curso: "Teoría del riesgo"
posicion: "Capítulo 08 de 20"
url: https://aaramirez.github.io/mate-teoria-del-riesgo/08-primas-a-priori-con-glm.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Primas a priori: tarificación con modelos lineales generalizados

*No todos los conductores de la mutual pesan igual. En la base del gremio de 30 000 pólizas, un joven de 18 a 25 años en la capital con un auto de alta potencia tiene 3,2 veces la frecuencia del conductor de referencia y una prima pura de 570 dólares al año frente a 118. El capítulo construye esa tarifa con modelos lineales generalizados: Poisson con la exposición como offset para la frecuencia, gamma para la severidad, y el producto como prima pura.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-teoria-del-riesgo/08-primas-a-priori-con-glm.html.

El material de Matemática está en proceso de curado: puede tener errores.

La [teoría colectiva](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html) modeló el total de la cartera como si todas las pólizas fueran iguales. Para cobrar, eso no basta: quien conduce poco en una zona rural no debería pagar lo mismo que un joven en la capital. Aquí se estima cuánto aporta cada característica al número y al monto de los siniestros.

**Observación 8.1** (El caso de Mutual Ejemplo). Mutual Ejemplo tiene 500 vehículos y Belisario Montilla es su actuario. Con unos 50 siniestros al año no alcanza para separar edad, zona y potencia, así que usa la **base común del gremio** de mutuales: 30 000 pólizas de un año, con edad, zona, potencia, exposición, siniestros y montos de **daño propio** (reparar el auto asegurado); no es la base de daños a terceros del [cap. 5](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html). Es lo que se hace en el mercado. Los datos son ficticios.

> **Imagínalo así.** Una receta de panadería da la masa base y luego la ajusta: más harina integral, un poco más de agua; horno alto, menos tiempo. Una tarifa multiplicativa hace lo mismo: una prima base y un factor por cada característica. El joven paga la base por su factor de edad, por el de su zona y por el de su auto.

## Primas a priori y a posteriori: el perfil antes de la experiencia

Hay dos momentos para fijar una prima. Antes de que el asegurado tenga historia en la mutual, solo se sabe su **perfil**: edad, zona, potencia del vehículo. La **prima a priori** (*a priori premium*) se calcula con eso. Después, con los años, se sabe si ese asegurado o esa flota ha tenido siniestros, y la prima se corrige: es la **prima a posteriori** (*a posteriori premium*), que se trata en [credibilidad y bonus-malus](https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html).

*Diagrama: **Antes y después de la experiencia.** La prima a priori parte del perfil; la experiencia propia la corrige más tarde.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/08-primas-a-priori-con-glm.html#08-diagrama-2))

La tarifa a priori no dice que un joven en particular vaya a chocar. Dice que, en promedio, quienes se parecen a él chocan más, y que si todos pagaran igual, los de poco riesgo subsidiarían a los de mucho y terminarían yéndose a otra aseguradora, con lo que la cartera quedaría con los peores riesgos: la **selección adversa** (*adverse selection*). En la base del gremio, la prima plana, el monto observado entre los años de exposición, es 160,23 dólares por póliza y año. Qué se puede usar como criterio de tarifa lo deciden las leyes de cada país.

*Diagrama: **De los datos a la tarifa.** Un modelo para cuántos siniestros, otro para cuánto cuestan, su producto y el recargo.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/08-primas-a-priori-con-glm.html#08-diagrama-1))

## La familia exponencial de dispersión y el enlace logarítmico

Un **modelo lineal generalizado** (*generalized linear model*, GLM) tiene tres piezas: una distribución para la respuesta $Y$, un **predictor lineal** $\eta=x^\top\beta$ y un **enlace** (*link function*) $g$ con $g(\mu)=\eta$, donde $\mu=E[Y]$. La teoría completa está en [Modelos lineales](https://aaramirez.github.io/mate-modelos-lineales/11-regresion-logistica-y-glm.html); aquí solo lo que usa la tarifa.

**Definición 8.2** (familia exponencial de dispersión). $Y$ pertenece a la **familia exponencial de dispersión** (*exponential dispersion family*, EDF) con peso $w$ si su densidad o función de probabilidad es

$$
f(y;\theta,\phi)=\exp\Bigl(\frac{w\,\bigl(y\theta-b(\theta)\bigr)}{\phi}+c(y,\phi,w)\Bigr),\tag{8.1}
$$

con $\theta$ el **parámetro natural**, $\phi>0$ la **dispersión** y $b$ una función suave.

Derivando la identidad $\int f=1$ se obtiene $E[Y]=b'(\theta)$ y $\operatorname{Var}(Y)=\phi\,b''(\theta)/w$. Como $\mu=b'(\theta)$, la varianza se escribe $\phi V(\mu)/w$, con $V$ la **función de varianza**. El enlace que cumple $g(\mu)=\theta$ es el **canónico**.

| distribución | $b(\theta)$ | $V(\mu)$ | enlace canónico |
|---|---|---|---|
| Poisson | $e^\theta$ | $\mu$ | logaritmo |
| gamma | $-\ln(-\theta)$ | $\mu^2$ | inverso ($-1/\mu$) |
| Tweedie, $1<p<2$ | $\frac{((1-p)\theta)^{(2-p)/(1-p)}}{2-p}$ | $\mu^p$ | $\mu^{1-p}/(1-p)$ |

Las tarifas casi siempre usan el **enlace logarítmico**, $\mu=e^{x^\top\beta}$, aun con la gamma, donde no es el canónico. La razón es comercial: los efectos se multiplican, $\mu=e^{\beta_0}\cdot e^{\beta_1x_1}\cdot e^{\beta_2x_2}$, la prima nunca es negativa, y cada factor se explica solo.

*Diagrama: **Las tres piezas de un GLM.** Predictor lineal, enlace y distribución. Con el enlace logarítmico los efectos se multiplican.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/08-primas-a-priori-con-glm.html#08-diagrama-5))

## Frecuencia con Poisson y la exposición como offset

No todas las pólizas estuvieron aseguradas el año completo. La **exposición** (*exposure*) $e_i$ es la fracción de año que duró la póliza. Si la tasa anual de siniestros es $\lambda_i$, el número observado en la póliza $i$ es $N_i\sim\text{Poisson}(e_i\lambda_i)$ y, con enlace logarítmico,

$$
\ln E[N_i]=\ln e_i+x_i^\top\beta.\tag{8.2}
$$

El término $\ln e_i$ entra en el predictor con coeficiente fijo en 1: es el **offset** (*offset*), un término conocido que no se estima.

**Proposición 8.3** (el offset equivale a modelar la tasa con pesos). La verosimilitud de $N_i\sim\text{Poisson}(e_i\lambda_i)$ con $\ln\lambda_i=x_i^\top\beta$ tiene las mismas ecuaciones de puntaje que la de la frecuencia observada $y_i=N_i/e_i$, como Poisson con media $\lambda_i$ y peso $e_i$.

**Demostración · [Proposición 8.3](https://aaramirez.github.io/mate-teoria-del-riesgo/08-primas-a-priori-con-glm.html#tr08-offset-peso).** La log-verosimilitud del conteo es $\sum_i\bigl[N_i\ln(e_i\lambda_i)-e_i\lambda_i-\ln N_i!\bigr]=\sum_i e_i\bigl[y_i\ln\lambda_i-\lambda_i\bigr]+\text{constante}$, con $y_i=N_i/e_i$. El término entre corchetes es la log-verosimilitud de una observación Poisson de media $\lambda_i$, con peso $e_i$. Como la constante no depende de $\beta$, las derivadas respecto de $\beta$ coinciden. $\blacksquare$

∎

**El modelo del gremio.** Las variables son categóricas, así que cada una se codifica con ficticias y una categoría base: 41 a 65 años, zona urbana y potencia media. La base tiene frecuencia $e^{\hat\beta_0}=0{,}0838$ siniestros por año, y las **relatividades** (*relativities*) son $e^{\hat\beta_j}$:

| nivel | relatividad | intervalo del 95 % |
|---|---|---|
| edad 18-25 | 1,828 | 1,585 a 2,108 |
| edad 26-40 | 1,126 | 1,012 a 1,253 |
| edad 66+ | 1,308 | 1,134 a 1,508 |
| zona rural | 0,752 | 0,669 a 0,845 |
| zona capital | 1,293 | 1,165 a 1,435 |
| potencia baja | 0,908 | 0,816 a 1,011 |
| potencia alta | 1,344 | 1,200 a 1,504 |

Los datos se generaron con estas relatividades verdaderas: 1,80, 1,10 y 1,25 para las edades, 0,75 y 1,35 para las zonas, 0,90 y 1,25 para la potencia. Las estimaciones caen cerca y los intervalos las contienen.

**¿Qué pasa sin offset?** Si se ajusta el número de siniestros ignorando la duración, la relatividad de 18-25 baja de 1,83 a 1,33. La razón está en los datos: los jóvenes entran y salen más, y el 66 % de sus pólizas dura seis meses o menos (30 % en los demás); su exposición media es 0,46 años contra 0,64. Menos tiempo asegurado significa menos ocasión de chocar, y sin offset eso se confunde con ser mejores conductores.

*Diagrama: **La exposición no se reparte igual.** Dos de cada tres pólizas de 18 a 25 años son cortas.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/08-primas-a-priori-con-glm.html#08-diagrama-3))

> **Laboratorio interactivo: Con y sin offset: ajusta la frecuencia ignorando la exposición y mira el sesgo en las pólizas de pocos meses**
>
> El laboratorio ajusta en tu navegador las dos versiones del modelo sobre las 72 celdas del gremio. Elige una variable y compara las relatividades; después revela las verdaderas. Abajo, los siniestros ajustados contra los observados en las pólizas cortas y largas. Antes de pulsar «Ajustar», apuesta en cuál de los dos grupos se equivoca más, en proporción, el modelo sin offset.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/08-primas-a-priori-con-glm.html#08-lab-1

## Severidad con gamma, ajustada solo sobre las pólizas con siniestro

El monto solo se observa cuando hay siniestro. La **severidad** (*severity*) se ajusta sobre las 1 796 pólizas que tienen al menos uno, con respuesta $\bar y_i=$ monto total entre número de siniestros. El promedio de $n_i$ montos gamma de la misma media tiene varianza $\phi\mu^2/n_i$, así que el peso es $w_i=n_i$.

Con distribución gamma y enlace logarítmico, la severidad base es $e^{\hat\beta_0}=1\,411$ dólares y las relatividades son: edad 18-25, 1,197; 26-40, 1,045; 66+, 1,141; capital, 0,970; rural, 1,210; potencia alta, 1,308; baja, 0,819. La dispersión estimada es $\hat\phi=0{,}502$, es decir, una forma de la gamma cercana a 2, la que usa la mutual. Los valores verdaderos son: edad 1,20, 1,00 y 1,05; rural 1,15; capital 0,95; potencia baja 0,85 y alta 1,30.

La gamma conviene porque los montos son positivos y su dispersión crece con la media: la varianza proporcional a $\mu^2$ significa un coeficiente de variación constante. La alternativa habitual es la lognormal. Con montos de cola muy pesada ni una ni otra sirven, y hay que pasar a las del [cap. 5](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html) y a las de [valores extremos](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html).

## La prima pura como frecuencia por severidad, y la Tweedie

La prima pura de una póliza es su costo esperado por año. Si el número $N$ y los montos son independientes, la [fórmula de la suma aleatoria](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html) da

$$
E[\text{costo}]=E[N]\,E[X]=\lambda\cdot\mu_X.
$$

Como ambos modelos tienen enlace logarítmico, la prima pura del perfil es el producto de las dos bases por las relatividades multiplicadas. Se puede también ajustar de una vez el costo por póliza, que es casi siempre cero y a veces grande, con una distribución que lo permita.

**Definición 8.4** (distribución de Tweedie). La **Tweedie** con potencia $p\in(1,2)$, media $\mu>0$ y dispersión $\phi$ es la distribución de la EDF con $V(\mu)=\mu^p$, $b(\theta)=((1-p)\theta)^{(2-p)/(1-p)}/(2-p)$ y $\theta=\mu^{1-p}/(1-p)$.

**Teorema 8.5** (la Tweedie es una Poisson compuesta de gammas). Sea $p\in(1,2)$ y $Y=X_1+\dots+X_N$ con $N\sim\text{Poisson}(\lambda)$ y $X_j$ gamma de forma $\alpha$ y escala $\eta$ (como en el [cap. 5](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html); aquí $\eta$ no es el predictor lineal), independientes, con

$$
\lambda=\frac{\mu^{2-p}}{\phi(2-p)},\qquad\alpha=\frac{2-p}{p-1},\qquad\eta=\phi(p-1)\mu^{p-1}.\tag{8.3}
$$

Entonces $Y\sim\text{Tweedie}(p,\mu,\phi)$.

**Demostración · [Teorema 8.5](https://aaramirez.github.io/mate-teoria-del-riesgo/08-primas-a-priori-con-glm.html#tr08-tweedie-cp).** La idea es comparar las funciones generatrices de momentos. Para una variable de la EDF con peso 1, integrando la densidad con $\theta+t\phi$ en el lugar de $\theta$ se obtiene $E[e^{tY}]=\exp\bigl([b(\theta+t\phi)-b(\theta)]/\phi\bigr)$. Se calcula $b$. Como $(1-p)\theta=\mu^{1-p}$ y $\frac{2-p}{1-p}=-\alpha$, es $b(\theta)=\mu^{2-p}/(2-p)$, o sea $b(\theta)/\phi=\lambda$. Además,

$$
(1-p)(\theta+t\phi)=\mu^{1-p}-(p-1)\phi t=\mu^{1-p}\bigl(1-(p-1)\phi\mu^{p-1}t\bigr)=\mu^{1-p}(1-\eta t).
$$

Elevando a $-\alpha$, $b(\theta+t\phi)/\phi=\lambda(1-\eta t)^{-\alpha}$ para $t<1/\eta$. Entonces

$$
E[e^{tY}]=\exp\bigl(\lambda\bigl[(1-\eta t)^{-\alpha}-1\bigr]\bigr),
$$

que es la generatriz de la Poisson compuesta del [cap. 7](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html), con $M_X(t)=(1-\eta t)^{-\alpha}$. La generatriz es finita en un entorno de cero, así que determina la distribución. Queda por ver que ese miembro de la familia exponencial de dispersión exista, y lo construye la propia Poisson compuesta: $\lambda\eta^{-\alpha}$ no depende de $\mu$ y $-y/\eta=y\theta/\phi$, de modo que su densidad para $y>0$, y la masa $e^{-\lambda}$ en cero, tienen la forma [(8.1)](https://aaramirez.github.io/mate-teoria-del-riesgo/08-primas-a-priori-con-glm.html#eq:tr08-edf). $\blacksquare$

∎

De ahí salen la media, $\lambda\alpha\eta=\mu$, la varianza, $\lambda\alpha(\alpha+1)\eta^2=\phi\mu^p$, y la probabilidad de costo cero, $P(Y=0)=e^{-\lambda}$. Al revés, **toda** Poisson compuesta de gammas es Tweedie con $p=(\alpha+2)/(\alpha+1)$. La cartera base, $\lambda=0{,}1$, montos de forma 2 y escala 750, es una Tweedie con $p=4/3$, $\mu=150$ y $\phi=423{,}5$: el 90,5 % de las pólizas cuesta cero en un año. Al subir $p$ de 1 a 2, la distribución pasa de una Poisson escalada a una gamma pura.

*Diagrama: **La Tweedie con tres potencias.** Al subir $p$ la cola se alarga. La masa en cero crece de 1,2 a 1,6, pero no hasta el final: con esta media y esta dispersión llega a su máximo (0,968) cerca de $p=1{,}8$ y cae a cero en $p=2$, la gamma.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/08-primas-a-priori-con-glm.html#08-diagrama-6))

> **Laboratorio interactivo: Tweedie: mueve el parámetro de potencia entre 1 y 2 y mira la masa en cero y la cola del costo por póliza**
>
> Con los deslizadores de $p$, $\mu$ y $\phi$ verás la densidad de los costos positivos y la barra de la probabilidad de costo cero; la lectura traduce la Tweedie a su Poisson y sus gammas. Antes de mover $p$ hacia 1,05, apuesta: ¿qué forma tomará la curva?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/08-primas-a-priori-con-glm.html#08-lab-2

Ajustar una Tweedie con $p=1{,}5$ directamente al costo por póliza-año (con la exposición como peso) da una relatividad de 2,188 para los jóvenes, que coincide con el producto de la frecuencia y la severidad, $1{,}828\cdot1{,}197=2{,}188$. En otros niveles se acercan sin ser iguales: 1,510 frente a 1,492 en los de 66 o más, y 1,789 frente a 1,758 en la potencia alta. Los dos caminos suelen dar tarifas parecidas; hacer dos modelos permite ver dónde está el efecto, la Tweedie ahorra un modelo y evita una selección de variables doble.

## Relatividades y tarifa multiplicativa; el equilibrio de la cartera

Con los dos modelos, la prima pura de cualquier perfil es un producto. La base, 41 a 65, urbana, potencia media: $0{,}0838\cdot1\,411=118{,}2$ dólares al año; con el recargo $\theta=0{,}20$, 141,8. Para un joven de la capital con auto potente: la frecuencia $0{,}0838\cdot1{,}828\cdot1{,}293\cdot1{,}344=0{,}266$ y la severidad $1\,411\cdot1{,}197\cdot0{,}970\cdot1{,}308=2\,142$: prima pura 570, prima con recargo 684. La tarifa reparte: la plana de 160 dólares sería barata para unos y cara para otros.

*Diagrama: **Las relatividades con sus intervalos.** La edad pesa en la frecuencia, la potencia en las dos, y la zona rural tiene menos siniestros pero más caros.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/08-primas-a-priori-con-glm.html#08-diagrama-4))

*Diagrama: **La tarifa multiplicativa.** La base por un factor por cada característica, primero en frecuencia y luego en severidad.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/08-primas-a-priori-con-glm.html#08-diagrama-7))

> **Laboratorio interactivo: Tarifa multiplicativa: activa variables tarifarias (edad, zona, potencia) y mira cambiar las relatividades y la prima de cinco perfiles**
>
> Desmarca una variable y el laboratorio vuelve a ajustar los dos modelos: cambian las bases, las relatividades y la prima con recargo de cinco perfiles. ¿Qué perfil se encarece más al quitar la edad? ¿Sigue cuadrando el total?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/08-primas-a-priori-con-glm.html#08-lab-3

Una propiedad hace al enlace canónico especialmente útil: la cartera queda **en equilibrio**.

**Teorema 8.6** (equilibrio con enlace canónico). Sea un GLM con enlace canónico, pesos $w_i$ y dispersión $\phi$ común. El estimador de máxima verosimilitud cumple, para toda columna $j$ de $X$,

$$
\sum_{i}w_i\,\bigl(y_i-\hat\mu_i\bigr)\,x_{ij}=0.\tag{8.4}
$$

En particular, con constante, $\sum w_i\hat\mu_i=\sum w_iy_i$; y si $x_{ij}$ es la ficticia de un nivel, los ajustados de ese nivel suman lo observado.

**Demostración · [Teorema 8.6](https://aaramirez.github.io/mate-teoria-del-riesgo/08-primas-a-priori-con-glm.html#tr08-equilibrio).** La log-verosimilitud es $\ell=\sum_i w_i\bigl(y_i\theta_i-b(\theta_i)\bigr)/\phi+\text{constante}$. Con enlace canónico $\theta_i=\eta_i=x_i^\top\beta$, así que

$$
\frac{\partial\ell}{\partial\beta_j}=\frac1\phi\sum_iw_i\bigl(y_i-b'(\theta_i)\bigr)x_{ij}=\frac1\phi\sum_iw_i(y_i-\mu_i)x_{ij}.
$$

En el máximo las derivadas son cero. La columna de unos da el total; la ficticia de un nivel, el total del nivel. En los niveles base, que no tienen ficticia, se resta del total lo de los demás niveles de esa variable. $\blacksquare$

∎

Con la Poisson y enlace logarítmico, y con $y_i=N_i/e_i$ y $w_i=e_i$, resulta $\sum_i e_i\hat\lambda_i=\sum_iN_i$ en cada nivel: **las primas de frecuencia suman exactamente los siniestros observados**, 1 871 en el gremio, también por edad, zona y potencia. Es el **método de los totales marginales** (*method of marginal totals*) que usaban los actuarios antes de los GLM.

Con otro enlace, las ecuaciones son $\sum w_i(y_i-\mu_i)\,x_{ij}/\bigl(V(\mu_i)g'(\mu_i)\bigr)=0$. Para la gamma con enlace logarítmico queda $\sum w_i(y_i/\mu_i-1)x_{ij}=0$: cuadran las **razones**, no los montos. La severidad del gremio suma 2 980 519 ajustados frente a 2 980 357 observados, una diferencia de 162 dólares; con el enlace canónico inverso cuadraría exacta.

> **Laboratorio interactivo: Equilibrio de la cartera: compara la suma de las frecuencias ajustadas con los siniestros observados con enlace canónico y con otro enlace**
>
> Elige el enlace de la frecuencia y el de la severidad, y la variable por la que miras los totales. Las barras son la diferencia entre lo ajustado y lo observado por nivel, en verde cuando es cero. ¿Con cuál enlace cuadra el total y no los niveles?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/08-primas-a-priori-con-glm.html#08-lab-4

*Diagrama: **Equilibrio por grupo de edad.** Con el enlace canónico la diferencia es cero en cada grupo; con identidad o raíz, no.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/08-primas-a-priori-con-glm.html#08-diagrama-8))

Con la Poisson y los enlaces identidad o raíz cuadrada el total sigue cuadrando, pero cada nivel no.

### Práctica (en la terminal): Frecuencia y severidad en `statsmodels` (o en R) sobre la cartera francesa freMTPL2, con la exposición como offset

Trabajas en la carpeta `riesgo` del [cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html), con el entorno activado. Los datos, `freMTPL2freq` y `freMTPL2sev` del paquete `CASdatasets`, no están en **CRAN** (*Comprehensive R Archive Network*, el repositorio oficial de paquetes de R); el programa los descarga de [OpenML](https://www.openml.org/d/41214), sin registro (unos 37 MB la primera vez). Ajustar el modelo tarda alrededor de un minuto.

```
# Windows
cd $HOME\riesgo
.venv\Scripts\activate

# macOS y Linux
cd ~/riesgo
source .venv/bin/activate
```

1. Guarda este programa como `tarifa_fremtpl.py`.

```
"""Cap. 8: frecuencia (Poisson con offset) y severidad (gamma) en la cartera francesa freMTPL2.
Uso: python tarifa_fremtpl.py   (en la carpeta riesgo, con el entorno activado; escribe tarifa_fremtpl.png)
La primera vez descarga dos archivos de OpenML (36 MB y 0,4 MB) y los deja en la carpeta."""
import urllib.request
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf

URLS = {"freMTPL2freq.arff": "https://www.openml.org/data/v1/download/20649148/freMTPL2freq.arff",
        "freMTPL2sev.arff": "https://www.openml.org/data/v1/download/20649149/freMTPL2sev.arff"}

def leer(nombre):
    if not Path(nombre).exists():
        print("descargando", nombre)
        urllib.request.urlretrieve(URLS[nombre], nombre)
    lineas = Path(nombre).read_text(encoding="utf-8").splitlines()
    inicio = next(i for i, l in enumerate(lineas) if l.lower().startswith("@data")) + 1
    columnas = [l.split()[1] for l in lineas if l.lower().startswith("@attribute")]
    return pd.read_csv(nombre, skiprows=inicio, names=columnas, quotechar="'")

freq = leer("freMTPL2freq.arff")
sev = leer("freMTPL2sev.arff")
freq["IDpol"] = freq["IDpol"].astype(int)
freq["VehGas"] = freq["VehGas"].str.strip("'")

# limpieza usual: la exposición no pasa de un año y los conteos se topan en 4
freq["Exposure"] = freq["Exposure"].clip(upper=1)
brutos = int(freq["ClaimNb"].sum())
freq["ClaimNb"] = freq["ClaimNb"].clip(upper=4)
freq["edad"] = pd.cut(freq["DrivAge"], [17, 25, 40, 65, 200], labels=["18-25", "26-40", "41-65", "66+"]).astype(str)
freq["auto"] = pd.cut(freq["VehAge"], [-1, 1, 5, 10, 200], labels=["0-1", "2-5", "6-10", "11+"]).astype(str)
freq["potencia"] = freq["VehPower"].clip(upper=9).astype(int)
freq["bm"] = freq["BonusMalus"].clip(upper=150)
freq["densidad"] = np.log(freq["Density"])

formula = "C(edad, Treatment('41-65')) + C(auto) + C(potencia) + C(VehGas) + densidad + bm"
poisson = sm.families.Poisson()
con = smf.glm("ClaimNb ~ " + formula, freq, family=poisson, offset=np.log(freq["Exposure"])).fit()
sin = smf.glm("ClaimNb ~ " + formula, freq, family=poisson).fit()
print(f"\npólizas {len(freq)}, exposición {freq.Exposure.sum():.0f} años, siniestros {freq.ClaimNb.sum()}")
print(f"suma de frecuencias ajustadas {con.fittedvalues.sum():.2f}  (observados {freq.ClaimNb.sum()})")
freq["ajustada"] = con.fittedvalues
print("\nequilibrio por edad (observados y ajustados):")
print(freq.groupby("edad")[["ClaimNb", "ajustada"]].sum().round(2))
print("\nrelatividades de frecuencia, exp(coeficiente):")
print(pd.DataFrame({"con offset": np.exp(con.params), "sin offset": np.exp(sin.params)}).round(3))

# severidad: monto medio por póliza con siniestro, gamma con enlace log y peso = número de montos
s = sev.assign(IDpol=sev["IDpol"].astype(int)).groupby("IDpol")["ClaimAmount"].agg(["sum", "size"])
d = freq.merge(s, left_on="IDpol", right_index=True, how="inner")
d["media"] = d["sum"] / d["size"]
gamma = sm.families.Gamma(sm.families.links.Log())
ms = smf.glm("media ~ " + formula, d, family=gamma, var_weights=d["size"]).fit()
print(f"\nseveridad: {len(d)} pólizas con monto, {d['size'].sum()} montos, {d['sum'].sum():.0f} en total")
print(f"suma ajustada {(ms.fittedvalues * d['size']).sum():.0f} (el enlace log no es el canónico)")
print(f"mayor monto {sev.ClaimAmount.max():.0f}, media {sev.ClaimAmount.mean():.0f}, mediana {sev.ClaimAmount.median():.0f}")
print(f"siniestros contados en freq (sin topar): {brutos}, montos en sev: {len(sev)}")

nivel = freq.groupby("edad")[["ClaimNb", "Exposure", "ajustada"]].sum()
fig, ax = plt.subplots(figsize=(8, 4))
x = np.arange(len(nivel))
ax.bar(x - 0.2, nivel.ClaimNb / nivel.Exposure, 0.4, label="observada")
ax.bar(x + 0.2, nivel.ajustada / nivel.Exposure, 0.4, label="ajustada")
ax.set_xticks(x, nivel.index)
ax.set_ylabel("siniestros por año de exposición")
ax.legend()
plt.tight_layout()
plt.savefig("tarifa_fremtpl.png", dpi=120)
plt.show()
```

2. Córrelo.

```
# Windows
python tarifa_fremtpl.py

# macOS y Linux
python3 tarifa_fremtpl.py
```

3. Si prefieres R, con los dos archivos ya descargados en la carpeta, este guion hace lo mismo con `glm`. Guárdalo como `tarifa_fremtpl.R`.

```
# Cap. 8: la misma tarifa en R. Los archivos freMTPL2freq.arff y freMTPL2sev.arff, de OpenML, en la carpeta.
leer <- function(archivo) {
  lineas <- readLines(archivo, n = 100)
  inicio <- grep("^@data", lineas, ignore.case = TRUE)[1]
  nombres <- sapply(strsplit(grep("^@attribute", lineas, value = TRUE, ignore.case = TRUE), " "), `[`, 2)
  read.csv(archivo, skip = inicio, header = FALSE, col.names = nombres, quote = "'")
}
freq <- leer("freMTPL2freq.arff")
sev <- leer("freMTPL2sev.arff")

freq$Exposure <- pmin(freq$Exposure, 1)
freq$ClaimNb <- pmin(freq$ClaimNb, 4)
freq$edad <- relevel(cut(freq$DrivAge, c(17, 25, 40, 65, 200), c("18-25", "26-40", "41-65", "66+")), "41-65")
freq$auto <- cut(freq$VehAge, c(-1, 1, 5, 10, 200), c("0-1", "2-5", "6-10", "11+"))
freq$potencia <- factor(pmin(freq$VehPower, 9))
freq$bm <- pmin(freq$BonusMalus, 150)
freq$densidad <- log(freq$Density)

formula <- ClaimNb ~ edad + auto + potencia + VehGas + densidad + bm
con <- glm(formula, family = poisson, offset = log(Exposure), data = freq)
cat("suma ajustada", sum(fitted(con)), " observados", sum(freq$ClaimNb), "\n")
print(aggregate(cbind(ClaimNb, ajustada = fitted(con)) ~ edad, data = freq, FUN = sum))
print(round(exp(coef(con)), 3))

s <- aggregate(ClaimAmount ~ IDpol, data = sev, FUN = function(x) c(sum(x), length(x)))
s <- data.frame(IDpol = s$IDpol, suma = s$ClaimAmount[, 1], montos = s$ClaimAmount[, 2])
d <- merge(freq, s, by = "IDpol")
d$media <- d$suma / d$montos
ms <- glm(update(formula, media ~ .), family = Gamma(link = "log"), data = d, weights = montos)
cat("severidad: suma ajustada", sum(fitted(ms) * d$montos), " observada", sum(d$suma), "\n")
```

4. Córrelo.

```
Rscript tarifa_fremtpl.R
```

**Qué observar:** que la suma de las frecuencias ajustadas es 36 056, igual a los siniestros observados (con los conteos topados en 4), y que también cuadra en cada grupo de edad. Que la severidad ajustada (59,1 millones) no iguala la observada (59,9) porque el enlace logarítmico no es el canónico de la gamma. Que la relatividad de los jóvenes es menor que 1 (0,82): el coeficiente de bonus-malus ya recoge su mayor riesgo, y sin él cambiaría. Y que los datos públicos no son limpios: `freq` cuenta 36 102 siniestros y `sev` trae 26 639 montos.

## Devianza, sobredispersión y comparación de modelos

La **devianza** (*deviance*) es el doble de la diferencia entre la log-verosimilitud del modelo **saturado**, con un parámetro por observación, y la del modelo ajustado. Para la Poisson con respuesta de conteo,

$$
D=2\sum_i\Bigl[n_i\ln\frac{n_i}{\hat\mu_i}-(n_i-\hat\mu_i)\Bigr].\tag{8.5}
$$

Sola no dice mucho: con conteos casi siempre cero, su distribución no es ji-cuadrado, y su valor por grado de libertad no es un buen indicador. Lo que sí sirve son las **diferencias entre modelos anidados**: si el menor es correcto, $\Delta D/\phi$ es aproximadamente $\chi^2$ con tantos grados de libertad como parámetros añadidos. El **criterio de Akaike** (*AIC*, *Akaike information criterion*), $-2\ell+2k$, compara también modelos no anidados y penaliza los parámetros.

| modelo de frecuencia | $k$ | devianza | AIC |
|---|---|---|---|
| solo la constante | 1 | 10 186,63 | 13 826,66 |
| edad | 4 | 10 120,68 | 13 766,71 |
| zona | 3 | 10 111,69 | 13 755,72 |
| potencia | 3 | 10 145,96 | 13 789,98 |
| edad + zona | 6 | 10 045,59 | 13 695,62 |
| edad + potencia | 6 | 10 079,30 | 13 729,33 |
| zona + potencia | 5 | 10 071,04 | 13 719,07 |
| edad + zona + potencia | 8 | 10 004,42 | 13 658,45 |
| con interacción edad × zona | 14 | 9 999,60 | 13 665,63 |
| con interacción edad × potencia | 14 | 9 994,46 | 13 660,48 |

Quitar cualquiera de las tres variables sube la devianza de forma claramente significativa (41,2 con 2 grados de libertad al quitar la potencia; 66,6 con 3 al quitar la edad). Las interacciones no: $\Delta D=4{,}81$ con 6 grados de libertad ($p=0{,}57$) para edad y zona, y 9,96 ($p=0{,}13$) para edad y potencia. El AIC dice lo mismo, y el modelo se queda en las tres variables, sin interacciones. Con datos verdaderos sin interacción, es lo que debe pasar.

*Diagrama: **El AIC de nueve modelos.** El eje empieza en 13 640. El más bajo usa las tres variables; la interacción no compensa sus parámetros.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/08-primas-a-priori-con-glm.html#08-diagrama-9))

La **sobredispersión** (*overdispersion*) es el caso en que la varianza supera a la media, $\phi>1$. Se estima con la estadística de Pearson entre sus grados de libertad, $\hat\phi=\sum(n_i-\hat\mu_i)^2/\hat\mu_i\big/(n-k)$, que aquí es 1,0025: dadas las tres variables, la Poisson ajusta bien. Sin ellas, el número de siniestros por póliza tiene media 0,0624 y varianza 0,0635, una diferencia pequeña que además mezcla pólizas de duraciones distintas. Si $\hat\phi$ fuera mucho mayor, se usaría la **cuasi-Poisson**, que multiplica los errores estándar por $\sqrt{\hat\phi}$, o la binomial negativa del [cap. 6](https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html).

El ajuste por celda muestra otra cosa: las celdas grandes quedan cerca de la diagonal y las pequeñas se alejan por azar. Por eso no se tarifa celda por celda, sino con un modelo que presta información entre celdas.

*Diagrama: **Observado contra ajustado.** El tamaño del punto es la exposición de la celda.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/08-primas-a-priori-con-glm.html#08-diagrama-10))

> **Laboratorio interactivo: Devianza: agrega y quita variables y mira moverse la devianza y el AIC**
>
> Marca las variables y la interacción. El laboratorio ajusta el modelo, muestra $k$, $D$ y el AIC, compara con el modelo de las tres variables con el valor $p$ de la diferencia y dibuja el AIC de los demás (E es edad, Z zona y P potencia). ¿Puedes encontrar una combinación con un AIC menor que 13 658?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/08-primas-a-priori-con-glm.html#08-lab-5

> **En la práctica.** En las aseguradoras, la tarificación se hace con herramientas como Radar, Emblem o Akur8, o con `statsmodels`, R y bibliotecas de aprendizaje automático. Los GLM siguen siendo la base porque cada factor se puede explicar a un regulador y a un cliente. Sobre ellos se ponen árboles de decisión o redes, sobre todo para descubrir interacciones.

## Ejercicios

**Ejercicio 8.1** ★☆☆. Calcula la prima pura y la prima con recargo de un socio de 26 a 40 años, de zona rural y con auto de baja potencia.

**Pista.** Base de frecuencia 0,08379 y de severidad 1 410,8, por las relatividades de cada modelo.

**Solución.** Frecuencia $0{,}08379\cdot1{,}1261\cdot0{,}7520\cdot0{,}9084=0{,}06445$; severidad $1\,410{,}8\cdot1{,}0452\cdot1{,}2099\cdot0{,}8192=1\,461{,}6$. Prima pura $94{,}2$ dólares y con recargo $113{,}0$.

**Ejercicio 8.2** ★☆☆. Una póliza estuvo asegurada 3 meses y la tasa de su perfil es 0,2 siniestros al año. ¿Cuál es el offset y cuál la probabilidad de que no tenga siniestros?

**Pista.** $e=0{,}25$; la media es $e\lambda$.

**Solución.** El offset es $\ln0{,}25=-1{,}386$. La media es $0{,}05$ y $P(N=0)=e^{-0{,}05}=0{,}951$.

**Ejercicio 8.3** ★★☆. En un modelo gamma con enlace logarítmico y solo constante, demuestra que $\hat\mu$ es la media ponderada de los montos y que por tanto hay equilibrio. ¿Vale lo mismo con una sola variable categórica?

**Pista.** La ecuación es $\sum w_i(y_i/\mu-1)=0$.

**Solución.** Con constante, $\mu$ es común y $\sum w_i(y_i/\mu-1)=0$ da $\mu=\sum w_iy_i/\sum w_i$, así que $\sum w_i\mu=\sum w_iy_i$. Con una sola variable categórica (sin más regresores) cada nivel tiene su propia media $\mu_g$, y las ecuaciones de la constante y las ficticias equivalen a una por nivel: hay equilibrio en cada uno. Se rompe cuando hay dos o más variables, porque las medias de una celda dependen de ambas.

**Ejercicio 8.4** ★★☆. Una póliza tiene $\lambda=0{,}05$ y montos gamma de forma $\alpha=1{,}5$ y escala $\eta=1\,000$. ¿Qué Tweedie es? Da $p$, $\mu$ y $\phi$.

**Pista.** $p=(\alpha+2)/(\alpha+1)$ y $\lambda=\mu^{2-p}/(\phi(2-p))$.

**Solución.** $p=3{,}5/2{,}5=1{,}4$ y $\mu=\lambda\alpha\eta=75$. De $\lambda=\mu^{2-p}/(\phi(2-p))$, $\phi=75^{0{,}6}/(0{,}05\cdot0{,}6)=444{,}5$.

**Ejercicio 8.5** ★★☆. Comparas el modelo de tres variables con el que agrega la interacción edad × zona: $\Delta D=4{,}81$ y 6 parámetros más. ¿Se incluye? ¿Qué dice el AIC?

**Pista.** El AIC cambia en $-\Delta D+2\cdot6$.

**Solución.** El valor $p$ es $0{,}57$: la mejora es compatible con el azar. El AIC cambia en $-4{,}81+12=7{,}19$, así que empeora (13 665,6 frente a 13 658,4). No se incluye.

**Ejercicio 8.6** ★★★. Demuestra que en la Poisson con enlace logarítmico la suma de las frecuencias ajustadas de la zona rural es el número de siniestros observados en ella.

**Pista.** Usa el teorema de equilibrio con $x_{ij}$ la ficticia rural.

**Solución.** Con $y_i=n_i/e_i$ y $w_i=e_i$, la ecuación de la ficticia rural es $\sum_{i\in\text{rural}}e_i(y_i-\hat\lambda_i)=0$, es decir $\sum_{\text{rural}}n_i=\sum_{\text{rural}}e_i\hat\lambda_i$, que son las frecuencias ajustadas. Lo mismo vale para la capital; la zona urbana se obtiene restando de la ecuación de la constante.

**Ejercicio 8.7** ★★★. Demuestra para una Poisson con enlace potencia $\mu=\eta^k$ que la suma de los ajustados iguala a la observada, aunque no la de cada nivel.

**Pista.** La ecuación es $\sum w_i(y_i-\mu_i)\mu_i'(\eta)/\mu_i\,x_{ij}=0$, con $\mu_i'(\eta)/\mu_i=k/\eta_i$. Multiplica por $\beta_j$ y suma.

**Solución.** Las ecuaciones son $\sum_iw_i(y_i-\mu_i)\,k\,x_{ij}/\eta_i=0$. Multiplicando por $\beta_j$ y sumando en $j$, $\sum_j\beta_jx_{ij}=\eta_i$, que cancela el denominador: $k\sum_iw_i(y_i-\mu_i)=0$. Por nivel no se cancela, porque la ficticia no es una combinación ponderada por $1/\eta_i$.

**Ejercicio 8.8** ★★★. A partir de la generatriz de la demostración del [Teorema 8.5](https://aaramirez.github.io/mate-teoria-del-riesgo/08-primas-a-priori-con-glm.html#tr08-tweedie-cp), deduce la media y la varianza de la Tweedie.

**Pista.** Deriva $K(t)=\lambda[(1-\eta t)^{-\alpha}-1]$ dos veces en $t=0$.

**Solución.** $K'(t)=\lambda\alpha\eta(1-\eta t)^{-\alpha-1}$, así que $E[Y]=\lambda\alpha\eta$. $K''(0)=\lambda\alpha(\alpha+1)\eta^2$. Con los valores del teorema, $\lambda\alpha\eta=\frac{\mu^{2-p}}{\phi(2-p)}\cdot\frac{2-p}{p-1}\cdot\phi(p-1)\mu^{p-1}=\mu$, y $(\alpha+1)\eta=\phi\mu^{p-1}$, así que la varianza es $\mu\cdot\phi\mu^{p-1}=\phi\mu^p$.

## Con la IA

### Prompt para la IA: Revisa mi tarifa

```
Te paso las relatividades de un GLM de frecuencia y de severidad con sus errores estándar. Dime qué niveles no se distinguen de la base, qué habría que comprobar antes de creerles (offset, interacciones, variables que sustituyen a otras) y qué pregunta harías sobre los datos. No des por causales las relatividades.
```

## La idea clave

Una tarifa multiplicativa es un GLM con enlace logarítmico: frecuencia Poisson con la exposición como offset, severidad gamma sobre los que tuvieron siniestro, y la prima pura como producto. Con el enlace canónico los ajustados suman lo observado, en total y por nivel; con la Poisson, las primas suman exactamente los siniestros. La Tweedie con $1<p<2$ es la Poisson compuesta de gammas, y permite modelar el costo de una vez. Las variables se conservan si bajan la devianza y el AIC.

*Una tarifa multiplicativa es un GLM con enlace logarítmico, y con Poisson la cartera queda en equilibrio: las primas suman los siniestros.*

## Pruébate

### Pruébate

- **¿Por qué el offset tiene coeficiente 1?**
  Respuesta: Porque el número esperado es proporcional al tiempo asegurado: el doble de tiempo, el doble de siniestros.
- **¿Con qué datos se ajusta la severidad?**
  Respuesta: Solo con las pólizas que tienen siniestro, con peso igual al número de montos.
- **¿Qué es una relatividad?**
  Respuesta: El factor $e^{\beta}$ que multiplica la base al cambiar de categoría.
- **¿Cuándo cuadran las primas con lo observado en cada nivel?**
  Respuesta: Con el enlace canónico.
- **¿Qué distribución es una Poisson compuesta de gammas?**
  Respuesta: Una Tweedie con $p=(\alpha+2)/(\alpha+1)$, entre 1 y 2.
- **¿Para qué sirve el AIC?**
  Respuesta: Para comparar modelos penalizando los parámetros de más.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué modelo formalizó Akerlof en 1970 y por qué puede hacer que un mercado entero, también uno de seguros, se deshaga?
   Pista: busca «Akerlof market for lemons insurance».
2. ¿Qué criterios de tarifa prohíben las leyes, como el sexo en la Unión Europea?
   Pista: busca «Test-Achats ruling gender insurance».
3. ¿Qué es la regularización con lazo y cómo ayuda a elegir niveles?
   Pista: busca «lasso GLM pricing fused lasso».
4. ¿Qué es un modelo inflado en ceros y en qué se distingue de la Tweedie?
   Pista: busca «zero inflated Poisson regression».
5. ¿Cómo se evita discriminar sin querer a través de variables que sustituyen a otras?
   Pista: busca «proxy discrimination insurance pricing».

## Para saber más

### Para saber más

- [Modelos lineales: GLM](https://aaramirez.github.io/mate-modelos-lineales/11-regresion-logistica-y-glm.html) · la teoría de los modelos lineales generalizados que usa este capítulo
- [statsmodels: GLM](https://www.statsmodels.org/stable/glm.html) · familias, enlaces y pesos del modelo de la práctica
- [scikit-learn: regresión Tweedie en seguros](https://scikit-learn.org/stable/auto_examples/linear_model/plot_tweedie_regression_insurance_claims.html) · frecuencia, severidad y Tweedie con la misma cartera francesa, en inglés
- [freMTPL2freq en OpenML](https://www.openml.org/d/41214) · la tabla de frecuencias de la práctica
- [freMTPL2sev en OpenML](https://www.openml.org/d/41215) · la tabla de montos
- [CASdatasets](https://dutangc.github.io/CASdatasets/) · las bases actuariales de referencia en R, con la documentación de freMTPL2
- [Distribución de Tweedie (Wikipedia)](https://en.wikipedia.org/wiki/Tweedie_distribution) · la familia completa y sus casos particulares, en inglés
