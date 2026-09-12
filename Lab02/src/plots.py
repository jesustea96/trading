"""Funciones de graficado para los indicadores de indicadores.py.

Todas reciben el DataFrame que sale de indicadores.add_indicators(df) y
aceptan un slice de fechas opcional (desde / hasta) para hacer zoom.
"""

import matplotlib.pyplot as plt
import matplotlib.dates as mdates


def _slice(df, desde=None, hasta=None):
    if desde is None and hasta is None:
        return df
    return df.loc[desde:hasta]


def _fmt_fechas(ax):
    ax.xaxis.set_major_locator(mdates.AutoDateLocator())
    ax.xaxis.set_major_formatter(mdates.ConciseDateFormatter(mdates.AutoDateLocator()))


def plot_precio_overlays(df, desde=None, hasta=None, cols=None, ax=None, titulo=None):
    """Precio + overlays que viven en la misma escala (medias, bandas)."""
    d = _slice(df, desde, hasta)
    if cols is None:
        cols = [c for c in ['sma_10', 'sma_40', 'sma_100', 'ema_20'] if c in d.columns]

    creada = ax is None
    if creada:
        _, ax = plt.subplots(figsize=(14, 6))

    ax.plot(d.index, d['close'], color='black', lw=0.9, label='close')
    for c in cols:
        ax.plot(d.index, d[c], lw=1.1, label=c)

    ax.set_ylabel('precio')
    ax.legend(loc='upper left', fontsize=8, ncol=2)
    ax.grid(alpha=.25)
    if titulo:
        ax.set_title(titulo)
    _fmt_fechas(ax)
    if creada:
        plt.tight_layout()
    return ax


def plot_bollinger(df, desde=None, hasta=None, ax=None):
    """Precio con las bandas de Bollinger sombreadas."""
    d = _slice(df, desde, hasta)
    creada = ax is None
    if creada:
        _, ax = plt.subplots(figsize=(14, 6))

    ax.plot(d.index, d['close'], color='black', lw=0.9, label='close')
    ax.plot(d.index, d['bb_middle'], color='tab:blue', lw=1.0, label='bb_middle')
    ax.plot(d.index, d['bb_high'], color='tab:red', lw=0.8, ls='--', label='bb_high')
    ax.plot(d.index, d['bb_low'], color='tab:green', lw=0.8, ls='--', label='bb_low')
    ax.fill_between(d.index, d['bb_low'], d['bb_high'], color='tab:blue', alpha=.08)

    ax.set_ylabel('precio')
    ax.legend(loc='upper left', fontsize=8, ncol=2)
    ax.grid(alpha=.25)
    _fmt_fechas(ax)
    if creada:
        plt.tight_layout()
    return ax


def plot_rsi(df, desde=None, hasta=None, ax=None, sobrecompra=70, sobreventa=30):
    d = _slice(df, desde, hasta)
    creada = ax is None
    if creada:
        _, ax = plt.subplots(figsize=(14, 3))

    ax.plot(d.index, d['rsi_14'], color='tab:purple', lw=1.0, label='rsi_14')
    ax.axhline(sobrecompra, color='tab:red', ls='--', lw=.8)
    ax.axhline(sobreventa, color='tab:green', ls='--', lw=.8)
    ax.axhline(50, color='gray', ls=':', lw=.7)
    ax.fill_between(d.index, sobreventa, sobrecompra, color='gray', alpha=.06)
    ax.set_ylim(0, 100)
    ax.set_ylabel('RSI')
    ax.legend(loc='upper left', fontsize=8)
    ax.grid(alpha=.25)
    _fmt_fechas(ax)
    if creada:
        plt.tight_layout()
    return ax


def plot_macd(df, desde=None, hasta=None, ax=None):
    d = _slice(df, desde, hasta)
    creada = ax is None
    if creada:
        _, ax = plt.subplots(figsize=(14, 3))

    colores = ['tab:green' if v >= 0 else 'tab:red' for v in d['macd_hist'].fillna(0)]
    ax.bar(d.index, d['macd_hist'], color=colores, width=_ancho_barra(d), alpha=.5)
    ax.plot(d.index, d['macd'], color='tab:blue', lw=1.0, label='macd')
    ax.plot(d.index, d['macd_signal'], color='tab:orange', lw=1.0, label='macd_signal')
    ax.axhline(0, color='gray', lw=.7)
    ax.set_ylabel('MACD')
    ax.legend(loc='upper left', fontsize=8)
    ax.grid(alpha=.25)
    _fmt_fechas(ax)
    if creada:
        plt.tight_layout()
    return ax


def plot_stochastic(df, desde=None, hasta=None, ax=None):
    d = _slice(df, desde, hasta)
    creada = ax is None
    if creada:
        _, ax = plt.subplots(figsize=(14, 3))

    ax.plot(d.index, d['stoch_k'], color='tab:blue', lw=1.0, label='stoch_k')
    ax.plot(d.index, d['stoch_d'], color='tab:orange', lw=1.0, label='stoch_d')
    ax.axhline(80, color='tab:red', ls='--', lw=.8)
    ax.axhline(20, color='tab:green', ls='--', lw=.8)
    ax.set_ylim(0, 100)
    ax.set_ylabel('Stoch')
    ax.legend(loc='upper left', fontsize=8)
    ax.grid(alpha=.25)
    _fmt_fechas(ax)
    if creada:
        plt.tight_layout()
    return ax


def plot_atr(df, desde=None, hasta=None, ax=None):
    d = _slice(df, desde, hasta)
    creada = ax is None
    if creada:
        _, ax = plt.subplots(figsize=(14, 3))

    ax.plot(d.index, d['atr_14'], color='tab:brown', lw=1.0, label='atr_14')
    ax.set_ylabel('ATR')
    ax.legend(loc='upper left', fontsize=8)
    ax.grid(alpha=.25)
    _fmt_fechas(ax)
    if creada:
        plt.tight_layout()
    return ax


def plot_panel(df, desde=None, hasta=None, titulo=None, cols_precio=None):
    """Panel completo: precio+overlays, RSI, MACD, Stoch, ATR compartiendo eje X."""
    fig, axes = plt.subplots(
        5, 1, figsize=(14, 16), sharex=True,
        gridspec_kw={'height_ratios': [3, 1.2, 1.2, 1.2, 1.2]}
    )
    plot_precio_overlays(df, desde, hasta, cols=cols_precio, ax=axes[0])
    plot_rsi(df, desde, hasta, ax=axes[1])
    plot_macd(df, desde, hasta, ax=axes[2])
    plot_stochastic(df, desde, hasta, ax=axes[3])
    plot_atr(df, desde, hasta, ax=axes[4])

    if titulo:
        axes[0].set_title(titulo)
    fig.align_ylabels(axes)
    plt.tight_layout()
    return fig, axes


def _ancho_barra(d):
    """Ancho en días para las barras del histograma MACD (matplotlib usa días)."""
    if len(d.index) < 2:
        return 0.01
    paso = (d.index[1] - d.index[0]).total_seconds() / 86400
    return paso * 0.8
