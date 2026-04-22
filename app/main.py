from fastapi import FastAPI
from .engine import BacktestEngine
from .strategies.sma_crossover import SMACrossover
from .strategies.rsi_mean_reversion import RSIMeanReversion

app = FastAPI()

@app.get("/run_backtest")

def run_backtest(ticker: str, strategy_name: str):

    if strategy_name == "sma":

        strategy = SMACrossover({"short_window":20,"long_window":50})

    else:

        strategy = RSIMeanReversion({
            "rsi_window":14,
            "oversold":30,
            "overbought":70
        })

    engine = BacktestEngine(strategy, max_daily_loss=0.02)

    trades = engine.run(ticker)

    return trades.to_dict()