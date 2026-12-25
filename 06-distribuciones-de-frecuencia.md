---
titulo: "Distribuciones del número de siniestros"
curso: "Teoría del riesgo"
posicion: "Capítulo 06 de 20"
url: https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Distribuciones del número de siniestros

*En una cartera donde cada póliza es Poisson pero cada conductor tiene su propio riesgo, el número de siniestros deja de ser Poisson: con una heterogeneidad gamma sale una binomial negativa, con la varianza mayor que la media. El capítulo presenta Poisson, binomial y binomial negativa, demuestra que son las únicas de la clase (a, b, 0), muestra la mezcla que explica la sobredispersión, enseña a no confundirla con la diferencia de exposición en la base de un gremio y termina con las modificaciones en cero.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html.

El material de Matemática está en proceso de curado: puede tener errores.

Si la severidad dice cuánto cuesta un siniestro, la **frecuencia** (*claim frequency*) dice cuántos ocurren. Llamamos $N$ al número de siniestros de una póliza o de una cartera en un año. El [capítulo 7](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html) sumará tantos montos del [capítulo 5](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html) como diga $N$.

**Observación 6.1** (El caso de Mutual Ejemplo). **Mutual Ejemplo** es una mutual ficticia y pequeña de seguros de automóvil: 500 pólizas, propiedad de sus socios, con 0,10 siniestros por póliza al año, unos 50 en total. **Belisario Montilla** es su actuario. Para estudiar la frecuencia usa la base común del gremio de mutuales: 30 000 pólizas observadas un año, con su exposición y su número de siniestros. También es ficticia.

Belisario tiene una sospecha: **no todos los socios manejan igual**. Si unos chocan una vez cada diez años y otros una vez cada tres, ¿qué distribución tiene el número de siniestros de la cartera entera? La analogía es la de una bolsa de monedas trucadas: cada una es una moneda normal cuando la lanzas, pero no todas tienen la misma probabilidad de cara. Si eliges una al azar y la lanzas muchas veces, los resultados se agrupan más de lo que una sola moneda permitiría.

## Poisson, binomial y binomial negativa

Tres distribuciones discretas cubren la mayor parte del terreno ([Probabilidad](https://aaramirez.github.io/mate-probabilidad/08-modelos-discretos.html) las presenta).

**Definición 6.2** (las tres familias de conteo). Con $p_k=P(N=k)$, para $k=0,1,2,\dots$:

- **Poisson** de media $\lambda>0$: $p_k=e^{-\lambda}\lambda^k/k!$.
- **Binomial** de parámetros $m\in\{1,2,\dots\}$ y $q\in(0,1)$: $p_k=\binom mk q^k(1-q)^{m-k}$, para $k\le m$.
- **Binomial negativa** (*negative binomial*) de forma $r>0$ (no necesariamente entera) y media $\mu>0$:

$$
p_k=\frac{\Gamma(r+k)}{\Gamma(r)\,k!}\left(\frac{r}{r+\mu}\right)^{r}\left(\frac{\mu}{r+\mu}\right)^{k}.
$$

Sus **funciones generatrices de probabilidades** (*probability generating function*), $P_N(z)=E[z^N]$, son $e^{\lambda(z-1)}$, $(1+q(z-1))^m$ y $\left(1-\frac{\mu}{r}(z-1)\right)^{-r}$. De ellas salen la media $P_N'(1)$ y la varianza:

| familia | media | varianza | varianza / media |
|---|---|---|---|
| binomial | $mq$ | $mq(1-q)$ | $1-q<1$ |
| Poisson | $\lambda$ | $\lambda$ | $1$ |
| binomial negativa | $\mu$ | $\mu+\mu^2/r$ | $1+\mu/r>1$ |

El cociente varianza/media se llama **índice de dispersión**. Poisson es la frontera. La Poisson es además el número de sucesos de un **proceso de Poisson** de tasa constante ([Procesos estocásticos](https://aaramirez.github.io/mate-procesos-estocasticos/04-poisson-compuesto-y-no-homogeneo.html) lo usa). La binomial aparece cuando hay un número fijo $m$ de riesgos que pueden fallar una sola vez.

*Diagrama: Tres distribuciones de conteo con la misma media, 4: la binomial más apretada, la Poisson en medio y la binomial negativa con la cola más larga* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html#06-diagrama-1))

Con $\mu=0{,}10$ y $r=1{,}25$, la binomial negativa tiene varianza $0{,}108$ y $p_0=0{,}908281$; la Poisson de la misma media da $p_0=0{,}904837$. Parecen iguales. Pero la probabilidad de dos o más siniestros es $0{,}00762$ frente a $0{,}00468$: un 63 % más.

## La clase (a, b, 0) y la recurrencia que la define

Las tres familias comparten algo: cada probabilidad se calcula a partir de la anterior.

**Definición 6.3** (la clase (a, b, 0)). Una variable de conteo pertenece a la clase $(a,b,0)$ si existen constantes $a,b$ tales que

$$
p_k=\left(a+\frac bk\right)p_{k-1},\qquad k=1,2,3,\dots\tag{6.1}
$$

con $p_0$ fijado para que $\sum p_k=1$.

*Diagrama: La recurrencia en acción: desde p₀ cada probabilidad se obtiene multiplicando por a + b/k* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html#06-diagrama-3))

**Teorema 6.4** (la clase (a, b, 0) es exactamente Poisson, binomial y binomial negativa). Las distribuciones no degeneradas en $0$ de la clase $(a,b,0)$ son: la **Poisson** ($a=0$, $b>0$), la **binomial negativa** ($0<a<1$, $a+b>0$) y la **binomial** ($a<0$, con $b=-a(m+1)$ para un entero $m\ge1$).

**Demostración · [Teorema 6.4](https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html#tr06-clase).** Como $p_1=(a+b)p_0$ y $p_0=0$ implicaría $p_k=0$ para todo $k$, es $p_0>0$; y $a+b\ge0$. Si $a+b=0$, $p_1=0$ y por inducción todas las demás: la masa está en $0$. Así que, en una distribución no degenerada, $a+b>0$. Hay tres casos.

**Caso $a=0$.** Entonces $b>0$ y $p_k=p_0b^k/k!$. La suma es $p_0e^b=1$: Poisson de media $b$.

**Caso $a>0$.** Sea $r=1+b/a$; como $a+b>0$, $r>0$. Se tiene $a+b/k=a(k+r-1)/k$, así que

$$
p_k=p_0\,a^k\,\frac{r(r+1)\cdots(r+k-1)}{k!}=p_0\,a^k\,\frac{\Gamma(r+k)}{\Gamma(r)\,k!}.
$$

Si $a<1$, la serie binomial da $\sum_k\frac{\Gamma(r+k)}{\Gamma(r)k!}a^k=(1-a)^{-r}$, y la distribución es válida con $p_0=(1-a)^r$: es la binomial negativa con $a=\mu/(r+\mu)$. Si $a\ge1$, los coeficientes $\frac{\Gamma(r+k)}{\Gamma(r)k!}$ se comportan como $k^{r-1}/\Gamma(r)$ para $k$ grande, y $\sum k^{r-1}$ diverge porque $r-1>-1$; con $a^k\ge1$, la suma de los $p_k$ es infinita: no hay distribución.

**Caso $a<0$.** La cantidad $a+b/k$ tiende a $a<0$, así que hay un primer $k_0$ con $a+b/k_0\le0$. Si fuera negativa, $p_{k_0}<0$, porque $p_{k_0-1}>0$. Luego debe ser $a+b/k_0=0$, es decir $b=-ak_0$, con $k_0\ge2$ porque $a+b>0$. Poniendo $m=k_0-1\ge1$ queda $b=-a(m+1)$, $p_k=0$ para $k>m$ y, para $k\le m$, $a+b/k=(-a)(m+1-k)/k$, de modo que $p_k=p_0(-a)^k\binom mk$. Con $q=-a/(1-a)$ es la binomial$(m,q)$. $\blacksquare$

∎

Las tres en una tabla:

| familia | $a$ | $b$ |
|---|---|---|
| Poisson$(\lambda)$ | $0$ | $\lambda$ |
| binomial$(m,q)$ | $-q/(1-q)$ | $(m+1)\,q/(1-q)$ |
| binomial negativa$(r,\mu)$ | $\mu/(r+\mu)$ | $(r-1)\,\mu/(r+\mu)$ |

Con $r=1{,}25$ y $\mu=0{,}10$: $a=0{,}07407$ y $b=0{,}01852$.

**Proposición 6.5** (media y varianza en la clase (a, b, 0)). Para $a<1$, $E[N]=\dfrac{a+b}{1-a}$ y $\operatorname{Var}(N)=\dfrac{a+b}{(1-a)^2}$, de modo que $\operatorname{Var}(N)/E[N]=1/(1-a)$.

**Demostración · [Proposición 6.5](https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html#tr06-momentos-ab).** Multiplicando [(6.1)](https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html#eq:tr06-ab0) por $k$, $kp_k=(ak+b)p_{k-1}$. Sumando en $k\ge1$ y con $j=k-1$, $E[N]=\sum_j(a(j+1)+b)p_j=aE[N]+a+b$, lo que da la media $m=(a+b)/(1-a)$. Con $k^2p_k=k(ak+b)p_{k-1}$, $E[N^2]=\sum_j(j+1)(aj+a+b)p_j=aE[N^2]+(2a+b)m+a+b$. Como $a+b=(1-a)m$, resulta $2a+b=a+(1-a)m$ y $(1-a)E[N^2]=am+(1-a)(m^2+m)$. Entonces $E[N^2]=\frac{am}{1-a}+m^2+m$ y $\operatorname{Var}(N)=\frac{am}{1-a}+m=\frac{m}{1-a}$. $\blacksquare$

∎

El signo de $a$ clasifica: $a<0$, **subdispersión** (binomial); $a=0$, equidispersión; $a>0$, **sobredispersión**. Además, [(6.1)](https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html#eq:tr06-ab0) se puede leer como $k\,p_k/p_{k-1}=ak+b$: una **recta** en $k$. Con datos, el cociente $k\,n_k/n_{k-1}$ (con $n_k$ el número de pólizas con $k$ siniestros) es un diagnóstico rápido. La recurrencia es el corazón del algoritmo de Panjer del [capítulo 7](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html).

*Diagrama: El plano (a, b): dónde vive cada familia y qué regiones no dan ninguna distribución* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html#06-diagrama-2))

> **Laboratorio interactivo: La clase (a, b, 0): mueve a y b y mira qué distribución resulta y cuándo deja de ser válida**
>
> Mueve $a$ y $b$ o haz clic en el plano. La figura muestra las probabilidades y la recta $k\,p_k/p_{k-1}=ak+b$. Si algo sale negativo o la suma diverge, se dice por qué. ¿Puedes encontrar un par $(a,b)$ con $a<0$ que sí valga?
>
> Pulsa sobre el plano o usa los deslizadores. Con a < 0 solo hay distribución si b = −a(m+1) con m entero: cerca de una recta, el punto se ajusta a ella.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html#06-lab-1

## Mezclas: Poisson con parámetro gamma da binomial negativa

La cartera no es homogénea: cada póliza tiene una frecuencia propia $\Theta$, que no vemos. Dado $\Theta=\theta$, el número de siniestros es Poisson de media $\theta$. Esto es una **mezcla** (*mixture*).

**Teorema 6.6** (Poisson-gamma). Si $\Theta$ es gamma de forma $r$ y escala $\mu/r$ (media $\mu$, varianza $\mu^2/r$) y $N\mid\Theta$ es Poisson de media $\Theta$, entonces $N$ es binomial negativa de forma $r$ y media $\mu$.

**Demostración · [Teorema 6.6](https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html#tr06-bn).** La densidad de $\Theta$ es $\dfrac{(r/\mu)^r\theta^{r-1}e^{-r\theta/\mu}}{\Gamma(r)}$. Entonces

$$
P(N=k)=\int_0^\infty\frac{e^{-\theta}\theta^k}{k!}\cdot\frac{(r/\mu)^r\theta^{r-1}e^{-r\theta/\mu}}{\Gamma(r)}\,d\theta=\frac{(r/\mu)^r}{k!\,\Gamma(r)}\int_0^\infty\theta^{k+r-1}e^{-\theta(1+r/\mu)}\,d\theta .
$$

La integral es $\Gamma(k+r)/(1+r/\mu)^{k+r}$. Como $1+r/\mu=(\mu+r)/\mu$,

$$
P(N=k)=\frac{\Gamma(k+r)}{k!\,\Gamma(r)}\left(\frac r\mu\right)^{r}\left(\frac{\mu}{r+\mu}\right)^{k+r}=\frac{\Gamma(k+r)}{k!\,\Gamma(r)}\left(\frac{r}{r+\mu}\right)^{r}\left(\frac{\mu}{r+\mu}\right)^{k}.\qquad\blacksquare
$$

∎

*Diagrama: La mezcla en dos pasos: primero se sortea el riesgo de la póliza, después sus siniestros* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html#06-diagrama-4))

Hay otra lectura, útil para [el capítulo 9](https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html): al observar $n$ siniestros, la distribución de $\Theta$ se actualiza y sigue siendo gamma ([Estadística bayesiana](https://aaramirez.github.io/mate-estadistica-bayesiana/02-familias-conjugadas.html)).

*Diagrama: La heterogeneidad que se esconde en r: con r pequeño los riesgos difieren mucho y con r grande casi no* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html#06-diagrama-5))

> **Laboratorio interactivo: Mezcla Poisson con parámetros distintos y mira aparecer la binomial negativa**
>
> Simulas una cartera: cada póliza recibe su frecuencia $\theta$ y después sus siniestros. Puedes elegir dos grupos fijos (prudentes y arriesgados) o una gamma de forma $r$. La figura compara la frecuencia observada con la Poisson de la misma media y la binomial negativa. ¿Qué pasa cuando $r$ crece?
>
> Cada póliza recibe su frecuencia θ y después sus siniestros son Poisson(θ). Con dos grupos, dos tercios tienen θ = μ/2 y un tercio θ = 2μ.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html#06-lab-2

## Sobredispersión y heterogeneidad de la cartera

La demostración anterior da la media y la varianza sin calcular ninguna probabilidad.

**Teorema 6.7** (varianza de una Poisson mezclada). Si $N\mid\Theta$ es Poisson de media $\Theta$ y $E[\Theta^2]<\infty$, entonces $E[N]=E[\Theta]$ y

$$
\operatorname{Var}(N)=E[\Theta]+\operatorname{Var}(\Theta)\;\ge\;E[N].
$$

Hay igualdad si y solo si $\Theta$ es constante.

**Demostración · [Teorema 6.7](https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html#tr06-var-mezcla).** $E[N]=E[E[N\mid\Theta]]=E[\Theta]$. Por la ley de la varianza total ([Probabilidades avanzadas](https://aaramirez.github.io/mate-probabilidades-avanzadas/04-esperanza-condicional.html)), $\operatorname{Var}(N)=E[\operatorname{Var}(N\mid\Theta)]+\operatorname{Var}(E[N\mid\Theta])$. Como $N\mid\Theta$ es Poisson, las dos, media y varianza condicional, valen $\Theta$. Queda $\operatorname{Var}(N)=E[\Theta]+\operatorname{Var}(\Theta)$. Y $\operatorname{Var}(\Theta)=0$ solo si $\Theta$ es constante casi con seguridad. $\blacksquare$

∎

*Diagrama: La varianza de una cartera mezclada se parte en dos: el azar de Poisson y las diferencias entre conductores* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html#06-diagrama-6))

Toda heterogeneidad no observada produce sobredispersión, sea cual sea la distribución de $\Theta$. Con la gamma, $\operatorname{Var}(\Theta)=\mu^2/r$ y se recupera $\mu+\mu^2/r$. Con dos grupos (frecuencias $0{,}05$ y $0{,}20$ en proporciones 2/3 y 1/3, media $0{,}10$) la varianza es $0{,}1+0{,}005=0{,}105$: sobredispersa sin ser binomial negativa.

**Cómo detectarla.** Con $n$ pólizas, número $n_i$ y exposición $e_i$, se ajusta $\hat\lambda=\sum n_i/\sum e_i$ y se calcula $X^2=\sum(n_i-\hat\lambda e_i)^2/(\hat\lambda e_i)$, que bajo Poisson es aproximadamente $\chi^2_{n-1}$. Un estimador de momentos de $r$, sin exposiciones, es $\hat r=\bar n^2/(s^2-\bar n)$ cuando $s^2>\bar n$.

En la base del gremio hay 28 204 pólizas sin siniestros, 1 721 con uno y 75 con dos. La media por póliza es $0{,}0624$ y la varianza $0{,}0635$: índice $1{,}018$. Una Poisson de la misma media esperaría 56 pólizas con dos o más, contra 75 observadas. Los cocientes $k\,n_k/n_{k-1}$ son $0{,}061$ y $0{,}087$: suben con $k$, como en la binomial negativa. Por momentos, $\hat r=3{,}50$; por máxima verosimilitud, $\hat r=3{,}3$.

*Diagrama: Base del gremio: pólizas observadas con 0, 1 y 2 siniestros frente a la Poisson y la binomial negativa* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html#06-diagrama-7))

Pero hay una **trampa**. Las exposiciones no son iguales: la media es $0{,}62$ años. Una póliza de dos meses y otra de un año tienen medias de Poisson distintas, y esa mezcla de exposiciones ya infla la varianza. Si $N\mid E\sim$ Poisson$(\lambda E)$, [Teorema 6.7](https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html#tr06-var-mezcla) da $\operatorname{Var}(N)=\lambda E[E]+\lambda^2\operatorname{Var}(E)$. Con $\lambda=0{,}1006$ por año y $\operatorname{Var}(E)=0{,}0762$, la segunda parte vale $0{,}00077$: el 70 % del exceso observado ($0{,}00111$). Al ajustar **con exposición**, $\hat r$ sube a $10{,}6$ y la diferencia de log-verosimilitudes con la Poisson es de solo $0{,}28$: el **criterio de información de Akaike** (AIC, *Akaike information criterion*: $2p-2\hat\ell$ con $p$ parámetros, menor es mejor; [cap. 5](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html)) prefiere la Poisson (13 827 frente a 13 828). La sobredispersión que queda es poca.

**Observación 6.8** (Exposición no es heterogeneidad). Antes de concluir que la cartera es binomial negativa, mira qué parte de la varianza explica la exposición y qué parte las variables conocidas (edad, zona, potencia). Las pólizas del gremio se agrupan en 36 celdas cuya frecuencia anual va de $0{,}052$ a $0{,}233$. La tarifa del [capítulo 8](https://aaramirez.github.io/mate-teoria-del-riesgo/08-primas-a-priori-con-glm.html) modela esas diferencias; lo que sobra es lo que la [credibilidad](https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html) y el *bonus-malus* atacan con la experiencia.

*Diagrama: La frecuencia por año de las 36 celdas del gremio: la heterogeneidad que sí se ve* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html#06-diagrama-8))

### Riesgo propio y riesgo común

Para la cartera completa importa si cada conductor tiene su propio $\Theta$ o si **todos comparten uno** (un año de lluvias, una ola de calor). Con 500 pólizas de media $0{,}1$:

- riesgos propios e independientes: $N$ tiene varianza $\mu+\mu^2/(500r)$, donde $\mu=50$. Con $r=25$ por póliza, $50{,}2$: el riesgo propio **se diversifica**;
- riesgo común (un solo $\Theta$ gamma de forma 25 para la cartera, media 50): $N$ es binomial negativa con varianza $50+2500/25=150$.

Con riesgo común, $P(N>60)=0{,}190$ y $P(N>70)=0{,}057$; con Poisson, $0{,}072$ y $0{,}0030$. La diferencia no desaparece por asegurar más pólizas: la heterogeneidad que se comparte no se diversifica.

*Diagrama: Número de siniestros de la cartera de 500 pólizas: riesgos independientes frente a un riesgo común a todas* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html#06-diagrama-10))

> **Laboratorio interactivo: Sobredispersión: compara la media y la varianza de una cartera heterogénea y mira la Poisson quedarse corta**
>
> Elige $r$, el número de pólizas y si el riesgo es propio o común. Simulas muchos años de la cartera y ves el histograma del total, su varianza, y cuántos años superan el umbral que la Poisson da por casi imposible.
>
> Frecuencia media de 0,10 por póliza. Con riesgo común, todas las pólizas suben o bajan a la vez (un año de lluvias): Θ es gamma de forma r para la cartera. Con riesgo propio, cada póliza tiene su Θ gamma de forma r.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html#06-lab-3

### Práctica (en la terminal): Simula en NumPy una cartera heterogénea con parámetros gamma y ajusta Poisson y binomial negativa al número de siniestros

Trabajas en la carpeta `riesgo` del [cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html), con su entorno activado. El programa sortea 100 000 pólizas con $\Theta$ gamma de forma 1,25 y media 0,10, ajusta las dos distribuciones por máxima verosimilitud y compara conteos. No necesita datos descargados. Todo es ficticio.

```
# Windows
cd $HOME\riesgo
.venv\Scripts\activate

# macOS y Linux
cd ~/riesgo
source .venv/bin/activate
```

1. Guarda este programa como `frecuencia.py`.

```
"""Cap. 6: cartera heterogénea (Poisson con parámetro gamma); Poisson contra binomial negativa.
Uso: python frecuencia.py   (escribe frecuencia.png)"""
import matplotlib.pyplot as plt
import numpy as np
from scipy import optimize, stats

rng = np.random.default_rng(2026)
n, mu, r = 100_000, 0.10, 1.25          # pólizas, frecuencia media y forma de la gamma
theta = rng.gamma(r, mu / r, size=n)    # el riesgo de cada póliza: media mu, varianza mu²/r
N = rng.poisson(theta)                  # sus siniestros del año

m, v = N.mean(), N.var(ddof=1)
print(f"media {m:.5f}   varianza {v:.5f}   varianza/media {v / m:.4f}")
obs = np.bincount(N)
print("pólizas con 0, 1, 2, ... siniestros:", obs.tolist())

def logver_bn(p):
    rr, mm = np.exp(p)
    return -stats.nbinom.logpmf(N, rr, rr / (rr + mm)).sum()

sol = optimize.minimize(logver_bn, [0.0, np.log(m)], method="Nelder-Mead",
                        options={"xatol": 1e-9, "fatol": 1e-9, "maxiter": 5000})
r_mv, mu_mv = np.exp(sol.x)
ll_p = stats.poisson.logpmf(N, m).sum()
ll_bn = -sol.fun
print(f"Poisson:            lambda {m:.5f}                  logver {ll_p:.1f}   AIC {2 - 2 * ll_p:.1f}")
print(f"binomial negativa:  r {r_mv:.3f}  media {mu_mv:.5f}   logver {ll_bn:.1f}   AIC {4 - 2 * ll_bn:.1f}")
print(f"por momentos:       r {m * m / (v - m):.3f}")
print(f"razón de verosimilitudes 2·(BN - Poisson) = {2 * (ll_bn - ll_p):.1f}")

k = np.arange(len(obs))
esp_p = n * stats.poisson.pmf(k, m)
esp_bn = n * stats.nbinom.pmf(k, r_mv, r_mv / (r_mv + mu_mv))
print("\n k   observado    Poisson     BN")
for i in k:
    print(f"{i:2d}  {obs[i]:9d}  {esp_p[i]:9.1f}  {esp_bn[i]:9.1f}")

plt.figure(figsize=(8, 4.5))
plt.bar(k - 0.27, obs, 0.27, label="observado")
plt.bar(k, esp_p, 0.27, label="Poisson")
plt.bar(k + 0.27, esp_bn, 0.27, label="binomial negativa")
plt.yscale("log")
plt.xlabel("siniestros en el año")
plt.ylabel("pólizas (escala logarítmica)")
plt.legend()
plt.tight_layout()
plt.savefig("frecuencia.png", dpi=120)
plt.show()
```

2. Córrelo.

```
# Windows
python frecuencia.py

# macOS y Linux
python3 frecuencia.py
```

3. Cambia `r` a 0,5 y a 20 y vuelve a correrlo.

**Qué observar:** que la varianza ($0{,}1074$) supera a la media ($0{,}0988$). Que la Poisson espera 442 pólizas con dos siniestros y 15 con tres, cuando hay 700 y 50, y la binomial negativa acierta (703 y 58). Que su AIC es 276 puntos menor y recupera $r\approx1{,}16$ (el verdadero es 1,25). Con $r=20$ las dos casi coinciden.

## Modificaciones en cero

En los datos reales el número de ceros suele ser distinto del que predice la familia: hay quien no declara un golpe pequeño para no perder el descuento, o una parte de las pólizas que no puede tener siniestros. Se arregla **cambiando solo $p_0$** y reescalando el resto.

**Definición 6.9** (distribución modificada y truncada en cero). Dada una distribución de conteo $(p_k)$ con $p_0<1$ y un valor $p_0^M\in[0,1)$, la **modificada en cero** (*zero-modified*) es $p_k^M=c\,p_k$ para $k\ge1$, con $c=\dfrac{1-p_0^M}{1-p_0}$, y $p_0^M$ en cero. Con $p_0^M=0$ es la **truncada en cero** (*zero-truncated*); con $p_0^M>p_0$ se habla de **inflada en cero** (*zero-inflated*).

**Proposición 6.10** (momentos de la modificada en cero). $E[N^M]=c\,E[N]$ y $\operatorname{Var}(N^M)=c\,E[N^2]-c^2(E[N])^2$. Si $p_0^M\ge p_0$, entonces $N^M$ es la mezcla que vale $0$ con probabilidad $\pi=1-c$ y $N$ con probabilidad $1-\pi$.

**Demostración · [Proposición 6.10](https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html#tr06-mod-momentos).** Para $g$ con $g(0)=0$, $E[g(N^M)]=\sum_{k\ge1}g(k)\,c\,p_k=c\,E[g(N)]$. Con $g(k)=k$ y $g(k)=k^2$ salen la media y $E[(N^M)^2]=cE[N^2]$, y la varianza es el segundo momento menos el cuadrado de la media. En la mezcla, $P(0)=\pi+(1-\pi)p_0=1-c(1-p_0)=p_0^M$ y $P(k)=(1-\pi)p_k=cp_k$ para $k\ge1$; como $p_0^M\ge p_0$ es $c\le1$ y $\pi\ge0$. $\blacksquare$

∎

Si la familia es $(a,b,0)$, la modificada conserva la recurrencia $p_k^M=(a+b/k)p_{k-1}^M$ para $k\ge2$ (la clase $(a,b,1)$), porque el factor $c$ se cancela. Con una Poisson de media $0{,}5$ ($p_0=0{,}6065$):

| $p_0^M$ | $c$ | media | varianza | varianza / media |
|---|---|---|---|---|
| 0 (truncada) | 2,541 | 1,271 | 0,291 | 0,23 |
| 0,50 | 1,271 | 0,635 | 0,549 | 0,86 |
| 0,75 (inflada) | 0,635 | 0,318 | 0,376 | 1,18 |

Una Poisson inflada en cero es sobredispersa aunque no haya heterogeneidad de riesgos.

*Diagrama: La misma Poisson con tres probabilidades distintas en cero: las barras de k ≥ 1 se reescalan por el mismo factor* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html#06-diagrama-9))

> **Laboratorio interactivo: Modificación en cero: sube la probabilidad en cero y mira reescalarse las demás**
>
> Arrastra la barra del cero o usa el deslizador. La figura muestra la familia original y la modificada; la lectura da el factor $c$, la media, la varianza y el índice de dispersión. ¿Cuándo es sobredispersa una modificada?
>
> Arrastra la barra azul del cero o usa el deslizador. Las demás barras se multiplican todas por el mismo factor c.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html#06-lab-4

> **En la práctica.** Un sistema de tarificación suele ofrecer los dos conteos, Poisson y binomial negativa, y la versión inflada en cero (`statsmodels` la tiene como `ZeroInflatedPoisson`). Antes de elegir la más complicada, revisa la exposición y las variables que faltan: la mayor parte del «exceso de ceros» aparente desaparece cuando el modelo ya sabe cuánto tiempo estuvo asegurada cada póliza.

## Ejercicios

**Ejercicio 6.1** ★☆☆. La cartera base tiene $N\sim$ Poisson(50). Calcula $E[N]$, la desviación y el coeficiente de variación $\sqrt{\operatorname{Var}N}/E[N]$.

**Pista.** En una Poisson, media y varianza coinciden.

**Solución.** Media 50, desviación $\sqrt{50}=7{,}07$ y coeficiente de variación $0{,}141$.

**Ejercicio 6.2** ★☆☆. Con $r=1{,}25$ y $\mu=0{,}10$, calcula $a$, $b$, $p_0$ y $p_1$ con la recurrencia.

**Pista.** $p_0=(r/(r+\mu))^r$ y $p_1=(a+b)p_0$.

**Solución.** $a=0{,}1/1{,}35=0{,}074074$; $b=0{,}25a=0{,}018519$; $p_0=(1{,}25/1{,}35)^{1{,}25}=0{,}908281$; $p_1=(a+b)p_0=0{,}092593\cdot0{,}908281=0{,}084100$.

**Ejercicio 6.3** ★★☆. ¿Qué distribución es la de $a=-0{,}25$, $b=1{,}5$?

**Pista.** Comprueba $b=-a(m+1)$.

**Solución.** $b/(-a)=6=m+1$, así que $m=5$ y $q=-a/(1-a)=0{,}2$: binomial(5; 0,2), media $(a+b)/(1-a)=1$.

**Ejercicio 6.4** ★★☆. Demuestra con generatrices que si $N_1$ y $N_2$ son binomiales negativas independientes con el mismo $\mu/r$, su suma es binomial negativa. ¿Con qué parámetros?

**Pista.** Multiplica las generatrices $(1-\beta(z-1))^{-r_i}$.

**Solución.** Con $\beta=\mu_i/r_i$ común, $P_{N_1+N_2}(z)=(1-\beta(z-1))^{-(r_1+r_2)}$: binomial negativa de forma $r_1+r_2$ y media $\beta(r_1+r_2)=\mu_1+\mu_2$. Las 500 pólizas independientes del texto suman una de forma $500r$.

**Ejercicio 6.5** ★★☆. La mitad de la cartera tiene frecuencia 0,05 y la otra mitad 0,15, con Poisson dentro de cada grupo. Calcula la media, la varianza y la probabilidad de cero siniestros, y compárala con la Poisson(0,10).

**Pista.** Usa la varianza total y $p_0=E[e^{-\Theta}]$.

**Solución.** Media $0{,}10$; $\operatorname{Var}=0{,}10+0{,}0025=0{,}1025$. $p_0=\tfrac12(e^{-0{,}05}+e^{-0{,}15})=0{,}905968$, mayor que $e^{-0{,}10}=0{,}904837$: la mezcla tiene más ceros y más unos o dos.

**Ejercicio 6.6** ★★☆. Prueba que en toda Poisson mezclada $P(N=0)=E[e^{-\Theta}]\ge e^{-E[\Theta]}$.

**Pista.** La función $\theta\mapsto e^{-\theta}$ es convexa: usa Jensen ([cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html)).

**Solución.** Por Jensen, $E[e^{-\Theta}]\ge e^{-E[\Theta]}$, con igualdad solo si $\Theta$ es constante. Una mezcla tiene siempre al menos tantos ceros como la Poisson de la misma media.

**Ejercicio 6.7** ★★★. Demuestra que si $r\to\infty$ con $\mu$ fija, la binomial negativa converge a la Poisson($\mu$), y explica por qué con la mezcla.

**Pista.** Mira la generatriz $(1-\frac{\mu}{r}(z-1))^{-r}$.

**Solución.** $(1-\mu(z-1)/r)^{-r}\to e^{\mu(z-1)}$, la generatriz de la Poisson; la convergencia de generatrices en $[0,1]$ implica la de las probabilidades. En la mezcla, $\operatorname{Var}(\Theta)=\mu^2/r\to0$: todos los conductores se vuelven iguales.

**Ejercicio 6.8** ★★★. Para la Poisson truncada en cero, demuestra que la media es $\lambda/(1-e^{-\lambda})$ y que la varianza es menor que la media.

**Pista.** $c=1/(1-e^{-\lambda})$. Calcula $\operatorname{Var}-E$.

**Solución.** $E=c\lambda$ y $E[N^2]$ de la truncada $=c(\lambda+\lambda^2)$. Entonces $\operatorname{Var}=c(\lambda+\lambda^2)-c^2\lambda^2$ y $\operatorname{Var}-E=c\lambda^2-c^2\lambda^2=c\lambda^2(1-c)<0$ porque $c>1$.

## Con la IA

### Prompt para la IA: Diagnostica mi conteo

```
Te doy cuántas pólizas tienen 0, 1, 2 o más siniestros y la exposición media y su varianza. Calcula la media y la varianza, estima qué parte del exceso podría venir de la exposición, y dime qué familia probarías y qué comprobaciones harías antes de confiar en una binomial negativa. No supongas datos que no te di.
```

## La idea clave

La Poisson tiene varianza igual a la media; la binomial, menor; la binomial negativa, mayor. Las tres son exactamente las que cumplen $p_k=(a+b/k)p_{k-1}$, y el signo de $a$ dice cuál es cuál. Cuando cada póliza es Poisson pero su frecuencia varía como una gamma, el número de siniestros es binomial negativa y la varianza es la media más la varianza del riesgo. Antes de atribuir la sobredispersión a los conductores, descuenta lo que explican la exposición y las variables conocidas. La heterogeneidad común a toda la cartera no se diversifica. Y si los ceros no cuadran, se cambia $p_0$ y se reescala el resto.

*Una cartera heterogénea de pólizas Poisson se comporta como una binomial negativa.*

## Pruébate

### Pruébate

- **¿Qué familia de conteo tiene varianza menor que la media?**
  Respuesta: La binomial.
- **¿Qué recurrencia define la clase (a, b, 0)?**
  Respuesta: $p_k=(a+b/k)p_{k-1}$ para $k\ge1$.
- **¿Qué resulta de mezclar Poisson con una gamma?**
  Respuesta: Una binomial negativa.
- **¿Cuál es la varianza de una Poisson mezclada?**
  Respuesta: $E[\Theta]+\operatorname{Var}(\Theta)$.
- **¿Por qué una cartera con exposiciones distintas puede parecer sobredispersa?**
  Respuesta: Porque las medias de Poisson difieren entre pólizas, y eso ya es una mezcla.
- **¿Qué se cambia en una distribución modificada en cero?**
  Respuesta: $p_0$, y las demás probabilidades se multiplican por el mismo factor.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la distribución de Delaporte o la Poisson-inversa gaussiana y cuándo se usan en seguros?
   Pista: busca «Poisson-inverse Gaussian claim counts».
2. ¿Qué es la casi verosimilitud (*quasi-likelihood*) y cómo corrige una Poisson sobredispersa sin suponer una distribución?
   Pista: busca «quasi-Poisson».
3. ¿Qué es el hambre de bonus (*hunger for bonus*) y cómo altera la frecuencia declarada?
   Pista: busca «bonus hunger insurance».
4. ¿Qué es la clase (a, b, 1) completa, incluida la distribución logarítmica?
   Pista: busca «(a,b,1) class of distributions».

## Para saber más

### Para saber más

- [Clase (a, b, 0) (Wikipedia)](https://en.wikipedia.org/wiki/%28a%2Cb%2C0%29_class_of_distributions) · la recurrencia y sus tres familias, en inglés
- [Binomial negativa (Wikipedia)](https://en.wikipedia.org/wiki/Negative_binomial_distribution) · las parametrizaciones (ojo: hay varias)
- [SciPy: nbinom](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.nbinom.html) · los parámetros n y p de Python
- [Sobredispersión (Wikipedia)](https://en.wikipedia.org/wiki/Overdispersion) · causas y diagnóstico, en inglés
- [statsmodels: Poisson inflada en cero](https://www.statsmodels.org/stable/generated/statsmodels.discrete.count_model.ZeroInflatedPoisson.html) · el ajuste con ceros de más
- [Probabilidad: modelos discretos](https://aaramirez.github.io/mate-probabilidad/08-modelos-discretos.html) · Poisson, binomial y binomial negativa desde cero
