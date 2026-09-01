# Microestructura y Sistemas de Trading

Repo del curso. Jesús Flores, Ingeniería Financiera, ITESO.

## Sesión 02 (Act 01)

Entregable: [`Lab01/S02/S02_activity.ipynb`](Lab01/S02/S02_activity.ipynb), ya ejecutado.

Un día de barras de 1 minuto de SPY (líquido) e IVOO (ilíquido), el proxy `high - low` como
tightness, 10,000 trayectorias de GBM con sigma calibrada de los retornos y la identidad
media/mediana verificada contra la fórmula cerrada.

Lo que salió:

- El proxy `high - low` falla en el ilíquido: el 79% de las barras de IVOO tienen `high == low`
  porque solo hubo un trade en el minuto, así que el rango mide cero aunque el spread sea ancho.
  La señal útil de iliquidez acaba siendo la cobertura (IVOO cotizó 80 de los 390 minutos).
- Calibrar sigma en IVOO sin corregir por los minutos que pasan entre barras la infla de 10.24% a
  16.55% anual.
- El supuesto de BSM más violado es el de volatilidad constante: prueba F entre apertura y mediodía
  con p ≈ 9e-12, contra una trayectoria simulada de GBM donde nada de eso aparece.

## Estructura

```
Lab01/
├── download_data.py     baja los datos (necesita --write para escribir)
├── data/                csv congelados
├── src/funciones.py     cargar datos, proxy, calibrar sigma, simular GBM
├── tests/
└── S02/S02_activity.ipynb
```

## Correr

```bash
pip install -r requirements.txt
cd Lab01
python download_data.py --write     # solo si hay que volver a bajar los datos
python tests/test_funciones.py
```

Los datos ya están en `Lab01/data/`, así que el notebook corre sin internet. Semilla 42 en todas
las simulaciones.

Hecho con ayuda de Claude Code, siguiendo la guía de CLAUDE.md del curso.
