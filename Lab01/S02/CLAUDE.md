# Sesion 02 — Markets, Participants & Market Makers

Hereda del CLAUDE.md de `Lab01/`.

# Las tareas (copiadas del enunciado de Canvas, Act 01)

1. Download one day of 1-minute bars for a liquid and an illiquid ticker.
2. Plot high-minus-low per bar as a proxy for tightness. Compare the distributions.
3. Simulate 10,000 GBM paths, calibrating sigma from realized returns. Verify the mean/median
   identity.
4. In one paragraph: which BSM assumption did your simulation violate most, and how would you
   detect it numerically?

Deliverable: GitHub URL.

# Como encaja con el Lab

- Los tickers van en `TICKERS` de `download_data.py`; el notebook usa `funciones.cargar`.
- Par elegido: SPY (liquido) contra IVOO (iliquido), los dos ETF de indice de acciones, para que
  lo unico que cambie sea la liquidez. Sesion del 2026-08-31.
- El proxy se reporta en bps del punto medio: SPY vale 767 y IVOO 128, en dolares no se comparan.
- El simulador GBM lleva la correccion de Ito, con prueba contra la formula cerrada.
- La tarea 4 se contesta corriendo las pruebas sobre los datos reales y sobre una trayectoria
  simulada, para poder separar lo que es del mercado de lo que seria del codigo.

# Entregable

- `S02_activity.ipynb` en esta carpeta, ejecutado.
- Funciones en `Lab01/src/funciones.py`, pruebas en `Lab01/tests/`.
- Commit en rama feature.

# Checklist

- [x] Tickers en `download_data.py`, el notebook no usa internet
- [x] Comparacion de volumen y cobertura liquido vs iliquido
- [x] Proxy high-low en bps con las dos distribuciones comparadas
- [x] Fraccion de barras con `high == low` reportada (la limitacion del proxy)
- [x] 10,000 trayectorias con sigma calibrada de los retornos
- [x] Media y mediana contra la formula cerrada con error < 1e-3
- [x] Parrafo de BSM con las pruebas corridas, no solo mencionadas
- [x] Notebook sin formulas inline

# Punto abierto

Yahoo solo entrega los minutos con trade, no una rejilla completa. Decidi no rellenar hacia
adelante y en su lugar reportar la cobertura y corregir sigma por los minutos que de verdad
pasaron entre barras. Si el profesor esperaba la rejilla rellenada, cambia el sigma del iliquido.
