"""Baja las barras de 1 minuto y las guarda en data/. Es lo unico que usa internet."""
import sys
import yfinance as yf

FECHA = "2026-08-31"
TICKERS = ["SPY", "IVOO"]


def bajar(ticker, fecha):
    df = yf.download(ticker, start=fecha, end="2026-09-01", interval="1m", progress=False)
    df.columns = df.columns.droplevel(1)
    df = df.dropna(how="all").between_time("09:30", "15:59")
    df.index.name = "Datetime"
    return df[["Open", "High", "Low", "Close", "Volume"]]


if __name__ == "__main__":
    # sin --write no escribe nada, para no pisar los csv sin querer
    write = "--write" in sys.argv
    for t in TICKERS:
        if not write:
            print(f"[dry-run] bajaria {t} -> data/{t}_{FECHA}.csv")
            continue
        df = bajar(t, FECHA)
        df.to_csv(f"data/{t}_{FECHA}.csv")
        print(f"{t}: {len(df)} barras -> data/{t}_{FECHA}.csv")
