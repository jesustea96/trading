"""Funciones de la sesion 02. El notebook solo las llama."""
import os

import numpy as np
import pandas as pd

DATA = os.path.join(os.path.dirname(__file__), "..", "data")
MINUTOS_ANIO = 390 * 252          # 390 minutos por sesion, 252 sesiones al anio


def cargar(ticker, fecha="2026-08-31"):
    """Lee las barras congeladas. Solo trae los minutos en los que hubo trade."""
    ruta = os.path.join(DATA, f"{ticker}_{fecha}.csv")
    df = pd.read_csv(ruta, parse_dates=["Datetime"], index_col="Datetime")
    return df.sort_index()


def rango_bps(df):
    """High - Low por barra, en bps del punto medio (para poder comparar tickers)."""
    medio = (df["High"] + df["Low"]) / 2
    return 1e4 * (df["High"] - df["Low"]) / medio


def retornos(df):
    """Retornos log entre barras consecutivas del archivo."""
    return np.diff(np.log(df["Close"].values))


def minutos_entre_barras(df):
    return np.diff(df.index.values).astype("timedelta64[m]").astype(float)


def calibrar_sigma(r):
    """Sigma anual suponiendo que cada retorno es de un minuto."""
    return r.std(ddof=1) * np.sqrt(MINUTOS_ANIO)


def calibrar_sigma_irregular(df):
    """
    Igual, pero dividiendo cada retorno entre la raiz de los minutos que de verdad
    pasaron. Sin esto, un retorno de 20 minutos cuenta como si fuera de 1 y sigma
    sale inflada.
    """
    z = retornos(df) / np.sqrt(minutos_entre_barras(df))
    return z.std(ddof=1) * np.sqrt(MINUTOS_ANIO)


def simular_gbm(S0, mu, sigma, T, pasos, n, semilla=42):
    """
    n trayectorias de GBM usando la solucion exacta:
        S_t = S0 * exp((mu - sigma^2/2) t + sigma W_t)
    El -sigma^2/2 es la correccion de Ito y no se puede quitar.
    """
    rng = np.random.default_rng(semilla)
    dt = T / pasos
    z = rng.normal(0, np.sqrt(dt), size=(n, pasos))
    log_S = np.log(S0) + np.cumsum((mu - 0.5 * sigma**2) * dt + sigma * z, axis=1)
    return np.exp(log_S)


def media_teorica(S0, mu, T):
    return S0 * np.exp(mu * T)


def mediana_teorica(S0, mu, sigma, T):
    return S0 * np.exp((mu - 0.5 * sigma**2) * T)


def vol_por_bloque(df, minutos=30):
    """Desviacion estandar de los retornos por bloque intradia, en bps."""
    r = pd.Series(retornos(df), index=df.index[1:])
    return 1e4 * r.groupby(r.index.floor(f"{minutos}min")).std(ddof=1)
