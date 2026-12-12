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

- Elige entre pares de loterías y mira construirse tu función de utilidad punto por punto
- San Petersburgo: juega miles de partidas y mira cómo el promedio no se estabiliza
- Jensen en una curva: mueve la lotería y mira la cuerda quedar bajo la utilidad cóncava y el equivalente cierto por debajo de la media
- La paradoja de Allais: elige entre dos pares de loterías y mira si tus elecciones violan el axioma de independencia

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

- Mueve la aversión al riesgo y el tamaño de la pérdida y mira la prima máxima separarse de la pérdida esperada
- Compara un seguro proporcional y uno con deducible de igual prima y mira cuál deja más utilidad
- Familias de utilidad lado a lado: compara la exponencial, la logarítmica y la de potencia y su aversión absoluta según la riqueza
- Zona de negociación: mueve la riqueza y la aversión del asegurador y mira el intervalo entre su prima mínima y la máxima del asegurado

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

- Elige una distribución de pérdida y compara las primas de cada principio en una sola gráfica
- Propiedades a prueba: elige un principio y una propiedad y mira el contraejemplo cuando no la cumple
- Transformada de Esscher: mueve h y mira la distribución reponderada inclinarse hacia la cola
- Recargo de seguridad: mueve el recargo y mira, en una cartera simulada con semilla, la frecuencia con que la prima no alcanza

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

- Convoluciona paso a paso las pérdidas de diez pólizas y mira la distribución agregada tomar forma
- Compara la distribución exacta con la normal y mira dónde falla: en la cola derecha
- El átomo en cero: mueve la probabilidad de siniestro y la severidad y mira la media y la varianza de la pérdida de una póliza
- Generatrices de probabilidades: multiplica las de las pólizas y mira el polinomio de la suma y sus coeficientes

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
- Mueve el deducible y mira la distribución del pago y su exceso medio
- Ajuste por máxima verosimilitud: ajusta cuatro familias a la misma muestra y compáralas en gráficos cuantil-cuantil
- Momentos que no existen: con una Pareto de α cercano a 2, mira la varianza muestral saltar sin estabilizarse en repeticiones con semilla
- Límite y coaseguro: agrega un tope y un porcentaje y mira la pérdida por pago y por siniestro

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

- Mezcla Poisson con parámetros distintos y mira aparecer la binomial negativa
- La clase (a, b, 0): mueve a y b y mira qué distribución resulta y cuándo deja de ser válida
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

- Panjer en vivo: mueve λ y la severidad y mira construirse la distribución agregada
- Compara la exacta con la normal y la gamma trasladada en el percentil que elijas
- Suma aleatoria: simula con semilla N y luego los montos y compara la media y la varianza de S con las fórmulas
- Cierre de la Poisson compuesta: suma dos carteras y mira que el resultado es otra Poisson compuesta con la severidad mezclada
- FFT frente a Panjer: mueve el tamaño de la malla y el relleno con ceros y mira la masa de la cola volver al inicio por aliasing hasta que las dos distribuciones coinciden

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

- Tarifa multiplicativa: activa variables tarifarias (edad, zona, potencia) y mira cambiar las relatividades y la prima de cinco perfiles
- Con y sin *offset*: ajusta la frecuencia ignorando la exposición y mira el sesgo en las pólizas de pocos meses
- Equilibrio de la cartera: compara la suma de las frecuencias ajustadas con los siniestros observados con enlace canónico y con otro enlace
- Tweedie: mueve el parámetro de potencia entre 1 y 2 y mira la masa en cero y la cola del costo por póliza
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
- Bayes y Bühlmann lado a lado: con Poisson-gamma, mira coincidir la prima bayesiana y la de credibilidad; cambia la previa a una no conjugada y mira separarse
- Fluctuación limitada: mueve la precisión y el nivel de confianza y mira cuántos siniestros exige la credibilidad completa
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
- Cuota parte frente a exceso de pérdida con la misma prima: compara las varianzas retenidas
- Excedente: fija el pleno y mira la proporción cedida de cada póliza según su suma asegurada
- *Stop loss*: mueve la prioridad y mira la prima de reaseguro y la varianza retenida en una misma gráfica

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

- Mueve el capital inicial y la retención y mira la probabilidad de insolvencia en la superficie que forman
- Insuficiencia en un período: mueve capital y prima y mira la parte de la cola de la pérdida que supera ambos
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
- Compara la probabilidad de ruina simulada con la cota de Lundberg
- El coeficiente de ajuste: mira la raíz de la ecuación de Lundberg como cruce de dos curvas y muévela con el recargo
- Condición de beneficio neto: baja el recargo a cero y mira todas las trayectorias arruinarse tarde o temprano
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
- Suma de siniestros Pareto: mira la fracción de la suma que aporta el mayor
- Contraejemplo: intenta calcular el coeficiente de ajuste con una Pareto y mira la generatriz de momentos crecer sin límite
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

- Toma máximos de bloques de una distribución que elijas y mira su histograma normalizado acercarse a una GEV
- Normalizar el máximo: mueve las constantes de centrado y escala y mira cuándo la distribución del máximo deja de degenerarse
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
- El gráfico de Hill: busca la meseta
- Gráfico de exceso medio: busca el umbral desde el cual la línea se vuelve recta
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
- Una cartera con colas pesadas: compara el VaR normal, el histórico y el de Monte Carlo
- Delta-normal paso a paso: pesos, volatilidades y correlaciones se combinan en la varianza de la cartera y en el VaR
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

- Dos bonos con riesgo de impago: mira el VaR de la cartera superar la suma de los VaR individuales
- Elige una función de distorsión y mira qué peso da a cada parte de la cola
- *Expected shortfall*: mueve el nivel y mira el promedio de la cola por encima del VaR
- Axiomas a prueba: elige una medida de riesgo y comprueba con carteras de ejemplo cuál de los cuatro axiomas cumple
- Escenarios generalizados: agrega escenarios y mira la medida como el peor valor esperado entre ellos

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
