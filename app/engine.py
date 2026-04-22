import pandas as pd
from decimal import Decimal
import yfinance as yf


class BacktestEngine:

    def __init__(self, strategy, max_daily_loss):

        self.strategy = strategy

        self.slippage = Decimal("0.0005")
        self.commission = Decimal("1")

        self.max_daily_loss = Decimal(str(max_daily_loss))

    def load_data(self, ticker, start="2022-01-01"):

        df = yf.download(ticker, start=start)

        return df

    def run(self, ticker):

        df = self.load_data(ticker)

        signals = self.strategy.generate_signals(df)

        position = 0
        entry_price = None

        equity = Decimal("100000")

        daily_pnl = Decimal("0")

        trades = []

        mae = 0
        mfe = 0

        for i in range(1, len(df)):

            price = Decimal(str(df["Close"].iloc[i]))
            signal = signals.iloc[i]

            if daily_pnl <= -self.max_daily_loss:

                position = 0
                continue

            if signal == 1 and position == 0:

                entry_price = price * (1 + self.slippage)
                entry_time = df.index[i]

                position = 1

                mae = 0
                mfe = 0

            elif signal == -1 and position == 1:

                exit_price = price * (1 - self.slippage)

                pnl = (exit_price - entry_price) / entry_price

                daily_pnl += pnl

                trades.append({
                    "entry_time": entry_time,
                    "exit_time": df.index[i],
                    "entry_price": float(entry_price),
                    "exit_price": float(exit_price),
                    "pnl_pct": float(pnl),
                    "mae": mae,
                    "mfe": mfe
                })

                position = 0

            if position == 1:

                pnl_now = (price - entry_price) / entry_price

                mae = min(mae, pnl_now)
                mfe = max(mfe, pnl_now)

        return pd.DataFrame(trades)