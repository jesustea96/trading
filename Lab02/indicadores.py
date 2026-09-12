
import pandas as pd 
import ta 

def sma(df: pd.DataFrame, window: int =20):
    return ta.trend.SMAIndicator(df['close'], window = window).sma_indicator()


def ema(df: pd.DataFrame, window: int =20):
    return ta.trend.EMIndicator(df['close'], window = window).ema_indicator()

def bollinger(df: pd.DataFrame, window: int =20, n_std: float = 2.5):
    bb = ta.volatility.BollingerBands(df['close'], window = window, window_dev = n_std)
    return pd.DataFrame({
        'bb_high' : bb.bollinger_hband(),
        'bb_middle' : bb.bollinger_mavg(),
        'bb_low' : bb.bollinger_lband(),
        'bb_pct' : bb.bollinger_pband(),
}, index = df.index)

def atr(df: pd.DataFrame, window: int =20):
    return ta.volatility.AverageTrueRange(df['high'], df['low'], df['close'], window = window).average_true_range()

def rsi(df: pd.DataFrame, window: int =14):
    return ta.momentum.RSIIndicator(df['close'], window = window).rsi()

def macd(df: pd.DataFrame, window_slow: int =26, window_fast: int =12, window_sign: int =9):
    m = ta.trend.MACD(
        df['close'], window_slow = window_slow, window_fast = window_fast, window_sign = window_sign)

    return pd.DataFrame({
        'macd' : m.macd(),
        'macd_signal' : m.macd_signal(),
        'macd_hist' : m.macd_diff()
    }, index = df.index)

def stochastic(df: pd.DataFrame, window: int =14, smooth: int =3):
    st = ta.momentum.StochasticOscillator(
        df['high'], df['low'], df['close'], window = window, smooth_window = smooth)

    return pd.DataFrame({
        'stoch_k' : st.stoch(),
        'stoch_d' : st.stoch_signal()
    }, index = df.index)

def add_indicators(df: pd.DataFrame):
    out = df.copy()
    out['sma_10'] = sma(df, 10)
    out['sma_40'] = sma(df, 40)
    out['ema_20'] = ema(df, 20)
    out = out.join(bollinger(df, 20, 2.5))
    out['atr_14'] = atr(df, 14)
    out['rsi_14'] = rsi(df, 14)
    out = out.join(macd(df))
    out = out.join(stochastic(df))
    return out