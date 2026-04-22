import streamlit as st
import requests
import pandas as pd
import plotly.graph_objects as go

st.title("Quant Backtesting Dashboard")

ticker = st.text_input("Ticker", "AAPL")

strategy = st.selectbox(
    "Strategy",
    ["sma","rsi"]
)

max_loss = st.slider(
    "Max Daily Loss %",
    1,
    10,
    2
)

if st.button("Run Backtest"):

    r = requests.get(
        "http://localhost:8000/run_backtest",
        params={
            "ticker":ticker,
            "strategy_name":strategy
        }
    )

    trades = pd.DataFrame(r.json())

    st.metric("Total Trades", len(trades))

    win_rate = (trades.pnl_pct > 0).mean()*100

    st.metric("Win Rate", f"{win_rate:.2f}%")

    st.dataframe(trades.tail(10))