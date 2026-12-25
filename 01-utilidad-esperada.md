---
titulo: "Decisiones bajo incertidumbre y utilidad esperada"
curso: "Teoría del riesgo"
posicion: "Capítulo 01 de 20"
url: https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Decisiones bajo incertidumbre y utilidad esperada

*Eloísa Prado puede perder 20 000 dólares con probabilidad 0,05: en promedio, 1 000 al año. Aun así paga un seguro que cuesta más que eso. El valor esperado no explica esa decisión, y con el juego de San Petersburgo recomendaría pagar cualquier precio por una moneda. Este capítulo construye la herramienta que sí lo explica, la utilidad esperada: sus axiomas, su teorema, cómo se mide la función de una persona con preguntas y por qué una curva cóncava prefiere lo seguro. El caso de la mutual es ficticio.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html.

El material de Matemática está en proceso de curado: puede tener errores.

Una aseguradora vive de un intercambio que, en apariencia, no conviene a nadie: cobra hoy una **prima** (*premium*, el precio del seguro) cierta y se compromete a pagar mañana una pérdida que quizá no llegue. Quien compra paga, en promedio, más de lo que recupera. Si las dos partes están de acuerdo, es porque ninguna mira solo el promedio. Este capítulo explica con qué miran.

> **Imagínalo así.** Dos sobres. En uno hay 100 dólares seguros. En el otro, una moneda: cara, 200; cruz, nada. En promedio los dos valen lo mismo, y muy pocas personas los tratan igual. Si el monto fuera el alquiler del mes, casi nadie jugaría. El promedio dice cuánto se gana a la larga, repitiendo muchas veces; no dice qué pasa hoy, una sola vez, si sale cruz.

**Observación 1.1** (El caso de Mutual Ejemplo). **Mutual Ejemplo** es una mutual pequeña de seguros de automóvil, propiedad de sus socios, con 500 vehículos de la región: es ficticia y no es la aseguradora de otros cursos. **Belisario Montilla** es su actuario, el único. **Eloísa Prado** es socia y asegura su auto: su riqueza, auto incluido, es de 50 000 dólares, y en un año puede perder 20 000 con probabilidad $0{,}05$. Ella decide en los capítulos 1 y 2; el año en curso es 2027.

El curso recorre lo que Belisario tiene que calcular: cuánto puede perder la mutual, con qué probabilidad, qué precio poner y cuánto capital guardar. Antes hay que entender por qué existe el negocio, y eso empieza por cómo decide Eloísa.

## Utilidad, riesgo e incertidumbre: tres palabras distintas

En el habla corriente las tres se mezclan. En este curso significan cosas distintas.

**Riesgo** (*risk*) es una situación en la que se conocen los resultados posibles y sus probabilidades. **Incertidumbre** (*uncertainty*) en sentido estricto, el que le dio el economista Frank Knight en 1921, es la situación en la que no hay probabilidades que se puedan defender. **Utilidad** (*utility*) es un número que mide cuánto le sirve un resultado a quien decide: no es dinero, es lo que el dinero representa para esa persona.

*Diagrama: **Tres palabras.** La utilidad es de quien decide; el riesgo y la incertidumbre son del mundo. La teoría de este curso trabaja con riesgo: hace falta un modelo de probabilidad (el de los capítulos 4 a 7), y la utilidad dice qué hacer con él.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html#01-diagrama-1))

La distinción tiene consecuencias. Con 500 pólizas, la mutual puede estimar la frecuencia de siniestros con los datos: es riesgo. La probabilidad de que cambie una ley que prohíba cobrar por zona no tiene datos detrás: es incertidumbre, y ningún modelo de este curso la resuelve. Entre ambas hay un terreno amplio, las probabilidades mal conocidas, que los capítulos 9 (credibilidad) y 16 (estadística de extremos) tratan con estimaciones y bandas de error.

**Definición 1.2** (lotería). Una **lotería** (*lottery*) es una distribución de probabilidad sobre un conjunto de premios: se escribe $L=(p_1,x_1;\dots;p_n,x_n)$, el premio $x_i$ con probabilidad $p_i\ge0$, con $\sum p_i=1$. Un premio seguro es la lotería $\delta_x$, que da $x$ con probabilidad 1. La **mezcla** $\alpha L+(1-\alpha)M$, con $0\le\alpha\le1$, es la lotería que primero sortea entre $L$ (probabilidad $\alpha$) y $M$, y después juega la elegida.

**Ejemplo 1.3** (el año de Eloísa). Sin seguro, la riqueza de Eloísa al final del año es la lotería $L=(0{,}05,\ 30\,000;\ 0{,}95,\ 50\,000)$. Su **valor esperado** es $0{,}05\cdot30\,000+0{,}95\cdot50\,000=49\,000$ y la pérdida esperada, $1\,000$. Su varianza es $0{,}05\cdot0{,}95\cdot20\,000^2=19\,000\,000$: una desviación típica de 4 359 dólares, más de cuatro veces la pérdida media. Con un seguro completo de prima $\pi$, la riqueza es la lotería degenerada $\delta_{50\,000-\pi}$.

Elegir entre comprar o no comprar es comparar dos loterías. Hace falta una regla.

## El criterio del valor esperado y la paradoja de San Petersburgo

La regla más simple es el **criterio del valor esperado** (*expected value criterion*): preferir la lotería cuyo premio medio es mayor. Con ella, Eloísa compararía $49\,000$ (sin seguro) con $50\,000-\pi$ (con seguro), y solo compraría si $\pi<1\,000$. Pero ninguna aseguradora puede vender a la **prima pura** (*pure premium*, la pérdida esperada, sin recargo): necesita cubrir gastos, ganar algo y no arruinarse (el capítulo 13 demuestra que con la prima pura la ruina es segura). Con el criterio del valor esperado el mercado de seguros no existiría.

Hay un ejemplo aún más claro de que el criterio falla. En 1713, Nicolás Bernoulli propuso un juego, y su primo Daniel lo discutió en 1738 desde la academia de San Petersburgo, de donde viene el nombre.

**Definición 1.4** (el juego de San Petersburgo). Se lanza una moneda equilibrada hasta que sale cara. Si sale por primera vez en el lanzamiento $N$, se cobra $2^N$ dólares. Entonces $P(N=k)=2^{-k}$ para $k=1,2,\dots$

*Diagrama: **El juego como árbol.** Cada lanzamiento duplica el pago y reduce a la mitad la probabilidad: el producto es siempre 1, y hay infinitos.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html#01-diagrama-2))

La esperanza del pago es

$$
E[2^N]=\sum_{k=1}^{\infty}2^k\cdot 2^{-k}=\sum_{k=1}^\infty 1=\infty.\tag{1.1}
$$

Según el criterio del valor esperado habría que pagar **cualquier** precio finito por jugar una vez. Nadie lo hace: la mitad de las veces se cobran 2 dólares, y en tres de cada cuatro, a lo sumo 4. Eso es la **paradoja de San Petersburgo** (*St. Petersburg paradox*).

Una respuesta es que la banca no puede pagar sin límite: si paga a lo sumo $2^m$, la esperanza baja a $m+1$ ([Ejercicio 1.2](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html#tr01-ejr-banca)). Con una banca de más de un millón, $2^{20}$, el juego vale 21 dólares. La otra respuesta, la de Daniel Bernoulli, es que el dinero no vale lo mismo para todo: duplicar una fortuna ya grande importa menos. Propuso medir cada premio por su logaritmo. Con premios solos (sin contar la riqueza previa), $E[\ln 2^N]=\ln2\cdot E[N]=2\ln2=\ln4$: el juego vale lo mismo que 4 dólares seguros. Si el jugador ya tiene riqueza $w$ y paga $c$ para jugar, está indiferente cuando $E[\ln(w-c+2^N)]=\ln w$. Resolviendo en el computador, $c=7{,}79$ si $w=100$, $c=10{,}95$ si $w=1\,000$ y $c=16{,}55$ si $w=50\,000$: un precio modesto, que crece despacio con la riqueza.

> **Laboratorio interactivo: San Petersburgo: juega miles de partidas y mira cómo el promedio no se estabiliza**
>
> Predice primero el pago medio en 10 000 juegos. Luego juega 15 tandas y sigue la media acumulada en escala logarítmica. Cambia el número de juegos, la semilla y el límite de la banca: ¿qué cambia cuando la esperanza pasa a ser finita?
>
> Cada juego: se lanza una moneda hasta que sale cara; si salió en el lanzamiento k, se cobra 2^k dólares. Se dibuja la media acumulada de 15 tandas independientes. Primero elige tu predicción y luego pulsa Jugar.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html#01-lab-1

¿Y qué pasa al jugar muchas veces? La **ley de los grandes números** (*law of large numbers*: el promedio de muchas repeticiones independientes se acerca a la esperanza) no aplica, porque la esperanza es infinita. Pero el promedio sí se comporta de una forma precisa.

**Proposición 1.5** (el promedio de San Petersburgo crece como el logaritmo). Sean $X_1,X_2,\dots$ pagos independientes del juego y $S_n=X_1+\dots+X_n$. Entonces $\dfrac{S_n}{n\log_2 n}\to 1$ en probabilidad.

**Demostración · [Proposición 1.5](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html#tr01-feller).** Sea $b=n\log_2 n$ y truncamos cada pago: $Y_i=X_i$ si $X_i\le b$ y $0$ si no. Sea $T_n=\sum Y_i$.

**Los truncados casi siempre coinciden.** Para cualquier $t\ge2$, $P(X>t)=2^{-\lfloor\log_2 t\rfloor}\le 2/t$. Entonces $P(S_n\ne T_n)\le n\,P(X>b)\le 2n/b=2/\log_2 n\to0$.

**La media truncada.** Con $K=\lfloor\log_2 b\rfloor$, $E[Y]=\sum_{k\le K}2^k2^{-k}=K$, y $K/\log_2 n\to1$ porque $\log_2 b=\log_2 n+\log_2\log_2 n$.

**La varianza truncada.** $\operatorname{Var}(Y)\le E[Y^2]=\sum_{k\le K}4^k2^{-k}=\sum_{k\le K}2^k\le 2^{K+1}\le 2b$. Luego $\operatorname{Var}(T_n)\le 2nb=2n^2\log_2 n$.

Por Chebyshev, para $\varepsilon>0$,

$$
P\bigl(|T_n-nK|>\varepsilon\, n\log_2 n\bigr)\le\frac{2n^2\log_2 n}{\varepsilon^2n^2\log_2^2 n}=\frac{2}{\varepsilon^2\log_2 n}\to0.
$$

Así, $T_n/(n\log_2 n)\to 1$ en probabilidad, y como $P(S_n\neq T_n)\to0$, lo mismo vale para $S_n$. $\blacksquare$

∎

La demostración usa la [ley débil de los grandes números](https://aaramirez.github.io/mate-probabilidades-avanzadas/05-modos-de-convergencia.html) con un truncamiento, el mismo recurso que volverá con las colas pesadas. La convergencia es **en probabilidad**, no con seguridad en cada secuencia: en una tanda concreta un pago gigante puede empujar el promedio muy por encima.

*Diagrama: **El promedio nunca se estabiliza.** Cifras de la práctica, semilla 2026: la mediana del pago medio sube unas tres unidades por cada factor 10, paralela a $\log_2 n$; una sola tanda da saltos.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html#01-diagrama-3))

### Práctica (en la terminal): Simula en NumPy la paradoja de San Petersburgo con 10³, 10⁵ y 10⁷ juegos

Todas las prácticas del curso usan la carpeta `riesgo` y su entorno virtual. Aquí la creas, instalas las bibliotecas y bajas `tr.py`, el módulo con los datos ficticios del curso (la práctica de este capítulo no necesita datos, pero las siguientes sí). El guion tarda unos diez segundos.

```
# Windows
cd $HOME
mkdir riesgo
cd riesgo
python -m venv .venv
.venv\Scripts\activate

# macOS y Linux
cd ~
mkdir riesgo
cd riesgo
python3 -m venv .venv
source .venv/bin/activate
```

1. Instala las bibliotecas (una sola vez).

```
pip install numpy scipy pandas matplotlib sympy statsmodels
```

2. Descarga el módulo del curso.

```
# Windows
curl.exe -O https://aaramirez.github.io/mate-teoria-del-riesgo/datos/tr.py

# macOS y Linux
curl -O https://aaramirez.github.io/mate-teoria-del-riesgo/datos/tr.py
```

3. Guarda este programa como `petersburgo.py`.

```
"""Cap. 1: la paradoja de San Petersburgo con NumPy. Uso: python petersburgo.py (escribe petersburgo.png)"""
import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(2026)

def pagos(n):
    """Pago de n juegos: 2 elevado al número de lanzamientos hasta la primera cara."""
    return 2.0 ** rng.geometric(0.5, size=n)

# 1) una sola tanda larga, leída en tres momentos
x = pagos(10_000_000)
media = np.cumsum(x) / np.arange(1, x.size + 1)
for n in (10**3, 10**5, 10**7):
    print(f"n = {n:>10,d}   media = {media[n - 1]:8.2f}   log2 n = {np.log2(n):5.2f}   "
          f"media / log2 n = {media[n - 1] / np.log2(n):.2f}   mayor pago = {x[:n].max():,.0f}")

# 2) muchas tandas: la media típica (mediana de las medias)
print()
for n, tandas in ((10**3, 2000), (10**4, 1000), (10**5, 200), (10**6, 50)):
    m = np.array([pagos(n).mean() for _ in range(tandas)])
    q1, med, q3 = np.quantile(m, [0.25, 0.5, 0.75])
    print(f"n = {n:>9,d}  ({tandas:4d} tandas)   mediana {med:6.2f}   cuartiles {q1:6.2f} - {q3:6.2f}   "
          f"log2 n = {np.log2(n):5.2f}")

n = np.arange(1, x.size + 1)
paso = np.unique(np.logspace(0, 7, 2000).astype(int)) - 1
plt.semilogx(n[paso], media[paso], label="media de los primeros n juegos")
plt.semilogx(n[paso], np.log2(n[paso]), "--", label="log2 n")
plt.xlabel("juegos")
plt.ylabel("pago medio")
plt.legend()
plt.savefig("petersburgo.png", dpi=120)
plt.show()
```

4. Córrelo.

```
# Windows
python petersburgo.py

# macOS y Linux
python3 petersburgo.py
```

**Qué observar:** en la tanda única el pago medio es $22{,}68$ con $10^3$ juegos, $19{,}01$ con $10^5$ y $25{,}01$ con $10^7$: **no** sube en cada paso, porque un solo pago grande la mueve (el mayor, $8\,388\,608$). La mediana de muchas tandas sí sube de forma regular: $12{,}82$; $15{,}89$; $19{,}03$; $22{,}57$, unas $3{,}3$ unidades ($\log_2 10$) por cada factor 10, es decir, **crece como el logaritmo del número de juegos**, algo por encima de $\log_2 n$.

## Los axiomas de von Neumann y Morgenstern y el teorema de la utilidad esperada

Bernoulli eligió el logaritmo porque le pareció razonable. ¿Por qué habría que evaluar las loterías por la **esperanza** de una función? En 1944, John von Neumann y Oskar Morgenstern respondieron al revés: escribieron propiedades que una persona razonable cumpliría al ordenar loterías y concluyeron que entonces existe esa función; la demostración la publicaron en la segunda edición de su libro, de 1947.

Sea un conjunto finito de premios $x_1,\dots,x_n$ y $\mathcal L$ las loterías sobre ellos. Una **preferencia** $\succeq$ («al menos tan buena como») se escribe $L\succ M$ si $L\succeq M$ y no $M\succeq L$, y $L\sim M$ si valen las dos.

**Definición 1.6** (axiomas de von Neumann y Morgenstern). Para todas las $L,M,N\in\mathcal L$:

1. **Completitud** (*completeness*): $L\succeq M$ o $M\succeq L$.
2. **Transitividad** (*transitivity*): si $L\succeq M$ y $M\succeq N$, entonces $L\succeq N$.
3. **Continuidad** (*continuity*): si $L\succeq M\succeq N$, existe $\alpha\in[0,1]$ con $\alpha L+(1-\alpha)N\sim M$.
4. **Independencia** (*independence*): para $\alpha\in(0,1]$, $L\succeq M$ si y solo si $\alpha L+(1-\alpha)N\succeq\alpha M+(1-\alpha)N$.

La independencia es la más fuerte: mezclar dos loterías con una misma tercera no invierte su orden, porque en esa rama no hay nada que comparar. Además, una mezcla de loterías se reduce a la lotería que asigna a cada premio su probabilidad total (**reducción de loterías compuestas**, que se da por supuesta).

**Teorema 1.7** (de la utilidad esperada). Una preferencia $\succeq$ sobre $\mathcal L$ cumple los cuatro axiomas si y solo si existe $v$ definida en los premios tal que

$$
L\succeq M\iff U(L)\ge U(M),\qquad U(L)=\sum_i p_i\,v(x_i)=E_L[v].\tag{1.2}
$$

Además, $v$ es única salvo una **transformación afín creciente**: otra función $u$ representa la misma preferencia si y solo si $u=\alpha v+\beta$ con $\alpha>0$.

*Diagrama: **De los axiomas al teorema.** A la izquierda, cuatro exigencias sobre cómo se elige; a la derecha, lo que se deduce: una función $v$ y su unicidad salvo cambio de escala y de origen.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html#01-diagrama-4))

La idea de la construcción es usar **loterías de referencia**: medir cada premio por la probabilidad de ganar el mejor de todos que lo iguala.

**Demostración · [Teorema 1.7](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html#tr01-ue).** **(⇐)** Si $U(L)=E_L[v]$ representa la preferencia, la completitud y la transitividad heredan de los números reales; la continuidad sigue porque $U(\alpha L+(1-\alpha)N)=\alpha U(L)+(1-\alpha)U(N)$ es continua en $\alpha$; y la independencia, porque al sumar $(1-\alpha)U(N)$ a ambos lados y multiplicar por $\alpha>0$ la desigualdad no cambia.

**(⇒)** Sea $b$ un mejor premio y $w$ un peor premio (existen: los premios son finitos y $\succeq$ es completa y transitiva sobre las loterías seguras). Se escribe $L_\alpha=\alpha\delta_b+(1-\alpha)\delta_w$.

*Paso 1: toda lotería está entre $\delta_w$ y $\delta_b$.* Si $L=\sum p_i\delta_{x_i}$, se sustituye una a una cada $\delta_{x_i}$ por $\delta_b$; cada sustitución da, por independencia, una lotería al menos igual de buena. Al final queda $\delta_b$. Del mismo modo hacia abajo con $\delta_w$.

*Paso 2: si $b\sim w$*, por el paso 1 todas las loterías son indiferentes y basta $v$ constante. Supóngase $\delta_b\succ\delta_w$.

*Paso 3: $L_\alpha\succ L_\beta$ si $\alpha>\beta$.* Primero, $\delta_b\succ L_\beta$ para $\beta<1$: $L_\beta=(1-\beta)\delta_w+\beta\delta_b$ y $\delta_b=(1-\beta)\delta_b+\beta\delta_b$, y la independencia (en sentido estricto, que se sigue del «si y solo si») da el orden. Ahora, $L_\alpha=\gamma\,\delta_b+(1-\gamma)L_\beta$ con $\gamma=(\alpha-\beta)/(1-\beta)>0$, y $L_\beta=\gamma L_\beta+(1-\gamma)L_\beta$; independencia y $\delta_b\succ L_\beta$ dan $L_\alpha\succ L_\beta$.

*Paso 4: la utilidad de un premio.* Por continuidad (con $L=\delta_b$, $M=\delta_{x}$, $N=\delta_w$) existe $\alpha$ con $\delta_x\sim L_\alpha$, y por el paso 3 es único. Se define $v(x)=\alpha$. Así $v(b)=1$ y $v(w)=0$.

*Paso 5: la utilidad de una lotería.* Sea $L=\sum p_i\delta_{x_i}$. Por independencia, se puede sustituir cada $\delta_{x_i}$ por $L_{v(x_i)}$, que le es indiferente, sin cambiar la indiferencia del total. La lotería resultante se reduce (loterías compuestas):

$$
L\sim\sum_i p_i\,L_{v(x_i)}=L_{\,U(L)},\qquad U(L)=\sum_ip_iv(x_i).
$$

Por el paso 3 y la transitividad, $L\succeq M$ si y solo si $U(L)\ge U(M)$.

**Unicidad.** Si $u=\alpha v+\beta$ con $\alpha>0$, $E_L[u]=\alpha E_L[v]+\beta$ ordena igual. Recíprocamente, sea $u$ otra función cuya esperanza representa $\succeq$. Para cada premio $x$, $\delta_x\sim L_{v(x)}$, de modo que

$$
u(x)=E_{L_{v(x)}}[u]=v(x)\,u(b)+(1-v(x))\,u(w)=\underbrace{\bigl(u(b)-u(w)\bigr)}_{\alpha}v(x)+\underbrace{u(w)}_{\beta}.
$$

Como $\delta_b\succ\delta_w$, $\alpha>0$. $\blacksquare$

∎

*Diagrama: **La idea en tres pasos.** Calibrar cada premio con una lotería de referencia, sustituir, y reducir: solo queda la probabilidad de ganar el mejor premio, que es la utilidad esperada.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html#01-diagrama-5))

El teorema vale para premios finitos; con un continuo de montos hacen falta más condiciones de regularidad, que el curso no desarrolla. La consecuencia que sí usa es que **solo importa la forma de $v$**: el origen y la escala son arbitrarios. Que $v(50\,000)=1$ y $v(30\,000)=0$, o 10 y $-7$, describe a la misma persona.

### ¿Cumplen las personas los axiomas?

No siempre. En 1953, Maurice Allais propuso dos pares de loterías. **Par 1:** $A$, 1 millón seguro; $B$, 1 millón con $0{,}89$, 5 millones con $0{,}10$ y nada con $0{,}01$. **Par 2:** $C$, 1 millón con $0{,}11$ y nada con $0{,}89$; $D$, 5 millones con $0{,}10$ y nada con $0{,}90$.

> **Laboratorio interactivo: La paradoja de Allais: elige entre dos pares de loterías y mira si tus elecciones violan el axioma de independencia**
>
> Elige en cada par antes de ver la explicación. Después, mueve la utilidad que le das a un millón y mira cómo la utilidad esperada siempre elige $A$ y $C$ o $B$ y $D$, nunca $A$ y $D$.
>
> Montos hipotéticos. A la izquierda de la línea vertical la utilidad esperada prefiere B y D; a la derecha, A y C. No hay ningún valor de v(1 millón) que prefiera A y D.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html#01-lab-2

Muchas personas eligen $A$ sobre $B$ y $D$ sobre $C$.

*Diagrama: **La paradoja de Allais.** El bloque de probabilidad $0{,}89$ es igual dentro de cada par: paga 1 millón en el primero y nada en el segundo. Si se cambia por cualquier otro premio común, la diferencia entre las dos loterías no debería cambiar.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html#01-diagrama-6))

**Proposición 1.8** ($A\succ B$ y $D\succ C$ contradicen la utilidad esperada). No existe función $v$ que dé a la vez $E\,v(A)>E\,v(B)$ y $E\,v(D)>E\,v(C)$.

**Demostración · [Proposición 1.8](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html#tr01-allais).** $E\,v(A)-E\,v(B)=v_1-\bigl(0{,}89v_1+0{,}10v_5+0{,}01v_0\bigr)=0{,}11v_1-0{,}10v_5-0{,}01v_0$, con $v_1=v(1\text{ M})$, etc. Y $E\,v(C)-E\,v(D)=(0{,}11v_1+0{,}89v_0)-(0{,}10v_5+0{,}90v_0)=0{,}11v_1-0{,}10v_5-0{,}01v_0$. Las dos diferencias son la **misma**: $E\,v(A)>E\,v(B)$ equivale a $E\,v(C)>E\,v(D)$. $\blacksquare$

∎

Las explicaciones van desde el peso especial que se da a la certeza hasta teorías alternativas como la **teoría prospectiva** (*prospect theory*) de Kahneman y Tversky, que describe cómo eligen las personas. La utilidad esperada se sigue usando en actuaría como **norma**: dice cómo conviene decidir si se aceptan los axiomas.

## Construir la función de utilidad de una persona con loterías

El teorema no solo dice que $v$ existe: su demostración es una receta para medirla. Se fijan dos puntos, el peor y el mejor premio, y se pregunta por el **equivalente cierto**.

**Definición 1.9** (equivalente cierto y prima de riesgo). El **equivalente cierto** (*certainty equivalent*) de una lotería $L$ es el monto seguro $\text{EC}$ tal que $\delta_{\text{EC}}\sim L$; con utilidad creciente, $v(\text{EC})=E_L[v]$. La **prima de riesgo** (*risk premium*) es $E_L[x]-\text{EC}$: lo que la persona está dispuesta a perder, en promedio, por deshacerse de la incertidumbre.

*Diagrama: **De la lotería a la función de utilidad.** Fijar extremos, preguntar equivalentes ciertos, bisecar, controlar la coherencia.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html#01-diagrama-7))

**Ejemplo 1.10** (cinco puntos de una persona logarítmica). Riqueza entre $30\,000$ (si pierde el auto) y $50\,000$. Se fija $v(30\,000)=0$ y $v(50\,000)=1$. Ante la lotería 50/50 entre ambos, una persona con $v=\ln$ responde que le da lo mismo que $38\,730$ seguros: ese punto tiene $v=0{,}5$. Luego pregunta entre $30\,000$ y $38\,730$, que da $34\,087$ ($v=0{,}25$), y entre $38\,730$ y $50\,000$, que da $44\,006$ ($v=0{,}75$). Las medias de esas loterías son $40\,000$, $34\,365$ y $44\,365$: en cada caso el equivalente cierto queda por debajo de la media.

*Diagrama: **Los cinco puntos.** La curva de la persona queda por encima de la recta de la neutralidad al riesgo; una persona más aversa queda más arriba aún.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html#01-diagrama-8))

> **Laboratorio interactivo: Elige entre pares de loterías y mira construirse tu función de utilidad punto por punto**
>
> Veinte preguntas: ¿un monto seguro o una lotería de mitad y mitad? Con cada bloque de cinco aparece un punto de tu curva; el último bloque es un control de coherencia. ¿Te sale cóncava?
>
> Riqueza de Eloísa: entre 30 000 (si pierde el auto) y 50 000 (si no). Se ofrece un monto seguro frente a una lotería de mitad y mitad entre dos montos; con cinco respuestas se acota cada equivalente cierto. Cuatro bloques: 0,5; 0,25; 0,75 y una pregunta de control.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html#01-lab-3

En la práctica, las respuestas varían con la forma de preguntar (con probabilidades o con montos), y por eso un actuario rara vez dibuja la curva punto por punto: elige una **familia** con un parámetro y la calibra con pocas preguntas. Las familias son el [capítulo 2](https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html).

## La desigualdad de Jensen y la relación entre riesgo y valor esperado

En el ejemplo, el equivalente cierto siempre quedó por debajo de la media. No es casualidad: sigue de la forma de la curva.

**Definición 1.11** (función cóncava). $v$ definida en un intervalo $I$ es **cóncava** (*concave*) si $v(tx+(1-t)y)\ge t\,v(x)+(1-t)v(y)$ para $x,y\in I$ y $t\in[0,1]$: la cuerda queda bajo la curva. Es **estrictamente** cóncava si la desigualdad es estricta para $x\ne y$ y $t\in(0,1)$. Si $v$ es dos veces derivable, es cóncava si y solo si $v''\le0$.

**Teorema 1.12** (desigualdad de Jensen). Sea $v$ cóncava en un intervalo $I$ y $X$ una variable aleatoria con valores en $I$ y esperanza finita. Entonces

$$
E[v(X)]\le v(E[X]).\tag{1.3}
$$

Si $v$ es estrictamente cóncava y $X$ no es constante casi seguramente, la desigualdad es estricta.

La idea es que una función cóncava queda **debajo de su recta tangente** (o de apoyo) en el punto medio, y la esperanza de una recta es la recta evaluada en la esperanza.

**Demostración · [Teorema 1.12](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html#tr01-jensen).** Sea $m=E[X]$. Si $m$ está en el borde de $I$, $X=m$ casi seguramente y hay igualdad. Si $m$ es interior, la concavidad implica que las pendientes $(v(m)-v(x))/(m-x)$ para $x<m$ son mayores o iguales que las $(v(y)-v(m))/(y-m)$ para $y>m$; se toma $c$ entre el ínfimo de las primeras y el supremo de las segundas. Entonces, para todo $x\in I$,

$$
v(x)\le v(m)+c\,(x-m),\tag{1.4}
$$

la **recta de apoyo** en $m$. Aplicando la esperanza a [(1.4)](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html#eq:tr01-apoyo) con $x=X$: $E[v(X)]\le v(m)+c\,(E[X]-m)=v(m)$. Si $v$ es estrictamente cóncava, [(1.4)](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html#eq:tr01-apoyo) es estricta para $x\ne m$; y como $X$ no es constante, $P(X\ne m)>0$, así que la esperanza de la diferencia es positiva. $\blacksquare$

∎

**Corolario 1.13** (la concavidad es aversión al riesgo). Si $v$ es creciente y estrictamente cóncava, para toda lotería no degenerada el equivalente cierto es menor que la media: la persona prefiere recibir $E[X]$ seguro antes que $X$.

**Demostración · [Corolario 1.13](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html#tr01-aversion).** Por [Teorema 1.12](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html#tr01-jensen), $v(\text{EC})=E[v(X)]<v(E[X])$, y como $v$ es creciente, $\text{EC}<E[X]$. $\blacksquare$

∎

Ese es el patrón del capítulo. Quien tiene utilidad **lineal** es **neutral al riesgo** (*risk neutral*) y el equivalente cierto es la media; quien tiene utilidad **convexa** gusta del riesgo.

*Diagrama: **Jensen dibujado**, con una lotería de ejemplo exagerada: $10\,000$ o $50\,000$ al 50 % y $v=\ln$. La cuerda pasa por debajo de la curva; el equivalente cierto, $22\,361$, queda $7\,639$ por debajo de la media.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html#01-diagrama-9))

*Diagrama: **Tres actitudes.** La forma de la curva decide de qué lado de la media queda el equivalente cierto.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html#01-diagrama-10))

**Ejemplo 1.14** (una moneda con 50 000 de riqueza). Con riqueza $50\,000$ y utilidad logarítmica, se ofrece ganar $0$ o $10\,000$ a cara o cruz. El equivalente cierto de la riqueza final es $\exp\bigl(\tfrac12\ln 50\,000+\tfrac12\ln 60\,000\bigr)=\sqrt{50\,000\cdot60\,000}=54\,772{,}26$: la lotería vale $4\,772{,}26$ seguros, frente a una media de $5\,000$. La prima de riesgo es $227{,}74$. Con $v=\sqrt{\cdot}$ la lotería vale $4\,886{,}13$: menos aversión.

> **Laboratorio interactivo: Jensen en una curva: mueve la lotería y mira la cuerda quedar bajo la utilidad cóncava y el equivalente cierto por debajo de la media**
>
> Con Eloísa (30 000 con probabilidad 0,05, o 50 000) la lectura muestra un equivalente cierto de 48 739,11. Cambia los dos resultados, la probabilidad y la utilidad: ¿con cuál se invierte la desigualdad?
>
> Con Eloísa (30 000 con probabilidad 0,05) la curvatura casi no se ve: por eso la gráfica de abajo amplifica la distancia entre la curva y la cuerda.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html#01-lab-4

Con Eloísa, $v=\ln$ da un equivalente cierto de $48\,739{,}11$. Si un seguro completo le deja una riqueza segura de $50\,000-\pi$, lo prefiere a no asegurarse siempre que $50\,000-\pi>48\,739{,}11$, es decir, $\pi<1\,260{,}89$: acepta pagar $260{,}89$ más que la pérdida esperada. Ese es el margen en el que vive el seguro, y el [capítulo 2](https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html) lo estudia.

> **En la práctica.** Las ideas del capítulo están en el **software de decisión y de seguros**: los motores de cotización de las aseguradoras no calculan utilidades, pero las reglas de aceptación de reaseguro, las estrategias de inversión y los simuladores de capital comparan distribuciones de resultado, no solo promedios. La utilidad cóncava es la base del principio de prima exponencial (cap. 3) y de la elección del deducible (cap. 2). Para carteras enteras, los caps. 18 y 19 usan medidas de riesgo, que son otra herramienta: miran la cola de la pérdida, pero el valor en riesgo, por ejemplo, no se deduce de una utilidad cóncava.

## Ejercicios

**Ejercicio 1.1** ★☆☆. Eloísa puede perder $20\,000$ con probabilidad $0{,}05$. Calcula la media y la desviación típica de la pérdida, y la riqueza final esperada con y sin un seguro completo de prima $1\,200$.

**Pista.** La pérdida vale $20\,000$ o $0$: usa $E[X]=pL$ y $\operatorname{Var}=p(1-p)L^2$.

**Solución.** $E[X]=1\,000$ y $\operatorname{sd}=20\,000\sqrt{0{,}05\cdot0{,}95}=4\,358{,}90$. Sin seguro, la riqueza esperada es $49\,000$; con seguro, $48\,800$ segura. El seguro cuesta, en promedio, $200$.

**Ejercicio 1.2** ★☆☆. La banca del juego de San Petersburgo paga como máximo $2^m$ (si la cara sale después del lanzamiento $m$, paga $2^m$). Calcula la esperanza del pago.

**Pista.** Separa los $k\le m$ de los demás, que comparten el pago $2^m$.

**Solución.** $E=\sum_{k=1}^m 2^k2^{-k}+2^m\,P(N>m)=m+2^m2^{-m}=m+1$. Con $m=20$, una banca de algo más de un millón, el juego vale 21.

**Ejercicio 1.3** ★☆☆. Con $v(x)=\sqrt x$ y premios sin riqueza previa, ¿cuál es el equivalente cierto del juego de San Petersburgo?

**Pista.** $E[2^{N/2}]=\sum_k 2^{-k/2}$, una serie geométrica.

**Solución.** $\sum_{k\ge1}(1/\sqrt2)^k=1/(\sqrt2-1)=1+\sqrt2$. El equivalente cierto es $(1+\sqrt2)^2=3+2\sqrt2\approx 5{,}83$.

**Ejercicio 1.4** ★★☆. Demuestra que si $v$ y $u=\alpha v+\beta$ con $\alpha>0$ representan la misma preferencia, el equivalente cierto de cualquier lotería es el mismo. ¿Qué falla con $\alpha<0$?

**Pista.** Escribe $u(\text{EC})=E[u(X)]$ con la definición de $u$.

**Solución.** $u(c)=E[u(X)]$ equivale a $\alpha v(c)+\beta=\alpha E[v(X)]+\beta$, es decir, $v(c)=E[v(X)]$: la misma solución $c$. Con $\alpha<0$ la ecuación sigue igual, pero $u$ es decreciente y **ordena al revés**: preferiría las loterías de menor $E[v]$.

**Ejercicio 1.5** ★★☆. Demuestra que si $v(x)$ es creciente y $X\ge Y$ casi seguramente, entonces $E[v(X)]\ge E[v(Y)]$. ¿Qué dice esto de comparar dos seguros que pagan más en todos los casos y cuestan lo mismo?

**Pista.** Compara las dos variables punto a punto antes de integrar.

**Solución.** Como $v$ es creciente y $X\ge Y$, $v(X)\ge v(Y)$ en cada resultado; la esperanza conserva la desigualdad. Si un contrato deja una riqueza final al menos igual en todos los casos y cuesta lo mismo, cualquier persona con utilidad creciente lo prefiere, sin necesidad de conocer su aversión.

**Ejercicio 1.6** ★★☆. Alguien valora cada lotería por $E[x]-\tfrac12\operatorname{sd}(x)$ de sus premios. Encuentra dos loterías y una mezcla que muestren que no cumple independencia.

**Pista.** Compara $L=\delta_{0}$ y $M$ que da $-1$ o $+4$ con probabilidad $1/2$, y mézclalas con $N=\delta_{-1}$.

**Solución.** $U(L)=0$. $M$ tiene media $1{,}5$ y desviación $2{,}5$: $U(M)=1{,}5-1{,}25=0{,}25>0$, así que $M\succ L$. Se mezcla al 50 % con $N$: $L'$ da $0$ o $-1$, media $-0{,}5$ y desviación $0{,}5$, $U=-0{,}75$. $M'$ da $-1$ con probabilidad $3/4$ y $4$ con $1/4$: media $0{,}25$, desviación $\sqrt{4{,}6875}=2{,}165$, $U=-0{,}83$. Ahora $L'\succ M'$: el orden se invirtió, contra la independencia.

**Ejercicio 1.7** ★★★. Sea $v$ creciente y cóncava y $X$ la riqueza. Demuestra que si $Y=X+Z$ con $E[Z\mid X]=0$, entonces $E[v(Y)]\le E[v(X)]$: añadir ruido de media cero nunca mejora.

**Pista.** Condiciona en $X$ y aplica Jensen a la distribución condicional.

**Solución.** $E[v(X+Z)\mid X]\le v\bigl(E[X+Z\mid X]\bigr)=v(X)$ por [Teorema 1.12](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html#tr01-jensen) aplicada a la ley condicional de $Z$. La [esperanza total](https://aaramirez.github.io/mate-probabilidades-avanzadas/04-esperanza-condicional.html) da $E[v(Y)]=E\bigl[E[v(X+Z)\mid X]\bigr]\le E[v(X)]$. Con $X=50\,000-\pi$ y $Z$ un riesgo de media cero, muestra por qué se paga por quitar riesgo.

**Ejercicio 1.8** ★★★. En la demostración de [Proposición 1.5](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html#tr01-feller), explica por qué no basta con la varianza del pago **sin** truncar y por qué el truncamiento en $b=n\log_2 n$ es del tamaño correcto: ¿qué pasaría con $b=n$?

**Pista.** Calcula $P(S_n\ne T_n)$ con $b=n$.

**Solución.** La varianza sin truncar es infinita: $E[X^2]=\sum 2^k=\infty$, así que no hay Chebyshev directo. Con $b=n$, $P(S_n\ne T_n)\le nP(X>n)$ es del orden de 1: no tiende a cero, porque en $n$ juegos es probable que alguno supere $n$. Con $b=n\log_2 n$ se anula y la varianza $2nb$ todavía es pequeña frente a $(n\log_2 n)^2$.

## Con la IA

### Prompt para la IA: Interrogame sobre mi aversión al riesgo

```
Quiero estimar mi función de utilidad entre dos montos que yo elija. Pregúntame, de una en una, si prefiero un monto seguro o una lotería 50/50, usando bisección para acotar el equivalente cierto de los puntos 0,5; 0,25 y 0,75. Después haz una pregunta de control con los puntos 0,25 y 0,75. Muestra los puntos, dime si la curva es cóncava y si mis respuestas fueron coherentes, sin recomendarme nada sobre dinero real.
```

## La idea clave

El criterio del valor esperado no explica el seguro y, con San Petersburgo, da respuestas absurdas. Con cuatro axiomas sobre cómo se ordenan las loterías, existe una función $v$ tal que se elige la mayor $E[v]$, única salvo escala y origen; se puede medir preguntando equivalentes ciertos. Si $v$ es cóncava, la desigualdad de Jensen garantiza que se prefiere la media segura a la apuesta: eso crea el espacio para que alguien venda un seguro por más que la pérdida esperada.

*Una persona con utilidad cóncava prefiere un monto seguro a una apuesta con la misma media.*

## Pruébate

### Pruébate

- **¿Qué diferencia hay entre riesgo e incertidumbre en sentido de Knight?**
  Respuesta: En el riesgo se conocen las probabilidades; en la incertidumbre no hay probabilidades defendibles.
- **¿Por qué la esperanza del juego de San Petersburgo es infinita?**
  Respuesta: Cada posible resultado aporta $2^k\cdot2^{-k}=1$, y hay infinitos.
- **¿Qué dice el axioma de independencia?**
  Respuesta: Que mezclar dos loterías con una misma tercera no cambia cuál se prefiere.
- **¿En qué se diferencian $v$ y $2v+7$?**
  Respuesta: En nada: representan la misma preferencia.
- **¿Qué es el equivalente cierto?**
  Respuesta: El monto seguro que la persona considera tan bueno como la lotería.
- **¿Qué dice Jensen para $v$ cóncava?**
  Respuesta: Que $E[v(X)]\le v(E[X])$.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la teoría prospectiva y en qué se aparta de la utilidad esperada?
   Pista: busca «prospect theory Kahneman Tversky 1979».
2. ¿Qué es la paradoja de Ellsberg y qué tiene que ver con la incertidumbre de Knight?
   Pista: busca «Ellsberg paradox ambiguity aversion».
3. ¿Qué relación tiene el criterio de Kelly con la utilidad logarítmica?
   Pista: busca «Kelly criterion logarithmic utility».
4. ¿Qué pasa con el teorema de la utilidad esperada si los premios son un continuo?
   Pista: busca «mixture space theorem Herstein Milnor».

## Para saber más

### Para saber más

- [St. Petersburg paradox (Stanford Encyclopedia of Philosophy)](https://plato.stanford.edu/entries/paradox-stpetersburg/) · la historia, las respuestas y la discusión moderna, en inglés
- [Von Neumann–Morgenstern utility theorem (Wikipedia)](https://en.wikipedia.org/wiki/Von_Neumann%E2%80%93Morgenstern_utility_theorem) · el enunciado y los axiomas, con variantes
- [Allais paradox (Wikipedia)](https://en.wikipedia.org/wiki/Allais_paradox) · las dos parejas y las explicaciones propuestas
- [Jensen's inequality (Wikipedia)](https://en.wikipedia.org/wiki/Jensen%27s_inequality) · la forma general de la desigualdad
- [Modern Actuarial Risk Theory, de Kaas, Goovaerts, Dhaene y Denuit](https://openlibrary.org/search?q=Modern+Actuarial+Risk+Theory) · libro de referencia que trata la utilidad y el seguro en su primer capítulo (de pago; aquí solo se cita)
