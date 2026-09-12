# Lab 02 — Indicadores tecnicos

Hereda del CLAUDE.md de la raiz.

- **Red:** ningun archivo de este lab baja datos. El csv viene del modulo "Data" del curso en
  Canvas (`btc_project_train.csv`, 15,018,748 bytes) y se versiona en `data/` porque el notebook
  no se puede reproducir sin el y el archivo no tiene una fuente publica estable.
- **`indicadores.py` es del profesor y no se modifica.** Tiene un typo: `ema()` llama a
  `ta.trend.EMIndicator`, clase que en la version instalada de `ta` se llama `EMAIndicator`, asi
  que `add_indicators` truena. Se resuelve con un alias en memoria desde el notebook
  (`ta.trend.EMIndicator = ta.trend.EMAIndicator`), sin tocar el archivo. Por eso este lab rompe
  la regla de "las funciones van en src/": `indicadores.py` vive en la raiz del lab, tal como lo
  entrego el profesor.
- **Estructura:** las funciones de graficado van en `src/plots.py`. El notebook importa y grafica.
- **Agregacion:** el csv son velas de 5 min. El notebook las reagrega a **1 hora** porque a 5 min
  la `sma_100` son 8 horas y la comparacion rapida-vs-lenta pierde sentido. La agregacion OHLC es
  primero/maximo/minimo/ultimo.
- **Warm-up:** los nulos de los indicadores son la ventana llenandose, no datos faltantes. Se
  recortan con `ind.iloc[99:]` (donde arranca `sma_100`), no se imputan.
- **Kernel:** el python que sirve es el de la Store
  (`...WindowsApps\PythonSoftwareFoundation.Python.3.11...`), el unico con `ta` instalado. El base
  de miniconda no lo tiene y el notebook truena en la primera celda con `ModuleNotFoundError`.

Entregable: `Act 04 Technical Indicators.ipynb`, con las salidas ejecutadas dentro.
