---
titulo: "Reservas estocásticas: triángulos, chain ladder, Mack y bootstrap"
curso: "Teoría del riesgo"
posicion: "Capítulo 10 de 20"
url: https://aaramirez.github.io/mate-teoria-del-riesgo/10-reservas-estocasticas.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Reservas estocásticas: triángulos, chain ladder, Mack y bootstrap

*Al cierre de 2026 Mutual Ejemplo ha pagado 434 208 dólares por siniestros de 2019 a 2026 y estima que aún debe 99 063, con un error de unos 12 800 según Mack. El capítulo construye el triángulo, muestra que el chain ladder es un estimador con un modelo detrás, mide cuánto puede equivocarse con Mack, con una Poisson sobredispersa y con un bootstrap, y llega al margen de riesgo. Los datos son ficticios.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-teoria-del-riesgo/10-reservas-estocasticas.html.

El material de Matemática está en proceso de curado: puede tener errores.

**Observación 10.1** (El caso de Mutual Ejemplo). **Mutual Ejemplo** es una mutual ficticia de la región con 500 vehículos asegurados de sus socios; Belisario Montilla es su actuario. Al cierre de 2026 tiene que decir cuánto se debe todavía por los siniestros ocurridos entre 2019 y 2026. Montos en dólares.

## El triángulo de desarrollo: años de ocurrencia, de desarrollo y calendario; reserva de pendientes e IBNR

Cuando cierras la cuenta de un restaurante sabes lo que se consumió. Una aseguradora no: el choque ocurrió, pero el taller, el médico y el juicio tardan meses o años en facturar. Lo que **ya se debe y todavía no se ha pagado** se llama **reserva de siniestros** (*claims reserve*), y es la mayor deuda de una aseguradora de daños. Hay que estimarla.

Parte de lo que falta corresponde a siniestros ya avisados pero no cerrados, los **pendientes** (RBNS, *reported but not settled*, avisados y no liquidados). Otra parte son siniestros que ya ocurrieron y nadie ha avisado: el **IBNR** (*incurred but not reported*, ocurridos y no informados). Los pendientes que van a costar más de lo previsto también se suelen meter en el IBNR en sentido amplio. El método de este capítulo, sobre pagos, los estima todos juntos.

*Diagrama: **La vida de un siniestro**: la deuda empieza cuando ocurre, no cuando se avisa* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/10-reservas-estocasticas.html#10-diagrama-1))

Para ver cómo madura la deuda, cada pago se anota en dos ejes. El **año de ocurrencia** (*accident year*) $i$ es cuando pasó el siniestro, y el **año de desarrollo** (*development year*) $j$ es cuántos años después se pagó. La suma $i+j$ es el **año calendario** (*calendar year*), el del pago. $X_{i,j}$ es lo pagado por el año de ocurrencia $i$ en el desarrollo $j$ (incremental) y $C_{i,j}=X_{i,0}+\dots+X_{i,j}$ el **acumulado**. Con $i,j=0,\dots,7$, se conocen las celdas con $i+j\le7$: un **triángulo de desarrollo** (*run-off triangle*).

*Diagrama: **El triángulo de la mutual**, en pagos incrementales y en miles: la diagonal roja es el año calendario 2026* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/10-reservas-estocasticas.html#10-diagrama-2))

> **Laboratorio interactivo: Del pago al triángulo: agrupa siniestros por año de ocurrencia y de desarrollo y mira armarse el triángulo y completarse con chain ladder**
>
> Agrupa pagos de a uno o todos a la vez y mira en qué celda cae cada uno. Al terminar, «Completar con chain ladder» llena el futuro. ¿Por qué los años recientes tienen tan poco triángulo conocido?
>
> Cada pago ficticio tiene un año de ocurrencia (fila), un año de pago y un monto. La columna es el año de desarrollo: pago − ocurrencia. En la gráfica, cada línea tiene el color de su año en la tabla. Al sumar todos se obtiene exactamente el triángulo del capítulo; la semilla solo cambia cómo se reparte cada celda en pagos.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/10-reservas-estocasticas.html#10-lab-1

## *Chain ladder* como algoritmo y como estimador: los factores de desarrollo ponderados

El **chain ladder** (*chain ladder*, «escalera») supone que cada año de desarrollo multiplica lo acumulado por un factor que no depende del año de ocurrencia. El factor se estima como cociente de sumas de las filas que ya tienen los dos datos:

$$
\hat f_j=\frac{\sum_{i=0}^{6-j}C_{i,j+1}}{\sum_{i=0}^{6-j}C_{i,j}},\qquad j=0,\dots,6,\tag{10.1}
$$

y se multiplica la diagonal por los factores que faltan: $\hat C_{i,7}=C_{i,7-i}\prod_{j=7-i}^{6}\hat f_j$. La reserva de ese año es $\hat R_i=\hat C_{i,7}-C_{i,7-i}$.

*Diagrama: **El algoritmo en cuatro pasos**, con el año 2026 como ejemplo* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/10-reservas-estocasticas.html#10-diagrama-3))

Con el triángulo de la mutual los factores son $1{,}6180$, $1{,}2186$, $1{,}1038$, $1{,}0639$, $1{,}0389$, $1{,}0122$ y $1{,}0012$, y el resultado:

| ocurrencia | pagado | costo último | reserva |
|---|---|---|---|
| 2019 | 49 661 | 49 661 | 0 |
| 2020 | 61 666 | 61 741 | 75 |
| 2021 | 61 626 | 62 454 | 828 |
| 2022 | 54 862 | 57 760 | 2 898 |
| 2023 | 67 356 | 75 445 | 8 089 |
| 2024 | 56 107 | 69 366 | 13 259 |
| 2025 | 48 663 | 73 315 | 24 652 |
| 2026 | 34 267 | 83 530 | 49 263 |
| **total** | 434 208 | 533 271 | **99 063** |

*Diagrama: **Los acumulados**: lo conocido en línea continua y lo proyectado en punteada* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/10-reservas-estocasticas.html#10-diagrama-4))

Pero un algoritmo no dice cuánto se equivoca. Para eso hace falta verlo como estimador.

**Proposición 10.2** (el factor ponderado como mínimos cuadrados). Con $F_{i,j}=C_{i,j+1}/C_{i,j}$, el factor $\hat f_j$ de [(10.1)](https://aaramirez.github.io/mate-teoria-del-riesgo/10-reservas-estocasticas.html#eq:tr10-factor) minimiza $\sum_i C_{i,j}(F_{i,j}-f)^2$, es decir, es el promedio de los factores individuales ponderado por $C_{i,j}$.

**Demostración · [Proposición 10.2](https://aaramirez.github.io/mate-teoria-del-riesgo/10-reservas-estocasticas.html#tr10-wls).** La derivada en $f$ de $\sum C_{i,j}(F_{i,j}-f)^2$ es $-2\sum C_{i,j}(F_{i,j}-f)$; anulándola, $f=\sum C_{i,j}F_{i,j}/\sum C_{i,j}=\sum C_{i,j+1}/\sum C_{i,j}$. La segunda derivada, $2\sum C_{i,j}>0$, confirma el mínimo. $\blacksquare$

∎

Ponderar por $C_{i,j}$ da más voz a las filas grandes, que tienen menos azar relativo. Esa elección es justo la de un modelo con varianza proporcional a $C_{i,j}$.

## El modelo de Mack: supuestos, factores insesgados (demostración) y error cuadrático medio de predicción

Thomas Mack publicó en 1993 los supuestos mínimos que hacen del chain ladder un estimador bien definido, sin suponer ninguna distribución.

**Definición 10.3** (modelo de Mack). Sea $\mathcal B_j$ toda la información de los desarrollos $0,\dots,j$. Se supone: (M1) $E[C_{i,j+1}\mid C_{i,0},\dots,C_{i,j}]=f_jC_{i,j}$; (M2) las filas (años de ocurrencia) son independientes; (M3) $\operatorname{Var}(C_{i,j+1}\mid C_{i,0},\dots,C_{i,j})=\sigma_j^2C_{i,j}$.

**Teorema 10.4** (factores insesgados y no correlacionados). Bajo (M1) y (M2), $E[\hat f_j\mid\mathcal B_j]=f_j$, de modo que $\hat f_j$ es insesgado, y para $j<k$ los factores $\hat f_j$ y $\hat f_k$ no están correlacionados: $E[\hat f_j\hat f_k]=f_jf_k$. Con (M3), $\operatorname{Var}(\hat f_j\mid\mathcal B_j)=\sigma_j^2/S_j$, con $S_j=\sum_{i\le 6-j}C_{i,j}$.

**Demostración · [Teorema 10.4](https://aaramirez.github.io/mate-teoria-del-riesgo/10-reservas-estocasticas.html#tr10-insesgado).** Por (M2) y (M1), $E[C_{i,j+1}\mid\mathcal B_j]=f_jC_{i,j}$, porque las otras filas no informan sobre la fila $i$. Como $S_j$ es conocido dado $\mathcal B_j$, $E[\hat f_j\mid\mathcal B_j]=\sum E[C_{i,j+1}\mid\mathcal B_j]/S_j=f_j\sum C_{i,j}/S_j=f_j$, y por la [esperanza total](https://aaramirez.github.io/mate-probabilidades-avanzadas/04-esperanza-condicional.html) $E[\hat f_j]=f_j$. Para $j<k$, $\hat f_j$ depende solo de datos hasta el desarrollo $j+1\le k$, así que es conocido dado $\mathcal B_k$: $E[\hat f_j\hat f_k]=E\bigl[\hat f_j\,E[\hat f_k\mid\mathcal B_k]\bigr]=f_kE[\hat f_j]=f_jf_k$. La varianza sale de (M3) y la independencia entre filas: $\operatorname{Var}(\hat f_j\mid\mathcal B_j)=\sum\sigma_j^2C_{i,j}/S_j^2=\sigma_j^2/S_j$. $\blacksquare$

∎

Atención: no correlacionados no es independientes; los cuadrados sí se correlacionan. Para el costo último hace falta más que la falta de correlación de cada par: condicionando sucesivamente en $\mathcal B_6,\mathcal B_5,\dots,\mathcal B_{7-i}$ (como en el ejercicio 6), cada $\hat f_k$ sale reemplazado por $f_k$ y queda $E[\hat C_{i,7}\mid C_{i,7-i}]=C_{i,7-i}\prod_{k=7-i}^{6}f_k=E[C_{i,7}\mid D]$. En promedio, el estimador acierta lo que se espera dado lo que ya se ha pagado.

Los parámetros $\sigma_j^2$ se estiman con los residuos de cada columna, $\hat\sigma_j^2=\frac1{6-j}\sum_{i\le6-j}C_{i,j}(F_{i,j}-\hat f_j)^2$ para $j\le5$. La última columna tiene un solo dato y se extrapola con $\hat\sigma_6^2=\min\bigl(\hat\sigma_5^4/\hat\sigma_4^2,\min(\hat\sigma_4^2,\hat\sigma_5^2)\bigr)$. Aquí son $493{,}0$; $67{,}9$; $9{,}6$; $14{,}1$; $10{,}8$; $10{,}8$ y $10{,}7$.

Lo que interesa es el **error cuadrático medio de predicción** (*mean squared error of prediction*), $\operatorname{msep}(\hat R_i)=E\bigl[(\hat R_i-R_i)^2\mid D\bigr]$, con $D$ el triángulo observado. Mack obtuvo la fórmula

$$
\widehat{\operatorname{msep}}(\hat R_i)=\hat C_{i,7}^2\sum_{j=7-i}^{6}\frac{\hat\sigma_j^2}{\hat f_j^2}\Bigl(\frac{1}{\hat C_{i,j}}+\frac{1}{S_j}\Bigr),\tag{10.2}
$$

y para el total se suman los $\operatorname{msep}$ más un término de covarianza, porque todos los años comparten los mismos factores:

$$
\widehat{\operatorname{msep}}(\hat R)=\sum_{i\ge1}\Bigl[\widehat{\operatorname{msep}}(\hat R_i)+\hat C_{i,7}\Bigl(\sum_{k>i}\hat C_{k,7}\Bigr)\sum_{j=7-i}^{6}\frac{2\hat\sigma_j^2/\hat f_j^2}{S_j}\Bigr].\tag{10.3}
$$

En la mutual el error estándar (la raíz) es $12\,777$, un $12{,}9\,\%$ de la reserva. Por año: 1 219, 1 598, 1 758, 2 436, 2 470, 3 552 y 7 771. Para 2020 el error relativo es enorme ($1\,219$ sobre una reserva de $75$), pero en dinero es poco.

> **Laboratorio interactivo: Mack: cambia un solo factor atípico y mira crecer el error estándar de cada año y del total**
>
> Elige un año y un desarrollo y multiplica ese pago. Con ×2 en 2020 de 0 a 1, la reserva apenas cambia y el error total casi se duplica. ¿Qué parte del error sube más?
>
> Se cambia un solo pago incremental (el que está en el año y desarrollo elegidos), que es lo que pone un factor atípico: el cociente C(i, j)/C(i, j−1). Todo lo demás queda igual.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/10-reservas-estocasticas.html#10-lab-2

## Error de proceso y error de estimación

El error tiene dos fuentes distintas. Una es que el futuro es azaroso aunque se conocieran los factores verdaderos. La otra es que los factores se estimaron con pocos datos.

**Proposición 10.5** (descomposición del error)

$$
\operatorname{msep}(\hat R_i)=\underbrace{\operatorname{Var}(C_{i,7}\mid D)}_{\text{proceso}}+\underbrace{\bigl(E[C_{i,7}\mid D]-\hat C_{i,7}\bigr)^2}_{\text{estimación}}.
$$

**Demostración · [Proposición 10.5](https://aaramirez.github.io/mate-teoria-del-riesgo/10-reservas-estocasticas.html#tr10-descomposicion).** Como $\hat R_i-R_i=\hat C_{i,7}-C_{i,7}$ y $\hat C_{i,7}$ es función de $D$, $E[(C_{i,7}-\hat C_{i,7})^2\mid D]=\operatorname{Var}(C_{i,7}\mid D)+\bigl(E[C_{i,7}\mid D]-\hat C_{i,7}\bigr)^2$, por la identidad $E[(Y-c)^2]=\operatorname{Var}Y+(EY-c)^2$ condicional a $D$. $\blacksquare$

∎

**Proposición 10.6** (varianza de proceso). Bajo Mack,

$$
\operatorname{Var}(C_{i,7}\mid D)=C_{i,7-i}\sum_{k=7-i}^{6}\Bigl(\prod_{m=7-i}^{k-1}f_m\Bigr)\sigma_k^2\prod_{m=k+1}^{6}f_m^2.
$$

**Demostración · [Proposición 10.6](https://aaramirez.github.io/mate-teoria-del-riesgo/10-reservas-estocasticas.html#tr10-proceso).** Por la varianza total, $\operatorname{Var}(C_{i,k+1}\mid D)=E\bigl[\sigma_k^2C_{i,k}\mid D\bigr]+\operatorname{Var}(f_kC_{i,k}\mid D)=\sigma_k^2E[C_{i,k}\mid D]+f_k^2\operatorname{Var}(C_{i,k}\mid D)$, con $E[C_{i,k}\mid D]=C_{i,7-i}\prod_{m=7-i}^{k-1}f_m$ y varianza nula en la diagonal. Desarrollando la recursión desde $k=7-i$ hasta $6$, cada término $\sigma_k^2E[C_{i,k}]$ se multiplica por los $f_m^2$ de los pasos posteriores. $\blacksquare$

∎

Sustituyendo estimadores, esa suma es $\hat C_{i,7}^2\sum_j\hat\sigma_j^2/(\hat f_j^2\hat C_{i,j})$: el primer sumando de [(10.2)](https://aaramirez.github.io/mate-teoria-del-riesgo/10-reservas-estocasticas.html#eq:tr10-mack). El error de estimación no se puede calcular, porque $f_j$ es desconocido. Mack lo aproxima al primer orden: $\prod\hat f-\prod f\approx\sum_k(\hat f_k-f_k)\prod_{m\ne k}f_m$, y como los factores no están correlacionados y $\operatorname{Var}\hat f_k=\sigma_k^2/S_k$, queda $\hat C_{i,7}^2\sum_j\hat\sigma_j^2/(\hat f_j^2S_j)$, el segundo. Es una aproximación, no una identidad.

En el total de la mutual el error de proceso vale $8\,310$ y el de estimación $9\,706$: **más de la mitad del error cuadrático ($9\,706^2/12\,777^2=57{,}7\,\%$) viene de tener pocos datos**, no del azar de los siniestros.

*Diagrama: **Proceso y estimación por año**: en 2026 el proceso pesa el doble que la estimación* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/10-reservas-estocasticas.html#10-diagrama-5))

## El modelo de Poisson sobredisperso: un GLM que reproduce las reservas del *chain ladder* (demostración)

Otro camino: modelar los pagos incrementales con un **modelo lineal generalizado** (GLM, *generalized linear model*; ver [Modelos lineales](https://aaramirez.github.io/mate-modelos-lineales/11-regresion-logistica-y-glm.html)). La **Poisson sobredispersa** (ODP, *over-dispersed Poisson*) supone

$$
E[X_{i,j}]=m_{i,j}=x_i\,y_j,\quad \operatorname{Var}(X_{i,j})=\varphi\,m_{i,j},\quad \sum_{j=0}^7y_j=1,
$$

con $\ln m_{i,j}$ lineal en un efecto del año de ocurrencia y uno del desarrollo. Las estimaciones por cuasi-verosimilitud resuelven las mismas ecuaciones que la Poisson; la dispersión $\varphi$ solo cambia los errores estándar.

**Teorema 10.7** (la ODP reproduce el chain ladder). Si el triángulo tiene sumas positivas por fila y columna, las estimaciones de máxima cuasi-verosimilitud de la ODP dan $\hat x_i\hat y_j$ cuyas sumas futuras son las reservas del chain ladder.

**Demostración · [Teorema 10.7](https://aaramirez.github.io/mate-teoria-del-riesgo/10-reservas-estocasticas.html#tr10-odp).** La idea: las ecuaciones de puntaje dicen que, en cada fila y cada columna, lo ajustado suma lo observado. Para el enlace logarítmico con efectos de fila y de columna son $\sum_j(X_{i,j}-m_{i,j})=0$ en cada fila y $\sum_i(X_{i,j}-m_{i,j})=0$ en cada columna, sumando sobre celdas observadas. Con $\beta_k=y_0+\dots+y_k$, la ecuación de la fila $i$ es $C_{i,7-i}=x_i\beta_{7-i}$, y la de la columna $k$, $\sum_{i\le7-k}X_{i,k}=y_kA_k$, con $A_k=\sum_{i\le7-k}x_i$.

Se demuestra por inducción descendente en $k$ que $\sum_{i\le7-k}C_{i,k}=\beta_kA_k$. Para $k=7$ es la fila $0$: $C_{0,7}=x_0\beta_7$. Supóngase cierto para $k+1$, es decir, $\sum_{i\le6-k}C_{i,k+1}=\beta_{k+1}A_{k+1}$. Restando la ecuación de la columna $k+1$, $\sum_{i\le6-k}X_{i,k+1}=y_{k+1}A_{k+1}$, queda

$$
\sum_{i\le6-k}C_{i,k}=\beta_kA_{k+1}.\tag{10.4}
$$

Sumando la fila $i=7-k$, $C_{7-k,k}=x_{7-k}\beta_k$, sale $\sum_{i\le7-k}C_{i,k}=\beta_kA_k$. Esto cierra la inducción. De [(10.4)](https://aaramirez.github.io/mate-teoria-del-riesgo/10-reservas-estocasticas.html#eq:tr10-inter) (con $A_{k+1}=\sum_{i\le6-k}x_i$) y de la afirmación en $k+1$,

$$
\hat f_k=\frac{\sum_{i\le6-k}C_{i,k+1}}{\sum_{i\le6-k}C_{i,k}}=\frac{\beta_{k+1}A_{k+1}}{\beta_kA_{k+1}}=\frac{\beta_{k+1}}{\beta_k}.
$$

El costo último ajustado de la fila $i$ es $x_i\beta_7=C_{i,7-i}\,\beta_7/\beta_{7-i}=C_{i,7-i}\prod_{k=7-i}^6\hat f_k$, el del chain ladder. $\blacksquare$

∎

Ajustado con los datos, la reserva del GLM es $99\,063{,}14$, la misma, y $\hat\varphi=299{,}93$: la varianza es unas 300 veces la de una Poisson, porque cada celda suma muchos pagos de distinto tamaño.

Una nota de honestidad. Los datos se simularon con costos últimos verdaderos y un patrón de pago fijos, con dispersión 300. La reserva **verdadera esperada** es de unos $99\,520$, muy cerca de la estimada. Con otros datos, podría estar a una o dos desviaciones.

> **Laboratorio interactivo: Chain ladder y Poisson sobredisperso: ajusta el GLM y mira coincidir las reservas celda por celda**
>
> Comprueba con los datos lo que afirma el teorema. Mueve las iteraciones y mira cómo los puntos se pegan a la diagonal. ¿En qué iteración ya no cambia?
>
> Modelo: E[X(i, j)] = exp(c + α_i + β_j), Var = φ·E, sobre las 36 celdas observadas (15 parámetros). Cada iteración resuelve un sistema de mínimos cuadrados con pesos iguales a las medias actuales.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/10-reservas-estocasticas.html#10-lab-3

## *Bootstrap* de residuos de Pearson: la distribución completa de la reserva

Mack da media y varianza. Para un percentil alto hace falta la **distribución completa**, y el **bootstrap** (*bootstrap*, remuestreo; ver [Inferencia](https://aaramirez.github.io/mate-inferencia/12-remuestreo.html)) la aproxima repitiendo el ajuste en datos fabricados. No se remuestrean los pagos, que no son intercambiables, sino los **residuos de Pearson** (*Pearson residuals*) $r_{i,j}=(X_{i,j}-\hat m_{i,j})/\sqrt{\hat m_{i,j}}$, que sí tienen (bajo el modelo) varianza constante $\varphi$.

*Diagrama: **Los residuos según el año calendario**: si hubiera una inflación que cambia, se vería aquí una tendencia* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/10-reservas-estocasticas.html#10-diagrama-6))

Se ajustan $36$ valores con $15$ parámetros, así que los residuos se multiplican por $\sqrt{36/21}$. Las dos celdas de las esquinas (ocurrencia 2019 en desarrollo 7 y 2026 en desarrollo 0) tienen residuo cero por construcción y se quitan: quedan $34$.

*Diagrama: **El bootstrap paso a paso**, en la versión de England y Verrall* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/10-reservas-estocasticas.html#10-diagrama-7))

El último paso importa: después de reestimar los factores, cada pago futuro se sortea de una gamma de media $\mu^{\star}_{i,j}$ y varianza $\hat\varphi\,\mu^{\star}_{i,j}$. Los pasos 2 a 5 representan el error de estimación y el 6, el de proceso.

Con $2\,000$ réplicas y semilla 2026 la reserva simulada tiene media $99\,667$, desviación $10\,203$, mediana $99\,786$ y cuantiles 75, 95 y 99,5 % de $106\,224$, $117\,094$ y $128\,324$. Sin el paso 6 la desviación baja a $8\,288$. Con $20\,000$ réplicas el 99,5 % sale $126\,858$: la cola necesita muchas réplicas. En R, `BootChainLadder` con $10\,000$ da desviación $9\,850$ y 99,5 % de $126\,353$.

*Diagrama: **La reserva como distribución**, no como número* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/10-reservas-estocasticas.html#10-diagrama-8))

> **Laboratorio interactivo: *Bootstrap*: remuestrea residuos con semilla y mira formarse la distribución de la reserva y su percentil 99,5 %**
>
> Cambia la semilla y las réplicas y mira cuánto se mueve el cuantil 99,5 %. Quita el error de proceso. ¿Cuánto se estrecha la distribución?
>
> Cada réplica sortea 36 residuos, arma un triángulo ficticio, vuelve a calcular el chain ladder y simula los pagos futuros. Con 2 000 réplicas tarda menos de un segundo.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/10-reservas-estocasticas.html#10-lab-4

La desviación del bootstrap ($10\,203$) es menor que la de Mack ($12\,777$): son modelos distintos, con varianzas distintas. No hay una «correcta»; se comparan y se entiende de dónde sale la diferencia.

## Bornhuetter-Ferguson como credibilidad entre la experiencia y una siniestralidad a priori

El año 2026 tiene un solo dato, $34\,267$, y el chain ladder lo multiplica por $2{,}44$. Un mal primer año infla todo. **Bornhuetter-Ferguson** (BF), de 1972, usa además una estimación **a priori**: la siniestralidad esperada por tarifa. Sea $F_i=\prod_{k\ge 7-i}\hat f_k$ el factor acumulado y $Z_i=1/F_i$ la fracción ya pagada. BF estima lo que falta como la fracción pendiente del costo a priori $U$:

$$
\hat R^{BF}_i=(1-Z_i)\,U_i.
$$

**Proposición 10.8** (BF es una credibilidad). El costo último de Bornhuetter-Ferguson, $\hat C^{BF}_i=C_{i,7-i}+(1-Z_i)U_i$, es la combinación $Z_i\hat C^{CL}_i+(1-Z_i)U_i$ con $\hat C^{CL}_i=F_iC_{i,7-i}$.

**Demostración · [Proposición 10.8](https://aaramirez.github.io/mate-teoria-del-riesgo/10-reservas-estocasticas.html#tr10-bf).** $Z_i\hat C^{CL}_i=F_iC_{i,7-i}/F_i=C_{i,7-i}$. Sumando $(1-Z_i)U_i$ sale $\hat C^{BF}_i$. $\blacksquare$

∎

Es la misma forma que la prima de credibilidad del [cap. 9](https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html): el peso de la experiencia es la fracción de la historia que ya se conoce. Belisario toma $U=75\,000$ por año (la pérdida esperada de la cartera base, una siniestralidad del $83{,}3\,\%$ sobre una prima de $90\,000$; es un supuesto del ejemplo, igual para todos los años). En 2026 $Z=0{,}410$: BF da $44\,232$ frente a $49\,263$ del chain ladder. El total de BF es $96\,676$.

*Diagrama: **Cuánto pesa cada fuente por año** y qué reserva sale* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/10-reservas-estocasticas.html#10-diagrama-9))

> **Laboratorio interactivo: Bornhuetter-Ferguson: mueve la siniestralidad a priori y mira el peso que recibe en cada año de ocurrencia**
>
> En los años viejos Z es casi 1 y el a priori no importa. ¿Cuánto cambia la reserva total si subes la siniestralidad a priori 10 puntos?
>
> Se supone una prima devengada de 90 000 en cada año (la de la cartera base). Z = 1/F, con F el factor acumulado hasta el final. La reserva de Bornhuetter-Ferguson es (1 − Z)·U, con U el costo último a priori.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/10-reservas-estocasticas.html#10-lab-5

## Percentiles, margen de riesgo y el horizonte de un año

La reserva contable en Solvencia II es la **mejor estimación** (*best estimate*), el valor esperado descontado, más un **margen de riesgo** (*risk margin*) que paga a quien se haga cargo de la deuda por el capital que tiene que inmovilizar. El percentil, en cambio, dice cuánto dinero haría falta para no quedarse corto con cierta confianza: con el bootstrap, el 99,5 % es $128\,324$, es decir, $29\,260$ sobre el chain ladder.

Solvencia II mide el riesgo a **un año**: cuánto puede cambiar la estimación de la deuda dentro de doce meses, no hasta el final. Al cierre de 2027 se habrá pagado $X$ y se volverá a estimar la reserva, $R'$. El **resultado de desarrollo de siniestros** (CDR, *claims development result*) es $\text{CDR}=R-X-R'$; si es negativo, se perdió dinero.

*Diagrama: **El horizonte de un año y el margen de riesgo**: se reestima cada año y el capital se libera al pagar* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/10-reservas-estocasticas.html#10-diagrama-10))

Simulando en cada réplica solo el año siguiente y volviendo a aplicar el chain ladder, la pérdida de un año tiene desviación $7\,037$ y cuantil 99,5 % $20\,528$. Merz y Wüthrich dieron en 2008 una fórmula cerrada para su error dentro del modelo de Mack; con `CDR` de R sale $10\,392$, frente a $12\,777$ del error hasta el final. Los dos no coinciden: la simulación usa la varianza ODP y la fórmula, la de Mack.

Para el margen de riesgo de la mutual, con una simplificación: el capital de cada año futuro es proporcional a la reserva que queda, sin descontar. Los pagos esperados son $44\,899$ en 2027, $25\,787$ en 2028 y siguientes, hasta $101$ en 2033; las reservas al inicio de cada año suman $2{,}037$ veces la actual. Con una tasa de coste de capital del $4{,}75\,\%$, la que Solvencia II aplica desde el 30 de enero de 2027, según el supervisor europeo, **EIOPA** (*European Insurance and Occupational Pensions Authority*, autoridad europea de seguros y pensiones de jubilación), el margen es $0{,}0475\cdot20\,528\cdot2{,}037=1\,986$; con el $6\,\%$ que regía antes habría sido $2\,509$. La fórmula oficial descuenta cada año y añade un factor que reduce los años lejanos; aquí se omiten.

> **En la práctica.** Las reservas se calculan hoy con software especializado, como ResQ o Arius, o con `ChainLadder` en R y *chainladder* en Python. Los reguladores piden documentar el método, y la mejor práctica es cruzar varios (chain ladder, BF, bootstrap) y explicar las diferencias, no elegir el número más cómodo.

### Práctica (en la terminal): Analiza el triángulo `RAA` con `MackChainLadder` y `BootChainLadder` en R, o con *chainladder* en Python

El triángulo `RAA` es un ejemplo clásico de reaseguro que traen ambas bibliotecas. Vas a comparar el error de Mack con el del bootstrap. Sin instalar R, el guion de R corre en [webR](https://webr.r-wasm.org/latest/) (antes, `webr::install("ChainLadder")`).

1. Trabaja en la carpeta `riesgo` del [cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html), activa el entorno e instala.

```
# Windows (PowerShell)
cd $HOME\riesgo
.venv\Scripts\activate
pip install chainladder matplotlib

# macOS y Linux
cd ~/riesgo
source .venv/bin/activate
pip install chainladder matplotlib
```

2. Guarda este programa como `reservas.py`.

```
"""Cap. 10: Mack y bootstrap con la biblioteca chainladder sobre el triángulo RAA."""
import chainladder as cl
import matplotlib.pyplot as plt
import numpy as np

raa = cl.load_sample("raa")
mack = cl.MackChainladder().fit(cl.Development(sigma_interpolation="mack").fit_transform(raa))
tabla = mack.summary_.to_frame()[["IBNR", "Mack Std Err"]]
print(tabla.round(0))
print(f"\nReserva total {mack.ibnr_.sum():,.0f}; error de Mack {mack.total_mack_std_err_.values.item():,.0f}")

muestras = cl.BootstrapODPSample(n_sims=10000, random_state=2026).fit_transform(raa)
boot = cl.Chainladder().fit(cl.Development().fit_transform(muestras))
totales = boot.ibnr_.sum("origin").values.ravel()
print(f"\nBootstrap: media {totales.mean():,.0f}, desviación {totales.std(ddof=1):,.0f}")
for p in (0.75, 0.95, 0.995):
    print(f"  cuantil {p}: {np.quantile(totales, p):,.0f}")

cv = (tabla["Mack Std Err"] / tabla["IBNR"]).dropna()
print("\nCoeficiente de variación por año")
print(cv.round(2).to_string())
fig, (a, b) = plt.subplots(1, 2, figsize=(10, 4))
a.bar([str(i.year) for i in cv.index], cv.values)
a.set_title("Coeficiente de variación de Mack")
a.tick_params(axis="x", rotation=90)
b.hist(totales, bins=60)
b.axvline(np.quantile(totales, 0.995), color="C3")
b.set_title("Reserva total, bootstrap")
plt.tight_layout()
plt.savefig("raa.png", dpi=120)
plt.show()
```

3. Córrelo.

```
# Windows
python reservas.py

# macOS y Linux
python3 reservas.py
```

4. Si usas R, guarda este como `reservas.R` y córrelo con `Rscript reservas.R` (antes, `install.packages("ChainLadder")`).

```
library(ChainLadder)

mack <- MackChainLadder(RAA, est.sigma = "Mack")
print(mack)

set.seed(2026)
boot <- BootChainLadder(RAA, R = 10000, process.distr = "od.pois")
print(boot)
print(quantile(boot, c(0.75, 0.95, 0.995)))
```

**Qué observar:** Mack da una reserva de $52\,135$ y un error de $26\,909$ (en los dos lenguajes). El bootstrap da un error **menor**, cerca de $19\,000$ (R: $19\,250$; Python: $18\,626$; cambia con la semilla y la versión), y un 99,5 % de unos $113\,000$: no son parecidos, y la brecha es mayor que con los datos de la mutual. El año más reciente, 1990, tiene el mayor coeficiente de variación ($1{,}50$): solo se conoce una celda ($2\,063$), que se multiplica por un factor acumulado de unas nueve veces. Python puede mostrar avisos numéricos de la biblioteca que no cambian el resultado.

## Ejercicios

**Ejercicio 10.1** ★☆☆. Con los factores del capítulo, calcula a mano el costo último y la reserva de 2025, que lleva pagado $48\,663$.

**Pista.** Multiplica por todos los factores desde el desarrollo 1: $\hat f_1$ a $\hat f_6$.

**Solución.** $48\,663\cdot1{,}2186\cdot1{,}1038\cdot1{,}0639\cdot1{,}0389\cdot1{,}0122\cdot1{,}0012\approx73\,315$; reserva $24\,652$.

**Ejercicio 10.2** ★☆☆. ¿Cuál es el factor acumulado de 2026 y qué fracción del costo último se ha pagado?

**Pista.** Es el producto de los siete factores.

**Solución.** $83\,530/34\,267=2{,}4376$, así que $Z=1/2{,}4376=0{,}410$: se ha pagado el $41\,\%$.

**Ejercicio 10.3** ★★☆. Demuestra que, si $C_{i,j+1}=f_jC_{i,j}$ exactamente para todas las celdas, entonces $\hat f_j=f_j$ y $\hat\sigma_j^2=0$.

**Pista.** Sustituye en [(10.1)](https://aaramirez.github.io/mate-teoria-del-riesgo/10-reservas-estocasticas.html#eq:tr10-factor) y en la fórmula de $\hat\sigma_j^2$.

**Solución.** $\hat f_j=\sum f_jC_{i,j}/\sum C_{i,j}=f_j$ y $F_{i,j}=f_j$ en cada fila, de modo que cada sumando de $\hat\sigma_j^2$ es cero. Sin ruido, el error de Mack es cero.

**Ejercicio 10.4** ★★☆. Calcula Bornhuetter-Ferguson para 2025 con $U=75\,000$ y compáralo con el chain ladder. $F_{2025}=1{,}5066$.

**Pista.** $Z=1/F$ y la reserva es $(1-Z)U$.

**Solución.** $Z=0{,}6637$, reserva BF $=0{,}3363\cdot75\,000=25\,219$; chain ladder, $24\,652$. El a priori queda arriba del chain ladder porque el año 2025 va mejor de lo esperado.

**Ejercicio 10.5** ★★☆. El método de **Cape Cod** estima la siniestralidad a priori con los datos: $\hat s=\sum_iC_{i,7-i}/\sum_i Z_iP$. Con prima $P=90\,000$ y los $Z$ del capítulo ($1$; $0{,}999$; $0{,}987$; $0{,}950$; $0{,}893$; $0{,}809$; $0{,}664$; $0{,}410$), calcula $\hat s$.

**Pista.** La suma pagada es $434\,208$; suma los $Z$.

**Solución.** $\sum Z=6{,}712$, así que $\hat s=434\,208/(6{,}712\cdot90\,000)=0{,}719$. Con esa siniestralidad, $U=64\,700$: menor que los $75\,000$ supuestos, y la reserva BF bajaría.

**Ejercicio 10.6** ★★★. Demuestra que, bajo (M1) y (M2), $E[\hat C_{i,7}]=E[C_{i,7}]$.

**Pista.** Condiciona sucesivamente en $\mathcal B_6,\mathcal B_5,\dots$ y usa que $C_{i,7-i}$ se conoce en $\mathcal B_{7-i}$.

**Solución.** $\hat C_{i,7}=C_{i,7-i}\prod_{k=7-i}^6\hat f_k$. Condicionando en $\mathcal B_6$, sale $f_6$ y queda el mismo producto hasta $k=5$; iterando, $E[\hat C_{i,7}]=E[C_{i,7-i}]\prod f_k$. Por (M1) aplicado sucesivamente, $E[C_{i,7}]=E[C_{i,7-i}]\prod f_k$.

**Ejercicio 10.7** ★★★. Explica por qué, en la demostración del teorema [Teorema 10.7](https://aaramirez.github.io/mate-teoria-del-riesgo/10-reservas-estocasticas.html#tr10-odp), se necesita que el modelo tenga efectos de fila **y** de columna libres, y da un ejemplo de restricción que la rompa.

**Pista.** Las ecuaciones de puntaje de fila y columna desaparecen si no hay el parámetro correspondiente.

**Solución.** La prueba usa las ecuaciones de cada fila y de cada columna. Si, por ejemplo, el desarrollo sigue una curva paramétrica ($y_j\propto e^{-bj}$), ya no hay una ecuación por columna y el ajuste no reproduce el chain ladder.

**Ejercicio 10.8** ★★★. El margen de riesgo del texto usa $4{,}75\,\%$. Si el capital de los años futuros se liberara antes que la reserva y la suma de proporciones fuera $1{,}5$ en vez de $2{,}037$, ¿cuál sería el margen? ¿Por qué es sensible a este supuesto?

**Pista.** Cambia el factor en el producto.

**Solución.** $0{,}0475\cdot20\,528\cdot1{,}5=1\,463$. El margen suma el capital de **todos** los años futuros, así que cómo se libera ese capital pesa tanto como el capital de hoy.

## Con la IA

### Prompt para la IA: Revisa mi triángulo

```
Te paso un triángulo de pagos acumulados. Calcula los factores de desarrollo, el costo último y la reserva por año, los sigma² de Mack y el error estándar de cada año y total. Señala cualquier factor individual que se aparte mucho del ponderado y cuánto cambian la reserva y el error al quitarlo. Di qué supuestos de Mack habría que comprobar con gráficos.
```

### Prompt para la IA: Explica la diferencia entre horizonte de un año y hasta el final

```
Con un ejemplo de tres años de ocurrencia inventado, muéstrame qué es el resultado de desarrollo de siniestros, por qué su error es menor que el error hasta el final y qué usa cada uno para el capital.
```

## La idea clave

*Chain ladder* es un estimador con un modelo detrás, y por eso su reserva viene con un error que se puede calcular. Los factores ponderados son insesgados bajo Mack y una Poisson sobredispersa reproduce sus reservas; el error cuadrático se parte en proceso y estimación; el bootstrap da la distribución completa, BF mezcla la experiencia con un a priori y el horizonte de un año mide lo que puede cambiar la estimación antes del próximo cierre.

*Una reserva sin su error es medio número.*

## Pruébate

### Pruébate

- **¿Qué es el IBNR?**
  Respuesta: Lo que cuestan los siniestros ya ocurridos que aún no se han informado (y, en sentido amplio, lo que falta por informar de los conocidos).
- **¿Qué supuestos hace Mack?**
  Respuesta: Media del desarrollo siguiente proporcional a lo acumulado, filas independientes y varianza proporcional a lo acumulado.
- **¿Qué parte del error de la reserva desaparece con datos infinitos?**
  Respuesta: El de estimación; el de proceso queda.
- **¿Por qué coinciden la ODP y el chain ladder?**
  Respuesta: Porque sus ecuaciones de puntaje igualan sumas ajustadas y observadas por fila y por columna.
- **¿Por qué se remuestrean residuos y no pagos?**
  Respuesta: Porque los pagos no son intercambiables: tienen medias distintas; los residuos, aproximadamente, sí.
- **¿Qué peso da BF a la experiencia de un año reciente?**
  Respuesta: Poco: $Z=1/F$, la fracción ya pagada.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es el método de Munich chain ladder y por qué combina pagos e incurridos?
   Pista: busca «Munich chain ladder Quarg Mack».
2. ¿Cómo se corrige el chain ladder cuando hay inflación de siniestros distinta en cada año calendario?
   Pista: busca «calendar year effect reserving separation method Taylor».
3. ¿Qué es un factor de cola (*tail factor*) y cómo se extrapola más allá del último desarrollo observado?
   Pista: busca «tail factor curve fitting reserving Sherman».
4. ¿Qué pide Solvencia II para el descuento de las provisiones técnicas con la curva sin riesgo?
   Pista: busca «EIOPA risk-free interest rate term structure».

## Para saber más

### Para saber más

- [Mack (1993), Distribution-free calculation of the standard error of chain ladder reserve estimates](https://www.casact.org/sites/default/files/database/astin_vol23no2_213.pdf) · el artículo original de las fórmulas, en inglés
- [England y Verrall (2002), Stochastic claims reserving in general insurance](https://www.actuaries.org.uk/system/files/documents/pdf/sm0201.pdf) · la ODP y el bootstrap, en inglés
- [Merz y Wüthrich (2008), Modelling the claims development result for solvency purposes](https://www.casact.org/sites/default/files/database/forum_08fforum_21merz_wuetrich.pdf) · el horizonte de un año, en inglés
- [Bornhuetter y Ferguson (1972), The actuary and IBNR](https://www.casact.org/sites/default/files/database/proceed_proceed72_72181.pdf) · el método original, en inglés
- [EIOPA: cambios de la revisión de Solvencia II](https://www.eiopa.europa.eu/browse/regulation-and-policy/solvency-ii/solvency-ii-review-overview-main-changes_en) · el margen de riesgo y la fecha de aplicación, en inglés
- [ChainLadder para R](https://mages.github.io/ChainLadder/) · el paquete, con guía y ejemplos, en inglés
- [chainladder para Python](https://chainladder-python.readthedocs.io/) · la documentación de la biblioteca, en inglés
