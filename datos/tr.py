"""Los datos y modelos del curso «Teoría del riesgo» (https://aaramirez.github.io/mate-teoria-del-riesgo/).

Todo es ficticio: Mutual Ejemplo, una mutual pequeña de seguros de automóvil. Montos en dólares.

Uso:
    from tr import polizas, flotas, triangulo, siniestros, rendimientos, panjer_poisson, discretizar

Las tablas se leen del CSV que esté junto a este archivo o, si no está, del sitio del curso.
"""
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

URL = "https://aaramirez.github.io/mate-teoria-del-riesgo/datos/"
AQUI = Path(__file__).resolve().parent

# ---------------- la cartera base de automóvil ----------------
N_POLIZAS = 500
FREC = 0.10                       # siniestros esperados por póliza al año
LAMBDA = N_POLIZAS * FREC         # 50 siniestros al año
FORMA, ESCALA = 2.0, 750.0        # monto de un siniestro: gamma, media 1 500
MEDIA_X = FORMA * ESCALA
EX2 = FORMA * (FORMA + 1) * ESCALA ** 2
EX3 = FORMA * (FORMA + 1) * (FORMA + 2) * ESCALA ** 3
THETA = 0.20                      # recargo de seguridad
PRIMA = (1 + THETA) * LAMBDA * MEDIA_X   # 90 000 al año
CAPITAL = 20_000.0
ALFA_PARETO = 2.5                 # severidad de cola pesada: Lomax con la misma media
SIGMA_PARETO = MEDIA_X * (ALFA_PARETO - 1)
SEV = stats.gamma(FORMA, scale=ESCALA)
SEV_EXP = stats.expon(scale=MEDIA_X)
SEV_PARETO = stats.lomax(ALFA_PARETO, scale=SIGMA_PARETO)

# ---------------- la cartera de hogar en la costa ----------------
VIVIENDAS, SUMA_VIVIENDA = 300, 60_000.0
CAT_TASA = 0.5                    # eventos al año
CAT_XI, CAT_BETA = 0.3, 40_000.0  # pérdida de la cartera por evento: Pareto generalizada
CAT = stats.genpareto(CAT_XI, scale=CAT_BETA)

# ---------------- capital por módulos (cap. 20) ----------------
MODULOS = ["mercado", "contraparte", "vida", "salud", "no vida"]
SCR_MOD = np.array([60_000, 15_000, 10_000, 20_000, 90_000], float)
CORR = np.array([[1, .25, .25, .25, .25], [.25, 1, .25, .25, .5], [.25, .25, 1, .25, 0],
                 [.25, .25, .25, 1, 0], [.25, .5, 0, 0, 1]])
FONDOS_PROPIOS = 200_000.0


def _leer(nombre):
    local = AQUI / f"{nombre}.csv"
    return pd.read_csv(local if local.exists() else URL + f"{nombre}.csv")


def polizas():
    """Base común del gremio de mutuales, un año: edad, zona, potencia, expo (años), n (siniestros), monto (total)."""
    return _leer("polizas")


def flotas():
    """Seis flotas aseguradas por la mutual, 2022-2026: flota, anio, vehiculos y siniestros."""
    return _leer("flotas")


def triangulo(acumulado=True):
    """Pagos por año de ocurrencia (2019-2026) y de desarrollo (0-7), en dólares; NaN = futuro."""
    t = _leer("triangulo").set_index("ocurrencia")
    t.columns = [int(c) for c in t.columns]
    return t.cumsum(axis=1) if acumulado else t


def siniestros():
    """Daños a terceros del gremio, 1996-2025, en dólares de 2025: anio y monto."""
    return _leer("siniestros")


def rendimientos():
    """1 000 días de rendimientos diarios de los dos fondos de la mutual: acciones y bonos."""
    return _leer("rendimientos")


def discretizar(dist, h, m):
    """Masa de la severidad en 0, h, 2h, …, mh por redondeo: f_j = F(jh + h/2) − F(jh − h/2)."""
    j = np.arange(m + 1)
    return dist.cdf(j * h + h / 2) - dist.cdf(np.maximum(j * h - h / 2, 0))


def panjer_poisson(lam, f, m):
    """Distribución de la Poisson compuesta en 0, h, …, mh por la recursión de Panjer (a = 0, b = λ)."""
    f = np.asarray(f, float)
    g = np.zeros(m + 1)
    g[0] = np.exp(-lam * (1 - f[0]))
    jf = np.arange(len(f)) * f
    for s in range(1, m + 1):
        k = min(s, len(f) - 1)
        g[s] = lam / s * np.dot(jf[1:k + 1], g[s - 1::-1][:k])
    return g


def fft_poisson(lam, f, n):
    """La misma distribución con la transformada rápida de Fourier sobre una malla de n puntos (n > soporte)."""
    f = np.asarray(f, float)[:n]
    return np.real(np.fft.ifft(np.exp(lam * (np.fft.fft(f, n) - 1))))
