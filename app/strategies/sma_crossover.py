import pandas as pd
from .base import BaseStrategy

class SMACrossover(BaseStrategy):

    def generate_signals(self, df):

        short = self.params["short_window"]
        long = self.params["long_window"]

        df["sma_short"] = df["Close"].rolling(short).mean()
        df["sma_long"] = df["Close"].rolling(long).mean()

        signal = pd.Series(0, index=df.index)

        signal[df["sma_short"] > df["sma_long"]] = 1
        signal[df["sma_short"] < df["sma_long"]] = -1

        return signal