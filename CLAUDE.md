# Microestructura y Sistemas de Trading

Convenciones de todo el curso. Cada lab agrega las suyas en `Lab0X/CLAUDE.md` y cada sesion en
`Lab0X/S0X/CLAUDE.md`. Lo que ya esta aqui no se repite abajo.

- Codigo y documentacion en espanol. Comentarios sin acentos (la consola de Windows es cp1252).
- Un solo `requirements.txt`, en la raiz.
- Una rama por sesion, no se trabaja en `main`.
- Si un resultado sale raro, se reporta como salio y se explica. No se parchea para que se vea bien.

```
trading/
├── requirements.txt
└── Lab01/
    ├── download_data.py    unico archivo que usa internet
    ├── data/               csv congelados
    ├── src/                las funciones
    ├── tests/
    └── S02/                una carpeta por sesion
```
