# Teoría del riesgo

> La matemática de las pérdidas aleatorias: utilidad esperada y seguro óptimo, principios de prima, modelos individual y colectivo con Panjer y la transformada rápida de Fourier, tarificación con GLM, credibilidad y *bonus-malus*, reservas estocásticas, reaseguro y solvencia, teoría de la ruina de Cramér-Lundberg, valores extremos y catástrofes, valor en riesgo, medidas coherentes y agregación del capital de solvencia.

Autor: Alexander A. Ramírez M.. Licencia: CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es). Sitio: https://aaramirez.github.io/mate-teoria-del-riesgo/

---

# Tabla de contenido

*Los 20 capítulos con sus secciones y sus laboratorios.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-teoria-del-riesgo/temario.html.

El material de Matemática está en proceso de curado: puede tener errores.

## Parte 1 · Decidir ante el riesgo

Por qué alguien paga más que la pérdida esperada para asegurarse, y cuánto cobra el asegurador.

### 01. Decisiones bajo incertidumbre y utilidad esperada

Del criterio del valor esperado a la utilidad esperada, y cómo se construye una función de utilidad.

- Utilidad, riesgo e incertidumbre: tres palabras distintas
- El criterio del valor esperado y la paradoja de San Petersburgo
- Los axiomas de von Neumann y Morgenstern y el teorema de la utilidad esperada
- Construir la función de utilidad de una persona con loterías
- La desigualdad de Jensen y la relación entre riesgo y valor esperado

**Laboratorios**

- San Petersburgo: juega miles de partidas y mira cómo el promedio no se estabiliza
- La paradoja de Allais: elige entre dos pares de loterías y mira si tus elecciones violan el axioma de independencia
- Elige entre pares de loterías y mira construirse tu función de utilidad punto por punto
- Jensen en una curva: mueve la lotería y mira la cuerda quedar bajo la utilidad cóncava y el equivalente cierto por debajo de la media

**Prácticas**

- Simula en NumPy la paradoja de San Petersburgo con 10³, 10⁵ y 10⁷ juegos. Qué observar: que la media muestral sigue creciendo como el logaritmo del número de juegos

**La idea clave:** Una persona con utilidad cóncava prefiere un monto seguro a una apuesta con la misma media.

### 02. Aversión al riesgo, prima máxima y seguro óptimo

Las funciones de utilidad clásicas, la medida de Arrow-Pratt y por qué el deducible es el contrato óptimo.

- Funciones de utilidad lineal, exponencial, logarítmica y de potencia fraccionaria
- Aversión absoluta y relativa de Arrow-Pratt
- La prima máxima que pagaría el asegurado
- La prima mínima que aceptaría el asegurador
- El teorema del seguro óptimo: el deducible (demostración)

**Laboratorios**

- Familias de utilidad lado a lado: compara la exponencial, la logarítmica y la de potencia y su aversión absoluta según la riqueza
- Mueve la aversión al riesgo y el tamaño de la pérdida y mira la prima máxima separarse de la pérdida esperada
- Zona de negociación: mueve la riqueza y la aversión del asegurador y mira el intervalo entre su prima mínima y la máxima del asegurado
- Compara un seguro proporcional y uno con deducible de igual prima y mira cuál deja más utilidad

**Prácticas**

- Con SymPy, despeja la prima máxima para utilidad exponencial y pérdida exponencial, y verifica con SciPy para utilidad logarítmica. Qué observar: que con utilidad exponencial la prima no depende del patrimonio

**La idea clave:** Entre los contratos de igual prima, el deducible es el que más reduce el riesgo del asegurado.

### 03. Principios de cálculo de primas

Prima pura, recargo de seguridad y las reglas que convierten una distribución de pérdida en un precio.

- Prima pura y por qué no basta: con ella la ruina es segura (se demuestra en el capítulo 13)
- Recargo de seguridad
- Principios del valor esperado, de la varianza y de la desviación estándar
- Principio de utilidad cero y principio exponencial
- Principio de Esscher
- Propiedades deseables: no excesiva, aditiva, invariante a la escala, consistente

**Laboratorios**

- Recargo de seguridad: mueve el recargo y mira, en una cartera simulada con semilla, la frecuencia con que la prima no alcanza
- Transformada de Esscher: mueve h y mira la distribución reponderada inclinarse hacia la cola
- Elige una distribución de pérdida y compara las primas de cada principio en una sola gráfica
- Propiedades a prueba: elige un principio y una propiedad y mira el contraejemplo cuando no la cumple

**Prácticas**

- Calcula en Python la prima de Esscher de una pérdida gamma para varios h. Qué observar: que en h = 0 es la prima pura y que crece con h

**La idea clave:** Un principio de prima es una función de la distribución de la pérdida, y sus propiedades deciden cuál conviene.

## Parte 2 · Pérdidas agregadas

La distribución del total de siniestros de una cartera, póliza por póliza o siniestro por siniestro.

### 04. Teoría individual del riesgo

La suma de las pérdidas de n pólizas independientes: convoluciones, funciones generatrices y aproximación normal.

- La variable de pérdida individual: mezcla de un átomo en cero y una severidad
- Media, varianza, sesgo, generatriz de momentos y de probabilidades
- Suma de variables discretas, continuas y mixtas: convoluciones
- La distribución del monto agregado del modelo individual
- El teorema central del límite aplicado y el margen de error de la aproximación
- Prima pura y prima de seguridad para un seguro de vida de grupo

**Laboratorios**

- El átomo en cero: mueve la probabilidad de siniestro y la severidad y mira la media y la varianza de la pérdida de una póliza
- Convoluciona paso a paso las pérdidas de diez pólizas y mira la distribución agregada tomar forma
- Generatrices de probabilidades: multiplica las de las pólizas y mira el polinomio de la suma y sus coeficientes
- Compara la distribución exacta con la normal y mira dónde falla: en la cola derecha

**Prácticas**

- Calcula en NumPy la distribución exacta del total de un grupo pequeño con `numpy.convolve` y compárala con la aproximación normal. Qué observar: el error en el percentil 99

**La idea clave:** El total de una cartera se calcula por convolución, y la normal subestima la cola cuando las pérdidas son sesgadas.

### 05. Distribuciones de la cuantía de la reclamación

Las familias para modelar el monto de un siniestro y cómo cambian con deducibles y límites.

- Exponencial, gamma, lognormal y Weibull
- Pareto simple, Pareto generalizada y Burr
- Colas ligeras y pesadas: momentos que existen y que no
- La función de exceso medio e(d)
- Deducibles, límites y coaseguro: la pérdida por pago y por siniestro
- Ajuste por máxima verosimilitud y comparación de familias

**Laboratorios**

- Superpone las colas de varias familias en escala logarítmica y mira cuál decae más lento
- Momentos que no existen: con una Pareto de α cercano a 2, mira la varianza muestral saltar sin estabilizarse en repeticiones con semilla
- Mueve el deducible y mira la distribución del pago y su exceso medio
- Límite y coaseguro: agrega un tope y un porcentaje y mira la pérdida por pago y por siniestro
- Ajuste por máxima verosimilitud: ajusta cuatro familias a la misma muestra y compáralas en gráficos cuantil-cuantil

**Prácticas**

- Ajusta con `fitdistrplus` en R una lognormal, una gamma y una Pareto a un conjunto público de siniestros (por ejemplo, `danishuni` de `CASdatasets`) y compara sus AIC. Qué observar: cuál ajusta mejor la cola

**La idea clave:** La familia de la severidad se elige por la cola, porque es la cola la que arruina a la aseguradora.

### 06. Distribuciones del número de siniestros

Poisson, binomial y binomial negativa, la clase (a, b, 0) y la mezcla que explica la sobredispersión.

- Poisson, binomial y binomial negativa
- La clase (a, b, 0) y la recurrencia que la define
- Mezclas: Poisson con parámetro gamma da binomial negativa (demostración)
- Sobredispersión y heterogeneidad de la cartera
- Modificaciones en cero

**Laboratorios**

- La clase (a, b, 0): mueve a y b y mira qué distribución resulta y cuándo deja de ser válida
- Mezcla Poisson con parámetros distintos y mira aparecer la binomial negativa
- Sobredispersión: compara la media y la varianza de una cartera heterogénea y mira la Poisson quedarse corta
- Modificación en cero: sube la probabilidad en cero y mira reescalarse las demás

**Prácticas**

- Simula en NumPy una cartera heterogénea con parámetros gamma y ajusta Poisson y binomial negativa al número de siniestros. Qué observar: que la varianza supera a la media y solo la binomial negativa lo captura

**La idea clave:** Una cartera heterogénea de pólizas Poisson se comporta como una binomial negativa.

### 07. Teoría colectiva del riesgo

Sumas aleatorias de siniestros: Poisson compuesta, binomial negativa compuesta, Panjer y las aproximaciones.

- El modelo colectivo: S = X₁ + … + X_N
- Media, varianza, sesgo y generatriz de momentos de una suma aleatoria (demostración)
- La Poisson compuesta y su cierre bajo sumas independientes
- Poisson compuesta con parámetro aleatorio y la binomial negativa compuesta
- La recursión de Panjer (demostración)
- La transformada rápida de Fourier: la generatriz de probabilidades evaluada en las raíces de la unidad, la severidad discretizada, el relleno con ceros y el error por aliasing (demostración)
- Aproximaciones: normal, gamma trasladada y normal-potencia
- Comparación del modelo individual y del colectivo

**Laboratorios**

- Suma aleatoria: simula con semilla N y luego los montos y compara la media y la varianza de S con las fórmulas
- Cierre de la Poisson compuesta: suma dos carteras y mira que el resultado es otra Poisson compuesta con la severidad mezclada
- Panjer en vivo: mueve λ y la severidad y mira construirse la distribución agregada
- FFT frente a Panjer: mueve el tamaño de la malla y el relleno con ceros y mira la masa de la cola volver al inicio por aliasing hasta que las dos distribuciones coinciden
- Compara la exacta con la normal y la gamma trasladada en el percentil que elijas

**Prácticas**

- Calcula con `actuar::aggregateDist` en R la distribución agregada por Panjer, por simulación y por aproximación normal. Qué observar: cuál se acerca más en el percentil 99,5
- Calcula en NumPy la distribución agregada de una Poisson compuesta con `numpy.fft` sobre la severidad discretizada y compárala con Panjer. Qué observar: que coinciden con suficiente relleno de ceros y que la FFT es mucho más rápida cuando λ es grande

**La idea clave:** Con la recursión de Panjer, la distribución de una suma aleatoria se calcula exacta en un número finito de pasos.

## Parte 3 · Aprender de los datos: tarifa, experiencia y reservas

La prima según el perfil de cada asegurado, corregida por su propia historia, y lo que la cartera ya debe por los siniestros ocurridos.

### 08. Primas a priori: tarificación con modelos lineales generalizados

Frecuencia con Poisson y severidad con gamma, la exposición como *offset* y la tarifa multiplicativa como un GLM con enlace logarítmico.

- Primas a priori y a posteriori: el perfil antes de la experiencia
- La familia exponencial de dispersión y el enlace logarítmico (la teoría del modelo lineal generalizado está en Modelos lineales)
- Frecuencia con Poisson y la exposición como *offset*
- Severidad con gamma, ajustada solo sobre las pólizas con siniestro
- La prima pura como frecuencia por severidad, y la Tweedie como Poisson compuesta de gammas (demostración)
- Relatividades y tarifa multiplicativa; con enlace canónico, las primas ajustadas suman los siniestros observados (demostración)
- Devianza, sobredispersión y comparación de modelos

**Laboratorios**

- Con y sin *offset*: ajusta la frecuencia ignorando la exposición y mira el sesgo en las pólizas de pocos meses
- Tweedie: mueve el parámetro de potencia entre 1 y 2 y mira la masa en cero y la cola del costo por póliza
- Tarifa multiplicativa: activa variables tarifarias (edad, zona, potencia) y mira cambiar las relatividades y la prima de cinco perfiles
- Equilibrio de la cartera: compara la suma de las frecuencias ajustadas con los siniestros observados con enlace canónico y con otro enlace
- Devianza: agrega y quita variables y mira moverse la devianza y el AIC

**Prácticas**

- Ajusta en R (`glm` con familias `poisson` y `Gamma`) o en Python (`statsmodels`) la frecuencia y la severidad de `freMTPL2freq` y `freMTPL2sev` de `CASdatasets`, con la exposición como *offset*. Qué observar: que la suma de las frecuencias ajustadas iguala el número de siniestros observado

**La idea clave:** Una tarifa multiplicativa es un GLM con enlace logarítmico, y con Poisson la cartera queda en equilibrio: las primas suman los siniestros.

### 09. Teoría de la credibilidad y sistemas *bonus-malus*

Cuánto pesa la experiencia propia frente a la de la cartera: fluctuación limitada, Bühlmann, Bühlmann-Straub, su lectura bayesiana y el *bonus-malus* como cadena de Markov.

- El problema: un grupo pequeño con un año malo, ¿es mal riesgo o mala suerte?
- Credibilidad clásica (fluctuación limitada): el estándar de credibilidad completa y la regla de la raíz cuadrada
- La prima bayesiana: Poisson-gamma, normal-normal y las familias conjugadas en que la prima a posteriori es lineal (demostración)
- El modelo de Bühlmann: la mejor aproximación lineal a la prima bayesiana y Z = n / (n + k) (demostración)
- Bühlmann-Straub con exposiciones distintas y la estimación empírica de los parámetros estructurales
- Sistemas *bonus-malus* como cadena de Markov: matriz de transición y distribución estacionaria (las cadenas de Markov están en Procesos estocásticos)
- La eficiencia de un *bonus-malus*: elasticidad de Loimaranta y el hambre de bonificación

**Laboratorios**

- Factor de credibilidad: mueve los años de experiencia y la varianza entre grupos y mira cuánto pesa la experiencia propia en la prima
- Fluctuación limitada: mueve la precisión y el nivel de confianza y mira cuántos siniestros exige la credibilidad completa
- Bayes y Bühlmann lado a lado: con Poisson-gamma, mira coincidir la prima bayesiana y la de credibilidad; cambia la previa a una no conjugada y mira separarse
- *Bonus-malus*: diseña las reglas de subida y bajada de nivel y mira la cartera converger a la distribución estacionaria
- Hambre de bonificación: elige el monto de un siniestro pequeño y mira si al asegurado le conviene declararlo según su nivel

**Prácticas**

- Estima en R con `actuar::cm` el modelo de Bühlmann-Straub sobre el conjunto `hachemeister` y calcula la prima de credibilidad de cada estado. Qué observar: que los estados con más exposición quedan más cerca de su propia experiencia

**La idea clave:** La prima de credibilidad es la mejor aproximación lineal a la prima bayesiana: un promedio ponderado entre tu historia y la de la cartera.

### 10. Reservas estocásticas: triángulos, *chain ladder*, Mack y *bootstrap*

Lo que ya se debe por siniestros ocurridos, incluidos los no avisados (IBNR), estimado con un modelo que también dice cuánto puede equivocarse.

- El triángulo de desarrollo: años de ocurrencia, de desarrollo y calendario; reserva de pendientes e IBNR
- *Chain ladder* como algoritmo y como estimador: los factores de desarrollo ponderados
- El modelo de Mack: supuestos, factores insesgados (demostración) y error cuadrático medio de predicción
- Error de proceso y error de estimación
- El modelo de Poisson sobredisperso: un GLM que reproduce las reservas del *chain ladder* (demostración)
- *Bootstrap* de residuos de Pearson: la distribución completa de la reserva
- Bornhuetter-Ferguson como credibilidad entre la experiencia y una siniestralidad a priori
- Percentiles, margen de riesgo y el horizonte de un año

**Laboratorios**

- Del pago al triángulo: agrupa siniestros por año de ocurrencia y de desarrollo y mira armarse el triángulo y completarse con *chain ladder*
- Mack: cambia un solo factor atípico y mira crecer el error estándar de cada año y del total
- *Chain ladder* y Poisson sobredisperso: ajusta el GLM y mira coincidir las reservas celda por celda
- *Bootstrap*: remuestrea residuos con semilla y mira formarse la distribución de la reserva y su percentil 99,5 %
- Bornhuetter-Ferguson: mueve la siniestralidad a priori y mira el peso que recibe en cada año de ocurrencia

**Prácticas**

- Con `ChainLadder` en R (`MackChainLadder` y `BootChainLadder`) o con *chainladder* en Python, analiza el triángulo de ejemplo `RAA`. Qué observar: si Mack y el *bootstrap* dan errores estándar parecidos y por qué el año más reciente tiene el mayor coeficiente de variación

**La idea clave:** *Chain ladder* es un estimador con un modelo detrás, y por eso su reserva viene con un error que se puede calcular.

## Parte 4 · Reaseguro, solvencia y ruina

Repartir el riesgo con otra aseguradora, decidir cuánto retener y medir la probabilidad de que el capital no alcance, en un año o algún día.

### 11. El reaseguro: formas y primas

Contratos proporcionales y no proporcionales, su efecto en la distribución retenida y su prima.

- Principios de la división de los riesgos y el pleno de retención
- Reaseguro proporcional: cuota parte y excedente
- Reaseguro no proporcional: exceso de pérdida y *stop loss*
- Prima de reaseguro según la modalidad
- Varianza de los siniestros a cargo del cedente y del reasegurador
- Teorema: el *stop loss* minimiza la varianza retenida para una prima dada (demostración)

**Laboratorios**

- Elige el contrato y la retención y mira cómo se corta la distribución de lo retenido y lo cedido
- Excedente: fija el pleno y mira la proporción cedida de cada póliza según su suma asegurada
- *Stop loss*: mueve la prioridad y mira la prima de reaseguro y la varianza retenida en una misma gráfica
- Cuota parte frente a exceso de pérdida con la misma prima: compara las varianzas retenidas

**Prácticas**

- Simula en NumPy la cartera con exceso de pérdida por siniestro y calcula la prima pura del reasegurador. Qué observar: cuánto baja la varianza retenida al bajar la prioridad

**La idea clave:** El reaseguro no cambia el riesgo total, cambia quién lo lleva y con qué forma.

### 12. La solvencia del asegurador y la retención óptima

La probabilidad de que el capital alcance en un período y cómo fijar plenos óptimos por línea.

- Solvencia en un período: capital, prima y probabilidad de insuficiencia
- Relaciones entre reaseguro, utilidad y solvencia
- El problema de los plenos óptimos de retención de De Finetti
- Retención óptima por línea de seguro con restricción de solvencia
- Cambio de capital frente a compra de reaseguro

**Laboratorios**

- Insuficiencia en un período: mueve capital y prima y mira la parte de la cola de la pérdida que supera ambos
- Mueve el capital inicial y la retención y mira la probabilidad de insolvencia en la superficie que forman
- Plenos de De Finetti: mueve el recargo y la varianza de cada línea y mira la retención óptima de cada una
- Capital o reaseguro: compara el costo de bajar la probabilidad de insolvencia con capital propio y con reaseguro

**Prácticas**

- Resuelve con `scipy.optimize.minimize` las retenciones de tres líneas que maximizan la ganancia esperada con una probabilidad de insolvencia fija. Qué observar: que la retención crece con el recargo de cada línea

**La idea clave:** Retener más deja más ganancia y más riesgo: la retención óptima equilibra ambos bajo una cota de solvencia.

### 13. El problema de la ruina y el modelo de Cramér-Lundberg

El proceso de excedente, el coeficiente de ajuste y la desigualdad de Lundberg.

- El proceso de excedente con llegadas de Poisson (el proceso de Poisson está en Procesos estocásticos)
- Probabilidad de ruina y la condición de beneficio neto
- El coeficiente de ajuste
- La desigualdad de Lundberg por martingalas (demostración)
- Siniestros exponenciales: la probabilidad de ruina exacta
- La fórmula de Pollaczek-Khinchine y el déficit en la ruina
- El modelo a tiempo discreto

**Laboratorios**

- Trayectorias del excedente: mueve el capital inicial y el recargo y mira cuántas se arruinan
- Condición de beneficio neto: baja el recargo a cero y mira todas las trayectorias arruinarse tarde o temprano
- El coeficiente de ajuste: mira la raíz de la ecuación de Lundberg como cruce de dos curvas y muévela con el recargo
- Compara la probabilidad de ruina simulada con la cota de Lundberg
- Déficit en la ruina: mira la distribución de cuánto queda bajo cero en el momento de la ruina

**Prácticas**

- Calcula el coeficiente de ajuste con `scipy.optimize.brentq` y estima la probabilidad de ruina por simulación en NumPy. Qué observar: que la simulación queda siempre bajo la cota de Lundberg

**La idea clave:** Con colas ligeras, la probabilidad de ruina decae exponencialmente con el capital inicial.

### 14. Teoría de la ruina para distribuciones con colas pesadas

Cuando no existe el coeficiente de ajuste: distribuciones subexponenciales y su ruina asintótica.

- Por qué Lundberg falla con Pareto y lognormal
- Distribuciones subexponenciales: el máximo domina la suma
- La distribución de la cola integrada
- Asintótica de la probabilidad de ruina en el caso subexponencial
- Ruina por un único siniestro grande

**Laboratorios**

- Mismo recargo y misma media, severidad exponencial o Pareto: mira cómo decae la ruina con el capital en escala logarítmica
- Contraejemplo: intenta calcular el coeficiente de ajuste con una Pareto y mira la generatriz de momentos crecer sin límite
- Suma de siniestros Pareto: mira la fracción de la suma que aporta el mayor
- Cola integrada: mueve el capital y compara la aproximación subexponencial con la ruina simulada

**Prácticas**

- Estima por simulación la probabilidad de ruina con siniestros Pareto para varios capitales y compárala con la aproximación subexponencial. Qué observar: que decae como una potencia, no como una exponencial

**La idea clave:** Con colas pesadas, la ruina no llega por acumulación de siniestros sino por uno solo enorme.

## Parte 5 · Extremos y catástrofes

Modelar lo que casi nunca pasa: el siniestro más grande y el evento que golpea a miles de pólizas a la vez.

### 15. Fluctuaciones de los máximos y teoría de valores extremos

Las leyes límite de los máximos y sus dominios de atracción.

- Probabilidades límite para máximos normalizados
- El teorema de Fisher-Tippett-Gnedenko (la convergencia débil está en Probabilidades avanzadas)
- Las tres familias, Gumbel, Fréchet y Weibull, y la distribución GEV
- Dominios máximos de atracción y su caracterización
- Qué distribuciones caen en cada dominio

**Laboratorios**

- Normalizar el máximo: mueve las constantes de centrado y escala y mira cuándo la distribución del máximo deja de degenerarse
- Toma máximos de bloques de una distribución que elijas y mira su histograma normalizado acercarse a una GEV
- Un solo parámetro: mueve ξ en la GEV y mira pasar de Weibull a Gumbel y a Fréchet
- Juego de dominios: elige una distribución, predice su dominio de atracción y compruébalo con su cola

**Prácticas**

- Simula en NumPy máximos de bloques de normales, exponenciales y Pareto y ajusta una GEV con `scipy.stats.genextreme`. Qué observar: el signo del parámetro de forma en cada caso

**La idea clave:** Como la normal para las sumas, la GEV es el único límite posible para los máximos.

### 16. Eventos extremos: análisis de datos y métodos estadísticos

Máximos por bloques, excesos sobre un umbral y la Pareto generalizada.

- Máximos por bloques y ajuste de la GEV
- Excesos sobre un umbral y el teorema de Pickands-Balkema-de Haan
- Elegir el umbral: el gráfico de exceso medio
- El estimador de Hill del índice de cola
- Niveles de retorno y períodos de retorno

**Laboratorios**

- Mueve el umbral sobre unos datos de siniestros y mira el ajuste de la Pareto generalizada y la estabilidad de sus parámetros
- Gráfico de exceso medio: busca el umbral desde el cual la línea se vuelve recta
- El gráfico de Hill: busca la meseta
- Nivel de retorno: elige el período y mira el nivel de siniestro y su banda de confianza crecer

**Prácticas**

- Ajusta en R con `evd::fpot` una Pareto generalizada a los siniestros daneses de incendio y calcula el nivel de retorno a 100 años. Qué observar: lo sensible que es al umbral elegido

**La idea clave:** Para extrapolar a la cola se modelan solo los excesos sobre un umbral alto.

### 17. Modelos de catástrofes: curvas de excedencia, PML y bonos catastróficos

Un catálogo de eventos con su frecuencia y su severidad, las curvas OEP y AEP, el período de retorno y cómo se transfiere la cola al reaseguro y al mercado de capitales.

- Por qué una catástrofe rompe la independencia: muchos siniestros por un solo evento
- El catálogo de eventos: frecuencia de Poisson y severidad por evento a partir de peligro, vulnerabilidad y exposición (los modelos comerciales están en Ciencia de datos actuariales)
- La tabla de pérdidas por evento y las curvas de excedencia de ocurrencia (OEP) y agregada (AEP) (demostración de la OEP con llegadas de Poisson)
- Período de retorno, pérdida máxima probable (PML) y pérdida anual promedio
- Reaseguro de catástrofes: capas de exceso de pérdida por evento, reinstalaciones y su prima
- Bonos catastróficos: disparadores de indemnización, de índice y paramétricos, la pérdida esperada del inversionista y el riesgo de base
- Incertidumbre primaria y secundaria: la cola del propio modelo

**Laboratorios**

- Catálogo en vivo: mueve la tasa de eventos y la severidad y mira separarse las curvas OEP y AEP
- Período de retorno: elige 100, 200 o 250 años y lee el PML en cada curva
- Capa por evento: fija prioridad, límite y reinstalaciones y mira la pérdida esperada de la capa y su prima
- Bono catastrófico: elige el disparador y el umbral y mira la probabilidad de que el inversionista pierda el principal
- Riesgo de base: compara el pago de un disparador paramétrico con la pérdida real de la cartera de hogar en eventos simulados con semilla

**Prácticas**

- Simula en NumPy un catálogo de 10 000 años con eventos Poisson y severidades de Pareto generalizada y construye las curvas OEP y AEP. Qué observar: que la AEP queda siempre por encima de la OEP y que la diferencia crece cuando los eventos son frecuentes

**La idea clave:** Una curva de excedencia traduce un catálogo de catástrofes en la probabilidad anual de superar cada pérdida, y el PML es solo un punto de ella.

## Parte 6 · Medidas de riesgo y capital

Resumir una distribución de pérdidas en un número de capital, y sumar los capitales de todos los riesgos de la compañía.

### 18. Métodos de medición de riesgo: valor en riesgo y pérdida máxima

El VaR como cuantil, sus tres métodos de cálculo y la pérdida máxima como alternativa.

- El valor en riesgo como cuantil de la pérdida
- VaR delta-normal y el método de varianza-covarianza
- Simulación histórica
- Simulación estocástica (Monte Carlo)
- La pérdida máxima: definición y modelación
- Comparación entre VaR y pérdida máxima, y su uso en situaciones financieras

**Laboratorios**

- Mueve el nivel de confianza sobre una distribución de pérdidas y mira el VaR y la cola que deja fuera
- Delta-normal paso a paso: pesos, volatilidades y correlaciones se combinan en la varianza de la cartera y en el VaR
- Una cartera con colas pesadas: compara el VaR normal, el histórico y el de Monte Carlo
- Pérdida máxima frente a VaR: míralas sobre la misma distribución y cómo cambian con el horizonte

**Prácticas**

- Calcula con NumPy y `pandas` el VaR al 99 % de una cartera de dos acciones con precios públicos por los tres métodos. Qué observar: cuál da el valor más alto y por qué

**La idea clave:** El VaR dice cuánto se puede perder en un día malo, pero no cuánto en uno peor.

### 19. Teoría de riesgo coherente

Los axiomas de Artzner y coautores, por qué el VaR no los cumple y qué medidas sí.

- Posiciones aceptables y conjuntos de aceptación
- Los cuatro axiomas: monotonía, invariancia por traslación, homogeneidad y subaditividad
- Un contraejemplo: el VaR no es subaditivo
- *Expected shortfall* y TVaR como medidas coherentes (demostración)
- Teorema de representación: el máximo sobre escenarios generalizados
- Noción geométrica del riesgo y medidas basadas en cuantiles: espectrales y de distorsión
- Riesgo en mercados incompletos (la completitud del mercado está en Finanzas cuantitativas)

**Laboratorios**

- Axiomas a prueba: elige una medida de riesgo y comprueba con carteras de ejemplo cuál de los cuatro axiomas cumple
- Dos bonos con riesgo de impago: mira el VaR de la cartera superar la suma de los VaR individuales
- *Expected shortfall*: mueve el nivel y mira el promedio de la cola por encima del VaR
- Escenarios generalizados: agrega escenarios y mira la medida como el peor valor esperado entre ellos
- Elige una función de distorsión y mira qué peso da a cada parte de la cola

**Prácticas**

- Calcula en NumPy el VaR y el *expected shortfall* al 97,5 % de las pérdidas simuladas de dos créditos y de su suma. Qué observar: que el ES de la suma nunca supera la suma de los ES y el VaR sí puede

**La idea clave:** Una medida de riesgo coherente premia la diversificación; el VaR no siempre lo hace.

### 20. Agregación del capital de solvencia: módulos, correlaciones y diversificación

El capital de solvencia obligatorio por módulos con matrices de correlación, cuánto ahorra la diversificación, dónde deja de valer y qué hace un modelo interno.

- Del capital de un riesgo al de la compañía: el SCR como VaR al 99,5 % a un año
- La fórmula estándar de Solvencia II: módulos, submódulos y la raíz de una forma cuadrática con matriz de correlación
- Por qué la fórmula es exacta para riesgos normales o elípticos y aproximada para los demás (demostración)
- Beneficio de diversificación y sus límites: matrices que no son semidefinidas positivas, correlación en la cola y riesgos que se suman
- Capital por modelo interno: simular la distribución conjunta de las pérdidas y leer el cuantil
- Dependencia en las colas y reparto del capital entre líneas de negocio: las cópulas y la asignación de Euler están en Matemática del riesgo financiero
- Del SCR al índice de solvencia y al capital mínimo (MCR)

**Laboratorios**

- Matriz de correlación: mueve las correlaciones entre módulos y mira el SCR total y el beneficio de diversificación
- Fórmula frente a simulación: con riesgos de colas pesadas, compara la raíz cuadrática con el cuantil 99,5 % simulado de la suma
- Matriz imposible: elige correlaciones y mira cuándo deja de ser semidefinida positiva y el SCR pierde sentido
- Dependencia en la cola: con la misma correlación lineal, mira cómo cambia el cuantil 99,5 % de la suma
- Índice de solvencia: mueve los fondos propios y los módulos y mira cuándo baja del 100 %

**Prácticas**

- Calcula en NumPy el SCR de la fórmula estándar con cinco módulos y compáralo con el cuantil 99,5 % de una simulación con marginales lognormales y la misma correlación. Qué observar: cuándo la fórmula subestima el capital

**La idea clave:** La fórmula estándar suma capitales como desviaciones estándar: la diversificación es real, pero solo tan grande como la correlación que se supone.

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

---

# Principios de cálculo de primas

*Una mutual que cobra exactamente lo que espera pagar (75 000 al año) pierde casi la mitad de los años y, a la larga, se arruina. Con un 20 % de recargo cobra 90 000 y solo el 12,6 % de los años la prima no alcanza. El capítulo define las reglas que convierten una distribución de pérdida en un precio (valor esperado, varianza, desviación estándar, utilidad cero, exponencial y Esscher), demuestra sus propiedades y enseña, con contraejemplos, cuáles se rompen y por qué eso decide cuál usar. Los datos son ficticios.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html.

El material de Matemática está en proceso de curado: puede tener errores.

En los dos primeros capítulos, Eloísa Prado decidía: sabía cuánto estaba dispuesta a pagar por asegurar su auto. Ahora el problema es del otro lado. La mutual conoce la distribución de lo que va a pagar y tiene que ponerle un precio antes de saber qué va a pasar. Ese precio se calcula con una **regla**, y la regla se elige: distintas reglas dan distintos precios para la misma pérdida, y algunas tienen consecuencias que nadie aceptaría.

**Observación 3.1** (el caso de Mutual Ejemplo). **Mutual Ejemplo** es una mutual pequeña (ficticia) de 500 vehículos, propiedad de sus socios; **Belisario Montilla** es su único actuario y **Eloísa Prado**, una socia. El número de siniestros al año es Poisson de media 50 y cada monto es una gamma de forma 2 y escala 750, con media 1 500 dólares. La pérdida esperada del año es 75 000.

> **Imagínalo así.** Un comerciante que vende paraguas a precio de costo recupera, en promedio, lo que gasta. Pero el promedio no paga las cuentas de un mes malo: basta una racha de ventas flojas para quedarse sin caja. Cobrar un margen no es solo ganar: es tener con qué aguantar la variación. La prima de un seguro es igual, con la diferencia de que el «costo» de lo vendido se conoce después de venderlo.

## Prima pura y por qué no basta: con ella la ruina es segura (se demuestra en el capítulo 13)

Sea $X\ge0$ la pérdida que cubre un contrato. La **prima pura** (*pure premium*, *net premium*) es su valor esperado, $E[X]$: lo que se paga en promedio. Una **prima** (*premium*) es el precio $\pi$ que se cobra, y una regla que asigna un precio a cada distribución de pérdida se llama **principio de cálculo de primas** (*premium principle*).

**Definición 3.2** (principio de prima). Un principio de prima es una función $H$ que a cada variable de pérdida $X$ de una clase dada (las de cierto momento finito) le asigna un número $\pi[X]=H[X]\in[0,\infty]$ que depende **solo de la distribución** de $X$. La diferencia $\pi[X]-E[X]$ es el **recargo de seguridad** (*safety loading*) y $\theta=\pi[X]/E[X]-1$, el recargo relativo.

Que dependa solo de la distribución es un supuesto fuerte: dos pólizas con la misma distribución cuestan lo mismo, aunque una sea de una persona rica y otra de una pobre, y aunque una pérdida esté correlacionada con lo demás que tiene la aseguradora y la otra no.

*Diagrama: **De la pérdida al precio.** El principio $H$ recibe una distribución y devuelve un número. El precio se descompone en la prima pura $E[X]$ más un recargo; las cinco familias de reglas del capítulo se diferencian en cómo calculan el recargo.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#03-diagrama-1))

¿Por qué no cobrar $E[X]$? La **ley de los grandes números** (*law of large numbers*) dice que el promedio de muchas pérdidas independientes se acerca a $E[X]$, y de ahí podría parecer que la prima pura basta. El error está en que la mutual no vive del promedio: vive de una **reserva** (*surplus*, el dinero disponible) que sube con las primas y baja con los pagos, y que no puede bajar de cero.

$$
U(t)=u+ct-S(t),\tag{3.1}
$$

donde $u=20\,000$ es el capital inicial, $c=(1+\theta)\lambda\mu$ la prima anual, $S(t)$ el total pagado hasta $t$, $\lambda=50$ y $\mu=1\,500$. Con $\theta=0$ la diferencia $ct-S(t)$ tiene media cero: es un **paseo al azar sin deriva** (*driftless random walk*, ver [Procesos estocásticos](https://aaramirez.github.io/mate-procesos-estocasticos/02-paseo-al-azar.html)) cuyas oscilaciones crecen sin límite, y tarde o temprano una de ellas supera cualquier capital. La **ruina** (*ruin*, que la reserva baje de cero) es segura, con la demostración en el [cap. 13](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html).

*Diagrama: **Con prima pura, la reserva se pierde tarde o temprano.** Ocho carteras simuladas (semilla 2026) durante 20 años desde 20 000 de capital. Con $\theta=0$ (izquierda) las trayectorias se abren como un abanico centrado en el capital inicial y varias cruzan el cero. Con $\theta=0{,}20$ (derecha) la deriva de 15 000 al año las empuja hacia arriba: la ruina sigue siendo posible, pero ya solo al principio.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#03-diagrama-2))

Una simulación de 100 000 carteras (la del [cap. 13](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html)) muestra la diferencia: con $\theta=0$, se arruina el 12,8 % en 1 año, el 47,6 % en 5, el 71,8 % en 20 y el 85,7 % en 80. Con $\theta=0{,}20$ se arruina el 2,3 % en 1 año y entre el 4,14 % y el 4,18 % en los horizontes de 5 a 80 años, que es prácticamente la probabilidad de ruina exacta, 0,0414, del cap. 13. Con otra semilla las cifras varían en las décimas.

## Recargo de seguridad

La pregunta práctica no es si recargar, sino cuánto. Un criterio a un año: fijar $\theta$ para que la prima alcance con probabilidad alta, $P(S>(1+\theta)E[S])\le\varepsilon$, donde $S$ es el total del año.

**Proposición 3.3** (recargo para un nivel de insuficiencia). Si $S$ es aproximadamente normal, el recargo que deja $P(S>(1+\theta)E[S])=\varepsilon$ es $\theta=z_{1-\varepsilon}\,\sigma_S/E[S]$. Con $S$ **Poisson compuesta** (*compound Poisson*: la suma de un número Poisson de montos independientes), $\theta=z_{1-\varepsilon}\sqrt{E[X^2]}\big/(\mu\sqrt{\lambda})$, que decrece como $1/\sqrt{\lambda}$.

**Demostración · [Proposición 3.3](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#tr03-recargo).** $P(S>(1+\theta)E[S])=P\bigl((S-E[S])/\sigma_S>\theta E[S]/\sigma_S\bigr)$. Con la aproximación normal es $1-\Phi(\theta E[S]/\sigma_S)$; igualando a $\varepsilon$ resulta $\theta E[S]/\sigma_S=z_{1-\varepsilon}$. Para la Poisson compuesta, $E[S]=\lambda\mu$ y $\operatorname{Var}S=\lambda E[X^2]$ (se demuestra en el [cap. 7](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html)), así que $\sigma_S/E[S]=\sqrt{E[X^2]}/(\mu\sqrt\lambda)$. $\blacksquare$

∎

Con la cartera base, $\sigma_S=12\,990{,}38$ y $\sigma_S/E[S]=0{,}1732$. Para $\varepsilon=5\,\%$ la normal pide $\theta=0{,}285$; el cálculo exacto (con la **recursión de Panjer** (*Panjer recursion*, que calcula la distribución exacta de $S$ valor a valor) del [cap. 7](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html)) pide $0{,}296$, porque la cola de $S$ es algo más pesada que la normal. Para $\varepsilon=1\,\%$ son $0{,}403$ y $0{,}431$. Con el recargo de la mutual, $0{,}20$, la prima de 90 000 no alcanza con probabilidad $0{,}126$; con la prima y los 20 000 de capital juntos (110 000), $0{,}0062$.

*Diagrama: **Dónde cae la prima.** La densidad del total anual $S$ de la cartera base. La prima pura (verde, 75 000) está en el centro: casi la mitad de los años ($0{,}484$) lo pagado la supera. La prima de 90 000 deja a la derecha la cola sombreada de probabilidad $0{,}126$.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#03-diagrama-3))

*Diagrama: **El tamaño abarata el recargo.** El recargo que deja un 5 % de años en que la prima no alcanza cae del 100 % con 50 pólizas al 29,6 % con 500 y al 9,1 % con 5 000: aproximadamente como $1/\sqrt n$. Por eso una mutual chica es cara o frágil, y por eso las carteras pequeñas buscan **reaseguro** (*reinsurance*, el seguro de la aseguradora; cap. 11).* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#03-diagrama-4))

> **Laboratorio interactivo: Recargo de seguridad: mueve el recargo y mira la frecuencia con que la prima no alcanza**
>
> Elige el número de pólizas, el recargo θ y el capital inicial u. El laboratorio simula 2 000 años de la cartera con semilla (botón «Otra semilla»), dibuja el total anual con la prima marcada y compara la fracción de años en que no alcanza con la probabilidad exacta, calculada en el navegador con la recursión de Panjer. Antes de ver la cuenta, apuesta qué pasaría con 200 pólizas y pulsa «Comprobar». Después, con 500 pólizas y θ = 0,1: ¿cuánto capital inicial hace falta para quedar corto como mucho 1 año de cada 20?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#03-lab-1

## Principios del valor esperado, de la varianza y de la desviación estándar

Las tres reglas más simples suman a la prima pura un recargo proporcional a un momento de la pérdida:

**Definición 3.4** (principios de momentos). Con $\theta,\alpha,\beta\ge0$:

- **Valor esperado** (*expected value principle*): $\pi[X]=(1+\theta)E[X]$.
- **Varianza** (*variance principle*): $\pi[X]=E[X]+\alpha\operatorname{Var}X$.
- **Desviación estándar** (*standard deviation principle*): $\pi[X]=E[X]+\beta\sqrt{\operatorname{Var}X}$.

**Ejemplo 3.5** (un siniestro de la mutual). Para un monto gamma de forma 2 y escala 750, $E[X]=1\,500$ y $\operatorname{Var}X=2\cdot750^2=1\,125\,000$. Con $\theta=0{,}20$ la prima es $1\,800$; con $\alpha=10^{-4}$, $1\,500+112{,}5=1\,612{,}50$; con $\beta=0{,}2$, $1\,500+0{,}2\cdot1\,060{,}66=1\,712{,}13$.

Cada una responde a una idea distinta de «riesgo». El valor esperado lo mide por el tamaño de la pérdida media y no ve la dispersión: dos pérdidas con media 1 500, una casi segura y otra enormemente variable, cuestan lo mismo. La varianza y la desviación estándar sí ven la dispersión, pero tratan igual las desviaciones hacia arriba (que cuestan) y hacia abajo (que no).

La diferencia entre la varianza y la desviación estándar es de unidades. $\alpha$ tiene unidades de $1/\text{dólar}$ y $\beta$ no tiene unidades: si la misma pérdida se expresa en otra moneda, $\beta$ sirve y $\alpha$ hay que cambiarlo. Por eso la regla de la varianza sale cuadrática al escalar la pérdida.

*Diagrama: **Qué pasa al multiplicar la pérdida por $c$.** La prima de $cX$ según $c$. El valor esperado y la desviación estándar son rectas ($1\,800c$ y $1\,712{,}13c$): el precio se escala igual que la pérdida. La varianza es una parábola, $1\,500c+112{,}5c^2$: diez siniestros concentrados en uno cuestan $26\,250$, no $16\,125$.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#03-diagrama-5))

## Principio de utilidad cero y principio exponencial

El asegurador del [cap. 2](https://aaramirez.github.io/mate-teoria-del-riesgo/02-aversion-al-riesgo-y-seguro.html) tiene utilidad $v$ y riqueza $w$, y no aceptaría un riesgo que le bajara su utilidad esperada. La prima mínima que lo deja indiferente es la del **principio de utilidad cero** (*zero utility principle*).

**Definición 3.6** (principio de utilidad cero). Sea $v$ creciente y cóncava. La prima de utilidad cero de $X$ para una riqueza $w$ es el número $\pi$ que cumple

$$
E\bigl[v(w+\pi-X)\bigr]=v(w).\tag{3.2}
$$

*Diagrama: **La prima que deja al asegurador igual.** La pérdida vale $L$ con probabilidad $p$. La prima hace que la riqueza final caiga en $w+\pi-L$ o en $w+\pi$; el punto medio ponderado de la cuerda queda a la altura de $v(w)$. Como $v$ es cóncava, la riqueza media final $w+\pi-pL$ tiene que estar a la derecha de $w$, es decir, $\pi>pL$.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#03-diagrama-6))

**Proposición 3.7** (la utilidad cero recarga). Si $v$ es estrictamente creciente, a lo sumo un $\pi$ cumple [(3.2)](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#eq:tr03-uc); si además es cóncava, ese $\pi$ cumple $\pi\ge E[X]$.

**Demostración · [Proposición 3.7](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#tr03-uc-pura).** El lado izquierdo crece estrictamente con $\pi$ porque $v$ crece: de ahí la unicidad. Por la desigualdad de Jensen ([cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html)), $v(w)=E[v(w+\pi-X)]\le v(w+\pi-E[X])$, y como $v$ es creciente, $w\le w+\pi-E[X]$. $\blacksquare$

∎

**Ejemplo 3.8** (el riesgo de Eloísa visto por un asegurador). Para la pérdida de 20 000 con probabilidad 0,05 (media 1 000), con $v=\ln$, la prima de utilidad cero es $1\,252{,}10$ si el asegurador tiene riqueza $50\,000$, $1\,108{,}13$ con $100\,000$ y $1\,009{,}62$ con un millón. Un asegurador rico pide casi la prima pura. Como Eloísa está dispuesta a pagar hasta $1\,260{,}89$ ([cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html), utilidad logarítmica), hay un precio que conviene a ambos.

La utilidad cero depende de $w$, y eso incomoda: ¿el precio de un seguro de auto debe cambiar si la mutual tuvo un año bueno? Con utilidad **exponencial**, $v(x)=-e^{-ax}$, no cambia.

**Teorema 3.9** (principio exponencial). Si $v(x)=-e^{-ax}$ con $a>0$ y la **generatriz de momentos** (*moment generating function*) $M_X(a)=E[e^{aX}]$ es finita, la prima de utilidad cero es

$$
\pi_a[X]=\frac1a\ln M_X(a),\tag{3.3}
$$

no depende de la riqueza $w$, es aditiva para pérdidas independientes, es creciente en $a$, cumple $\lim_{a\downarrow0}\pi_a[X]=E[X]$ y nunca supera la pérdida máxima.

**Demostración · [Teorema 3.9](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#tr03-exp).** **No depende de $w$.** [(3.2)](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#eq:tr03-uc) dice $-E[e^{-a(w+\pi-X)}]=-e^{-aw}$. Como $e^{-a(w+\pi)}$ es constante, $e^{-aw}e^{-a\pi}E[e^{aX}]=e^{-aw}$, y el factor $e^{-aw}$ se cancela: $e^{a\pi}=M_X(a)$.

**Aditiva.** Si $X$ e $Y$ son independientes, $M_{X+Y}(a)=E[e^{aX}e^{aY}]=M_X(a)M_Y(a)$; tomando logaritmo y dividiendo entre $a$, $\pi_a[X+Y]=\pi_a[X]+\pi_a[Y]$.

**Creciente en $a$ y límite.** Sea $K(a)=\ln M_X(a)$ la **generatriz de cumulantes** (*cumulant generating function*), que es convexa (lo prueba [Teorema 3.12](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#tr03-esscher), donde $K''=\operatorname{Var}_h\ge0$) con $K(0)=0$. Para una función convexa que vale 0 en 0, la pendiente de la cuerda $K(a)/a$ es creciente. Y $\lim_{a\downarrow0}K(a)/a=K'(0)=E[X]$.

**No excesiva.** Si $X\le m$, $M_X(a)\le e^{am}$ y $\pi_a[X]\le m$. $\blacksquare$

∎

El segundo orden de $K$ da $\pi_a[X]\approx E[X]+\tfrac a2\operatorname{Var}X$: es la aproximación de Arrow-Pratt, y muestra que el principio de la varianza, con $\alpha=a/2$, es el comienzo del exponencial. Para el siniestro gamma, $\pi_a=-2\ln(1-750a)/a$, solo definida para $a<1/750$; con $a=10^{-4}$ da $1\,559{,}23$, con $a=2\cdot10^{-4}$ da $1\,625{,}19$ y con $a=5\cdot10^{-4}$, $1\,880{,}01$. El recargo del 20 % equivale a $a\approx0{,}00042$.

*Diagrama: **La prima exponencial según la aversión.** Empieza en la prima pura y crece sin límite cuando $a$ se acerca a $1/750$, donde la generatriz deja de existir. La aproximación $E+\tfrac a2\operatorname{Var}$ (discontinua) es buena para aversiones pequeñas y después se queda muy corta.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#03-diagrama-7))

Sobre el **total** de la mutual, $S$ de Poisson compuesta, $\pi_a[S]=\lambda\,(M_X(a)-1)/a$. Con $a=10^{-4}$ es $84\,368$. Para igualar la prima de $90\,000$ hace falta $a=0{,}000151177$: ese valor es el **coeficiente de ajuste** (*adjustment coefficient*) de Lundberg, con el que el [cap. 13](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html) acota la probabilidad de ruina por $e^{-au}$. La aversión que iguala el precio de mercado es la misma que mide la seguridad de la cartera.

**Observación 3.10** (pérdidas pesadas). El principio exponencial exige que $M_X(a)$ exista. Con una severidad de cola pesada como la Pareto II (Lomax) con $\alpha=2{,}5$ del [cap. 5](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html), $M_X(a)=\infty$ para todo $a>0$: la prima exponencial es infinita aunque la media sea 1 500, igual que la de la gamma.

## Principio de Esscher

El cuarto camino no recarga sobre los momentos, sino sobre la **probabilidad**: se le da más peso a lo que más duele y se cobra la media con esas probabilidades nuevas. La **transformada de Esscher** (*Esscher transform*, *exponential tilting*) de parámetro $h$ de una densidad $f$ es

$$
f_h(x)=\frac{e^{hx}f(x)}{M_X(h)},\qquad M_X(h)=E\bigl[e^{hX}\bigr].\tag{3.4}
$$

**Definición 3.11** (principio de Esscher). Para $h\ge0$ con $M_X$ finita en un intervalo abierto que contiene $h$, $\pi_h[X]$ es la media de la pérdida bajo la densidad inclinada:

$$
\pi_h[X]=\frac{E[Xe^{hX}]}{E[e^{hX}]}=K'(h).\tag{3.5}
$$

*Diagrama: **Cómo se calcula.** Se parte de la densidad de la pérdida, se multiplica por $e^{hx}$ (lo que infla la cola), se divide por $M_X(h)$ para que vuelva a sumar 1 y se toma la media. Con $h=0$ todo se queda igual.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#03-diagrama-8))

**Teorema 3.12** (la prima de Esscher crece con h). Si $M_X$ es finita en un intervalo abierto que contiene $h$, entonces $\dfrac{d}{dh}\pi_h[X]=\operatorname{Var}_h(X)\ge0$, donde $\operatorname{Var}_h$ es la varianza bajo $f_h$. En particular $\pi_0=E[X]$ y $\pi_h\ge E[X]$ para $h>0$, con igualdad solo si $X$ es constante.

**Demostración · [Teorema 3.12](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#tr03-esscher).** En el interior del intervalo se puede derivar dentro de la esperanza: $M'(h)=E[Xe^{hX}]$ y $M''(h)=E[X^2e^{hX}]$. Entonces

$$
\frac{d}{dh}\frac{M'(h)}{M(h)}=\frac{M''(h)}{M(h)}-\left(\frac{M'(h)}{M(h)}\right)^{\!2}=E_h[X^2]-E_h[X]^2=\operatorname{Var}_h(X),
$$

que es $\ge0$ y solo vale 0 si $X$ es constante bajo $f_h$, que tiene el mismo soporte que $f$. $\blacksquare$

∎

Para la gamma, la densidad inclinada es otra gamma de forma 2 con escala $750/(1-750h)$, así que $\pi_h=1\,500/(1-750h)$: para $h=10^{-4},\,2\cdot10^{-4},\,5\cdot10^{-4}$ las primas son $1\,621{,}62$, $1\,764{,}71$ y $2\,400$. Para una exponencial de media $1/r$, $\pi_h=1/(r-h)$. Igual que el exponencial, necesita momentos exponenciales: no sirve con colas pesadas.

*Diagrama: **La densidad se inclina hacia la cola.** Con $h=0$ (negro) la densidad original; al subir $h$ la masa se corre a la derecha, y la media pasa de $1\,500$ a $1\,764{,}71$ y a $2\,400$. La prima de Esscher es la media de la curva inclinada.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#03-diagrama-9))

> **Laboratorio interactivo: Transformada de Esscher: mueve h y mira la distribución reponderada inclinarse hacia la cola**
>
> Con el deslizador de h (de 0 a 0,0014) sobre un siniestro gamma o exponencial, el laboratorio dibuja la densidad original y la inclinada y la prima π según h, junto a la prima exponencial con a = h. ¿En qué h la prima gamma dobla la prima pura? ¿Dónde deja de existir? ¿Cuál de las dos curvas crece más rápido?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#03-lab-2

### Práctica (en la terminal): La prima de Esscher de una pérdida gamma para varios $h$

En la carpeta `riesgo` del [cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html), con el entorno activado, descarga `tr.py`:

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

1. Guarda como `esscher.py`:

```
import numpy as np
import matplotlib.pyplot as plt
from scipy import integrate
from tr import SEV, MEDIA_X

def esscher(h, dist=SEV):
    # se integra con logaritmos para que e^(hx) no desborde
    f = lambda x, k: x ** k * np.exp(h * x + dist.logpdf(x))
    num = integrate.quad(f, 0, np.inf if h == 0 else 300_000, args=(1,), limit=200)[0]
    den = integrate.quad(f, 0, np.inf if h == 0 else 300_000, args=(0,), limit=200)[0]
    return num / den

print(" h          integral   fórmula 1500/(1-750h)   recargo")
for h in [0, 1e-4, 2e-4, 3e-4, 4e-4, 5e-4, 7e-4, 9e-4]:
    p = esscher(h)
    print(f"{h:8.4f} {p:10.2f} {1500 / (1 - 750 * h):12.2f} {max(p / MEDIA_X - 1, 0):16.1%}")

# la misma cuenta con simulación: media ponderada por e^(hx)
rng = np.random.default_rng(2026)
x = SEV.rvs(200_000, random_state=rng)
for h in [1e-4, 2e-4, 5e-4]:
    w = np.exp(h * x)
    print(f"simulación h={h}: {np.sum(x * w) / np.sum(w):.1f}")

hs = np.linspace(0, 1.1e-3, 200)
plt.plot(hs, 1500 / (1 - 750 * hs))
plt.axhline(MEDIA_X, color="gray", linestyle="--")
plt.xlabel("h")
plt.ylabel("prima de Esscher")
plt.savefig("esscher.png", dpi=120)
plt.show()
```

2. Córrelo.

```
# Windows
python esscher.py

# macOS y Linux
python3 esscher.py
```

**Qué observar:** en $h=0$ la prima es la prima pura, $1\,500{,}00$; crece con $h$ ($1\,621{,}62$ en $10^{-4}$, $2\,400{,}00$ en $5\cdot10^{-4}$, $4\,615{,}38$ en $9\cdot10^{-4}$), y la integral coincide con $1\,500/(1-750h)$. La simulación se aparta más cuanto mayor es $h$ (2 405 frente a 2 400 en $5\cdot10^{-4}$): los pesos $e^{hx}$ concentran casi todo en pocos valores grandes.

Ahora las cinco reglas juntas, sobre la misma pérdida.

> **Laboratorio interactivo: Elige una distribución de pérdida y compara las primas de cada principio en una sola gráfica**
>
> Con la lista se elige la pérdida (un siniestro gamma, exponencial o Pareto, el riesgo de Eloísa o el total anual de la cartera) y con los deslizadores el parámetro de cada principio. Las barras comparan el precio y la línea discontinua marca la prima pura. ¿Qué principios dejan de existir con la Pareto? ¿Con qué α cobra la varianza más de 20 000, la pérdida máxima, por el riesgo de Eloísa? ¿Puede pasar eso con la exponencial? ¿Qué a iguala la prima exponencial del total a 90 000?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#03-lab-3

## Propiedades deseables: no excesiva, aditiva, invariante a la escala, consistente

Una regla de precios debe evitar resultados absurdos. Las propiedades que se le piden a $\pi$ son estas:

**Definición 3.13** (propiedades de un principio)

- **No excesiva** (*no rip-off*): $\pi[X]\le\sup X$. Nadie paga por un seguro más que la pérdida máxima.
- **Aditiva** (*additivity*): $\pi[X+Y]=\pi[X]+\pi[Y]$ si $X$ e $Y$ son independientes. Juntar pólizas no cambia el precio.
- **Invariante a la escala** (*scale invariance*, homogeneidad positiva): $\pi[cX]=c\,\pi[X]$ si $c>0$. Cambiar de moneda no cambia nada.
- **Consistente** (*consistency*, invarianza por traslación): $\pi[X+c]=\pi[X]+c$. Un costo fijo se traslada tal cual.

Se suele pedir además el **recargo no negativo**, $\pi[X]\ge E[X]$, y la **monotonía** (*monotonicity*): si $X\le Y$ siempre, $\pi[X]\le\pi[Y]$.

La aditividad solo tiene sentido con independencia: si $X=Y$, el riesgo no se diversifica y no hay por qué esperarla.

> **Laboratorio interactivo: Propiedades a prueba: elige un principio y una propiedad y mira el contraejemplo cuando no la cumple**
>
> Elige principio y propiedad, **apuesta** si la cumple y pulsa «Comprobar». Si no la cumple, aparece un contraejemplo con un deslizador para moverlo y dos barras que muestran los dos lados de la desigualdad; si la cumple, el laboratorio la prueba con 300 pares de pérdidas discretas al azar y muestra la peor desviación. ¿Cuál es el único principio aditivo, homogéneo y monótono? ¿Para qué probabilidad la desviación estándar es excesiva?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#03-lab-4

**Proposición 3.14** (quién cumple qué). Los principios del valor esperado, de la varianza, de la desviación estándar, exponencial y de Esscher cumplen exactamente las propiedades marcadas en el diagrama siguiente. En particular: el valor esperado es aditivo, homogéneo y monótono, pero es excesivo y no consistente; la varianza es aditiva y consistente; la desviación estándar es homogénea y consistente, pero no aditiva; el exponencial y el de Esscher son no excesivos, aditivos y consistentes, pero no homogéneos, y el de Esscher no es monótono.

**Demostración · [Proposición 3.14](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#tr03-tabla).** **Aditividad.** $E$ es lineal, así que el valor esperado la cumple para cualquier par. Con independencia $\operatorname{Var}(X+Y)=\operatorname{Var}X+\operatorname{Var}Y$, así que la varianza la cumple; la desviación no, porque $\sqrt{s^2+t^2}<s+t$ si $s,t>0$. El exponencial es [Teorema 3.9](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#tr03-exp); Esscher cumple $K_{X+Y}=K_X+K_Y$ y por tanto $K'$ suma.

**Escala.** $E[cX]=cE[X]$ y $\sqrt{\operatorname{Var}(cX)}=c\sqrt{\operatorname{Var}X}$ dan el valor esperado y la desviación. La varianza crece con $c^2$. Para el exponencial, $\pi_a[cX]=c\,\pi_{ac}[X]$, que como $\pi_a$ crece estrictamente con $a$ (si $X$ no es constante) solo es $c\pi_a[X]$ si $c=1$. Para Esscher, $\pi_h[cX]=c\,\pi_{hc}[X]$, y $\pi_h$ crece estrictamente con $h$ por [Teorema 3.12](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#tr03-esscher).

**Consistencia.** $\operatorname{Var}(X+c)=\operatorname{Var}X$; $\ln M_{X+c}(a)=ac+\ln M_X(a)$ y $K'_{X+c}=c+K'_X$. En cambio $(1+\theta)(E[X]+c)$ excede en $\theta c$.

**No excesiva.** El exponencial es [Teorema 3.9](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#tr03-exp); Esscher es un promedio de valores de $X$ ponderados por $e^{hX}$, así que no pasa del mayor. Contraejemplos: sea $X$ igual a $20\,000$ con probabilidad $q$ y 0 si no. El valor esperado cobra $1{,}2\cdot20\,000q>20\,000$ si $q>0{,}834$; la varianza, $20\,000q+10^{-4}\cdot20\,000^2q(1-q)>20\,000$ si $q>0{,}5$; la desviación, $20\,000\bigl(q+0{,}2\sqrt{q(1-q)}\bigr)>20\,000$ si $q>25/26\approx0{,}962$.

**Monotonía.** El valor esperado y el exponencial la heredan de $E$ y de $M_X$. Varianza y desviación la violan: con $Y=20\,000$ fija se tiene $X\le Y$ pero $\pi[X]>\pi[Y]$ cuando $X$ es excesiva. Para Esscher ver [Ejemplo 3.15](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#tr03-nomono). $\blacksquare$

∎

**Ejemplo 3.15** (Esscher no es monótono). Dos estados de probabilidad $1/2$: en el primero $X=0$ e $Y=3\,000$; en el segundo $X=Y=10\,000$. Así $X\le Y$ siempre. Con $h=0{,}0005$, $\pi_h[X]=10\,000\,e^5/(1+e^5)=9\,933{,}07$, mientras que $\pi_h[Y]=9\,794{,}81$: la pérdida más pequeña cuesta más. La razón es que $X$ concentra su peso en un solo valor alto, e $Y$ reparte parte hacia abajo.

*Diagrama: **Las cinco reglas frente a cinco propiedades.** Ninguna las cumple todas; las que las cumplen casi todas (exponencial y Esscher) pagan con la escala y exigen colas ligeras. Por eso el principio de prima es una decisión, no una fórmula única.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#03-diagrama-10))

> **En la práctica.** En la práctica de tarificación, casi nadie cobra «un principio» puro. Las pólizas se calculan como prima pura estimada (cap. 8) por un factor de recargo que incluye gastos, margen y costo del capital. El principio exponencial reaparece en la teoría de la ruina y en la valoración de riesgos no cubribles; el de Esscher, en la valoración de reaseguro de catástrofes ([Jang y otros](https://arxiv.org/abs/2502.13325)) y en el cambio de medida de [finanzas cuantitativas](https://aaramirez.github.io/finanzas-cuantitativas/temario.html). En R, el paquete `actuar` calcula distribuciones agregadas sobre las que se aplican estas reglas.

## Ejercicios

**Ejercicio 3.1** ★☆☆. Para un siniestro exponencial de media 1 500, calcula las primas del valor esperado con $\theta=0{,}2$, de la varianza con $\alpha=10^{-4}$ y de la desviación con $\beta=0{,}2$. ¿Cuál recarga más y por qué difiere del caso gamma?

**Pista.** La exponencial tiene varianza igual al cuadrado de la media.

**Solución.** $\operatorname{Var}=2\,250\,000$ y desviación $1\,500$. Valor esperado: $1\,800$; varianza: $1\,500+225=1\,725$; desviación: $1\,500+300=1\,800$. La exponencial es más variable que la gamma de forma 2 (varianza doble), así que las reglas que miran la dispersión recargan más; la del valor esperado no se entera. La que más recarga es un empate: valor esperado y desviación estándar suman 300 cada una, porque en la exponencial la desviación es igual a la media y $\theta=\beta$. En la gamma, la desviación recargaba menos (212,13 frente a 300).

**Ejercicio 3.2** ★☆☆. Comprueba que la prima exponencial de la pérdida de Eloísa (20 000 con probabilidad 0,05) con $a=5\cdot10^{-5}$ es $1\,648{,}44$. ¿Qué parte es recargo?

**Pista.** $M_X(a)=0{,}95+0{,}05\,e^{20\,000a}$.

**Solución.** $e^{20\,000a}=e=2{,}71828$, $M=0{,}95+0{,}135914=1{,}085914$ y $\pi=\ln M/a=0{,}082421/5\cdot10^{-5}=1\,648{,}44$. El recargo es $648{,}44$, un 64,8 % sobre la prima pura de 1 000.

**Ejercicio 3.3** ★★☆. Demuestra, usando Jensen, que $\pi_a[X]\ge E[X]$ para el principio exponencial, con igualdad solo si $X$ es constante.

**Pista.** $x\mapsto e^{ax}$ es estrictamente convexa.

**Solución.** Por Jensen, $M_X(a)=E[e^{aX}]\ge e^{aE[X]}$, con igualdad solo si $X$ es constante casi seguramente por la convexidad estricta. Tomando logaritmo (creciente) y dividiendo entre $a>0$, $\pi_a[X]\ge E[X]$.

**Ejercicio 3.4** ★★☆. Para un siniestro exponencial de tasa $r=1/1\,500$, demuestra que $\pi_h=1/(r-h)$ y halla el $h$ que da un recargo del 20 %.

**Pista.** $e^{hx}re^{-rx}$ es proporcional a una exponencial de tasa $r-h$.

**Solución.** $f_h(x)\propto e^{-(r-h)x}$, que normalizada es exponencial de tasa $r-h$ (para $h<r$), de media $1/(r-h)$. Con recargo del 20 %, $1/(r-h)=1\,800$, o sea $h=1/1\,500-1/1\,800=1/9\,000\approx1{,}11\cdot10^{-4}$.

**Ejercicio 3.5** ★★☆. Con $n$ pólizas como las de la mutual (frecuencia 0,1 y severidad gamma), la aproximación normal da $\theta=z_{0{,}95}\sigma_S/E[S]$. ¿Cuántas pólizas hacen falta para que $\theta=0{,}20$ baste con $\varepsilon=5\,\%$?

**Pista.** $\sigma_S/E[S]=\sqrt{E[X^2]/(\lambda\mu^2)}$ con $\lambda=0{,}1n$ y $E[X^2]=3\,375\,000$.

**Solución.** $E[X^2]/\mu^2=3\,375\,000/2\,250\,000=1{,}5$, así que $\sigma_S/E[S]=\sqrt{15/n}$. $1{,}645\sqrt{15/n}\le0{,}20$ da $n\ge15\cdot(1{,}645/0{,}2)^2=1\,015$. El cálculo exacto de la mutual con 1 000 pólizas pide $\theta=0{,}207$: coincide.

**Ejercicio 3.6** ★★☆. Se cambia de dólares a otra moneda multiplicando las pérdidas por $c$. Demuestra que el principio de la varianza da el precio correcto si, y solo si, $\alpha$ se reemplaza por $\alpha/c$.

**Pista.** Calcula $\pi_\alpha[cX]$ y compáralo con $c\,\pi_\alpha[X]$.

**Solución.** $\pi_{\alpha'}[cX]=cE[X]+\alpha'c^2\operatorname{Var}X$ y se quiere $c\,\pi_\alpha[X]=cE[X]+c\alpha\operatorname{Var}X$. Si $\operatorname{Var}X>0$, la igualdad equivale a $\alpha'c^2=c\alpha$, es decir, $\alpha'=\alpha/c$. $\alpha$ tiene unidades de 1/dólar.

**Ejercicio 3.7** ★★★. Sea $X$ discreta con valores $x_1<\dots<x_m$ y probabilidades positivas. Demuestra que $\lim_{a\to\infty}\pi_a[X]=x_m$.

**Pista.** Saca $e^{ax_m}$ como factor común en $M_X(a)$.

**Solución.** $\ln M_X(a)=ax_m+\ln\sum_ip_ie^{a(x_i-x_m)}$. La suma tiende a $p_m$ (los demás términos se anulan), así que $\pi_a=x_m+\frac1a\ln\sum_i p_ie^{a(x_i-x_m)}\to x_m+0$. Con aversión infinita se cobra la pérdida máxima.

**Ejercicio 3.8** ★★★. Construye un ejemplo en que la prima de Esscher no sea monótona con $h=10^{-4}$: modifica [Ejemplo 3.15](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html#tr03-nomono).

**Pista.** Con $h$ menor, escala los montos para que $h\cdot10\,000\cdot k$ siga grande.

**Solución.** La violación depende del producto $h\cdot x$, así que multiplicando por 5 los montos y usando $h=10^{-4}$ ($hb=5$) se reproduce: $X\in\{0,50\,000\}$, $Y\in\{15\,000,50\,000\}$, con $\pi[X]=49\,665{,}36$ y $\pi[Y]=48\,974{,}07$ (cinco veces los de la versión original).

## Con la IA

### Prompt para la IA: Ponme a prueba un principio

```
Propongo un principio de prima H (te lo escribo abajo). Antes de decirme nada, pídeme que apueste si es aditivo para independientes, invariante a la escala, consistente, monótono y no excesivo. Después, para cada apuesta equivocada, constrúyeme el contraejemplo más pequeño posible (dos valores) y explícame qué parte de la fórmula lo causa.
```

## La idea clave

Un principio de prima es una función de la distribución de la pérdida, y sus propiedades deciden cuál conviene. La prima pura no basta: cobrando 75 000 por lo que en promedio cuesta 75 000, la mutual pierde casi la mitad de los años y a la larga se arruina. El recargo compra seguridad, y se calcula con momentos (valor esperado, varianza, desviación), con utilidad (utilidad cero y exponencial) o reponderando la probabilidad (Esscher). Ninguna regla cumple todas las propiedades: hay que decidir qué absurdo se está dispuesto a tolerar.

*Un principio de prima es una función de la distribución de la pérdida, y sus propiedades deciden cuál conviene.*

## Pruébate

### Pruébate

- **¿Qué es la prima pura?**
  Respuesta: El valor esperado de la pérdida, sin recargo.
- **¿Por qué no basta cobrarla?**
  Respuesta: Con $\theta=0$ la reserva es un paseo sin deriva y tarde o temprano cruza el cero: la ruina es segura.
- **¿Cuándo no depende la prima de utilidad cero de la riqueza?**
  Respuesta: Cuando la utilidad es exponencial.
- **¿Qué es la prima de Esscher?**
  Respuesta: La media de la pérdida bajo la densidad inclinada $e^{hx}f(x)/M_X(h)$.
- **¿Por qué la prima de Esscher crece con $h$?**
  Respuesta: Su derivada es la varianza bajo la densidad inclinada, que no es negativa.
- **¿Qué regla de momentos no es invariante a la escala?**
  Respuesta: La de la varianza.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es el principio del valor esperado condicional, o la prima de Wang por distorsión de probabilidades?
   Pista: busca «Wang transform premium principle».
2. ¿Cómo se incorporan los gastos y el costo del capital a la prima comercial de un seguro de auto?
   Pista: busca «technical premium cost of capital loading».
3. ¿Qué es el principio de máxima pérdida y qué propiedades tiene?
   Pista: busca «maximal loss premium principle».
4. ¿Qué relación hay entre la prima de Esscher y el precio de una opción en un mercado incompleto?
   Pista: busca «Gerber Shiu Esscher transform option pricing».

## Para saber más

### Para saber más

- [Procesos estocásticos: el paseo al azar](https://aaramirez.github.io/mate-procesos-estocasticos/02-paseo-al-azar.html) · por qué un paseo sin deriva llega a cualquier nivel
- [Probabilidad: esperanza y momentos](https://aaramirez.github.io/mate-probabilidad/07-esperanza-y-momentos.html) · generatrices de momentos y de cumulantes
- [Ruin theory (Wikipedia)](https://en.wikipedia.org/wiki/Ruin_theory) · la reserva, el coeficiente de ajuste y la probabilidad de ruina, en inglés
- [Esscher transform (Wikipedia)](https://en.wikipedia.org/wiki/Esscher_transform) · la transformada y sus usos, en inglés
- [Exponential tilting (Wikipedia)](https://en.wikipedia.org/wiki/Exponential_tilting) · la inclinación exponencial en simulación y estadística, en inglés
- [actuar en CRAN](https://cran.r-project.org/web/packages/actuar/index.html) · el paquete de R de matemática actuarial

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

---

# Teoría colectiva del riesgo

*La cartera de automóvil de Mutual Ejemplo tiene unos 50 siniestros al año de 1 500 dólares de media. El total anual vale en promedio 75 000, pero en uno de cada 200 años supera 111 200, y la curva normal dice 108 461. El modelo colectivo trata el total como una suma de un número aleatorio de montos aleatorios, calcula su distribución exacta con la recursión de Panjer y con la transformada rápida de Fourier, y muestra cuánto se equivocan las aproximaciones.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html.

El material de Matemática está en proceso de curado: puede tener errores.

El [modelo individual](https://aaramirez.github.io/mate-teoria-del-riesgo/04-modelo-individual.html) recorre las pólizas una por una. Cuando lo que interesa es el total de una cartera grande, es más cómodo olvidarse de quién tuvo el siniestro y contar **cuántos siniestros hubo** y **cuánto costó cada uno**. Ese cambio de punto de vista es el **modelo colectivo** (*collective risk model*), y con él la distribución del total se calcula exactamente, sin suponer que es normal.

**Observación 7.1** (El caso de Mutual Ejemplo). Mutual Ejemplo es una mutual de 500 vehículos, propiedad de sus socios; Belisario Montilla es su actuario y Reaseguros Ejemplo, su reaseguradora. En el año en curso (2027) espera $\lambda=50$ siniestros, con montos gamma de forma 2 y escala 750 (media 1 500, desviación 1 060,66) y cobra 90 000 en primas, 180 por póliza. Los datos son ficticios.

> **Imagínalo así.** Una panadería no anota qué cliente compró cada pan: cuenta cuántas ventas hubo en el día y cuánto dejó cada una. El total depende de dos sorteos, cuántas veces suena la caja y cuánto marca cada vez, y la caja no necesita saber los nombres. Una aseguradora con muchas pólizas puede llevar la cuenta del mismo modo.

## El modelo colectivo: S = X₁ + … + X_N

**Definición 7.2** (suma aleatoria). Sea $N$ una variable entera no negativa, el número de siniestros del año, y $X_1,X_2,\dots$ montos positivos, independientes entre sí, con la misma distribución $F$ e independientes de $N$. El **total agregado** (*aggregate claim amount*) es

$$
S=X_1+X_2+\dots+X_N,\qquad S=0\ \text{si}\ N=0.\tag{7.1}
$$

La distribución de $S$ se llama **compuesta** (*compound distribution*): compuesta Poisson si $N$ es Poisson, compuesta binomial negativa si $N$ es binomial negativa.

Las hipótesis pesan. Que los montos sean independientes entre sí falla cuando un mismo evento, una granizada o un choque en cadena, golpea a muchas pólizas a la vez: eso se trata en [catástrofes](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html). Que $N$ y $X$ sean independientes falla si los días de lluvia traen más choques y más caros. Y que todos los montos vengan de la misma $F$ supone una cartera homogénea; la [tarificación](https://aaramirez.github.io/mate-teoria-del-riesgo/08-primas-a-priori-con-glm.html) separa a los conductores por perfil.

*Diagrama: **El modelo colectivo en un año.** Primero se sortea cuántos siniestros hay ($N=4$ en el dibujo) y luego cada monto, todos con la misma distribución. A la derecha, el modelo individual: una casilla por póliza, casi todas en cero.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#07-diagrama-1))

Para la cartera base, $N\sim\text{Poisson}(50)$ y $X\sim\text{gamma}(2;750)$. El resto del capítulo calcula la distribución de $S$ completa y de ella las probabilidades que importan: ¿qué tan probable es que el total supere la prima de 90 000?

*Diagrama: **La distribución del total anual.** Calculada con la recursión de Panjer en una malla de 50 dólares. La media es 75 000; en el 12,6 % de los años el total supera la prima de 90 000 y en 1 de cada 200 supera 111 200.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#07-diagrama-2))

## Media, varianza, sesgo y generatriz de momentos de una suma aleatoria (demostración)

Antes de la distribución completa, sus primeros momentos, que se obtienen **condicionando en $N$** ([esperanza condicional](https://aaramirez.github.io/mate-probabilidades-avanzadas/04-esperanza-condicional.html)). Sea $\mu=E[X]$ y $\sigma^2=\operatorname{Var}(X)$. La **función generatriz de momentos** (*moment generating function*) es $M_X(r)=E[e^{rX}]$, y la **generatriz de probabilidades** (*probability generating function*) de $N$ es $P_N(z)=E[z^N]$.

**Teorema 7.3** (momentos de una suma aleatoria). Si existen los momentos que aparecen:

1. $E[S]=E[N]\,\mu$.
2. $\operatorname{Var}(S)=E[N]\,\sigma^2+\operatorname{Var}(N)\,\mu^2$.
3. $M_S(r)=P_N\bigl(M_X(r)\bigr)$, para los $r$ donde el miembro derecho es finito.
4. Si $\kappa_3$ es el tercer momento central (el tercer cumulante), $\kappa_3(S)=E[N]\,\kappa_3(X)+3\operatorname{Var}(N)\,\mu\,\sigma^2+\kappa_3(N)\,\mu^3$.

**Demostración · [Teorema 7.3](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#tr07-momentos).** Dado $N=n$, $S$ es una suma de $n$ variables independientes, así que $E[S\mid N]=N\mu$ y $\operatorname{Var}(S\mid N)=N\sigma^2$. Por la propiedad de la torre, $E[S]=E\bigl[E[S\mid N]\bigr]=E[N]\mu$. Por la descomposición de la varianza,

$$
\operatorname{Var}(S)=E\bigl[\operatorname{Var}(S\mid N)\bigr]+\operatorname{Var}\bigl(E[S\mid N]\bigr)=E[N]\sigma^2+\operatorname{Var}(N)\mu^2.
$$

Para la generatriz, la independencia da $E[e^{rS}\mid N=n]=M_X(r)^n$, y al promediar sobre $N$ queda $E\bigl[M_X(r)^N\bigr]=P_N(M_X(r))$.

Para el tercer momento, sea $K(r)=\ln M(r)$ la generatriz de cumulantes, con $K'(0)=E$, $K''(0)=\operatorname{Var}$ y $K'''(0)=\kappa_3$. Como $P_N(z)=E[e^{N\ln z}]=M_N(\ln z)$, el punto 3 dice $K_S(r)=K_N\bigl(K_X(r)\bigr)$. Derivando tres veces,

$$
K_S'''=K_N'''\,(K_X')^3+3K_N''\,K_X'\,K_X''+K_N'\,K_X''',
$$

y al evaluar en $r=0$, donde $K_X(0)=0$, sale la fórmula. $\blacksquare$

∎

La varianza tiene dos fuentes. La primera, $E[N]\sigma^2$, se debe a que los montos varían; la segunda, $\operatorname{Var}(N)\mu^2$, a que el número de siniestros varía. Con $N$ Poisson, $\operatorname{Var}(N)=E[N]=\lambda$ y las dos se funden en $\operatorname{Var}(S)=\lambda E[X^2]$. Aquí $E[X^2]=3\,375\,000$, así que $\operatorname{Var}(S)=50\cdot3\,375\,000=168\,750\,000$ y la desviación es 12 990: un 17,3 % de la media. En esa suma, los montos aportan 56,25 millones y el número de siniestros 112,5 millones: **dos tercios del riesgo vienen de cuántos, no de cuánto**.

*Diagrama: **Condicionar en N.** Se fija el número de siniestros, se calculan la media y la varianza condicionales y luego se promedia sobre $N$. La varianza total suma la parte de los montos y la del número.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#07-diagrama-3))

> **Laboratorio interactivo: Suma aleatoria: simula con semilla N y luego los montos y compara la media y la varianza de S con las fórmulas**
>
> Elige la distribución de N (Poisson o binomial negativa) y la de los montos, mueve λ y el monto medio, y el laboratorio simula 4 000 años: en cada uno sortea N, suma N montos y guarda el total. Antes de cambiar a la binomial negativa, apuesta cuánto crecerá la desviación. ¿Con montos fijos, qué parte de la varianza queda?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#07-lab-1

## La Poisson compuesta y su cierre bajo sumas independientes

Con $N\sim\text{Poisson}(\lambda)$, $P_N(z)=e^{\lambda(z-1)}$, y el punto 3 del teorema da

$$
M_S(r)=\exp\bigl(\lambda(M_X(r)-1)\bigr).\tag{7.2}
$$

Los cumulantes son entonces $\kappa_k(S)=\lambda E[X^k]$. Se escribe $S\sim\text{CP}(\lambda,F)$. El coeficiente de **asimetría** (*skewness*) es $\gamma=\lambda E[X^3]/(\lambda E[X^2])^{3/2}=E[X^3]/\bigl(\sqrt\lambda\,E[X^2]^{3/2}\bigr)$, que decrece como $1/\sqrt\lambda$: en la cartera base $\gamma=0{,}231$, con 200 siniestros al año sería la mitad. La demostración de la [versión en tiempo continuo](https://aaramirez.github.io/mate-procesos-estocasticos/04-poisson-compuesto-y-no-homogeneo.html) no se repite aquí.

La Poisson compuesta tiene una propiedad que la hace cómoda: **sumar carteras independientes deja el mismo tipo de objeto**.

**Teorema 7.4** (cierre de la Poisson compuesta). Sean $S_i\sim\text{CP}(\lambda_i,F_i)$ independientes, $i=1,\dots,m$. Entonces $S=S_1+\dots+S_m\sim\text{CP}(\lambda,F)$ con

$$
\lambda=\sum_{i=1}^m\lambda_i,\qquad F=\sum_{i=1}^m\frac{\lambda_i}{\lambda}F_i.\tag{7.3}
$$

**Demostración · [Teorema 7.4](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#tr07-cierre).** Se usa la función característica $\varphi_Y(t)=E[e^{itY}]$, que existe siempre (la generatriz de momentos no existe para montos de cola pesada como la Pareto) y determina la distribución. Para una Poisson compuesta, $\varphi_{S_i}(t)=\exp\bigl(\lambda_i(\varphi_{X_i}(t)-1)\bigr)$, con la misma cuenta del teorema de momentos. Por independencia,

$$
\varphi_S(t)=\prod_{i}e^{\lambda_i(\varphi_{X_i}(t)-1)}=\exp\Bigl(\lambda\Bigl(\sum_i\tfrac{\lambda_i}{\lambda}\varphi_{X_i}(t)-1\Bigr)\Bigr).
$$

La suma $\sum(\lambda_i/\lambda)\varphi_{X_i}$ es la función característica de la mezcla $F=\sum(\lambda_i/\lambda)F_i$. Así, $\varphi_S$ es la de una $\text{CP}(\lambda,F)$. $\blacksquare$

∎

La lectura es intuitiva: hay $\lambda$ siniestros esperados en total, y cada uno es «de la cartera $i$» con probabilidad $\lambda_i/\lambda$. Si la cartera base se parte en dos grupos de 30 y 20 siniestros esperados con los mismos montos, se recupera la original: media 75 000 y desviación 12 990. El cierre permite sumar carteras, meses o pólizas y seguir usando las mismas fórmulas; también es el motor del reaseguro por capas del [cap. 11](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html).

*Diagrama: **Dos carteras, una Poisson compuesta.** La suma tiene la tasa sumada y un monto mezclado con pesos $\lambda_i/\lambda$.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#07-diagrama-4))

> **Laboratorio interactivo: Cierre de la Poisson compuesta: suma dos carteras y mira que el resultado es otra Poisson compuesta con la severidad mezclada**
>
> Fija la tasa y el monto de dos carteras (la B puede ser exponencial). El laboratorio calcula cada total con Panjer, los suma por convolución y, aparte, calcula la Poisson compuesta con la tasa sumada y el monto mezclado. Las dos curvas deben coincidir hasta el error de redondeo. ¿Qué forma toma la mezcla cuando las medias de A y B son muy distintas?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#07-lab-2

## Poisson compuesta con parámetro aleatorio y la binomial negativa compuesta

La tasa de siniestros no es la misma todos los años: el precio del combustible, el clima o el estado de las calles mueven a **todas** las pólizas a la vez. Se modela con una tasa aleatoria $\Lambda$: dado $\Lambda$, $S$ es $\text{CP}(\Lambda,F)$. Es la **heterogeneidad común** que el [cap. 6](https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html) llamó riesgo común, a diferencia del riesgo propio de cada conductor, que sí se diversifica; aquí se le añaden los montos.

**Teorema 7.5** (binomial negativa compuesta). Si $\Lambda$ tiene distribución gamma de forma $r$ y media $\lambda$, y dado $\Lambda$, $S\sim\text{CP}(\Lambda,F)$, entonces $S$ es binomial negativa compuesta:

$$
M_S(s)=\Bigl(\frac{p}{1-q\,M_X(s)}\Bigr)^{r},\qquad p=\frac{r}{r+\lambda},\ \ q=1-p.\tag{7.4}
$$

**Demostración · [Teorema 7.5](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#tr07-bn).** Condicionando, $E[e^{sS}\mid\Lambda]=e^{\Lambda(M_X(s)-1)}$. La generatriz de $\Lambda$, gamma de forma $r$ y escala $\lambda/r$, es $M_\Lambda(t)=(1-\lambda t/r)^{-r}$ para $t<r/\lambda$. Evaluada en $t=M_X(s)-1$,

$$
M_S(s)=\Bigl(1-\frac{\lambda}{r}\bigl(M_X(s)-1\bigr)\Bigr)^{-r}=\Bigl(\frac{r}{r+\lambda-\lambda M_X(s)}\Bigr)^{r}=\Bigl(\frac{p}{1-qM_X(s)}\Bigr)^{r}.
$$

El miembro derecho es $P_N(M_X(s))$ con $N$ binomial negativa de parámetros $r$ y $p$, de modo que $S$ tiene la distribución de una suma aleatoria con esa $N$. $\blacksquare$

∎

Por el teorema de momentos, con $\operatorname{Var}(N)=\lambda+\lambda^2/r$,

$$
\operatorname{Var}(S)=\lambda E[X^2]+\operatorname{Var}(\Lambda)\,\mu^2,\qquad\operatorname{Var}(\Lambda)=\lambda^2/r.\tag{7.5}
$$

Con $r=25$ (la tasa varía con desviación 10 alrededor de 50), la desviación del total pasa de 12 990 a 19 843, el cuantil del 99,5 % de 111 200 a 134 050 y $P(S>110\,000)$ de 0,62 % a 4,9 %: ocho veces más. Y el problema **no se diversifica**: si la cartera crece, $\sqrt{\operatorname{Var}(S)}/E[S]$ de la Poisson cae hacia cero, pero el de la mezcla tiende a $1/\sqrt r=0{,}2$. Con $\lambda=5\,000$, la Poisson da 0,017 y la binomial negativa 0,201. Un riesgo común a todas las pólizas no lo elimina ningún número de pólizas.

*Diagrama: **Con y sin tasa aleatoria.** La misma media, 75 000, pero la binomial negativa compuesta es mucho más ancha: el cuantil del 99,5 % salta de 111 200 a 134 050.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#07-diagrama-5))

## La recursión de Panjer (demostración)

¿Cómo calcular la distribución completa de $S$? La definición, $P(S\le x)=\sum_nP(N=n)F^{*n}(x)$, pide la convolución $n$-ésima de $F$ para cada $n$, un trabajo enorme. La **recursión de Panjer** (*Panjer recursion*, 1981) la evita cuando $N$ pertenece a la clase $(a,b,0)$ del [cap. 6](https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html), es decir, $p_n=(a+b/n)\,p_{n-1}$ para $n\ge1$: Poisson ($a=0$, $b=\lambda$), binomial ($a<0$) y binomial negativa ($0<a<1$).

Primero se **discretiza** el monto: con paso $h$, $X$ toma los valores $0,h,2h,\dots$ con probabilidades $f_j=F(jh+h/2)-F(jh-h/2)$ (con $f_0=F(h/2)$). El total toma también múltiplos de $h$, con probabilidades $g_s=P(S=sh)$.

**Lema 7.6** (la simetría de los montos). Si $f^{*n}$ es la distribución de la suma de $n$ montos discretizados, para $n\ge1$ y $s\ge0$,

$$
\sum_{j=0}^{s}j\,f_j\,f^{*(n-1)}_{s-j}=\frac sn\,f^{*n}_s.
$$

**Demostración · [Lema 7.6](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#tr07-simetria).** El miembro izquierdo es $E\bigl[X_1\,\mathbf 1\{X_1+\dots+X_n=s\}\bigr]$ (en unidades de $h$), al separar $X_1=j$ del resto. Por simetría, ese número es igual para $X_2,\dots,X_n$. La suma de los $n$ es $E\bigl[(X_1+\dots+X_n)\mathbf 1\{\cdot=s\}\bigr]=s\,f^{*n}_s$, de donde cada uno vale $s\,f^{*n}_s/n$. $\blacksquare$

∎

**Teorema 7.7** (recursión de Panjer). Si $N$ es de la clase $(a,b,0)$ y $f_j$ es una severidad en los enteros no negativos, entonces $g_0=P_N(f_0)$ y, para $s\ge1$,

$$
g_s=\frac{1}{1-a f_0}\sum_{j=1}^{s}\Bigl(a+\frac{b\,j}{s}\Bigr)f_j\,g_{s-j}.\tag{7.6}
$$

**Demostración · [Teorema 7.7](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#tr07-panjer).** $g_0=\sum_np_n f_0^n=P_N(f_0)$, porque el total es cero solo si todos los montos son cero. Para $s\ge1$, usando $f^{*0}_s=0$,

$$
g_s=\sum_{n\ge1}p_n f^{*n}_s=\sum_{n\ge1}\Bigl(a+\frac bn\Bigr)p_{n-1}f^{*n}_s.
$$

Ahora $f^{*n}_s=\sum_{j=0}^sf_j f^{*(n-1)}_{s-j}$ (la convolución) y, por el lema, $\frac1n f^{*n}_s=\sum_{j=0}^s\frac js f_j f^{*(n-1)}_{s-j}$. Entonces

$$
\Bigl(a+\frac bn\Bigr)f^{*n}_s=\sum_{j=0}^{s}\Bigl(a+\frac{bj}{s}\Bigr)f_j\,f^{*(n-1)}_{s-j}.
$$

Se sustituye y se intercambian las sumas (todo es absolutamente convergente, con $\sum_np_{n-1}f^{*(n-1)}_{s-j}=g_{s-j}$):

$$
g_s=\sum_{j=0}^{s}\Bigl(a+\frac{bj}{s}\Bigr)f_j\,g_{s-j}=a f_0\,g_s+\sum_{j=1}^{s}\Bigl(a+\frac{bj}{s}\Bigr)f_j\,g_{s-j}.
$$

El término $j=0$ contiene $g_s$, con coeficiente $af_0<1$: se despeja. $\blacksquare$

∎

Para la Poisson queda $g_s=\frac{\lambda}{s}\sum_{j=1}^{s}j f_j g_{s-j}$ con $g_0=e^{-\lambda(1-f_0)}$. Cada paso usa solo los anteriores, así que la distribución hasta $M$ se calcula exacta en un número finito de operaciones (del orden de $M$ por la longitud de la severidad). Con $h=50$, severidad hasta 20 000 y $M=6\,000$ (es decir, hasta 300 000 dólares) la masa es 1 y la media 74 999,998: la única aproximación es la discretización del monto. Dos cuidados: con $\lambda$ muy grande $g_0$ se hace tan pequeño que desborda hacia cero (con $\lambda=1\,000$ ya lo es, y hay que escalar), y la fórmula de la binomial puede ser numéricamente inestable.

*Diagrama: **La recursión, paso a paso.** Discretizar, arrancar en $g_0$, avanzar de $s$ en $s$ hasta acumular casi toda la probabilidad y leer cuantiles y colas.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#07-diagrama-6))

> **Laboratorio interactivo: Panjer en vivo: mueve λ y la severidad y mira construirse la distribución agregada**
>
> Elige la tasa, la forma del monto (gamma, exponencial o Pareto) y su media; con «avance de la recursión» o con el botón miras cómo aparece $g_s$ paso a paso, desde cero hasta la derecha. Con los valores iniciales (λ = 50, gamma, 1 500) el cuantil del 99,5 % es 111 200 y $P(S>90\,000)$, 12,6 %. ¿Qué pasa con la cola al pasar a Pareto con la misma media?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#07-lab-3

## La transformada rápida de Fourier: raíces de la unidad, relleno con ceros y aliasing

Hay otra ruta, que no recorre los pasos uno a uno. La **transformada discreta de Fourier** de una severidad en $n$ puntos es $\hat f_k=\sum_{j=0}^{n-1}f_j\,\omega^{-jk}$, con $\omega=e^{2\pi i/n}$: la generatriz de probabilidades evaluada en las **raíces de la unidad**. El algoritmo que la calcula en $O(n\log n)$ operaciones es la **FFT** (*fast Fourier transform*, transformada rápida de Fourier).

Como $\hat f_k$ es $P_X(\omega^{-k})$ y el punto 3 del teorema de momentos dice $P_S=P_N(P_X)$, la transformada de $S$ se obtiene aplicando $P_N$ a cada $\hat f_k$. Para la Poisson, $\hat g_k=e^{\lambda(\hat f_k-1)}$. Invertir esa transformada devuelve la distribución.

El **procedimiento**:

1. Discretizar la severidad, $f_0,\dots,f_m$.
2. **Rellenar con ceros** (*zero padding*) hasta $n$ puntos, con $n$ una potencia de 2 mucho mayor que $m$.
3. Calcular $\hat f$ con la FFT.
4. Calcular $\hat g_k=P_N(\hat f_k)$, punto a punto.
5. Invertir con la FFT inversa: $\tilde g$.

El resultado no es exactamente $g$. La transformada trabaja en una circunferencia: la posición $n$ es la misma que la 0. Lo que cae más allá del final de la malla vuelve a entrar por el principio. Ese error se llama **aliasing** (*solapamiento*: unos totales muy grandes se hacen pasar por totales pequeños).

**Teorema 7.8** (el error por aliasing). Sea $f$ con soporte en $\{0,\dots,n-1\}$, $g_s$ la distribución exacta de $S$ (en unidades de $h$) y $\tilde g$ el resultado de la FFT de tamaño $n$. Entonces, para $0\le s<n$,

$$
\tilde g_s=\sum_{m=0}^{\infty}g_{s+mn}=g_s+g_{s+n}+g_{s+2n}+\dots\tag{7.7}
$$

En particular, el error es no negativo y $\sum_{s=0}^{n-1}|\tilde g_s-g_s|=P(S\ge nh)$.

**Demostración · [Teorema 7.8](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#tr07-alias).** La función característica discreta de $S$ es $\sum_{s\ge0}g_s\omega^{-ks}=E[\omega^{-kS}]$ (con $S$ en unidades), que converge absolutamente y vale $P_N\bigl(E[\omega^{-kX}]\bigr)=P_N(\hat f_k)=\hat g_k$, porque $f$ cabe en los $n$ puntos. La inversa calcula, para $0\le t<n$,

$$
\tilde g_t=\frac1n\sum_{k=0}^{n-1}\omega^{kt}\,\hat g_k=\sum_{s\ge0}g_s\,\frac1n\sum_{k=0}^{n-1}\omega^{k(t-s)}.
$$

La suma interior es una serie geométrica de razón $\omega^{t-s}$: si $t-s$ es múltiplo de $n$, cada término vale 1 y el promedio es 1; si no, la suma es $(1-\omega^{n(t-s)})/(1-\omega^{t-s})=0$. Por lo tanto sobreviven exactamente los $s\equiv t\pmod n$, es decir, $s=t+mn$. El error es $\tilde g_t-g_t=\sum_{m\ge1}g_{t+mn}\ge0$, y al sumar sobre $t$ aparecen todos los $s\ge n$ una sola vez: $P(S\ge nh)$. $\blacksquare$

∎

El teorema convierte un error misterioso en una probabilidad que se puede controlar: basta que $nh$ deje fuera casi toda la cola. Con $h=50$ y $n=2\,048$, $nh=102\,400$ y $P(S\ge102\,400)=2{,}3\,\%$: esa probabilidad reaparece sumada al principio, donde no corresponde, y la media que calcula la FFT es 72 646 en lugar de 75 000. Con $n=4\,096$ (204 800) el error cae al nivel del redondeo. La **cota de Chernoff**, $P(S\ge x)\le e^{-rx}M_S(r)$ para $r>0$, sirve para elegir $n$ sin conocer $g$.

*Diagrama: **El camino de la FFT.** Se rellena con ceros, se transforma, se aplica $P_N$ punto a punto y se invierte. El relleno es la distancia entre la severidad y el final de la malla.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#07-diagrama-7))

*Diagrama: **Aliasing con 2 048 puntos.** La cola que queda a la derecha de $nh=102\,400$ (en rojo) reaparece a la izquierda: la curva de la FFT se separa de la exacta.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#07-diagrama-8))

> **Laboratorio interactivo: FFT frente a Panjer: mueve el tamaño de la malla y el relleno con ceros y mira la masa de la cola volver al inicio por aliasing**
>
> Con el deslizador eliges $n=2^k$, con $k$ de 9 a 13, y con la lista el paso $h$. El laboratorio calcula las dos distribuciones y marca en rojo lo que volvió al principio. Empieza en $n=2\,048$, donde todavía se nota: sube $n$ hasta que la suma de diferencias caiga a cero. ¿Coincide con $P(S\ge nh)$? ¿Qué pasa al duplicar $h$ con el mismo $n$?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#07-lab-4

### Práctica (en la terminal): La Poisson compuesta con `numpy.fft` sobre la severidad discretizada, comparada con Panjer

Trabajas en la carpeta `riesgo` del [cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html), con el entorno activado. El programa compara la FFT con Panjer para varios tamaños de malla y cronometra las dos con λ grande.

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

1. Guarda este programa como `fft_panjer.py`.

```
"""Cap. 7: la Poisson compuesta con numpy.fft frente a la recursión de Panjer.
Uso: python fft_panjer.py   (en la carpeta riesgo, con el entorno activado; escribe fft_panjer.png)"""
import time

import matplotlib.pyplot as plt
import numpy as np

import tr

h = 50
f = tr.discretizar(tr.SEV, h, 400)          # severidad gamma(2; 750) en 0, 50, …, 20 000

def agregada_fft(lam, f, n):
    relleno = np.zeros(n)
    relleno[:len(f)] = f                     # ceros hasta n puntos
    fhat = np.fft.fft(relleno)
    return np.real(np.fft.ifft(np.exp(lam * (fhat - 1))))

print("λ = 50: Panjer contra FFT según el número de puntos n")
g = tr.panjer_poisson(50, f, 10000)      # más allá del mayor n, para sumar la cola desde nh
for n in (1024, 2048, 3000, 4096, 8192):
    ff = agregada_fft(50, f, n)
    m = min(n, len(g))
    print(f"  n = {n:5d}: diferencia total {np.abs(ff[:m] - g[:m]).sum():.2e}, P(S >= n·h) = {g[n:].sum():.2e}")

print("\nTiempos (segundos) con λ grande")
for lam, m, n in ((50, 6000, 8192), (200, 12000, 16384), (700, 30000, 32768)):
    t0 = time.perf_counter()
    g = tr.panjer_poisson(lam, f, m)
    t1 = time.perf_counter()
    ff = agregada_fft(lam, f, n)
    t2 = time.perf_counter()
    q = np.searchsorted(g.cumsum(), 0.995) * h
    qf = np.searchsorted(ff.cumsum(), 0.995) * h
    print(f"  λ = {lam}: Panjer {t1 - t0:.4f}, FFT {t2 - t1:.4f}; percentil 99,5: {q} y {qf}")

g = tr.panjer_poisson(50, f, 3000)
ff = agregada_fft(50, f, 2048)
x = np.arange(3001) * h
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(x, g, label="Panjer (exacta)")
ax.plot(x[:2048], ff, "--", label="FFT con n = 2048")
ax.axvline(2048 * h, color="red", lw=1)
ax.set_xlabel("total anual S")
ax.legend()
plt.tight_layout()
plt.savefig("fft_panjer.png", dpi=120)
plt.show()
```

2. Córrelo.

```
# Windows
python fft_panjer.py

# macOS y Linux
python3 fft_panjer.py
```

**Qué observar:** que con $n=1\,024$ y $n=2\,048$ la diferencia total es exactamente $P(S\ge nh)$ (0,97 y 0,023), como dice el teorema, y que desde $n=4\,096$ las dos coinciden hasta el redondeo: la diferencia queda cerca de $10^{-14}$, el ruido de la aritmética de la máquina, y la cola es todavía menor. La cola se suma directamente, con Panjer calculado más allá de $n$: restar de 1 la probabilidad acumulada le agregaría la pizca de severidad que se corta en 20 000 dólares y parecería que el teorema falla. Con λ grande la FFT es varias veces más rápida (en una computadora de prueba, con λ = 700, más de diez veces) y da el mismo percentil del 99,5 %. Los tiempos cambian de una máquina a otra.

## Aproximaciones: normal, gamma trasladada y normal-potencia

Antes de estas máquinas, y todavía para cuentas rápidas, se aproximaba $S$ por una distribución con los mismos momentos. Con $m=E[S]$, $\sigma_S$ su desviación y $\gamma$ su asimetría:

- **Normal.** $S\approx N(m,\sigma_S^2)$. Usa el [teorema central del límite](https://aaramirez.github.io/mate-probabilidades-avanzadas/08-teorema-central-del-limite.html); el error es del orden de $1/\sqrt\lambda$ y la curva es simétrica, aunque $S$ no lo es. Cuantil: $m+z_p\,\sigma_S$.
- **Gamma trasladada** (*translated gamma*). $S\approx k+G$, con $G$ gamma de forma $\alpha$ y escala $\eta$ (la notación del [cap. 5](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html)). Iguala media, varianza y asimetría.
- **Normal-potencia** (*normal power*, NP). Corrige el cuantil normal con la asimetría: $x_p\approx m+\sigma_S\bigl(z_p+\frac\gamma6(z_p^2-1)\bigr)$, el primer término de la expansión de Cornish y Fisher.

**Proposición 7.9** (los parámetros de la gamma trasladada). La distribución $k+G$, con $G$ gamma de forma $\alpha$ y escala $\eta$, tiene la media $m$, la desviación $\sigma_S$ y la asimetría $\gamma>0$ de $S$ si

$$
\alpha=\frac{4}{\gamma^2},\qquad\eta=\frac{\sigma_S\,\gamma}{2},\qquad k=m-\frac{2\sigma_S}{\gamma}.\tag{7.8}
$$

**Demostración · [Proposición 7.9](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#tr07-gamma).** La traslación no cambia la varianza ni el tercer momento central. La asimetría de la gamma es $2/\sqrt\alpha$, así que $\gamma=2/\sqrt\alpha$ da $\alpha=4/\gamma^2$. La varianza es $\alpha\eta^2=\sigma_S^2$, de donde $\eta=\sigma_S/\sqrt\alpha=\sigma_S\gamma/2$. Por último, la media es $k+\alpha\eta=m$, con $\alpha\eta=2\sigma_S/\gamma$. $\blacksquare$

∎

Con la cartera base, $\gamma=0{,}2309$, así que $\alpha=75$, $\eta=1\,500$ y $k=-37\,500$. Los resultados frente a la exacta:

| percentil | exacta (Panjer) | normal | gamma trasladada | normal-potencia |
|---|---|---|---|---|
| 95 % | 97 200 | 96 367 | 97 185 | 97 220 |
| 99 % | 107 350 | 105 220 | 107 406 | 107 426 |
| 99,5 % | 111 200 | 108 461 | 111 270 | 111 278 |
| 99,9 % | 119 300 | 115 143 | 119 448 | 119 418 |

La normal se queda corta en la cola: en el 99,5 % le faltan 2 739 dólares y en $P(S>110\,000)$ da 0,35 % cuando la exacta es 0,62 %, casi la mitad. Las dos que usan la asimetría yerran en decenas de dólares. No es casualidad de esta cartera, pero tampoco una garantía: las dos se pueden equivocar con montos de cola pesada, donde la asimetría ni siquiera existe (con una Pareto de $\alpha=2{,}5$ el tercer momento es infinito).

*Diagrama: **Las colas en escala logarítmica.** La normal cae demasiado rápido y subestima los totales altos; las otras dos van casi encima de la exacta.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#07-diagrama-9))

> **Laboratorio interactivo: Compara la exacta con la normal y la gamma trasladada en el percentil que elijas**
>
> Elige el percentil, la tasa de siniestros y la forma del monto. La gráfica dibuja $P(S>x)$ en escala logarítmica con las cuatro curvas, y la lectura da cada cuantil y su error. Con λ = 50 y 99,5 %, la normal queda 2 739 dólares abajo. Prueba λ = 10 y λ = 200: ¿cuánto se reduce el error relativo de la normal?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#07-lab-5

### Práctica (en la terminal): `actuar::aggregateDist`: la distribución agregada por Panjer, por simulación y por aproximación normal

Necesitas R con el paquete `actuar`, instalado en tu máquina (desde la consola de R, `install.packages("actuar")`) o en [webR](https://webr.r-wasm.org/latest/) en el navegador, sin instalar nada (ahí el paquete se instala con la misma orden). Copia el guion en la consola o guárdalo como `agregada.R`.

```
# Windows, macOS y Linux
Rscript -e "install.packages('actuar', repos='https://cloud.r-project.org')"
Rscript agregada.R
```

```
# Distribución agregada de la cartera base: recursión, simulación, normal y gamma trasladada
library(actuar)
set.seed(2026)

lambda <- 50
h <- 50
fx <- discretize(pgamma(x, shape = 2, scale = 750), from = 0, to = 20000,
                 step = h, method = "rounding")

rec <- aggregateDist("recursive", model.freq = "poisson", model.sev = fx,
                     lambda = lambda, x.scale = h, maxit = 10000)
sim <- aggregateDist("simulation", nb.simul = 100000,
                     model.freq = expression(data = rpois(50)),
                     model.sev = expression(data = rgamma(2, scale = 750)))

media <- lambda * 1500
varianza <- lambda * 2 * 3 * 750^2
sesgo <- lambda * 2 * 3 * 4 * 750^3 / varianza^1.5
nor <- aggregateDist("normal", moments = c(media, varianza))

p <- c(0.99, 0.995)
alfa <- 4 / sesgo^2
escala <- sqrt(varianza) * sesgo / 2
corrimiento <- media - 2 * sqrt(varianza) / sesgo

tabla <- rbind(
  recursion = quantile(rec, p),
  simulacion = quantile(sim, p),
  normal = quantile(nor, p),
  gamma_trasladada = corrimiento + qgamma(p, shape = alfa, scale = escala)
)
colnames(tabla) <- c("99 %", "99,5 %")
print(round(tabla))
cat("error frente a la recursion en 99,5 %:\n")
print(round(tabla[, 2] - tabla[1, 2]))
cat("media de la recursion:", round(mean(rec)), " P(S > 90000):", round(1 - rec(90000), 4), "\n")

curve(1 - rec(x), from = 75000, to = 135000, log = "y", n = 1000,
      xlab = "total anual", ylab = "P(S > x)")
curve(1 - pnorm(x, media, sqrt(varianza)), add = TRUE, col = "red")
curve(1 - pgamma(x - corrimiento, shape = alfa, scale = escala), add = TRUE, col = "blue", lty = 2)
```

1. El parámetro `maxit` importa: sin él la recursión de `actuar` se detiene a los 500 pasos (25 000 dólares) y avisa que no terminó.
2. Cambia `nb.simul` a 10 000 y mira cuánto se mueve la estimación simulada.

**Qué observar:** en el 99,5 %, la recursión da 111 200, la simulación 111 208, la gamma trasladada 111 270 y la normal 108 461, es decir, la normal es la que más se aleja (2 739 menos). `P(S > 90 000)` sale 0,1259.

## Comparación del modelo individual y del colectivo

El [individual](https://aaramirez.github.io/mate-teoria-del-riesgo/04-modelo-individual.html) es más fiel a una cartera concreta: cada póliza tiene su probabilidad $q_i$ y su monto, y en un año cada una tiene a lo sumo un siniestro. El colectivo permite varios siniestros por póliza y se calcula más rápido. Para acercarlos se toma $\lambda_i=q_i$ por póliza (misma media) y se usa el cierre: $\lambda=\sum q_i$, con el monto mezclado. La media coincide y la varianza del colectivo es **mayor**: $\sum q_iE[X_i^2]$ frente a $\sum\bigl(q_iE[X_i^2]-q_i^2E[X_i]^2\bigr)$. La diferencia, $\sum q_i^2E[X_i]^2$, es pequeña si las $q_i$ son pequeñas.

Con el seguro de vida de grupo del cap. 4 (30 conductores de los socios, $\lambda=0{,}85$):

|  | media | desviación | $P(S=0)$ | cuantil 99 % |
|---|---|---|---|---|
| individual (exacto) | 19 000 | 22 930 | 0,4214 | 90 000 |
| colectivo (Poisson) | 19 000 | 23 452 | 0,4274 | 100 000 |

El colectivo es un poco más **conservador**: da una cola más pesada. Con las 500 pólizas de automóvil ocurre lo mismo: si cada una tuviera a lo sumo un siniestro (probabilidad 0,10), el total sería una binomial compuesta, con desviación 12 550 y cuantil del 99,5 % de 109 850, frente a 12 990 y 111 200 de la Poisson. La otra aproximación habitual, $\lambda_i=-\ln(1-q_i)$, iguala la probabilidad de no tener siniestros en lugar de la media.

*Diagrama: **Individual contra colectivo en el grupo de 30.** Las barras casi coinciden; el colectivo, con la misma media, tiene la cola un poco más pesada.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#07-diagrama-10))

> **En la práctica.** Con severidades y frecuencias ajustadas a datos, el modelo colectivo alimenta el capital: la prima, la retención del reaseguro y la probabilidad de ruina de los capítulos siguientes salen de la distribución de $S$. Las aproximaciones sirven para revisar de cabeza un número; para decidir con el 99,5 % se calcula la distribución.

## Ejercicios

**Ejercicio 7.1** ★☆☆. Si la mutual creciera a 800 pólizas con la misma frecuencia ($\lambda=80$) y los mismos montos, ¿cuál sería $E[S]$ y su desviación? ¿Cómo cambia el coeficiente de variación respecto de la cartera actual?

**Pista.** $\operatorname{Var}(S)=\lambda E[X^2]$ con $E[X^2]=3\,375\,000$.

**Solución.** $E[S]=80\cdot1\,500=120\,000$ y $\operatorname{Var}(S)=270\,000\,000$, desviación 16 432. El coeficiente de variación baja de $12\,990/75\,000=0{,}173$ a $0{,}137$: un factor $\sqrt{50/80}$.

**Ejercicio 7.2** ★☆☆. Dos carteras independientes: A, con $\lambda=30$ y montos gamma(2; 750), y B, con $\lambda=10$ y montos exponenciales de media 3 000. ¿Qué Poisson compuesta es la suma? Calcula su media y su desviación.

**Pista.** El cierre: $\lambda=40$; los momentos de la mezcla son el promedio ponderado de los momentos.

**Solución.** $\lambda=40$, $F=\tfrac34F_A+\tfrac14F_B$. $E[X]=(30\cdot1\,500+10\cdot3\,000)/40=1\,875$, así que $E[S]=75\,000$. $E[X^2]=(30\cdot3\,375\,000+10\cdot18\,000\,000)/40=7\,031\,250$, $\operatorname{Var}(S)=281\,250\,000$ y desviación 16 771.

**Ejercicio 7.3** ★★☆. Los montos valen 1 000 con probabilidad 0,6 y 2 000 con 0,4, y $N\sim\text{Poisson}(1)$. Calcula con Panjer $g_0,\dots,g_3$ y $P(S>3\,000)$.

**Pista.** $h=1\,000$, $f_1=0{,}6$, $f_2=0{,}4$, $g_s=\frac1s\sum_j j f_j g_{s-j}$.

**Solución.** $g_0=e^{-1}=0{,}367879$; $g_1=f_1g_0=0{,}220728$; $g_2=\frac12(f_1g_1+2f_2g_0)=0{,}213370$; $g_3=\frac13(f_1g_2+2f_2g_1)=0{,}101535$. Suman 0,903512, así que $P(S>3\,000)=0{,}0965$.

**Ejercicio 7.4** ★★☆. Con $\lambda=100$ y montos gamma(2; 750), calcula los parámetros de la gamma trasladada.

**Pista.** La asimetría escala como $1/\sqrt\lambda$: parte de $\gamma=0{,}2309$ con $\lambda=50$.

**Solución.** $\gamma=0{,}2309/\sqrt2=0{,}1633$, $\sigma_S=\sqrt{100\cdot3\,375\,000}=18\,371$. Entonces $\alpha=4/\gamma^2=150$, $\eta=\sigma_S\gamma/2=1\,500$ y $k=150\,000-2\cdot18\,371/0{,}1633=-75\,000$.

**Ejercicio 7.5** ★★☆. Usa la cota de Chernoff, $P(S\ge x)\le\exp\bigl(\lambda(M_X(r)-1)-rx\bigr)$, con $\lambda=50$, $M_X(r)=(1-750r)^{-2}$ y $r=0{,}0004$, para acotar el aliasing con $n=4\,096$ y $h=50$.

**Pista.** $x=nh=204\,800$.

**Solución.** $750r=0{,}3$, $M_X=1/0{,}49=2{,}0408$, $\lambda(M_X-1)=52{,}04$ y $rx=81{,}92$. La cota es $e^{52{,}04-81{,}92}=e^{-29{,}88}\approx1{,}1\cdot10^{-13}$: el error por aliasing queda por debajo de ese número.

**Ejercicio 7.6** ★★☆. Prueba que si $S\sim\text{CP}(\lambda,F)$ los cumulantes son $\kappa_k=\lambda E[X^k]$ y que la asimetría es del orden $1/\sqrt\lambda$.

**Pista.** $K_S(r)=\lambda(M_X(r)-1)$ y $M_X(r)=\sum_kE[X^k]r^k/k!$.

**Solución.** $K_S(r)=\ln M_S(r)=\lambda\bigl(M_X(r)-1\bigr)=\sum_{k\ge1}\lambda E[X^k]\,r^k/k!$, así que el coeficiente de $r^k/k!$, el cumulante, es $\lambda E[X^k]$. Luego $\gamma=\kappa_3/\kappa_2^{3/2}=\lambda E[X^3]/(\lambda E[X^2])^{3/2}=\lambda^{-1/2}E[X^3]/E[X^2]^{3/2}$.

**Ejercicio 7.7** ★★★. Demuestra la recursión de Panjer para la binomial compuesta: con $N\sim\text{Bin}(m,q)$, ¿cuáles son $a$, $b$ y $g_0$? Comprueba la condición $1-af_0>0$.

**Pista.** Calcula $p_n/p_{n-1}=\frac{m-n+1}{n}\cdot\frac{q}{1-q}$ y escríbelo como $a+b/n$.

**Solución.** $p_n/p_{n-1}=-\frac{q}{1-q}+\frac{(m+1)q/(1-q)}{n}$, así que $a=-q/(1-q)<0$ y $b=(m+1)q/(1-q)$. $g_0=P_N(f_0)=(1-q+qf_0)^m$. Como $a<0$, $1-af_0\ge1>0$. La recursión es entonces [(7.6)](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html#eq:tr07-panjer) con esos valores; es la que calcula las 500 pólizas de la comparación.

**Ejercicio 7.8** ★★★. Sea $\Lambda$ una tasa aleatoria cualquiera con media $\lambda$ y varianza finita, y $S\mid\Lambda\sim\text{CP}(\Lambda,F)$. Demuestra que $\operatorname{Var}(S)=\lambda E[X^2]+\operatorname{Var}(\Lambda)\mu^2$ y que, si $\operatorname{Var}(\Lambda)=c\lambda^2$, el coeficiente de variación tiende a $\sqrt c$.

**Pista.** Descompón la varianza condicionando en $\Lambda$.

**Solución.** $\operatorname{Var}(S)=E[\Lambda E[X^2]]+\operatorname{Var}(\Lambda\mu)=\lambda E[X^2]+\mu^2\operatorname{Var}(\Lambda)$. Entonces $\operatorname{Var}(S)/(\lambda\mu)^2=E[X^2]/(\lambda\mu^2)+\operatorname{Var}(\Lambda)/\lambda^2\to c$, y su raíz es $\sqrt c$. Con la gamma, $c=1/r$.

## Con la IA

### Prompt para la IA: Explícame mi distribución agregada

```
Tengo una Poisson compuesta con λ y una severidad que te describo. Explícame, sin darme el resultado hecho, cómo discretizar la severidad, cuántos puntos necesito para que la recursión de Panjer llegue al cuantil que me interesa y cómo elegir n para la FFT usando una cota de la cola. Después revisa mi código y señala errores de índices.
```

## La idea clave

El total de una cartera es $S=X_1+\dots+X_N$. Sus momentos salen de condicionar en $N$, y con $N$ Poisson las carteras independientes se suman en otra Poisson compuesta. Cuando $N$ es de la clase $(a,b,0)$, la distribución entera se calcula paso a paso con Panjer; la FFT la calcula toda de una vez, con un error igual a la probabilidad de la cola que no cabe en la malla. La normal queda corta en la cola derecha; la gamma trasladada y la normal-potencia, que usan la asimetría, casi aciertan.

*Con la recursión de Panjer, la distribución de una suma aleatoria se calcula exacta en un número finito de pasos.*

## Pruébate

### Pruébate

- **¿Cuál es la varianza de una Poisson compuesta?**
  Respuesta: $\lambda E[X^2]$.
- **¿De dónde salen las dos partes de la varianza de una suma aleatoria?**
  Respuesta: De los montos, $E[N]\sigma^2$, y del número de siniestros, $\operatorname{Var}(N)\mu^2$.
- **¿Qué es la suma de dos Poisson compuestas independientes?**
  Respuesta: Otra, con la tasa sumada y el monto mezclado con pesos $\lambda_i/\lambda$.
- **¿Qué pide Panjer sobre $N$?**
  Respuesta: Que sea de la clase $(a,b,0)$: Poisson, binomial o binomial negativa.
- **¿Cuál es el error por aliasing de la FFT?**
  Respuesta: La probabilidad de que $S$ sea al menos $nh$, sumada de vuelta al principio de la malla.
- **¿Qué aproximación usa la asimetría?**
  Respuesta: La gamma trasladada y la normal-potencia.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Por qué la FFT necesita solo del orden de $n\log n$ operaciones en lugar de $n^2$?
   Pista: busca «Cooley-Tukey algorithm».
2. ¿Qué es la inclinación exponencial (*exponential tilting*) y cómo reduce el aliasing sin agrandar la malla?
   Pista: busca «exponential tilting FFT aggregate loss».
3. Cuando $g_0$ desborda a cero, se puede escalar la recursión o partir $\lambda$ en trozos y convolucionar los resultados. ¿Cuál de las dos acumula menos error y cuál cuesta menos?
   Pista: busca «Panjer recursion underflow scaling».
4. ¿Qué es la recursión de De Pril para el modelo individual?
   Pista: busca «De Pril recursion individual risk model».
5. ¿Cómo se estiman con simulación cuantiles muy extremos sin millones de réplicas?
   Pista: busca «importance sampling compound Poisson tail».

## Para saber más

### Para saber más

- [Panjer (1981), Recursive evaluation of a family of compound distributions](https://www.casact.org/library/astin/vol12no1/22.pdf) · el artículo original de la recursión (PDF)
- [Embrechts y Frei, Panjer recursion versus FFT for compound distributions](http://hdl.handle.net/20.500.11850/20787) · cuándo conviene cada método y cómo controlar el aliasing
- [actuar: modelos de riesgo](https://cran.r-project.org/web/packages/actuar/vignettes/risk.pdf) · la documentación de aggregateDist, con los cinco métodos
- [numpy.fft](https://numpy.org/doc/stable/reference/routines.fft.html) · la convención de signos y de normalización de la FFT
- [Poisson compuesto (Procesos estocásticos)](https://aaramirez.github.io/mate-procesos-estocasticos/04-poisson-compuesto-y-no-homogeneo.html) · la versión en el tiempo, con el proceso de Poisson compuesto
- [Teorema central del límite](https://aaramirez.github.io/mate-probabilidades-avanzadas/08-teorema-central-del-limite.html) · por qué y cuándo la normal aproxima una suma
- [Distribución de Poisson compuesta (Wikipedia)](https://en.wikipedia.org/wiki/Compound_Poisson_distribution) · cumulantes, ejemplos y relación con Tweedie, en inglés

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

---

# El problema de la ruina y el modelo de Cramér-Lundberg

*La mutual empieza el año con 20 000 dólares de capital, cobra 90 000 en primas y paga siniestros que llegan cuando quieren. ¿Con qué probabilidad se queda algún día sin dinero? El modelo de Cramér-Lundberg contesta 0,0414, demuestra que la respuesta nunca pasa de una exponencial que cae con el capital, explica por qué sin recargo la ruina es segura y muestra cuánto se deja a deber cuando ocurre. Los datos son ficticios.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html.

El material de Matemática está en proceso de curado: puede tener errores.

Hasta ahora el riesgo se medía a un año: cuánto puede sumar el total $S$ y con qué probabilidad supera la prima. Pero una mutual no se liquida cada diciembre. El dinero que sobra un año queda para el siguiente, y lo que importa es si, en algún momento del camino, la caja se vacía. Ese es el **problema de la ruina** (*ruin problem*), y tiene una teoría exacta.

**Observación 13.1** (El caso de Mutual Ejemplo). **Mutual Ejemplo** es una mutual pequeña (ficticia) de 500 vehículos, propiedad de sus socios; **Belisario Montilla** es su actuario. Espera $\lambda=50$ siniestros al año, con montos gamma de forma 2 y escala 750 (media $\mu=1\,500$), cobra $c=90\,000$ al año (recargo $\theta=0{,}20$) y tiene un capital inicial de $u=20\,000$. La «severidad exponencial» de comparación tiene la misma media.

> **Imagínalo así.** Piensa en un tanque de agua con una llave que lo llena a ritmo constante y un desagüe que alguien abre a golpes, sin aviso, sacando de una vez una cantidad distinta cada vez. Si la llave apenas compensa lo que sale en promedio, el nivel sube y baja sin rumbo y tarde o temprano toca fondo. Si la llave da un poco más, el tanque tiende a llenarse, y el peligro está casi todo al principio, cuando hay poca agua.

## El proceso de excedente con llegadas de Poisson (el proceso de Poisson está en Procesos estocásticos)

Los siniestros llegan en instantes $T_1<T_2<\cdots$ de un **proceso de Poisson** (*Poisson process*) de tasa $\lambda$: las esperas $W_i=T_i-T_{i-1}$ son independientes y exponenciales de media $1/\lambda$, y el número $N(t)$ de siniestros hasta $t$ es Poisson de media $\lambda t$. Se demuestra en [el proceso de Poisson](https://aaramirez.github.io/mate-procesos-estocasticos/03-proceso-de-poisson.html), y el total pagado es el [proceso de Poisson compuesto](https://aaramirez.github.io/mate-procesos-estocasticos/04-poisson-compuesto-y-no-homogeneo.html).

**Definición 13.2** (proceso de excedente). Sean $u\ge0$ el capital inicial, $c>0$ la prima que entra por unidad de tiempo y $X_1,X_2,\dots$ montos positivos, independientes, de distribución común $F$ con media finita $\mu$, independientes del proceso de Poisson. El **proceso de excedente** (*surplus process*, también reserva) es

$$
U(t)=u+ct-S(t),\qquad S(t)=\sum_{i=1}^{N(t)}X_i .\tag{13.1}
$$

Se llama **modelo de Cramér-Lundberg** (*Cramér-Lundberg model*) o modelo clásico de riesgo.

La trayectoria es un diente de sierra: sube en línea recta con pendiente $c$ y cae de golpe $X_i$ en cada siniestro. Filip Lundberg lo introdujo en su tesis de 1903 y Harald Cramér lo retomó y lo desarrolló con rigor en la década de 1930.

*Diagrama: **Anatomía de una trayectoria.** La reserva parte de $u=20\,000$, sube a razón de la prima y cae en cada siniestro. Cuando cruza cero ocurre la ruina en el instante $T$; lo que queda bajo cero es el déficit.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#13-diagrama-1))

El modelo supone mucho: que la prima es constante, que no hay intereses ni gastos, que las llegadas no tienen estaciones y que un siniestro no provoca otro. Aun así deja ver la relación entre capital, recargo y forma de las pérdidas.

Hay una observación que convierte el problema en uno más simple. Entre dos siniestros la reserva **sube**, así que solo puede volverse negativa en el instante de un siniestro. Justo después del siniestro $n$,

$$
U(T_n)=u-\sum_{i=1}^{n}Y_i,\qquad Y_i=X_i-cW_i .\tag{13.2}
$$

Las $Y_i$ son independientes e idénticamente distribuidas: es un [paseo al azar](https://aaramirez.github.io/mate-procesos-estocasticos/02-paseo-al-azar.html), con $E[Y]=\mu-c/\lambda$.

*Diagrama: **Del tiempo continuo al paseo al azar.** Basta mirar la reserva en los siniestros. La pérdida neta acumulada $S_n=Y_1+\dots+Y_n$ es un paseo al azar y la ruina ocurre si su máximo supera $u$.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#13-diagrama-2))

> **Laboratorio interactivo: Trayectorias del excedente: mueve el capital inicial y el recargo y mira cuántas se arruinan**
>
> Elige $u$, $\theta$ y el tipo de monto. El dibujo muestra 40 trayectorias de cinco años (las que caen bajo cero se pintan aparte) y la lectura cuenta las ruinas en 2 000 trayectorias con semilla, junto a la probabilidad exacta sin plazo. Arranca en el caso de la mutual. Antes de moverlo, apuesta: ¿qué baja más la ruina, duplicar el capital a 40 000 o duplicar el recargo a 0,40?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#13-lab-1

## Probabilidad de ruina y la condición de beneficio neto

**Definición 13.3** (probabilidad de ruina). El **instante de ruina** (*time of ruin*) es $\tau=\inf\{t>0:U(t)<0\}$, con $\inf\emptyset=\infty$. La **probabilidad de ruina** (*ruin probability*) sin plazo y con plazo $t$ son

$$
\psi(u)=P(\tau<\infty\mid U(0)=u),\qquad\psi(u,t)=P(\tau\le t\mid U(0)=u).\tag{13.3}
$$

Se suele escribir la prima como $c=(1+\theta)\lambda\mu$, con $\theta$ el recargo relativo. Entonces $E[Y]=-\theta\mu$: con la cartera base, en cada siniestro la reserva gana en promedio $\theta\mu=300$ dólares, y $c-\lambda\mu=15\,000$ al año. La **condición de beneficio neto** (*net profit condition*) es $c>\lambda\mu$, es decir, $\theta>0$. Sin ella no hay nada que calcular:

**Teorema 13.4** (sin beneficio neto la ruina es segura). Si $c<\lambda\mu$, entonces $\psi(u)=1$ para todo $u\ge0$; si $c=\lambda\mu$ y además $E[X^2]<\infty$, también (la hipótesis de varianza finita solo acorta la demostración: un paseo de media cero que no sea constante oscila también sin ella). Si $c>\lambda\mu$, el máximo $\sup_nS_n$ es finito con probabilidad 1 y $\psi(u)\to0$ cuando $u\to\infty$.

La idea: con deriva a favor de las pérdidas o nula, el paseo $S_n$ sube por encima de cualquier nivel. Con deriva en contra, se va a $-\infty$ y solo puede haber subido hasta un máximo finito.

**Demostración · [Teorema 13.4](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#tr13-neto).** **Caso $\theta<0$.** Por la ley fuerte de los grandes números ([modos de convergencia](https://aaramirez.github.io/mate-probabilidades-avanzadas/05-modos-de-convergencia.html)), $S_n/n\to E[Y]=-\theta\mu>0$ con probabilidad 1, luego $S_n\to\infty$ y supera $u$.

**Caso $\theta=0$.** Aquí $E[Y]=0$ y $\sigma^2=\operatorname{Var}Y=\operatorname{Var}X+c^2/\lambda^2$ es positiva y finita. Fija $K>0$ y sea $A_n=\{S_n>K\sigma\sqrt n\}$. Por el teorema central del límite, $P(A_n)\to1-\Phi(K)>0$. Como $P(\limsup A_n)\ge\limsup P(A_n)$, el suceso $B=\{A_n\text{ ocurre para infinitos }n\}$ tiene probabilidad positiva. Ahora bien, $B$ no cambia si se permutan un número finito de las $Y_i$, porque a partir de cierto $n$ la suma $S_n$ no se entera. Por la **ley 0-1 de Hewitt-Savage** (*Hewitt-Savage zero-one law*), un suceso así, con variables independientes e idénticamente distribuidas, tiene probabilidad 0 o 1. Luego $P(B)=1$: con seguridad $S_n$ supera $K\sigma\sqrt n$ infinitas veces, y en particular supera $u$.

**Caso $\theta>0$.** $S_n/n\to-\theta\mu<0$, así que $S_n\to-\infty$ y $\sup_nS_n$ es el máximo de un número finito de términos positivos, finito. Entonces $\psi(u)=P(\sup_nS_n>u)\to0$. $\blacksquare$

∎

Con la **prima pura** ($\theta=0$), que el [cap. 3](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html) dejó como sospechosa, la ruina es segura aunque el capital sea de un millón. Lo que el teorema no dice es cuánto tarda. En una simulación de 100 000 carteras que parten de 20 000 se arruina el 12,8 % en 1 año, el 47,6 % en 5, el 71,8 % en 20 y el 85,7 % en 80. Las oscilaciones crecen como $\sqrt t$, despacio. Con un recargo negativo todo es más rápido.

*Diagrama: **Tres regímenes.** Las mismas llegadas y montos con $\theta=-0{,}1$, $0$ y $0{,}2$. Con recargo negativo la reserva baja; con cero se abre como un abanico; con 0,2 la mayoría sube y el riesgo queda al comienzo.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#13-diagrama-3))

> **Laboratorio interactivo: Condición de beneficio neto: baja el recargo a cero y mira todas las trayectorias arruinarse tarde o temprano**
>
> El laboratorio sigue 800 carteras durante 200 años y dibuja la fracción que ya quebró según el tiempo, en escala logarítmica. Sin recargo y con 20 000 de capital, cerca del 72 % quiebra en 20 años. Antes de tocar nada, apuesta: con el doble de capital, ¿esa fracción baja a la mitad o se queda bastante por encima? Pon $u=40\,000$ y pulsa «Bajar el recargo a cero». Después mueve $\theta$ a valores negativos y positivos: ¿cuál es la forma de la curva en cada régimen y dónde se detiene?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#13-lab-2

## El coeficiente de ajuste

Con $\theta>0$, ¿cuánto vale $\psi(u)$? La llave es un número que mide, en unidades de $1/\text{dólar}$, cuán segura es la combinación de prima y pérdidas. Sea $M_X(r)=E[e^{rX}]$ la **generatriz de momentos** (*moment generating function*) del monto.

**Definición 13.5** (coeficiente de ajuste). El **coeficiente de ajuste** (*adjustment coefficient*) o exponente de Lundberg es el número $R>0$ que cumple la **ecuación de Lundberg**

$$
\lambda\bigl(M_X(r)-1\bigr)=cr,\qquad\text{es decir,}\qquad M_X(r)=1+(1+\theta)\mu r .\tag{13.4}
$$

Equivale a $E[e^{rY}]=1$, porque $E[e^{-rcW}]=\lambda/(\lambda+cr)$ y así $E[e^{rY}]=\lambda M_X(r)/(\lambda+cr)$.

**Proposición 13.6** (existencia, unicidad y una cota). Sea $r_\infty=\sup\{r:M_X(r)<\infty\}>0$, supón que $M_X(r)\to\infty$ cuando $r\uparrow r_\infty$ (con $r_\infty$ finito o infinito) y $\theta>0$. Entonces existe un único $R\in(0,r_\infty)$ que cumple [(13.4)](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#eq:tr13-lundberg), y además $R\le 2\theta\mu/E[X^2]$.

**Demostración · [Proposición 13.6](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#tr13-existe).** Sea $h(r)=\lambda(M_X(r)-1)-cr$. Es $h(0)=0$, $h'(0)=\lambda\mu-c<0$ y $h''(r)=\lambda E[X^2e^{rX}]>0$: $h$ es estrictamente convexa, empieza bajando y, por ser convexa, cruza el cero a lo sumo una vez más.

Falta ver que $h\to\infty$. Si $r_\infty<\infty$ es porque $M_X\to\infty$ y $cr$ queda acotado. Si $r_\infty=\infty$, como $X>0$ hay $\delta>0$ con $P(X>\delta)=p>0$, así que $M_X(r)\ge pe^{r\delta}$, que crece más rápido que cualquier recta. En ambos casos $h$ se vuelve positiva y, por continuidad, hay una raíz.

**La cota.** Para $x\ge0$, $e^{rx}\ge1+rx+r^2x^2/2$. Tomando esperanza en $r=R$: $1+(1+\theta)\mu R=M_X(R)\ge1+\mu R+R^2E[X^2]/2$, de donde $\theta\mu\ge RE[X^2]/2$. $\blacksquare$

∎

**Ejemplo 13.7** (el coeficiente de la mutual). Para la gamma, $M_X(r)=(1-750r)^{-2}$ con $r<1/750$. Con $x=750r$ la ecuación es $(1+2{,}4x)(1-x)^2=1$, o sea $x\,(2{,}4x^2-3{,}8x+0{,}4)=0$. La raíz positiva menor que 1 es $x=(3{,}8-\sqrt{10{,}6})/4{,}8$, y

$$
R=\frac{3{,}8-\sqrt{10{,}6}}{3\,600}=0{,}000151177 .
$$

La cota $2\theta\mu/E[X^2]$ es $600/3\,375\,000=0{,}000177778$. Con severidad exponencial, $M_X(r)=1/(1-1\,500r)$ y $R=\theta/((1+\theta)\mu)=1/9\,000=0{,}000111111$: la misma media con más dispersión da un $R$ menor.

Ese $0{,}000151177$ ya apareció. En el [cap. 3](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html) era la aversión $a$ con la que la **prima exponencial** del total del año iguala los 90 000. No es casualidad: la prima exponencial de $S$ es $\frac1a\ln E[e^{aS}]=\lambda(M_X(a)-1)/a$, y pedir que valga $c$ es la ecuación [(13.4)](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#eq:tr13-lundberg). El coeficiente de ajuste es la aversión al riesgo que hace justo el precio que ya se cobra.

*Diagrama: **La ecuación de Lundberg como cruce.** La generatriz $M(r)$ sale de 1 con pendiente $\mu$, menor que la de la recta $(1+\theta)\mu$, y como es convexa la vuelve a cruzar una vez: en $R$.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#13-diagrama-4))

*Diagrama: **El recargo compra $R$.** El coeficiente crece con $\theta$: en $\theta=0$ es cero. La gamma, menos variable que la exponencial, tiene $R$ mayor, y la cota $2\theta\mu/E[X^2]$ es buena para recargos pequeños.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#13-diagrama-5))

> **Laboratorio interactivo: El coeficiente de ajuste: mira la raíz de la ecuación de Lundberg como cruce de dos curvas y muévela con el recargo**
>
> Mueve $\theta$ y mira la recta abrirse y $R$ correr a la derecha. El tercer deslizador prueba un $r$ cualquiera y dice el signo de $h(r)$. Cambia el monto a exponencial o fijo: con la misma media, ¿cuál tiene el $R$ más grande y por qué? Con $\theta=0$, ¿qué pasa con la raíz?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#13-lab-3

## La desigualdad de Lundberg por martingalas (demostración)

Lundberg no calculó $\psi(u)$: la acotó. Su cota es la herramienta más citada de la teoría.

**Teorema 13.8** (desigualdad de Lundberg). Si $\theta>0$ y $R$ existe, para todo $u\ge0$

$$
\psi(u)\le e^{-Ru}.\tag{13.5}
$$

La idea: con $E[e^{RY}]=1$, la cantidad $e^{RS_n}$ no sube ni baja en promedio. Empieza en 1, y en los caminos que se arruinan vale más que $e^{Ru}$; no puede haber muchos.

**Demostración · [Teorema 13.8](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#tr13-cota).** Sea $Z_n=e^{RS_n}$, con $S_n=Y_1+\dots+Y_n$ y $Z_0=1$. Como $Y_{n+1}$ es independiente del pasado y $E[e^{RY}]=1$,

$$
E[Z_{n+1}\mid Y_1,\dots,Y_n]=Z_n\,E[e^{RY_{n+1}}]=Z_n,
$$

así que $(Z_n)$ es una [martingala](https://aaramirez.github.io/mate-procesos-estocasticos/10-martingalas.html). Sea $\sigma=\min\{n:S_n>u\}$, el número del siniestro que arruina; es un tiempo de parada. Para $n$ fijo, $\sigma\wedge n$ está acotado y el teorema de parada opcional da $E[Z_{\sigma\wedge n}]=1$. Como $Z\ge0$,

$$
1\ge E\bigl[Z_\sigma\,\mathbf 1\{\sigma\le n\}\bigr]\ge e^{Ru}\,P(\sigma\le n),
$$

porque en la ruina $S_\sigma>u$. Al hacer $n\to\infty$, $P(\sigma\le n)\uparrow\psi(u)$. $\blacksquare$

∎

En tiempo continuo la misma idea dice que $e^{-RU(t)}$ es una martingala, porque $E\bigl[e^{-R(U(t+s)-U(t))}\bigr]=e^{-Rcs+\lambda s(M_X(R)-1)}=1$.

*Diagrama: **La demostración en cinco pasos.** Elegir $R$, ver que $e^{RS_n}$ es martingala, detener en la ruina, tirar la parte sin ruina y pasar al límite.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#13-diagrama-6))

La demostración deja además una fórmula exacta, que dice cuánto se pierde al acotar.

**Corolario 13.9** (la ruina y el déficit). Sea $D=-U(\tau)$ el déficit en la ruina. Entonces

$$
\psi(u)=\frac{e^{-Ru}}{E\bigl[e^{RD}\mid\tau<\infty\bigr]}.\tag{13.6}
$$

**Demostración · [Corolario 13.9](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#tr13-identidad).** De $E[Z_{\sigma\wedge n}]=1$ sale $1=E[Z_\sigma\mathbf 1\{\sigma\le n\}]+E[Z_n\mathbf 1\{\sigma>n\}]$. En el segundo término $S_n\le u$, así que $Z_n\le e^{Ru}$ está acotada, y como $S_n\to-\infty$, $Z_n\to0$: por convergencia dominada el término se anula. Queda $1=E[e^{RS_\sigma}\mathbf 1\{\sigma<\infty\}]$. En la ruina $S_\sigma=u+D$, de modo que $1=e^{Ru}\,\psi(u)\,E[e^{RD}\mid\tau<\infty]$. $\blacksquare$

∎

Como $D>0$, el denominador es mayor que 1, y la desigualdad es siempre estricta. Con los datos de la mutual:

| capital $u$ | 0 | 10 000 | 20 000 | 40 000 |
|---|---|---|---|---|
| cota $e^{-Ru}$ | 1 | 0,2205 | 0,0486 | 0,0024 |
| $\psi(u)$ exacta | 0,8333 | 0,1878 | 0,0414 | 0,0020 |

La cota sobra un 17 % en todo el tramo de la derecha. Sirve al revés: para asegurar $\psi(u)\le0{,}5\,\%$ basta con $u=\ln 200/R=35\,047$, y el capital exacto es 33 986.

### Práctica (en la terminal): El coeficiente de ajuste con brentq y la ruina por simulación

En la carpeta `riesgo` del [cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html), con el entorno activado, descarga `tr.py`:

```
# Windows
.\.venv\Scripts\Activate.ps1
curl.exe -O https://aaramirez.github.io/mate-teoria-del-riesgo/datos/tr.py

# macOS y Linux
source .venv/bin/activate
curl -O https://aaramirez.github.io/mate-teoria-del-riesgo/datos/tr.py
```

1. Guarda como `ruina.py`:

```
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import brentq
from tr import LAMBDA, MEDIA_X, FORMA, ESCALA, THETA, PRIMA

def M(r):                      # generatriz de momentos de la gamma
    return (1 - ESCALA * r) ** -FORMA

def lundberg(r):               # su raíz positiva es el coeficiente de ajuste
    return LAMBDA * (M(r) - 1) - PRIMA * r

R = brentq(lundberg, 1e-6, 0.999 / ESCALA)
print(f"R = {R:.9f}")

# ψ(u) por simulación: la ruina solo puede ocurrir cuando llega un siniestro
rng = np.random.default_rng(2026)
n_rep, n_sin = 20_000, 3_000          # 3 000 siniestros son unos 60 años
maximo = np.empty(n_rep)              # máximo de (pagos − primas) en cada trayectoria
for ini in range(0, n_rep, 2_000):
    W = rng.exponential(1 / LAMBDA, (2_000, n_sin))     # tiempos entre siniestros
    X = rng.gamma(FORMA, ESCALA, (2_000, n_sin))        # montos
    maximo[ini:ini + 2_000] = np.cumsum(X - PRIMA * W, axis=1).max(axis=1)

print("      u    simulada   exacta    cota e^(-Ru)")
us = [0, 5_000, 10_000, 20_000, 30_000, 40_000]
for u in us:
    exacta = 0.851792 * np.exp(-0.000151177 * u) - 0.018459 * np.exp(-0.00195993 * u)
    print(f"{u:7d} {(maximo > u).mean():10.4f} {exacta:9.4f} {np.exp(-R * u):10.4f}")

x = np.linspace(0, 40_000, 200)
plt.semilogy(x, [(maximo > v).mean() for v in x], label="simulada")
plt.semilogy(x, np.exp(-R * x), "--", label="cota de Lundberg")
plt.xlabel("capital inicial u")
plt.ylabel("probabilidad de ruina")
plt.legend()
plt.savefig("ruina.png", dpi=120)
plt.show()
```

2. Córrelo (tarda unos segundos).

```
# Windows
python ruina.py

# macOS y Linux
python3 ruina.py
```

**Qué observar:** `R = 0.000151177`, y en cada capital la simulación queda bajo la cota: $0{,}8317$ frente a 1 en $u=0$, $0{,}1863$ frente a $0{,}2205$ en 10 000, $0{,}0420$ frente a $0{,}0486$ en 20 000 y $0{,}0023$ frente a $0{,}0024$ en 40 000. En la cola hay pocas ruinas (46 de 20 000 en 40 000) y el ruido puede tapar el margen: la desigualdad habla de la probabilidad, no de una muestra.

> **Laboratorio interactivo: Compara la probabilidad de ruina simulada con la cota de Lundberg**
>
> Elige $\theta$, el monto, el número de trayectorias y el capital donde leer. Las tres curvas, en escala logarítmica, son la simulada, la exacta y la cota. Con 500 trayectorias, ¿la simulada supera alguna vez la cota? ¿Qué pasa con la razón exacta/cota al mover $u$? ¿Con cuánto recargo la ruina en 20 000 baja del 1 %?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#13-lab-4

## Siniestros exponenciales: la probabilidad de ruina exacta

Con montos exponenciales todo se calcula, porque el déficit tiene una distribución muy simple.

**Teorema 13.10** (ruina con montos exponenciales). Si $X$ es exponencial de media $\mu$ y $\theta>0$,

$$
\psi(u)=\frac{1}{1+\theta}\exp\!\left(-\frac{\theta\,u}{(1+\theta)\mu}\right).\tag{13.7}
$$

**Demostración · [Teorema 13.10](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#tr13-expo).** Mira el siniestro que arruina. Justo antes, la reserva vale $v\ge0$, y el monto cumple $X>v$; el déficit es $D=X-v$. La exponencial **no tiene memoria**: $P(X-v>y\mid X>v)=e^{-y/\mu}$, sea cual sea $v$. Luego, dada la ruina, $D$ es exponencial de media $\mu$, y $E[e^{RD}]=1/(1-\mu R)$. Con $R=\theta/((1+\theta)\mu)$ es $1-\mu R=1/(1+\theta)$, así que el denominador de [(13.6)](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#eq:tr13-identidad) vale $1+\theta$. $\blacksquare$

∎

Con $\theta=0{,}2$ es $\psi(u)=0{,}8333\,e^{-u/9\,000}$: 0,2743 en 10 000, 0,0903 en 20 000 y 0,0098 en 40 000, unas 2,2 veces más que con la gamma en 20 000. Ese factor es el precio de una dispersión mayor con la misma media.

**Ejemplo 13.11** (la gamma de la mutual, en forma cerrada). Con montos gamma de forma 2 también hay fórmula, con dos exponenciales:

$$
\psi(u)=0{,}851792\,e^{-0{,}000151177\,u}-0{,}018459\,e^{-0{,}00195993\,u}.\tag{13.8}
$$

El primer exponente es $R$. El segundo es la otra raíz de $2{,}4x^2-3{,}8x+0{,}4=0$ dividida entre 750: está fuera del dominio de $M_X$, pero aparece en la solución. La segunda exponencial se apaga pronto, y por eso $\psi(u)/e^{-Ru}$ se estabiliza en $0{,}8518$. En $u=0$ las dos suman $0{,}8333=1/1{,}2$.

Se obtiene con la transformada de Laplace de la fórmula de la sección siguiente (ejercicio 7). Que, en general, $\psi(u)$ se comporte como $C\,e^{-Ru}$ para $u$ grande es la **aproximación de Cramér-Lundberg** (*Cramér-Lundberg approximation*).

*Diagrama: **Exacta y cota, en escala logarítmica.** Las dos severidades dan casi rectas, con pendiente $-R$, por debajo de su cota. A más capital, más distancia en proporción entre la gamma y la exponencial.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#13-diagrama-7))

## La fórmula de Pollaczek-Khinchine y el déficit en la ruina

Para montos generales no hay fórmula cerrada, pero sí una representación que sirve para calcular y para demostrar. Se apoya en la **distribución de cola integrada** (*integrated tail distribution*, también de equilibrio), de densidad $\bar F(y)/\mu$:

$$
F_I(x)=\frac1\mu\int_0^x\bar F(y)\,dy,\qquad\bar F=1-F.\tag{13.9}
$$

Es una distribución porque $\int_0^\infty\bar F=\mu$.

**Teorema 13.12** (el déficit partiendo de cero). Si $\theta>0$, para todo $y\ge0$

$$
P(\tau<\infty,\ D>y\mid U(0)=0)=\frac{\lambda}{c}\int_y^\infty\bar F(x)\,dx=\frac{\bar F_I(y)}{1+\theta}.\tag{13.10}
$$

En particular $\psi(0)=1/(1+\theta)$, y dado que hay ruina, el déficit tiene distribución $F_I$.

La idea: escribir una ecuación para la probabilidad $G(u,y)$ de arruinarse con déficit mayor que $y$, según el primer siniestro, y evaluarla en los extremos $u=0$ y $u=\infty$.

**Demostración · [Teorema 13.12](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#tr13-deficit).** Condicionando en el instante $t$ y el monto del primer siniestro, con $s=u+ct$ la reserva justo antes,

$$
G(u,y)=\frac{\lambda}{c}\,e^{\lambda u/c}\int_u^\infty e^{-\lambda s/c}\left[\int_0^sG(s-x,y)\,dF(x)+\bar F(s+y)\right]ds.
$$

El primer término es el caso en que el siniestro no arruina y se sigue desde $s-x$; el segundo, el que arruina con déficit mayor que $y$. Así $G$ es absolutamente continua en $u$ y, derivando,

$$
\frac{\partial G}{\partial u}=\frac\lambda c\left[G(u,y)-\int_0^uG(u-x,y)\,dF(x)-\bar F(u+y)\right].
$$

Se integra de 0 a $z$. Por Fubini, $\int_0^z\!\int_0^uG(u-x)\,dF(x)\,du=\int_0^zG(v)F(z-v)\,dv$, de modo que las dos primeras integrales dan $\int_0^zG(v)\bar F(z-v)\,dv$. Queda

$$
G(z,y)=G(0,y)+\frac\lambda c\left[\int_0^zG(z-x,y)\,\bar F(x)\,dx-\int_y^{y+z}\bar F(x)\,dx\right].
$$

Se hace $z\to\infty$. $G(z,y)\le\psi(z)\to0$ por [Teorema 13.4](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#tr13-neto); la primera integral también tiende a 0 por convergencia dominada, porque $\bar F$ es integrable y $G(z-x,y)\to0$. Por tanto $0=G(0,y)-\frac\lambda c\int_y^\infty\bar F$. $\blacksquare$

∎

**Observación 13.13** (ψ(0) solo depende del recargo). $\psi(0)=1/(1+\theta)$ vale para **cualquier** severidad de media finita: exponencial, gamma o Pareto. Con $\theta=0{,}2$, sin capital la mutual se arruina 5 de cada 6 veces. La forma de la distribución decide cómo baja $\psi$ al crecer $u$, no dónde empieza.

Ahora se encadenan las veces que la reserva alcanza un mínimo nuevo. En términos de la pérdida neta $S(t)-ct$, cada vez que supera su récord anterior hay una **altura de escalera** (*ladder height*).

**Teorema 13.14** (fórmula de Pollaczek-Khinchine). Si $\theta>0$ y $p=1/(1+\theta)$, entonces $\psi(u)=P(L>u)$ con $L=Z_1+\dots+Z_K$, donde $K$ es geométrica, $P(K=n)=(1-p)p^n$, y las $Z_i$ son independientes, de distribución $F_I$ e independientes de $K$. Es decir,

$$
\psi(u)=(1-p)\sum_{n=1}^\infty p^n\,\overline{F_I^{*n}}(u).\tag{13.11}
$$

**Demostración · [Teorema 13.14](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#tr13-pk).** Sea $L=\sup_{t\ge0}(S(t)-ct)$, finito por [Teorema 13.4](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#tr13-neto); la ruina ocurre justo si $L>u$. Desde el inicio, la pérdida neta supera 0 con probabilidad $\psi(0)=p$, y por [(13.10)](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#eq:tr13-def0) la cantidad en que lo supera la primera vez, $Z_1$, tiene distribución $F_I$. Ese instante es un tiempo de parada (es un instante de siniestro), y las esperas y los montos posteriores son independientes del pasado e iguales en distribución a los originales: el proceso vuelve a empezar desde el nuevo récord. Por tanto cada récord es seguido de otro con probabilidad $p$, independientemente de la historia, y el exceso tiene de nuevo distribución $F_I$. El número de récords es geométrico y $L$ es la suma de las alturas. $\blacksquare$

∎

La fórmula la publicó Felix Pollaczek en 1930 para colas de espera, y Aleksandr Khinchin la reescribió en términos de probabilidades en 1932: es la misma matemática. Para calcular basta discretizar $F_I$ y usar la recursión de Panjer del [cap. 7](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html) con la geométrica, o simular $L$. Con la exponencial, $F_I=F$ y la suma geométrica de exponenciales da de nuevo [(13.7)](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#eq:tr13-expo) (ejercicio 4).

*Diagrama: **Las alturas de escalera.** La pérdida neta $S(t)-ct$, sus récords (línea discontinua) y los saltos $Z_i$ con que los bate. $L$ es la suma de todos.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#13-diagrama-8))

El déficit es cuánto se le queda debiendo la mutual a quien reclamó. Partiendo de 0 su distribución es $F_I$, de media $E[X^2]/(2\mu)$: **1 125** dólares para la gamma, 1 500 para la exponencial. Cuando $u$ crece, la distribución del déficit cambia poco a poco hasta un límite. Para la gamma, el monto es la suma de dos fases exponenciales y el déficit es una mezcla de «quedan dos fases» (gamma de forma 2) y «queda una» (exponencial): pesos $\tfrac12$ y $\tfrac12$ con $u=0$, y 32 % y 68 % con $u$ grande, con media 990.

*Diagrama: **La densidad del déficit.** Con $u=0$ es $\bar F/\mu$. Con capital grande se parece más a la exponencial. El monto de un siniestro queda a la derecha de ambas.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#13-diagrama-9))

> **Laboratorio interactivo: Déficit en la ruina: mira la distribución de cuánto queda bajo cero en el momento de la ruina**
>
> El laboratorio simula 20 000 trayectorias con la semilla dada y guarda el déficit de las que se arruinan; la curva es $\bar F(y)/\mu$. Con el monto fijo de 1 500 y $u=0$, el déficit es uniforme entre 0 y 1 500, con media 750. Antes de moverlo, apuesta: con ese monto fijo y $u=20\,000$, ¿el déficit medio sigue en 750, sube o baja? Compara también $u=0$ con $u=20\,000$ para la gamma y la exponencial.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#13-lab-5

## El modelo a tiempo discreto

Las cuentas no se cierran en cada siniestro: la mutual presenta un balance **anual**. El **modelo a tiempo discreto** (*discrete-time risk model*) mira la reserva al final de cada año:

$$
U_n=u+nc-(S_1+\dots+S_n),\qquad\tilde\psi(u)=P(U_n<0\ \text{para algún }n\ge1),\tag{13.12}
$$

con $S_k$ el total del año $k$, independientes e iguales. Vale un coeficiente de ajuste análogo, el $\tilde R>0$ con $E[e^{\tilde R(S_1-c)}]=1$, y la misma demostración da $\tilde\psi(u)\le e^{-\tilde Ru}$. Para la Poisson compuesta, $\ln E[e^{rS_1}]=\lambda(M_X(r)-1)$, y $\tilde R$ es exactamente el $R$ de antes.

Mirar solo al cierre pierde ruinas: una reserva puede ser negativa en marzo y positiva en diciembre. Con $u=20\,000$, la simulación de 200 000 historias de 100 años da $\tilde\psi=0{,}0123$, frente a $\psi=0{,}0414$: unas siete de cada diez ruinas no se ven en los balances. Sin capital la diferencia es todavía mayor, $0{,}157$ frente a $0{,}833$. En un solo año, $P(S_1>110\,000)=0{,}0062$ (la cifra del [cap. 3](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html)) y $\psi(u,1)$, con la reserva mirada en todo momento, 0,023.

*Diagrama: **Lo que no se ve en el balance.** La reserva cae bajo cero a mitad del segundo año y se recupera antes del cierre. En tiempo continuo es ruina; el modelo anual no la registra.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#13-diagrama-10))

**Observación 13.15** (si el total anual fuera normal). Si $S_1$ es normal de media $m$ y varianza $s^2$, $E[e^{r(S_1-c)}]=1$ da $\tilde R=2(c-m)/s^2$. Con $m=75\,000$ y $s^2=168\,750\,000$ son $0{,}000177778$, la cota $2\theta\mu/E[X^2]$ de arriba: la normal cree que la mutual es más segura de lo que es, porque recorta la cola derecha.

> **En la práctica.** Los reguladores no piden $\psi(u)$ sin plazo. La directiva europea de **Solvencia II** fija el capital de solvencia obligatorio como el valor en riesgo al 99,5 % de los fondos propios a **un año** (cap. 12 y cap. 20). La teoría de la ruina sigue sirviendo dentro de la empresa: para comparar programas de reaseguro por el $R$ que dejan, para entender qué hace el recargo a largo plazo y como base de los modelos de colas y de crédito que usan la misma ecuación. En R, el paquete `actuar` trae `adjCoef()` para el coeficiente de ajuste y `ruin()` para $\psi$ con montos y esperas de tipo fase.

## Ejercicios

**Ejercicio 13.1** ★☆☆. La mutual sube el recargo a $\theta=0{,}30$. Con montos exponenciales, halla $R$ y $\psi(20\,000)$ y compáralos con $\theta=0{,}20$.

**Pista.** $R=\theta/((1+\theta)\mu)$.

**Solución.** $R=0{,}3/(1{,}3\cdot1\,500)=0{,}000153846$ y $\psi(20\,000)=\frac1{1{,}3}e^{-3{,}0769}=0{,}769\cdot0{,}0461=0{,}0355$, frente a 0,0903. Con 10 puntos más de recargo la ruina baja a menos de la mitad.

**Ejercicio 13.2** ★☆☆. ¿Cuánto capital hace falta para que la cota de Lundberg garantice $\psi(u)\le1\,\%$ con montos gamma? ¿Y el capital exacto?

**Pista.** Despeja $u$ de $e^{-Ru}=0{,}01$ y usa que para $u$ grande $\psi\approx0{,}851792\,e^{-Ru}$.

**Solución.** $u=\ln100/R=30\,462$. Exacto: $0{,}851792\,e^{-Ru}=0{,}01$ da $u=\ln85{,}18/R=29\,401$. La cota pide unos 1 060 dólares de más.

**Ejercicio 13.3** ★★☆. Demuestra que, con $\theta>0$, la prima exponencial del total anual con aversión $a$ es menor que $c$ si, y solo si, $a<R$.

**Pista.** La prima es $\lambda(M_X(a)-1)/a$, y $h(a)=\lambda(M_X(a)-1)-ca$ es convexa con $h(0)=0=h(R)$.

**Solución.** $\pi_a<c$ equivale a $h(a)<0$ (multiplica por $a>0$). Por [Proposición 13.6](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#tr13-existe), $h$ es estrictamente convexa y sus únicos ceros son 0 y $R$: es negativa exactamente en $(0,R)$ y positiva después.

**Ejercicio 13.4** ★★☆. Comprueba la fórmula de Pollaczek-Khinchine en el caso exponencial: con $Z_i$ exponenciales de media $\mu$ y $K$ geométrica, calcula $P(L>u)$.

**Pista.** Usa la generatriz: $E[e^{-sL}]=(1-p)/(1-p\,E[e^{-sZ}])$.

**Solución.** $E[e^{-sZ}]=1/(1+\mu s)$ y $E[e^{-sL}]=\dfrac{(1-p)(1+\mu s)}{\mu s+1-p}=(1-p)+p\,\dfrac{1-p}{\mu s+1-p}$. Es un átomo en 0 de masa $1-p$ más, con peso $p$, una exponencial de tasa $(1-p)/\mu$. Luego $P(L>u)=p\,e^{-(1-p)u/\mu}$, con $p=1/(1+\theta)$ y $1-p=\theta/(1+\theta)$: es [(13.7)](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#eq:tr13-expo).

**Ejercicio 13.5** ★★☆. Calcula la media de $F_I$ y demuestra que es $E[X^2]/(2\mu)$. ¿Cuánto vale para montos fijos de 1 500?

**Pista.** $\int_0^\infty x\,\bar F(x)\,dx=E\bigl[\int_0^Xx\,dx\bigr]$.

**Solución.** La media de $F_I$ es $\frac1\mu\int_0^\infty x\bar F(x)\,dx$, y por Fubini $\int_0^\infty x\,P(X>x)\,dx=E[X^2/2]$. Con monto fijo, $E[X^2]=\mu^2$ y la media es $\mu/2=750$: el déficit desde 0 es uniforme en $[0;1\,500]$.

**Ejercicio 13.6** ★★★. Demuestra que si todas las pérdidas y la prima se multiplican por $k>0$, $\psi(ku)$ no cambia y $R$ se divide entre $k$. ¿Qué pasa si se duplica $\lambda$ y $c$?

**Pista.** Para la segunda parte, cambia el reloj.

**Solución.** El proceso escalado es $kU(t)$, que se vuelve negativo cuando lo hace $U(t)$, así que la probabilidad desde $ku$ es $\psi(u)$; y $M_{kX}(r/k)=M_X(r)$, así que la raíz es $R/k$. Con $\lambda'=2\lambda$ y $c'=2c$ el proceso es $U(2t)$: las ruinas sin plazo son las mismas y $R$ no cambia. Solo ocurren antes.

**Ejercicio 13.7** ★★★. Obtén [(13.8)](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html#eq:tr13-gamma). Con $k=1/750$ y $x=s/k$, halla $\int_0^\infty e^{-su}\psi(u)\,du=(1-E[e^{-sL}])/s$.

**Pista.** $F_I$ es la mezcla a partes iguales de una exponencial y una gamma de forma 2, las dos de tasa $k$: $E[e^{-sZ}]=(2+x)/(2(1+x)^2)$.

**Solución.** $\bar F(y)/\mu=e^{-ky}(1+ky)/1\,500$, y de ahí la mezcla. Sustituyendo $p=5/6$ en $(1-E e^{-sL})/s=p(1-f)/(s(1-pf))$ con $f=E e^{-sZ}$ queda $\frac1k\cdot\dfrac{5(2x+3)}{12x^2+19x+2}$. El denominador tiene raíces $x_{1,2}=(-19\pm\sqrt{265})/24=-0{,}113382;\ -1{,}469951$. En fracciones parciales, $\sum_iA_i/(x-x_i)$ con $A_i=5(2x_i+3)/(24x_i+19)$, es decir, $0{,}851792$ y $-0{,}018459$. Como $\frac1k\cdot\frac1{x-x_i}=\frac1{s-kx_i}$ es la transformada de $e^{kx_iu}$, queda la fórmula, y $-kx_1=R$.

**Ejercicio 13.8** ★★★. Demuestra que $\tilde\psi(u)\le\psi(u)$ y da un ejemplo de trayectoria en que la diferencia se ve.

**Pista.** Compara los sucesos, no las probabilidades.

**Solución.** Si $U_n<0$ para algún entero $n$, entonces $U(t)<0$ para $t=n$, así que $\tau\le n<\infty$: el suceso de $\tilde\psi$ está contenido en el de $\psi$. La desigualdad es estricta porque hay trayectorias con probabilidad positiva como la del diagrama 10: un siniestro grande en marzo y primas suficientes antes de diciembre.

## Con la IA

### Prompt para la IA: Rompe el modelo

```
Tengo el modelo de Cramér-Lundberg con llegadas de Poisson, montos independientes y prima constante. Proponme una situación real de una mutual de autos que viole cada supuesto, una por una, y para cada una dime si la desigualdad de Lundberg todavía vale, si hay que cambiar R o si deja de existir. No me des la respuesta antes de que yo intente.
```

## La idea clave

Con colas ligeras, la probabilidad de ruina decae exponencialmente con el capital inicial. La reserva de la mutual es un paseo al azar con deriva: sin recargo la ruina es segura, y con recargo $\psi(0)=1/(1+\theta)$ para cualquier severidad. Lo que decide cómo baja $\psi$ con el capital es el coeficiente de ajuste $R$, la raíz de la ecuación de Lundberg, que es a la vez la aversión al riesgo que hace justa la prima que se cobra. Lundberg dice $\psi(u)\le e^{-Ru}$; la fórmula de Pollaczek-Khinchine escribe $\psi$ como la cola de una suma geométrica de alturas de escalera.

*Con colas ligeras, la probabilidad de ruina decae exponencialmente con el capital inicial.*

## Pruébate

### Pruébate

- **¿Cuándo es segura la ruina?**
  Respuesta: Cuando $c\le\lambda\mu$, es decir, $\theta\le0$ (con varianza finita).
- **¿Qué es el coeficiente de ajuste?**
  Respuesta: La raíz positiva de $\lambda(M_X(r)-1)=cr$.
- **¿Qué dice la desigualdad de Lundberg?**
  Respuesta: $\psi(u)\le e^{-Ru}$.
- **¿De qué depende $\psi(0)$?**
  Respuesta: Solo del recargo: $1/(1+\theta)$.
- **¿Qué distribución tiene el déficit si $u=0$?**
  Respuesta: La cola integrada $F_I$, de densidad $\bar F/\mu$.
- **¿Por qué el modelo anual da menos ruina?**
  Respuesta: No ve los cruces que se recuperan antes del cierre.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la función de Gerber-Shiu y qué reúne en una sola expresión?
   Pista: busca «Gerber-Shiu expected discounted penalty function».
2. ¿Qué pasa con la ruina si la mutual invierte su reserva en activos con riesgo?
   Pista: busca «ruin probability risky investments».
3. ¿Cuál es la ruina si la prima que sobra de cierto nivel se reparte como dividendo?
   Pista: busca «dividend barrier strategy ruin».
4. ¿Cómo cambian las cosas si las llegadas no son de Poisson?
   Pista: busca «Sparre Andersen model».

## Para saber más

### Para saber más

- [Procesos estocásticos: el proceso de Poisson](https://aaramirez.github.io/mate-procesos-estocasticos/03-proceso-de-poisson.html) · las llegadas del modelo
- [Procesos estocásticos: martingalas](https://aaramirez.github.io/mate-procesos-estocasticos/10-martingalas.html) · parada opcional, la herramienta de la desigualdad
- [Ruin theory (Wikipedia)](https://en.wikipedia.org/wiki/Ruin_theory) · el modelo, su historia y sus variantes, en inglés
- [Pollaczek-Khinchine formula (Wikipedia)](https://en.wikipedia.org/wiki/Pollaczek%E2%80%93Khinchine_formula) · la fórmula en colas de espera y en ruina, en inglés
- [Hewitt-Savage zero-one law (Wikipedia)](https://en.wikipedia.org/wiki/Hewitt%E2%80%93Savage_zero%E2%80%93one_law) · los sucesos permutables, en inglés
- [Solvencia II, artículo 101 de la directiva 2009/138/CE](https://www.legislation.gov.uk/eudr/2009/138/article/101) · la definición del capital de solvencia obligatorio, en inglés
- [actuar en CRAN](https://cran.r-project.org/web/packages/actuar/index.html) · coeficiente de ajuste y ruina en R

---

# Teoría de la ruina para distribuciones con colas pesadas

*Con la misma media, la misma prima y el mismo capital de 80 000, la mutual se arruina una vez de cada 8 700 si los siniestros son exponenciales y una de cada 20 si son Pareto. Con colas pesadas no existe el coeficiente de ajuste, la desigualdad de Lundberg desaparece y la ruina ya no decae como una exponencial sino como una potencia del capital. La causa es un solo siniestro enorme. Los datos son ficticios.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html.

El material de Matemática está en proceso de curado: puede tener errores.

El [capítulo 13](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html) terminó con una respuesta limpia: la ruina cae como $e^{-Ru}$. Esa respuesta necesita que los siniestros enormes sean tan raros que la generatriz de momentos exista. Muchas carteras reales no cumplen eso, y entonces cambian el orden de magnitud, la forma del peligro y las herramientas.

**Observación 14.1** (El caso de Mutual Ejemplo). **Mutual Ejemplo** es una mutual pequeña (ficticia) de 500 vehículos, propiedad de sus socios; **Belisario Montilla** es su actuario. Espera $\lambda=50$ siniestros al año de media $\mu=1\,500$ y cobra $90\,000$ (recargo $\theta=0{,}20$). Para este capítulo, Belisario compara tres severidades de la misma media: la gamma de la cartera base, una **exponencial** y una **Pareto II (Lomax)** con $\alpha=2{,}5$ y escala $2\,250$, de varianza finita y sesgo infinito.

> **Imagínalo así.** En una fiesta, el peso total de los invitados depende de todos: uno muy pesado apenas mueve el total. La riqueza total de los invitados es otra cosa: si entra la persona más rica del país, el total es prácticamente su riqueza. Los siniestros de colas ligeras se parecen a los pesos; los de colas pesadas, a las fortunas. Y una aseguradora con fortunas en la cartera no se arruina de a poco.

## Por qué Lundberg falla con Pareto y lognormal

El [modelo](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html) es el mismo: la reserva $U(t)=u+ct-S(t)$, con $S$ Poisson compuesta, y $\psi(u)$ la probabilidad de que alguna vez sea negativa. Lo que cambia es la severidad.

**Definición 14.2** (cola pesada). Una distribución en $[0,\infty)$ es de **cola pesada** (*heavy-tailed*) si $M_X(r)=E[e^{rX}]=\infty$ para todo $r>0$. Si $M_X(r)<\infty$ para algún $r>0$ es de cola ligera.

**Proposición 14.3** (Pareto y lognormal son pesadas). La Pareto II y la lognormal tienen $M_X(r)=\infty$ para todo $r>0$.

**Demostración · [Proposición 14.3](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#tr14-mgf).** **Pareto.** Para cualquier $x$, $M_X(r)\ge E[e^{rX}\mathbf 1\{X>x\}]\ge e^{rx}\,\bar F(x)$, con $\bar F(x)=(1+x/\sigma)^{-\alpha}$. Una exponencial crece más rápido que cualquier potencia, así que la cota tiende a $\infty$.

**Lognormal.** $X=e^{G}$ con $G$ normal de media $m$ y desviación $s$, y $M_X(r)=\int e^{re^{y}}\varphi(y)\,dy$, con $\varphi$ la densidad de $G$. El exponente del integrando es $re^{y}-(y-m)^2/(2s^2)$ (más una constante), que tiende a $\infty$ porque $e^y$ crece más rápido que $y^2$. La integral diverge. $\blacksquare$

∎

Sin generatriz no hay ecuación de Lundberg: $R$ no existe. Se podría pensar que todavía vale alguna cota exponencial más débil. No vale ninguna.

**Teorema 14.4** (no hay cota exponencial). Con severidad Pareto y $\theta>0$, para todo $a>0$ se cumple $\psi(u)\,e^{au}\to\infty$.

**Demostración · [Teorema 14.4](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#tr14-sin-cota).** Por Pollaczek-Khinchine ([cap. 13](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html)), $\psi(u)=P(Z_1+\dots+Z_K>u)$, con $P(K\ge1)=p=1/(1+\theta)$ y $Z_i$ de distribución $F_I$. Basta el primer sumando: $\psi(u)\ge p\,\bar F_I(u)$. Para la Pareto, $\bar F_I(u)=(1+u/\sigma)^{-(\alpha-1)}$ (se calcula más abajo), y $e^{au}(1+u/\sigma)^{-(\alpha-1)}\to\infty$. $\blacksquare$

∎

*Diagrama: **El mismo recargo y la misma media.** En escala logarítmica, gamma y exponencial son rectas; la Pareto se curva hacia arriba y queda órdenes de magnitud por encima. La línea discontinua es la aproximación que se construye en este capítulo.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#14-diagrama-1))

*Diagrama: **Cuatro colas de media 1 500.** La lognormal se dibuja con $\sigma=1$, una elección ilustrativa. Cerca de la media casi no se distinguen; a 30 000 dólares las diferencias son de muchos órdenes de magnitud.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#14-diagrama-2))

> **Laboratorio interactivo: Mismo recargo y misma media, severidad exponencial o Pareto: mira cómo decae la ruina con el capital en escala logarítmica**
>
> Mueve el recargo, la forma $\alpha$ de la Pareto (con la media fija en 1 500) y el capital donde leer. Las curvas exactas de exponencial y gamma se comparan con la de Pareto, calculada con la recursión de Panjer. Con $\theta=0{,}2$ y 40 000 de capital, la Pareto se arruina unas 15 veces lo que la exponencial. Antes de mover el recargo, apuesta: con $\theta=0{,}6$, ¿esa desventaja de la Pareto se achica o se agranda? ¿Se endereza su curva? ¿Y con $\alpha=5$?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#14-lab-1

> **Laboratorio interactivo: Contraejemplo: intenta calcular el coeficiente de ajuste con una Pareto y mira la generatriz de momentos crecer sin límite**
>
> Elige el monto y un valor de $r$ y **apuesta** con los botones si $E[e^{r\min(X,T)}]$, al alejar el corte $T$, se estabiliza o crece sin límite. Solo entonces aparecen la gráfica, con su orden de magnitud según $T$, y la lectura, con la raíz aparente. Prueba con la gamma. Con $r=10^{-6}$, ¿se nota la explosión antes de diez millones? ¿Qué te dice eso sobre ajustar una generatriz con pocos datos?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#14-lab-2

¿Y si se corta la cola? Un monto $\min(X,T)$ está acotado, así que su generatriz es finita y hay una raíz $R_T$. El problema es que depende de $T$ y no se estabiliza: con $T=10\,000$ es $0{,}000085$; con $50\,000$, $0{,}000044$; con un millón, $0{,}0000086$. No hay un número al que converja, salvo cero.

*Diagrama: **La raíz aparente de una Pareto cortada.** Baja hacia cero al alejar el corte; la de la gamma no depende de él una vez que el corte es grande.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#14-diagrama-3))

Que un corte arregle el problema no es solo teoría: es lo que hace un **reaseguro de exceso de pérdida por siniestro** (*per-risk excess of loss*, [cap. 11](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html)). Si la mutual retiene a lo sumo $5\,000$ de cada siniestro y, como hipótesis para comparar, el recargo sobre lo retenido sigue siendo 0,20, entonces $R=0{,}000124$ y $\psi(40\,000)\le0{,}0069$, frente al $0{,}145$ sin reaseguro.

## Distribuciones subexponenciales: el máximo domina la suma

¿Qué tienen en común las colas que rompen a Lundberg? Una propiedad de las sumas. Sean $X_1,X_2$ independientes de distribución $F$. El máximo supera $x$ con probabilidad $1-F(x)^2\sim2\bar F(x)$. La suma supera $x$ al menos con esa probabilidad. La pregunta es cuánto más.

**Definición 14.5** (distribución subexponencial). Una distribución $F$ en $[0,\infty)$ con $\bar F(x)>0$ para todo $x$ es **subexponencial** (*subexponential*) si

$$
\lim_{x\to\infty}\frac{P(X_1+X_2>x)}{P(X_1>x)}=2 .\tag{14.1}
$$

La clase la introdujo V. P. Chistyakov en 1964, estudiando procesos de ramificación. El 2 dice que la suma es grande, casi solo, cuando lo es uno de los dos.

**Teorema 14.6** (la Pareto es subexponencial). Sea $\bar F(x)=(1+x/\sigma)^{-\alpha}$ con $\alpha>0$. Entonces $F$ cumple [(14.1)](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#eq:tr14-subexp).

La idea: si la suma supera $x$, o uno de los dos es casi tan grande como $x$, o los dos son una fracción apreciable de $x$; lo segundo es mucho más raro.

**Demostración · [Teorema 14.6](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#tr14-pareto-sub).** **Por abajo.** $\{X_1+X_2>x\}\supset\{\max>x\}$, así que $P(X_1+X_2>x)\ge2\bar F(x)-\bar F(x)^2$, y el cociente tiene límite inferior al menos 2.

**Por arriba.** Fija $0<\delta<1/2$. Si $X_1+X_2>x$, ocurre alguno de: $X_1>(1-\delta)x$; $X_2>(1-\delta)x$; o $X_1>\delta x$ y $X_2>\delta x$. (Si ninguno de los dos pasa de $(1-\delta)x$, cada uno tiene que superar $\delta x$ para que la suma pase de $x$.) Por tanto

$$
P(X_1+X_2>x)\le2\bar F((1-\delta)x)+\bar F(\delta x)^2 .
$$

Para la Pareto, $\bar F(tx)/\bar F(x)\to t^{-\alpha}$. Entonces $\bar F((1-\delta)x)/\bar F(x)\to(1-\delta)^{-\alpha}$, y $\bar F(\delta x)^2/\bar F(x)=\bigl[\bar F(\delta x)/\bar F(x)\bigr]\,\bar F(\delta x)\to\delta^{-\alpha}\cdot0=0$. El límite superior del cociente es a lo sumo $2(1-\delta)^{-\alpha}$. Como $\delta$ es arbitrario, es a lo sumo 2. $\blacksquare$

∎

*Diagrama: **La demostración en un dibujo.** La zona donde la suma pasa de $x$ queda cubierta por tres franjas. La tercera, «los dos grandes», tiene probabilidad del orden de $\bar F(x)^2$.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#14-diagrama-4))

Con la mutual, el cociente vale $2{,}77$ en $x=5\,000$, $2{,}42$ en $20\,000$, $2{,}08$ en $100\,000$ y $2{,}008$ en un millón.

**Ejemplo 14.7** (la exponencial no lo es). Con media $\mu$, $X_1+X_2$ es gamma de forma 2 y $P(X_1+X_2>x)=(1+x/\mu)e^{-x/\mu}$. El cociente es $1+x/\mu\to\infty$: una suma grande es casi siempre la obra de dos sumandos medianos. En $x=20\,000$ vale $14{,}3$.

La Pareto no es la única: la lognormal, la Weibull con forma menor que 1 y la Burr también son subexponenciales; aquí no se demuestra, y la lista está en el artículo de colas pesadas de «Para saber más».

**Teorema 14.8** (n sumandos). Para la Pareto y todo $n\ge1$, $\;P(X_1+\dots+X_n>x)\sim n\,\bar F(x)\sim P(\max_iX_i>x)$.

**Demostración · [Teorema 14.8](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#tr14-n).** Por inducción, con $n=1$ trivial. Sea $T=X_1+\dots+X_{n-1}$, independiente de $X_n$, con $P(T>x)\sim(n-1)\bar F(x)$. La misma cobertura de antes da

$$
P(T+X_n>x)\le P(T>(1-\delta)x)+\bar F((1-\delta)x)+P(T>\delta x)\,\bar F(\delta x),
$$

y dividiendo entre $\bar F(x)$ el límite superior es a lo sumo $(n-1)(1-\delta)^{-\alpha}+(1-\delta)^{-\alpha}$, que tiende a $n$ con $\delta\to0$. Por abajo, $P(T+X_n>x)\ge P(T>x)+\bar F(x)-P(T>x)\bar F(x)\sim n\bar F(x)$. Y $P(\max>x)=1-F(x)^n\sim n\bar F(x)$. $\blacksquare$

∎

**Corolario 14.9** (el máximo explica la suma grande). Bajo el teorema, $P(\max_iX_i>x\mid X_1+\dots+X_n>x)\to1$.

**Demostración · [Corolario 14.9](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#tr14-max).** El suceso $\{\max>x\}$ está contenido en $\{\text{suma}>x\}$, así que la condicional es $P(\max>x)/P(\text{suma}>x)$, cociente de dos cantidades equivalentes a $n\bar F(x)$. $\blacksquare$

∎

Ojo con lo que dice: habla de las sumas **extremas**, con $n$ fijo y $x\to\infty$. En una suma típica el mayor no domina. Con $n=50$ montos, en simulación:

| parte de la suma que pone el mayor | exponencial | Pareto $\alpha=2{,}5$ |
|---|---|---|
| en todas las sumas | 9,0 % | 16,8 % |
| en el 1 % de sumas más altas | 9,0 % | 49,4 % |
| en el 0,1 % más altas | 9,0 % | 73,2 % |

Para la exponencial es exactamente $H_n/n$, con $H_n=1+\tfrac12+\dots+\tfrac1n$, y no depende de cuánto valga la suma: las proporciones de cada sumando son independientes del total.

*Diagrama: **Quién pone la suma.** Con montos exponenciales, los peores años son iguales que los demás en composición. Con Pareto, los peores años son los de un siniestro gigante.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#14-diagrama-5))

> **Laboratorio interactivo: Suma de siniestros Pareto: mira la fracción de la suma que aporta el mayor**
>
> Elige la distribución, el número $n$ de sumandos, su parámetro y qué parte de las sumas más altas mirar. El histograma compara todas las sumas con las más altas. Antes de moverlo, apuesta: con $n=200$ y Pareto, ¿el mayor pone más o menos de la cuarta parte en el 1 % peor? ¿Qué pasa con $\alpha=1{,}2$?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#14-lab-3

## La distribución de la cola integrada

La fórmula de Pollaczek-Khinchine escribe la ruina con la distribución $F_I$, de densidad $\bar F/\mu$: es $F_I$, y no $F$, la que manda. Para calcularla:

**Proposición 14.10** (la cola integrada de la Pareto y la exponencial). Si $X$ es Pareto II con $\alpha>1$ y escala $\sigma$, $F_I$ es Pareto II con forma $\alpha-1$ y la misma escala. Si $X$ es exponencial, $F_I=F$.

**Demostración · [Proposición 14.10](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#tr14-fi).** Para la Pareto, $\mu=\sigma/(\alpha-1)$ y

$$
\bar F_I(x)=\frac1\mu\int_x^\infty\Bigl(1+\frac t\sigma\Bigr)^{-\alpha}dt=\frac1\mu\cdot\frac{\sigma}{\alpha-1}\Bigl(1+\frac x\sigma\Bigr)^{-(\alpha-1)}=\Bigl(1+\frac x\sigma\Bigr)^{-(\alpha-1)} .
$$

Para la exponencial, $\bar F_I(x)=\frac1\mu\int_x^\infty e^{-t/\mu}dt=e^{-x/\mu}$. $\blacksquare$

∎

**Observación 14.11** (una cola más pesada todavía). Integrar **engorda** la cola: se pierde una potencia. Con $\alpha=2{,}5$, $F_I$ es Pareto con forma $1{,}5$ y escala $2\,250$: su media es $4\,500=E[X^2]/(2\mu)$, tres veces la de $X$, y su varianza es **infinita**. Por eso el déficit de una ruina (que desde $u=0$ tiene distribución $F_I$) puede ser mucho mayor que un siniestro típico. Si $\alpha\le2$, $E[X^2]=\infty$ y el déficit medio desde cero es infinito.

Como $F_I$ es otra Pareto, es subexponencial: el teorema anterior se le aplica con $\alpha-1=1{,}5$. La subexponencialidad que importa en la ruina es la de $F_I$.

*Diagrama: **La cola y la cola integrada.** En dos escalas logarítmicas la Pareto es una recta a la larga; integrar le resta 1 a la pendiente. En la exponencial integrar no cambia nada.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#14-diagrama-6))

## Asintótica de la probabilidad de ruina en el caso subexponencial

Falta un ingrediente técnico: controlar de una vez todas las sumas $F_I^{*n}$.

**Lema 14.12** (de Kesten). Si $G$ es subexponencial, para todo $\varepsilon>0$ hay una constante $K$ tal que, para todo $n\ge1$ y todo $x\ge0$, $\;\overline{G^{*n}}(x)\le K(1+\varepsilon)^n\,\bar G(x)$.

Se enuncia sin demostración. Dice que el factor entre la cola de la suma y la de un sumando crece a lo sumo geométricamente, con una razón tan cercana a 1 como se quiera.

**Teorema 14.13** (asintótica subexponencial). Sea $\theta>0$ y $F_I$ subexponencial. Entonces

$$
\psi(u)\sim\frac{1}{\theta}\,\bar F_I(u)\qquad(u\to\infty).\tag{14.2}
$$

El resultado es de Paul Embrechts y Noël Veraverbeke (1982). La idea: cada término de la fórmula de Pollaczek-Khinchine aporta $n$ veces la cola de un sumando, y $n$ tiene una media conocida.

**Demostración · [Teorema 14.13](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#tr14-asint).** Con $p=1/(1+\theta)$,

$$
\frac{\psi(u)}{\bar F_I(u)}=\sum_{n=1}^\infty(1-p)\,p^n\,\frac{\overline{F_I^{*n}}(u)}{\bar F_I(u)} .
$$

Cada cociente tiende a $n$ (es [Teorema 14.8](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#tr14-n) para la Pareto; en general, la definición de subexponencial). Elige $\varepsilon$ con $p(1+\varepsilon)<1$, posible porque $p<1$. Por el lema de Kesten cada término está acotado por $(1-p)K\,[p(1+\varepsilon)]^n$, que suma una serie finita. Por convergencia dominada se puede pasar el límite dentro de la serie:

$$
\lim_{u\to\infty}\frac{\psi(u)}{\bar F_I(u)}=\sum_{n=1}^\infty(1-p)\,p^n\,n=\frac{p}{1-p}=\frac1\theta .\qquad\blacksquare
$$

∎

*Diagrama: **La demostración.** Pollaczek-Khinchine, un límite por término, una cota uniforme y una serie geométrica.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#14-diagrama-7))

Para la mutual con Pareto, $\psi(u)\approx5\,(1+u/2\,250)^{-1{,}5}$: una **potencia**. A la larga, duplicar el capital divide la ruina por $2^{1{,}5}=2{,}8$, mientras que con la exponencial eleva al cuadrado el factor $e^{-u/9\,000}$. Ahora la advertencia, que es la parte más importante del teorema: es una afirmación sobre el **límite**.

| capital $u$ | $\psi(u)$ numérica | $5\,\bar F_I(u)$ | cociente | exponencial |
|---|---|---|---|---|
| 10 000 | 0,450 | 0,394 | 1,14 | 0,274 |
| 20 000 | 0,293 | 0,161 | 1,82 | 0,090 |
| 40 000 | 0,145 | 0,061 | 2,36 | 0,0098 |
| 80 000 | 0,050 | 0,023 | 2,23 | 0,00011 |
| 160 000 | 0,0134 | 0,0082 | 1,65 | $1{,}6\cdot10^{-8}$ |
| 320 000 | 0,0037 | 0,0029 | 1,27 |  |
| 1 280 000 | 0,00039 | 0,00037 | 1,06 |  |
| 5 120 000 | 0,000047 | 0,000046 | 1,01 |  |

La columna numérica sale de la recursión de Panjer con la geométrica (entre dos discretizaciones que la encierran, una por abajo y otra por arriba). Con los capitales de la mutual, la aproximación **se queda muy corta**: en 40 000, la ruina verdadera es 2,4 veces la asintótica. Que en 10 000 parezca buena es casualidad, porque el cociente viene subiendo desde $0{,}17$ en $u=0$ y pasa por 1 de camino. Hay que llegar a millones para que coincidan. Para decidir capital, se calcula $\psi$ numéricamente; la fórmula sirve para saber la **forma** de la cola.

*Diagrama: **Cuánto tarda en converger.** El cociente sube hasta cerca de 2,4 antes de bajar. La convergencia a 1 es lenta.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#14-diagrama-8))

### Práctica (en la terminal): Ruina con siniestros Pareto frente a la aproximación subexponencial

En la carpeta `riesgo` del [cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html), con el entorno activado, descarga `tr.py`:

```
# Windows
.\.venv\Scripts\Activate.ps1
curl.exe -O https://aaramirez.github.io/mate-teoria-del-riesgo/datos/tr.py

# macOS y Linux
source .venv/bin/activate
curl -O https://aaramirez.github.io/mate-teoria-del-riesgo/datos/tr.py
```

1. Guarda como `pareto_ruina.py`:

```
import numpy as np
import matplotlib.pyplot as plt
from tr import THETA, SIGMA_PARETO, ALFA_PARETO

p = 1 / (1 + THETA)                  # probabilidad de superar otra vez el récord
a_I = ALFA_PARETO - 1                # la cola integrada de la Pareto es otra Pareto

def cola_I(u):
    return (1 + u / SIGMA_PARETO) ** -a_I

# Pollaczek-Khinchine: L = suma geométrica de alturas de escalera, y ψ(u) = P(L > u)
rng = np.random.default_rng(2026)
n = 2_000_000
K = rng.geometric(1 - p, n) - 1                      # cuántos récords
Z = SIGMA_PARETO * (rng.random(K.sum()) ** (-1 / a_I) - 1)
L = np.bincount(np.repeat(np.arange(n), K), Z, minlength=n)

print("       u   simulada  subexponencial  cociente  exponente local")
us = [10_000, 20_000, 40_000, 80_000, 160_000, 320_000]
antes = None
for u in us:
    sim = (L > u).mean()
    asint = cola_I(u) / THETA
    pend = "" if antes is None else f"{np.log(sim / antes) / np.log(2):8.2f}"
    antes = sim
    print(f"{u:8d} {sim:10.5f} {asint:15.5f} {sim / asint:9.2f} {pend}")

x = np.logspace(3, 5.7, 100)
L.sort()
plt.loglog(x, 1 - np.searchsorted(L, x) / n, label="simulada")
plt.loglog(x, cola_I(x) / THETA, "--", label="F_I(u)/θ")
plt.loglog(x, np.exp(-x / 9000) / (1 + THETA), ":", label="exponencial de igual media")
plt.ylim(1e-4, 1.2)
plt.xlabel("capital inicial u")
plt.ylabel("probabilidad de ruina")
plt.legend()
plt.savefig("pareto_ruina.png", dpi=120)
plt.show()
```

2. Córrelo (tarda menos de un minuto).

```
# Windows
python pareto_ruina.py

# macOS y Linux
python3 pareto_ruina.py
```

**Qué observar:** la simulada es $0{,}44989$, $0{,}29257$, $0{,}14510$, $0{,}05051$, $0{,}01350$ y $0{,}00368$. El **exponente local** (cuánto baja $\ln\psi$ al duplicar $u$) es $-0{,}62$, $-1{,}01$, $-1{,}52$, $-1{,}90$ y $-1{,}88$: se mantiene acotado, como en una potencia, y a la larga tiende a $-1{,}5$. En una exponencial crecería en valor absoluto en proporción a $u$. En la gráfica de dos escalas logarítmicas la simulada termina casi recta y la exponencial se desploma.

> **Laboratorio interactivo: Cola integrada: mueve el capital y compara la aproximación subexponencial con la ruina simulada**
>
> El deslizador recorre $u$ de mil a un millón, en escala logarítmica. Se comparan la probabilidad numérica, la simulada con 100 000 réplicas y $\bar F_I(u)/\theta$; abajo, el cociente. ¿Desde qué capital difieren menos del 10 % y ya no vuelven a separarse? ¿Un recargo mayor acelera la convergencia? ¿Y una $\alpha$ más alta?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#14-lab-4

## Ruina por un único siniestro grande

El teorema se puede leer con un argumento de una línea, que no es una demostración pero explica de dónde sale $\bar F_I(u)/\theta$. Mientras no pasa nada raro, la reserva sigue su deriva media: en el instante $t$ vale cerca de $u+\theta\lambda\mu t$ (en la mutual, $u+15\,000\,t$). La ruina ocurre si llega un siniestro mayor que esa altura. Los siniestros mayores que $x$ llegan a razón de $\lambda\bar F(x)$ por año, así que el número esperado de «golpes mortales» es

$$
\int_0^\infty\lambda\,\bar F(u+\theta\lambda\mu t)\,dt=\frac{\lambda}{\theta\lambda\mu}\int_u^\infty\bar F(x)\,dx=\frac{\bar F_I(u)}{\theta} .\tag{14.3}
$$

Es la fórmula del teorema. A esto se le llama **principio del gran salto** (*single big jump principle*, o principio de catástrofe): el suceso raro ocurre por una sola causa extrema, no por la acumulación de muchas moderadas.

*Diagrama: **Dos maneras de arruinarse.** Con montos exponenciales y 40 000 de capital, la reserva se desgasta durante muchos siniestros y cruza el cero con un déficit pequeño. Con Pareto, la reserva sube y un solo siniestro la hunde.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#14-diagrama-9))

*Diagrama: **El gran salto.** La reserva típica es una recta. Los siniestros son puntos a la altura de su monto. La ruina requiere un punto por encima de la recta.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#14-diagrama-10))

La versión exacta del gran salto en el lenguaje de las alturas de escalera se calcula: la probabilidad de que **un solo** escalón supere $u$ es $\bar F_I(u)/(\theta+\bar F_I(u))$ (ejercicio 6). Con la Pareto, de las ruinas con $u=10\,000$, el 63 % tiene un escalón así; con 40 000, el 40 %; con 160 000, el 60 %. Con capitales enormes tiende al 100 %. En el rango práctico, buena parte de las ruinas todavía mezcla un siniestro grande con un desgaste previo.

> **En la práctica.** Que la cartera tenga cola pesada cambia la gestión. Aumentar el capital compra poco: con $\alpha=2{,}5$ y capitales muy grandes, el doble de capital apenas divide la ruina por 2,8. Lo que funciona es **cortar la cola**: reaseguro de exceso de pérdida por siniestro, límites de cobertura o exclusiones ([cap. 11](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html)). Antes hay que saber cuán pesada es la cola, y eso se estima con la teoría de valores extremos ([cap. 15](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html) y [cap. 16](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html)), porque el cuerpo de los datos casi no dice nada sobre ella ([cap. 5](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html)).

## Ejercicios

**Ejercicio 14.1** ★☆☆. Con $\alpha=2{,}5$, $\sigma=2\,250$ y $\theta=0{,}2$, calcula la aproximación $\bar F_I(u)/\theta$ en $u=100\,000$. ¿En qué $u$ vale 0,01?

**Pista.** Despeja $(1+u/2\,250)^{-1{,}5}=0{,}01\,\theta$.

**Solución.** $1+100\,000/2\,250=45{,}44$ y $5\cdot45{,}44^{-1{,}5}=5/306{,}4=0{,}0163$. Para 0,01: $(1+u/\sigma)^{-1{,}5}=0{,}002$, o sea $1+u/\sigma=0{,}002^{-2/3}=63{,}0$ y $u=139\,500$. La numérica en 100 000 es mayor que la aproximación, así que el capital real para 1 % es más.

**Ejercicio 14.2** ★☆☆. Comprueba con la definición que una distribución con $\bar F(x)=e^{-x/\mu}$ no es subexponencial y calcula el cociente en $x=30\,000$ con $\mu=1\,500$.

**Pista.** Mira [Ejemplo 14.7](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#tr14-exp-no).

**Solución.** El cociente es $1+x/\mu=1+20=21$, y tiende a infinito, no a 2.

**Ejercicio 14.3** ★★☆. Demuestra que si $\bar F(x)\sim C x^{-\alpha}$ entonces $F$ es subexponencial.

**Pista.** La demostración de [Teorema 14.6](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html#tr14-pareto-sub) solo usó una propiedad de la cola.

**Solución.** Si $\bar F(x)\sim Cx^{-\alpha}$, entonces $\bar F(tx)/\bar F(x)\to t^{-\alpha}$ para todo $t>0$ y $\bar F(x)\to0$. Con eso la cota superior $2(1-\delta)^{-\alpha}$ y la inferior 2 salen igual que antes.

**Ejercicio 14.4** ★★☆. Demuestra que, para montos exponenciales, la esperanza de $\max_iX_i/\sum_iX_i$ es $H_n/n$. Usa que las proporciones $X_i/S$ son independientes de $S$.

**Pista.** Independencia: $E[\max]=E[\max/S]\cdot E[S]$. Y $E[\max]=\mu H_n$.

**Solución.** Como $\max/S$ depende solo de las proporciones, es independiente de $S$, y $E[\max]=E[(\max/S)\,S]=E[\max/S]\,n\mu$. El máximo de $n$ exponenciales es la suma de esperas independientes de medias $\mu/n,\mu/(n-1),\dots,\mu$ (por falta de memoria), así que $E[\max]=\mu H_n$. Por tanto $E[\max/S]=H_n/n$.

**Ejercicio 14.5** ★★☆. La mutual quiere reaseguro que retenga $\min(X,M)$ con $M=10\,000$. Halla la media retenida $E[\min(X,M)]$ con la Pareto.

**Pista.** $E[\min(X,M)]=\int_0^M\bar F=\mu\,F_I(M)$.

**Solución.** $\mu F_I(M)=1\,500\,\bigl(1-(1+10\,000/2\,250)^{-1{,}5}\bigr)=1\,500\,(1-0{,}0787)=1\,381{,}9$. La reaseguradora paga en promedio $118$ por siniestro.

**Ejercicio 14.6** ★★★. Demuestra que la probabilidad de que algún escalón $Z_i$ supere $u$ es $\bar F_I(u)/(\theta+\bar F_I(u))$, y deduce que su cociente con $\bar F_I(u)/\theta$ tiende a 1.

**Pista.** Dado $K=n$, la probabilidad de que ninguno supere $u$ es $F_I(u)^n$. Usa la generatriz de la geométrica.

**Solución.** $P(\max Z_i\le u)=\sum_n(1-p)p^nF_I(u)^n=\dfrac{1-p}{1-pF_I(u)}$. El complemento es $\dfrac{p\,\bar F_I}{1-p+p\,\bar F_I}$, y dividiendo entre $p$, con $(1-p)/p=\theta$, queda $\bar F_I/(\theta+\bar F_I)$. Dividido por $\bar F_I/\theta$ es $\theta/(\theta+\bar F_I)\to1$. Con el teorema, también se sigue que la fracción de ruinas con un escalón mayor que $u$ tiende a 1.

**Ejercicio 14.7** ★★★. Demuestra que si $F_I$ es subexponencial y $\theta>0$, $\psi(u)$ no puede ser $o(\bar F_I(u))$, sin usar el teorema.

**Pista.** Basta una cota inferior de la suma geométrica.

**Solución.** $\psi(u)\ge P(K\ge1,\,Z_1>u)=p\,\bar F_I(u)$. Luego $\psi/\bar F_I\ge p>0$ siempre, subexponencial o no. El teorema mejora la constante de $p$ a $p/(1-p)$.

**Ejercicio 14.8** ★★★. Si $\alpha$ pasa de 2,5 a 1,8 (misma media de 1 500), ¿cómo cambian la escala, el exponente de la ruina y la existencia de la varianza de $X$?

**Pista.** $\sigma=\mu(\alpha-1)$ y el exponente es $\alpha-1$.

**Solución.** $\sigma=1\,200$; la asintótica es $5\,(1+u/1\,200)^{-0{,}8}$, que decae mucho más despacio; y $\operatorname{Var}X=\infty$ porque $\alpha\le2$. La cola integrada ya ni siquiera tiene media, y el déficit esperado desde $u=0$ es infinito.

## Con la IA

### Prompt para la IA: Cuestiona una estimación de cola

```
Tengo una mutual de autos con 500 siniestros observados y quiero decidir si la severidad tiene cola pesada o ligera, porque de eso depende si uso el coeficiente de ajuste. Hazme preguntas sobre cómo se recogieron los datos (deducibles, límites, inflación), proponme dos gráficos que distinguirían los dos casos y explícame qué no se puede concluir con tan pocos datos. No elijas tú la distribución.
```

## La idea clave

Con colas pesadas, la ruina no llega por acumulación de siniestros sino por uno solo enorme. Si la generatriz de momentos no existe, no hay coeficiente de ajuste ni cota exponencial. En una cola subexponencial la suma grande la explica su mayor sumando, y la ruina se comporta como $\bar F_I(u)/\theta$: decae como una potencia del capital, con un exponente menor en uno que el de la cola del monto. La aproximación indica la forma, pero converge despacio; para el capital concreto hay que calcular.

*Con colas pesadas, la ruina no llega por acumulación de siniestros sino por uno solo enorme.*

## Pruébate

### Pruébate

- **¿Cuándo es pesada una cola?**
  Respuesta: Cuando $E[e^{rX}]=\infty$ para todo $r>0$.
- **¿Qué significa que una distribución sea subexponencial?**
  Respuesta: Que $P(X_1+X_2>x)/P(X>x)\to2$: la suma grande es cosa de un sumando.
- **¿Qué distribución es la cola integrada de una Pareto de forma $\alpha$?**
  Respuesta: Una Pareto de forma $\alpha-1$ con la misma escala.
- **¿Qué dice la asintótica?**
  Respuesta: $\psi(u)\sim\bar F_I(u)/\theta$.
- **¿Sirve la asintótica con 40 000 de capital?**
  Respuesta: No: se queda 2,4 veces corta.
- **¿Qué recorta la cola?**
  Respuesta: Un reaseguro de exceso de pérdida por siniestro o un límite de cobertura.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Cómo se demuestra el lema de Kesten?
   Pista: busca «Kesten's bound subexponential convolution».
2. ¿Qué son los términos de segundo orden de la asintótica subexponencial y cuánto mejoran la aproximación?
   Pista: busca «second order subexponential asymptotics ruin».
3. ¿Cómo se simula con poca varianza una probabilidad de ruina muy pequeña con colas pesadas?
   Pista: busca «Asmussen-Kroese estimator».
4. ¿Qué cambia si el interés de la reserva invertida entra en el modelo?
   Pista: busca «heavy tails ruin interest force».

## Para saber más

### Para saber más

- [Heavy-tailed distribution (Wikipedia)](https://en.wikipedia.org/wiki/Heavy-tailed_distribution) · colas pesadas, subexponenciales y el principio del gran salto, en inglés
- [Pareto distribution (Wikipedia)](https://en.wikipedia.org/wiki/Pareto_distribution) · la Pareto II o Lomax y sus parientes, en inglés
- [Ruin theory (Wikipedia)](https://en.wikipedia.org/wiki/Ruin_theory) · el modelo de ruina y sus extensiones, en inglés
- [Probabilidades avanzadas: modos de convergencia](https://aaramirez.github.io/mate-probabilidades-avanzadas/05-modos-de-convergencia.html) · los límites que usan las demostraciones
- [actuar en CRAN](https://cran.r-project.org/web/packages/actuar/index.html) · distribuciones de severidad y agregadas en R

---

# Fluctuaciones de los máximos y teoría de valores extremos

*La suma de muchos siniestros se parece a una normal. ¿A qué se parece el mayor de todos? Para una cartera de 50 siniestros al año, el más grande supera 30 000 dólares en 6 de cada 100 años si la cola es de Pareto y prácticamente nunca si es gamma, con la misma media. El capítulo demuestra que, centrado y escalado, un máximo con límite tiene un límite max-estable y explica por qué eso lo reduce a una familia de un parámetro, la de valores extremos generalizada (ese último paso se cita), y muestra qué distribuciones caen en cada caso.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html.

El material de Matemática está en proceso de curado: puede tener errores.

Hasta aquí el curso ha sumado: el total del año es $S=X_1+\dots+X_N$ ([cap. 7](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html)). Pero una aseguradora pequeña no suele caer por la suma de muchos siniestros corrientes, sino por **uno** muy grande. Este capítulo estudia el **máximo** (*maximum*), $M_n=\max(X_1,\dots,X_n)$, y la **teoría de valores extremos** (EVT, *extreme value theory*), que dice qué forma toma cuando $n$ es grande: la de la distribución de valores extremos generalizada, **GEV** (*generalized extreme value*), de un solo parámetro de forma.

**Observación 15.1** (El caso de Mutual Ejemplo). **Mutual Ejemplo** es una mutual ficticia y pequeña de seguros de automóvil, propiedad de sus socios, con 500 vehículos y unos 50 siniestros al año. **Belisario Montilla** es su actuario, el único. El daño propio de sus autos se modela como una gamma de forma 2 y escala 750 (media 1 500 dólares); para comparar colas se usan además una exponencial y una Pareto II de la misma media.

La pregunta de Belisario es: **¿de qué tamaño será el siniestro más grande del año?** La respuesta depende de la cola mucho más que de la media.

> **Imagínalo así.** Una represa no se diseña con la altura media del río, sino con la de su peor crecida. Y la peor crecida de un siglo no se deduce mirando más días corrientes: hace falta saber cómo se comporta **el mayor de cada año**. Quien estudia máximos descarta casi todos los datos a propósito.

## Probabilidades límite para máximos normalizados

Sean $X_1,X_2,\dots$ independientes con la misma función de distribución $F$. El máximo es menor o igual que $x$ exactamente cuando **todos** lo son, así que

$$
P(M_n\le x)=F(x)^n .\tag{15.1}
$$

La fórmula es exacta, pero poco útil como aproximación. Sea $x_F=\sup\{x:F(x)<1\}$ el **extremo derecho** (*right endpoint*) de la distribución, que puede ser infinito.

**Proposición 15.2** (sin normalizar, el máximo degenera). $M_n$ converge en probabilidad a $x_F$ (es decir, se va a $+\infty$ si $x_F=\infty$).

**Demostración · [Proposición 15.2](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-degenera).** Si $x<x_F$, entonces $F(x)<1$ y $P(M_n\le x)=F(x)^n\to0$. Si $x\ge x_F$, $F(x)^n=1$ para todo $n$. Por lo tanto toda la masa termina en $x_F$. $\blacksquare$

∎

*Diagrama: **El máximo se escapa.** La distribución del máximo de $n$ exponenciales de media 1 conserva la forma, pero se corre hacia $\ln n$.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#15-diagrama-2))

Lo mismo ocurre con las sumas: $S_n$ no tiene límite, pero $(S_n-n\mu)/(\sigma\sqrt n)$ sí, y es la normal ([Probabilidades avanzadas](https://aaramirez.github.io/mate-probabilidades-avanzadas/08-teorema-central-del-limite.html)). Aquí se hace igual: se resta un **centrado** $b_n$ y se divide por una **escala** $a_n>0$.

**Definición 15.3** (dominio máximo de atracción). $F$ está en el **dominio máximo de atracción** (*maximum domain of attraction*) de una distribución no degenerada $G$, y se escribe $F\in\mathrm{MDA}(G)$, si existen $a_n>0$ y $b_n$ tales que

$$
P\!\left(\frac{M_n-b_n}{a_n}\le x\right)=F(a_nx+b_n)^n\;\longrightarrow\;G(x)
$$

en todo punto de continuidad de $G$. «No degenerada» quiere decir que $G$ no concentra toda la masa en un punto.

La herramienta que hace casi todo el trabajo es esta.

**Lema 15.4** (contar excedencias). Sea $u_n$ una sucesión y $0\le\tau<\infty$. Entonces $F(u_n)^n\to e^{-\tau}$ **si y solo si** $n\,\bar F(u_n)\to\tau$, donde $\bar F=1-F$.

**Demostración · [Lema 15.4](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-tau).** Sea $p_n=\bar F(u_n)$, de modo que $F(u_n)^n=(1-p_n)^n$. Si $np_n\to\tau$, entonces $p_n\to0$ y, como $\ln(1-p)=-p\,(1+o(1))$ cuando $p\to0$, $n\ln(1-p_n)=-np_n(1+o(1))\to-\tau$. Al revés: si $(1-p_n)^n\to e^{-\tau}>0$ y $p_n$ no tendiera a 0, habría una subsucesión con $p_n\ge\varepsilon>0$ y allí $(1-p_n)^n\le(1-\varepsilon)^n\to0$, imposible. Luego $p_n\to0$, $n\ln(1-p_n)=-np_n(1+o(1))\to-\tau$ y por tanto $np_n\to\tau$. $\blacksquare$

∎

$n\bar F(u_n)$ es el número **esperado** de observaciones que superan $u_n$. El lema dice que el máximo queda bajo $u_n$ con la probabilidad con que una Poisson de media $\tau$ vale cero. De aquí salen tres límites, uno por cada tipo de cola; intenta encontrarlos a mano antes de ver la demostración.

> **Laboratorio interactivo: Normalizar el máximo: mueve las constantes de centrado y escala y mira cuándo la distribución del máximo deja de degenerarse**
>
> Elige la distribución y cómo crecen $b_m$ y $a_m$ con el tamaño del bloque $m$. Las cuatro curvas son exactas para $m$ de 10 a 100 000. Antes de leer el teorema que sigue, empieza sin normalizar y busca la pareja que las hace juntarse: la figura de arriba da una pista para la exponencial; la uniforme y la Pareto piden otra idea. Luego mueve el factor de escala y el desplazamiento: ¿cambia el tipo del límite?
>
> La curva es F(aₘx + bₘ) elevada a m, exacta. Hay límite si las curvas se acercan, al crecer m, a una sola que sube de 0 a 1 poco a poco; el veredicto lo comprueba además con bloques de 10⁸ y 10¹².
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#15-lab-1

**Teorema 15.5** (los límites de la exponencial, la Pareto y la uniforme). 1. Exponencial de escala $\eta$: $(M_n-\eta\ln n)/\eta\to$ **Gumbel**, $\Lambda(x)=\exp(-e^{-x})$, para todo $x$.
2. Pareto II (Lomax) de parámetros $\alpha,\eta$: $(M_n+\eta)/(\eta\,n^{1/\alpha})\to$ **Fréchet**, $\Phi_\alpha(x)=\exp(-x^{-\alpha})$ para $x>0$ y 0 para $x\le0$.
3. Uniforme en $(0,1)$: $n\,(M_n-1)\to$ **Weibull inversa**, $\Psi_1(x)=e^{x}$ para $x<0$ y 1 para $x\ge0$.

**Demostración · [Teorema 15.5](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-tres).** En cada caso basta calcular $n\bar F(a_nx+b_n)$ y aplicar [Lema 15.4](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-tau).

**Exponencial.** $a_n=\eta$, $b_n=\eta\ln n$. Para $n$ grande, $a_nx+b_n>0$ y $n\bar F=n\,e^{-(x+\ln n)}=e^{-x}$. El límite es $\exp(-e^{-x})$.

**Pareto.** $a_n=\eta\,n^{1/\alpha}$, $b_n=-\eta$, y $\bar F(y)=(\eta/(\eta+y))^\alpha$. Si $x>0$, $a_nx+b_n=\eta(n^{1/\alpha}x-1)>0$ para $n$ grande y

$$
n\,\bar F(a_nx+b_n)=n\left(\frac{\eta}{\eta\,n^{1/\alpha}x}\right)^{\alpha}=x^{-\alpha}.
$$

Si $x\le0$, $a_nx+b_n<0$, así que $F=0$ y el límite es 0, que coincide con $\Phi_\alpha(x)$.

**Uniforme.** $a_n=1/n$, $b_n=1$. Si $x<0$, $1+x/n\in(0,1)$ para $n$ grande y $n\bar F=n(-x/n)=-x$, luego el límite es $e^{x}$. Si $x\ge0$, $F(1+x/n)=1$. $\blacksquare$

∎

*Diagrama: **Centrar basta para la exponencial.** Las distribuciones de $M_n-\ln n$ caen casi encima de la de Gumbel.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#15-diagrama-3))

## El teorema de Fisher-Tippett-Gnedenko

Los tres límites anteriores no son casualidad: **no hay otros**. La idea del resultado está en Fisher y Tippett (1928), y Gnedenko dio en 1943 las condiciones rigurosas. Un resultado sobre la convergencia en distribución sostiene la demostración; se usa aquí sin probarlo (la convergencia débil se estudia en [Probabilidades avanzadas](https://aaramirez.github.io/mate-probabilidades-avanzadas/05-modos-de-convergencia.html)).

**Lema 15.6** (convergencia de tipos (se cita)). Si $Y_n$ converge en distribución a $G$ no degenerada tras normalizarse como $(Y_n-b_n)/a_n$, y también a $H$ no degenerada como $(Y_n-\beta_n)/\alpha_n$, entonces $H(x)=G(Ax+B)$ para ciertas constantes $A>0$ y $B$.

En palabras: cambiar de regla de medir no cambia la forma del límite, solo su posición y su escala.

**Definición 15.7** (distribución max-estable). $G$ es **max-estable** (*max-stable*) si para cada entero $k\ge1$ hay $A_k>0$ y $B_k$ con $G(x)^k=G(A_kx+B_k)$: el máximo de $k$ copias independientes tiene la misma forma que una sola.

**Teorema 15.8** (Fisher-Tippett-Gnedenko; la clasificación se cita). Si $F\in\mathrm{MDA}(G)$, entonces $G$ es max-estable y, salvo un cambio de posición y escala, es una de estas tres: la de Gumbel $\Lambda$, la de Fréchet $\Phi_\alpha$ o la de Weibull inversa $\Psi_\alpha(x)=\exp(-(-x)^\alpha)$ para $x<0$ (y 1 para $x\ge0$), con $\alpha>0$.

**Demostración · [Teorema 15.8](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-ftg).** **Primer paso (completo): $G$ es max-estable.** Fija $k$ y parte $nk$ datos en $k$ bloques de $n$. El máximo total es el máximo de $k$ máximos independientes, así que

$$
P\!\left(\frac{M_{nk}-b_n}{a_n}\le x\right)=\big[F(a_nx+b_n)^n\big]^k\to G(x)^k .
$$

Por otra parte, $M_{nk}$ es el máximo de una muestra de tamaño $nk$, y $(M_{nk}-b_{nk})/a_{nk}\to G$. La sucesión $M_{nk}$ tiene, pues, dos normalizaciones con límites no degenerados, $G^k$ y $G$. Por [Lema 15.6](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-tipos), $G(x)^k=G(A_kx+B_k)$.

**Segundo paso (se cita).** Las soluciones no degeneradas de esa ecuación funcional son exactamente las tres familias. La resolución se apoya en que $k\mapsto(A_k,B_k)$ respeta el producto de enteros ($G^{kj}=(G^k)^j$), y eso obliga a $A_k=k^{-\xi}$ para un número real $\xi$: el caso $\xi=0$ da Gumbel, $\xi>0$ Fréchet y $\xi<0$ Weibull inversa. La prueba completa está en el libro de Embrechts, Klüppelberg y Mikosch. $\blacksquare$

∎

*Diagrama: **El argumento de los bloques.** La misma variable, leída de dos formas, da $G^k$ y $G$ con otras constantes.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#15-diagrama-5))

*Diagrama: **Suma y máximo.** La analogía con el teorema central del límite: aquí el límite no es único, pero solo tiene un parámetro de forma.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#15-diagrama-4))

Nótese lo que el teorema **no** dice: no asegura que exista el límite. Dice que, si existe, está en la familia.

*Diagrama: **De los datos al límite.** Partir en bloques, quedarse con el máximo, normalizar y comparar.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#15-diagrama-1))

> **Laboratorio interactivo: Toma máximos de bloques de una distribución que elijas y mira su histograma normalizado acercarse a una GEV**
>
> Cinco distribuciones, el tamaño del bloque de 1 a 100 000 y hasta 5 000 bloques. El histograma es la simulación (semilla 2026), la línea discontinua es la densidad exacta para ese $m$ y la continua es el límite. Compara la exponencial con la normal: ¿cuál llega antes?
>
> El máximo de m datos se sortea de una vez con su cuantil: es exacto y no hay que generar los m datos. Se normaliza con las constantes del capítulo.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#15-lab-2

## Las tres familias, Gumbel, Fréchet y Weibull, y la distribución GEV

Las tres se escriben con una sola fórmula, propuesta por Jenkinson en 1955 para estudiar máximos meteorológicos.

**Definición 15.9** (distribución de valores extremos generalizada). La **GEV** (*generalized extreme value distribution*) de forma $\xi$, posición $\mu$ y escala $\sigma>0$ es

$$
G_{\xi,\mu,\sigma}(x)=\exp\!\left\{-\left[1+\xi\,\frac{x-\mu}{\sigma}\right]^{-1/\xi}\right\},\qquad 1+\xi\,\frac{x-\mu}{\sigma}>0,\tag{15.2}
$$

y para $\xi=0$ se toma el límite $G_{0,\mu,\sigma}(x)=\exp\{-e^{-(x-\mu)/\sigma}\}$.

El signo de $\xi$ decide la cola:

| forma | familia | soporte | cola derecha |
|---|---|---|---|
| $\xi>0$ | Fréchet | $x>\mu-\sigma/\xi$ | pesada, como $x^{-1/\xi}$ |
| $\xi=0$ | Gumbel | toda la recta | exponencial |
| $\xi<0$ | Weibull inversa | $x<\mu-\sigma/\xi$ | termina en un extremo |

**Observación 15.10** (Ojo con el signo en SciPy)

`scipy.stats.genextreme` usa el parámetro $c=-\xi$. Una cola pesada ($\xi>0$) aparece como $c<0$. La distribución de Weibull del [cap. 5](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html), de mínimos y en $x>0$, es la imagen especular de la Weibull inversa: no es la misma variable.

**Proposición 15.11** (las familias clásicas dentro de la GEV). Si $Y$ tiene distribución $\Phi_\alpha$, entonces $Y\sim G_{1/\alpha,\,1,\,1/\alpha}$. Si $Y$ tiene distribución $\Psi_\alpha$, entonces $Y\sim G_{-1/\alpha,\,-1,\,1/\alpha}$.

**Demostración · [Proposición 15.11](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-conversion).** En el primer caso $\xi=1/\alpha=\sigma$ y $\mu=1$, así que $1+\xi(x-\mu)/\sigma=x$ y [(15.2)](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#eq:tr15-gev) da $\exp(-x^{-\alpha})$ para $x>0$. En el segundo, $\xi=-1/\alpha$, $\sigma=1/\alpha$, $\mu=-1$: $1+\xi(x-\mu)/\sigma=1-(x+1)=-x$ y $-1/\xi=\alpha$, lo que da $\exp(-(-x)^\alpha)$ para $x<0$. $\blacksquare$

∎

*Diagrama: **Un parámetro, tres formas.** Densidades GEV con $\mu=0$, $\sigma=1$ y $\xi=-0{,}5$, $0$ y $0{,}5$.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#15-diagrama-6))

La max-estabilidad de la GEV se puede comprobar a mano, y además dice **cómo** cambian los parámetros.

**Teorema 15.12** (la GEV es max-estable). Para todo $k\ge1$, $G_{\xi,\mu,\sigma}(x)^k=G_{\xi,\mu_k,\sigma_k}(x)$, con $\sigma_k=\sigma k^{\xi}$ y $\mu_k=\mu+\sigma\,(k^\xi-1)/\xi$ si $\xi\ne0$; y $\sigma_k=\sigma$, $\mu_k=\mu+\sigma\ln k$ si $\xi=0$.

**Demostración · [Teorema 15.12](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-estable).** Sea $z=(x-\mu)/\sigma$. Si $\xi\ne0$,

$$
G(x)^k=\exp\{-k\,(1+\xi z)^{-1/\xi}\}=\exp\{-[k^{-\xi}(1+\xi z)]^{-1/\xi}\}.
$$

Se quiere $k^{-\xi}(1+\xi z)=1+\xi\,(x-\mu_k)/\sigma_k$. Con $\sigma_k=\sigma k^\xi$ y $\mu_k=\mu+\sigma(k^\xi-1)/\xi$,

$$
1+\xi\,\frac{x-\mu_k}{\sigma k^\xi}=\frac{\sigma k^\xi+\xi(x-\mu)-\sigma(k^\xi-1)}{\sigma k^\xi}=k^{-\xi}\,(1+\xi z).
$$

El soporte se transforma igual. Si $\xi=0$, $G(x)^k=\exp\{-ke^{-z}\}=\exp\{-e^{-(z-\ln k)}\}$, que es Gumbel con posición $\mu+\sigma\ln k$. $\blacksquare$

∎

Si el máximo **mensual** es GEV, el máximo **anual** lo es con la misma forma: con $\xi=0{,}4$ y $k=12$, la escala se multiplica por $12^{0{,}4}=2{,}70$. La forma no cambia al agregar en el tiempo; la posición y la escala sí.

La media de la GEV existe si $\xi<1$ y la varianza si $\xi<1/2$: la regla de la Pareto del cap. 5 con $\alpha=1/\xi$.

> **Laboratorio interactivo: Un solo parámetro: mueve ξ en la GEV y mira pasar de Weibull a Gumbel y a Fréchet**
>
> La densidad y la cola en escala logarítmica, junto a la de Gumbel. Mueve $\xi$ de −1 a 1 y observa el extremo del soporte, los momentos que existen y el valor superado una vez cada 100 y cada 1 000 períodos.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#15-lab-3

Dicho en la moneda de la mutual: ¿qué distribución tiene **el mayor siniestro del año**? Con un número de siniestros Poisson hay respuesta exacta.

**Proposición 15.13** (el máximo de un número Poisson de siniestros). Si $N$ es Poisson de media $\lambda$ e independiente de los montos, entonces $P(\max_{i\le N}X_i\le y)=e^{-\lambda\bar F(y)}$ para $y\ge0$ (con el máximo de ningún siniestro igual a 0).

**Demostración · [Proposición 15.13](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-poisson).** Condicionando en $N$, $P(\max\le y)=E[F(y)^N]=\sum_{n\ge0}e^{-\lambda}\dfrac{(\lambda F(y))^n}{n!}=e^{-\lambda(1-F(y))}$. $\blacksquare$

∎

**Ejemplo 15.14** (el mayor siniestro del año con tres colas). Con $\lambda=50$ y severidades de media 1 500:

| severidad | mediana del máximo | cuantil 99 % | P(máx > 10 000) | P(máx > 30 000) |
|---|---|---|---|---|
| gamma (2; 750) | 4 696 | 8 248 | 0,0012 | $9\cdot10^{-15}$ |
| exponencial | 6 418 | 12 768 | 0,062 | $1\cdot10^{-7}$ |
| Pareto II (2,5; 2 250) | 10 208 | 65 498 | 0,515 | 0,062 |

Con la Pareto, además, la fórmula es **exactamente** una GEV desplazada: $\exp(-50\,(2\,250/(2\,250+y))^{2{,}5})$ es $G_{\xi,\mu,\sigma}$ con $\xi=0{,}4$, $\mu=2\,250\,(50^{0{,}4}-1)\approx8\,509$ y $\sigma=0{,}4\cdot2\,250\cdot50^{0{,}4}\approx4\,304$.

*Diagrama: **El siniestro mayor del año de la mutual.** Misma media, tres colas: la probabilidad de pasar de 10 000 va de 0,1 % a más de 50 %.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#15-diagrama-10))

### Práctica (en la terminal): Simula en NumPy máximos de bloques de normales, exponenciales y Pareto y ajusta una GEV con `scipy.stats.genextreme`

En la carpeta `riesgo` del [cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html), con el entorno activado. Este guion no necesita `tr.py`. Tarda menos de un minuto.

1. Activa el entorno.

```
# Windows
cd $HOME\riesgo
.venv\Scripts\activate

# macOS y Linux
cd ~/riesgo
source .venv/bin/activate
```

2. Guarda esto como `maximos.py`.

```
# Cap. 15: máximos de bloques y ajuste de una GEV
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

rng = np.random.default_rng(2026)
BLOQUES = 5000
casos = {
    "normal estándar": lambda forma: rng.standard_normal(forma),
    "exponencial media 1 500": lambda forma: rng.exponential(1500, forma),
    "Pareto II (2,5; 2 250)": lambda forma: 2250 * rng.pareto(2.5, forma),  # pareto() de NumPy es Lomax
}

fig, ejes = plt.subplots(1, 3, figsize=(12, 3.5))
for eje, (nombre, sortear) in zip(ejes, casos.items()):
    for m in (30, 365, 3000):
        maximos = sortear((BLOQUES, m)).max(axis=1)
        c, mu, sigma = stats.genextreme.fit(maximos, 0.0, loc=np.median(maximos), scale=maximos.std())
        print(f"{nombre:24s} m = {m:4d}:  c = {c:+.3f}  ->  xi = -c = {-c:+.3f}   mu = {mu:9.2f}  sigma = {sigma:8.2f}")
    # histograma y densidad ajustada para el bloque más grande
    tope = np.quantile(maximos, 0.99)
    z = np.linspace(maximos.min(), tope, 300)
    eje.hist(maximos, bins=60, range=(maximos.min(), tope), density=True, alpha=0.5)
    eje.plot(z, stats.genextreme.pdf(z, c, mu, sigma))
    eje.set_title(nombre)

plt.tight_layout()
plt.savefig("maximos.png", dpi=110)
plt.show()
```

3. Córrelo.

```
# Windows
python maximos.py

# macOS y Linux
python3 maximos.py
```

**Qué observar:** el signo del parámetro de forma. En la Pareto, $\xi$ sale 0,397, 0,391 y 0,434, cerca del teórico 0,4 ($c$ negativo en SciPy). En la exponencial, entre −0,004 y 0,012, el cero de Gumbel. En la normal es **negativo** (−0,134, −0,073, −0,067) aunque el límite es Gumbel: con bloques finitos el máximo de normales se parece más a una Weibull inversa, y la convergencia es tan lenta que ni con 3 000 datos por bloque se llega a cero.

## Dominios máximos de atracción y su caracterización

¿Qué $F$ caen en cada familia? La respuesta mira solo la **cola** cerca de $x_F$.

**Definición 15.15** (variación regular). Una cola es de **variación regular** (*regularly varying*) de índice $-\alpha$ si, para todo $x>0$, $\bar F(tx)/\bar F(t)\to x^{-\alpha}$ cuando $t\to\infty$.

Una potencia multiplicada por algo que varía lentamente (una constante, un logaritmo) cumple la definición: Pareto, Burr, t de Student.

**Teorema 15.16** (dominio de Fréchet). Sea $F$ continua con $x_F=\infty$. Si $\bar F$ es de variación regular de índice $-\alpha$, entonces $F\in\mathrm{MDA}(\Phi_\alpha)$ con $b_n=0$ y $a_n=F^{-1}(1-1/n)$. (Gnedenko demostró además el recíproco.)

**Demostración · [Teorema 15.16](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-mda-frechet).** Por continuidad, $\bar F(a_n)=1/n$, y $a_n\to\infty$ porque $x_F=\infty$. Para $x>0$,

$$
n\,\bar F(a_nx)=n\,\bar F(a_n)\cdot\frac{\bar F(a_nx)}{\bar F(a_n)}\;\longrightarrow\;1\cdot x^{-\alpha},
$$

y [Lema 15.4](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-tau) da $F(a_nx)^n\to e^{-x^{-\alpha}}$. Para $x\le0$, $F(a_nx)\le F(0)<1$, así que $F(a_nx)^n\to0=\Phi_\alpha(x)$. $\blacksquare$

∎

**Teorema 15.17** (dominio de Weibull inversa). Sea $F$ continua con $x_F<\infty$. Si $t\mapsto\bar F(x_F-1/t)$ es de variación regular de índice $-\alpha$, entonces $F\in\mathrm{MDA}(\Psi_\alpha)$ con $b_n=x_F$ y $a_n=x_F-F^{-1}(1-1/n)$.

**Demostración · [Teorema 15.17](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-mda-weibull).** Sea $\kappa(t)=\bar F(x_F-1/t)$. Se tiene $\kappa(1/a_n)=\bar F(x_F-a_n)=1/n$ y $a_n\to0$. Para $x<0$, $x_F+a_nx=x_F-1/t_n$ con $t_n=1/(a_n(-x))$, es decir $t_n=(1/a_n)\cdot(-x)^{-1}$. Entonces

$$
n\,\bar F(x_F+a_nx)=\frac{\kappa\big((1/a_n)(-x)^{-1}\big)}{\kappa(1/a_n)}\;\longrightarrow\;\big((-x)^{-1}\big)^{-\alpha}=(-x)^{\alpha}.
$$

Por [Lema 15.4](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-tau) el límite es $\exp(-(-x)^\alpha)$. Para $x\ge0$, $F(x_F+a_nx)=1$. $\blacksquare$

∎

Para Gumbel la caracterización completa es más delicada. Basta, en casi todos los casos útiles, una condición de von Mises sobre la **tasa de fallo** (*hazard rate*) $h=f/\bar F$, con $f$ la densidad, o mejor sobre su inverso $a(t)=\bar F(t)/f(t)$.

**Teorema 15.18** (condición de von Mises para Gumbel). Sea $F$ con densidad positiva y $x_F=\infty$, y $a(t)=\bar F(t)/f(t)$ derivable. Si $a'(t)\to0$, entonces $F\in\mathrm{MDA}(\Lambda)$ con $b_n=F^{-1}(1-1/n)$ y $a_n=a(b_n)$.

**Demostración · [Teorema 15.18](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-vonmises).** Como $-\dfrac{d}{dt}\ln\bar F(t)=1/a(t)$,

$$
\frac{\bar F(b_n+a_nx)}{\bar F(b_n)}=\exp\!\left(-\int_{b_n}^{b_n+a_nx}\frac{dt}{a(t)}\right)=\exp\!\left(-\int_0^x\frac{a(b_n)}{a(b_n+s\,a(b_n))}\,ds\right),
$$

con $t=b_n+s\,a_n$. Falta ver que el cociente tiende a 1 uniformemente en $|s|\le K$. Como $a'\to0$, se tiene $a(t)/t\to0$, así que $b_n+s\,a(b_n)=b_n(1+o(1))\to\infty$. Por el teorema del valor medio, $|a(b_n+s\,a_n)-a(b_n)|\le|s|\,a_n\cdot\sup|a'|$, con el supremo en el intervalo entre ambos puntos, que se va a infinito; el supremo tiende a 0. Luego $a(b_n+sa_n)/a(b_n)\to1$, la integral tiende a $x$ y $n\bar F(b_n+a_nx)=\bar F(b_n+a_nx)/\bar F(b_n)\to e^{-x}$. Se aplica [Lema 15.4](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-tau). $\blacksquare$

∎

**Observación 15.19** (Un solo diagnóstico). La misma función $a=1/h$ sirve para las tres familias: en las distribuciones «regulares» de este capítulo, $a'(t)\to\xi$ cuando $t\to x_F$ (es la condición general de von Mises). Para la Lomax, $a(t)=(\eta+t)/\alpha$ y $a'=1/\alpha$; para la uniforme, $a(t)=1-t$ y $a'=-1$; para la exponencial, $a'=0$.

*Diagrama: **Decidir el dominio.** Cuatro preguntas en orden.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#15-diagrama-9))

## Qué distribuciones caen en cada dominio

Antes de ver las respuestas, pon a prueba los criterios de la sección anterior.

> **Laboratorio interactivo: Juego de dominios: elige una distribución, predice su dominio de atracción y compruébalo con su cola**
>
> Once distribuciones. Mira la cola, **apuesta** su dominio y comprueba: la prueba de $(1/h)'$ (o, en las discretas, el cociente de colas consecutivas) aparece solo entonces. ¿Cuáles te engañan? El teorema y el mapa que siguen ordenan las respuestas.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#15-lab-4

**Teorema 15.20** (las severidades usuales). La Lomax con parámetro $\alpha$ está en $\mathrm{MDA}(\Phi_\alpha)$. La gamma de forma 2, la normal y la lognormal están en $\mathrm{MDA}(\Lambda)$.

**Demostración · [Teorema 15.20](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-ejemplos).** **Lomax.** $\bar F(tx)/\bar F(t)=\big((\eta+t)/(\eta+tx)\big)^\alpha\to x^{-\alpha}$; se usa [Teorema 15.16](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-mda-frechet).

**Gamma de forma 2, escala $\eta$.** $\bar F=(1+t/\eta)e^{-t/\eta}$ y $f=t\,e^{-t/\eta}/\eta^2$, luego $a(t)=\eta+\eta^2/t$ y $a'(t)=-\eta^2/t^2\to0$.

**Normal estándar.** $a(t)=\bar\Phi(t)/\varphi(t)$. Como $\varphi'=-t\varphi$, $a'(t)=-1+t\,a(t)$. Ahora $\bar\Phi(t)\le\int_t^\infty(s/t)\varphi(s)\,ds=\varphi(t)/t$. Por abajo, $-\dfrac{d}{ds}\dfrac{s\varphi(s)}{1+s^2}=\varphi(s)\,\dfrac{s^4+2s^2-1}{(1+s^2)^2}\le\varphi(s)$, y al integrar de $t$ a $\infty$ da $\bar\Phi(t)\ge t\varphi(t)/(1+t^2)$. Así $t^2/(1+t^2)\le t\,a(t)\le1$, de donde $a'\to0$.

**Lognormal** de parámetros $\mu_\ell,\sigma_\ell$. Con $z=(\ln t-\mu_\ell)/\sigma_\ell$ y $M(z)=\bar\Phi(z)/\varphi(z)$, se tiene $a(t)=\sigma_\ell\,t\,M(z)$ y $a'(t)=\sigma_\ell M(z)+M'(z)$. Las cotas anteriores dan $M(z)\to0$ y $M'(z)=zM(z)-1\to0$. $\blacksquare$

∎

La lognormal es de **cola pesada** (no tiene generatriz) y aun así cae en Gumbel. El índice $\xi$ mide cuántos momentos existen, no si la cola es pesada en el sentido del cap. 5: Gumbel agrupa desde la normal hasta la lognormal. La Weibull de forma $\tau$ del cap. 5 también está en Gumbel: $a(t)$ es proporcional a $t^{1-\tau}$ y su derivada a $t^{-\tau}\to0$.

Las discretas pueden no tener límite.

**Proposición 15.21** (la geométrica no está en ningún dominio). Si $\bar F(y)=q^{\lfloor y\rfloor+1}$ para $y\ge0$, con $0<q<1$, no hay $a_n,b_n$ que den un límite no degenerado.

**Demostración · [Proposición 15.21](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-geo).** Si lo hubiera, sería una GEV ([Teorema 15.8](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-ftg)), continua y estrictamente creciente en su soporte, y por [Lema 15.4](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-tau) $n\bar F(a_nx+b_n)\to-\ln G(x)$ en el interior del soporte. Elige $x_1<x_2$ allí con $r=\ln G(x_1)/\ln G(x_2)$ estrictamente entre 1 y $1/q$, lo que es posible por continuidad. Entonces $\bar F(a_nx_1+b_n)/\bar F(a_nx_2+b_n)\to r$. Pero ese cociente es siempre una potencia entera de $1/q$, y esas potencias no tienen puntos de acumulación dentro de $(1,1/q)$. Contradicción. $\blacksquare$

∎

La Poisson falla por lo mismo, y peor: $\bar F(k)/\bar F(k-1)\to0$. El máximo de una muestra Poisson grande oscila, casi siempre, entre dos enteros consecutivos.

*Diagrama: **El mapa de los tres dominios.** Ejemplos de cada uno, y los que no tienen límite.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#15-diagrama-7))

*Diagrama: **Cuánto tarda en llegar.** Distancia máxima al límite según el tamaño del bloque: la exponencial llega enseguida y la normal muy despacio.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#15-diagrama-8))

> **En la práctica.** La GEV es el modelo con que se estudian los máximos anuales de viento, lluvia o caudal, y los reaseguradores la usan para el mayor evento del año. En software: `evd`, `extRemes` e `ismev` en R y `scipy.stats.genextreme` en Python. La limitación es la misma en todos: las constantes $a_n$ y $b_n$ no se conocen, y por eso en la práctica se **estima** directamente la posición, la escala y la forma del máximo de cada bloque, como hace el [capítulo 16](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html). El [capítulo 17](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html) usa máximos para la curva de excedencia de ocurrencia.

## Ejercicios

**Ejercicio 15.1** ★☆☆. La severidad exponencial de media 1 500, con 50 siniestros exactos en un año. Halla la probabilidad de que el mayor no pase de 10 000, de forma exacta y con la aproximación de Gumbel.

**Pista.** $F(y)^{50}$; el límite usa $a_n=\eta$ y $b_n=\eta\ln n$.

**Solución.** $\bar F(10\,000)=e^{-20/3}=0{,}001273$, así que $F^{50}=(1-0{,}001273)^{50}=0{,}9383$. Gumbel: $x=10\,000/1\,500-\ln50=6{,}6667-3{,}9120=2{,}7546$ y $\exp(-e^{-x})=\exp(-0{,}06364)=0{,}9383$.

**Ejercicio 15.2** ★☆☆. El máximo mensual de una severidad es GEV con $\xi=0{,}4$, $\mu=2\,000$ y $\sigma=900$. ¿Cuáles son los parámetros del máximo anual?

**Pista.** Usa [Teorema 15.12](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-estable) con $k=12$.

**Solución.** $12^{0{,}4}=2{,}702$. $\sigma_{12}=900\cdot2{,}702=2\,432$ y $\mu_{12}=2\,000+900\cdot1{,}702/0{,}4=5\,829$. La forma sigue en 0,4.

**Ejercicio 15.3** ★★☆. Demuestra que si $X$ tiene distribución de Gumbel estándar, el máximo de $k$ copias menos $\ln k$ tiene la misma distribución que $X$.

**Pista.** Calcula $\Lambda(x+\ln k)^k$.

**Solución.** $\Lambda(x+\ln k)^k=\exp(-k\,e^{-x-\ln k})=\exp(-e^{-x})=\Lambda(x)$.

**Ejercicio 15.4** ★★☆. Demuestra que la Cauchy, con $\bar F(x)\approx1/(\pi x)$ para $x$ grande, está en el dominio de Fréchet y halla $a_n$.

**Pista.** ¿Cuál es el índice de variación regular? ¿Cuál es $F^{-1}(1-1/n)$?

**Solución.** $x\bar F(x)\to1/\pi$, así que $\bar F(tx)/\bar F(t)\to x^{-1}$: índice $-1$. $\bar F(a)=1/n$ da $a_n=1/\tan(\pi/n)\approx n/\pi$. Luego $M_n\pi/n\to\Phi_1$.

**Ejercicio 15.5** ★★☆. La fracción de daño de un siniestro es una beta de parámetros 2 y 3, con densidad $12x(1-x)^2$ en $(0,1)$. Halla su dominio de atracción y la forma $\xi$.

**Pista.** $\bar F(x)=(1-x)^3(1+3x)$.

**Solución.** $x_F=1$ y $\bar F(1-1/t)=t^{-3}(4-3/t)$, de variación regular con índice $-3$. Por [Teorema 15.17](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-mda-weibull) está en el dominio de $\Psi_3$, con $\xi=-1/3$.

**Ejercicio 15.6** ★★☆. ¿Qué dominio tiene $\min(X_1,\dots,X_n)$? Muestra cómo reducir los mínimos a máximos.

**Pista.** $\min X_i=-\max(-X_i)$.

**Solución.** Si $(\max(-X_i)-b_n)/a_n\to G$, entonces $(\min X_i+b_n)/a_n\to Y'$ con $P(Y'\le y)=1-G(-y)$. Los límites de los mínimos son los reflejados de la GEV. Para la Lomax (soporte $x>0$), $-X$ tiene extremo 0 y cola lineal, así que el mínimo, escalado por $n$, tiende a una exponencial.

**Ejercicio 15.7** ★★★. Demuestra que si $F\in\mathrm{MDA}(\Lambda)$ con constantes $a_n,b_n$ y $X$ se multiplica por $c>0$ y se desplaza $d$, el resultado también está en $\mathrm{MDA}(\Lambda)$. ¿Con qué constantes?

**Pista.** Escribe el máximo de $cX_i+d$.

**Solución.** $\max(cX_i+d)=cM_n+d$. Entonces $(cM_n+d-(cb_n+d))/(ca_n)=(M_n-b_n)/a_n\to\Lambda$: basta $a_n'=ca_n$ y $b_n'=cb_n+d$.

**Ejercicio 15.8** ★★★. Halla $a_n,b_n$ de la Pareto del hilo para $\lambda=50$ y comprueba la GEV del [Ejemplo 15.14](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-anual) a partir de [Proposición 15.11](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html#tr15-conversion).

**Pista.** El máximo de Poisson es $\exp(-\lambda(\eta/(\eta+y))^\alpha)$.

**Solución.** $\exp(-50(2\,250/(2\,250+y))^{2{,}5})=\Phi_{2{,}5}\big((y+2\,250)/(2\,250\cdot50^{0{,}4})\big)$: $a=2\,250\cdot50^{0{,}4}=10\,759$ y $b=-2\,250$. Como $\Phi_\alpha=G_{1/\alpha,1,1/\alpha}$, la posición es $b+a=8\,509$ y la escala $a/\alpha=4\,304$.

## Con la IA

### Prompt para la IA: Revisa mi dominio de atracción

```
Te doy una distribución (fórmula de la cola o de la densidad). Pídeme primero que diga qué dominio creo que tiene y por qué. Después comprueba mi argumento paso a paso: el extremo derecho, la variación regular o la derivada del inverso de la tasa de fallo, y las constantes de normalización. Si me equivoco, dime en qué paso, sin darme la solución completa de una vez.
```

## La idea clave

El máximo de muchas observaciones, sin más, se va al extremo de la distribución. Centrado y escalado, si tiene un límite, ese límite es max-estable y por tanto es una GEV: Fréchet cuando la cola es una potencia, Gumbel cuando decae más deprisa (de la exponencial a la lognormal) y Weibull inversa cuando hay un tope. La forma $\xi$ es lo único que se hereda de la distribución original; la posición y la escala dependen del tamaño del bloque. Las constantes salen de contar cuántas observaciones se esperan por encima del umbral. Y la convergencia puede ser muy lenta, como en la normal.

*Como la normal para las sumas, la GEV es el único límite posible para los máximos.*

## Pruébate

### Pruébate

- **¿Qué distribución tiene el máximo de $n$ variables independientes con función $F$?**
  Respuesta: $F(x)^n$.
- **¿Qué signo de $\xi$ da una cola pesada de potencia?**
  Respuesta: Positivo (Fréchet).
- **¿Qué parámetro usa SciPy en lugar de $\xi$?**
  Respuesta: $c=-\xi$ en `genextreme`.
- **¿En qué dominio está la lognormal?**
  Respuesta: En el de Gumbel, aunque su cola sea pesada.
- **¿Qué le pasa a la forma al pasar de máximos mensuales a anuales?**
  Respuesta: No cambia; cambian la posición y la escala.
- **¿Tiene límite el máximo de una muestra geométrica?**
  Respuesta: No: los saltos de la cola no se hacen pequeños.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es una función de variación lenta y qué dice el teorema de representación de Karamata?
   Pista: busca «slowly varying function».
2. ¿Cómo cambian los resultados si las observaciones son dependientes, por ejemplo una serie de tiempo?
   Pista: busca «extremal index».
3. ¿Qué es la teoría de valores extremos multivariante y para qué sirve una cópula de valores extremos?
   Pista: busca «extreme value copula».
4. ¿Qué son las distribuciones de los récords de una sucesión?
   Pista: busca «record value theory».

## Para saber más

### Para saber más

- [Teorema de Fisher-Tippett-Gnedenko (Wikipedia)](https://en.wikipedia.org/wiki/Fisher%E2%80%93Tippett%E2%80%93Gnedenko_theorem) · el enunciado y las referencias originales, en inglés
- [Distribución de valores extremos generalizada (Wikipedia)](https://en.wikipedia.org/wiki/Generalized_extreme_value_distribution) · parametrizaciones y momentos, en inglés
- [Teoría de valores extremos (Wikipedia)](https://en.wikipedia.org/wiki/Extreme_value_theory) · panorama y aplicaciones, en inglés
- [SciPy: genextreme](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.genextreme.html) · la parametrización con c=-\xi
- [evd: paquete de R](https://cran.r-project.org/web/packages/evd/index.html) · distribuciones y ajuste de valores extremos

---

# Eventos extremos: análisis de datos y métodos estadísticos

*Con treinta años de daños a terceros, ¿qué siniestro se supera en promedio una vez cada cien años? Ajustando los máximos anuales salen 227 277 dólares; ajustando los 236 siniestros mayores que 10 000, salen 183 980, con un intervalo de confianza que va de 105 699 a 435 846. El capítulo enseña los dos métodos, cómo elegir el umbral, qué hace el estimador de Hill y por qué la incertidumbre crece tan deprisa al extrapolar.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html.

El material de Matemática está en proceso de curado: puede tener errores.

El [capítulo 15](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html) mostró que un máximo normalizado solo puede tender a una distribución de valores extremos generalizada, **GEV** (*generalized extreme value*), de un solo parámetro de forma $\xi$ (demostró que el límite es max-estable y citó la clasificación). Aquí se invierte el camino: hay **datos** y se quiere estimar la cola.

**Observación 16.1** (El caso de Mutual Ejemplo). **Mutual Ejemplo** es una mutual ficticia y pequeña de seguros de automóvil, propiedad de sus socios, y **Belisario Montilla** es su actuario, el único. El gremio de mutuales al que pertenece tiene una base de 3 030 **daños a terceros** pagados entre 1996 y 2025, en dólares de 2025. El [capítulo 5](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html) ajustó familias a toda la muestra y vio que el criterio de información de Akaike (AIC, *Akaike information criterion*) lo decide el cuerpo, no la cola.

Los datos son simulados, y el cap. 5 ya reveló cómo: un 92 % sale de una lognormal cortada en 10 000 y un 8 % es $10\,000$ más una Pareto generalizada con $\xi=0{,}4$ y $\beta=6\,000$. Así que en este capítulo no hay secreto que adivinar, sino algo mejor: **medir cuánto se acerca cada método a una verdad conocida**, cosa que con datos reales nunca se puede.

> **Imagínalo así.** Para saber cuánto puede crecer un río se puede mirar la peor crecida de cada año (treinta datos) o todas las que rebasan una marca en el puente (muchas más). Lo primero es más simple; lo segundo aprovecha mejor la información, pero obliga a decidir **a qué altura se pone la marca**.

## Máximos por bloques y ajuste de la GEV

El método de los **máximos por bloques** (*block maxima*) parte la serie en bloques iguales, aquí años, toma el máximo de cada uno y le ajusta una GEV por máxima verosimilitud. La justificación es el [cap. 15](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html): con bloques de unos 100 siniestros, el máximo está cerca de su límite.

*Diagrama: **Dos caminos.** Por bloques (arriba) o por excesos sobre un umbral (abajo); los dos terminan en un nivel de retorno.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#16-diagrama-1))

*Diagrama: **Qué datos usa cada uno.** Los máximos anuales usan 30 observaciones; el umbral de 10 000 usa 236.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#16-diagrama-2))

La densidad de la GEV, con $z=(x-\mu)/\sigma$ y $t(z)=(1+\xi z)^{-1/\xi}$, es $g(x)=\sigma^{-1}\,t(z)^{\xi+1}e^{-t(z)}$, y la log-verosimilitud de los máximos $m_1,\dots,m_k$ es $\ell=\sum_i\ln g(m_i)$. No hay solución en fórmula: se maximiza con un método numérico. El soporte depende de los parámetros, pero cuando $\xi>-1/2$ valen las propiedades usuales de la máxima verosimilitud (normalidad asintótica), y los errores estándar salen de la matriz de segundas derivadas ([Inferencia](https://aaramirez.github.io/mate-inferencia/03-metodos-de-estimacion.html)).

Los 30 máximos anuales van de 18 258 a 147 864, con mediana 31 343. El ajuste da:

| parámetro | estimación | error estándar |
|---|---|---|
| $\xi$ | 0,522 | 0,232 |
| $\mu$ | 28 009 | 2 298 |
| $\sigma$ | 10 347 | 2 215 |

El error de $\xi$ es casi la mitad del valor: con 30 datos se sabe que la cola es pesada, pero no **cuánto**. Aun así, se puede rechazar la cola de Gumbel ($\xi=0$): el estadístico de razón de verosimilitud vale 9,04 con un grado de libertad ($p=0{,}0026$). La elección importa: la Gumbel daría 98 760 para el nivel de 100 años, la GEV 227 277 y la verdad es 212 434.

*Diagrama: **Máximos anuales con dos modelos.** La GEV ajustada y la Gumbel: las barras rojas del eje son los 30 datos.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#16-diagrama-3))

El inconveniente es el desperdicio. El segundo peor siniestro de un año malo puede ser mayor que el máximo de un año tranquilo, y se tira.

## Excesos sobre un umbral y el teorema de Pickands-Balkema-de Haan

El método de los **excesos sobre un umbral**, **POT** (*peaks over threshold*), fija un nivel $u$ alto y modela $Y=X-u$ condicionado a $X>u$, con distribución $F_u(y)=P(X-u\le y\mid X>u)$.

**Definición 16.2** (Pareto generalizada). La **Pareto generalizada**, **GPD** (*generalized Pareto distribution*), de forma $\xi$ y escala $\beta>0$ es

$$
H_{\xi,\beta}(y)=1-\left(1+\xi y/\beta\right)^{-1/\xi}
$$

para $y\ge0$ con $1+\xi y/\beta>0$; y para $\xi=0$, $H_{0,\beta}(y)=1-e^{-y/\beta}$.

Con $\xi=1/\alpha>0$ es la Lomax del cap. 5; con $\xi=0$, la exponencial; con $\xi<0$, tiene tope en $\beta/(-\xi)$. ¿Por qué esta y no otra?

**Teorema 16.3** (los excesos tienden a una GPD). Sea $F$ en el dominio máximo de atracción, **MDA** (*maximum domain of attraction*, [cap. 15](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html)), de $G_\xi$, la GEV de $\mu=0$, $\sigma=1$, y sean $a_n>0$ y $b_n$ tales que $F(a_nx+b_n)^n\to G_\xi(x)$. Entonces, para todo $y\ge0$ con $1+\xi y>0$,

$$
\frac{\bar F(b_n+a_ny)}{\bar F(b_n)}\longrightarrow(1+\xi y)^{-1/\xi},
$$

es decir, los excesos sobre $b_n$, medidos en unidades $a_n$, tienden a una GPD de forma $\xi$.

**Demostración · [Teorema 16.3](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#tr16-pot).** Por hipótesis, $F(a_ny+b_n)^n\to G_\xi(y)$. El lema de excedencias del [cap. 15](https://aaramirez.github.io/mate-teoria-del-riesgo/15-valores-extremos.html) lo traduce en $n\bar F(a_ny+b_n)\to-\ln G_\xi(y)=(1+\xi y)^{-1/\xi}$. En $y=0$ el límite es 1, así que $n\bar F(b_n)\to1$. Dividiendo las dos expresiones se cancela $n$. Para $\xi=0$ el límite es $e^{-y}$. $\blacksquare$

∎

Ojo: estas $a_n,b_n$ son las que llevan a $G_\xi$, no siempre las del cap. 15. Si $a_n,b_n$ son las de allí, con límite Fréchet $\Phi_\alpha$ ($\xi=1/\alpha$) se usan $b_n+a_n$ y $\xi a_n$, y con límite Weibull inversa $\Psi_\alpha$ ($\xi=-1/\alpha$), $b_n-a_n$ y $|\xi|\,a_n$; con Gumbel no cambian.

Es la versión a lo largo de la sucesión de umbrales $b_n$. La versión completa vale para todo umbral.

**Teorema 16.4** (Pickands-Balkema-de Haan (se cita)). $F\in\mathrm{MDA}(G_\xi)$ si y solo si existe una función $\beta(u)>0$ tal que

$$
\sup_{y}\big|F_u(y)-H_{\xi,\beta(u)}(y)\big|\to0
$$

cuando $u\to x_F$, con $x_F$ el extremo superior del soporte y el supremo sobre $0\le y<x_F-u$.

Lo probaron Balkema y de Haan (1974) y Pickands (1975). Dice que, para un umbral alto, los excesos son **aproximadamente** GPD con la misma forma $\xi$ de los máximos. La GPD además es coherente consigo misma al subir el umbral.

**Teorema 16.5** (la GPD es estable por umbral). Si $Y$ tiene distribución $H_{\xi,\beta}$ y $v>0$ con $P(Y>v)>0$, entonces $Y-v$ dado $Y>v$ tiene distribución $H_{\xi,\,\beta+\xi v}$.

**Demostración · [Teorema 16.5](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#tr16-estable).** Para $\xi\ne0$,

$$
P(Y-v>y\mid Y>v)=\left(\frac{1+\xi(v+y)/\beta}{1+\xi v/\beta}\right)^{-1/\xi}=\left(\frac{\beta+\xi v+\xi y}{\beta+\xi v}\right)^{-1/\xi}=\left(1+\frac{\xi y}{\beta+\xi v}\right)^{-1/\xi}.
$$

Para $\xi=0$, el cociente es $e^{-(v+y)/\beta}/e^{-v/\beta}=e^{-y/\beta}$: la falta de memoria. $\blacksquare$

∎

Si el modelo vale desde $u_0$, sobre $u>u_0$ la escala es $\beta_u=\beta_{u_0}+\xi(u-u_0)$. Por eso la **escala modificada** $\beta_u-\xi u$ y la forma $\xi$ deben ser constantes: es la prueba de estabilidad.

*Diagrama: **Estabilidad por umbral.** Subir el umbral 20 000 deja la forma y cambia la escala de 6 000 a $6\,000+0{,}4\cdot20\,000=14\,000$.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#16-diagrama-10))

La verosimilitud de la GPD, con $n_u$ excesos $y_i$ y $\xi\ne0$, es $\ell(\xi,\beta)=-n_u\ln\beta-(1+1/\xi)\sum\ln(1+\xi y_i/\beta)$. Los laboratorios usan un atajo: con $\tau=\xi/\beta$ fijo, el máximo en $\xi$ es $\xi(\tau)=\frac1{n_u}\sum\ln(1+\tau y_i)$, así que basta buscar en una sola dimensión.

**Ejemplo 16.6** (los excesos sobre 10 000). Hay 236 siniestros por encima de 10 000, unos 7,87 al año. El ajuste da $\hat\xi=0{,}383$ (error estándar 0,094) y $\hat\beta=5\,608$ (624). Los verdaderos son 0,4 y 6 000. El cuantil 99,9 % de un siniestro, $u+\frac\beta\xi\big((n_u/(n\cdot0{,}001))^{\xi}-1\big)$, sale 73 076 (intervalo perfil de 55 000 a 114 000), contra 81 562 verdadero. El cap. 5 daba 52 363 con la lognormal y 180 583 con la Burr ajustadas a toda la muestra.

*Diagrama: **La cola ajustada.** Excesos observados sobre 10 000, la GPD ajustada, la verdadera y una exponencial de igual media.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#16-diagrama-4))

> **Laboratorio interactivo: Mueve el umbral sobre unos datos de siniestros y mira el ajuste de la Pareto generalizada y la estabilidad de sus parámetros**
>
> Los daños a terceros del gremio. Mueve $u$ de 4 000 a 30 000: arriba, la cola observada y la ajustada; abajo, $\xi$ y $\beta-\xi u$ con sus bandas. ¿Desde qué umbral se estabilizan? ¿Qué pasa con la banda cuando quedan pocos excesos?
>
> La escala modificada es β − ξu: si la Pareto generalizada vale desde cierto umbral, ni ella ni ξ cambian al subirlo.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#16-lab-1

## Elegir el umbral: el gráfico de exceso medio

El umbral pone a competir dos errores. Bajo, la GPD todavía no vale y el ajuste está **sesgado**. Alto, quedan pocos excesos y la **varianza** es grande.

*Diagrama: **Cómo se elige.** Tres comprobaciones antes de fijar un umbral.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#16-diagrama-9))

La primera usa la función de **exceso medio** $e(u)=E[X-u\mid X>u]$ del [cap. 5](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html).

**Proposición 16.7** (el exceso medio de una GPD es una recta). Si los excesos sobre $u_0$ son $H_{\xi,\beta}$ con $\xi<1$, entonces para $u>u_0$,

$$
e(u)=\frac{\beta+\xi\,(u-u_0)}{1-\xi} .
$$

**Demostración · [Proposición 16.7](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#tr16-emedio).** La media de $H_{\xi,\beta}$ es $\int_0^\infty(1+\xi y/\beta)^{-1/\xi}dy=\beta/(1-\xi)$ para $0<\xi<1$: la primitiva es $-\frac{\beta}{1-\xi}(1+\xi y/\beta)^{1-1/\xi}$, que se anula en el infinito. Vale también para $\xi=0$ (exponencial de media $\beta$) y para $\xi<0$ integrando hasta $\beta/(-\xi)$. Por [Teorema 16.5](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#tr16-estable), los excesos sobre $u$ son GPD de escala $\beta+\xi(u-u_0)$. $\blacksquare$

∎

Por eso el **gráfico de exceso medio** (*mean excess plot*), que dibuja el promedio muestral de $X-u$ entre los que superan $u$, se vuelve una recta a partir del umbral correcto. Su pendiente es $\xi/(1-\xi)$, así que $\xi=b/(1+b)$.

> **Laboratorio interactivo: Gráfico de exceso medio: busca el umbral desde el cual la línea se vuelve recta**
>
> Elige el umbral desde el que ajustas la recta y mira la pendiente y la forma que implica. Prueba con 2 000, 5 000 y 10 000: ¿puedes decir, solo con el gráfico, desde dónde es recta? Pulsa **Comprobar** para ver la verdad y repite con los dos juegos de datos simulados.
>
> La recta se ajusta por mínimos cuadrados, con peso igual al número de excesos, a los puntos desde u. Si la pendiente es b, la forma implicada es ξ = b/(1+b).
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#16-lab-2

En los daños a terceros, $e(u)$ vale 3 797 sin umbral, 6 661 en 5 000, 8 899 en 10 000, 14 161 en 20 000 y 18 473 en 30 000. El verdadero en 10 000 es 10 000: la muestra se queda un poco corta.

La lección es incómoda: en esta muestra la curva ya es casi recta desde 2 000, y la pendiente ajustada desde 2 000, 5 000 o 10 000 casi no cambia (0,52; 0,49 y 0,49). El gráfico **no distingue** el umbral; que la cola empieza en 10 000 lo sabemos solo porque los datos son simulados. Por eso es la primera comprobación y no la única.

*Diagrama: **El gráfico de exceso medio.** La curva observada es casi recta mucho antes de 10 000, donde empieza la recta verdadera; en los umbrales altos hay pocos datos.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#16-diagrama-5))

La segunda comprobación es la estabilidad de los parámetros.

*Diagrama: **Estabilidad.** La forma y la escala modificada contra el umbral, con bandas del 95 %.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#16-diagrama-6))

La tercera es la sensibilidad del resultado, que es lo que se usará:

| umbral | excesos | $\hat\xi$ | $\hat\beta$ | nivel a 100 años |
|---|---|---|---|---|
| 5 000 | 591 | 0,369 | 4 269 | 183 365 |
| 8 000 | 318 | 0,304 | 5 800 | 147 479 |
| 10 000 | 236 | 0,383 | 5 608 | 183 980 |
| 15 000 | 110 | 0,331 | 7 975 | 161 185 |
| 20 000 | 62 | 0,346 | 9 477 | 165 730 |

La forma oscila entre 0,30 y 0,38 y el nivel a 100 años entre 147 479 y 183 980. No hay un umbral «correcto» que la muestra señale con certeza: conviene dar el resultado con su rango.

## El estimador de Hill del índice de cola

Para colas de potencia ($\xi>0$) hay un estimador más sencillo, el **estimador de Hill** (*Hill estimator*, 1975). Con la muestra ordenada de mayor a menor, $X_{(1)}\ge X_{(2)}\ge\dots\ge X_{(n)}$,

$$
\hat\xi_{H}(k)=\frac1k\sum_{i=1}^{k}\ln\frac{X_{(i)}}{X_{(k+1)}}\tag{16.1}
$$

**Proposición 16.8** (Hill es máxima verosimilitud para la Pareto simple). Sea $Y_i$ Pareto simple por encima de $u$: $P(Y>y)=(u/y)^{1/\xi}$ para $y\ge u$. El estimador de máxima verosimilitud de $\xi$ es $\hat\xi=\frac1k\sum\ln(Y_i/u)$, que es insesgado, con varianza $\xi^2/k$.

**Demostración · [Proposición 16.8](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#tr16-hill-mv).** $W_i=\ln(Y_i/u)$ cumple $P(W>w)=P(Y>ue^{w})=e^{-w/\xi}$: es exponencial de media $\xi$. La verosimilitud es la de una muestra exponencial, $\ell=-k\ln\xi-\sum W_i/\xi$, con $\ell'=-k/\xi+\sum W_i/\xi^2=0$ en $\hat\xi=\bar W$, que es un máximo. Como media de $k$ exponenciales independientes, $E[\hat\xi]=\xi$ y $\operatorname{Var}(\hat\xi)=\xi^2/k$. $\blacksquare$

∎

En [(16.1)](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#eq:tr16-hill) el umbral es $X_{(k+1)}$. El **gráfico de Hill** (*Hill plot*) dibuja $\hat\xi_H(k)$ contra $k$ y se busca la **meseta**.

> **Laboratorio interactivo: El gráfico de Hill: busca la meseta**
>
> Cuatro muestras: los daños a terceros, una Pareto simple, una Pareto II y una exponencial. Mueve $k$ hasta la meseta que veas y pulsa **Comprobar**. ¿En cuál acierta? ¿Qué inventa en la exponencial? La explicación viene debajo.
>
> La banda es ξ ± 1,96 ξ/√k, con el ξ estimado: la de una cola exactamente de Pareto: no incluye el sesgo.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#16-lab-3

El problema es que solo la Pareto simple tiene esa meseta desde cualquier $k$.

**Proposición 16.9** (Hill está sesgado con una cola desplazada). Sea $X$ Lomax, $\bar F(x)=(\eta/(\eta+x))^{1/\xi}$, con $\eta>0$, y $u>0$. Entonces $E[\ln(X/u)\mid X>u]>\xi$.

**Demostración · [Proposición 16.9](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#tr16-sesgo).** Dado $X>u$, $V=\ln\dfrac{X+\eta}{u+\eta}$ es exponencial de media $\xi$, porque $P(V>v)=\bar F\big((u+\eta)e^v-\eta\big)/\bar F(u)=e^{-v/\xi}$. Y para $x>u$ se cumple $x/u>(x+\eta)/(u+\eta)$, porque $x(u+\eta)-u(x+\eta)=\eta(x-u)>0$. Luego $\ln(X/u)>V$ y la esperanza es mayor que $\xi$. $\blacksquare$

∎

Nuestra cola, $10\,000$ más una GPD de $\xi=0{,}4$ y $\beta=6\,000$, es proporcional a $(x+5\,000)^{-2{,}5}$: desplazada con $\eta=5\,000$. En el modelo verdadero, lo que Hill «estima» con umbral 10 000 es 0,529 en vez de 0,4; con 20 000, 0,468; con 50 000, 0,428. El sesgo desaparece, pero muy despacio.

| $k$ | 25 | 50 | 100 | 200 | 300 |
|---|---|---|---|---|---|
| $\hat\xi_H$ | 0,412 | 0,434 | 0,473 | 0,510 | 0,549 |
| error estándar, $\hat\xi_H/\sqrt k$ | 0,082 | 0,061 | 0,047 | 0,036 | 0,032 |

Con $k=200$ el intervalo ingenuo ($0{,}51\pm0{,}07$) **no contiene** la verdad: el error estándar mide la dispersión, no el sesgo.

*Diagrama: **Gráfico de Hill.** La estimación con su banda, el valor verdadero y lo que Hill estima de verdad en el modelo.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#16-diagrama-7))

## Niveles de retorno y períodos de retorno

El **nivel de retorno** (*return level*) $x_T$ es el monto que se supera en promedio una vez cada $T$ años; $T$ es el **período de retorno** (*return period*). No quiere decir que pase cada $T$ años exactos.

**Teorema 16.10** (nivel de retorno). 1. **Por máximos anuales** (GEV): el nivel que el máximo de un año supera con probabilidad $1/T$ es, con $y_T=-\ln(1-1/T)$ y $\xi\ne0$,

$$
x_T=\mu+\frac\sigma\xi\left(y_T^{-\xi}-1\right).
$$

2. **Por excesos**: si los siniestros sobre $u$ llegan como Poisson de $\lambda_u$ al año y sus excesos son GPD, independientes entre sí y del número de llegadas, el nivel que se supera en promedio una vez cada $T$ años, con $\lambda_uT>1$, es

$$
x_T=u+\frac\beta\xi\left((\lambda_uT)^{\xi}-1\right).\tag{16.2}
$$

**Demostración · [Teorema 16.10](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#tr16-retorno).** **1.** Hay que resolver $G(x)=1-1/T$, es decir $\exp\{-[1+\xi(x-\mu)/\sigma]^{-1/\xi}\}=e^{-y_T}$. Entonces $1+\xi(x-\mu)/\sigma=y_T^{-\xi}$, de donde sale $x$.

**2.** El número de siniestros por año que superan $x>u$ es Poisson de media $\lambda_u\,\bar H_{\xi,\beta}(x-u)$ (se conserva cada exceso con probabilidad $\bar H$). Se pide que esa media sea $1/T$: $(1+\xi(x-u)/\beta)^{-1/\xi}=1/(\lambda_uT)$, y se despeja. $\blacksquare$

∎

Los dos métodos están unidos.

**Proposición 16.11** (Poisson más GPD da GEV). Bajo las hipótesis del punto 2, el máximo anual $M$ cumple, para $x\ge u$, $P(M\le x)=G_{\xi,\mu,\sigma}(x)$ con $\sigma=\beta\lambda_u^{\xi}$ y $\mu=u+\dfrac\beta\xi(\lambda_u^{\xi}-1)$.

**Demostración · [Proposición 16.11](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#tr16-union).** $P(M\le x)$ es la probabilidad de que ningún siniestro supere $x$: $\exp\{-\lambda_u(1+\xi(x-u)/\beta)^{-1/\xi}\}$. Se quiere escribir $\lambda_u(1+\xi(x-u)/\beta)^{-1/\xi}=(1+\xi(x-\mu)/\sigma)^{-1/\xi}$, o sea $1+\xi(x-\mu)/\sigma=\lambda_u^{-\xi}\big(1+\xi(x-u)/\beta\big)$. Con $\sigma=\beta\lambda_u^\xi$, el lado izquierdo es $1+\xi(x-\mu)/(\beta\lambda_u^\xi)$; multiplicando todo por $\lambda_u^\xi$ queda $\lambda_u^\xi+\xi(x-\mu)/\beta=1+\xi(x-u)/\beta$, que se cumple si $\lambda_u^\xi-1=\xi(\mu-u)/\beta$. $\blacksquare$

∎

Con el ajuste sobre 10 000, la GEV implicada tiene $\xi=0{,}383$, $\mu=27\,631$ y $\sigma=12\,369$; el ajuste directo a los máximos daba 0,522, 28 009 y 10 347. La forma difiere menos que un error estándar de la estimación directa.

**La incertidumbre.** Dos formas de dar un intervalo. El **método delta** (*delta method*) linealiza: $\operatorname{Var}(\hat x_T)\approx\nabla x_T^\top\,\Sigma\,\nabla x_T$, con $\Sigma$ la matriz de covarianzas de $(\hat\xi,\hat\beta,\hat\lambda_u)$, y da $\hat x_T\pm1{,}96$ errores, simétrico. La **verosimilitud perfil** (*profile likelihood*) fija un valor candidato $q=x_T$, maximiza sobre el resto y conserva los $q$ cuyo máximo no cae más de $\chi^2_{1,\,0{,}95}/2=1{,}92$ (aquí con $\lambda_u$ fija en su estimación). Es asimétrico, como la incertidumbre.

> **Laboratorio interactivo: Nivel de retorno: elige el período y mira el nivel de siniestro y su banda de confianza crecer**
>
> Primero **apuesta** cuántas veces se ensancha la banda al pasar de 30 a 300 años; hasta entonces la gráfica llega solo a $T=30$. Después mueve $T$, cambia el umbral, compara la banda por perfil con la del método delta y revela la curva verdadera.
>
> Con solo 30 años de datos, la gráfica llega hasta T = 30 mientras no apuestes.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#16-lab-4

La tabla resume, con $u=10\,000$, lo que acabas de mover.

| $T$ | estimación | verdad | perfil 95 % | delta 95 % |
|---|---|---|---|---|
| 10 | 73 373 | 81 562 | 55 144–114 273 | 47 227–99 520 |
| 50 | 139 958 | 159 784 | 87 707–290 594 | 57 983–221 933 |
| 100 | 183 980 | 212 434 | 105 699–435 846 | 56 342–311 618 |
| 200 | 241 405 | 281 906 | 126 667–654 460 | 46 919–435 892 |

A 200 años el perfil va de la mitad de la estimación a casi el triple. La verdad está dentro en todos, pero esa banda no permite fijar un capital con precisión. La curva GEV de los máximos da 323 301 a 200 años, y la verdad es 281 906.

*Diagrama: **Curva de niveles de retorno.** Estimación POT con banda perfil, GEV, verdad y los 30 máximos observados.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#16-diagrama-8))

### Práctica (en la terminal): Ajusta en R con `evd::fpot` una Pareto generalizada a los siniestros daneses de incendio y calcula el nivel de retorno a 100 años

Los datos son `danishuni`, 2 167 incendios daneses de 1980 a 1990 (millones de coronas, a precios de 1985), que vienen dentro del paquete `fitdistrplus`, como en el cap. 5. Funciona en R instalado o en [webR](https://webr.r-wasm.org/latest/), sin instalar nada. Trabajas en la carpeta `riesgo` del [cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html); este guion no usa `tr.py`.

1. Si usas R instalado, instala los paquetes una vez.

```
Rscript -e "install.packages(c('evd','fitdistrplus'), repos='https://cloud.r-project.org')"
```

2. Guarda este guion como `retorno.R`. En webR, pégalo en el editor; antes instala con `webr::install(c("evd","fitdistrplus"))`.

```
# Cap. 16: Pareto generalizada a los incendios daneses y nivel de retorno a 100 años
library(evd)
library(fitdistrplus)                     # trae los datos danishuni
data(danishuni)
x <- danishuni$Loss                       # millones de coronas, a precios de 1985
anios <- length(unique(format(danishuni$Date, "%Y")))
npp <- length(x) / anios                  # incendios por año
cat("n =", length(x), " años =", anios, " por año =", round(npp, 2), " máximo =", round(max(x), 1), "\n\n")

# ajuste en dos pasos: primero forma y escala, y desde ellas el nivel de retorno como parámetro
ajustar <- function(u) {
  op <- list(maxit = 20000, reltol = 1e-14)
  f <- fpot(x, threshold = u, npp = npp, method = "Nelder-Mead", control = op)
  k <- f$estimate[["shape"]]; s <- f$estimate[["scale"]]; lam <- f$nat / anios
  inicio <- u + s / k * ((lam * 100)^k - 1)                # nivel superado una vez cada 100 años
  g <- fpot(x, threshold = u, npp = npp, mper = 100, start = list(rlevel = inicio, shape = k),
            method = "Nelder-Mead", control = op)
  list(f = f, g = g)
}

umbrales <- c(5, 10, 15, 20, 30)
res <- NULL
for (u in umbrales) {
  a <- ajustar(u)
  res <- rbind(res, data.frame(umbral = u, excesos = a$f$nat,
    forma = a$f$estimate[["shape"]], ee_forma = a$f$std.err[["shape"]],
    escala = a$f$estimate[["scale"]],
    nivel100 = a$g$estimate[["rlevel"]], ee_nivel = a$g$std.err[["rlevel"]]))
}
print(format(res, digits = 4), row.names = FALSE)

# intervalo de verosimilitud perfil para el umbral de 10 millones
g <- ajustar(10)$g
p <- profile(g, which = "rlevel", conf = 0.999)
ic <- confint(p, "rlevel", level = 0.95)
cat("\numbral 10: nivel a 100 años =", round(g$estimate[["rlevel"]], 1),
    "  intervalo perfil 95 % = (", round(ic[1], 1), ";", round(ic[2], 1), ")\n")

png("retorno.png", width = 900, height = 450)
par(mfrow = c(1, 2))
# exceso medio contra el umbral
us <- seq(1, 40, by = 0.5)
e <- sapply(us, function(u) mean(x[x > u] - u))
plot(us, e, type = "l", xlab = "umbral u", ylab = "exceso medio", main = "Exceso medio")
# nivel de retorno a 100 años contra el umbral
plot(res$umbral, res$nivel100, pch = 16, type = "b", ylim = c(0, max(res$nivel100)),
     xlab = "umbral u", ylab = "nivel a 100 años", main = "Sensibilidad al umbral")
abline(h = max(x), lty = 2)    # el mayor incendio observado
dev.off()
```

3. Córrelo.

```
Rscript retorno.R
```

**Qué observar:** lo sensible que es al umbral. El nivel a 100 años sale 802, 429, 490, 746 y 746 millones de coronas con umbrales 5, 10, 15, 20 y 30, mientras la forma se mueve entre 0,50 y 0,68 y el mayor incendio en 11 años fue de 263. Con umbral 10, el intervalo perfil va de unos 177 a unos 2 100. Y una trampa del cálculo: si se pide el nivel de retorno sin valores de partida, el optimizador por defecto avisa `optimization may not have succeeded` y devuelve cifras equivocadas (281 en vez de 802 con umbral 5). Un aviso de convergencia no se ignora.

> **En la práctica.** El par POT + GPD es habitual para la cola de siniestros grandes en la tarificación de reaseguro no proporcional y en riesgo operacional. En R: `evd`, `extRemes` e `ismev`; en Python, `scipy.stats.genpareto` (su parámetro `c` **sí** es $\xi$, a diferencia de `genextreme`). Antes de extrapolar, pregunta siempre qué umbral se usó, cuántos excesos había y cuánto cambia el resultado al moverlo. El [capítulo 17](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html) usa la GPD como severidad de un evento catastrófico.

## Ejercicios

**Ejercicio 16.1** ★☆☆. Con $u=10\,000$, $\lambda_u=7{,}867$, $\xi=0{,}3835$ y $\beta=5\,608$, calcula el nivel de retorno a 50 años.

**Pista.** Usa [(16.2)](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#eq:tr16-retorno).

**Solución.** $\lambda_uT=393{,}35$ y $393{,}35^{0{,}3835}=9{,}89$. $x_{50}=10\,000+\frac{5\,608}{0{,}3835}(9{,}89-1)\approx140\,000$ (la tabla da 139 958).

**Ejercicio 16.2** ★☆☆. El gráfico de exceso medio de una muestra tiene pendiente 0,6 en la zona recta. ¿Qué forma implica? ¿Existe la varianza?

**Pista.** La pendiente es $\xi/(1-\xi)$.

**Solución.** $\xi=0{,}6/1{,}6=0{,}375$. Como $\xi<1/2$, la varianza existe; el tercer momento no, porque $\xi>1/3$.

**Ejercicio 16.3** ★★☆. Si los excesos sobre 10 000 son GPD con $\xi=0{,}4$ y $\beta=6\,000$, ¿cuál es la distribución de los excesos sobre 25 000 y cuál su media?

**Pista.** Usa [Teorema 16.5](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#tr16-estable) y [Proposición 16.7](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#tr16-emedio).

**Solución.** $\beta'=6\,000+0{,}4\cdot15\,000=12\,000$, forma 0,4. Media $12\,000/0{,}6=20\,000$.

**Ejercicio 16.4** ★★☆. Demuestra que si $Y$ es $H_{\xi,\beta}$ con $\xi>0$, entonces $\ln(1+\xi Y/\beta)$ es exponencial de media $\xi$. ¿Para qué sirve?

**Pista.** Calcula $P(\ln(1+\xi Y/\beta)>w)$.

**Solución.** Es $P(Y>\beta(e^w-1)/\xi)=(e^{w})^{-1/\xi}=e^{-w/\xi}$. Con $\tau=\xi/\beta$ fijo, los $W_i=\ln(1+\tau y_i)$ son exponenciales de media $\xi$, y por eso el máximo en $\xi$ es su promedio. También permite comprobar el ajuste con un gráfico cuantil-cuantil exponencial.

**Ejercicio 16.5** ★★☆. ¿Con qué probabilidad se supera **al menos una vez** el nivel de 100 años en los próximos 30 años, según el método de excesos?

**Pista.** El número de excedencias en 30 años es Poisson.

**Solución.** La media es $30/100=0{,}3$, así que la probabilidad es $1-e^{-0{,}3}=0{,}259$. Un evento «de 100 años» tiene una probabilidad nada despreciable de ocurrir en la vida de una póliza larga.

**Ejercicio 16.6** ★★☆. Demuestra que el nivel de retorno de la GEV y el de excesos coinciden para $T$ grande.

**Pista.** $y_T=-\ln(1-1/T)\approx1/T$; usa [Proposición 16.11](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#tr16-union).

**Solución.** Con $\mu,\sigma$ de [Proposición 16.11](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#tr16-union), el nivel GEV es $u+\frac\beta\xi(\lambda^\xi-1)+\frac{\beta\lambda^\xi}{\xi}(y_T^{-\xi}-1)=u+\frac\beta\xi\big((\lambda/y_T)^\xi-1\big)$. Como $y_T=1/T+O(1/T^2)$, $\lambda/y_T\approx\lambda T$ y se recupera [(16.2)](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html#eq:tr16-retorno).

**Ejercicio 16.7** ★★★. Demuestra que el estimador de Hill con muestra de una Pareto simple tiene distribución gamma, y halla el intervalo aproximado del 95 % para $\xi$ con $k=100$ y $\hat\xi=0{,}47$.

**Pista.** Suma de exponenciales independientes.

**Solución.** $\sum W_i$ es gamma de forma $k$ y escala $\xi$, así que $\hat\xi$ es gamma de forma $k$ y escala $\xi/k$: media $\xi$, varianza $\xi^2/k$. Por la normal, $0{,}47\pm1{,}96\cdot0{,}047$: de 0,38 a 0,56.

**Ejercicio 16.8** ★★★. Deduce el gradiente de $x_T$ respecto de $(\xi,\beta,\lambda_u)$ para el método delta.

**Pista.** Con $p=(\lambda_uT)^\xi$, $\partial p/\partial\xi=p\ln(\lambda_uT)$.

**Solución.** $\partial x_T/\partial\xi=-\frac{\beta}{\xi^2}(p-1)+\frac\beta\xi\,p\ln(\lambda_uT)$; $\partial x_T/\partial\beta=(p-1)/\xi$; $\partial x_T/\partial\lambda_u=\beta T^\xi\lambda_u^{\xi-1}$. Como $\hat\lambda_u=n_u/30$ con $n_u$ Poisson, $\operatorname{Var}(\hat\lambda_u)=\lambda_u/30$, y se toma independiente de $(\hat\xi,\hat\beta)$.

## Con la IA

### Prompt para la IA: Audita mi estimación de cola

```
Te paso el umbral que elegí, el número de excesos, la forma y la escala con sus errores, y el nivel de retorno que quiero informar. Antes de opinar, pregúntame qué gráficos miré. Después señala qué supuestos no he comprobado (independencia, estacionariedad, inflación, truncamiento), qué sensibilidad me falta y cómo redactarías el resultado con su incertidumbre. No inventes cifras.
```

## La idea clave

La cola no se extrapola con el ajuste del cuerpo. Se usan los máximos por bloques, con una GEV, o mejor todos los excesos sobre un umbral, con una Pareto generalizada, que el teorema de Pickands-Balkema-de Haan justifica. El umbral se elige por el exceso medio, la estabilidad de los parámetros y la sensibilidad del resultado. Hill es simple pero sesgado si la cola no es una potencia pura. Y el nivel de retorno de un período mayor que los datos se informa **con su intervalo**, que es ancho y asimétrico.

*Para extrapolar a la cola se modelan solo los excesos sobre un umbral alto.*

## Pruébate

### Pruébate

- **¿Qué distribución tienen, aproximadamente, los excesos sobre un umbral alto?**
  Respuesta: Una Pareto generalizada con la misma forma que la GEV de los máximos.
- **¿Qué forma tiene el exceso medio de una GPD?**
  Respuesta: Una recta, de pendiente $\xi/(1-\xi)$.
- **¿Qué pasa con $\xi$ y $\beta-\xi u$ si el modelo es correcto?**
  Respuesta: Permanecen constantes al subir el umbral.
- **¿Qué significa un período de retorno de 100 años?**
  Respuesta: Que el nivel se supera en promedio una vez cada 100 años, no que ocurra cada 100.
- **¿Por qué Hill se equivocó con $k=200$?**
  Respuesta: Porque la cola está desplazada y el estimador tiene sesgo que su error estándar no mide.
- **¿Qué intervalo conviene para un nivel de retorno?**
  Respuesta: El de verosimilitud perfil, que es asimétrico.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la desagrupación (*declustering*) y por qué hace falta antes de ajustar excesos de una serie diaria?
   Pista: busca «declustering extreme values».
2. ¿Cómo se ajusta una GEV cuando la posición cambia con el tiempo o con el clima?
   Pista: busca «non-stationary extreme value model».
3. ¿Qué es el estimador de momentos de Dekkers, Einmahl y de Haan y en qué mejora a Hill?
   Pista: busca «moment estimator extreme value index».
4. ¿Qué son los momentos ponderados por probabilidad y por qué se usan con muestras pequeñas?
   Pista: busca «probability weighted moments GEV».

## Para saber más

### Para saber más

- [Teorema de Pickands-Balkema-de Haan (Wikipedia)](https://en.wikipedia.org/wiki/Pickands%E2%80%93Balkema%E2%80%93De_Haan_theorem) · enunciado y artículos originales, en inglés
- [Distribución de Pareto generalizada (Wikipedia)](https://en.wikipedia.org/wiki/Generalized_Pareto_distribution) · parametrización y momentos, en inglés
- [SciPy: genpareto](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.genpareto.html) · la parametrización que usa Python
- [evd: paquete de R](https://cran.r-project.org/web/packages/evd/index.html) · fpot, fgev y sus perfiles
- [extRemes: paquete de R](https://cran.r-project.org/web/packages/extRemes/index.html) · ajuste de extremos con covariables
- [Período de retorno (Wikipedia)](https://en.wikipedia.org/wiki/Return_period) · definición y confusiones habituales, en inglés

---

# Modelos de catástrofes: curvas de excedencia, PML y bonos catastróficos

*Una tormenta no daña una vivienda: daña muchas a la vez. En la cartera de hogar en la costa de Mutual Ejemplo, 300 viviendas, la pérdida media es de 28 571 dólares al año, pero una vez cada 100 años un solo evento cuesta al menos 297 169 y el total del año supera los 330 000. El capítulo arma el catálogo de eventos, deduce las curvas de excedencia por ocurrencia y agregada, define el período de retorno y la pérdida máxima probable (PML, *probable maximum loss*), pone precio a una capa de reaseguro por evento y explica qué compra quien emite un bono catastrófico, y qué parte del riesgo le queda.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html.

El material de Matemática está en proceso de curado: puede tener errores.

Los modelos de los capítulos anteriores suponen que cada siniestro llega por su cuenta. La [teoría colectiva](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html) suma montos independientes, y la [ruina](https://aaramirez.github.io/mate-teoria-del-riesgo/13-modelo-de-cramer-lundberg.html) los deja llegar de uno en uno. Una catástrofe rompe ese supuesto: un mismo suceso causa cientos de siniestros en el mismo día. La salida es cambiar la unidad de cuenta: en lugar de la póliza, **el evento**.

**Observación 17.1** (El caso de Mutual Ejemplo). **Mutual Ejemplo** es una mutual ficticia y pequeña; **Belisario Montilla** es su actuario. Además de automóvil, asegura **300 viviendas en la costa** de 60 000 dólares cada una, 18 millones expuestos. Belisario modela los **eventos** (una tormenta con su marejada) como un proceso de Poisson de tasa $\lambda=0{,}5$ al año, y la pérdida de la cartera en cada evento, $X$, como una **Pareto generalizada** (GPD, *generalized Pareto distribution*) con forma $\xi=0{,}3$ y escala $\beta=40\,000$.

> **Imagínalo así.** Una cosecha y una granizada. Si cada agricultor perdiera un saco por su lado, el granero casi no lo notaría: unos pierden hoy, otros mañana, y el total del año es parecido siempre. Una granizada hace que todos pierdan la misma tarde. El promedio anual puede ser igual en los dos mundos; lo que cambia es la tarde en que hay que pagar todo junto.

## Por qué una catástrofe rompe la independencia: muchos siniestros por un solo evento

El motor de la diversificación es que la desviación de una suma de riesgos independientes crece como $\sqrt n$ mientras la media crece como $n$. Si los riesgos comparten una causa, ese motor se apaga.

**Proposición 17.2** (la varianza de una suma de riesgos correlacionados). Sean $X_1,\dots,X_n$ con la misma varianza $\sigma^2$ y correlación $\rho$ entre cada par. Entonces

$$
\operatorname{Var}\Bigl(\sum_{i=1}^n X_i\Bigr)=n\sigma^2\bigl[1+(n-1)\rho\bigr].\tag{17.1}
$$

**Demostración · [Proposición 17.2](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#tr17-correlacion).** La varianza de una suma es la suma de todas las covarianzas. Hay $n$ términos $\operatorname{Var}(X_i)=\sigma^2$ y $n(n-1)$ pares ordenados $i\ne j$ con $\operatorname{Cov}(X_i,X_j)=\rho\sigma^2$. Sumando, $n\sigma^2+n(n-1)\rho\sigma^2$. $\blacksquare$

∎

Con $\rho=0$ queda $n\sigma^2$. Con $\rho=0{,}1$ y $n=300$ la varianza se multiplica por $30{,}9$; la desviación, por $5{,}6$. Una correlación que parece pequeña no lo es cuando hay muchas pólizas. Y el segundo término, $n^2\rho\sigma^2$, no desaparece al agregar más viviendas: por casa, el riesgo tiene un piso $\rho\sigma^2$.

**Ejemplo 17.3** (las mismas 300 viviendas, con y sin evento). El caso da una pérdida esperada de $\lambda E[X]=0{,}5\cdot 57\,142{,}86=28\,571{,}43$ al año. Si cada vivienda tuviera por separado un siniestro total con probabilidad $q=28\,571/18\,000\,000=0{,}00159$, la media sería la misma y la desviación $\sqrt{300\,q(1-q)}\cdot60\,000=41\,371$. Con los eventos, la desviación es 75 593. Y la probabilidad de pagar más de 300 000 en un año pasa de $1{,}0\cdot10^{-5}$ a $0{,}0124$: más de mil veces.

*Diagrama: **La misma media, otro riesgo.** A la izquierda, daños independientes dispersos; a la derecha, un evento que golpea a un vecindario entero. La media anual es igual; la desviación casi se duplica.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#17-diagrama-1))

En una aseguradora de automóvil la dependencia más común es un factor compartido (un invierno lluvioso), que el [capítulo 7](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html) trata con una frecuencia mezclada. En una catástrofe la dependencia es extrema: el factor compartido decide casi todo.

## El catálogo de eventos: frecuencia de Poisson y severidad por evento a partir de peligro, vulnerabilidad y exposición

Un **modelo de catástrofes** (*catastrophe model*) no estima la pérdida de la cartera a partir de sus propios siniestros pasados, porque las catástrofes son pocas y la cartera cambia. Construye un **catálogo de eventos** (*event set*): una lista de eventos posibles, cada uno con su tasa anual, y para cada uno calcula la pérdida de la cartera actual. Se arma en cuatro piezas:

1. **Peligro** (*hazard*): qué eventos pueden ocurrir, con qué tasa y con qué intensidad en cada lugar (viento, altura del agua, aceleración del suelo).
2. **Exposición** (*exposure*): qué está asegurado y dónde: direcciones, valores, tipo de construcción.
3. **Vulnerabilidad** (*vulnerability*): qué porcentaje del valor se daña según la intensidad y la construcción.
4. **Módulo financiero**: deducibles, límites y capas de reaseguro sobre los daños.

*Diagrama: **Del catálogo de eventos a la curva de excedencia.** Peligro, exposición y vulnerabilidad dan el daño; el módulo financiero, la pérdida asegurada; la tabla de eventos, las curvas.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#17-diagrama-2))

Por ejemplo, un evento que dañe 40 de las 300 viviendas con un daño medio del 10 % del valor cuesta $40\cdot0{,}10\cdot60\,000=240\,000$ dólares. El catálogo repite ese cálculo para cada evento posible.

La frecuencia se modela como [Poisson](https://aaramirez.github.io/mate-teoria-del-riesgo/06-distribuciones-de-frecuencia.html): en un año ocurren $N\sim$ Poisson($\lambda$) eventos, con $\lambda=\sum_k\lambda_k$ la suma de las tasas del catálogo, y la pérdida de cada evento es un sorteo de $F$, donde $\bar F(x)=\sum_{\ell_k>x}\lambda_k/\lambda$. Así el total del año, $S=X_1+\dots+X_N$, es una [Poisson compuesta](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html).

**Observación 17.4** (Una severidad ajustada en lugar de un catálogo). Aquí no se simulan vientos ni casas: el catálogo se resume en su resultado, la distribución de la pérdida por evento, y se toma la Pareto generalizada del caso, $\bar F(x)=(1+\xi x/\beta)^{-1/\xi}$. Es la forma que el [capítulo 16](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html) justifica para los excesos grandes. Los modelos comerciales se estudian en [Ciencia de datos actuariales](https://aaramirez.github.io/actuaria/temario.html). Ojo: la GPD no tiene techo, y la cartera sí (18 millones). La probabilidad de que un evento supere los 18 millones es $7{,}7\cdot10^{-8}$, así que el error no importa aquí, pero en una cartera de cola más pesada habría que truncar.

## La tabla de pérdidas por evento y las curvas de excedencia de ocurrencia (OEP) y agregada (AEP)

La salida de un modelo es una **tabla de pérdidas por evento** (ELT, *event loss table*): para cada evento, su tasa $\lambda_k$ y su pérdida $\ell_k$. Al resumir la GPD del caso en ocho tramos queda así (la tasa es $\lambda$ por la probabilidad del tramo y la pérdida, la media dentro de él):

| tramo de pérdida (miles) | tasa al año | pérdida media | evento, una vez cada… |
|---|---|---|---|
| 0 a 10 | 0,1071 | 4 739 | 9 años |
| 10 a 25 | 0,1109 | 16 962 | 9 años |
| 25 a 50 | 0,1090 | 36 182 | 9 años |
| 50 a 100 | 0,0956 | 70 696 | 10 años |
| 100 a 150 | 0,0369 | 121 521 | 27 años |
| 150 a 250 | 0,0257 | 189 281 | 39 años |
| 250 a 400 | 0,0099 | 307 495 | 101 años |
| más de 400 | 0,0049 | 628 571 | 203 años |

Los últimos tramos son raros y concentran buena parte del dinero. De aquí salen dos curvas.

**Definición 17.5** (curvas de excedencia). Sea $N$ el número de eventos del año, $X_i$ la pérdida del evento $i$, $M=\max(X_1,\dots,X_N)$ (con $M=0$ si $N=0$) y $S=X_1+\dots+X_N$.

- La curva **OEP** (*occurrence exceedance probability*, probabilidad de excedencia por ocurrencia) es $\mathrm{OEP}(x)=P(M>x)$: que **algún** evento del año cueste más de $x$.
- La curva **AEP** (*aggregate exceedance probability*, probabilidad de excedencia agregada) es $\mathrm{AEP}(x)=P(S>x)$: que el **total** del año supere $x$.

**Teorema 17.6** (la OEP con llegadas de Poisson). Si $N\sim$ Poisson($\lambda$) y las pérdidas $X_i$ son independientes, de distribución $F$, e independientes de $N$, entonces para todo $x\ge0$

$$
\mathrm{OEP}(x)=1-e^{-\lambda\,\bar F(x)}.\tag{17.2}
$$

**Demostración · [Teorema 17.6](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#tr17-oep).** El suceso $\{M\le x\}$ dice que los $N$ eventos cumplen $X_i\le x$; si $N=0$ se cumple siempre. Dado $N=n$, por independencia, $P(M\le x\mid N=n)=F(x)^n$. Por probabilidad total,

$$
P(M\le x)=\sum_{n=0}^\infty e^{-\lambda}\frac{\lambda^n}{n!}F(x)^n=e^{-\lambda}\sum_{n=0}^\infty\frac{(\lambda F(x))^n}{n!}=e^{-\lambda(1-F(x))}=e^{-\lambda\bar F(x)}.
$$

Y $\mathrm{OEP}(x)=1-P(M\le x)$. $\blacksquare$

∎

Hay otra lectura: cada evento supera $x$ con probabilidad $\bar F(x)$, así que los eventos que superan $x$ forman una Poisson de tasa $\lambda\bar F(x)$ (un **adelgazamiento**, *thinning*, del [proceso de Poisson](https://aaramirez.github.io/mate-procesos-estocasticos/04-poisson-compuesto-y-no-homogeneo.html)), y la OEP es la probabilidad de que haya al menos uno. En la tabla de eventos es $1-\exp\bigl(-\sum_{\ell_k>x}\lambda_k\bigr)$.

*Diagrama: **De la tabla a la curva.** La escalera se arma sumando las tasas de los eventos con pérdida mayor que $x$; los puntos sobre la curva exacta están en los bordes de los tramos, donde las dos fórmulas coinciden.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#17-diagrama-3))

La AEP no tiene fórmula cerrada: es la cola de una Poisson compuesta, que se calcula con la [recursión de Panjer](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html) (aquí, con la pérdida discretizada en pasos de 1 000). Pero se puede comparar con la OEP sin calcular nada.

**Proposición 17.7** (la AEP domina a la OEP). Para todo $x\ge0$, $\mathrm{AEP}(x)\ge\mathrm{OEP}(x)$.

**Demostración · [Proposición 17.7](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#tr17-aep-oep).** Las pérdidas son no negativas, de modo que la suma no es menor que ninguno de sus sumandos: $S\ge M$ en todos los escenarios (con $N=0$, ambos son 0). Entonces $\{M>x\}\subseteq\{S>x\}$, y de ahí $P(M>x)\le P(S>x)$. $\blacksquare$

∎

La diferencia, $P(S>x,\,M\le x)$, es la de los años en que varios eventos suman más de $x$ sin que ninguno llegue solo. Para colas pesadas como esta se cumple además $\mathrm{AEP}(x)\approx\lambda\bar F(x)\approx\mathrm{OEP}(x)$ cuando $x$ es muy grande: un solo evento explica el exceso (la [subexponencialidad](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html)). La cercanía llega despacio.

*Diagrama: **Doce años simulados.** La OEP mira la barra más alta de cada año; la AEP, el total. Solo se separan en los años con dos o más eventos.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#17-diagrama-4))

*Diagrama: **Las dos curvas del caso,** en escala logarítmica de probabilidad. La separación horizontal es lo que se paga de más por sumar los eventos del año.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#17-diagrama-5))

> **Laboratorio interactivo: Catálogo en vivo: mueve la tasa de eventos y la severidad y mira separarse las curvas OEP y AEP**
>
> Con el caso, a 100 años la OEP marca 297 169 y la AEP 330 000. Antes de mover la tasa, **apuesta**: si pasa de 0,5 a 3 eventos al año, ¿la diferencia entre las dos curvas crece o se achica en dólares? Cambia después ξ y β, y mira los veinte años simulados.
>
> AEP por la recursión de Panjer; OEP por la fórmula exacta. El caso: λ = 0,5, ξ = 0,3, β = 40 000.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#17-lab-1

### Práctica (en la terminal): Simula en NumPy un catálogo de 10 000 años con eventos Poisson y severidades de Pareto generalizada y construye las curvas OEP y AEP

Trabajas en la carpeta `riesgo` del [cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html), con su entorno virtual activado.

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

1. Guarda este programa como `curvas.py`. Simula dos tasas de eventos: la del caso (0,5) y seis veces más (3).

```
"""Cap. 17: curvas OEP y AEP de la cartera de hogar por simulación. Uso: python curvas.py (escribe curvas.png)"""
import matplotlib.pyplot as plt
import numpy as np

import tr

ANIOS = 10_000
rng = np.random.default_rng(2026)

def catalogo(tasa):
    """Para cada año simulado, el mayor evento (OEP) y el total (AEP)."""
    n = rng.poisson(tasa, ANIOS)                       # eventos de cada año
    x = tr.CAT.ppf(rng.random(n.sum()))                # pérdida de cada evento
    anio = np.repeat(np.arange(ANIOS), n)              # a qué año pertenece
    maximo = np.zeros(ANIOS)
    np.maximum.at(maximo, anio, x)
    total = np.bincount(anio, x, minlength=ANIOS)
    return maximo, total

plt.figure(figsize=(9, 5))
for tasa, color in ((0.5, "C0"), (3.0, "C3")):
    maximo, total = catalogo(tasa)
    print(f"tasa {tasa}: pérdida anual promedio {total.mean():,.0f}  (teórica {tasa * tr.CAT.mean():,.0f})")
    print("   T     OEP exacta   OEP simulada   AEP simulada   AEP - OEP")
    for T in (10, 100, 250):
        exacta = tr.CAT.isf(-np.log(1 - 1 / T) / tasa)
        o, a = np.quantile(maximo, 1 - 1 / T), np.quantile(total, 1 - 1 / T)
        print(f"{T:4d}   {exacta:12,.0f}   {o:12,.0f}   {a:12,.0f}   {a - o:9,.0f}")
    p = np.arange(ANIOS, 0, -1) / ANIOS                # probabilidad de excedencia
    plt.semilogy(np.sort(maximo), p, color, label=f"OEP, tasa {tasa}")
    plt.semilogy(np.sort(total), p, color + "--", label=f"AEP, tasa {tasa}")

plt.xlim(0, 1_200_000)
plt.ylim(1e-3, 1)
plt.xlabel("pérdida del año")
plt.ylabel("probabilidad de superarla")
plt.legend()
plt.savefig("curvas.png", dpi=120)
plt.show()
```

2. Córrelo.

```
# Windows
python curvas.py

# macOS y Linux
python3 curvas.py
```

**Qué observar:** que la AEP queda siempre por encima de la OEP: a 100 años, 321 679 frente a 285 263 con tasa 0,5 (36 416 más) y 820 253 frente a 573 415 con tasa 3 (246 838 más). La diferencia crece cuando los eventos son frecuentes. Que la OEP simulada no es la exacta: a 250 años da 404 327 en lugar de 433 886, porque en 10 000 años solo hay unos 40 que la superan. La cola se estima con muy pocos datos, incluso en una simulación.

## Período de retorno, pérdida máxima probable (PML) y pérdida anual promedio

**Definición 17.8** (período de retorno, PML y pérdida anual promedio). El **período de retorno** (*return period*) de una pérdida $x$ es $T(x)=1/\mathrm{OEP}(x)$, o $1/\mathrm{AEP}(x)$ si se habla del total. La **pérdida máxima probable** (PML, *probable maximum loss*) a $T$ años es el $x_T$ con $\mathrm{OEP}(x_T)=1/T$ (o el análogo agregado). La **pérdida anual promedio** (AAL, *average annual loss*) es $E[S]=\lambda E[X]$.

Un evento «de 100 años» no ocurre cada 100 años: tiene probabilidad $0{,}01$ **en cada año**. En 100 años seguidos hay una probabilidad de $1-0{,}99^{100}=63\,\%$ de verlo al menos una vez, y en 30 años, de 26 %. La PML no es una pérdida máxima: es un cuantil, el [VaR](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html) de la pérdida anual con nivel $1-1/T$, y puede superarse.

**Proposición 17.9** (el nivel de retorno de la GPD con Poisson). Si la pérdida por evento es GPD con $\xi\ne0$, escala $\beta$ y $\lambda>-\ln(1-1/T)$, el PML por ocurrencia a $T$ años es

$$
x_T=\frac{\beta}{\xi}\left[\left(\frac{\lambda}{-\ln(1-1/T)}\right)^{\xi}-1\right].\tag{17.3}
$$

**Demostración · [Proposición 17.9](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#tr17-nivel).** Por [Teorema 17.6](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#tr17-oep) hay que resolver $1-e^{-\lambda\bar F(x)}=1/T$, es decir, $\bar F(x)=-\ln(1-1/T)/\lambda$. Con $\bar F(x)=(1+\xi x/\beta)^{-1/\xi}$, elevando ambos lados a $-\xi$, $1+\xi x/\beta=\bigl(\lambda/(-\ln(1-1/T))\bigr)^{\xi}$. Despejando $x$ sale la fórmula. La condición sobre $\lambda$ asegura que el lado derecho de $\bar F$ sea menor que 1; si no, la probabilidad de algún evento en el año ya es menor que $1/T$ y el nivel es 0. $\blacksquare$

∎

| período $T$ | PML por ocurrencia (OEP) | PML agregada (AEP) |
|---|---|---|
| 10 años | 79 396 | 89 000 |
| 50 años | 215 813 | 242 000 |
| 100 años | 297 169 | 330 000 |
| 200 años | 397 077 | 434 000 |
| 250 años | 433 886 | 472 000 |

Las AEP salen de Panjer con malla de 1 000, por eso son múltiplos de 1 000. A $T=250$ la AEP supera en 9 % a la OEP; a $T=10$, en 12 %.

**Proposición 17.10** (el área bajo las curvas). $\displaystyle\int_0^\infty\mathrm{AEP}(x)\,dx=E[S]$ (la AAL) y $\displaystyle\int_0^\infty\mathrm{OEP}(x)\,dx=E[M]$.

**Demostración · [Proposición 17.10](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#tr17-aal).** Para una variable $Y\ge0$, $Y=\int_0^\infty\mathbf 1\{x<Y\}\,dx$. Como el integrando es no negativo, se intercambian la esperanza y la integral (Tonelli): $E[Y]=\int_0^\infty P(Y>x)\,dx$. Se aplica a $Y=S$ y a $Y=M$. Además $E[S]=E[N]\,E[X]$, la identidad de Wald del [capítulo 7](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html). $\blacksquare$

∎

En el caso, la AAL es 28 571 y el área bajo la OEP, 25 913. La diferencia es lo que aportan los segundos y terceros eventos del año. Con la AAL se calcula la **prima pura de catástrofe**; con la PML se decide cuánto capital y cuánto reaseguro comprar.

> **Laboratorio interactivo: Período de retorno: elige 100, 200 o 250 años y lee el PML en cada curva**
>
> **Apuesta antes**: de 100 a 1 000 años el período se multiplica por 10; ¿el PML por ocurrencia se multiplica por 10, por unas 5 veces o por menos de 3? Hasta que apuestes, las curvas llegan a 250 años. Elige el período con los botones o el deslizador y lee la probabilidad de ver el nivel al menos una vez en 30 y en 50 años.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#17-lab-2

Como $-\ln(1-1/T)\approx1/T$, el nivel crece como $(\lambda T)^\xi$: con $\xi=0{,}3$, multiplicar $T$ por 10 multiplica el nivel por algo más que $10^{0{,}3}=2$.

## Reaseguro de catástrofes: capas de exceso de pérdida por evento, reinstalaciones y su prima

El [exceso de pérdida por siniestro](https://aaramirez.github.io/mate-teoria-del-riesgo/11-reaseguro.html) no sirve contra una catástrofe: cada siniestro es pequeño y son muchos. El remedio es un **exceso de pérdida por evento** (*catastrophe excess of loss*, Cat XL): la retención y el límite se aplican a la suma de todos los siniestros del mismo evento.

Una **capa** $L$ en exceso de $M$ paga, por evento, $Y=\min\bigl((X-M)_+,L\bigr)$. La cartera de hogar compra $150\,000$ en exceso de $100\,000$. Su pérdida esperada por evento es

$$
E[Y]=\int_M^{M+L}\bar F(x)\,dx=10\,621{,}73,\tag{17.4}
$$

(la [capa entre deducible y límite](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html)), y al año, sin topes, $\lambda E[Y]=5\,310{,}87$. La capa se toca con probabilidad $1-e^{-\lambda\bar F(M)}=0{,}0745$ al año (una vez cada 13 años) y un solo evento la agota con $0{,}0147$ (una vez cada 68 años).

La reaseguradora no quiere pagar la capa infinitas veces en un año. El contrato fija el número de **reinstalaciones** (*reinstatements*) $k$: cada vez que la capa se consume, se repone, hasta $k$ veces, de modo que en el año se recupera a lo sumo $(k+1)L$. La reposición cuesta una **prima de reinstalación**, habitualmente en proporción al monto consumido: a razón del 100 % de la prima inicial $P$, se paga $P\cdot R/L$ por cada $R$ recuperados dentro de las $k$ primeras capas.

**Proposición 17.11** (la prima pura de una capa con reinstalaciones). Sea $S_L=Y_1+\dots+Y_N$ la suma de las pérdidas de capa del año, $R=\min(S_L,(k+1)L)$ lo recuperado y $\min(S_L,kL)$ lo que genera prima de reinstalación. Si la prima inicial $P$ iguala en media lo que la mutual paga con lo que recupera, entonces

$$
P=\frac{E\bigl[\min(S_L,(k+1)L)\bigr]}{1+E\bigl[\min(S_L,kL)\bigr]/L}.\tag{17.5}
$$

**Demostración · [Proposición 17.11](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#tr17-reinstalacion).** La mutual paga $P+P\min(S_L,kL)/L$ y recibe $R$. Igualando esperanzas, $P\bigl(1+E[\min(S_L,kL)]/L\bigr)=E[R]$, y se despeja $P$, porque el factor entre paréntesis es positivo. $\blacksquare$

∎

$S_L$ es una Poisson compuesta: se calcula con Panjer sobre la distribución de $Y$ discretizada. La **tasa en línea** (*rate on line*) es $P/L$.

| reinstalaciones $k$ | recobro esperado | prima inicial $P$ | tasa en línea | P(agotar el tope) |
|---|---|---|---|---|
| 0 | 5 236,09 | 5 236,09 | 3,49 % | 1,51 % |
| 1 | 5 310,22 | 5 131,11 | 3,42 % | 0,012 % |
| 2 | 5 310,85 | 5 129,27 | 3,42 % | menos de 0,001 % |

Con una reinstalación la cobertura es casi ilimitada: en el caso, dos eventos grandes en el mismo año son raros. Sin reinstalaciones se agota con probabilidad $0{,}0151$, algo más que la de que la agote un solo evento ($0{,}0147$), porque también dos medianos pueden sumar el límite. La prima de mercado incluye además gastos y el costo del capital de la reaseguradora.

*Diagrama: **Una reinstalación en un año con dos eventos.** El primero consume 120 000 de la capa y dispara una prima de reinstalación de 120/150 de $P$; el segundo la usa entera y quedan 30 000 de cobertura.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#17-diagrama-6))

> **Laboratorio interactivo: Capa por evento: fija prioridad, límite y reinstalaciones y mira la pérdida esperada de la capa y su prima**
>
> Arranca en la capa del caso, con una reinstalación y sin recargo: la prima inicial es 5 131,11. Baja $M$ a 50 000 y mira el precio; sube λ y mira cuándo las reinstalaciones empiezan a importar.
>
> Reinstalaciones al 100 % y a prorrata del monto recuperado. El caso: 150 000 en exceso de 100 000, una reinstalación, sin recargo.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#17-lab-3

## Bonos catastróficos: disparadores de indemnización, de índice y paramétricos, la pérdida esperada del inversionista y el riesgo de base

Un **bono catastrófico** (*catastrophe bond*, *cat bond*) traslada la cola al mercado de capitales. La aseguradora (la **patrocinadora**) acuerda con un **vehículo de propósito especial** que emite el bono; los inversionistas entregan el principal, que queda en una cuenta de garantía, y cobran un cupón. Si ocurre el **disparador** (*trigger*), el principal pasa a la patrocinadora; si no, vuelve a los inversionistas. Las primeras operaciones experimentales se hicieron a mediados de los noventa, después del huracán Andrew y del terremoto de Northridge.

*Diagrama: **El dinero del bono.** La garantía está ahí de antemano: la aseguradora no depende de la solvencia del inversionista.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#17-diagrama-7))

Hay varios tipos de disparador:

- **De indemnización** (*indemnity*): las pérdidas reales de la patrocinadora. Cubre lo que pierde, pero exige transparencia y el pago tarda lo que tarda la liquidación.
- **De índice de la industria** (*industry loss index*): las pérdidas de todo el mercado por el evento.
- **Paramétrico** (*parametric*): una medida física del peligro, como la velocidad del viento o la magnitud de un sismo, sin mirar los siniestros. Paga rápido, pero la medida puede no coincidir con el daño.

También hay disparadores de **pérdida modelada**, que corren el modelo con los datos del evento.

La diferencia entre lo que paga el disparador y lo que pierde la patrocinadora es el **riesgo de base** (*basis risk*).

**Proposición 17.12** (la pérdida esperada del inversionista). Sea un bono con disparador de indemnización que paga, por un evento, la fracción $\min\bigl((X-A)_+,E-A\bigr)/(E-A)$ del principal, con $A<E$. La fracción esperada por evento es

$$
\frac{1}{E-A}\int_A^E\bar F(x)\,dx .\tag{17.6}
$$

Si el disparador es todo o nada ($X>u$ pierde todo), la probabilidad anual de perder el principal es $1-e^{-\lambda\bar F(u)}$.

**Demostración · [Proposición 17.12](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#tr17-el).** La fracción por evento es $\bigl[(X\wedge E)-(X\wedge A)\bigr]/(E-A)$. Como $E[X\wedge d]=\int_0^d\bar F$, la esperanza de la diferencia es $\int_A^E\bar F$. Para el segundo caso, basta [Teorema 17.6](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#tr17-oep): perder el principal es el suceso $\{M>u\}$. $\blacksquare$

∎

En el caso, con un bono de todo o nada en $u=250\,000$ (el techo de la capa de reaseguro), la probabilidad anual de perder el principal es $1{,}47\,\%$. Con uno proporcional entre 250 000 y 400 000, la fracción esperada anual es cercana a $\lambda\cdot0{,}0087\approx 0{,}87\,\%$ del principal (ignora que no se puede perder más de una vez). El cupón debe superar esa pérdida esperada y pagar además el riesgo.

Para medir el riesgo de base, Belisario supone, **como hipótesis pedagógica**, que el disparador estima la pérdida con un error multiplicativo, $\hat X=X\,e^{\sigma Z-\sigma^2/2}$, con $Z$ normal estándar independiente de $X$, de media 1: $\sigma=0{,}25$ para un índice de mercado y $\sigma=0{,}5$ para uno paramétrico. El bono de $u=250\,000$ paga si $\hat X>u$.

| disparador | P anual de perder el principal | paga sin pérdida (al año) | pérdida sin pago (al año) |
|---|---|---|---|
| indemnización | 1,47 % | 0 | 0 |
| índice de mercado, σ = 0,25 | 1,55 % | 0,36 % | 0,28 % |
| paramétrico, σ = 0,5 | 1,74 % | 0,77 % | 0,49 % |

Con el paramétrico, de los eventos que superan 250 000 la mutual no cobra en uno de cada tres (33,4 %), y el 44 % de los pagos llegan sin que la pérdida haya pasado el umbral. Pagar más a menudo (1,74 % frente a 1,47 %) no compensa: paga en los años equivocados.

*Diagrama: **El riesgo de base dibujado.** Cada punto es un evento. Los dos cuadrantes cruzados son los dos errores: pérdida sin pago y pago sin pérdida.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#17-diagrama-8))

> **Laboratorio interactivo: Bono catastrófico: elige el disparador y el umbral y mira la probabilidad de que el inversionista pierda el principal**
>
> Con un umbral de 250 000 y disparador de indemnización, la probabilidad es 1,47 % al año. **Apuesta antes**: con el umbral en 150 000, ¿en qué tramo cae? Elige el tramo y pulsa «Revelar»; después compara los tres disparadores.
>
> Disparador binario: si un evento supera el umbral según el disparador, el inversionista pierde todo el principal. λ = 0,5 eventos al año.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#17-lab-4

> **Laboratorio interactivo: Riesgo de base: compara el pago de un disparador paramétrico con la pérdida real de la cartera de hogar en eventos simulados con semilla**
>
> Cada punto compara la pérdida real con la estimada. Lleva σ a 0 y los errores desaparecen; súbelo a 1 y cuenta los pagos que llegan sin pérdida.
>
> 4 000 eventos simulados (unos 8 000 años con λ = 0,5). La estimación paramétrica es la pérdida real por un factor lognormal de media 1.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#17-lab-5

## Incertidumbre primaria y secundaria: la cola del propio modelo

Un PML de 433 886 parece un número exacto. No lo es, y hay varias capas de duda:

- **Incertidumbre primaria** (*primary uncertainty*): qué eventos ocurrirán y cuántos. Es la que describen las curvas.
- **Incertidumbre secundaria** (*secondary uncertainty*): dado el evento, cuánto daño causa. Dos tormentas de igual intensidad no dañan igual.
- **Incertidumbre del modelo y de sus parámetros**: si $\xi$, $\beta$ o $\lambda$ son los correctos, o si el catálogo olvida un peligro (la marejada que no se modeló).

La secundaria se ve así: si el modelo diera solo la pérdida **media** de cada evento (la GPD del caso) y la pérdida real fuera $X\cdot W$, con $W$ lognormal de media 1 y $\sigma=0{,}5$, el PML de 100 años pasaría de 297 169 a 331 347 y el de 250 años de 433 886 a 503 399. Usar solo medias **subestima la cola**.

La tercera es la más grande. A 250 años:

| parámetro | valor bajo | caso | valor alto |
|---|---|---|---|
| forma $\xi$ (0,2; 0,3; 0,4) | 325 095 | 433 886 | 589 312 |
| escala $\beta$ (30 000; 40 000; 50 000) | 325 414 | 433 886 | 542 357 |
| tasa $\lambda$ (0,3; 0,5; 0,7) | 353 294 | 433 886 | 494 131 |

El [capítulo 16](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html) muestra que $\xi$ se estima con bandas anchas. Con pocos eventos en la historia, una diferencia de $0{,}1$ no se puede descartar.

*Diagrama: **La cola del propio modelo.** El abanico es la PML al variar $\xi$ entre 0,2 y 0,4: se abre justo en los períodos largos, que son los que deciden el capital.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#17-diagrama-9))

> **En la práctica.** En el mercado, los modelos de catástrofes los construyen empresas especializadas, como Verisk y Moody's RMS, y hay una plataforma abierta, [Oasis LMF](https://oasislmf.org/) (*Loss Modelling Framework*), que ejecuta modelos con un formato común. Las aseguradoras los usan para fijar la retención, comprar capas y calcular capital. Cuando dos modelos dan PML muy distintos para la misma cartera, la diferencia es la incertidumbre que ninguna curva sola muestra.

## Ejercicios

**Ejercicio 17.1** ★☆☆. Calcula la pérdida media por evento y la AAL del caso. ¿Cuál es la probabilidad de un año sin ningún evento?

**Pista.** La media de la GPD es $\beta/(1-\xi)$ y la de la Poisson, $\lambda$.

**Solución.** $E[X]=40\,000/0{,}7=57\,142{,}86$; AAL $=0{,}5\cdot57\,142{,}86=28\,571{,}43$; $P(N=0)=e^{-0{,}5}=0{,}6065$.

**Ejercicio 17.2** ★☆☆. Con $\bar F(100\,000)=0{,}15484$, halla la probabilidad anual de que un evento supere 100 000 y su período de retorno.

**Pista.** Usa [Teorema 17.6](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#tr17-oep).

**Solución.** $1-e^{-0{,}5\cdot0{,}15484}=0{,}0745$; $T=1/0{,}0745=13{,}4$ años.

**Ejercicio 17.3** ★★☆. Demuestra que la probabilidad de ver al menos una vez un nivel de período de retorno $T$ en $T$ años independientes tiende a $1-e^{-1}$ cuando $T\to\infty$.

**Pista.** Es $1-(1-1/T)^T$.

**Solución.** En $T$ años independientes la probabilidad de no verlo es $(1-1/T)^T\to e^{-1}$, así que la de verlo tiende a $1-e^{-1}=0{,}632$. Para $T=100$ es 0,634.

**Ejercicio 17.4** ★★☆. Calcula el PML por ocurrencia a 500 años con [(17.3)](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#eq:tr17-nivel) y compáralo con el de 100 años.

**Pista.** $-\ln(1-1/500)=0{,}002002$.

**Solución.** $\lambda/0{,}002002=249{,}75$; $249{,}75^{0{,}3}=5{,}24$; $x_{500}=133\,333\cdot4{,}24=565\,205$. Es 1,9 veces el de 100 años (297 169) con un período 5 veces mayor.

**Ejercicio 17.5** ★★☆. Demuestra que con pérdidas acotadas por $c$ la OEP es nula para $x\ge c$, pero la AEP puede no serlo.

**Pista.** Mira $\bar F(x)$ y piensa en dos eventos en el año.

**Solución.** Si $X\le c$, $\bar F(x)=0$ para $x\ge c$ y por [Teorema 17.6](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#tr17-oep) la OEP es 0. Pero $S$ puede ser $X_1+X_2>c$: con $P(X>c/2)>0$ y $P(N\ge2)>0$, $P(S>c)>0$. Por ejemplo, $X\equiv c$ y $N\ge2$ dan $S\ge 2c$.

**Ejercicio 17.6** ★★☆. La mutual compra la capa 150 000 en exceso de 100 000 sin reinstalaciones, a la prima pura de 5 236,09. ¿Por qué es menor que $\lambda E[Y]=5\,310{,}87$?

**Pista.** El contrato tiene un tope anual.

**Solución.** Sin reinstalaciones se recupera a lo sumo $L=150\,000$ en el año: $E[\min(S_L,L)]\le E[S_L]=\lambda E[Y]$, con desigualdad estricta porque $P(S_L>L)>0$. La diferencia, 74,78, es lo que la mutual retiene en los años en que dos o más eventos suman más que la capa.

**Ejercicio 17.7** ★★★. Demuestra que si $N\sim$ Poisson($\lambda$), el número de eventos con pérdida mayor que $x$ es Poisson de parámetro $\lambda\bar F(x)$, y deduce de ahí [Teorema 17.6](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html#tr17-oep).

**Pista.** Calcula la generatriz de probabilidades de $N_x=\sum_{i\le N}\mathbf 1\{X_i>x\}$.

**Solución.** Con $p=\bar F(x)$, $E[z^{N_x}]=E\bigl[(1-p+pz)^N\bigr]=e^{\lambda(1-p+pz-1)}=e^{\lambda p(z-1)}$: es Poisson($\lambda p$). Entonces $P(M>x)=P(N_x\ge1)=1-e^{-\lambda\bar F(x)}$.

**Ejercicio 17.8** ★★★. Demuestra que la AEP y la OEP son asintóticamente iguales si $F$ es subexponencial. Usa que entonces $P(S>x)\sim\lambda\bar F(x)$.

**Pista.** Desarrolla $1-e^{-t}$ para $t$ pequeño.

**Solución.** $\mathrm{OEP}(x)=1-e^{-\lambda\bar F(x)}=\lambda\bar F(x)\,(1+o(1))$, porque $(1-e^{-t})/t\to1$ cuando $t\to0$ y $\bar F(x)\to0$. Con $\mathrm{AEP}(x)\sim\lambda\bar F(x)$, el cociente tiende a 1.

## Con la IA

### Prompt para la IA: Interroga mi informe de PML

```
Te doy las cifras de un modelo de catástrofes (tasa de eventos, severidad por evento, PML a 100 y 250 años por ocurrencia y agregada, AAL). Haz de comité de riesgo: pregúntame de a una las cosas que no sé y deberían saberse antes de comprar reaseguro (incertidumbre secundaria, supuesto de Poisson, peligros no modelados, sensibilidad a la forma de la cola). No inventes cifras ni des por buena una que no te haya dado.
```

## La idea clave

Una catástrofe es un evento que causa muchos siniestros a la vez, así que la diversificación dentro de la cartera casi no ayuda. El modelo cambia la unidad: un catálogo de eventos con sus tasas y sus pérdidas. La OEP, $1-e^{-\lambda\bar F(x)}$, mira el peor evento del año; la AEP, el total, y siempre queda por encima. El PML es un cuantil de esas curvas y la AAL el área bajo la AEP. La capa por evento transfiere una franja de la cola, el bono catastrófico la lleva al mercado, y con un disparador que no mide la propia pérdida aparece el riesgo de base. Y todo descansa en un modelo cuya cola se conoce mal.

*Una curva de excedencia traduce un catálogo de catástrofes en la probabilidad anual de superar cada pérdida, y el PML es solo un punto de ella.*

## Pruébate

### Pruébate

- **¿Qué pérdida mira la OEP?**
  Respuesta: La del evento más grande del año.
- **¿Cuál es mayor, la AEP o la OEP, en el mismo $x$?**
  Respuesta: La AEP, porque la suma no es menor que el máximo.
- **¿Qué significa un evento de 250 años?**
  Respuesta: Que la probabilidad anual de superarlo es 0,4 %.
- **¿Qué es la AAL?**
  Respuesta: La pérdida anual promedio, $\lambda E[X]$.
- **¿Para qué sirve una reinstalación?**
  Respuesta: Para reponer la capa consumida y cubrir un evento posterior del año, a cambio de una prima adicional.
- **¿Qué es el riesgo de base?**
  Respuesta: La diferencia entre lo que paga el disparador y lo que pierde la patrocinadora.
- **¿Por qué usar solo la pérdida media de cada evento subestima la cola?**
  Respuesta: Porque ignora la dispersión del daño dado el evento.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la escala Saffir-Simpson y qué mide de un huracán?
   Pista: busca «Saffir-Simpson hurricane wind scale».
2. ¿Qué es una retrocesión y quién la compra?
   Pista: busca «retrocession reinsurance».
3. ¿Qué significa que los eventos lleguen en racimos y qué distribución de frecuencia se usa entonces?
   Pista: busca «temporal clustering of extratropical cyclones».
4. ¿Qué es un *sidecar* de reaseguro y en qué se diferencia de un bono catastrófico?
   Pista: busca «reinsurance sidecar».
5. ¿Qué es un seguro paramétrico para agricultores y en qué se parece a este disparador?
   Pista: busca «parametric crop insurance».

## Para saber más

### Para saber más

- [Modelado de catástrofes (Wikipedia)](https://en.wikipedia.org/wiki/Catastrophe_modeling) · peligro, vulnerabilidad, exposición y las curvas de excedencia, en inglés
- [Bono catastrófico (Wikipedia)](https://en.wikipedia.org/wiki/Catastrophe_bond) · estructura, disparadores y primeras operaciones, en inglés
- [Oasis LMF](https://oasislmf.org/) · la plataforma abierta de modelos de catástrofes
- [Reaseguro (Wikipedia)](https://en.wikipedia.org/wiki/Reinsurance) · tipos de contrato, entre ellos el exceso de pérdida por evento, en inglés
- [SciPy: genpareto](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.genpareto.html) · la Pareto generalizada que usa la práctica
- [Poisson compuesto y no homogéneo](https://aaramirez.github.io/mate-procesos-estocasticos/04-poisson-compuesto-y-no-homogeneo.html) · el adelgazamiento de un proceso de Poisson

---

# Métodos de medición de riesgo: valor en riesgo y pérdida máxima

*Mutual Ejemplo tiene 200 000 dólares invertidos en dos fondos. ¿Cuánto puede perder en un día? Con la misma historia de 1 000 días, un método responde 3 624 dólares al 99 %, otro 4 356 y un tercero alrededor de 4 100. El capítulo define el valor en riesgo como un cuantil, calcula el VaR por varianza-covarianza, por simulación histórica y por Monte Carlo, define la pérdida máxima sobre un conjunto de escenarios y muestra qué cambia al alargar el horizonte y qué preguntas no contesta ninguna de las dos cifras.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html.

El material de Matemática está en proceso de curado: puede tener errores.

Los capítulos anteriores construyeron distribuciones de pérdidas: la del total de siniestros, la del máximo, la de una catástrofe. Quien decide el capital no puede llevarse una curva entera: quiere **un número**. El número más usado en banca y en seguros es el **valor en riesgo**.

**Observación 18.1** (El caso de Mutual Ejemplo). **Mutual Ejemplo** es una mutual ficticia y pequeña de seguros de automóvil; **Belisario Montilla** es su actuario. Para respaldar sus reservas invierte **200 000 dólares**: el 60 % (120 000) en un fondo de acciones y el 40 % (80 000) en uno de bonos. Tiene 1 000 días de rendimientos diarios de ambos (datos simulados). La pérdida de un día es $L=-(120\,000\,r_A+80\,000\,r_B)$; una pérdida negativa es una ganancia.

> **Imagínalo así.** El nivel de un dique. No se construye para la mayor crecida imaginable, sino para una que se supera una vez cada cien años. El dique dice hasta dónde aguanta; no dice cuánta agua entra el año que la crecida lo supera.

## El valor en riesgo como cuantil de la pérdida

**Definición 18.2** (valor en riesgo). Sea $L$ la pérdida de un período (positiva si se pierde) y $F$ su distribución. El **valor en riesgo** (VaR, *value at risk*) de nivel $p\in(0,1)$ es el cuantil

$$
\operatorname{VaR}_p(L)=\inf\{x:\ P(L\le x)\ge p\}.\tag{18.1}
$$

Si $F$ es continua y estrictamente creciente, $\operatorname{VaR}_p=F^{-1}(p)$ y $P(L>\operatorname{VaR}_p)=1-p$. Con $p=0{,}99$ y horizonte de un día, el VaR es la pérdida que solo se supera en 1 de cada 100 días. Siempre van juntos tres datos: el monto, el **nivel** $p$ y el **horizonte**. «El VaR es 3 624» no dice nada sin los otros dos.

**Proposición 18.3** (propiedades del cuantil). Para todo nivel $p$: (a) si $L_1\le L_2$ siempre, $\operatorname{VaR}_p(L_1)\le\operatorname{VaR}_p(L_2)$; (b) para toda constante $c$, $\operatorname{VaR}_p(L+c)=\operatorname{VaR}_p(L)+c$; (c) para $\lambda>0$, $\operatorname{VaR}_p(\lambda L)=\lambda\operatorname{VaR}_p(L)$; (d) si $g$ es creciente y continua, $\operatorname{VaR}_p(g(L))=g(\operatorname{VaR}_p(L))$.

**Demostración · [Proposición 18.3](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#tr18-propiedades).** Sea $q=\operatorname{VaR}_p(L)$; por la continuidad por la derecha de $F$, el ínfimo se alcanza y $q$ es el menor $x$ con $P(L\le x)\ge p$. (a) Si $L_1\le L_2$, $P(L_1\le x)\ge P(L_2\le x)$, así que todo $x$ que sirve para $L_2$ sirve para $L_1$, y el menor para $L_1$ no es mayor. (b) y (c) son casos de (d) con $g(x)=x+c$ y $g(x)=\lambda x$. (d) Como $g$ es creciente, $L\le q$ implica $g(L)\le g(q)$, de donde $P(g(L)\le g(q))\ge p$. Si $y<g(q)$, el conjunto $\{x:g(x)\le y\}$ está contenido en $\{x<q\}$ y, por continuidad de $g$, es un intervalo cerrado a la izquierda de $q$, con un máximo $x_y<q$; entonces $P(g(L)\le y)=P(L\le x_y)<p$. Si el conjunto es vacío, la probabilidad es 0. Luego el menor valor que sirve es $g(q)$. $\blacksquare$

∎

El VaR mira **un punto** de la distribución. No mide qué tan grandes son las pérdidas que lo superan.

*Diagrama: **El VaR en el dibujo.** El 99 % de la probabilidad queda a la izquierda; el VaR es la frontera de la cola sombreada.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#18-diagrama-1))

**Ejemplo 18.4** (un siniestro, dos colas). Un siniestro de auto del hilo (gamma, media 1 500) tiene $\operatorname{VaR}_{0{,}99}=4\,978{,}76$. Con la [severidad Pareto II](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html) de la misma media ($\alpha=2{,}5$, escala 2 250), $\operatorname{VaR}_p=2\,250\,[(1-p)^{-1/2{,}5}-1]$, que da $11\,946{,}54$: 2,4 veces más. Al 99,9 % las cifras son 6 925 y 33 410: casi 5 veces.

La cola pesada también cambia el total del año. Con 50 siniestros esperados y severidad Pareto, el VaR al 99,5 % del total $S$ (por Panjer o la [transformada rápida de Fourier](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html)) es 172 100, mientras la aproximación normal da 141 922. Con la gamma la distancia era mucho menor: 111 200 frente a 108 461. Al 95 % con Pareto la normal (117 735) queda **por encima** del valor exacto (116 050): el error de la normal cambia de signo según el nivel.

> **Laboratorio interactivo: Mueve el nivel de confianza sobre una distribución de pérdidas y mira el VaR y la cola que deja fuera**
>
> Arranca en los 1 000 días del caso: a 99 % el VaR es 4 355,78 y, cuando se supera, la pérdida media es 6 176,91. Antes de cambiar la distribución, apuesta: en un siniestro Pareto, cuando la pérdida supera el VaR al 99 %, ¿cuánto más que el VaR se pierde en promedio: cerca de un 20 %, de un 40 % o más de un 70 %? Compáralo con el gamma y sube después a 99,9 %.
>
> El VaR deja fuera una fracción 1 − p de los casos y no dice cuán lejos llegan.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#18-lab-1

## VaR delta-normal y el método de varianza-covarianza

El método más rápido supone que los rendimientos de los factores de riesgo son normales y que la cartera responde de forma lineal. Si $w$ es el vector de montos expuestos a cada factor y $r$ el de rendimientos, $L=-w^\top r$. Cuando la cartera no es lineal (opciones, por ejemplo) se la aproxima por sus sensibilidades, las **deltas** (*delta*): $\Delta V\approx\delta^\top\Delta f$, y $\delta$ hace de $w$.

**Teorema 18.5** (VaR delta-normal). Si $r\sim N(\mu,\Sigma)$ y $L=-w^\top r$, entonces

$$
\operatorname{VaR}_p(L)=-w^\top\mu+z_p\sqrt{w^\top\Sigma w},\tag{18.2}
$$

donde $z_p=\Phi^{-1}(p)$.

**Demostración · [Teorema 18.5](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#tr18-delta-normal).** Una combinación lineal de un vector normal es normal: $L\sim N(m,s^2)$ con $m=-w^\top\mu$ y $s^2=w^\top\Sigma w$. Si $s>0$, $(L-m)/s\sim N(0,1)$ y, por [Proposición 18.3](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#tr18-propiedades)(b) y (c), $\operatorname{VaR}_p(L)=m+s\,\operatorname{VaR}_p(Z)=m+s\,z_p$. Si $s=0$, $L=m$ y la fórmula sigue valiendo. $\blacksquare$

∎

Para un horizonte corto la media diaria es muy pequeña frente a la desviación y se suele tomar $\mu=0$. En el caso, las desviaciones diarias son $1{,}2268\,\%$ (acciones) y $0{,}3544\,\%$ (bonos), la correlación $0{,}2141$, y los montos dan desviaciones en dólares de $1\,472$ y $283$:

$$
\sigma_L^2=1\,472{,}1^2+283{,}5^2+2(0{,}2141)(1\,472{,}1)(283{,}5),\qquad\sigma_L=1\,557{,}63 .
$$

Con $z_{0{,}99}=2{,}3263$, $\operatorname{VaR}_{0{,}99}=3\,623{,}59$. Usando la media observada (se perdieron 10,71 dólares al día en promedio) sube a $3\,634{,}30$.

*Diagrama: **Delta-normal paso a paso:** posiciones, volatilidades y correlación dan una sola desviación, y el cuantil es un múltiplo de ella.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#18-diagrama-3))

El VaR por separado de cada fondo es 3 424,66 (acciones) y 659,47 (bonos): suman 4 084, más que los 3 624 de la cartera. Con normales, $\sigma_{a+b}\le\sigma_a+\sigma_b$ (la correlación no pasa de 1), así que el VaR delta-normal nunca penaliza diversificar. Eso **no** vale en general: el [capítulo 19](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html) da un VaR que sí lo hace. El reparto del VaR entre posiciones, con 3 370,11 para las acciones y 253,48 para los bonos (suman 3 623,59), es la asignación de Euler, que estudia la [Matemática del riesgo financiero](https://aaramirez.github.io/mate-riesgo-financiero/temario.html).

> **Laboratorio interactivo: Delta-normal paso a paso: pesos, volatilidades y correlaciones se combinan en la varianza de la cartera y en el VaR**
>
> Arranca en el caso (VaR 3 623,59). **Apuesta antes**: con correlación −1, ¿con qué peso en acciones el VaR casi desaparece? Mueve el peso de las acciones y la correlación y mira la tabla de pasos.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#18-lab-2

## Simulación histórica

La **simulación histórica** (*historical simulation*) no supone ninguna forma: aplica a la cartera de hoy los rendimientos de cada día pasado, obtiene 1 000 pérdidas posibles y lee su cuantil. Los días quedan juntos, así que la correlación y las colas vienen incluidas.

En el caso, el VaR al 99 % es $4\,355{,}78$ (la interpolación lineal entre la 10.ª y la 11.ª mayor pérdida), un 20 % más que el normal. La razón está en las colas: la curtosis en exceso de las pérdidas es 3,17 (una normal tiene 0). La peor pérdida fue 8 240, más de cinco desviaciones.

| nivel | histórico | delta-normal |
|---|---|---|
| 95 % | 2 534,74 | 2 562,07 |
| 97,5 % | 3 210,69 | 3 052,90 |
| 99 % | 4 355,78 | 3 623,59 |
| 99,5 % | 5 569,18 | 4 012,19 |
| 99,9 % | 7 791,61 | 4 813,44 |

*Diagrama: **Los datos contra dos modelos.** La normal no alcanza el pico del centro ni los días extremos; una t de Student con 4,25 grados de libertad sigue mejor ambos.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#18-diagrama-5))

El precio del método es la **falta de datos**: a 99 % hay solo 10 observaciones por encima. ¿Cuánto puede equivocarse? Las observaciones ordenadas dan un intervalo sin suponer distribución.

**Proposición 18.6** (intervalo para un cuantil con estadísticos de orden). Sean $L_{(1)}\le\dots\le L_{(n)}$ las pérdidas ordenadas de una muestra independiente de una distribución continua y $q_p$ su cuantil. Entonces $P(L_{(k)}\le q_p)=P(B\ge k)$, con $B\sim$ Binomial($n,p$), y

$$
P\bigl(L_{(j)}\le q_p<L_{(k)}\bigr)=P(j\le B<k).\tag{18.3}
$$

**Demostración · [Proposición 18.6](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#tr18-orden).** El $k$-ésimo menor es $\le q_p$ exactamente cuando al menos $k$ observaciones son $\le q_p$. Cada una cae ahí con probabilidad $F(q_p)=p$, de forma independiente: su número $B$ es Binomial($n,p$). La segunda igualdad resta las dos probabilidades. $\blacksquare$

∎

Con $n=1\,000$ y $p=0{,}99$, $P(984\le B<996)=0{,}945$: el cuantil verdadero está entre la 984.ª y la 996.ª pérdida ordenada, es decir, entre $3\,695$ y $6\,401$. La cifra «4 355,78» tiene esa incertidumbre, y supone además que los días son independientes, lo que en los mercados reales se rompe: la volatilidad llega en rachas.

*Diagrama: **Las 25 peores pérdidas** y la banda del intervalo. El VaR histórico es un punto entre dos barras, y la banda es ancha.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#18-diagrama-6))

## Simulación estocástica (Monte Carlo)

La **simulación de Monte Carlo** elige un **modelo** para los factores, sortea muchos escenarios, calcula la pérdida de cada uno y lee el cuantil. Sirve cuando no hay fórmula: carteras no lineales, horizontes con decisiones intermedias o distribuciones que no son normales.

Belisario ajusta una t de Student a las pérdidas (4,25 grados de libertad) y simula los dos rendimientos como una **t bivariada** con la misma matriz de covarianzas de los datos: $r=Y/\sqrt{W/\nu}$, con $Y\sim N(0,\Sigma(\nu-2)/\nu)$ y $W\sim\chi^2_\nu$ independiente. El factor $(\nu-2)/\nu$ hace que la covarianza de $r$ sea $\Sigma$. Como la t bivariada es **elíptica**, la pérdida también es una t escalada y el cuantil exacto del modelo es $4\,111{,}55$. Con 1 000 simulaciones (NumPy, semilla 2026) se obtiene 4 249; con 10 000, 4 037; con 100 000, 4 099; con un millón, 4 107.

El error de muestreo del cuantil es aproximadamente $\sqrt{p(1-p)/N}\,/f(q_p)$, con $f$ la densidad en el cuantil (se cita; es el teorema central del límite para cuantiles). Para dividir el error por 10 hay que multiplicar $N$ por 100. El error de **modelo** no se arregla con más simulaciones.

Una t ajustada directamente a las pérdidas, sin fijar la covarianza, da 4 166,83. Son dos cifras para el mismo modelo «t», 4 112 y 4 167, frente a los 4 356 del histórico.

*Diagrama: **Convergencia.** Doce series con semillas distintas: con pocas simulaciones el VaR oscila miles de dólares; con 100 000, decenas.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#18-diagrama-7))

*Diagrama: **Los tres métodos del VaR** lado a lado: difieren en de dónde sale la distribución de la pérdida.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#18-diagrama-2))

> **Laboratorio interactivo: Una cartera con colas pesadas: compara el VaR normal, el histórico y el de Monte Carlo**
>
> El VaR normal es 3 623,59 y el histórico 4 355,78. **Apuesta antes**: si bajas los grados de libertad de 4,25 a 2,5 (colas más pesadas, misma covarianza), ¿el VaR del Monte Carlo sube o baja al 99 %? ¿Y al 99,9 %? Compruébalo con los dos deslizadores. Sube después los grados de libertad hasta 40 y mira acercarse a la normal.
>
> La t bivariada usa la misma matriz de covarianzas que los datos. Escala logarítmica: así se ve la cola.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#18-lab-3

Colas más pesadas no suben el VaR a todos los niveles. Como la covarianza queda fija, al bajar $\nu$ la escala de la t, proporcional a $\sqrt{(\nu-2)/\nu}$, se encoge. Al 99 % ese efecto gana y el cuantil exacto del modelo baja de 4 112 (con $\nu=4{,}25$) a 3 729 (con $\nu=2{,}5$); al 99,9 %, más adentro de la cola, gana la cola y sube de 7 659 a 9 628.

### Práctica (en la terminal): Calcula con NumPy y `pandas` el VaR al 99 % de una cartera de dos acciones con precios públicos por los tres métodos

Los precios son cierres diarios de Apple y Microsoft, del repositorio público de datos de ejemplo de [scikit-learn](https://github.com/scikit-learn/examples-data/tree/master/financial-data), sin registro. No están ajustados por divisiones de acciones, así que el guion usa solo de marzo de 2005 en adelante, después de la última. Trabajas en la carpeta `riesgo` del [cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html) (este guion no usa `tr.py`).

```
# Windows
cd $HOME\riesgo
.venv\Scripts\activate

# macOS y Linux
cd ~/riesgo
source .venv/bin/activate
```

1. Guarda este programa como `var_acciones.py`.

```
"""Cap. 18: VaR diario 99 % de una cartera de dos acciones por tres métodos. Uso: python var_acciones.py"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

BASE = "https://raw.githubusercontent.com/scikit-learn/examples-data/master/financial-data/"
MONTOS = np.array([100_000, 100_000])          # dólares en AAPL y en MSFT
NIVEL = 0.99

def precios(simbolo):
    """Precios de cierre, leídos una vez de la red y guardados junto al programa."""
    archivo = f"{simbolo}.csv"
    try:
        datos = pd.read_csv(archivo)
    except FileNotFoundError:
        datos = pd.read_csv(BASE + archivo)
        datos.to_csv(archivo, index=False)
    return datos.set_index("date")["close"]

p = pd.DataFrame({s: precios(s) for s in ("AAPL", "MSFT")})
# Los cierres no están ajustados por divisiones de acciones: se empieza después de la última de cada una.
p = p.loc["2005-03-01":"2007-12-31"]
r = p.pct_change().dropna()
perdida = -(r.values @ MONTOS)                  # pérdida diaria en dólares, con pesos fijos
print(f"{len(r)} días, del {r.index[0]} al {r.index[-1]}")
print("desviación diaria:", r.std().round(5).to_dict(), " correlación:", round(r.corr().iloc[0, 1], 3))

# 1) delta-normal: varianza-covarianza y media cero
cov = r.cov().values
sd = np.sqrt(MONTOS @ cov @ MONTOS)
normal = stats.norm.ppf(NIVEL) * sd

# 2) simulación histórica: el cuantil de las pérdidas observadas
historico = np.quantile(perdida, NIVEL)

# 3) Monte Carlo con t de Student bivariada (colas pesadas), con la misma covarianza
gl, _, _ = stats.t.fit(perdida)
rng = np.random.default_rng(2026)
n = 200_000
z = rng.multivariate_normal([0, 0], cov * (gl - 2) / gl, n)
x = z / np.sqrt(rng.chisquare(gl, n) / gl)[:, None]
monte_carlo = np.quantile(-(x @ MONTOS), NIVEL)

print(f"delta-normal   {normal:9,.0f}")
print(f"histórico      {historico:9,.0f}   (promedio de los peores: {perdida[perdida >= historico].mean():,.0f})")
print(f"Monte Carlo t  {monte_carlo:9,.0f}   (grados de libertad ajustados: {gl:.2f})")
print(f"peor día       {perdida.max():9,.0f}   el {r.index[perdida.argmax()]}")

plt.hist(perdida, bins=60, density=True, alpha=0.5)
u = np.linspace(perdida.min(), perdida.max(), 300)
plt.plot(u, stats.norm.pdf(u, 0, sd), label="normal")
for v, nombre, estilo in ((normal, "VaR normal", ":"), (historico, "VaR histórico", "-"), (monte_carlo, "VaR Monte Carlo", "--")):
    plt.axvline(v, linestyle=estilo, color="black", label=nombre)
plt.xlabel("pérdida del día (dólares)")
plt.ylabel("densidad")
plt.legend()
plt.savefig("var.png", dpi=120)
plt.show()
```

2. Córrelo.

```
# Windows
python var_acciones.py

# macOS y Linux
python3 var_acciones.py
```

**Qué observar:** el VaR es 7 057 (delta-normal), 7 967 (histórico) y 7 688 (Monte Carlo con t de 6,82 grados de libertad). El **histórico** es el más alto y el normal el más bajo: los días de pérdidas fuertes son más frecuentes de lo que dice una normal con la misma desviación (el peor, 10 009, fue el 14 de abril de 2005). La t queda en medio porque copia las colas pesadas pero suaviza los días observados. Con otra ventana de fechas las tres cifras cambian: ninguna es «el» VaR.

## La pérdida máxima: definición y modelación

El VaR es un cuantil de la pérdida. Otra pregunta es: entre los escenarios que consideramos plausibles, ¿cuál es el peor?

**Definición 18.7** (pérdida máxima). Sea $A$ un conjunto de escenarios de los factores de riesgo (la **región de confianza**, *trust region*) con $P(r\in A)=p$. La **pérdida máxima** (PM, *maximum loss*) sobre $A$ es $\operatorname{PM}_A=\sup_{r\in A}L(r)$.

Es la idea de *Maximum Loss* de Studer y Lüthi. Lo que la distingue del VaR: es un máximo sobre escenarios, da el **escenario** que la produce y depende del conjunto elegido. No es la pérdida máxima probable (PML) de las [catástrofes](https://aaramirez.github.io/mate-teoria-del-riesgo/17-modelos-de-catastrofes.html), que es un cuantil. Con factores normales, la región natural es el elipsoide que contiene probabilidad $p$.

**Teorema 18.8** (pérdida máxima de una cartera lineal normal). Sea $r\sim N(0,\Sigma)$ con $\Sigma$ definida positiva, $L=-w^\top r$ con $w\ne0$ y $A=\{r: r^\top\Sigma^{-1}r\le c^2\}$, donde $c^2$ es el cuantil $p$ de una $\chi^2_d$ y $d$ el número de factores. Entonces $P(r\in A)=p$,

$$
\operatorname{PM}_A=c\sqrt{w^\top\Sigma w},\qquad r^\star=-\frac{c\,\Sigma w}{\sqrt{w^\top\Sigma w}}.\tag{18.4}
$$

**Demostración · [Teorema 18.8](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#tr18-pm-elipse).** Con $\Sigma=BB^\top$ y $r=Bz$, $z\sim N(0,I_d)$ y $r^\top\Sigma^{-1}r=z^\top z\sim\chi^2_d$, lo que da $P(r\in A)=p$. Ahora $L=-(B^\top w)^\top z$ con $\|z\|\le c$. Por Cauchy-Schwarz, $-(B^\top w)^\top z\le\|B^\top w\|\,\|z\|\le c\,\|B^\top w\|$, y $\|B^\top w\|^2=w^\top\Sigma w$. La igualdad se alcanza con $z^\star=-c\,B^\top w/\|B^\top w\|$, es decir, $r^\star=Bz^\star=-c\,\Sigma w/\sqrt{w^\top\Sigma w}$. $\blacksquare$

∎

En el caso, $d=2$ y $p=0{,}99$: $c=3{,}0349$, $\operatorname{PM}=3{,}0349\cdot1\,557{,}63=4\,727{,}18$. El escenario que la produce es un día de $-3{,}66\,\%$ en acciones y $-0{,}41\,\%$ en bonos. El VaR delta-normal, $2{,}3263\,\sigma_L=3\,623{,}59$, es un 23 % menor (dicho al revés, la PM es un 30 % mayor).

*Diagrama: **La elipse y el peor escenario.** La recta de pérdida igual al VaR corta la elipse; la pérdida máxima está en el punto donde la recta paralela más lejana la toca.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#18-diagrama-4))

**Corolario 18.9** (la pérdida máxima no baja del VaR). En las condiciones de [Teorema 18.8](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#tr18-pm-elipse) y para $p>1/2$, $c\ge z_p$: la PM es mayor o igual que el VaR delta-normal de nivel $p$, y $c$ crece con $d$.

**Demostración · [Corolario 18.9](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#tr18-pm-var).** Sea $Z$ normal estándar en $\mathbb R^d$ y $Z_1$ su primera coordenada. La bola $\{\|Z\|\le c\}$ está contenida en $\{Z_1\le c\}$, así que $p=P(\|Z\|\le c)\le\Phi(c)$, de donde $c\ge z_p$. Además, al agregar una coordenada, $\|Z\|^2$ solo puede crecer, de modo que su cuantil $p$ no disminuye. $\blacksquare$

∎

*Diagrama: **Más factores, región más grande.** El radio $c$ crece con la dimensión; el multiplicador del VaR no.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#18-diagrama-9))

Ese crecimiento es la crítica principal: con 50 factores $c=8{,}73$, así que la PM depende de cuántos factores se escriban, aunque la cartera solo dependa de uno.

## Comparación entre VaR y pérdida máxima, y su uso en situaciones financieras

|  | VaR | pérdida máxima |
|---|---|---|
| Qué es | un cuantil de $L$ | el peor $L$ sobre un conjunto |
| Depende de | la distribución de $L$ | el conjunto elegido $A$ |
| Da un escenario | no | sí |
| Con más factores sin exposición | no cambia | crece |
| Uso típico | límites, capital, reporte | pruebas de tensión, límites de escenario |

La cifra cambia con el **horizonte**. La regla más usada es la de la raíz cuadrada.

**Proposición 18.10** (regla de la raíz del tiempo). Si las pérdidas diarias $L_1,\dots,L_h$ son independientes, normales de media cero y varianza $\sigma^2$, entonces $\operatorname{VaR}_p(L_1+\dots+L_h)=\sqrt h\,\operatorname{VaR}_p(L_1)$.

**Demostración · [Proposición 18.10](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#tr18-raiz).** La suma es $N(0,h\sigma^2)$, de modo que su cuantil es $z_p\sigma\sqrt h$, y $z_p\sigma=\operatorname{VaR}_p(L_1)$. $\blacksquare$

∎

Con $h=10$ da $11\,458{,}80$. La regla falla si hay colas pesadas, autocorrelación o volatilidad en rachas; en los datos del caso, el cuantil histórico de las sumas de 10 días consecutivos (ventanas solapadas) es $11\,581$, frente a $13\,774$ que daría escalar el histórico de un día por $\sqrt{10}$.

Pero una cartera se puede liquidar, o romper un límite, **antes** del día $h$. Interesa el peor punto del recorrido.

**Proposición 18.11** (el peor punto del recorrido). Sean $X_1,\dots,X_h$ independientes y simétricas y $S_k=X_1+\dots+X_k$. Para todo $x$,

$$
P\Bigl(\max_{k\le h}S_k\ge x\Bigr)\le 2\,P(S_h\ge x).\tag{18.5}
$$

**Demostración · [Proposición 18.11](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#tr18-levy).** Sea $\tau$ el primer $k$ con $S_k\ge x$. El suceso $\{\tau=k\}$ depende solo de $X_1,\dots,X_k$, y $S_h-S_k$ depende solo de las posteriores; por simetría, $P(S_h-S_k\ge0)\ge1/2$. Si $\tau=k$ y $S_h-S_k\ge0$, entonces $S_h\ge S_k\ge x$. Los sucesos con distinto $k$ son disjuntos, así que

$$
P(S_h\ge x)\ge\sum_{k=1}^hP(\tau=k)\,P(S_h-S_k\ge0)\ge\tfrac12P(\tau\le h).
$$

$\blacksquare$

∎

Para pérdidas normales, igualando $2P(S_h\ge x)=1-p$ sale la cota $x=\Phi^{-1}\!\bigl(\tfrac{1+p}{2}\bigr)\sigma\sqrt h$ para el cuantil $p$ del recorrido: a 10 días, $12\,687{,}66$. Una simulación de un millón de recorridos de 10 días da 11 934: en tiempo discreto la cota es holgada. Es la versión del **principio de reflexión** del [paseo al azar](https://aaramirez.github.io/mate-procesos-estocasticos/02-paseo-al-azar.html).

> **Laboratorio interactivo: Pérdida máxima frente a VaR: míralas sobre la misma distribución y cómo cambian con el horizonte**
>
> Arranca en un día, 99 % y dos factores: VaR 3 623,59 y PM 4 727,18. **Apuesta antes**: el **peor día** es el cuantil $p$ de la mayor pérdida diaria dentro del horizonte; al pasar de 1 a 20 días, ¿se multiplica igual que el VaR? Responde con los botones para verlo. Sube el número de factores a 30 y mira qué cifra cambia.
>
> Modelo normal de media cero. El dibujo de la izquierda es siempre de un día y dos factores (los dos fondos).
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#18-lab-4

Y el **peor día** de los $h$ crece mucho menos: como los días son independientes, $P(\text{todos}\le x)=F(x)^h$ y su cuantil es $F^{-1}(p^{1/h})$, que a 10 días da $4\,811$. La pérdida máxima con el elipsoide de la suma de 10 días escala también con $\sqrt h$: $14\,949$.

| horizonte | VaR | recorrido (cota) | peor día | PM |
|---|---|---|---|---|
| 1 día | 3 624 | 4 012 | 3 624 | 4 727 |
| 5 días | 8 103 | 8 972 | 4 481 | 10 570 |
| 10 días | 11 459 | 12 688 | 4 811 | 14 949 |
| 20 días | 16 205 | 17 943 | 5 123 | 21 141 |

*Diagrama: **Cuatro preguntas sobre el mismo horizonte.** El VaR, el peor recorrido y la PM crecen como $\sqrt h$; el peor día aislado, casi nada.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#18-diagrama-8))

¿Para qué se usan? El VaR, para fijar **límites** a una mesa o a una cartera, para comparar riesgos en una misma unidad y para el capital: el capital de solvencia obligatorio de Solvencia II, el [SCR](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html) (*Solvency Capital Requirement*), es el VaR de los fondos propios al 99,5 % en un año ([artículo 101](https://www.legislation.gov.uk/eudr/2009/138/article/101)). La pérdida máxima y las **pruebas de tensión** (*stress tests*), para preguntar qué pasa en un escenario concreto, con nombre, aunque su probabilidad no se sepa. Ninguna de las dos dice cuánto se pierde **más allá**: de eso se ocupa el [*expected shortfall*](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html), el promedio de la cola.

> **En la práctica.** Los sistemas de riesgo de bancos y aseguradoras calculan el VaR cada día, con los tres métodos según la cartera, y lo comparan con lo que ocurrió (**validación retrospectiva**, *backtesting*): si las pérdidas superan el VaR mucho más del $1-p$ de los días, el modelo se revisa. En banca, el marco de riesgo de mercado del Comité de Basilea se apoya, para los modelos internos, en el [*expected shortfall*](https://www.bis.org/bcbs/publ/d457.htm). En Python se hace con NumPy, SciPy y `pandas`, como en la práctica.

## Ejercicios

**Ejercicio 18.1** ★☆☆. Calcula el VaR delta-normal al 95 % y al 99,9 % del caso.

**Pista.** $z_{0{,}95}=1{,}6449$, $z_{0{,}999}=3{,}0902$, $\sigma_L=1\,557{,}63$.

**Solución.** $1{,}6449\cdot1\,557{,}63=2\,562$ y $3{,}0902\cdot1\,557{,}63=4\,813$.

**Ejercicio 18.2** ★☆☆. El VaR diario al 99 % de una cartera es 3 624. Con la regla de la raíz, ¿cuánto es a 5 y a 20 días?

**Pista.** Multiplica por $\sqrt h$.

**Solución.** $3\,624\sqrt5=8\,103$ y $3\,624\sqrt{20}=16\,207$ (la tabla usa la cifra sin redondear, 16 205).

**Ejercicio 18.3** ★★☆. Con dos fondos de desviaciones en dólares $a$ y $b$ y correlación $\rho$, demuestra que el VaR delta-normal de la suma no supera la suma de los VaR, y di cuándo hay igualdad.

**Pista.** Compara $a^2+b^2+2\rho ab$ con $(a+b)^2$.

**Solución.** Como $\rho\le1$, $a^2+b^2+2\rho ab\le(a+b)^2$, así que $\sigma_{a+b}\le a+b$ (con $a,b\ge0$) y $z_p\sigma_{a+b}\le z_pa+z_pb$ si $p\ge1/2$. Hay igualdad si $\rho=1$ o si $a$ o $b$ es cero.

**Ejercicio 18.4** ★★☆. Demuestra que para una pérdida exponencial de media $\mu$, $\operatorname{VaR}_p=-\mu\ln(1-p)$, y calcula al 99 % con $\mu=1\,500$.

**Pista.** Resuelve $1-e^{-x/\mu}=p$.

**Solución.** $F$ es continua y estrictamente creciente en $x\ge0$, así que $\operatorname{VaR}_p=F^{-1}(p)=-\mu\ln(1-p)$. Con $p=0{,}99$, $1\,500\cdot4{,}605=6\,908$.

**Ejercicio 18.5** ★★☆. ¿Cuántos de los 1 000 días se espera que superen un VaR al 97,5 %? Si se observan 40, ¿qué harías? Calcula la desviación de ese conteo.

**Pista.** El número de excedencias es Binomial($1\,000;\,0{,}025$).

**Solución.** Se esperan 25, con desviación $\sqrt{1000\cdot0{,}025\cdot0{,}975}=4{,}94$. Observar 40 está a 3 desviaciones: el modelo subestima el riesgo (o los días no son independientes) y conviene revisarlo.

**Ejercicio 18.6** ★★☆. Para la cartera del caso, ¿qué parte en acciones $\omega$ minimiza el VaR delta-normal, con 200 000 en total y $\sigma_A=1{,}2268\,\%$, $\sigma_B=0{,}3544\,\%$, $\rho=0{,}2141$?

**Pista.** Minimiza $\omega^2\sigma_A^2+(1-\omega)^2\sigma_B^2+2\rho\,\omega(1-\omega)\sigma_A\sigma_B$.

**Solución.** La derivada se anula en $\omega^\star=\dfrac{\sigma_B^2-\rho\sigma_A\sigma_B}{\sigma_A^2+\sigma_B^2-2\rho\sigma_A\sigma_B}$. Con los datos (en %²), numerador $0{,}1256-0{,}0931=0{,}0325$ y denominador $1{,}5050+0{,}1256-0{,}1862=1{,}4444$: $\omega^\star\approx0{,}022$. Casi todo en bonos.

**Ejercicio 18.7** ★★★. Demuestra que si $(X_1,X_2)$ es elíptico, $X=\mu+R\,B\,U$ (con $U$ uniforme en el círculo, $R\ge0$ independiente y $BB^\top=\Sigma$), entonces $\operatorname{VaR}_p(-w^\top X)=-w^\top\mu+k_p\sqrt{w^\top\Sigma w}$ con $k_p$ independiente de $w$.

**Pista.** Por la simetría del círculo, $a^\top U$ tiene la misma ley que $\|a\|\,U_1$.

**Solución.** $-w^\top X=-w^\top\mu-R\,(B^\top w)^\top U$. Por invariancia a rotaciones, $(B^\top w)^\top U\overset{d}{=}\|B^\top w\|U_1$, y $-U_1\overset{d}{=}U_1$. Luego $-w^\top X\overset{d}{=}-w^\top\mu+\sqrt{w^\top\Sigma w}\,RU_1$. Por [Proposición 18.3](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html#tr18-propiedades), el VaR es $-w^\top\mu+k_p\sqrt{w^\top\Sigma w}$ con $k_p=\operatorname{VaR}_p(RU_1)$.

**Ejercicio 18.8** ★★★. Demuestra que si los factores son normales y la cartera lineal, la pérdida máxima sobre la banda $\{r:|w^\top r|\le z\sqrt{w^\top\Sigma w}\}$ con $z=\Phi^{-1}\bigl(\tfrac{1+p}{2}\bigr)$ no cambia al agregar factores sin exposición. ¿Qué tiene probabilidad $p$ esa banda?

**Pista.** La variable $w^\top r$ es normal con varianza $w^\top\Sigma w$.

**Solución.** $P(|w^\top r|\le z\sigma_L)=2\Phi(z)-1=p$. En la banda, $L=-w^\top r\le z\sigma_L$, con igualdad en el borde: $\operatorname{PM}=z\sigma_L$. Un factor sin exposición tiene peso 0 y no cambia $w^\top r$. La región depende de la cartera, a diferencia del elipsoide: la PM no es única, sino relativa a la región.

## Con la IA

### Prompt para la IA: Interroga mi cifra de VaR

```
Te doy un VaR (monto, nivel, horizonte, método y ventana de datos). Haz de auditor: pregúntame, de a una, lo que falta para saber si la cifra se puede creer (supuestos sobre la distribución, independencia, cuántas excedencias se observaron, qué pasa más allá del VaR y qué escenarios no están en los datos). No inventes cifras.
```

## La idea clave

El VaR de nivel $p$ es el cuantil $p$ de la pérdida, y siempre se da con su horizonte. Con normales y cartera lineal es $z_p\sigma_L$; la simulación histórica lee el cuantil de los datos, sin modelo pero con pocos puntos en la cola; Monte Carlo lo saca de un modelo que se elige. En el caso dan 3 624, 4 356 y unos 4 100: la diferencia está en las colas. La pérdida máxima es el peor escenario de una región, depende de cómo se elige, y con factores normales es $c\,\sigma_L$, nunca menor que el VaR. Alargar el horizonte escala con $\sqrt h$ solo si se cumplen supuestos fuertes. Ninguna cifra dice cuánto se pierde cuando se supera.

*El VaR dice cuánto se puede perder en un día malo, pero no cuánto en uno peor.*

## Pruébate

### Pruébate

- **¿Qué tres datos acompañan a una cifra de VaR?**
  Respuesta: El monto, el nivel de confianza y el horizonte.
- **¿Qué supone el método delta-normal?**
  Respuesta: Factores normales y cartera lineal (o linealizada).
- **¿Por qué el VaR histórico del caso supera al normal?**
  Respuesta: Porque los datos tienen colas más pesadas que una normal.
- **¿Qué hace más simulaciones y qué no?**
  Respuesta: Reducen el error de muestreo; no corrigen un modelo equivocado.
- **¿Cuándo vale la regla de la raíz del tiempo?**
  Respuesta: Con pérdidas independientes, normales, de media cero y varianza constante.
- **¿En qué se diferencian VaR y pérdida máxima?**
  Respuesta: El VaR es un cuantil; la PM, el peor resultado dentro de un conjunto de escenarios.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la volatilidad en racimos y cómo la describe un modelo GARCH?
   Pista: busca «volatility clustering GARCH».
2. ¿Qué es la prueba de Kupiec para validar un VaR?
   Pista: busca «Kupiec proportion of failures test».
3. ¿Qué es la simulación histórica filtrada?
   Pista: busca «filtered historical simulation».
4. ¿Qué es la liquidez de mercado y por qué alarga el horizonte del VaR?
   Pista: busca «liquidity horizon».
5. ¿Qué es la delta de una opción y qué añade la gamma?
   Pista: busca «delta-gamma approximation».

## Para saber más

### Para saber más

- [Valor en riesgo (Wikipedia)](https://en.wikipedia.org/wiki/Value_at_risk) · definición, métodos y críticas, en inglés
- [Studer: Risk measurement with maximum loss](https://econpapers.repec.org/RePEc:spr:mathme:v:50:y:1999:i:1:p:121-134) · el artículo de la pérdida máxima
- [Comité de Basilea: requisitos de capital por riesgo de mercado](https://www.bis.org/bcbs/publ/d457.htm) · el marco que usa expected shortfall
- [Directiva Solvencia II, artículo 101](https://www.legislation.gov.uk/eudr/2009/138/article/101) · el VaR al 99,5 % a un año
- [SciPy: multivariate_t](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.multivariate_t.html) · la t multivariada en Python
- [NumPy: quantile](https://numpy.org/doc/stable/reference/generated/numpy.quantile.html) · las definiciones de cuantil muestral
- [Principio de reflexión (Wikipedia)](https://en.wikipedia.org/wiki/Reflection_principle_%28Wiener_process%29) · el máximo de un recorrido, en inglés

---

# Teoría de riesgo coherente

*Mutual Ejemplo puede tener dos bonos de 100 con un 4 % de probabilidad de impago cada uno. Por separado, el valor en riesgo al 95 % de cada bono es cero. Juntos, es 100. Una medida de capital que dice que diversificar crea riesgo está pidiendo algo raro. Este capítulo escribe las propiedades que una medida razonable debe cumplir, muestra por qué el VaR no las cumple y demuestra que el expected shortfall sí, y que toda medida coherente es el peor valor esperado entre una familia de escenarios.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html.

El material de Matemática está en proceso de curado: puede tener errores.

El [cap. 18](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html) calculó el **valor en riesgo** (**VaR**, *value at risk*): un cuantil de la pérdida. Es un número útil, pero usarlo para repartir capital exige más que calcularlo: hay que preguntarse qué propiedades debe tener cualquier número que diga «esto necesita tanto dinero de respaldo». En 1999, Artzner, Delbaen, Eber y Heath contestaron con cuatro axiomas. Este capítulo los enuncia, los prueba contra las medidas que ya conoces y construye todas las que los cumplen.

En todo el capítulo, $L$ es una **pérdida** (positiva cuando se pierde dinero) y una **medida de riesgo** (*risk measure*) $\rho$ es una función que asigna a cada pérdida un número: el capital que pide.

> **Imagínalo así.** Una empresa de mudanzas cobra un depósito según el riesgo de cada carga. Si junta dos cargas en el mismo camión, el depósito total no debería subir: el camión no se vuelve más peligroso por llevar ambas. Si la regla de cálculo pidiera más por el camión lleno que por dos camiones separados, los clientes partirían sus envíos para pagar menos, sin que el riesgo real hubiera bajado.

**Observación 19.1** (El caso de Mutual Ejemplo). Mutual Ejemplo es una mutual de 500 vehículos, propiedad de sus socios; Belisario Montilla es su actuario. En el año en curso (2027) la cartera de automóvil tiene un total anual $S$ con media 75 000, y su cuantil del 99,5 % es 111 200 ([cap. 7](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html)). Además de asegurar, la mutual invierte sus reservas. Los datos son ficticios; los dos bonos de este capítulo son un ejemplo de manual, no una inversión de la mutual.

## Posiciones aceptables y conjuntos de aceptación

Antes de poner un número, conviene decidir un sí o un no: ¿la mutual puede tener esta posición sin capital adicional? Trabajamos con un número finito de estados $\omega_1,\dots,\omega_n$ (lo que puede pasar en el año), de modo que una posición es un vector $L=(L(\omega_1),\dots,L(\omega_n))$.

**Definición 19.2** (conjunto de aceptación). Un **conjunto de aceptación** (*acceptance set*) $\mathcal A$ es el conjunto de las pérdidas que se consideran aceptables. A partir de él se define

$$
\rho_{\mathcal A}(L)=\inf\{m\in\mathbb R:\ L-m\in\mathcal A\},\tag{19.1}
$$

el menor capital seguro $m$ que, restado de la pérdida en todos los estados, la vuelve aceptable. Al revés, una medida $\rho$ define $\mathcal A_\rho=\{L:\rho(L)\le 0\}$.

Restar $m$ a la pérdida es lo mismo que sumar $m$ de dinero a la posición. La medida puede ser negativa: entonces sobra capital y se puede retirar. Artzner y coautores escriben las posiciones como patrimonios finales, donde lo bueno es positivo; aquí se escriben como pérdidas, así que varios signos cambian de lugar respecto del artículo.

*Diagrama: **De una posición a su capital.** Si la pérdida ya es aceptable no se pide nada; si no, la medida de riesgo es el mínimo dinero seguro que la hace aceptable.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#19-diagrama-1))

**Proposición 19.3** (ida y vuelta). Si $\rho(L+c)=\rho(L)+c$ para toda constante $c$, entonces $\rho_{\mathcal A_\rho}=\rho$.

**Demostración · [Proposición 19.3](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#tr19-ida-vuelta).** $\rho_{\mathcal A_\rho}(L)=\inf\{m:\rho(L-m)\le 0\}=\inf\{m:\rho(L)-m\le0\}=\inf\{m: m\ge\rho(L)\}=\rho(L)$. $\blacksquare$

∎

Es decir, con esa propiedad, dar la medida o dar la lista de posiciones aceptables es lo mismo.

## Los cuatro axiomas: monotonía, invariancia por traslación, homogeneidad y subaditividad

**Definición 19.4** (medida coherente). Una medida de riesgo $\rho$ es **coherente** (*coherent risk measure*) si cumple:

- **M, monotonía** (*monotonicity*): si $L_1\le L_2$ en todos los estados, $\rho(L_1)\le\rho(L_2)$.
- **T, invariancia por traslación** (*translation invariance*): $\rho(L+c)=\rho(L)+c$ para toda constante $c$.
- **H, homogeneidad positiva** (*positive homogeneity*): $\rho(\lambda L)=\lambda\,\rho(L)$ para $\lambda\ge0$.
- **S, subaditividad** (*subadditivity*): $\rho(L_1+L_2)\le\rho(L_1)+\rho(L_2)$.

Cada uno dice algo que un supervisor o un actuario puede defender. M: si una posición pierde al menos lo mismo en todos los escenarios, no puede pedir menos capital. T: una deuda segura de 30 cuesta 30 de capital, ni más ni menos. H: duplicar la posición duplica el riesgo (se discute: una posición enorme puede ser difícil de vender, y por eso las **medidas convexas** de Föllmer y Schied reemplazan H y S por convexidad). S: fusionar no crea riesgo, y si la subaditividad fallara, una empresa bajaría su capital partiéndose en filiales.

*Diagrama: **Los cuatro axiomas.** Cada cuadro es una condición que puede fallar por separado.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#19-diagrama-3))

De M y T sale que $\rho(c)=\rho(0)+c$, y de H, $\rho(0)=0$; así $\rho(c)=c$ para una pérdida segura.

> **Laboratorio interactivo: Axiomas a prueba: elige una medida de riesgo y comprueba con carteras de ejemplo cuál de los cuatro axiomas cumple**
>
> Antes de pulsar «Comprobar», marca qué axiomas crees que cumple la medida elegida. El laboratorio evalúa cada condición con el par de carteras que escojas, sobre 20 estados igual de probables, y con 2 000 pares al azar con semilla para buscar un contraejemplo. Que un par pase no demuestra nada; que uno falle, sí refuta. ¿Qué medidas fallan la monotonía, la propiedad que parecía más obvia?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#19-lab-1

| medida | M | T | H | S |
|---|---|---|---|---|
| valor esperado $E[L]$ | sí | sí | sí | sí |
| $E[L]+k\,\sigma(L)$, con $k>0$ | no | sí | sí | sí |
| $E[L]+a\operatorname{Var}(L)$ | no | sí | no | no |
| exponencial $\frac1a\ln E[e^{aL}]$ ([cap. 3](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html)) | sí | sí | no | no |
| $\operatorname{VaR}_p$ | sí | sí | sí | no |
| $\operatorname{ES}_p$ | sí | sí | sí | sí |
| máximo $\max_\omega L(\omega)$ | sí | sí | sí | sí |

El valor esperado es coherente y aun así no sirve como capital: no cobra nada por la incertidumbre. La coherencia es un mínimo, no una garantía de prudencia. Que la desviación típica falle la monotonía se ve con $L_1$ igual a 0 o 100 con probabilidad 1/2 y $L_2=100$ seguro: $L_1\le L_2$, pero con $k=2$, $\rho(L_1)=50+2\cdot50=150>100=\rho(L_2)$.

**Teorema 19.5** (coherencia y conjuntos de aceptación). Sea $n$ finito.

1. Si $\rho$ es coherente, $\mathcal A_\rho$ es un cono convexo que contiene todas las pérdidas $L\le0$ y ninguna constante positiva.
2. Si $\mathcal A$ es un cono convexo cerrado con esas dos propiedades, $\rho_{\mathcal A}$ es coherente.

**Demostración · [Teorema 19.5](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#tr19-conjuntos).** (1) Un **cono convexo** es un conjunto cerrado por sumas y por multiplicación por $\lambda\ge0$. Si $\rho(L_1),\rho(L_2)\le0$, S da $\rho(L_1+L_2)\le0$; y H, $\rho(\lambda L)=\lambda\rho(L)\le0$. Si $L\le0$, M da $\rho(L)\le\rho(0)=0$. Una constante $c>0$ tiene $\rho(c)=c>0$.

(2) Primero, $\mathcal A$ es monótono: si $L\in\mathcal A$ y $L'\le L$, entonces $L'-L\le0$ está en $\mathcal A$ y, por la suma, $L'=L+(L'-L)\in\mathcal A$. Segundo, $\rho_{\mathcal A}$ es finita: si $m\ge\max L$, entonces $L-m\le0\in\mathcal A$; y si $L-m\in\mathcal A$ con $\min L-m=c>0$, como $c\le L-m$ la monotonía pondría la constante $c$ en $\mathcal A$, lo que no puede ser. Luego $m\ge\min L$, y como $\mathcal A$ es cerrado el ínfimo se alcanza. Ahora los axiomas. **M:** si $L_1\le L_2$ y $L_2-m\in\mathcal A$, entonces $L_1-m\le L_2-m$ está en $\mathcal A$. **T:** $L+c-m\in\mathcal A$ equivale a $L-(m-c)\in\mathcal A$. **H:** para $\lambda>0$, $L-m\in\mathcal A$ si y solo si $\lambda L-\lambda m\in\mathcal A$; para $\lambda=0$, $\rho_{\mathcal A}(0)=\inf\{m:-m\in\mathcal A\}=0$. **S:** si $L_1-m_1$ y $L_2-m_2$ están en $\mathcal A$, su suma también. $\blacksquare$

∎

## Un contraejemplo: el VaR no es subaditivo

Recordemos la definición: $\operatorname{VaR}_p(L)=\inf\{x:P(L\le x)\ge p\}$, el menor monto que la pérdida no supera con probabilidad al menos $p$.

**Proposición 19.6** (lo que sí cumple el VaR). $\operatorname{VaR}_p$ cumple M, T y H.

**Demostración · [Proposición 19.6](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#tr19-var-mth).** Si $L_1\le L_2$, el suceso $\{L_2\le x\}$ está contenido en $\{L_1\le x\}$, así que $P(L_1\le x)\ge P(L_2\le x)$: todo $x$ que sirve para $L_2$ sirve para $L_1$. Para T, $P(L+c\le x)=P(L\le x-c)$, y el conjunto de valores admisibles se desplaza en $c$. Para H con $\lambda>0$, $P(\lambda L\le x)=P(L\le x/\lambda)$, y el conjunto se escala en $\lambda$; con $\lambda=0$ la pérdida es 0 y su VaR es 0. $\blacksquare$

∎

**Teorema 19.7** (el VaR no es subaditivo). Existen pérdidas $L_1,L_2$ independientes e idénticamente distribuidas con $\operatorname{VaR}_{0,95}(L_1+L_2)>\operatorname{VaR}_{0,95}(L_1)+\operatorname{VaR}_{0,95}(L_2)$.

**Demostración · [Teorema 19.7](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#tr19-var-no-s).** Dos bonos de 100, cada uno con probabilidad de impago 0,04, independientes; $L_i=100$ si el bono $i$ impaga y 0 si no. Para uno solo, $P(L_i\le0)=0{,}96\ge0{,}95$, así que $\operatorname{VaR}_{0,95}(L_i)=0$. Para la suma, $P(L_1+L_2\le0)=0{,}96^2=0{,}9216<0{,}95$, mientras que $P(L_1+L_2\le100)=1-0{,}04^2=0{,}9984\ge0{,}95$. Así $\operatorname{VaR}_{0,95}(L_1+L_2)=100>0+0$. $\blacksquare$

∎

*Diagrama: **Los dos bonos.** Un bono impaga tan rara vez que el 95 % de los años no se pierde nada; dos bonos impagan al menos uno el 7,84 % de los años, y eso ya no cabe en el 5 % de cola.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#19-diagrama-4))

El VaR mira un solo punto de la distribución y es ciego a lo que hay más allá de él. Eso tiene una consecuencia peor que la del par de bonos: **premia la concentración**. Una sola posición grande que impaga el 4 % de las veces tiene VaR al 95 % cero; repartida en muchos bonos pequeños, deja de tenerlo. Con 100 bonos de 1 dólar e impagos independientes al 4 %, el $\operatorname{VaR}_{0,95}$ es 7, frente a 0 del bono único de 100. Un gestor que solo mire el VaR preferiría el bono único, que es exactamente la posición más peligrosa.

> **Laboratorio interactivo: Dos bonos con riesgo de impago: mira el VaR de la cartera superar la suma de los VaR individuales**
>
> Mueve la probabilidad de impago, el nivel y la dependencia entre los dos bonos. Antes de revelar, apuesta: ¿el VaR de los dos bonos juntos será mayor que la suma de los VaR de cada uno? La gráfica dibuja la función de distribución de un bono y, tras la apuesta, la de la suma, con la línea del nivel; donde la línea las corta está el VaR. ¿En qué franja de probabilidad falla la subaditividad para un nivel dado?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#19-lab-2

Cuando las pérdidas son conjuntamente normales, o en general elípticas, el VaR sí es subaditivo para $p>0{,}5$: lo demuestra el [cap. 20](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html). El problema aparece con saltos, colas muy pesadas o dependencias raras, que es justo lo que abunda en seguros y crédito.

## *Expected shortfall* y TVaR como medidas coherentes (demostración)

Si el defecto del VaR es no mirar más allá del cuantil, la cura es promediar todo lo que hay más allá.

**Definición 19.8** (expected shortfall). Sea $E|L|<\infty$ y $p\in[0,1)$. El ***expected shortfall*** (**ES**, déficit esperado) al nivel $p$ es el promedio de los cuantiles por encima de $p$:

$$
\operatorname{ES}_p(L)=\frac{1}{1-p}\int_p^1\operatorname{VaR}_u(L)\,du .\tag{19.2}
$$

Se llama también **TVaR** (*tail value at risk*) o **CVaR** (*conditional value at risk*), aunque algunos textos usan TVaR para $E[L\mid L>\operatorname{VaR}_p]$, que no es lo mismo cuando hay saltos.

*Diagrama: **El ES como altura media de la cola.** El VaR es la altura de la curva de cuantiles en 0,995; el ES es su altura media de ahí a 1. Para el total anual de Mutual Ejemplo, 111 200 frente a 116 207.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#19-diagrama-5))

La pieza que lo demuestra todo es un problema de mínimo.

**Teorema 19.9** (Rockafellar y Uryasev). Sea $0<p<1$, $q=\operatorname{VaR}_p(L)$ y, para $c\in\mathbb R$, $g_L(c)=c+\dfrac{E[(L-c)_+]}{1-p}$. Entonces

$$
\operatorname{ES}_p(L)=\min_{c\in\mathbb R}g_L(c),\tag{19.3}
$$

y el mínimo se alcanza en $c=q$.

**Demostración · [Teorema 19.9](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#tr19-ru).** Sea $Q(u)=\operatorname{VaR}_u(L)$ y $U$ uniforme en $(0,1)$. La función cuantil cumple $Q(U)\stackrel{d}{=}L$, así que $E[(L-c)_+]=\int_0^1(Q(u)-c)_+\,du$.

Para $c=q=Q(p)$: como $Q$ es creciente, $Q(u)\le q$ si $u\le p$ y $Q(u)\ge q$ si $u>p$, de modo que la integral es $\int_p^1(Q(u)-q)\,du$. Entonces $g_L(q)=q+\frac{1}{1-p}\int_p^1Q(u)\,du-q=\operatorname{ES}_p(L)$.

Para cualquier otro $c$: $(Q(u)-c)_+\ge Q(u)-c$ para $u>p$ y $(Q(u)-c)_+\ge0$ para $u\le p$. Por tanto $E[(L-c)_+]\ge\int_p^1(Q(u)-c)\,du$, y

$$
g_L(c)\ge c+\operatorname{ES}_p(L)-c=\operatorname{ES}_p(L).
$$

$\blacksquare$

∎

**Corolario 19.10** (la fórmula con átomos). Para $0<p<1$, con $q=\operatorname{VaR}_p(L)$,

$$
\operatorname{ES}_p(L)=q+\frac{E[(L-q)_+]}{1-p}=\frac{E\bigl[L\,\mathbf 1\{L>q\}\bigr]+q\,\bigl(P(L\le q)-p\bigr)}{1-p}.\tag{19.4}
$$

Si $P(L=q)=0$ y $F$ es continua en $q$, es $E[L\mid L>q]$.

**Demostración · [Corolario 19.10](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#tr19-formula).** La primera igualdad es $g_L(q)$. Para la segunda, $E[(L-q)_+]=E[L\mathbf 1\{L>q\}]-qP(L>q)$, y $q+\bigl(E[L\mathbf 1\{L>q\}]-qP(L>q)\bigr)/(1-p)$ junta los términos con $q(1-p-P(L>q))=q(P(L\le q)-p)$. Si $F$ es continua en $q$, $P(L\le q)=p$ y $P(L>q)=1-p$. $\blacksquare$

∎

El término $q\,(P(L\le q)-p)$ es la parte del salto que cae dentro de la cola: si el átomo en $q$ tiene probabilidad repartida a ambos lados del nivel $p$, solo cuenta la porción de arriba. Los dos bonos lo muestran. Para un bono y $p=0{,}95$, $q=0$, $P(L\le0)=0{,}96$, y el ES es $(100\cdot0{,}04+0\cdot0{,}01)/0{,}05=80$. La media de la pérdida cuando $L\ge q$ es $E[L\mid L\ge0]=4$ y cuando $L>q$ es 100: ninguna de las dos es el ES. Para la suma, $q=100$, $\operatorname{ES}=103{,}2$, y $E[L\mid L>q]=200$.

**Teorema 19.11** (el ES es coherente). Para cada $p\in[0,1)$, $\operatorname{ES}_p$ cumple M, T, H y S sobre las pérdidas integrables.

**Demostración · [Teorema 19.11](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#tr19-es-coherente).** Si $p=0$, $\operatorname{ES}_0(L)=\int_0^1\operatorname{VaR}_u(L)\,du=E[L]$, que es lineal y monótona: cumple los cuatro. Para $0<p<1$ se usa [(19.3)](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#eq:tr19-ru). **S:** sean $c_i=\operatorname{VaR}_p(L_i)$. Como $(a+b)_+\le a_++b_+$,

$$
(L_1+L_2-c_1-c_2)_+\le(L_1-c_1)_++(L_2-c_2)_+,
$$

de modo que $g_{L_1+L_2}(c_1+c_2)\le g_{L_1}(c_1)+g_{L_2}(c_2)$. El ES de la suma es el mínimo sobre todos los $c$, que no supera el valor en $c_1+c_2$: $\operatorname{ES}_p(L_1+L_2)\le\operatorname{ES}_p(L_1)+\operatorname{ES}_p(L_2)$.

**M:** si $L_1\le L_2$, $(L_1-c)_+\le(L_2-c)_+$, así que $g_{L_1}\le g_{L_2}$ y también sus mínimos. **T:** $g_{L+k}(c)=g_L(c-k)+k$, y el mínimo sube en $k$. **H:** para $\lambda>0$, $g_{\lambda L}(\lambda c)=\lambda g_L(c)$; para $\lambda=0$ es evidente que ambos lados son 0. $\blacksquare$

∎

Además, $\operatorname{ES}_p\ge\operatorname{VaR}_p$, $\operatorname{ES}_0=E[L]$ y $\operatorname{ES}_p$ crece con $p$. Para algunas distribuciones hay fórmula cerrada:

- **Normal** $N(\mu,\sigma^2)$: $\operatorname{ES}_p=\mu+\sigma\,\varphi(z_p)/(1-p)$. Con $p=0{,}975$, el factor es 2,338, casi el 2,326 del $\operatorname{VaR}_{0,99}$.
- **Exponencial** de media $\mu$: $\operatorname{ES}_p=\operatorname{VaR}_p+\mu$, porque la cola no tiene memoria.
- **Pareto II** $(\alpha, s)$, con $\alpha>1$: $\operatorname{ES}_p=\operatorname{VaR}_p+(s+\operatorname{VaR}_p)/(\alpha-1)$, el cuantil más el exceso medio $e(q)$ del [cap. 5](https://aaramirez.github.io/mate-teoria-del-riesgo/05-distribuciones-de-severidad.html).

Para un solo siniestro con media 1 500, a $p=0{,}995$: la gamma de la cartera da VaR 5 573 y ES 6 412 (cociente 1,15); la Pareto de cola pesada, 16 482 y 28 971 (cociente 1,76). El ES distingue las colas donde el VaR solo mueve un punto. En el total anual de la cartera base, $\operatorname{VaR}_{0,995}=111\,200$ y $\operatorname{ES}_{0,995}=116\,207$.

Estimar el ES con una muestra de $n$ pérdidas es promediar las $n(1-p)$ peores, ponderando la fracción que corresponda si no es entero.

*Diagrama: **Del dato al ES.** Ordenar, tomar el cuantil y sumar lo que las peores exceden ese cuantil.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#19-diagrama-6))

> **Laboratorio interactivo: *Expected shortfall*: mueve el nivel y mira el promedio de la cola por encima del VaR**
>
> Elige entre el total anual de la cartera, un siniestro (gamma o Pareto) y la suma de los dos bonos. La curva es la función cuantil y el área sombreada, la cola; la línea de su altura media es el ES. La lectura compara el ES con $E[L\mid L\ge\text{VaR}]$ y $E[L\mid L>\text{VaR}]$: con una distribución continua coinciden las tres, con átomos no. ¿Cuánto se separan los cocientes ES/VaR entre la gamma y la Pareto al subir el nivel?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#19-lab-3

### Práctica (en la terminal): NumPy: VaR y *expected shortfall* al 97,5 % de dos créditos y de su suma

En la carpeta `riesgo` del [cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html), con el entorno activado, guarda el guion como `dos_creditos.py` y ejecútalo. No usa datos del curso, así que no necesitas `tr.py`.

```
# Windows
.venv\Scripts\Activate.ps1
python dos_creditos.py

# macOS y Linux
source .venv/bin/activate
python dos_creditos.py
```

```
# VaR y expected shortfall al 97,5 % de dos créditos y de su suma
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(2026)
N, p, expo, nivel = 100_000, 0.02, 100, 0.975

L1 = expo * (rng.random(N) < p)          # pérdida del crédito 1: 100 si impaga
L2 = expo * (rng.random(N) < p)          # pérdida del crédito 2, independiente
suma = L1 + L2

def var(x, nivel):
    x = np.sort(x)
    return x[int(np.ceil(nivel * len(x))) - 1]      # cuantil inferior

def es(x, nivel):
    q = var(x, nivel)
    return q + np.maximum(x - q, 0).mean() / (1 - nivel)

def media_desde_var(x, nivel):
    return x[x >= var(x, nivel)].mean()             # la que NO es el ES con átomos

print("             VaR      ES   E[L | L >= VaR]")
for nombre, x in (("crédito 1", L1), ("crédito 2", L2), ("suma", suma)):
    print(f"{nombre:10s} {var(x, nivel):5.0f} {es(x, nivel):8.2f} {media_desde_var(x, nivel):8.2f}")
print("VaR(suma) - VaR1 - VaR2 =", var(suma, nivel) - var(L1, nivel) - var(L2, nivel))
print("ES(suma)  - ES1  - ES2  =", round(es(suma, nivel) - es(L1, nivel) - es(L2, nivel), 2))
print("P(al menos un impago) =", round(float((suma > 0).mean()), 4))

niveles = np.linspace(0.90, 0.999, 300)
for nombre, f in (("VaR", var), ("ES", es)):
    plt.figure()
    plt.plot(niveles, [f(suma, a) for a in niveles], label=f"{nombre} de la suma")
    plt.plot(niveles, [f(L1, a) + f(L2, a) for a in niveles], label="suma de los individuales")
    plt.xlabel("nivel p")
    plt.legend()
    plt.savefig(f"{nombre.lower()}_dos_creditos.png", dpi=120)
plt.show()
```

1. Con la semilla 2026, la tabla da VaR 0 para cada crédito y 100 para la suma; los ES salen 81,56, 80,80 y 101,48. Los valores exactos son 80, 80 y 101,6.
2. Cambia `p` a 0,03 y luego a 0,01 y explica con $1-(1-p)^2$ por qué el VaR deja de fallar.

**Qué observar:** que el ES de la suma nunca supera la suma de los ES (aquí queda 60,88 por debajo) y que el VaR sí puede superarla (100 contra 0), mientras que $E[L\mid L\ge\text{VaR}]$ de un crédito solo vale 2, muy lejos del ES.

En los mercados, el Comité de Basilea propuso en mayo de 2012 pasar del VaR al ES para el riesgo de mercado (en 2013 publicó un segundo documento consultivo); el marco vigente pide el ES al 97,5 % a una cola para los modelos internos (MAR33). El seguro europeo, en cambio, se calibra con VaR al 99,5 % ([cap. 20](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html)).

## Teorema de representación: el máximo sobre escenarios generalizados

¿Cómo son todas las medidas coherentes? Hay una respuesta sorprendentemente simple: cada una es el peor valor esperado entre una lista de distribuciones de probabilidad, los **escenarios generalizados** (*generalized scenarios*).

**Teorema 19.12** (representación de medidas coherentes). Con $n$ estados finitos, $\rho$ es coherente si y solo si existe un conjunto $\mathcal Q$ de vectores de probabilidad $q=(q_1,\dots,q_n)$ tal que

$$
\rho(L)=\max_{q\in\mathcal Q}\ E_q[L]=\max_{q\in\mathcal Q}\sum_{i=1}^nq_i\,L(\omega_i).\tag{19.5}
$$

**Demostración · [Teorema 19.12](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#tr19-representacion).** ($\Leftarrow$) Cada $E_q$ es lineal, monótona y cumple $E_q[L+c]=E_q[L]+c$. El máximo de funciones así es monótono, invariante por traslación, homogéneo positivo y, como el máximo de una suma no supera la suma de máximos, subaditivo.

($\Rightarrow$) Fija una pérdida $L_0$ y define sobre la recta $\{tL_0\}$ el funcional $\ell(tL_0)=t\,\rho(L_0)$. Para $t\ge0$, $\ell(tL_0)=\rho(tL_0)$ por H. Para $t<0$, S y $\rho(0)=0$ dan $0\le\rho(tL_0)+\rho(-tL_0)$, o sea $\rho(tL_0)\ge-\rho(-tL_0)=-(-t)\rho(L_0)=t\rho(L_0)$. Así $\ell\le\rho$ sobre la recta. Como $\rho$ es **sublineal** (H y S), el teorema de Hahn-Banach extiende $\ell$ a un funcional lineal sobre $\mathbb R^n$ con $\ell\le\rho$ en todas partes: $\ell(L)=\sum_iq_iL_i$, y $\ell(L_0)=\rho(L_0)$.

Ahora $q$ es un vector de probabilidad. Sea $e_i$ la pérdida de 1 en el estado $i$ y 0 en los demás. Como $-e_i\le0$, M da $\rho(-e_i)\le0$, así que $-q_i=\ell(-e_i)\le0$. Además, $\sum q_i=\ell(\mathbf 1)\le\rho(1)=1$ y $-\sum q_i=\ell(-\mathbf 1)\le\rho(-1)=-1$: suman 1. Juntando los $q$ obtenidos para cada $L_0$ se forma $\mathcal Q$: cada uno cumple $E_q[L]\le\rho(L)$ para toda $L$, y para $L_0$ hay igualdad. $\blacksquare$

∎

Así, elegir una medida coherente es elegir qué distribuciones se toman en serio. Cuantas más, más prudente: agregar escenarios solo puede subir $\rho$. El ES es el caso más importante, y su familia se describe con exactitud.

**Teorema 19.13** (el ES como peor escenario). Sea $P$ la distribución de referencia y $E|L|<\infty$. Entonces

$$
\operatorname{ES}_p(L)=\max\Bigl\{E[ZL]:\ Z\ge0,\ E[Z]=1,\ Z\le\tfrac{1}{1-p}\Bigr\}.\tag{19.6}
$$

**Demostración · [Teorema 19.13](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#tr19-es-escenarios).** **Cota.** Para cualquier $c$ y cualquier $Z$ admisible,

$$
E[ZL]=c+E[Z(L-c)]\le c+E[Z(L-c)_+]\le c+\frac{E[(L-c)_+]}{1-p}=g_L(c).
$$

Tomando el mínimo en $c$, $E[ZL]\le\operatorname{ES}_p(L)$.

**Se alcanza.** Si $p=0$, $Z\le1$ y $E[Z]=1$ obligan a $Z=1$, y $E[ZL]=E[L]=\operatorname{ES}_0(L)$. Si $0<p<1$, con $q=\operatorname{VaR}_p(L)$, sea $Z=\frac{1}{1-p}$ donde $L>q$, $Z=\kappa$ donde $L=q$ y $Z=0$ donde $L<q$, con $\kappa=\frac{P(L\le q)-p}{(1-p)\,P(L=q)}$ (y $\kappa=0$ si $P(L=q)=0$, en cuyo caso $P(L\le q)=p$). Se tiene $0\le\kappa\le\frac1{1-p}$, porque $P(L<q)\le p\le P(L\le q)$. Además $E[Z]=\bigl(P(L>q)+P(L\le q)-p\bigr)/(1-p)=1$, y $E[ZL]$ es el miembro derecho de [(19.4)](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#eq:tr19-atomo). $\blacksquare$

∎

Es otra demostración de la subaditividad, porque el ES es un máximo de funcionales lineales. Leído en palabras: el ES es el peor promedio que se obtiene concentrando la probabilidad en los estados malos sin que ninguno pese más de $1/(1-p)$ veces lo que pesa en la realidad. Al relajar H aparecen las penalizaciones: la prima exponencial del [cap. 3](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html) es $\max_Q\{E_Q[L]-H(Q\mid P)/a\}$, con $H$ la entropía relativa (ejercicio 7).

*Diagrama: **Escenarios.** Cada escenario da un valor esperado; la medida de riesgo es el mayor.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#19-diagrama-7))

> **Laboratorio interactivo: Escenarios generalizados: agrega escenarios y mira la medida como el peor valor esperado entre ellos**
>
> Hay cinco estados del año, con la pérdida de dos carteras. Mueve los pesos para construir un escenario y agrégalo: la medida es el máximo de las esperanzas. Antes de agregar el escenario «estrés», apuesta qué medidas subirán: la de A, la de B o la de las dos juntas. Comprueba que $\rho(A+B)\le\rho(A)+\rho(B)$ con cualquier lista y que el botón del ES calcula exactamente el peor escenario con densidad acotada.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#19-lab-4

## Noción geométrica del riesgo y medidas basadas en cuantiles: espectrales y de distorsión

Con dos estados, una posición es un punto del plano y el conjunto de aceptación, una región. El [Teorema 19.5](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#tr19-conjuntos) dice que es un cono convexo; el de representación, que es una intersección de semiplanos $\{q\cdot L\le0\}$, uno por escenario. Medir el riesgo es geometría: cuánto hay que desplazar el punto por la diagonal $(1,1)$ hasta que entre en el cono.

*Diagrama: **El riesgo como distancia diagonal.** El punto $(35;25)$ necesita 32,5 de capital: ahí toca la frontera del primer escenario.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#19-diagrama-2))

Las curvas de nivel de $\rho$ son copias de la frontera desplazadas sobre la diagonal. La región aceptable del VaR, en cambio, puede no ser convexa. Es la unión de las regiones $\{L: L(\omega_i)\le0 \text{ para todo } i\in A\}$ sobre los conjuntos de estados $A$ con $P(A)\ge p$: cada una es convexa, pero la unión no tiene por qué serlo, y entonces mezclar dos posiciones aceptables puede sacarlas de la región.

Cuando $\rho$ depende solo de la distribución de $L$ (es **invariante en ley**, *law invariant*), se puede escribir con los cuantiles.

**Definición 19.14** (medidas espectrales y de distorsión). Una **medida espectral** (*spectral risk measure*, Acerbi, 2002) es $\rho_\phi(L)=\int_0^1\phi(u)\,\operatorname{VaR}_u(L)\,du$, con $\phi\ge0$, creciente e integral 1. Una **función de distorsión** (*distortion function*) es $g:[0,1]\to[0,1]$ creciente con $g(0)=0$ y $g(1)=1$, y para $L\ge0$ define

$$
\rho_g(L)=\int_0^\infty g\bigl(P(L>x)\bigr)\,dx .\tag{19.7}
$$

Con $g(s)=s$ se obtiene $E[L]$. Una $g$ por encima de la identidad infla la probabilidad de las pérdidas grandes: es como cobrar con una distribución más pesada. Ejemplos: el ES usa $g(s)=\min(s/(1-p),1)$; el VaR, $g(s)=\mathbf 1\{s>1-p\}$; la **transformada de riesgos proporcionales** (Wang, 1996) usa $g(s)=s^{1/\gamma}$ con $\gamma\ge1$, y la **transformada de Wang** (2000), $g(s)=\Phi\bigl(\Phi^{-1}(s)+\lambda\bigr)$.

*Diagrama: **Funciones de distorsión.** Las cóncavas suben pronto y dan más peso a la cola; la del VaR es un escalón.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#19-diagrama-8))

*Diagrama: **Pesos sobre los cuantiles.** La media pesa todo igual, el ES solo la cola, una espectral crece suavemente y el VaR apuesta todo a un punto.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#19-diagrama-9))

**Teorema 19.15** (distorsión cóncava es coherente). Si $g$ es cóncava y continua en 0, $\rho_g$ es coherente sobre las pérdidas $L\ge0$ con $\rho_g(L)<\infty$, y es una mezcla de ES.

**Demostración · [Teorema 19.15](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#tr19-distorsion-coherente).** **Un ES es una distorsión.** Sea $t\in(0,1]$ y $p=1-t$. Si $t=1$, $\int_0^\infty P(L>x)\,dx=E[L]=\operatorname{ES}_0(L)$. Si $t<1$, sea $q=\operatorname{VaR}_p(L)$. Para $x<q$, $P(L>x)\ge t$, y para $x\ge q$, $P(L>x)\le t$. Entonces

$$
\int_0^\infty\min\Bigl(\frac{P(L>x)}{t},1\Bigr)dx=q+\frac1t\int_q^\infty P(L>x)\,dx=q+\frac{E[(L-q)_+]}{t}=\operatorname{ES}_{p}(L).
$$

**$g$ lineal a trozos.** Si $g$ es cóncava con quiebres $0=t_0<t_1<\dots<t_m=1$ y pendientes $m_1\ge m_2\ge\dots\ge m_m\ge0$, entonces $g(s)=\sum_{k=1}^{m}(m_k-m_{k+1})\,t_k\,\min(s/t_k,1)$, con $m_{m+1}=0$: ambos lados valen 0 en 0, y en $(t_{j-1},t_j)$ la derivada del derecho es $\sum_{k\ge j}(m_k-m_{k+1})=m_j$. Los pesos $w_k=(m_k-m_{k+1})t_k$ son no negativos y suman $g(1)=1$. Luego $\rho_g=\sum_kw_k\operatorname{ES}_{1-t_k}$, una media de medidas coherentes, que es coherente.

**$g$ general.** Las interpoladas lineales $g_j$ de $g$ en los puntos $i2^{-j}$ son cóncavas, crecen con $j$ (por la concavidad) y convergen a $g$ en todo $[0,1]$. Por convergencia monótona, $\rho_{g_j}(L)\uparrow\rho_g(L)$ y los axiomas, que son desigualdades e igualdades, pasan al límite. $\blacksquare$

∎

Con el total anual de la cartera base (media 75 000), la transformada de riesgos proporcionales con $\gamma=1{,}1$ da 76 167 y con $\gamma=1{,}5$, 80 299; la de Wang con $\lambda=0{,}5$, 81 611; la doble potencia $g(s)=1-(1-s)^5$, 90 487; y el ES al 99 %, 112 651.

Las medidas espectrales son además **aditivas para riesgos comonótonos** (*comonotonic*), los que suben y bajan juntos, porque los cuantiles de una suma comonótona se suman (ejercicio 8): no hay rebaja por diversificación cuando no hay nada que diversificar. Kusuoka probó (2001), con condiciones técnicas sobre el espacio y la continuidad, que toda medida coherente invariante en ley es un supremo de medidas espectrales.

> **Laboratorio interactivo: Elige una función de distorsión y mira qué peso da a cada parte de la cola**
>
> Escoge una distorsión y su parámetro, sobre el total anual de la cartera o sobre un siniestro. A la izquierda se dibuja $g$ y, a la derecha, el peso que recibe cada franja de la distribución. Antes de revelar, apuesta qué parte del peso total va al 5 % peor de los casos. La lectura da $\rho_g$, el cociente frente a la media y si $g$ es cóncava; si no lo es, avisa que la medida puede no ser subaditiva.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#19-lab-5

## Riesgo en mercados incompletos (la completitud del mercado está en Finanzas cuantitativas)

Si un riesgo pudiera copiarse exactamente comprando activos, su precio sería el costo de la copia y no habría nada que discutir. Un seguro no se puede copiar: el número de choques no cotiza. El mercado es **incompleto** (*incomplete market*), y hay muchas distribuciones compatibles con la ausencia de **arbitraje** (*arbitrage*: ganar sin riesgo y sin poner dinero), no una.

**Ejemplo 19.16** (una acción y un pago de seguro). Una acción vale hoy 100 y mañana 120, 100 u 80, sin interés. Un contrato paga 0, 30 o 10 en esos tres estados. Las probabilidades que hacen de la acción un juego justo son $q=(q;\,1-2q;\,q)$ con $0\le q\le\frac12$, y el precio del contrato bajo cada una es $30(1-2q)+10q=30-50q$: cualquier valor entre 5 y 30. El precio 30 se logra guardando 30 en efectivo, que cubre los tres estados; el 5 es lo más caro que se puede armar sin pagar nunca más que el contrato: vender en corto un cuarto de acción (25) y guardar 30 en efectivo cuesta 5 y deja $0$, $5$ y $10$.

*Diagrama: **Un mercado incompleto.** La familia de probabilidades compatibles es un segmento; los precios van de 5 a 30.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#19-diagrama-10))

El extremo superior, $\sup_{q\in\mathcal M}E_q[L]$, es el costo de **superreplicar** (*superhedging*) y es una medida coherente, con $\mathcal M$ como escenarios ([Teorema 19.12](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#tr19-representacion)). Para un asegurador es demasiado caro: nadie compra cobertura al precio del peor caso. Lo que se hace es elegir una medida coherente más estrecha, que acepte algún riesgo residual; a eso apuntan las **cotas de buenos tratos** (*good-deal bounds*), que Jaschke y Küchler relacionaron con las medidas coherentes (2001). La teoría de la completitud y de la fijación de precios se estudia en [Finanzas cuantitativas](https://aaramirez.github.io/finanzas-cuantitativas/temario.html).

> **En la práctica.** El ES es la medida de los modelos internos de mercado de los bancos (Basilea) y el VaR al 99,5 % la de Solvencia II. Una aseguradora puede calcular los dos: el VaR para cumplir y el ES para decidir reaseguro, porque el ES mira la forma de la cola. La transformada de riesgos proporcionales se propuso para fijar primas por capas, donde la cola pesa más.

## Ejercicios

**Ejercicio 19.1** ★☆☆. Una pérdida vale 0 con probabilidad 0,85, 50 con 0,10 y 200 con 0,05. Calcula $\operatorname{VaR}_{0,9}$, $\operatorname{ES}_{0,9}$ y $E[L\mid L\ge\operatorname{VaR}_{0,9}]$.

**Pista.** $P(L\le50)=0{,}95$. Usa [(19.4)](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#eq:tr19-atomo).

**Solución.** $\operatorname{VaR}_{0,9}=50$. $E[(L-50)_+]=150\cdot0{,}05=7{,}5$ y $\operatorname{ES}_{0,9}=50+7{,}5/0{,}1=125$. La media desde el VaR es $(50\cdot0{,}1+200\cdot0{,}05)/0{,}15=100$: no coincide con el ES.

**Ejercicio 19.2** ★☆☆. Muestra con dos pérdidas que $E[L]+2\sigma(L)$ no es monótona.

**Pista.** Una de las dos puede ser constante.

**Solución.** $L_2=100$ seguro y $L_1$ igual a 0 o 100 con probabilidad $\frac12$. $L_1\le L_2$, pero $\rho(L_1)=50+2\cdot50=150>\rho(L_2)=100$.

**Ejercicio 19.3** ★★☆. En la suma de los dos bonos con $p=0{,}95$, escribe la densidad $Z$ del [Teorema 19.13](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html#tr19-es-escenarios) y comprueba que $E[ZL]=103{,}2$.

**Pista.** $q=100$, $P(L=100)=0{,}0768$, $P(L\le100)=0{,}9984$.

**Solución.** $Z=20$ donde $L=200$ (probabilidad 0,0016) y $\kappa=(0{,}9984-0{,}95)/(0{,}05\cdot0{,}0768)=12{,}604$ donde $L=100$. $E[Z]=20\cdot0{,}0016+12{,}604\cdot0{,}0768=1$ y $E[ZL]=200\cdot0{,}032+100\cdot0{,}968=103{,}2$.

**Ejercicio 19.4** ★★☆. Con 100 bonos de 1 dólar e impagos independientes al 4 %, $\operatorname{VaR}_{0,95}=7$ y $\operatorname{ES}_{0,95}=8{,}53$; con un bono único de 100, VaR 0 y ES 80. ¿Qué cartera prefiere cada medida y por qué?

**Pista.** Compara las esperanzas: son iguales.

**Solución.** Las dos carteras tienen pérdida esperada 4. El VaR prefiere la concentrada (0 contra 7); el ES prefiere con mucho la diversificada (8,53 contra 80), porque en la concentrada el 4 % de los casos pierde todo y eso cae en la cola del 5 %.

**Ejercicio 19.5** ★★☆. Para una pérdida exponencial de media 1 500, calcula $\operatorname{VaR}_{0,99}$ y $\operatorname{ES}_{0,99}$.

**Pista.** $\operatorname{VaR}_p=\mu\ln\frac1{1-p}$.

**Solución.** $\operatorname{VaR}_{0,99}=1\,500\ln100=6\,908$ y, por la falta de memoria, $\operatorname{ES}_{0,99}=6\,908+1\,500=8\,408$.

**Ejercicio 19.6** ★★☆. Demuestra que $\operatorname{ES}_p$ es creciente en $p$ y que $\operatorname{ES}_0=E[L]$.

**Pista.** El promedio de una función creciente sobre $[p,1]$ sube al recortar el extremo izquierdo.

**Solución.** Con $Q$ creciente, sea $A(p)=\frac1{1-p}\int_p^1Q$. Para $p<p'$, $\int_p^1Q=\int_p^{p'}Q+\int_{p'}^1Q\le(p'-p)Q(p')+\int_{p'}^1Q$, y como $Q(p')\le A(p')$, queda $(1-p)A(p)\le(p'-p)A(p')+(1-p')A(p')=(1-p)A(p')$. En $p=0$, $\int_0^1Q(u)\,du=E[Q(U)]=E[L]$.

**Ejercicio 19.7** ★★★. Con $n$ estados y $p_i>0$, demuestra que $\frac1a\ln E_P[e^{aL}]=\max_q\{E_q[L]-\frac1aH(q\mid p)\}$, donde $H(q\mid p)=\sum q_i\ln(q_i/p_i)$. ¿Qué $q$ alcanza el máximo?

**Pista.** Jensen aplicado al logaritmo, sobre los $i$ con $q_i>0$.

**Solución.** $aE_q[L]-H=\sum q_i\ln\frac{p_ie^{aL_i}}{q_i}\le\ln\sum_{q_i>0}p_ie^{aL_i}\le\ln E_P[e^{aL}]$. Hay igualdad si $p_ie^{aL_i}/q_i$ es constante, es decir, $q_i=p_ie^{aL_i}/E_P[e^{aL}]$: la medida inclinada de Esscher con $h=a$ del [cap. 3](https://aaramirez.github.io/mate-teoria-del-riesgo/03-principios-de-prima.html).

**Ejercicio 19.8** ★★★. $X$ e $Y$ son comonótonas si $X=Q_X(U)$ e $Y=Q_Y(U)$ con la misma uniforme $U$. Demuestra que toda medida espectral es aditiva sobre ellas.

**Pista.** Una función creciente y continua por la izquierda de $U$ es su propia función cuantil.

**Solución.** $X+Y=(Q_X+Q_Y)(U)$, y $Q_X+Q_Y$ es creciente y continua por la izquierda, así que es la función cuantil de $X+Y$: $\operatorname{VaR}_u(X+Y)=\operatorname{VaR}_u(X)+\operatorname{VaR}_u(Y)$. Al integrar contra $\phi$, $\rho_\phi(X+Y)=\rho_\phi(X)+\rho_\phi(Y)$.

## Con la IA

### Prompt para la IA: Ayúdame a auditar una medida de riesgo

```
Te voy a describir la regla con la que calculo el capital de una cartera. Sin decirme de entrada si es coherente, pídeme que proponga para cada axioma una prueba; si no encuentro un contraejemplo, ayúdame a construirlo o a demostrar que no existe. Luego explica qué cambiaría si usara el expected shortfall en su lugar.
```

## La idea clave

Una medida de riesgo coherente es monótona, invariante por traslación, homogénea y subaditiva; equivale a un cono de posiciones aceptables y al peor valor esperado entre varios escenarios. El VaR cumple tres axiomas y falla el cuarto con pérdidas tan sencillas como dos bonos; el ES los cumple todos, porque es un mínimo convexo, y también lo hacen las distorsiones cóncavas, que son mezclas de ES.

*Una medida de riesgo coherente premia la diversificación; el VaR no siempre lo hace.*

## Pruébate

### Pruébate

- **¿Cuáles son los cuatro axiomas?**
  Respuesta: Monotonía, invariancia por traslación, homogeneidad positiva y subaditividad.
- **¿Cuánto vale $\rho(c)$ para una pérdida segura $c$ en una medida coherente?**
  Respuesta: $c$.
- **¿Qué axioma falla el VaR?**
  Respuesta: La subaditividad.
- **¿Qué problema de mínimo calcula el ES?**
  Respuesta: $\min_c\{c+E[(L-c)_+]/(1-p)\}$, alcanzado en el VaR.
- **¿Por qué con átomos el ES no es $E[L\mid L>\operatorname{VaR}]$?**
  Respuesta: Porque solo la parte del átomo que cae en la cola de probabilidad $1-p$ debe contarse.
- **¿Qué dice el teorema de representación?**
  Respuesta: Que toda medida coherente es el máximo de esperanzas sobre un conjunto de probabilidades.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué significa que una medida de riesgo sea elicitable y por qué el ES no lo es por sí solo?
   Pista: busca «elicitability expected shortfall».
2. ¿Cómo se hace un *backtesting* de un modelo que entrega ES si solo se observan pérdidas diarias?
   Pista: busca «backtesting expected shortfall Acerbi Szekely».
3. ¿Qué es la medida de riesgo de Choquet y cómo se relaciona con las distorsiones?
   Pista: busca «Choquet integral distortion risk measure».
4. ¿Cuándo el VaR sí es subaditivo en la cola para colas pesadas?
   Pista: busca «VaR subadditivity regularly varying tail».

## Para saber más

### Para saber más

- [Artzner, Delbaen, Eber y Heath, Coherent Measures of Risk](https://people.math.ethz.ch/~delbaen/ftp/preprints/CoherentMF.pdf) · el artículo de los axiomas y de la representación (versión de autor, PDF)
- [Acerbi y Tasche, On the coherence of Expected Shortfall](https://arxiv.org/abs/cond-mat/0104295) · por qué la definición del ES con saltos importa
- [Rockafellar y Uryasev, Conditional value-at-risk for general loss distributions](https://sites.math.washington.edu/~rtr/papers/rtr179-CVaR1.pdf) · el mínimo que define el ES, en el caso general
- [Wang, Premium calculation by transforming the layer premium density](https://www.casact.org/library/astin/vol26no1/71.pdf) · la transformada de riesgos proporcionales aplicada a primas
- [Basilea, MAR33: modelos internos](https://www.bis.org/committees/bcbs/basel-framework/81333/chapter.pdf) · el ES al 97,5 % en el marco de riesgo de mercado
- [Basilea, documento consultivo de 2012](https://www.bis.org/publ/bcbs219.htm) · la propuesta de pasar del VaR al ES
- [Basilea, segundo documento consultivo, de 2013](https://www.bis.org/publ/bcbs265.htm) · la versión siguiente de la propuesta
- [Medida de riesgo coherente (Wikipedia)](https://en.wikipedia.org/wiki/Coherent_risk_measure) · resumen de los axiomas y ejemplos, en inglés
- [Riesgo financiero (temario)](https://aaramirez.github.io/mate-riesgo-financiero/temario.html) · VaR a fondo, cópulas y asignación de capital

---

# Agregación del capital de solvencia: módulos, correlaciones y diversificación

*Mutual Ejemplo necesita 60 000 para sus inversiones, 15 000 por si falla quien le debe, 10 000 por vida, 20 000 por salud y 90 000 por sus seguros de automóvil. Sumados son 195 000. La fórmula estándar de Solvencia II dice que bastan 134 722, porque no todo sale mal a la vez. Este capítulo explica de dónde sale esa raíz cuadrada, cuándo es exacta, cuándo se queda corta y qué pasa si los fondos propios no alcanzan.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html.

El material de Matemática está en proceso de curado: puede tener errores.

El curso ha medido riesgos uno por uno: siniestros, reaseguro, ruina, extremos, y en los capítulos [18](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html) y [19](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html), las medidas que los resumen: el **VaR** (*value at risk*, valor en riesgo: un cuantil de la pérdida) y el **ES** (*expected shortfall*, la pérdida media más allá del cuantil). Queda la pregunta que un consejo de administración hace primero: ¿cuánto capital necesita **toda** la compañía? Sumar el capital de cada riesgo supone que todos salen mal a la vez. Restar por diversificación exige saber cómo dependen entre sí.

> **Imagínalo así.** Una familia con un fondo para emergencias no aparta dinero suficiente para pagar en el mismo mes una avería del auto, una operación y el techo nuevo, porque rara vez coinciden. Pero si una tormenta puede romper el techo y el auto a la vez, la cuenta cambia. Cuánto se ahorra depende de qué tan juntas vienen las malas noticias.

**Observación 20.1** (El caso de Mutual Ejemplo). Mutual Ejemplo es una mutual de 500 vehículos, propiedad de sus socios; Belisario Montilla es su actuario. En el año en curso (2027) sus capitales por módulo son: mercado 60 000, contraparte 15 000, vida 10 000 (el seguro de grupo), salud 20 000 (accidentes) y no vida 90 000, con fondos propios de 200 000. Son **montos dados** para este ejemplo: no se derivan de los capítulos anteriores. Los datos son ficticios, y una mutual de este tamaño probablemente quedaría fuera de la Directiva, que excluye a las aseguradoras muy pequeñas (artículo 4); aquí se usa como ejercicio.

## Del capital de un riesgo al de la compañía: el SCR como VaR al 99,5 % a un año

En la Unión Europea (UE), el régimen de **Solvencia II** (Directiva 2009/138/CE) pide a la aseguradora un **capital de solvencia obligatorio** (**SCR**, *Solvency Capital Requirement*). El artículo 101 lo define: debe corresponder al **valor en riesgo de los fondos propios básicos**, con un nivel del **99,5 %** a **un año**. En palabras: el capital que aguanta las pérdidas de un año salvo en uno de cada 200.

**Definición 20.2** (capital de solvencia). Sea $\Delta$ la pérdida de fondos propios en un año (lo que valían hoy menos lo que valdrán, descontado). Si $L=\Delta-E[\Delta]$ es la **pérdida no esperada**,

$$
\operatorname{SCR}=\operatorname{VaR}_{0,995}(L)=\operatorname{VaR}_{0,995}(\Delta)-E[\Delta].\tag{20.1}
$$

La Directiva pide que el SCR cubra las pérdidas **no esperadas**: la parte esperada ya está en las provisiones y en la prima. Además, la compañía debe tener **fondos propios admisibles** que lo cubran en todo momento.

*Diagrama: **El SCR en la distribución.** Desde la pérdida esperada hasta el cuantil del 99,5 %.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#20-diagrama-1))

Para la cartera de automóvil, el total $S$ tiene media 75 000 y cuantil 99,5 % de 111 200 ([cap. 7](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html)): solo por el azar de los siniestros, la pérdida no esperada sería 36 200. Un módulo real incluye además el riesgo de que las provisiones se queden cortas, las catástrofes y los errores de los parámetros; por eso los 90 000 del módulo de no vida son un dato aparte.

## La fórmula estándar de Solvencia II: módulos, submódulos y la raíz de una forma cuadrática con matriz de correlación

Calcular la distribución conjunta de todos los riesgos es difícil. La **fórmula estándar** (*standard formula*) la sustituye por una receta por piezas. El artículo 103 descompone:

$$
\operatorname{SCR}=\operatorname{BSCR}+\operatorname{SCR}_{\text{op}}+\operatorname{Adj},\tag{20.2}
$$

el **SCR básico** (**BSCR**, *Basic Solvency Capital Requirement*), el capital por **riesgo operacional** y un **ajuste** por la capacidad de absorber pérdidas de las provisiones y de los impuestos diferidos. El SCR básico junta al menos cinco módulos: **no vida**, **vida**, **salud**, **mercado** e **incumplimiento de la contraparte** (*counterparty default*). El reglamento delegado añade un módulo para los activos intangibles.

*Diagrama: **La estructura.** Cada módulo se arma de submódulos, que también se agregan.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#20-diagrama-2))

Los módulos se agregan con la **raíz de una forma cuadrática**:

**Definición 20.3** (agregación estándar). Con $s=(s_1,\dots,s_n)$ los capitales por módulo ($s_i\ge0$) y $R=(\rho_{ij})$ una matriz de correlación,

$$
\operatorname{SCR}_{\text{agr}}=\sqrt{\sum_{i=1}^n\sum_{j=1}^n\rho_{ij}\,s_i\,s_j}=\sqrt{s^\top Rs}.\tag{20.3}
$$

El anexo IV de la Directiva fija $R$ para los cinco módulos:

*Diagrama: **La matriz del anexo IV.** Vida y salud no se correlacionan con no vida; contraparte y no vida, sí y más que el resto.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#20-diagrama-3))

En este capítulo, $\operatorname{SCR}_{\text{agr}}$ es el SCR básico de los cinco módulos, sin riesgo operacional, ajuste ni intangibles; para abreviar lo llamamos SCR, como en los datos de la mutual. Con sus montos, $Rs=(93\,750;\,82\,500;\,33\,750;\,41\,250;\,112\,500)$, $s^\top Rs=18\,150$ millones y

$$
\operatorname{SCR}=\sqrt{18\,150\,000\,000}=134\,722,
$$

frente a 195 000 de la suma. La diversificación vale 60 278, un 30,9 % de la suma.

*Diagrama: **Del vector al número.** Los capitales, la matriz, el producto y la raíz.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#20-diagrama-4))

Dentro de cada módulo se repite la idea con submódulos (por ejemplo, en mercado: tipos de interés, acciones, inmuebles, diferencial de crédito, divisa y concentración) y con sus propias matrices. Y las cifras cambian. Desde el 30 de enero de 2027, el año del ejemplo, se aplican la Directiva (UE) 2025/2 y el Reglamento delegado (UE) 2026/269: entre otras cosas, baja del 50 % al 25 % la correlación entre el riesgo de diferencial y el de tipos de interés a la baja dentro del módulo de mercado, y la tasa de costo de capital del margen de riesgo pasa al 4,75 %. La matriz de los cinco módulos del anexo IV no cambia con esa Directiva.

*Diagrama: **El ahorro de la diversificación.** Los cinco módulos suman 195 000; la matriz descuenta 60 278.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#20-diagrama-5))

> **Laboratorio interactivo: Matriz de correlación: mueve las correlaciones entre módulos y mira el SCR total y el beneficio de diversificación**
>
> Hay un deslizador por cada par de módulos. Empiezan en la matriz del anexo IV, que da 134 722. ¿Qué correlación, subida en 0,25, encarece más el capital? Antes de mover nada, elige tu apuesta y pulsa «Comprobar». La lectura marca el valor propio menor: si se vuelve negativo, la matriz deja de ser posible.
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#20-lab-1

## Por qué la fórmula es exacta para riesgos normales o elípticos y aproximada para los demás (demostración)

La raíz cuadrática no es arbitraria: es la desviación típica de una suma, y para ciertas familias de distribuciones el VaR es proporcional a la desviación.

**Definición 20.4** (distribución elíptica). Un vector $Y$ de $\mathbb R^k$ es **esférico** si $OY$ tiene la misma distribución que $Y$ para toda matriz ortogonal $O$. Un vector $X$ es **elíptico** (*elliptical*) si $X\stackrel{d}{=}\mu+AY$ con $Y$ esférico. Se llama $\Sigma=AA^\top$ a la matriz de dispersión; cuando las varianzas existen, es proporcional a la matriz de covarianzas. La normal multivariante y la $t$ multivariante son elípticas.

**Lema 20.5** (proyección de un esférico). Si $Y$ es esférico, para todo vector $a$ se cumple $a^\top Y\stackrel{d}{=}\lVert a\rVert\,Y_1$, con $Y_1$ la primera coordenada.

**Demostración · [Lema 20.5](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#tr20-lema).** Si $a=0$ es evidente. Si no, existe una matriz ortogonal $O$ cuya primera columna es $u=a/\lVert a\rVert$ (se completa a una base ortonormal). Entonces $O^\top u=e_1$ y $u^\top Y=(Oe_1)^\top Y=e_1^\top(O^\top Y)$. Como $O^\top$ es ortogonal, $O^\top Y\stackrel{d}{=}Y$, así que $u^\top Y\stackrel{d}{=}Y_1$. Se multiplica por $\lVert a\rVert$. $\blacksquare$

∎

**Teorema 20.6** (la raíz es exacta para elípticos). Sea $X=(X_1,\dots,X_n)$ elíptico, con $X_i$ la pérdida del módulo $i$ y $E|Y_1|<\infty$ (así $E[X]=\mu$), y sea $p>\frac12$. Con $s_i=\operatorname{VaR}_p(X_i-\mu_i)$ y $\rho_{ij}=\Sigma_{ij}/\sqrt{\Sigma_{ii}\Sigma_{jj}}$, si $\Sigma_{ii}>0$,

$$
\operatorname{VaR}_p\Bigl(\sum_i(X_i-\mu_i)\Bigr)=\sqrt{\sum_{i,j}\rho_{ij}\,s_i\,s_j}.\tag{20.4}
$$

**Demostración · [Teorema 20.6](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#tr20-exacta).** Escribe $X-\mu\stackrel{d}{=}AY$. La pérdida del módulo $i$ es $a_i^\top Y$, con $a_i^\top$ la fila $i$ de $A$. Por el lema, $X_i-\mu_i\stackrel{d}{=}\lVert a_i\rVert Y_1$ con $\lVert a_i\rVert^2=\Sigma_{ii}$. La suma es $(\mathbf 1^\top A)Y\stackrel{d}{=}\lVert A^\top\mathbf 1\rVert Y_1$, con $\lVert A^\top\mathbf 1\rVert^2=\mathbf 1^\top\Sigma\mathbf 1=\sum_{i,j}\Sigma_{ij}$.

$Y_1$ es simétrica (con $O=-I$), así que para $p>\frac12$ su cuantil $v=\operatorname{VaR}_p(Y_1)$ es no negativo, y el VaR es homogéneo ([cap. 19](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html)). Por tanto $s_i=\sqrt{\Sigma_{ii}}\,v$ y

$$
\operatorname{VaR}_p\Bigl(\sum(X_i-\mu_i)\Bigr)=v\sqrt{\sum_{i,j}\Sigma_{ij}}=\sqrt{\sum_{i,j}\rho_{ij}\,(\sqrt{\Sigma_{ii}}v)(\sqrt{\Sigma_{jj}}v)}=\sqrt{\sum_{i,j}\rho_{ij}s_is_j}.
$$

$\blacksquare$

∎

Dos consecuencias. La primera: con pérdidas elípticas el VaR **sí** es subaditivo, porque $\rho_{ij}\le1$ da $\sqrt{s^\top Rs}\le\sum s_i$. La segunda: la demostración no usó nada del VaR salvo que es homogéneo y depende de la distribución, así que vale también para el ES. Nótese además que la $t$ multivariante tiene dependencia en la cola y aun así cumple la fórmula: el problema no es la cola en sí, sino salirse de la familia elíptica.

*Diagrama: **Los capitales como vectores.** El ángulo entre dos módulos es el arco coseno de su correlación.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#20-diagrama-6))

Fuera de la familia no hay garantía. Con dos bonos de 100 independientes, cada uno con probabilidad de impago 0,004 (y midiendo el VaR sin restar la media), cada uno tiene $\operatorname{VaR}_{0,995}=0$ y la suma, 100: con dos capitales nulos, cualquier matriz da 0. Y la correlación lineal no basta para describir la dependencia: dos pérdidas lognormales comonótonas (suben juntas siempre) con dispersiones distintas tienen correlación lineal menor que 1, aunque su capital es exactamente la suma (ejercicio 6).

> **Laboratorio interactivo: Fórmula frente a simulación: con riesgos de colas pesadas, compara la raíz cuadrática con el cuantil 99,5 % simulado de la suma**
>
> Cada módulo se simula con su capital: normal, $t$ multivariante, lognormal (unida con una cópula normal o con una $t$, las dos calibradas a la correlación lineal de la matriz) o Pareto en no vida. Antes de simular, apuesta si la fórmula queda por encima o por debajo. El laboratorio corre 40 000 años con semilla y dibuja la suma, la fórmula y el cuantil simulado, con su error estándar. ¿En qué casos se queda corta la fórmula por más que el error de la simulación?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#20-lab-2

## Beneficio de diversificación y sus límites: matrices que no son semidefinidas positivas, correlación en la cola y riesgos que se suman

**Proposición 20.7** (nunca más que la suma). Si $s_i\ge0$ y $\rho_{ij}\le1$, entonces $\sqrt{s^\top Rs}\le\sum_is_i$, con igualdad si y solo si $\rho_{ij}=1$ para todo par con $s_i s_j>0$.

**Demostración · [Proposición 20.7](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#tr20-suma).** $\bigl(\sum s_i\bigr)^2-s^\top Rs=\sum_{i,j}(1-\rho_{ij})s_is_j$, una suma de términos no negativos (se supone $s^\top Rs\ge0$ para que la raíz exista). Es cero exactamente cuando todos son cero. $\blacksquare$

∎

El **beneficio de diversificación** es $D=\sum_is_i-\sqrt{s^\top Rs}$. Con correlaciones nulas, la mutual tendría $\sqrt{\sum s_i^2}=111\,467$; con todas iguales a 1, 195 000. Entre esos extremos, cada correlación que se supone es dinero: subir la de mercado con no vida de 0,25 a 0,5 cuesta 9 673 de capital.

Pero $R$ no puede ser cualquiera.

**Proposición 20.8** (una matriz de correlación es semidefinida positiva). La matriz de correlación de variables con varianzas finitas y positivas cumple $a^\top Ra\ge0$ para todo $a$.

**Demostración · [Proposición 20.8](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#tr20-psd).** Con $Z_i=(X_i-E[X_i])/\sigma(X_i)$, $E[Z_iZ_j]=\rho_{ij}$ y

$$
a^\top Ra=E\Bigl[\Bigl(\sum_ia_iZ_i\Bigr)^2\Bigr]\ge0.
$$

$\blacksquare$

∎

Una matriz que no cumple esto es **imposible**: ningún conjunto de riesgos tiene esas correlaciones. Ocurre al llenarla par por par, con juicio experto. Por ejemplo, $\rho_{12}=\rho_{13}=0{,}9$ y $\rho_{23}=0$: si el riesgo 1 sube casi igual que el 2 y que el 3, el 2 y el 3 no pueden ser independientes. Sus valores propios son $-0{,}27$; 1 y 2,27. Para tres riesgos, con $a=\rho_{12}$, $b=\rho_{13}$, $c=\rho_{23}$ entre $-1$ y 1, la condición es

$$
1+2abc-a^2-b^2-c^2\ge0 .\tag{20.5}
$$

Con $\rho=-0{,}9$ entre los tres, $\mathbf 1^\top R\,\mathbf 1=3-6\cdot0{,}9=-2{,}4$: la fórmula pediría la raíz de un número negativo. Con correlaciones no negativas la raíz existe siempre, lo que es peor, porque da un número sin avisar: con los capitales de mercado, contraparte y no vida y la matriz imposible de arriba, sale 152 529. La matriz del anexo IV sí es válida: sus valores propios son 0,40; 0,75; 0,75; 1,17 y 1,93.

*Diagrama: **Lo que se puede elegir.** Fijada una correlación, las otras dos deben caer dentro de una elipse.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#20-diagrama-7))

> **Laboratorio interactivo: Matriz imposible: elige correlaciones y mira cuándo deja de ser semidefinida positiva y el SCR pierde sentido**
>
> Arrastra el punto (o usa los deslizadores) para fijar $\rho_{12}$ y $\rho_{13}$, y elige $\rho_{23}$. Antes de revelar, apuesta si la matriz es posible; para apostar de nuevo con la región oculta, pulsa «Nueva apuesta». La región verde es la de las matrices válidas; la lectura da los valores propios, $s^\top Rs$ y el SCR. ¿Qué pasa con la región cuando $\rho_{23}$ se acerca a 1?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#20-lab-3

El segundo límite es la **correlación en la cola**. La correlación lineal resume la dependencia en todo el rango; lo que arruina es la dependencia en los extremos. El tercero es que **no todo se diversifica**: el capital operacional se suma fuera de la raíz, y los fondos segregados (*ring-fenced funds*) no pueden compensar riesgos de otras partes del negocio.

## Capital por modelo interno: simular la distribución conjunta de las pérdidas y leer el cuantil

La Directiva permite sustituir la fórmula estándar, entera o en parte, por un **modelo interno** (*internal model*) aprobado por el supervisor (artículo 112). Los artículos 120 a 125 exigen que se use en la gestión, cumpla normas de calidad estadística y de calibración, explique las ganancias y pérdidas, se valide y esté documentado. Cuando es posible, el SCR se lee directamente de la distribución simulada con el VaR al 99,5 % (artículo 122).

*Diagrama: **Un modelo interno.** De los factores de riesgo al cuantil, con validación.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#20-diagrama-8))

La parte difícil no es el cuantil sino la dependencia: con marginales y una **cópula** (*copula*, la función que une las distribuciones marginales en una conjunta) se arma la distribución de todos los riesgos. Las cópulas se estudian en [Matemática del riesgo financiero](https://aaramirez.github.io/mate-riesgo-financiero/temario.html).

## Dependencia en las colas y reparto del capital entre líneas de negocio: las cópulas y la asignación de Euler están en Matemática del riesgo financiero

**Definición 20.9** (dependencia en la cola superior). Para $U$ y $V$ los niveles (cuantiles) de dos riesgos, el coeficiente de **dependencia en la cola superior** (*upper tail dependence*) es $\lambda_U=\lim_{u\to1}P(V>u\mid U>u)$, cuando existe.

Con cópula gaussiana y correlación menor que 1, $\lambda_U=0$: en el límite extremo los riesgos se comportan como independientes. Con cópula $t$ de $\nu$ grados de libertad,

$$
\lambda_U=2\,t_{\nu+1}\Bigl(-\sqrt{\tfrac{(\nu+1)(1-\rho)}{1+\rho}}\Bigr),\tag{20.6}
$$

donde $t_{\nu+1}$ es la función de distribución de la $t$. Aquí $\rho$ es el parámetro de la cópula, que no es la correlación lineal de las pérdidas. Con $\nu=4$, $\lambda_U$ vale 0,14 si $\rho=0{,}25$ y 0,25 si $\rho=0{,}5$: aun con $\rho=0$ es positivo. Como la fórmula estándar solo usa correlaciones, no distingue una cópula de la otra. Eso no dice cuál de las dos pide más capital: el coeficiente describe el límite $u\to1$, no un cuantil concreto como el del 99,5 %.

*Diagrama: **La misma correlación lineal, distintas colas.** Dos lognormales con $\sigma=0{,}5$ y correlación lineal 0,5: con la cópula $t$ hay más puntos donde los dos riesgos están a la vez en su peor 10 %.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#20-diagrama-9))

> **Laboratorio interactivo: Dependencia en la cola: con la misma correlación lineal, mira cómo cambia el cuantil 99,5 % de la suma**
>
> Dos riesgos, el de no vida y el de mercado, con marginales lognormales de la misma $\sigma$. El laboratorio calibra la cópula gaussiana y la $t$ para que las dos tengan la correlación lineal que elijas y calcula el cuantil por integración numérica, sin azar. Apuesta cuál pide más capital con $\sigma=0{,}5$; después mira la esquina superior de cada nube, sube $\sigma$ hasta 1,5 y apuesta otra vez. ¿Qué pasa al subir los grados de libertad?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#20-lab-4

Con correlación lineal 0,25 y $\nu=4$, la integración da $112\,346$ (normal) y $118\,708$ ($t$) con $\sigma=0{,}5$; $115\,074$ y $116\,208$ con $\sigma=1$; y $125\,096$ y $119\,896$ con $\sigma=1{,}5$. Con marginales poco asimétricas pide más la $t$; con muy asimétricas, el orden se invierte. Influye que igualar la correlación lineal mueve los dos parámetros en sentidos opuestos: con $\sigma=1{,}5$, la normal necesita 0,506 y la $t$, 0,188.

### Práctica (en la terminal): NumPy: la fórmula estándar contra una simulación con marginales lognormales

En la carpeta `riesgo` del [cap. 1](https://aaramirez.github.io/mate-teoria-del-riesgo/01-utilidad-esperada.html), con el entorno activado, descarga de nuevo `tr.py` (trae los capitales y la matriz) y guarda el guion como `scr_modulos.py`.

```
# Windows
.venv\Scripts\Activate.ps1
curl.exe -O https://aaramirez.github.io/mate-teoria-del-riesgo/datos/tr.py
python scr_modulos.py

# macOS y Linux
source .venv/bin/activate
curl -O https://aaramirez.github.io/mate-teoria-del-riesgo/datos/tr.py
python scr_modulos.py
```

```
# SCR de la fórmula estándar contra el cuantil 99,5 % de una simulación
import numpy as np
import matplotlib.pyplot as plt
from scipy import optimize, stats
from tr import SCR_MOD, CORR, MODULOS

rng = np.random.default_rng(2026)
N, p, gl = 500_000, 0.995, 4
formula = np.sqrt(SCR_MOD @ CORR @ SCR_MOD)

malla_t = np.sinh(np.linspace(-9, 9, 20_001))               # tabla t -> normal, fina en el centro
malla_z = np.where(malla_t < 0, stats.norm.ppf(stats.t.cdf(malla_t, gl)),
                   stats.norm.isf(stats.t.sf(malla_t, gl)))

def corr_t(r, sigma):
    """Correlación lineal de dos lognormales unidas con una cópula t de parámetro r (integral, sin azar)."""
    w = np.linspace(-9, 9, 801)
    t, dt = np.sinh(w), np.cosh(w) * (w[1] - w[0])
    otra = r * t[:, None] + np.sqrt((gl + t[:, None]**2) * (1 - r * r) / (gl + 1)) * t    # la segunda t, dada la primera
    g = lambda x: np.exp(sigma * np.interp(x, malla_t, malla_z)) - np.exp(sigma**2 / 2)
    cov = (stats.t.pdf(t, gl) * dt * g(t)) @ g(otra) @ (stats.t.pdf(t, gl + 1) * dt)
    return cov / (np.exp(sigma**2) * np.expm1(sigma**2))

def matriz(sigma, copula):
    """Matriz de la cópula para que la correlación lineal de las pérdidas sea CORR."""
    if copula == "normal":
        Rz = np.log1p(CORR * np.expm1(sigma**2)) / sigma**2
    else:                                  # se busca el parámetro r de cada correlación: 0; 0,25 y 0,5
        r = {c: optimize.brentq(lambda x: corr_t(x, sigma) - c, -0.9, 0.99) for c in (0, 0.25, 0.5)}
        Rz = np.vectorize(lambda c: r.get(c, 1.0))(CORR)
    np.fill_diagonal(Rz, 1)
    return Rz

def simula(sigma, copula):
    """Pérdidas lognormales: cada módulo solo tiene capital SCR_MOD[i] y la correlación lineal es CORR."""
    z995 = 2.5758293035489004
    escala = SCR_MOD / (np.exp(sigma * z995) - np.exp(sigma**2 / 2))     # e^mu
    Rz = matriz(sigma, copula)
    if np.linalg.eigvalsh(Rz)[0] < 0:
        raise ValueError(f"con sigma = {sigma} no hay cópula {copula} con esas correlaciones")
    Z = rng.standard_normal((N, 5)) @ np.linalg.cholesky(Rz).T
    if copula == "t":                      # un factor común para todos: colas que caen juntas
        T = Z / np.sqrt(rng.chisquare(gl, N) / gl)[:, None]
        Z = np.interp(T, malla_t, malla_z)     # pasa de t a normal (mismo cuantil), por tabla
    L = escala * (np.exp(sigma * Z) - np.exp(sigma**2 / 2))   # pérdida inesperada (media 0)
    return L

def capital(S):
    """Cuantil p simulado y su error estándar (cuánto cambiaría con otra semilla)."""
    e = np.sqrt(p * (1 - p) / N)
    abajo, q, arriba = np.quantile(S, [p - e, p, p + e])
    return q, (arriba - abajo) / 2

print(f"fórmula estándar: {formula:,.0f}; suma de módulos: {SCR_MOD.sum():,.0f}")
print(f"{'sigma':>5} {'cópula':>7} {'capital simulado':>17} {'error':>6} {'fórmula / simulado':>19} {'corr. muestral mercado-no vida':>30}")
sigmas = (0.1, 0.5, 1.0, 1.5)
res = {}
for copula in ("normal", "t"):
    for s in sigmas:
        L = simula(s, copula)
        res[copula, s], error = capital(L.sum(axis=1))
        corr = np.corrcoef(L[:, 0], L[:, 4])[0, 1]
        print(f"{s:5.2f} {copula:>7} {res[copula, s]:17,.0f} {error:6,.0f} {formula / res[copula, s]:19.3f} {corr:30.3f}")
    print("   capital de cada módulo por separado (sigma 1,5):", np.round(np.quantile(L, p, axis=0), -2))

for copula in ("normal", "t"):
    plt.plot(sigmas, [res[copula, s] for s in sigmas], "o-", label=f"simulado, cópula {copula}")
plt.axhline(formula, color="k", ls="--", label="fórmula estándar")
plt.xlabel("sigma de las lognormales")
plt.ylabel("capital al 99,5 %")
plt.legend()
plt.savefig("scr_simulado.png", dpi=120)
plt.show()
```

1. Con la semilla 2026, el guion imprime 131 372; 122 549; 127 312 y 138 998 con la cópula normal y $\sigma=0{,}1$; 0,5; 1; 1,5, y 143 269; 132 777; 129 913 y 134 847 con la cópula $t$. El error estándar va de unos 460 a 1 340.
2. Cada módulo por separado reproduce su capital (mercado cerca de 60 000, no vida cerca de 90 000): lo único que cambia es la forma de unirlos.
3. La cópula $t$ necesita otro parámetro para dar la misma correlación lineal: lo busca `corr_t`. Las matrices salen semidefinidas positivas en los ocho casos; con $\sigma=1{,}6$, la de la cópula normal ya no lo sería. La correlación muestral de la última columna oscila por el azar, más con colas pesadas.

**Qué observar:** la fórmula estándar pide 134 722. Se queda corta, por más que el error, con la cópula $t$ y $\sigma=0{,}1$ (un 6 %) y con la cópula normal y $\sigma=1{,}5$ (un 3 %). Con $t$ y $\sigma=1{,}5$ empata (cociente 0,999), y en los otros casos pide de más, hasta un 10 %. Con la misma correlación lineal, la $t$ pide más capital que la normal con $\sigma=0{,}1$; 0,5 y 1 (con 1, por poco), y menos con 1,5.

**Reparto del capital.** El SCR es de la compañía, pero cada línea quiere saber cuánto «consume». La **asignación de Euler** reparte $\operatorname{SCR}$ en partes $c_i=s_i(Rs)_i/\operatorname{SCR}$, que suman el total porque la raíz es homogénea de grado 1. Para la mutual: mercado 41 753, contraparte 9 186, vida 2 505, salud 6 124 y no vida 75 155. Vida pide 10 000 solo y 2 505 dentro del conjunto. La teoría de la asignación (y por qué esa regla y no otra) está en [Matemática del riesgo financiero](https://aaramirez.github.io/mate-riesgo-financiero/temario.html).

## Del SCR al índice de solvencia y al capital mínimo (MCR)

El **índice de solvencia** (*solvency ratio*) es el cociente entre los fondos propios admisibles y el SCR. Con 200 000 de fondos propios, la mutual tiene $200\,000/134\,722=148{,}5\,\%$.

Hay un segundo umbral, más bajo: el **capital mínimo obligatorio** (**MCR**, *Minimum Capital Requirement*). El artículo 129 pide calcularlo con una fórmula lineal sencilla, sobre provisiones, primas y otras variables, calibrada al VaR al **85 %** a un año, con un piso absoluto en euros, y que **no baje del 25 % ni suba del 45 % del SCR**. Para la mutual, ese corredor va de 33 680 a 60 625; el valor exacto requeriría las variables de la fórmula lineal, que aquí no hay.

Las consecuencias (artículos 138 y 139) se escalonan: si no se cubre el SCR, se informa al supervisor y se presenta en dos meses un **plan de recuperación**, con seis meses para restablecer la cobertura (ampliables en tres); si no se cubre el MCR, un **plan de financiamiento a corto plazo** en un mes y tres meses para restablecerlo, y el supervisor puede llegar a retirar la autorización (artículo 144).

*Diagrama: **La escalera.** Los fondos propios frente a los dos umbrales.* ([ver el diagrama](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#20-diagrama-10))

> **Laboratorio interactivo: Índice de solvencia: mueve los fondos propios y los módulos y mira cuándo baja del 100 %**
>
> Empieza con 200 000 de fondos propios y los cinco módulos de la mutual. Sube un módulo, por ejemplo mercado, o baja los fondos. La lectura indica el índice, el corredor del MCR y qué pasaría. ¿Cuánto tendría que crecer el capital de no vida para que el índice cayera a 100 %?
>
> Se usa en la página: https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#20-lab-5

> **En la práctica.** El cálculo de la fórmula estándar lo hacen sistemas que reúnen posiciones, provisiones y primas y producen las plantillas de reporte al supervisor. Los modelos internos son proyectos grandes, con validación independiente. **EIOPA** (*European Insurance and Occupational Pensions Authority*, la autoridad europea de seguros y pensiones) publica guías y datos agregados del sector. Desde 2027, la revisión de Solvencia II cambia partes de la fórmula, así que las herramientas y las calibraciones deben actualizarse.

## Ejercicios

**Ejercicio 20.1** ★☆☆. Con dos módulos, $s=(30\,000,\,40\,000)$, calcula el SCR agregado con $\rho=0$; 0,5 y 1.

**Pista.** Es $\sqrt{s_1^2+s_2^2+2\rho s_1s_2}$.

**Solución.** $\rho=0$: 50 000. $\rho=0{,}5$: $\sqrt{900+1\,600+1\,200}\cdot10^3=60\,828$. $\rho=1$: 70 000.

**Ejercicio 20.2** ★☆☆. La mutual pierde fondos propios hasta 160 000. ¿Cuál es su índice de solvencia? ¿Cubre el SCR y el MCR?

**Pista.** Divide entre 134 722; el MCR está como máximo en 60 625.

**Solución.** $160\,000/134\,722=118{,}8\,\%$. Cubre el SCR y, con margen, el MCR en cualquier punto del corredor.

**Ejercicio 20.3** ★★☆. Comprueba que las asignaciones de Euler $c_i=s_i(Rs)_i/\sqrt{s^\top Rs}$ suman el SCR y calcula la de vida.

**Pista.** $\sum_is_i(Rs)_i=s^\top Rs$. $(Rs)_{\text{vida}}=33\,750$.

**Solución.** $\sum c_i=s^\top Rs/\operatorname{SCR}=\operatorname{SCR}$. Vida: $10\,000\cdot33\,750/134\,722=2\,505$.

**Ejercicio 20.4** ★★☆. Para tres riesgos con la misma correlación $\rho$ entre cada par, ¿para qué $\rho$ es válida la matriz? Generaliza a $n$ riesgos.

**Pista.** Los valores propios de $(1-\rho)I+\rho\,\mathbf{11}^\top$ son $1-\rho$ (repetido) y $1+(n-1)\rho$.

**Solución.** Deben ser no negativos: $-\frac1{n-1}\le\rho\le1$. Con $n=3$, $\rho\ge-0{,}5$. Con muchos riesgos no puede haber correlaciones muy negativas entre todos.

**Ejercicio 20.5** ★★☆. Demuestra que si $X$ es elíptico, el ES de la suma centrada es $\sqrt{s^\top Rs}$ con $s_i=\operatorname{ES}_p(X_i-\mu_i)$.

**Pista.** En la demostración de [Teorema 20.6](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#tr20-exacta) solo se usó que la medida es homogénea positiva y depende de la distribución.

**Solución.** $X_i-\mu_i\stackrel{d}{=}\sqrt{\Sigma_{ii}}Y_1$ da $s_i=\sqrt{\Sigma_{ii}}\operatorname{ES}_p(Y_1)$, con $\operatorname{ES}_p(Y_1)\ge E[Y_1]=0$, y la suma es $\sqrt{\mathbf 1^\top\Sigma\mathbf 1}\,Y_1$. Sustituyendo sale la raíz.

**Ejercicio 20.6** ★★★. Sean $X_1=e^{\sigma_1Z}$ y $X_2=e^{\sigma_2Z}$ con la misma $Z$ normal estándar. Calcula su correlación lineal, evalúala con $\sigma_1=0{,}5$ y $\sigma_2=1{,}5$ y explica por qué su capital es, sin embargo, la suma.

**Pista.** $E[e^{aZ}]=e^{a^2/2}$.

**Solución.** $\operatorname{Cov}=e^{(\sigma_1^2+\sigma_2^2)/2}(e^{\sigma_1\sigma_2}-1)$ y $\operatorname{Var}(X_i)=e^{\sigma_i^2}(e^{\sigma_i^2}-1)$, así que $\rho=(e^{\sigma_1\sigma_2}-1)/\sqrt{(e^{\sigma_1^2}-1)(e^{\sigma_2^2}-1)}=0{,}72$. Ambas son funciones crecientes de $Z$ (comonótonas), y los cuantiles de una suma comonótona se suman, así que el VaR de la suma centrada es la suma de los VaR centrados ([cap. 19](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html), ejercicio 8). Una correlación de 0,72 en la raíz daría menos.

**Ejercicio 20.7** ★★★. Sea $R$ con $s^\top Rs<0$ para algún $s$. Demuestra que no existen variables de varianza finita con correlaciones $R$ y explica qué significa para una matriz con correlaciones no negativas que no sea semidefinida positiva.

**Pista.** Usa [Proposición 20.8](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html#tr20-psd).

**Solución.** Por la proposición, toda matriz de correlación cumple $a^\top Ra\ge0$; si algún $a$ da negativo, no es la de ningún conjunto de variables. Con entradas no negativas, $s^\top Rs\ge0$ para todo $s\ge0$, de modo que la fórmula devuelve un número aunque $R$ sea imposible: el $a$ que la delata tiene signos mezclados. Hay que comprobar los valores propios, no solo que la raíz exista.

## Con la IA

### Prompt para la IA: Revisa mis supuestos de dependencia

```
Voy a darte mis capitales por módulo y la matriz de correlación que uso. Antes de calcular, pregúntame de dónde sale cada número, comprueba que la matriz sea semidefinida positiva y propón tres escenarios de dependencia en la cola que la fórmula no captura. Después enséñame a verificar tus cuentas en Python sin darme los resultados de antemano.
```

## La idea clave

El SCR es el VaR al 99,5 % a un año de la pérdida no esperada de fondos propios. La fórmula estándar agrega los capitales por módulo como si fueran desviaciones típicas, con $\sqrt{s^\top Rs}$: es exacta para pérdidas elípticas y solo aproxima para las demás. La diversificación ahorra hasta que las correlaciones valen lo que se supone; una matriz imposible o una dependencia en la cola que la correlación no ve rompen la cuenta. El índice de solvencia compara los fondos propios con el SCR, y el MCR marca el umbral inferior.

*La fórmula estándar suma capitales como desviaciones estándar: la diversificación es real, pero solo tan grande como la correlación que se supone.*

## Pruébate

### Pruébate

- **¿Qué es el SCR según la Directiva?**
  Respuesta: El VaR al 99,5 % a un año de los fondos propios básicos.
- **¿Cuál es la fórmula de agregación?**
  Respuesta: $\sqrt{s^\top Rs}$.
- **¿Para qué distribuciones es exacta?**
  Respuesta: Para las elípticas, como la normal y la $t$ multivariante.
- **¿Cuándo la agregación es igual a la suma?**
  Respuesta: Cuando todas las correlaciones entre módulos con capital valen 1.
- **¿Qué condición debe cumplir una matriz de correlación?**
  Respuesta: Ser semidefinida positiva.
- **¿Entre qué valores está el MCR?**
  Respuesta: Entre el 25 % y el 45 % del SCR, y con un piso absoluto.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es el margen de riesgo de las provisiones técnicas y cómo se calcula?
   Pista: busca «Solvency II risk margin cost of capital».
2. ¿Cómo se calcula el riesgo de acciones con su «ajuste simétrico»?
   Pista: busca «Solvency II symmetric adjustment equity».
3. ¿Qué capital pide el Test de Solvencia Suizo (FINMA, el supervisor de Suiza) y con qué medida de riesgo?
   Pista: busca «Swiss Solvency Test expected shortfall FINMA».
4. ¿Cómo se proyecta la corrección de una matriz imposible a la matriz de correlación válida más cercana?
   Pista: busca «nearest correlation matrix Higham».

## Para saber más

### Para saber más

- [Directiva 2009/138/CE (Solvencia II)](https://publications.europa.eu/resource/celex/32009L0138) · artículos 101 a 105, 129, 138 y 139, y el anexo IV
- [Directiva (UE) 2025/2](https://publications.europa.eu/resource/celex/32025L0002) · la revisión, aplicable desde el 30 de enero de 2027
- [Reglamento delegado (UE) 2015/35](https://publications.europa.eu/resource/celex/32015R0035) · el detalle de módulos, submódulos y modelos internos (documento muy largo)
- [Reglamento delegado (UE) 2026/269](https://publications.europa.eu/resource/celex/32026R0269) · los cambios al reglamento delegado desde 2027
- [EIOPA: Solvencia II](https://www.eiopa.europa.eu/browse/regulation-and-policy/solvency-ii_en) · la autoridad europea de seguros
- [Coeficientes de dependencia en la cola](https://openturns.github.io/openturns/1.22/theory/data_analysis/tail_dependence.html) · definiciones y casos, en inglés
- [Cópula t y dependencia en la cola](https://arxiv.org/abs/0710.3959) · artículo con la fórmula para la cópula t
- [Matemática del riesgo financiero (temario)](https://aaramirez.github.io/mate-riesgo-financiero/temario.html) · cópulas y asignación de capital
