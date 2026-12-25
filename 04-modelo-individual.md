---
titulo: "Teoría individual del riesgo"
curso: "Teoría del riesgo"
posicion: "Capítulo 04 de 20"
url: https://aaramirez.github.io/mate-teoria-del-riesgo/04-modelo-individual.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Teoría individual del riesgo

*Treinta conductores asegurados, cada uno con su probabilidad de morir en el año y su suma: la pérdida del grupo tiene media 19 000 y desviación 22 930, no pasa nada el 42 % de los años, y la aproximación normal dice que 72 344 alcanza el 99 % de las veces cuando en realidad hacen falta 90 000. El capítulo modela la pérdida de cada póliza como un átomo en cero más una severidad, calcula el total exacto por convolución y por generatrices, y mide cuánto se equivoca el teorema central del límite en la cola. Los datos son ficticios.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-teoria-del-riesgo/04-modelo-individual.html.

El material de Matemática está en proceso de curado: puede tener errores.

El [cap. 3](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html) puso precio a una pérdida de la que se conocía la distribución. Este capítulo construye esa distribución desde abajo: **póliza por póliza**. Es el **modelo individual del riesgo** (*individual risk model*): el total del año es la suma de $n$ pérdidas independientes, una por contrato,

$$
S=X_1+X_2+\dots+X_n.\tag{4.1}
$$

El [cap. 7](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html) cambiará la pregunta: en vez de contar pólizas, contará siniestros.

**Observación 4.1** (el caso de Mutual Ejemplo). **Mutual Ejemplo** es una mutual pequeña (ficticia) de 500 vehículos; **Belisario Montilla** es su actuario. Además del seguro de auto, ofrece un **seguro de vida de grupo** a 30 conductores de sus socios: 15 con probabilidad de muerte en el año $q=0{,}02$ y suma asegurada 10 000; 10 con $q=0{,}03$ y 20 000; y 5 con $q=0{,}05$ y 40 000.

> **Imagínalo así.** Una caja de cerillas donde cada una prende con cierta probabilidad. Para saber cuánto calor saldrá no basta con contar cerillas: hay que saber cuáles prenden y cuánto calienta cada una. El promedio es fácil (se suma cerilla por cerilla), pero la forma de todo lo que puede pasar exige combinar las posibilidades, y con treinta son muchas.

## La variable de pérdida individual: mezcla de un átomo en cero y una severidad

La mayoría de las pólizas no tiene siniestro en el año: la pérdida es exactamente cero, con probabilidad positiva. Si lo tiene, el monto es una variable aleatoria. Esa mezcla se escribe

$$
X=I\cdot B,\tag{4.2}
$$

donde $I\sim$ Bernoulli($q$) vale 1 si hay siniestro, y $B>0$ es la **severidad** (*severity*), independiente de $I$.

**Definición 4.2** (variable mixta). Una variable es **mixta** (*mixed*) si su función de distribución tiene a la vez saltos (**átomos**, *atoms*, puntos con probabilidad positiva) y partes continuas.

**Proposición 4.3** (distribución de la pérdida de una póliza). La pérdida $X=IB$ tiene un átomo en 0 de masa $1-q$ y distribución

$$
F_X(x)=1-q+q\,F_B(x),\tag{4.3}
$$

para $x\ge0$, y $F_X(x)=0$ si $x<0$.

**Demostración · [Proposición 4.3](https://aaramirez.github.io/mate-teoria-del-riesgo/04-modelo-individual.html#tr04-mezcla).** Para $x\ge0$, condicionando en $I$: $P(X\le x)=P(I=0)\cdot 1+P(I=1)\,P(B\le x)=(1-q)+qF_B(x)$, porque $B$ es independiente de $I$. Para $x<0$, $X\ge0$ siempre. $\blacksquare$

∎

**Ejemplo 4.4** (una póliza de auto como mezcla). En una póliza de auto de la mutual, con $q=0{,}10$ (a lo sumo un siniestro al año, una simplificación) y $B$ gamma de forma 2 y escala 750: $F_X(0)=0{,}9$, y la distribución sube de 0,9 a 1 siguiendo la gamma. En el seguro de vida de grupo, $B$ es una constante (la suma asegurada) y $X$ toma solo dos valores.

*Diagrama: **La distribución de una póliza de auto.** El salto de 0,9 en cero es el átomo: nueve de cada diez años no se paga nada. Arriba del salto, la función sube de forma continua: es la parte $0{,}1\cdot F_B$.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/04-modelo-individual.html#04-diagrama-1))

*Diagrama: **Cómo se genera la pérdida.** Primero una moneda cargada decide si hay siniestro; solo si lo hay se sortea el monto. El producto $I\cdot B$ resume los dos pasos.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/04-modelo-individual.html#04-diagrama-2))

## Media, varianza, sesgo, generatriz de momentos y de probabilidades

**Teorema 4.5** (momentos de la mezcla). Con $X=IB$ como arriba y $E[B^3]<\infty$:

1. $E[X^k]=q\,E[B^k]$ para $k=1,2,3$.
2. $E[X]=q\,E[B]$.
3. $\operatorname{Var}X=q\operatorname{Var}B+q(1-q)\,E[B]^2$.
4. $\mu_3(X)=qE[B^3]-3q^2E[B]E[B^2]+2q^3E[B]^3$, y el **coeficiente de sesgo** (*skewness*) es $\gamma=\mu_3/(\operatorname{Var}X)^{3/2}$.

**Demostración · [Teorema 4.5](https://aaramirez.github.io/mate-teoria-del-riesgo/04-modelo-individual.html#tr04-momentos).** (1) $X^k=I^kB^k=IB^k$ porque $I$ vale 0 o 1; por independencia $E[IB^k]=qE[B^k]$. (2) es (1) con $k=1$. (3) $\operatorname{Var}X=qE[B^2]-q^2E[B]^2=q\bigl(E[B^2]-E[B]^2\bigr)+(q-q^2)E[B]^2$. (4) $\mu_3=E[X^3]-3E[X]E[X^2]+2E[X]^3$; se reemplazan los momentos de (1). $\blacksquare$

∎

La fórmula (3) separa dos fuentes de incertidumbre: cuánto varía el monto **si** ocurre ($q\operatorname{Var}B$) y el no saber **si** va a ocurrir ($q(1-q)E[B]^2$). Para la póliza de auto, $E[X]=150$, $\operatorname{Var}X=315\,000$ y la desviación es $561{,}25$: casi cuatro veces la media. El sesgo es $4{,}91$, una cola muy larga a la derecha.

> **Laboratorio interactivo: El átomo en cero: mueve la probabilidad de siniestro y la severidad y mira la media y la varianza de la pérdida de una póliza**
>
> Con los deslizadores de q, del monto medio y de la forma de la gamma, el laboratorio dibuja la función de distribución (con el salto en cero y una simulación de 10 000 pólizas) y separa la varianza en sus dos partes. ¿Para qué q la varianza que viene de no saber si habrá siniestro es máxima? ¿Cuándo domina la del monto? ¿Qué pasa con el sesgo al bajar q?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/04-modelo-individual.html#04-lab-1

### Generatrices

**Definición 4.6** (generatrices). La **generatriz de momentos** (*moment generating function*) de $X$ es $M_X(r)=E[e^{rX}]$, donde exista. Si $X$ toma valores enteros no negativos, su **generatriz de probabilidades** (*probability generating function*) es $P_X(z)=E[z^X]=\sum_kp_kz^k$.

**Proposición 4.7** (generatrices de la mezcla y de la suma). (a) $M_X(r)=1-q+qM_B(r)$ y, si $B$ es entera, $P_X(z)=1-q+qP_B(z)$. (b) Si $X$ e $Y$ son independientes, $M_{X+Y}=M_XM_Y$ y $P_{X+Y}=P_XP_Y$.

**Demostración · [Proposición 4.7](https://aaramirez.github.io/mate-teoria-del-riesgo/04-modelo-individual.html#tr04-genx).** (a) Condicionando en $I$: $E[e^{rIB}]=(1-q)e^0+qE[e^{rB}]$; con $z^X$, igual. (b) $E[e^{r(X+Y)}]=E[e^{rX}e^{rY}]=E[e^{rX}]E[e^{rY}]$ por independencia; con $z^{X+Y}$, igual. $\blacksquare$

∎

El **logaritmo** de $M_X$, la **generatriz de cumulantes** (*cumulant generating function*), convierte productos en sumas: sus tres primeras derivadas en 0 son la media, la varianza y el tercer momento central. Por eso **la media, la varianza y el tercer momento central de una suma de independientes son las sumas**:

$$
\begin{gathered}E[S]=\sum_iq_iE[B_i],\\ \operatorname{Var}S=\sum_i\operatorname{Var}X_i,\qquad\mu_3(S)=\sum_i\mu_3(X_i).\end{gathered}\tag{4.4}
$$

En el grupo de 30 conductores, por cada asegurado de una clase (15 de 10 000 con $q=0{,}02$, 10 de 20 000 con $q=0{,}03$ y 5 de 40 000 con $q=0{,}05$):

| Suma | $E[X]$ | $\operatorname{Var}X$ | $\mu_3(X)$ |
|---|---|---|---|
| 10 000 | 200 | $1{,}96\cdot10^6$ | $1{,}88\cdot10^{10}$ |
| 20 000 | 600 | $11{,}64\cdot10^6$ | $2{,}19\cdot10^{11}$ |
| 40 000 | 2 000 | $76\cdot10^6$ | $2{,}74\cdot10^{12}$ |

De ahí $E[S]=19\,000$, $\operatorname{Var}S=525{,}8\cdot10^6$, desviación $22\,930{,}33$ y sesgo $1{,}34$. Los 5 conductores de 40 000 son el 17 % del grupo y ponen el 72 % de la varianza: la cola la deciden unas pocas pólizas grandes.

*Diagrama: **Multiplicar generatrices.** Con dos pólizas, $(0{,}98+0{,}02z)(0{,}97+0{,}03z^2)$, en unidades de 10 000. Cada coeficiente del producto es la probabilidad de un total: la multiplicación de polinomios hace las combinaciones por nosotros.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/04-modelo-individual.html#04-diagrama-3))

## Suma de variables discretas, continuas y mixtas: convoluciones

Las generatrices dicen *qué* es la suma; la **convolución** (*convolution*) dice cómo calcular sus probabilidades.

**Proposición 4.8** (convolución). Si $X$ e $Y$ son independientes, la distribución de $S=X+Y$ es la **convolución** $F_X*F_Y$:

$$
F_S(s)=\int F_X(s-y)\,dF_Y(y).\tag{4.5}
$$

Para discretas en los enteros, $p_S(s)=\sum_yp_X(s-y)\,p_Y(y)$; para densidades, $f_S(s)=\int f_X(s-y)\,f_Y(y)\,dy$.

**Demostración · [Proposición 4.8](https://aaramirez.github.io/mate-teoria-del-riesgo/04-modelo-individual.html#tr04-conv).** Condicionando en $Y=y$, por independencia $P(X+y\le s\mid Y=y)=F_X(s-y)$; integrando contra la distribución de $Y$ sale [(4.5)](https://aaramirez.github.io/mate-teoria-del-riesgo/04-modelo-individual.html#eq:tr04-conv). El caso discreto es la misma cuenta con sumas, y el continuo, derivando. $\blacksquare$

∎

*Diagrama: **La convolución como tabla de sumas.** Cada celda combina un valor de $A$ con uno de $B$: el total se suma y las probabilidades se multiplican. Las celdas con el mismo total caen en diagonales y sus probabilidades se suman.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/04-modelo-individual.html#04-diagrama-4))

En las variables **mixtas** hay que llevar el átomo y la parte continua juntos. Para dos pólizas de auto:

**Ejemplo 4.9** (dos pólizas de auto). Con $p=0{,}9$ de no tener siniestro y $q=0{,}1$, la suma tiene tres casos: ningún siniestro, uno o dos. Entonces

$$
F_S(x)=0{,}81+0{,}18\,F_1(x)+0{,}01\,F_2(x),\tag{4.6}
$$

donde $F_1$ es la gamma(2; 750) y $F_2=F_1*F_1$ es la gamma de forma 4 y escala 750 (la suma de gammas de igual escala suma las formas). En $x=0$, $0{,}81$; en $x=1\,500$, $0{,}9183$; en $x=3\,000$, $0{,}9792$.

En general, con $n$ pólizas iguales, $F_S=\sum_k\binom nkq^k(1-q)^{n-k}F_B^{*k}$: se mezcla según cuántas tienen siniestro. Con pólizas distintas se convoluciona una por una, y el costo crece con el número de valores posibles.

> **Laboratorio interactivo: Convoluciona paso a paso las pérdidas de diez pólizas y mira la distribución agregada tomar forma**
>
> Con «Añadir la póliza siguiente» entra una póliza cada vez: a la izquierda sus dos barras, a la derecha el total, con la distribución anterior en tono suave. El deslizador multiplica las probabilidades q. Antes de añadir la primera de 40 000, apuesta dónde aparecerá la masa nueva. ¿Cuánto vale P(S = 0) con las diez? ¿Por qué E[S] es la suma de las q·b aunque la forma cambie?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/04-modelo-individual.html#04-lab-2

## La distribución del monto agregado del modelo individual

Aplicando la convolución $n$ veces, o multiplicando las $n$ generatrices, sale la distribución de $S$:

$$
P_S(z)=\prod_{i=1}^n\bigl(1-q_i+q_i\,z^{b_i}\bigr),\tag{4.7}
$$

donde $b_i$ es la suma asegurada en unidades de un **monto base** (aquí 10 000). Expandido el producto, el coeficiente de $z^s$ es $P(S=s\cdot10\,000)$. En el grupo hay 30 factores y, en principio, $2^{30}\approx10^9$ combinaciones de quién muere; pero solo importa el total, que toma a lo más 56 valores ($0,\dots,550\,000$), y por eso se calcula en un instante.

*Diagrama: **El cálculo exacto.** Se empieza con la masa concentrada en cero y se convoluciona una póliza por paso. El costo es del orden de $n$ veces el número de valores del total: aquí, $30\times56$.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/04-modelo-individual.html#04-diagrama-5))

El resultado para el grupo:

| Total | 0 | 10 000 | 20 000 | 40 000 | 90 000 |
|---|---|---|---|---|---|
| Probabilidad | 0,4214 | 0,1290 | 0,1488 | 0,1348 | 0,0052 |

No pasa nada el 42,1 % de los años. El total más probable después de cero es 20 000 (una muerte de 20 000 o dos de 10 000), y 40 000 pesa más que 30 000 porque una sola póliza de 40 000 lo produce.

*Diagrama: **Cómo toma forma.** Con 1 póliza hay dos barras; con 10, casi todo está en cero; con 20 y 30 la masa se reparte, pero la forma sigue pegada a la izquierda y con cola a la derecha: el sesgo de 1,34 se ve.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/04-modelo-individual.html#04-diagrama-6))

> **Laboratorio interactivo: Generatrices de probabilidades: multiplica las de las pólizas y mira el polinomio de la suma y sus coeficientes**
>
> Elige de 1 a 6 pólizas (probabilidad y monto de cada una), apuesta qué total será el más probable y pulsa «Multiplicar las generatrices». Se muestra el producto de los factores, el polinomio expandido y las comprobaciones G(1) = 1, G′(1) = E[S] y la varianza. El botón «Grupo de dos pólizas del libro» repone el ejemplo del diagrama 3.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/04-modelo-individual.html#04-lab-3

## El teorema central del límite aplicado y el margen de error de la aproximación

Si las pólizas son muchas, independientes y ninguna domina, la suma tipificada se acerca a una normal: es el **teorema central del límite** (TCL, *central limit theorem*; ver [Probabilidades avanzadas](https://aaramirez.github.io/mate-probabilidades-avanzadas/08-teorema-central-del-limite.html)). Para sumas de variables distintas, la condición suficiente de Lyapunov es que

$$
L_n=\frac{\sum_{i=1}^nE\bigl|X_i-\mu_i\bigr|^3}{\Bigl(\sum_{i=1}^n\sigma_i^2\Bigr)^{3/2}}\longrightarrow0.\tag{4.8}
$$

El teorema no dice cuán grande debe ser $n$. Lo acota la desigualdad de **Berry-Esseen**, que se enuncia sin demostración.

**Teorema 4.10** (Berry-Esseen). Si $X_1,\dots,X_n$ son independientes con $\sigma_i^2>0$ y tercer momento absoluto finito, y $Z$ es la suma tipificada, entonces $\sup_x\bigl|P(Z\le x)-\Phi(x)\bigr|\le C_0\,L_n$, con $C_0\le0{,}5600$ (Shevtsova, 2010, para sumandos no idénticos).

Para el grupo, cada pérdida tiene $E|X-\mu|^3=q(1-q)\bigl(q^2+(1-q)^2\bigr)b^3$, así que $L_{30}=1{,}346$ y la cota es $0{,}754$: casi no dice nada. La distancia real entre la distribución exacta y la normal es $0{,}218$ (con **corrección de continuidad**, *continuity correction*, que compara en el punto medio entre dos totales posibles, $0{,}151$).

*Diagrama: **Exacta contra normal.** La normal de media 19 000 y desviación 22 930 reparte $0{,}204$ de probabilidad en totales negativos, que no existen, y no tiene el pico en cero. Se parece a la exacta solo de lejos.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/04-modelo-individual.html#04-diagrama-7))

El error que importa a una aseguradora está en la cola derecha. El **cuantil** (*quantile*) de nivel 99 % es el menor monto que el total no supera con probabilidad de al menos 0,99:

| Nivel | Cuantil exacto | Cuantil normal | Error | $P(S>\text{normal})$ |
|---|---|---|---|---|
| 95 % | 60 000 | 56 717 | −5,5 % | 0,0844 |
| 99 % | 90 000 | 72 344 | −19,6 % | 0,0315 |
| 99,5 % | 100 000 | 78 065 | −21,9 % | 0,0315 |

*Diagrama: **La cola, en escala logarítmica.** A partir de 60 000 la normal cae mucho más deprisa que la exacta: en 90 000 da $0{,}0010$ de superarlo, cuando la probabilidad es $0{,}0082$, ocho veces más.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/04-modelo-individual.html#04-diagrama-8))

Con la normal, la prima que creía fallar 1 de cada 100 años falla 3 de cada 100. Las colas de la suma se aproximan peor que el centro y peor cuanto más sesgada es la pérdida. Replicando el grupo $k$ veces, el error baja como $1/\sqrt n$, despacio:

| Pólizas | 30 | 300 | 900 | 3 000 |
|---|---|---|---|---|
| Sesgo | 1,34 | 0,42 | 0,24 | 0,13 |
| Error del cuantil 99 % | −19,6 % | −5,6 % | −2,0 % | −1,1 % |
| Distancia máxima | 0,218 | 0,056 | 0,032 | 0,018 |

*Diagrama: **El margen de error según el tamaño.** La distancia máxima entre la exacta y la normal (azul) y la cota de Berry-Esseen (verde), en escala logarítmica. Las dos bajan como $1/\sqrt n$; la cota es segura pero pesimista.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/04-modelo-individual.html#04-diagrama-9))

> **Laboratorio interactivo: Compara la distribución exacta con la normal y mira dónde falla: en la cola derecha**
>
> Elige el tamaño del grupo (de 30 a 3 000 conductores), la corrección de continuidad y el nivel. Se ven la distribución exacta con la normal y la probabilidad de superar cada monto en escala logarítmica, con los dos cuantiles. ¿Qué nivel nominal tiene en realidad el cuantil normal de 99 % con 30 conductores? ¿Mejora la corrección de continuidad en la cola? ¿Con cuántos conductores el error baja del 2 %?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/04-modelo-individual.html#04-lab-4

### Práctica (en la terminal): La distribución exacta de un grupo pequeño con `numpy.convolve` frente a la normal

En la carpeta `riesgo` del [cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html), con el entorno activado:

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

1. Guarda como `grupo.py` (no necesita `tr.py`, pero la carpeta es la del curso):

```
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# seguro de vida de grupo: (pólizas, probabilidad q, monto en unidades de 10 000)
grupo = [(15, 0.02, 1), (10, 0.03, 2), (5, 0.05, 4)]
g = np.array([1.0])                       # S = 0 con probabilidad 1
for n, q, b in grupo:
    poliza = np.zeros(b + 1)
    poliza[0], poliza[b] = 1 - q, q
    for _ in range(n):
        g = np.convolve(g, poliza)

s = np.arange(len(g)) * 10_000
G = g.cumsum()
media = np.sum(g * s)
sd = np.sqrt(np.sum(g * s**2) - media**2)
sesgo = np.sum(g * (s - media) ** 3) / sd**3
print(f"E[S] = {media:,.2f}   sd = {sd:,.2f}   sesgo = {sesgo:.4f}   P(S=0) = {g[0]:.6f}")
print(f"suma de probabilidades = {g.sum():.12f}")

print("\nnivel   exacto    normal    error    P(S > normal)")
for p in [0.95, 0.99, 0.995]:
    exacto = s[np.searchsorted(G, p)]
    normal = media + sd * stats.norm.ppf(p)
    cola = g[s > normal].sum()
    print(f"{p:.3f} {exacto:8,.0f} {normal:9,.0f} {normal/exacto - 1:8.1%} {cola:10.4f}")

# comprobación por simulación
rng = np.random.default_rng(2026)
sim = sum(10_000 * b * rng.binomial(n, q, 1_000_000) for n, q, b in grupo)
print(f"\nsimulación: media {sim.mean():,.0f}, cuantil 99 % {np.quantile(sim, 0.99):,.0f}")

x = np.linspace(-40_000, 120_000, 400)
plt.bar(s[:13], g[:13], width=8_000, label="exacta")
plt.plot(x, stats.norm.pdf(x, media, sd) * 10_000, color="C1", label="normal")
plt.legend()
plt.xlabel("total S (dólares)")
plt.savefig("grupo.png", dpi=120)
plt.show()
```

2. Córrelo.

```
# Windows
python grupo.py

# macOS y Linux
python3 grupo.py
```

**Qué observar:** el error en el percentil 99: el exacto es 90 000 y el normal 72 344, un 19,6 % menos, y la probabilidad de superar el número de la normal es 0,0315, no 0,01. La suma de probabilidades es 1 y la simulación de un millón de años da el mismo cuantil. La normal del gráfico tiene probabilidad en totales negativos.

## Prima pura y prima de seguridad para un seguro de vida de grupo

La **prima pura** (*pure premium*) del grupo es la suma de las pérdidas esperadas, $19\,000$, o 200, 600 y 2 000 por conductor según la clase. Como en el [cap. 3](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html), cobrar solo eso pierde dinero muchos años: $P(S>19\,000)=0{,}45$. La **prima de seguridad** (*safety premium*) del grupo se fija para que no alcance con probabilidad $\varepsilon$ a lo sumo: el menor total $s$ con $P(S>s)\le\varepsilon$.

*Diagrama: **Cuánto cobrar al grupo.** Frente a la prima pura de 19 000, la de seguridad al 5 % es 60 000 (recargo 216 %), al 1 % es 90 000 (374 %) y al 0,5 % es 100 000 (426 %). La normal pide siempre menos de lo que hace falta.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/04-modelo-individual.html#04-diagrama-10))

Los recargos son enormes porque son 30 pólizas y sumas muy desiguales: este es el riesgo que un grupo pequeño no diversifica, y una razón para **reasegurarlo** (*reinsure*: ceder parte del riesgo a otra aseguradora; cap. 11).

¿Cómo se reparte el recargo total entre los conductores? Para $\varepsilon=5\,\%$ el recargo es $60\,000-19\,000=41\,000$. Dos criterios:

| Clase (suma) | Prima pura | Prima con recargo según la varianza | Prima con recargo proporcional a la media |
|---|---|---|---|
| 10 000 | 200 | 352,83 | 631,58 |
| 20 000 | 600 | 1 507,65 | 1 894,74 |
| 40 000 | 2 000 | 7 926,21 | 6 315,79 |

Repartir según la varianza (la idea del principio de la varianza) carga más a quienes más incertidumbre aportan. Ambos repartos suman 60 000.

> **En la práctica.** El modelo individual es el de los seguros colectivos de vida y salud, donde la nómina de asegurados se conoce: se calcula con la lista de pólizas, y con bibliotecas como `actuar` (R) o convoluciones con `numpy`. Cuando las pólizas son miles y heterogéneas, el costo exacto crece y se usa la aproximación colectiva del [cap. 7](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html). Con la cartera de auto individual, 500 pólizas con $q=0{,}10$ y severidad gamma dan desviación 12 550, algo menor que los 12 990 del modelo colectivo (que permite más de un siniestro por póliza). La aplicación a una aseguradora está en [Ciencia de datos actuariales](https://aaramirez.github.io/actuaria/temario.html) y [Matemática actuarial](https://aaramirez.github.io/mate-matematica-actuarial/temario.html).

## Ejercicios

**Ejercicio 4.1** ★☆☆. Una póliza paga 5 000 con probabilidad 0,08. Calcula $E[X]$, $\operatorname{Var}X$ y el sesgo.

**Pista.** Aquí $B$ es constante: $\operatorname{Var}B=0$.

**Solución.** $E=400$; $\operatorname{Var}=0{,}08\cdot0{,}92\cdot5\,000^2=1\,840\,000$ (desviación $1\,356{,}47$). $\mu_3=q(1-q)(1-2q)b^3=0{,}08\cdot0{,}92\cdot0{,}84\cdot1{,}25\cdot10^{11}=7{,}73\cdot10^9$; sesgo $=\mu_3/\sigma^3=3{,}10$.

**Ejercicio 4.2** ★☆☆. Comprueba con la tabla de la clase de 40 000 que $\operatorname{Var}X=76\cdot10^6$ y calcula cuánto aporta a la varianza del grupo.

**Pista.** $q(1-q)b^2$ con $q=0{,}05$ y 5 conductores.

**Solución.** $0{,}05\cdot0{,}95\cdot40\,000^2=76\cdot10^6$. Cinco pólizas aportan $380\cdot10^6$ de $525{,}8\cdot10^6$, el 72 %.

**Ejercicio 4.3** ★★☆. Calcula por convolución la distribución de la suma de dos pólizas independientes: $A$ paga 10 000 con probabilidad 0,02 y $B$ paga 20 000 con probabilidad 0,03. Verifica con la generatriz.

**Pista.** Cuatro combinaciones, o multiplica $(0{,}98+0{,}02z)(0{,}97+0{,}03z^2)$.

**Solución.** $P(0)=0{,}9506$, $P(10\,000)=0{,}0194$, $P(20\,000)=0{,}0294$, $P(30\,000)=0{,}0006$; suman 1. La media es $10\,000\cdot(0{,}0194+2\cdot0{,}0294+3\cdot0{,}0006)=800=200+600$.

**Ejercicio 4.4** ★★☆. Demuestra que si $X_1,\dots,X_n$ son independientes y cada una tiene tercer momento, el tercer momento central de la suma es la suma de los terceros momentos centrales.

**Pista.** Usa $\ln M_S=\sum\ln M_{X_i}$, o desarrolla $(\sum (X_i-\mu_i))^3$.

**Solución.** Con $Y_i=X_i-\mu_i$ (media 0 e independientes), $\bigl(\sum Y_i\bigr)^3=\sum_{i,j,k}Y_iY_jY_k$. Si algún índice aparece exactamente una vez, el factor correspondiente tiene esperanza 0 y por independencia se anula el término. Solo sobreviven $i=j=k$: $E\bigl[(\sum Y_i)^3\bigr]=\sum E[Y_i^3]$.

**Ejercicio 4.5** ★★☆. Para dos pólizas de auto como en [Ejemplo 4.9](https://aaramirez.github.io/mate-teoria-del-riesgo/04-modelo-individual.html#tr04-dos-autos), calcula $P(S>3\,000)$.

**Pista.** $P(S>x)=1-F_S(x)$.

**Solución.** $F_S(3\,000)=0{,}81+0{,}18F_1(3\,000)+0{,}01F_2(3\,000)=0{,}9792$, así que $P(S>3\,000)=0{,}0208$. Casi todo viene de un solo siniestro grande: $0{,}18\cdot P(B>3\,000)=0{,}0165$.

**Ejercicio 4.6** ★★☆. ¿Cuántas réplicas $k$ del grupo hacen falta para que la cota de Berry-Esseen sea menor que 0,05?

**Pista.** La cota es $0{,}56\,L_{30}/\sqrt k$ con $L_{30}=1{,}346$.

**Solución.** $0{,}754/\sqrt k<0{,}05$ da $\sqrt k>15{,}08$, $k\ge228$: unas 6 840 pólizas. El error real a 3 000 pólizas ya es $0{,}018$: la cota es conservadora.

**Ejercicio 4.7** ★★★. Sea $S$ la suma de $n$ pólizas iguales que pagan $b$ con probabilidad $q=c/n$. Demuestra que, cuando $n\to\infty$ con $c$ fijo, $S/b$ tiende a una Poisson de media $c$.

**Pista.** Estudia $P_{S/b}(z)=\bigl(1+c(z-1)/n\bigr)^n$.

**Solución.** $S/b\sim$ Binomial($n,c/n$) con generatriz $(1-c/n+cz/n)^n=(1+c(z-1)/n)^n\to e^{c(z-1)}$, que es la generatriz de una Poisson($c$); la convergencia de generatrices en $[0,1]$ implica la de las probabilidades. Es el puente al modelo colectivo.

**Ejercicio 4.8** ★★★. Demuestra que si las $X_i$ son independientes, iguales y con sesgo $\gamma_1$, el sesgo de la suma es $\gamma_1/\sqrt n$. Comprueba con el grupo replicado.

**Pista.** El tercer momento central suma y la desviación crece con $\sqrt n$.

**Solución.** $\mu_3(S)=n\mu_3$ y $\sigma_S^3=n^{3/2}\sigma^3$, así que $\gamma_S=\gamma_1/\sqrt n$. Para el grupo replicado $k$ veces, $1{,}34/\sqrt{100}=0{,}134$, el sesgo de 3 000 pólizas de la tabla.

## Con la IA

### Prompt para la IA: Revisa mi cartera individual

```
Te paso una lista de pólizas (número, probabilidad de siniestro y monto). Calcula la media, la varianza, el sesgo y la distribución exacta por convolución con código de Python que yo pueda correr, y compara el cuantil 99 % con el de la normal. Explícame qué pólizas aportan más varianza y en cuántos percentiles te equivocarías si usaras la normal.
```

## La idea clave

La pérdida de una póliza es una mezcla: cero con probabilidad $1-q$ y, si hay siniestro, una severidad. El total de una cartera se calcula por convolución, o multiplicando generatrices, y la media, la varianza y el tercer momento central se suman. La aproximación normal es buena en el centro de carteras grandes, pero con pérdidas sesgadas subestima la cola: en el grupo de 30, dice 72 344 donde hacen falta 90 000.

*El total de una cartera se calcula por convolución, y la normal subestima la cola cuando las pérdidas son sesgadas.*

## Pruébate

### Pruébate

- **¿Qué es un átomo en la distribución de una pérdida?**
  Respuesta: Un punto con probabilidad positiva: aquí el cero, con $1-q$.
- **¿Cuáles son las dos partes de $\operatorname{Var}X$?**
  Respuesta: $q\operatorname{Var}B$ (el monto) y $q(1-q)E[B]^2$ (si habrá siniestro).
- **¿Qué generatriz tiene la suma de independientes?**
  Respuesta: El producto de las generatrices.
- **¿Cómo se calcula la convolución de dos discretas?**
  Respuesta: Sumando $p_X(s-y)p_Y(y)$ sobre todos los $y$.
- **¿Qué acota Berry-Esseen?**
  Respuesta: La distancia máxima entre la distribución de la suma tipificada y la normal.
- **¿Dónde falla más la normal en una cartera sesgada?**
  Respuesta: En la cola derecha, donde dice que hay menos riesgo del que hay.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la recursión de De Pril y en qué se diferencia de convolucionar póliza por póliza?
   Pista: busca «De Pril recursion individual risk model».
2. ¿Qué es la expansión de Edgeworth y cómo corrige el sesgo de la aproximación normal?
   Pista: busca «Edgeworth expansion skewness».
3. ¿Qué es una tabla de mortalidad y de dónde salen las probabilidades $q$ de un seguro de vida?
   Pista: busca «life table q_x actuarial».
4. ¿Qué pasa con la suma cuando las pólizas no son independientes, por ejemplo en una epidemia?
   Pista: busca «dependent risks comonotonicity».

## Para saber más

### Para saber más

- [Probabilidad: transformaciones y sumas](https://aaramirez.github.io/mate-probabilidad/11-transformaciones-y-sumas.html) · la convolución desde el principio
- [Probabilidades avanzadas: teorema central del límite](https://aaramirez.github.io/mate-probabilidades-avanzadas/08-teorema-central-del-limite.html) · las condiciones de Lindeberg y Lyapunov
- [Convolution of probability distributions (Wikipedia)](https://en.wikipedia.org/wiki/Convolution_of_probability_distributions) · definiciones y ejemplos, en inglés
- [Probability-generating function (Wikipedia)](https://en.wikipedia.org/wiki/Probability-generating_function) · propiedades de la generatriz, en inglés
- [Berry-Esseen theorem (Wikipedia)](https://en.wikipedia.org/wiki/Berry%E2%80%93Esseen_theorem) · el enunciado y las constantes conocidas, en inglés
- [NumPy: convolve](https://numpy.org/doc/stable/reference/generated/numpy.convolve.html) · la función de la práctica
