import pandas as pd
from .base import BaseStrategy

def compute_rsi(series, window):

    delta = series.diff()

    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.rolling(window).mean()
    avg_loss = loss.rolling(window).mean()

    rs = avg_gain / avg_loss

    rsi = 100 - (100 / (1 + rs))

    return rsi


class RSIMeanReversion(BaseStrategy):

    def generate_signals(self, df):

        window = self.params["rsi_window"]
        oversold = self.params["oversold"]
        overbought = self.params["overbought"]

        df["rsi"] = compute_rsi(df["Close"], window)

        signal = pd.Series(0, index=df.index)

        signal[df["rsi"] < oversold] = 1
        signal[df["rsi"] > overbought] = -1

        return signal