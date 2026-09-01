# Lab 01 — Microestructura de mercado

Hereda del CLAUDE.md de la raiz.

- **Red:** solo `download_data.py` baja datos. El notebook y las pruebas leen los csv de `data/`
  con `funciones.cargar`. Yahoo solo da barras de 1 minuto de los ultimos ~30 dias, por eso los
  csv se versionan: despues de esa ventana la sesion ya no se puede volver a bajar.
- `download_data.py` no escribe nada sin `--write`.
- **Estructura:** las funciones van en `src/funciones.py`, las pruebas en `tests/`. El notebook
  importa y grafica, no define funciones ni escribe formulas.
- **Semilla:** 42, con `np.random.default_rng`.
- **Convencion:** `high - low` no es el bid-ask spread. Yahoo no publica libro de ordenes, asi que
  es solo el recorrido de los precios ejecutados en el minuto. Se declara cada vez que se usa.

Punto abierto: el entregable en equipo del Lab 01 (Copeland-Galai) pide segun `Lab01.pdf` un repo
aparte llamado `Lab01_FinanzasCuantitativas_EquipoN`. Esta carpeta no es ese entregable.
