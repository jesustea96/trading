"""Pruebas: python tests/test_funciones.py  (o python -m pytest tests -q)"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from funciones import (cargar, media_teorica, mediana_teorica, rango_bps,
                       retornos, simular_gbm)

S0, MU, SIGMA, T = 100.0, 0.05, 0.20, 1 / 252


def test_media_contra_formula():
    S_T = simular_gbm(S0, MU, SIGMA, T, pasos=390, n=10_000)[:, -1]
    assert abs(S_T.mean() / media_teorica(S0, MU, T) - 1) < 1e-3


def test_mediana_contra_formula():
    S_T = simular_gbm(S0, MU, SIGMA, T, pasos=390, n=10_000)[:, -1]
    assert abs(np.median(S_T) / mediana_teorica(S0, MU, SIGMA, T) - 1) < 1e-3


def test_media_mayor_que_mediana():
    # la brecha es exp(sigma^2 T / 2); a un anio ya se ve
    S_T = simular_gbm(S0, MU, SIGMA, T=1.0, pasos=252, n=10_000)[:, -1]
    assert S_T.mean() > np.median(S_T)


def test_sin_volatilidad_es_determinista():
    S_T = simular_gbm(S0, MU, 0.0, T=1.0, pasos=252, n=100)[:, -1]
    assert np.allclose(S_T, S0 * np.exp(MU))


def test_rango_no_es_negativo():
    for ticker in ("SPY", "IVOO"):
        assert (rango_bps(cargar(ticker)) >= 0).all()


if __name__ == "__main__":
    for nombre, fn in list(globals().items()):
        if nombre.startswith("test_"):
            fn()
            print("ok", nombre)
