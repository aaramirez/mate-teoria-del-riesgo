---
titulo: "Aversión al riesgo, prima máxima y seguro óptimo"
curso: "Teoría del riesgo"
posicion: "Capítulo 02 de 20"
url: https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Aversión al riesgo, prima máxima y seguro óptimo

*Con utilidad logarítmica, Eloísa Prado acepta pagar hasta 1 260,89 dólares por asegurar una pérdida cuyo promedio es 1 000; con raíz cuadrada, hasta 1 120,67, menos que los 1 200 que cuesta la póliza con recargo del 20 %. El capítulo presenta las familias de utilidad, mide la aversión al riesgo, calcula la prima máxima del asegurado y la mínima del asegurador y demuestra que, a igual prima, el contrato con deducible es el mejor. El caso de la mutual es ficticio.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html.

El material de Matemática está en proceso de curado: puede tener errores.

El [capítulo 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html) dejó una respuesta y una pregunta. La respuesta: una persona con utilidad cóncava paga más que la pérdida esperada por quitarse un riesgo. La pregunta: **cuánto más**, y qué contrato le conviene comprar. Para contestar hacen falta funciones concretas.

> **Imagínalo así.** El mismo golpe no le duele igual a todos. Perder 20 000 dólares es una molestia para quien tiene dos millones y una catástrofe para quien tiene 25 000. Las funciones de utilidad son distintas «curvas de dolor»: dicen cuánto pesa cada dólar perdido según lo que ya se tiene.

**Observación 2.1** (El caso de Mutual Ejemplo). **Mutual Ejemplo** es una mutual pequeña de seguros de automóvil, ficticia, con 500 vehículos de sus socios. **Belisario Montilla** es su actuario y **Eloísa Prado**, socia, asegura su auto: riqueza de 50 000 con el auto, pérdida de 20 000 con probabilidad $0{,}05$ al año. Eloísa decide si se asegura y Belisario propone el precio.

## Funciones de utilidad lineal, exponencial, logarítmica y de potencia fraccionaria

Cuatro familias cubren casi todo lo que se usa en actuaría. Como $v$ solo se fija salvo una transformación afín creciente, cada una es en realidad una clase.

| familia | $v(w)$ | dominio | uso |
|---|---|---|---|
| lineal | $w$ | todo | neutralidad al riesgo: el criterio del valor esperado |
| exponencial | $-e^{-aw}$, $a>0$ | todo | primas que no dependen de la riqueza |
| logarítmica | $\ln w$ | $w>0$ | Bernoulli; aversión que baja con la riqueza |
| potencia fraccionaria | $w^{\gamma}$, $0<\gamma<1$ | $w\ge0$ | la raíz cuadrada es $\gamma=\tfrac12$ |

**Definición 2.2** (prima máxima). Con riqueza $w$, utilidad creciente $v$ y una pérdida aleatoria $X\ge0$, la **prima máxima** (*maximum premium*) que se paga por un **seguro completo** (*full insurance*, el que paga toda la pérdida) es la $\pi^{+}$ que deja indiferente:

$$
v(w-\pi^{+})=E\bigl[v(w-X)\bigr].\tag{2.1}
$$

Seguro completo significa que la aseguradora paga todo $X$, así que la riqueza final es la constante $w-\pi$. Con $v$ creciente, el asegurado acepta una prima $\pi$ si y solo si $\pi\le\pi^{+}$.

*Diagrama: **Las cuatro familias.** Escaladas para que coincidan en 10 000 y en 100 000, lo que las distingue es la curvatura: la lineal no tiene ninguna.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html#02-diagrama-1))

*Diagrama: **De la utilidad a la prima máxima.** El cálculo completo en cinco pasos, con el resultado de Eloísa.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html#02-diagrama-3))

**Ejemplo 2.3** (Eloísa con tres familias). La pérdida vale 20 000 con probabilidad $0{,}05$, así que $E[X]=1\,000$.

- **Lineal:** $\pi^{+}=E[X]=1\,000$.
- **Logarítmica:** $\pi^{+}=50\,000-\exp\bigl(0{,}95\ln50\,000+0{,}05\ln30\,000\bigr)=1\,260{,}89$.
- **Raíz cuadrada:** $\pi^{+}=50\,000-\bigl(0{,}95\sqrt{50\,000}+0{,}05\sqrt{30\,000}\bigr)^2=1\,120{,}67$.
- **Exponencial con $a=5\cdot10^{-5}$:** $\pi^{+}=\dfrac1a\ln\bigl(0{,}95+0{,}05\,e^{20\,000a}\bigr)=1\,648{,}44$.

Si la póliza cuesta $1\,200$ (la pérdida esperada más un **recargo** (*loading*) de $\theta=0{,}20$), Eloísa la compra con utilidad logarítmica o exponencial, no con raíz cuadrada y no con la lineal.

## Aversión absoluta y relativa de Arrow-Pratt

¿Cómo se compara la curvatura de dos funciones distintas? No basta con $v''$: multiplicar $v$ por 10 multiplica $v''$ por 10 sin cambiar la persona. Kenneth Arrow y John Pratt, en los años sesenta, dividieron por $v'$.

**Definición 2.4** (aversión absoluta y relativa). Para $v$ dos veces derivable con $v'>0$, la **aversión absoluta al riesgo** (*absolute risk aversion*) es $r(w)=-v''(w)/v'(w)$ y la **aversión relativa** (*relative risk aversion*), $w\,r(w)$.

El cociente no cambia con $v\mapsto\alpha v+\beta$, $\alpha>0$. Es positivo si $v$ es estrictamente cóncava y cero si es lineal.

| familia | $r(w)$ | $w\,r(w)$ |
|---|---|---|
| lineal | $0$ | $0$ |
| exponencial | $a$ (constante) | $aw$ (crece) |
| logarítmica | $1/w$ (baja) | $1$ (constante) |
| potencia | $(1-\gamma)/w$ (baja) | $1-\gamma$ (constante) |

**Proposición 2.5** (las utilidades de aversión absoluta constante). $r(w)=a$ para todo $w$ si y solo si, salvo transformación afín creciente, $v(w)=-e^{-aw}$ (si $a>0$), $v(w)=w$ (si $a=0$) o $v(w)=e^{-aw}$ (si $a<0$).

**Demostración · [Proposición 2.5](https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html#tr02-cara).** La condición es $v''/v'=-a$, es decir, $(\ln v')'=-a$. Integrando, $v'(w)=C e^{-aw}$ con $C>0$ (porque $v'>0$). Integrando otra vez: si $a\ne0$, $v(w)=-\dfrac Ca e^{-aw}+D$, que es $\alpha(-e^{-aw})+D$ con $\alpha=C/a$ si $a>0$, y $(C/|a|)\,e^{-aw}+D$ si $a<0$; si $a=0$, $v(w)=Cw+D$. El recíproco es una derivada directa. $\blacksquare$

∎

*Diagrama: **Aversión absoluta y relativa.** La exponencial tiene una absoluta constante; la logarítmica y la de potencia, una relativa constante y una absoluta que se diluye al crecer la riqueza.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html#02-diagrama-2))

> **Laboratorio interactivo: Familias de utilidad lado a lado: compara la exponencial, la logarítmica y la de potencia y su aversión absoluta según la riqueza**
>
> Mueve la riqueza, la aversión de la exponencial y el exponente de la potencia. Las dos gráficas muestran las curvas y $r(w)$, y la lectura, la prima máxima de Eloísa con cada una. Apuesta antes de mover la riqueza: ¿cuáles no cambian al hacerte más rico?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html#02-lab-1

La aversión absoluta que baja con la riqueza (quien tiene más se preocupa menos por una pérdida fija) es la propiedad que la mayoría considera realista: la logarítmica y la de potencia la cumplen; la exponencial no, y por eso se usa cuando se quiere que el precio **no** dependa de la riqueza.

¿Y para qué sirve $r$? Para aproximar cuánto se paga de más.

**Teorema 2.6** (aproximación de Arrow-Pratt). Sea $v$ tres veces derivable con continuidad, $v'>0$, y $X=\mu+tZ$, con $Z$ acotada, $E[Z]=0$, $\operatorname{Var}(Z)=\sigma^2$ y $t$ pequeño. Si $m=w-\mu$, la prima máxima cumple

$$
\pi^{+}(t)=\mu+\tfrac12\,r(m)\,t^2\sigma^2+O(t^3).\tag{2.2}
$$

La idea es desarrollar en serie los dos lados de [(2.1)](https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html#eq:tr02-maxima): el lado aleatorio gasta el término de segundo orden y el lado seguro, el de primero.

**Demostración · [Teorema 2.6](https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html#tr02-ap).** Sea $\delta=\pi^{+}-\mu$, de modo que $w-\pi^{+}=m-\delta$. Como $Z$ es acotada, $E\bigl[v(m-tZ)\bigr]\to v(m)$ cuando $t\to0$, es decir, $v(m-\delta)\to v(m)$; y como $v$ es continua y estrictamente creciente, $\delta\to0$.

El lado derecho, por Taylor con resto de Lagrange:

$$
E\bigl[v(m-tZ)\bigr]=v(m)-v'(m)\,t\,E[Z]+\tfrac12v''(m)\,t^2E[Z^2]-\tfrac16t^3E\bigl[v'''(\xi)Z^3\bigr]=v(m)+\tfrac12v''(m)t^2\sigma^2+O(t^3),
$$

donde $\xi$ está entre $m$ y $m-tZ$ y el resto es $O(t^3)$ porque $Z$ es acotada y $v'''$, continua. El lado izquierdo:

$$
v(m-\delta)=v(m)-v'(m)\,\delta+\tfrac12v''(\eta)\,\delta^2.
$$

Igualando, $\delta\bigl(v'(m)-\tfrac12 v''(\eta)\delta\bigr)=-\tfrac12v''(m)t^2\sigma^2+O(t^3)$. El paréntesis tiende a $v'(m)>0$, así que $\delta=O(t^2)$; entonces $\delta^2=O(t^4)$ y

$$
\delta=-\frac{v''(m)}{2v'(m)}t^2\sigma^2+O(t^3)=\tfrac12 r(m)\,t^2\sigma^2+O(t^3).\qquad\blacksquare
$$

∎

El **resto** es de tercer orden: depende de la asimetría de la pérdida. Si se conserva ese término, $\pi^{+}\approx\mu+\tfrac12r\sigma^2-\dfrac{v'''(m)}{6v'(m)}E\bigl[(\mu-X)^3\bigr]$.

**Ejemplo 2.7** (la aproximación con Eloísa). Con $v=\ln$, $\mu=1\,000$, $\sigma^2=19\,000\,000$ y $m=49\,000$: $\mu+\sigma^2/(2m)=1\,193{,}88$, frente a $1\,260{,}89$ exacto. Se queda corta en 67 porque la pérdida es muy asimétrica: $E[(\mu-X)^3]=-3{,}42\cdot10^{11}$. El término de tercer orden, $-E[(\mu-X)^3]/(3m^2)=47{,}48$, lleva la aproximación a $1\,241{,}36$. El resto, unos 20, está en órdenes superiores.

*Diagrama: **Aproximación y exacta.** Con pérdidas pequeñas respecto de la riqueza coinciden; con las grandes la de Arrow-Pratt se queda corta.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html#02-diagrama-5))

Para ordenar a dos personas por aversión hay un resultado más fuerte que la aproximación, porque vale para riesgos de cualquier tamaño.

**Teorema 2.8** (de Pratt). Sean $v_1,v_2$ dos veces derivables con $v_i'>0$. Si $r_1(w)\ge r_2(w)$ para todo $w$, entonces $\pi_1^{+}\ge\pi_2^{+}$ para toda riqueza $w$ y toda pérdida $X$ con esperanzas finitas.

**Demostración · [Teorema 2.8](https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html#tr02-pratt).** Sea $h=v_1\circ v_2^{-1}$, definida en la imagen de $v_2$. Es $h'(v_2(w))=v_1'(w)/v_2'(w)>0$, y $\dfrac{d}{dw}\ln\dfrac{v_1'}{v_2'}=r_2-r_1\le0$. Así $h'\circ v_2$ decrece en $w$, y como $v_2$ es creciente, $h'$ decrece: $h$ es cóncava. Por Jensen,

$$
v_1(w-\pi_1^{+})=E\bigl[h(v_2(w-X))\bigr]\le h\bigl(E[v_2(w-X)]\bigr)=h\bigl(v_2(w-\pi_2^{+})\bigr)=v_1(w-\pi_2^{+}).
$$

Como $v_1$ es creciente, $w-\pi_1^{+}\le w-\pi_2^{+}$. $\blacksquare$

∎

Por ejemplo, la aversión logarítmica $1/w$ domina a la de la raíz $1/(2w)$, y por eso $1\,260{,}89\ge 1\,120{,}67$.

## La prima máxima que pagaría el asegurado

La ecuación [(2.1)](https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html#eq:tr02-maxima) se resuelve a mano en pocos casos. Dos hechos valen siempre.

**Proposición 2.9** (la prima máxima es al menos la pérdida esperada). Si $v$ es creciente y cóncava, $\pi^{+}\ge E[X]$, con desigualdad estricta si $v$ es estrictamente cóncava y $X$ no es constante.

**Demostración · [Proposición 2.9](https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html#tr02-cota).** Por [Jensen](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html), $E[v(w-X)]\le v(w-E[X])$, es decir, $v(w-\pi^{+})\le v(w-E[X])$. Como $v$ crece, $w-\pi^{+}\le w-E[X]$. Las estrictas salen de la versión estricta. $\blacksquare$

∎

**Proposición 2.10** (la prima exponencial no depende de la riqueza). Con $v(w)=-e^{-aw}$ y $M_X(a)=E[e^{aX}]<\infty$,

$$
\pi^{+}=\frac1a\ln M_X(a).\tag{2.3}
$$

**Demostración · [Proposición 2.10](https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html#tr02-exp).** $-e^{-a(w-\pi)}=-E\bigl[e^{-a(w-X)}\bigr]=-e^{-aw}M_X(a)$. Se cancela $e^{-aw}>0$ y queda $e^{a\pi}=M_X(a)$. $\blacksquare$

∎

Con la pérdida de Eloísa, $a=2\cdot10^{-5}$ da $1\,214{,}69$; $a=5\cdot10^{-5}$, $1\,648{,}44$; y $a=10^{-4}$, $2\,772{,}17$. Con $a=10^{-4}$ el exceso sobre la pérdida esperada es 1 772, mientras que Arrow-Pratt predice $\tfrac12 a\sigma^2=950$: con $a\cdot20\,000=2$ el riesgo ya no es pequeño. Con una pérdida exponencial de media 1 500 y $a=10^{-4}$, $\pi^{+}=-\ln(1-0{,}15)/a=1\,625{,}19$, para cualquier patrimonio.

La logarítmica, en cambio, depende de $w$: al crecer la riqueza la aversión cae y $\pi^{+}$ baja hacia la pérdida esperada (la práctica lo muestra).

*Diagrama: **La prima máxima según el tamaño de la pérdida.** Se separa de la pérdida esperada de forma no lineal; el orden de las curvas sigue la aversión en el caso de Eloísa.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html#02-diagrama-4))

> **Laboratorio interactivo: Mueve la aversión al riesgo y el tamaño de la pérdida y mira la prima máxima separarse de la pérdida esperada**
>
> Arranca con Eloísa y utilidad logarítmica: 1 260,89. Cambia la utilidad, el tamaño y la probabilidad de la pérdida y la riqueza. ¿Con qué combinación deja de comprar al precio con recargo del 20 %?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html#02-lab-2

### Práctica (en la terminal): Con SymPy, despeja la prima máxima para utilidad exponencial y pérdida exponencial, y verifica con SciPy para utilidad logarítmica

Trabajas en la carpeta `riesgo` del [cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html), con su entorno virtual activado; si llegas directo, créala como dice el cap. 1. La pérdida es exponencial de media 1 500 (la severidad de comparación del curso). Para la logarítmica, $\ln(w-X)$ no existe si $X$ puede superar $w$, así que la pérdida se corta en 20 000, el valor del auto.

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

1. Guarda este programa como `prima_maxima.py`.

```
"""Cap. 2: la prima máxima con SymPy (exponencial) y con SciPy (logarítmica).
Uso: python prima_maxima.py   (en la carpeta riesgo, con el entorno activado; escribe prima_maxima.png)"""
import matplotlib.pyplot as plt
import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.optimize import brentq

from tr import MEDIA_X  # pérdida exponencial de media 1 500, la severidad de comparación del curso

# 1) utilidad exponencial v(x) = -exp(-a x): la prima máxima se despeja a mano
a, w, pi, x = sp.symbols("a w pi x", positive=True)
mu = sp.Integer(int(MEDIA_X))
densidad = sp.exp(-x / mu) / mu
# E[v(w - X)] = -exp(-a w) M_X(a); M_X(a) existe solo si a < 1/mu
M = sp.integrate(sp.exp(a * x) * densidad, (x, 0, sp.oo), conds="none")
# la ecuación v(w - pi) = E[v(w - X)] se reduce a exp(a pi) = M_X(a): w se cancela
ecuacion = sp.Eq(-sp.exp(-a * (w - pi)), -sp.exp(-a * w) * M)
sol = -sp.log(sp.simplify(1 / M)) / a
assert sp.simplify((ecuacion.lhs - ecuacion.rhs).subs(pi, sol)) == 0
print("M_X(a) =", sp.simplify(M))
print("prima máxima =", sol)
for aa in (2e-5, 5e-5, 1e-4):
    print(f"  a = {aa:g}:  {float(sol.subs({a: aa, w: 50_000})):.2f}")

# 2) la misma cuenta con SciPy, sin fórmula, para varios patrimonios
def esperanza(f):
    return quad(lambda t: f(t) * np.exp(-t / MEDIA_X) / MEDIA_X, 0, np.inf, epsabs=1e-13, epsrel=1e-13)[0]

def prima_exponencial(aa, ww):
    # E[exp(-a (w - X))] = exp(-a (w - pi)); se cancela exp(-a w) antes de integrar
    M_num = quad(lambda t: np.exp((aa - 1 / MEDIA_X) * t) / MEDIA_X, 0, np.inf)[0]
    return np.log(M_num) / aa

# logarítmica: ln(w - X) no existe si X >= w, así que la pérdida se corta en 20 000 (el valor del auto)
TOPE = 20_000.0

def prima_log(ww):
    cola = np.exp(-TOPE / MEDIA_X)  # P(X > TOPE)
    eu = quad(lambda t: np.log(ww - t) * np.exp(-t / MEDIA_X) / MEDIA_X, 0, TOPE, epsabs=1e-13, epsrel=1e-13)[0]
    eu += cola * np.log(ww - TOPE)
    return brentq(lambda q: np.log(ww - q) - eu, 0, TOPE, xtol=1e-10)

media_cortada = MEDIA_X * (1 - np.exp(-TOPE / MEDIA_X))
print(f"\nPérdida esperada: {MEDIA_X:.2f} (cortada en 20 000: {media_cortada:.2f})")
print(f"{'patrimonio':>12}{'exponencial a=1e-4':>22}{'logarítmica':>16}")
for ww in (25_000, 50_000, 100_000, 500_000):
    print(f"{ww:>12,d}{prima_exponencial(1e-4, ww):>22.2f}{prima_log(ww):>16.2f}")

ws = np.linspace(21_000, 100_000, 150)
plt.plot(ws, [prima_exponencial(1e-4, s) for s in ws], label="exponencial, a = 1e-4")
plt.plot(ws, [prima_log(s) for s in ws], label="logarítmica")
plt.axhline(media_cortada, ls="--", color="gray", label="pérdida esperada (cortada)")
plt.xlabel("patrimonio w")
plt.ylabel("prima máxima")
plt.legend()
plt.tight_layout()
plt.savefig("prima_maxima.png", dpi=120)
plt.show()
```

2. Córrelo.

```
# Windows
python prima_maxima.py

# macOS y Linux
python3 prima_maxima.py
```

**Qué observar:** SymPy devuelve $\pi=-\ln(1-1500a)/a$, con 1 625,19 en $a=10^{-4}$. En la tabla, la columna exponencial dice 1 625,19 con patrimonio 25 000, 50 000, 100 000 y 500 000: **con utilidad exponencial la prima no depende del patrimonio**. La logarítmica baja (1 553,09; 1 524,26; 1 511,66; 1 502,26) hacia la pérdida esperada, 1 500.

## La prima mínima que aceptaría el asegurador

El asegurador también es averso: si vende, cambia una riqueza segura $W$ por $W+\pi-X$.

**Definición 2.11** (prima mínima). Con utilidad creciente y cóncava $u$ y riqueza $W$, la **prima mínima** (*minimum premium*) $\pi^{-}$ del asegurador cumple

$$
u(W)=E\bigl[u(W+\pi^{-}-X)\bigr].\tag{2.4}
$$

**Proposición 2.12** (la prima mínima y la zona de negociación). (a) $\pi^{-}\ge E[X]$. (b) Con $u$ exponencial de aversión $a$, $\pi^{-}=\frac1a\ln M_X(a)$, la misma fórmula que la del asegurado, y es creciente en $a$. (c) Hay una **zona de negociación** (*bargaining range*), primas que ambos aceptan, si y solo si $\pi^{-}\le\pi^{+}$.

**Demostración · [Proposición 2.12](https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html#tr02-min-cota).** (a) Por Jensen, $u(W)=E[u(W+\pi^{-}-X)]\le u(W+\pi^{-}-E[X])$, y como $u$ crece, $\pi^{-}\ge E[X]$. (b) $-e^{-aW}=-e^{-a(W+\pi)}E[e^{aX}]$ da $e^{a\pi}=M_X(a)$. Para $0<a<b$, Jensen con la función convexa $y\mapsto y^{b/a}$ da $E[e^{bX}]=E\bigl[(e^{aX})^{b/a}\bigr]\ge\bigl(E[e^{aX}]\bigr)^{b/a}$, así que $\frac1b\ln M_X(b)\ge\frac1a\ln M_X(a)$. (c) Las dos partes aceptan las primas de $(-\infty,\pi^{+}]$ y de $[\pi^{-},\infty)$; la intersección es no vacía cuando $\pi^{-}\le\pi^{+}$. $\blacksquare$

∎

Con aversión exponencial, hay zona si y solo si el asegurador no es más averso que el asegurado. En general no basta mirar la forma: cuenta la riqueza de cada uno.

**Ejemplo 2.13** (la zona de Eloísa). Un asegurador logarítmico con fondos propios de 200 000 (los de la mutual) pide $\pi^{-}=1\,050{,}55$; Eloísa, logarítmica, paga hasta $1\,260{,}89$: la zona es $[1\,050{,}55;\,1\,260{,}89]$, y la prima de $1\,200$ cae dentro. Con la raíz cuadrada, el máximo es $1\,120{,}67$ y la prima de $1\,200$ queda fuera. Con un asegurador de 20 000 de riqueza (el capital de la cartera de autos), $\pi^{-}=2\,373{,}98$: no hay zona. Un solo contrato de 20 000 es demasiado grande para quien tiene 20 000; la aseguradora vive de juntar muchos, que es el tema de los capítulos 4, 7 y 12.

*Diagrama: **La zona de negociación.** En una sola recta: pérdida esperada, mínimo del asegurador, los dos máximos de Eloísa y el precio con recargo.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html#02-diagrama-6))

> **Laboratorio interactivo: Zona de negociación: mueve la riqueza y la aversión del asegurador y mira el intervalo entre su prima mínima y la máxima del asegurado**
>
> Arranca con Eloísa logarítmica y un asegurador logarítmico con 200 000. Baja la riqueza del asegurador hasta que desaparezca la zona, y prueba el asegurador exponencial: ¿con qué aversión se iguala a la de Eloísa?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html#02-lab-3

## El teorema del seguro óptimo: el deducible (demostración)

El seguro completo no es el único contrato. La pregunta es cómo repartir la pérdida.

**Definición 2.14** (contratos de indemnización). Un **contrato** (*indemnity schedule*) es una función $I$ con $0\le I(x)\le x$: paga $I(X)$ y el asegurado retiene $X-I(X)$. El **proporcional** (*coinsurance*) es $I(x)=\alpha x$. El de **deducible** (*deductible*) $d$ es $I_d(x)=(x-d)_+=\max(x-d,0)$: el asegurado paga $\min(x,d)$, que se escribe $x\wedge d$.

*Diagrama: **Cuatro contratos.** El deducible no paga las pérdidas pequeñas y cubre todo por encima de $d$; el proporcional paga siempre una parte.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html#02-diagrama-7))

Para comparar contratos hay que igualar la prima. Se supone que la prima depende solo de la indemnización esperada: $\pi=(1+\theta)\,E[I(X)]$. Dos contratos con igual $E[I]$ cuestan lo mismo.

**Teorema 2.15** (el deducible es óptimo). Sea $v$ cóncava y derivable, $X\ge0$ con esperanza finita, $d>0$ y $P=E[(X-d)_+]$. Entre todos los contratos $I$ con $E[I(X)]=P$, el de deducible maximiza $E\,v\bigl(w-\pi-X+I(X)\bigr)$, donde $\pi=(1+\theta)P$. Si $v$ es estrictamente cóncava, es el único (salvo conjuntos de probabilidad cero).

La idea: cambiar de contrato a un deducible no cambia la prima ni la media de la riqueza, pero quita dinero de donde la utilidad marginal es baja (pérdidas pequeñas) y lo pone donde es máxima (pérdidas grandes).

**Demostración · [Teorema 2.15](https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html#tr02-deducible).** Sean $y=w-\pi-X+I(X)$ la riqueza final con el contrato $I$ e $y_d=w-\pi-(X\wedge d)$ la del deducible. Entonces $y-y_d=I(X)-X+(X\wedge d)=I(X)-(X-d)_+$. Como $v$ es cóncava,

$$
v(y)\le v(y_d)+v'(y_d)\,(y-y_d).\tag{2.5}
$$

Afirmación: $v'(y_d)(y-y_d)\le v'(w-\pi-d)(y-y_d)$.

- Si $X>d$, es $y_d=w-\pi-d$ y hay igualdad.
- Si $X\le d$, es $y-y_d=I(X)\ge0$, y $y_d=w-\pi-X\ge w-\pi-d$; como $v'$ decrece, $v'(y_d)\le v'(w-\pi-d)$.

Al tomar esperanzas en [(2.5)](https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html#eq:tr02-tangente) y usar la afirmación,

$$
E\,v(y)\le E\,v(y_d)+v'(w-\pi-d)\,E[y-y_d]=E\,v(y_d),
$$

porque $E[y-y_d]=E[I(X)]-E[(X-d)_+]=P-P=0$. Si $v$ es estrictamente cóncava y $y\ne y_d$ con probabilidad positiva, [(2.5)](https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html#eq:tr02-tangente) es estricta en ese conjunto. $\blacksquare$

∎

*Diagrama: **La demostración dibujada.** $y-y_d$ para un proporcional: gana donde $v'$ es pequeña y pierde donde es máxima; la media de la diferencia es cero.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html#02-diagrama-8))

No hizo falta suponer una familia de utilidad: **toda** persona aversa prefiere el deducible. Para la variabilidad hay un resultado sin utilidad.

**Proposición 2.16** (el deducible minimiza la varianza retenida). Si $E[I(X)]=E[(X-d)_+]$ y $X$ tiene varianza finita, $\operatorname{Var}\bigl(X-I(X)\bigr)\ge\operatorname{Var}(X\wedge d)$.

**Demostración · [Proposición 2.16](https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html#tr02-varianza).** Sea $R=X-I(X)$, con $E[R]=E[X\wedge d]$. Para cualquier variable, $\operatorname{Var}(R)=E[(R-d)^2]-(E[R]-d)^2$, y el último término es igual para $R$ y para $X\wedge d$. Basta ver $(R-d)^2\ge(X\wedge d-d)^2$ en cada resultado. Si $X\le d$, $0\le R\le X\le d$, así que $d-R\ge d-X\ge0$. Si $X>d$, el lado derecho es cero. $\blacksquare$

∎

**Ejemplo 2.17** (con la severidad de la cartera). Con un siniestro gamma de forma 2 y escala 750 y $d=1\,500$, la indemnización esperada es $406{,}01$, la prima con recargo $487{,}21$ y el proporcional de igual prima tiene $\alpha=0{,}2707$. La desviación típica retenida es $445{,}98$ con deducible y $773{,}57$ con proporcional. Con $a=2\cdot10^{-4}$, el costo cierto de lo retenido es $1\,113{,}48$ frente a $1\,158{,}59$: el deducible vale 45 dólares más.

*Diagrama: **Variabilidad retenida a igual prima.** El deducible siempre deja menos.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html#02-diagrama-9))

> **Laboratorio interactivo: Compara un seguro proporcional y uno con deducible de igual prima y mira cuál deja más utilidad**
>
> El teorema ya dice quién gana; aquí se mide por cuánto. Antes de comparar, apuesta cómo cambia la ventaja del deducible al subirlo. Elige la severidad y el deducible; el laboratorio calcula $\alpha$ para que la prima sea la misma y muestra desviaciones, costo cierto y distribución de lo retenido. Con la Pareto, ¿qué le pasa al proporcional?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html#02-lab-4

El teorema, debido a Arrow (y en una forma cercana a Borch para el reaseguro), tiene condiciones que hay que recordar: la prima depende solo de $E[I]$, no hay costos de gestión por siniestro, ni **riesgo moral** (*moral hazard*, cambiar de conducta por estar asegurado), ni incertidumbre sobre el monto. Si alguna falla, el contrato óptimo cambia; en el reaseguro (cap. 11) vuelve con otras hipótesis.

> **En la práctica.** El deducible está en casi toda póliza de autos, hogar y salud: quita los siniestros pequeños, que son los más caros de tramitar en proporción, y alinea al asegurado con la pérdida. Los comparadores de seguros muestran la prima para varios deducibles; la cuenta del capítulo dice cuándo conviene subirlo: si la prima baja más que la pérdida esperada que se pasa a retener, y el asegurado tolera esa retención.

## Ejercicios

**Ejercicio 2.1** ★☆☆. Calcula $r(w)$ y $w\,r(w)$ de $v(w)=w^{1/4}$ con $w=50\,000$.

**Pista.** Usa la tabla: potencia con $\gamma=1/4$.

**Solución.** $r=(1-\gamma)/w=0{,}75/50\,000=1{,}5\cdot10^{-5}$ y $w\,r=0{,}75$.

**Ejercicio 2.2** ★☆☆. Eloísa tiene $v=\sqrt w$. ¿Compra el seguro completo si cuesta $1\,100$? ¿Y si cuesta $1\,150$?

**Pista.** Compara con su prima máxima.

**Solución.** $\pi^{+}=1\,120{,}67$. Compra a $1\,100$ y no a $1\,150$.

**Ejercicio 2.3** ★★☆. Calcula con Arrow-Pratt de segundo orden la prima de Eloísa con raíz cuadrada y compara con la exacta.

**Pista.** $r(m)=1/(2m)$ con $m=49\,000$ y $\sigma^2=19\,000\,000$.

**Solución.** $1\,000+19\,000\,000/(4\cdot49\,000)=1\,096{,}94$, frente a $1\,120{,}67$: 24 por debajo, por los términos de orden superior.

**Ejercicio 2.4** ★★☆. Demuestra que con $v=-e^{-aw}$ dos pérdidas independientes $X$ e $Y$ cumplen $\pi^{+}[X+Y]=\pi^{+}[X]+\pi^{+}[Y]$.

**Pista.** Para independientes, $M_{X+Y}=M_XM_Y$.

**Solución.** Por [Proposición 2.10](https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html#tr02-exp), $\pi[X+Y]=\frac1a\ln E[e^{a(X+Y)}]=\frac1a\ln\bigl(M_X(a)M_Y(a)\bigr)=\pi[X]+\pi[Y]$. La independencia se usa al factorizar la esperanza. El capítulo 3 lo llama aditividad.

**Ejercicio 2.5** ★★☆. Con la pérdida de Eloísa, ¿se puede comparar el deducible con el proporcional? Halla el proporcional de igual indemnización esperada que un deducible de $5\,000$ y explica.

**Pista.** La pérdida solo toma dos valores.

**Solución.** $E[(X-5\,000)_+]=0{,}05\cdot15\,000=750$, y $\alpha=750/1\,000=0{,}75$, que paga $15\,000$ cuando hay siniestro: exactamente lo mismo que el deducible. Con dos puntos los contratos coinciden; la diferencia aparece cuando la pérdida puede tener muchos tamaños.

**Ejercicio 2.6** ★★☆. Demuestra que si $u$ es lineal, $\pi^{-}=E[X]$, y que entonces siempre hay zona de negociación cuando el asegurado es averso.

**Pista.** Sustituye $u(y)=y$ en [(2.4)](https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html#eq:tr02-minima) y usa [Proposición 2.9](https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html#tr02-cota).

**Solución.** $W=W+\pi^{-}-E[X]$ da $\pi^{-}=E[X]$. Con el asegurado averso, $\pi^{+}\ge E[X]=\pi^{-}$: la zona es $[E[X],\pi^{+}]$, no vacía y con interior si la aversión es estricta.

**Ejercicio 2.7** ★★★. Demuestra que $\pi^{+}(w)$ es decreciente en $w$ si $r(w)$ es decreciente.

**Pista.** La prima con riqueza $w+c$ es la de la función $v_c(x)=v(x+c)$ con riqueza $w$. Aplica Pratt.

**Solución.** Sea $c>0$ y $v_c(x)=v(x+c)$, cuya aversión es $r_c(x)=r(x+c)\le r(x)$. Por [Teorema 2.8](https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html#tr02-pratt) con $v_1=v$ y $v_2=v_c$, $\pi^{+}_v\ge\pi^{+}_{v_c}$ para toda riqueza $w$. Y $v_c(w-\pi)=E[v_c(w-X)]$ es $v(w+c-\pi)=E[v(w+c-X)]$: la prima de $v_c$ en $w$ es la de $v$ en $w+c$. Luego $\pi^{+}(w)\ge\pi^{+}(w+c)$.

**Ejercicio 2.8** ★★★. El teorema del deducible supone que la prima depende solo de $E[I]$. Si en cambio la prima es $E[I]+\beta\operatorname{Var}(I)$, muestra con la pérdida de Eloísa que el deducible y el proporcional de igual $E[I]$ no se distinguen, y explica qué podría pasar con una pérdida de muchos tamaños.

**Pista.** Con dos puntos, $I$ es el mismo. Para el caso general, calcula $\operatorname{Var}(I)$ para cada uno.

**Solución.** Con dos puntos los contratos pagan exactamente lo mismo, así que tienen igual varianza y prima. Con muchos tamaños, el deducible concentra el pago en la cola y su $\operatorname{Var}(I)$ tiende a ser mayor: cuesta más bajo este principio, y la comparación ya no es a igual prima; el óptimo puede dejar de ser el deducible. Este es el tipo de supuesto que se revisa en el [capítulo 3](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html).

## Con la IA

### Prompt para la IA: Revisa mi demostración del seguro óptimo

```
Te voy a pegar mi demostración de que entre los contratos con igual indemnización esperada el deducible maximiza la utilidad esperada de una persona aversa. Revísala paso a paso: ¿uso la concavidad en la dirección correcta?, ¿qué pasa en X = d?, ¿necesito que v sea derivable?, ¿dónde uso que la prima depende solo de la esperanza de la indemnización? Si hay un hueco, dame una pista y no la solución.
```

## La idea clave

Cada función de utilidad da una prima máxima: la riqueza segura que equivale a no asegurarse. Con la exponencial no depende de la riqueza; con la logarítmica y la de potencia baja al hacerse uno más rico. La aversión absoluta $r=-v''/v'$ mide la curvatura y, para riesgos pequeños, el sobreprecio es $\tfrac12r\sigma^2$. El asegurador acepta desde su prima mínima, y hay contrato si las dos se cruzan. A igual prima, ningún contrato es mejor para una persona aversa que el deducible.

*Entre los contratos de igual prima, el deducible es el que más reduce el riesgo del asegurado.*

## Pruébate

### Pruébate

- **¿Qué distingue a la exponencial de la logarítmica?**
  Respuesta: La exponencial tiene aversión absoluta constante; la logarítmica, decreciente con la riqueza.
- **¿Cuál es la aversión absoluta de $v=\ln w$?**
  Respuesta: $1/w$.
- **¿Qué aproxima la prima $E[X]+\tfrac12r\operatorname{Var}(X)$?**
  Respuesta: La prima máxima para riesgos pequeños; el error es de tercer orden.
- **¿Cuándo hay zona de negociación?**
  Respuesta: Cuando la prima mínima del asegurador no supera la máxima del asegurado.
- **¿Qué contrato maximiza la utilidad a igual indemnización esperada?**
  Respuesta: El de deducible.
- **¿Por qué no se distinguen en el caso de Eloísa?**
  Respuesta: Porque su pérdida solo toma dos valores.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la aversión relativa decreciente y qué funciones la tienen?
   Pista: busca «hyperbolic absolute risk aversion».
2. ¿Qué es el riesgo moral y por qué hace que se ofrezcan copagos además de deducibles?
   Pista: busca «moral hazard coinsurance».
3. ¿Qué es la selección adversa y cómo afecta la oferta de deducibles?
   Pista: busca «Rothschild Stiglitz equilibrium insurance».
4. ¿Cómo se estima la aversión al riesgo a partir de los deducibles que la gente elige?
   Pista: busca «estimating risk preferences from deductible choice».

## Para saber más

### Para saber más

- [Risk aversion (Wikipedia)](https://en.wikipedia.org/wiki/Risk_aversion) · las medidas de Arrow-Pratt y las familias usuales
- [Isoelastic utility (Wikipedia)](https://en.wikipedia.org/wiki/Isoelastic_utility) · la familia de aversión relativa constante
- [Deductible (Wikipedia)](https://en.wikipedia.org/wiki/Deductible) · cómo funciona el deducible en distintos seguros
- [El paquete actuar en CRAN, el repositorio de R](https://cran.r-project.org/web/packages/actuar/index.html) · funciones para pérdidas con deducible y límite
