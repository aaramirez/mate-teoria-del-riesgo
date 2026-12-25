---
titulo: "La solvencia del asegurador y la retención óptima"
curso: "Teoría del riesgo"
posicion: "Capítulo 12 de 20"
url: https://aaramirez.github.io/mate-teoria-del-riesgo/12-solvencia-y-retencion.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# La solvencia del asegurador y la retención óptima

*Con 20 000 dólares de capital, la cartera de autos de Mutual Ejemplo no puede pagar el año en 6 de cada 1 000 casos; para bajar a 5 de cada 1 000 le faltan 1 200. El capítulo calcula esa probabilidad, muestra cómo la mueven el capital, la prima y la retención, resuelve el problema de De Finetti de cuánto retener en cada línea y compara el precio de tener más capital con el de comprar reaseguro. Los datos son ficticios.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-teoria-del-riesgo/12-solvencia-y-retencion.html.

El material de Matemática está en proceso de curado: puede tener errores.

El [capítulo 11](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html) mostró qué hace cada reaseguro con la distribución de las pérdidas. Falta decidir **cuánto** ceder. La respuesta depende de una pregunta previa: con qué probabilidad puede la aseguradora quedarse sin dinero en el año, y qué probabilidad está dispuesta a tolerar.

**Observación 12.1** (El caso de Mutual Ejemplo). **Mutual Ejemplo** es una mutual ficticia de 500 vehículos; **Belisario Montilla**, su actuario. La cartera de autos espera 75 000 de pérdidas con desviación 12 990, cobra 90 000 (recargo $\theta=0{,}20$) y tiene 20 000 de capital. La mutual tiene además hogar (30 000 de media, 18 000 de desviación, recargo 0,35) y accidentes personales (20 000, 8 000, 0,25). **Reaseguros Ejemplo** vende el reaseguro.

> **Imagínalo así.** Quien vive con un sueldo fijo y gastos que varían guarda un colchón para los meses malos. Para no pasar apuros puede agrandar el colchón, ganar más, o pedir a alguien que cargue con los gastos grandes a cambio de una cuota. Los tres caminos tienen precio, y elegir es comparar.

## Solvencia en un período: capital, prima y probabilidad de insuficiencia

En un año, la aseguradora empieza con capital $u$, cobra la prima $P$, paga las pérdidas $S$ y termina con

$$
U_1=u+P-S .\tag{12.1}
$$

**Definición 12.2** (probabilidad de insuficiencia). La **probabilidad de insuficiencia** (*probability of insolvency*) en un período es $\varepsilon(u,P)=P(U_1<0)=P(S>u+P)$. El capital **requerido** al nivel $\varepsilon^*$ es el menor $u$ con $\varepsilon(u,P)\le\varepsilon^*$.

Como $\varepsilon(u,P)=P(S>u+P)$, el capital requerido es $\operatorname{VaR}_{1-\varepsilon^*}(S)-P$, donde VaR (*Value-at-Risk*, valor en riesgo) es el cuantil de la pérdida; el [capítulo 18](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html) lo estudia. La norma europea Solvencia II exige, para su capital, un nivel de 99,5 % en un año, y este capítulo usa $\varepsilon^*=0{,}005$.

*Diagrama: **El balance de un período.** Capital y prima entran, las pérdidas salen; hay insuficiencia cuando las pérdidas superan la suma.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/12-solvencia-y-retencion.html#12-diagrama-1))

Con la distribución exacta de la cartera (Panjer, malla de 50 dólares):

| capital $u$ | $P(S>u+90\,000)$ | aproximación normal |
|---|---|---|
| 0 | 12,59 % | 12,41 % |
| 10 000 | 3,31 % | 2,71 % |
| 20 000 | 0,62 % | 0,35 % |
| 21 200 | 0,50 % | 0,27 % |

El capital requerido al 0,5 % es $111\,200-90\,000=21\,200$: faltan 1 200. La aproximación normal pide solo 18 461, porque ignora que la cola derecha de $S$ es más pesada que la normal. Esta subestimación es el riesgo de usar fórmulas cómodas en el extremo.

*Diagrama: **La parte de la cola que decide.** La distribución exacta del año, con sombreada la región que supera $u+P=110\,000$: es el 0,62 %.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/12-solvencia-y-retencion.html#12-diagrama-2))

**Proposición 12.3** (capital requerido con pérdidas normales). Si $S$ es normal de media $\mu$ y desviación $\sigma$ y la prima es $(1+\theta)\mu$, el capital requerido es $u^*=z\sigma-\theta\mu$, con $z=\Phi^{-1}(1-\varepsilon^*)$ y $\Phi$ la distribución normal estándar.

**Demostración · [Proposición 12.3](https://aaramirez.github.io/mate-teoria-del-riesgo/12-solvencia-y-retencion.html#tr12-capital-normal).** $P(S>u+(1+\theta)\mu)=P\bigl(Z>(u+\theta\mu)/\sigma\bigr)$ con $Z$ normal estándar. La condición $\le\varepsilon^*$ es $(u+\theta\mu)/\sigma\ge z$. $\blacksquare$

∎

El capital requerido crece con la variabilidad ($z\sigma$) y baja con la ganancia esperada ($\theta\mu$). Aumentar la prima también lo reduce: con $u=20\,000$ bastaría un recargo de $0{,}216$ en lugar de $0{,}20$. Pero la prima la fija además el mercado.

*Diagrama: **La probabilidad de insuficiencia según el capital.** En escala logarítmica: la curva exacta queda siempre por encima de la normal en la cola.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/12-solvencia-y-retencion.html#12-diagrama-3))

> **Laboratorio interactivo: Insuficiencia en un período: mueve capital y prima y mira la parte de la cola de la pérdida que supera ambos**
>
> Arranca con la cartera base: capital 20 000 y recargo 20 %, probabilidad exacta 0,62 %. Mueve el capital y el recargo y lee la exacta y la normal. ¿Cuánto capital hace falta para bajar al 0,5 %? ¿Y al 0,1 %?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/12-solvencia-y-retencion.html#12-lab-1

## Relaciones entre reaseguro, utilidad y solvencia

El reaseguro cambia dos cosas a la vez: cede riesgo y cede ganancia esperada. Un criterio de [utilidad](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html) dice cuánto riesgo vale la pena cambiar por ganancia; una restricción de solvencia dice cuánto riesgo está **prohibido**.

**Proposición 12.4** (cuota parte óptima con utilidad exponencial). Sea $S$ normal de media $\mu$ y desviación $\sigma$, con recargo propio $\theta$ y de la reaseguradora $\theta_R$, y la cedente retiene una fracción $\alpha$ de una cuota parte cuya prima cedida es $(1+\theta_R)(1-\alpha)\mu$. Con utilidad $-e^{-aw}$, el equivalente cierto de la riqueza final es

$$
CE(\alpha)=u+(\theta-\theta_R)\mu+\theta_R\mu\,\alpha-\tfrac a2\sigma^2\alpha^2,\tag{12.2}
$$

y se maximiza en $\alpha^*=\min\bigl(1,\;\theta_R\mu/(a\sigma^2)\bigr)$.

**Demostración · [Proposición 12.4](https://aaramirez.github.io/mate-teoria-del-riesgo/12-solvencia-y-retencion.html#tr12-utilidad).** La riqueza final es $W=u+(1+\theta)\mu-(1+\theta_R)(1-\alpha)\mu-\alpha S$, normal de media $u+(\theta-\theta_R)\mu+\theta_R\mu\alpha$ y varianza $\alpha^2\sigma^2$. Para $W$ normal, $E[-e^{-aW}]=-e^{-a E W+a^2\operatorname{Var}W/2}$, así que el equivalente cierto, el valor seguro con la misma utilidad, es $E W-\frac a2\operatorname{Var}W$: eso es [(12.2)](https://aaramirez.github.io/mate-teoria-del-riesgo/12-solvencia-y-retencion.html#eq:tr12-ce). Es una parábola cóncava en $\alpha$ con vértice en $\theta_R\mu/(a\sigma^2)$, y si cae a la derecha de 1 el máximo en $[0,1]$ es 1. $\blacksquare$

∎

Dos lecturas. Primera: lo óptimo es retener en proporción a la **ganancia que se sacrifica al ceder** ($\theta_R\mu$) sobre la **varianza** ($\sigma^2$), la misma razón que aparecerá en De Finetti. Segunda: cuanto más aversa es la aseguradora (más grande $a$), más cede. La utilidad no menciona el capital: quien decide por utilidad puede quedar con una probabilidad de insuficiencia mayor que la permitida, y entonces la restricción manda.

*Diagrama: **El equivalente cierto según la fracción retenida.** Para tres aversiones, con $\theta_R=0{,}20$: el máximo se mueve a la izquierda al crecer $a$.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/12-solvencia-y-retencion.html#12-diagrama-5))

> **Laboratorio interactivo: Mueve el capital inicial y la retención y mira la probabilidad de insolvencia en la superficie que forman**
>
> Un exceso de pérdida (XL, *excess of loss*) por siniestro sobre la cartera base: el eje horizontal es el capital y el vertical la prioridad $M$. El color es la probabilidad de insuficiencia; la línea marca el 0,5 %. Arranca con un recargo de la reaseguradora de 0,20; muévelo también. ¿Retener menos siempre baja el riesgo?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/12-solvencia-y-retencion.html#12-lab-2

## El problema de los plenos óptimos de retención de De Finetti

En 1940 Bruno de Finetti planteó el problema para una aseguradora con varias líneas independientes, en el artículo «Il problema dei pieni» (*El problema de los plenos*). Usó la media y la varianza del beneficio, doce años antes de la teoría de carteras de Markowitz.

**Definición 12.5** (el problema de De Finetti). Líneas $i=1,\dots,n$ independientes, con pérdidas $S_i$ de media $\mu_i$, varianza $\sigma_i^2$ y recargo $\theta_i>0$. De cada línea se retiene una fracción $a_i\in[0,1]$ en cuota parte en las **condiciones originales** (la reaseguradora recibe la misma fracción de la prima). La ganancia esperada retenida es $\sum a_ig_i$ con $g_i=\theta_i\mu_i$, y la varianza retenida, $\sum a_i^2\sigma_i^2$. Se busca, para cada ganancia $G\in[0,\sum g_i]$, el vector $a$ de **menor varianza**.

Con las tres líneas de la mutual, $g=(15\,000,\;10\,500,\;5\,000)$.

**Teorema 12.6** (de De Finetti). La solución única es

$$
a_i=\min\Bigl(1,\;\lambda\,\frac{g_i}{\sigma_i^2}\Bigr),\tag{12.3}
$$

donde $\lambda\ge0$ se elige para que $\sum a_ig_i=G$.

**Demostración · [Teorema 12.6](https://aaramirez.github.io/mate-teoria-del-riesgo/12-solvencia-y-retencion.html#tr12-dft).** La función $G(\lambda)=\sum g_i\min(1,\lambda g_i/\sigma_i^2)$ es continua, va de $0$ a $\sum g_i$ y crece estrictamente hasta que todas las líneas llegan a 1; así que para cada $G$ existe $\lambda$ y el vector $a$ es único. Sea $b$ cualquier otro vector admisible, con $\sum b_ig_i=G$ y $0\le b_i\le1$. Entonces

$$
\sum\sigma_i^2b_i^2-\sum\sigma_i^2a_i^2=\sum\sigma_i^2(b_i-a_i)^2+2\sum\sigma_i^2a_i(b_i-a_i).
$$

Para el segundo término, término a término: si $a_i<1$, por [(12.3)](https://aaramirez.github.io/mate-teoria-del-riesgo/12-solvencia-y-retencion.html#eq:tr12-dft) $\sigma_i^2a_i=\lambda g_i$. Si $a_i=1$, entonces $\lambda g_i\ge\sigma_i^2$ y $b_i-a_i\le0$, así que $\sigma_i^2a_i(b_i-a_i)=\sigma_i^2(b_i-a_i)\ge\lambda g_i(b_i-a_i)$. En los dos casos,

$$
\sum\sigma_i^2a_i(b_i-a_i)\ge\lambda\sum g_i(b_i-a_i)=\lambda(G-G)=0 .
$$

Luego $\sum\sigma_i^2b_i^2\ge\sum\sigma_i^2a_i^2+\sum\sigma_i^2(b_i-a_i)^2$, con igualdad solo si $b=a$. $\blacksquare$

∎

La regla: **retén cada línea en proporción a su ganancia esperada sobre su varianza**, y no más del 100 %. El tamaño absoluto de la línea no cuenta por sí solo.

| línea | $g_i$ | $\sigma_i$ | $g_i/\sigma_i^2$ | $\lambda$ en que llega al 100 % |
|---|---|---|---|---|
| auto | 15 000 | 12 990 | $8{,}89\cdot10^{-5}$ | 11 250 |
| hogar | 10 500 | 18 000 | $3{,}24\cdot10^{-5}$ | 30 857 |
| accidentes | 5 000 | 8 000 | $7{,}81\cdot10^{-5}$ | 12 800 |

Hogar tiene el recargo más alto y aun así es la línea que menos se retiene: su varianza pesa más que su ganancia.

*Diagrama: **Las retenciones según $\lambda$.** Cada línea crece como $\lambda g_i/\sigma_i^2$ hasta el 100 %. Auto satura primero, hogar al final.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/12-solvencia-y-retencion.html#12-diagrama-7))

*Diagrama: **El algoritmo de De Finetti.** Calcular las razones, fijar el objetivo, buscar $\lambda$ por bisección y recortar al 100 %.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/12-solvencia-y-retencion.html#12-diagrama-8))

> **Laboratorio interactivo: Plenos de De Finetti: mueve el recargo y la varianza de cada línea y mira la retención óptima de cada una**
>
> Arranca con las tres líneas y un capital de 5 000: retenciones de 27 %, 10 % y 24 %. Sube el recargo o la desviación de una línea y mira quién gana y quién pierde retención. ¿Por qué cambian también las otras?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/12-solvencia-y-retencion.html#12-lab-3

## Retención óptima por línea de seguro con restricción de solvencia

El teorema fija la forma de la retención; falta elegir $G$. Se quiere la **mayor ganancia** cuya probabilidad de insuficiencia no pase de $\varepsilon^*$. Con pérdida total normal y prima retenida $\sum a_i(1+\theta_i)\mu_i$, la condición es

$$
z\sqrt{\textstyle\sum a_i^2\sigma_i^2}\le u+\sum a_ig_i .\tag{12.4}
$$

*Diagrama: **La frontera y la restricción.** La desviación mínima para cada ganancia, con la recta $\sigma=(u+G)/z$ de cada capital. El óptimo está donde la recta corta la frontera. Los dos círculos blancos marcan dónde auto y accidentes llegan al 100 %.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/12-solvencia-y-retencion.html#12-diagrama-6))

**Teorema 12.7** (retención óptima bajo restricción de solvencia). Sea $\sigma^*(G)$ la desviación mínima del [Teorema 12.6](https://aaramirez.github.io/mate-teoria-del-riesgo/12-solvencia-y-retencion.html#tr12-dft) y $u\ge0$. La ganancia máxima cumpliendo [(12.4)](https://aaramirez.github.io/mate-teoria-del-riesgo/12-solvencia-y-retencion.html#eq:tr12-restriccion) es el mayor $G^*\in[0,\sum g_i]$ con $z\sigma^*(G^*)-G^*\le u$, y se alcanza con las retenciones de De Finetti de $G^*$.

**Demostración · [Teorema 12.7](https://aaramirez.github.io/mate-teoria-del-riesgo/12-solvencia-y-retencion.html#tr12-solvencia).** Para cualquier $b$ admisible con ganancia $G$, $\sqrt{\sum b_i^2\sigma_i^2}\ge\sigma^*(G)$; si $b$ cumple la restricción, también la cumple $a(G)$. Así basta buscar en la frontera. La función $\sigma^*$ es convexa: dados $G_1,G_2$ y $t\in[0,1]$, el vector $b=ta(G_1)+(1-t)a(G_2)$ es admisible con ganancia $tG_1+(1-t)G_2$, y la desviación es una norma ponderada, convexa, así que $\sigma^*(tG_1+(1-t)G_2)\le t\sigma^*(G_1)+(1-t)\sigma^*(G_2)$. Por tanto $h(G)=z\sigma^*(G)-G$ es convexa, con $h(0)=0$. El conjunto $\{h\le u\}$, con $u\ge0$, es un intervalo que empieza en 0, y su extremo derecho $G^*$ es la mayor ganancia factible. $\blacksquare$

∎

Con $\varepsilon^*=0{,}005$ ($z=2{,}5758$):

| capital $u$ | $\lambda$ | auto | hogar | accidentes | ganancia | desviación |
|---|---|---|---|---|---|---|
| 2 000 | 1 222 | 0,109 | 0,040 | 0,095 | 2 523 | 1 756 |
| 5 000 | 3 055 | 0,272 | 0,099 | 0,239 | 6 307 | 4 389 |
| 10 000 | 6 110 | 0,543 | 0,198 | 0,477 | 12 613 | 8 779 |
| 20 000 | 14 503 | 1 | 0,470 | 1 | 24 935 | 17 445 |
| 25 000 | 23 749 | 1 | 0,770 | 1 | 28 081 | 20 607 |

Sin reaseguro la desviación es 23 596 y la ganancia 30 500, y la probabilidad normal con $u=20\,000$ es 1,62 %: hace falta un capital de $z\cdot23\,596-30\,500=30\,278$ para no ceder nada.

**Ejemplo 12.8** (ceder lo mismo en todas las líneas). Con $u=5\,000$, retener el mismo porcentaje en las tres líneas permite $16{,}5\,\%$ y una ganancia de 5 037; De Finetti da 6 307, un 25 % más, con la misma probabilidad de insuficiencia. Cuidar las líneas por separado vale dinero.

La cuenta usa la normal, que para hogar (desviación del 60 % de la media) es una aproximación gruesa; en la práctica se verifica con la distribución agregada de cada línea (capítulo 7). Además supone líneas independientes: una granizada que golpee autos y casas la rompe, y entonces entra la correlación (cap. [20](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html)).

### Práctica (en la terminal): Resuelve con `scipy.optimize.minimize` las retenciones de tres líneas que maximizan la ganancia esperada con una probabilidad de insolvencia fija

Trabajas en la carpeta `riesgo` del [cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html), con su entorno virtual activado; si llegas directo, créala como dice el cap. 1.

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

1. Guarda este programa como `retenciones.py`.

```
"""Cap. 12: retenciones de tres líneas con restricción de solvencia (normal).
Uso: python retenciones.py   (en la carpeta riesgo; escribe retenciones.png)"""
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import minimize
from scipy.stats import norm

from tr import LAMBDA, EX2, MEDIA_X

lineas = ["auto", "hogar", "accidentes"]
media = np.array([LAMBDA * MEDIA_X, 30_000, 20_000])
desv = np.array([np.sqrt(LAMBDA * EX2), 18_000, 8_000])
CAPITAL, EPS = 5_000, 0.005
z = norm.isf(EPS)

def optimo(recargo):
    g = recargo * media                                     # ganancia esperada de cada línea
    holgura = {"type": "ineq",                              # >= 0 cuando se cumple la solvencia
               "fun": lambda a: (CAPITAL + a @ g - z * np.sqrt(np.sum((a * desv) ** 2))) / 1e4}
    res = minimize(lambda a: -(a @ g) / 1e4, x0=[0.5] * 3, bounds=[(0, 1)] * 3,
                   constraints=[holgura], method="SLSQP", options={"ftol": 1e-12})
    assert res.success, res.message
    a = res.x
    p = norm.sf((CAPITAL + a @ g) / np.sqrt(np.sum((a * desv) ** 2)))
    return a, a @ g, p

recargos = np.array([0.20, 0.35, 0.25])
a, gan, p = optimo(recargos)
print("retenciones:", {n: round(float(v), 4) for n, v in zip(lineas, a)})
print(f"ganancia esperada {gan:.0f}, probabilidad de insolvencia {p:.4f}")

hogar = np.linspace(0.20, 0.80, 13)
curvas = []
print(f"\n{'recargo hogar':>14}{'auto':>8}{'hogar':>8}{'accid.':>8}")
for t in hogar:
    a, _, _ = optimo(np.array([0.20, t, 0.25]))
    curvas.append(a)
    print(f"{t:>14.2f}" + "".join(f"{v:>8.3f}" for v in a))

plt.plot(hogar, curvas, marker="o")
plt.legend(lineas)
plt.xlabel("recargo de hogar")
plt.ylabel("fracción retenida óptima")
plt.tight_layout()
plt.savefig("retenciones.png", dpi=120)
plt.show()
```

2. Córrelo. El método que usa es SLSQP (*Sequential Least Squares Programming*, programación secuencial por mínimos cuadrados).

```
# Windows
python retenciones.py

# macOS y Linux
python3 retenciones.py
```

**Qué observar:** con los recargos del curso salen 0,2716; 0,0990 y 0,2387, con una ganancia esperada de 6 307 y probabilidad 0,0050, igual que en el [Teorema 12.7](https://aaramirez.github.io/mate-teoria-del-riesgo/12-solvencia-y-retencion.html#tr12-solvencia). En la tabla, la retención de **hogar crece con su recargo**: 0,056 con 0,20, 0,099 con 0,35, 0,182 con 0,60 y 0,281 con 0,80. Auto y accidentes suben un poco sin que cambie su recargo: la ganancia extra de hogar paga más riesgo en todas, con la misma restricción.

## Cambio de capital frente a compra de reaseguro

Para cumplir un objetivo de solvencia hay dos caminos: **poner más capital**, que cuesta lo que ese dinero rendiría en otra parte, o **comprar reaseguro**, que cuesta el recargo de la reaseguradora. La comparación es de precio por unidad de capital que deja de hacer falta.

**Proposición 12.9** (el precio del capital que libera una cuota parte). Sea $q$ el cuantil $1-\varepsilon^*$ de $S$, $\mu=E[S]$, y la cedente retiene $\alpha S$ con una reaseguradora que cobra $(1+\theta_R)(1-\alpha)\mu$. El capital requerido es

$$
u(\alpha)=\alpha q+(1+\theta_R)(1-\alpha)\mu-P,\tag{12.5}
$$

lineal en $\alpha$. Si $q>(1+\theta_R)\mu$, cada unidad cedida libera $q-(1+\theta_R)\mu$ de capital a un costo esperado de $\theta_R\mu$; ceder es más barato que aportar capital de costo $k$ cuando $\theta_R\mu\,/\,\bigl(q-(1+\theta_R)\mu\bigr)<k$.

**Demostración · [Proposición 12.9](https://aaramirez.github.io/mate-teoria-del-riesgo/12-solvencia-y-retencion.html#tr12-cp).** La insuficiencia es $\alpha S>u+P-(1+\theta_R)(1-\alpha)\mu$, o sea $S>(u+P-(1+\theta_R)(1-\alpha)\mu)/\alpha$. Como el cuantil de $\alpha S$ es $\alpha q$, el menor $u$ es el de [(12.5)](https://aaramirez.github.io/mate-teoria-del-riesgo/12-solvencia-y-retencion.html#eq:tr12-cp). La derivada respecto de $\alpha$ es $q-(1+\theta_R)\mu$, y el costo esperado de ceder una fracción $1-\alpha$ es $\theta_R\mu(1-\alpha)$. $\blacksquare$

∎

Con la cartera de autos, $q=111\,200$. El recargo de la reaseguradora es un supuesto que cambia de un ejemplo a otro: el [cap. 11](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html) usó 0,25, la superficie y el equivalente cierto de este capítulo usan 0,20 y aquí se toma $\theta_R=0{,}30$, más que el de la mutual. Con él, cada unidad cedida libera $13\,700$ y cuesta $22\,500$: **1,64 dólares al año por cada dólar de capital liberado**, mucho más caro que cualquier capital. Los contratos no proporcionales cambian el cuadro, porque cortan justo la cola que fija el capital.

Con un reasegurador que cobra la pérdida esperada más un recargo, y capital a $k=6\,\%$ anual (otro supuesto: es lo que le cuesta a la mutual su propio capital, no la tasa que Solvencia II fija para el margen de riesgo del [cap. 10](https://aaramirez.github.io/mate-teoria-del-riesgo/10-reservas-estocasticas.html), 4,75 %, antes 6 %), las opciones para pasar de 20 000 al nivel de 99,5 % son estas. La columna «sobre desviación» usa la prima $E[Z]+0{,}30\,\operatorname{sd}(Z)$, que encarece las colas:

| opción para cubrir 1 200 | costo anual, recargo 0,30 sobre la media | costo anual, sobre desviación |
|---|---|---|
| más capital (6 % de 1 200) | 72 | 72 |
| cuota parte ($\alpha$ de 0,912 o 0,963) | 1 971 | 145 |
| XL por siniestro, el mayor $M$ que alcanza (4 000 o 3 950) | 398 | 465 |
| *stop loss*, la mayor prioridad que alcanza (cerca de 110 000) | 10 | 169 |

El ganador cambia con la forma de cobrar. Con la prima sobre la media, el *stop loss* de cola parece casi gratis; con la prima sobre la desviación, para cubrir **los 1 200 que faltan** gana el capital propio. Esto último no es general: con la misma prima sobre la desviación, un *stop loss* con $d=100\,000$ costaría 437 al año y liberaría 10 566 de capital, un 4,1 %, menos que el 6 %. La respuesta depende de cómo cobra la reaseguradora y de cuánto capital se quiere liberar, así que ninguna vale sin la cotización real.

*Diagrama: **Capital liberado contra costo anual.** Cada punto es una retención; la recta es el costo del capital. Debajo de la recta conviene reasegurar.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/12-solvencia-y-retencion.html#12-diagrama-10))

*Diagrama: **La superficie de la insuficiencia.** Capital en horizontal y prioridad del XL en vertical. La curva es el nivel 0,5 %, con un recargo de la reaseguradora de 0,20.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/12-solvencia-y-retencion.html#12-diagrama-4))

*Diagrama: **La restricción con dos líneas.** Auto y accidentes: las elipses son desviaciones iguales, las rectas son ganancias iguales y la curva es el conjunto que cumple la solvencia con 5 000 de capital. El óptimo es el punto de la curva con la recta más alta.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/12-solvencia-y-retencion.html#12-diagrama-9))

> **Laboratorio interactivo: Capital o reaseguro: compara el costo de bajar la probabilidad de insolvencia con capital propio y con reaseguro**
>
> Elige el contrato, el recargo de la reaseguradora, la forma de cobrar y el costo del capital. El laboratorio calcula el capital que el contrato deja de exigir, su precio y si conviene. Con el *stop loss* de prioridad 100 000, cobrado sobre la desviación, ¿desde qué costo de capital conviene?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/12-solvencia-y-retencion.html#12-lab-4

> **En la práctica.** En Solvencia II, el capital de solvencia obligatorio (SCR, *Solvency Capital Requirement*) corresponde al valor en riesgo de los fondos propios a un nivel de confianza del 99,5 % en un año (artículo 101 de la Directiva 2009/138/CE). El reaseguro reduce ese capital a través de la distribución retenida, con las condiciones que la norma impone para reconocer la mitigación del riesgo. El [capítulo 20](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html) suma los riesgos.

## Ejercicios

**Ejercicio 12.1** ★☆☆. Calcula con la normal el capital requerido al 1 % ($z=2{,}3263$) para la cartera de autos y compáralo con el exacto de 17 350.

**Pista.** [Proposición 12.3](https://aaramirez.github.io/mate-teoria-del-riesgo/12-solvencia-y-retencion.html#tr12-capital-normal).

**Solución.** $u=2{,}3263\cdot12\,990-15\,000=15\,220$, unos 2 130 menos que el exacto.

**Ejercicio 12.2** ★☆☆. Comprueba las razones $g_i/\sigma_i^2$ de las tres líneas y ordena las líneas de mayor a menor retención.

**Pista.** $g_i=\theta_i\mu_i$.

**Solución.** $15\,000/12\,990^2=8{,}89\cdot10^{-5}$, $10\,500/18\,000^2=3{,}24\cdot10^{-5}$ y $5\,000/8\,000^2=7{,}81\cdot10^{-5}$. Auto, accidentes, hogar.

**Ejercicio 12.3** ★★☆. Verifica que con $u=20\,000$ las retenciones $(1;\,0{,}470;\,1)$ cumplen [(12.4)](https://aaramirez.github.io/mate-teoria-del-riesgo/12-solvencia-y-retencion.html#eq:tr12-restriccion) con igualdad.

**Pista.** La desviación retenida es 17 445.

**Solución.** Ganancia $15\,000+0{,}470\cdot10\,500+5\,000=24\,935$. $z\cdot17\,445=44\,935=20\,000+24\,935$.

**Ejercicio 12.4** ★★☆. ¿Qué capital hace innecesario ceder, y con qué $\lambda$ se alcanza?

**Pista.** Retener todo exige $u\ge z\sigma-\sum g_i$.

**Solución.** $\sigma=23\,596$ y $\sum g_i=30\,500$, así que $u\ge2{,}5758\cdot23\,596-30\,500=30\,278$. Se alcanza cuando las tres líneas están al 100 %: $\lambda\ge30\,857$.

**Ejercicio 12.5** ★★☆. Demuestra que, si ninguna línea llega al 100 %, el óptimo con solvencia es $a_i=c\,g_i/\sigma_i^2$ con $c=u/\bigl(\sqrt Q\,(z-\sqrt Q)\bigr)$, $Q=\sum g_i^2/\sigma_i^2$. ¿Qué pasa si $z\le\sqrt Q$?

**Pista.** Sustituye $a_i=cg_i/\sigma_i^2$ en [(12.4)](https://aaramirez.github.io/mate-teoria-del-riesgo/12-solvencia-y-retencion.html#eq:tr12-restriccion) con igualdad.

**Solución.** $\sum a_ig_i=cQ$ y $\sum a_i^2\sigma_i^2=c^2Q$. La restricción es $zc\sqrt Q=u+cQ$, de donde $c=u/(z\sqrt Q-Q)$, que es la fórmula. Con las tres líneas $Q=2{,}064$, $\sqrt Q=1{,}437<z$ y $c=5\,000/1{,}637=3\,055$. Si $z\le\sqrt Q$, entonces $zc\sqrt Q\le u+cQ$ para todo $c\ge0$: **mientras ninguna línea llegue al 100 %**, la restricción no se activa. Pero cuando una satura deja de crecer su ganancia y hay que volver a comprobar la restricción con las restantes. Por ejemplo, con $u=0$, una línea con $g_1=100$ y $\sigma_1=10$ y otra con $g_2=1$ y $\sigma_2=1\,000$ dan $\sqrt Q=10>z$; la primera satura enseguida, y retener además la segunda entera daría $z\sigma=2\,576$ frente a una ganancia de 101: no se puede.

**Ejercicio 12.6** ★★★. Para $n$ pólizas iguales e independientes de ganancia $\theta\mu_1$ y desviación $\sigma_1$ por póliza, el capital normal es $u(n)=z\sigma_1\sqrt n-\theta\mu_1 n$. Demuestra que tiene un máximo y calcúlalo para la cartera base ($\mu_1=150$, $\sigma_1=580{,}9$).

**Pista.** Deriva respecto de $n$.

**Solución.** $u'(n)=z\sigma_1/(2\sqrt n)-\theta\mu_1=0$ da $n^*=\bigl(z\sigma_1/(2\theta\mu_1)\bigr)^2$, y $u''<0$: es un máximo. Con $z=2{,}5758$: $n^*=(2{,}5758\cdot580{,}9/60)^2=622$ pólizas, y $u(n^*)=\theta\mu_1n^*=30\cdot622=18\,660$. Con más pólizas, el capital requerido **baja** y llega a cero cerca de $n=4n^*$.

**Ejercicio 12.7** ★★☆. Con la cuota parte y $\theta_R=0{,}20$, calcula el costo por unidad de capital liberado y decide con $k=6\,\%$.

**Pista.** [Proposición 12.9](https://aaramirez.github.io/mate-teoria-del-riesgo/12-solvencia-y-retencion.html#tr12-cp) con $q=111\,200$ y $\mu=75\,000$.

**Solución.** $q-1{,}2\mu=21\,200$ y $\theta_R\mu=15\,000$: $15\,000/21\,200=0{,}708$, mucho mayor que $0{,}06$: conviene capital.

**Ejercicio 12.8** ★★★. Si las líneas tienen matriz de covarianzas $\Sigma$ definida positiva y ninguna retención llega a 0 ni a 1, demuestra que la solución de menor varianza con ganancia $G$ es $a=\lambda\,\Sigma^{-1}g$.

**Pista.** Minimiza $a^\top\Sigma a-2\lambda(g^\top a-G)$.

**Solución.** El problema es convexo, así que basta anular el gradiente del lagrangiano: $2\Sigma a-2\lambda g=0$, o sea $a=\lambda\Sigma^{-1}g$, con $\lambda=G/(g^\top\Sigma^{-1}g)$ para cumplir $g^\top a=G$. Con $\Sigma$ diagonal se recupera [(12.3)](https://aaramirez.github.io/mate-teoria-del-riesgo/12-solvencia-y-retencion.html#eq:tr12-dft). Con correlaciones, retener una línea cambia lo que conviene en las otras, y las cotas 0 y 1 exigen las condiciones de Karush-Kuhn-Tucker (KKT, *Karush-Kuhn-Tucker conditions*).

## Con la IA

### Prompt para la IA: Revisa mis retenciones

```
Tengo varias líneas de seguro con media, desviación y recargo, un capital y una probabilidad de insuficiencia máxima. Calcula conmigo las retenciones de De Finetti paso a paso: pídeme los datos, dime qué líneas llegan al 100 %, verifica la restricción y avísame si la aproximación normal es mala para alguna línea. No inventes datos.
```

## La idea clave

La insuficiencia en un período es la probabilidad de que las pérdidas superen capital más prima, y el capital requerido es un cuantil menos la prima. La regla de De Finetti retiene cada línea en proporción a su ganancia sobre su varianza, hasta el 100 %, y la solvencia decide cuánto en total. Frente a aportar capital, el reaseguro se compara por el precio de cada dólar de capital que libera, que depende mucho de cómo cobra la reaseguradora.

*Retener más deja más ganancia y más riesgo: la retención óptima equilibra ambos bajo una cota de solvencia.*

## Pruébate

### Pruébate

- **¿Qué es la probabilidad de insuficiencia de un período?**
  Respuesta: $P(S>u+P)$: que las pérdidas superen capital más prima.
- **¿Por qué la normal pide menos capital que la distribución exacta de autos?**
  Respuesta: Porque su cola derecha es más liviana.
- **¿De qué depende la retención de De Finetti?**
  Respuesta: De la ganancia esperada de cada línea dividida por su varianza, con tope en 1.
- **¿Qué fija el valor de $\lambda$?**
  Respuesta: La ganancia objetivo, o la restricción de solvencia.
- **¿Cuándo conviene una cuota parte en lugar de capital?**
  Respuesta: Cuando su costo por unidad de capital liberado es menor que el costo del capital.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es el «margen de riesgo» de Solvencia II y cómo usa el costo del capital?
   Pista: busca «Solvency II risk margin cost of capital».
2. ¿Qué condiciones pone Solvencia II para reconocer el reaseguro como mitigación del riesgo?
   Pista: busca «Solvency II risk mitigation techniques basis risk».
3. ¿Cómo mide una agencia calificadora el capital de una aseguradora?
   Pista: busca «insurer capital adequacy model rating agency».
4. ¿Qué dicen las condiciones de Karush-Kuhn-Tucker (KKT, *Karush-Kuhn-Tucker conditions*) sobre el recorte al 100 %?
   Pista: busca «KKT conditions box constraints».

## Para saber más

### Para saber más

- [Relative reinsurance retention levels (Dickson y Waters, ASTIN Bulletin, copia de la Casualty Actuarial Society)](https://www.casact.org/sites/default/files/database/astin_vol27no2_207.pdf) · el problema de De Finetti revisado con probabilidad de ruina
- [Artículo 101 de la Directiva 2009/138/CE (legislation.gov.uk)](https://www.legislation.gov.uk/eudr/2009/138/article/101) · el cálculo del capital de solvencia obligatorio
- [scipy.optimize.minimize (documentación de SciPy)](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.minimize.html) · el método SLSQP (Sequential Least Squares Programming, programación secuencial por mínimos cuadrados) con restricciones
- [Bruno de Finetti (Wikipedia)](https://en.wikipedia.org/wiki/Bruno_de_Finetti) · el autor del problema de los plenos
