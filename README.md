# 📈 Paper Trading & Backtesting System

A **professional-grade paper trading and backtesting infrastructure** designed with **modular architecture, execution realism, and institutional risk management** in mind.
The system simulates real trading conditions using **bar-by-bar execution**, includes **slippage and commissions**, and enforces **risk controls like daily circuit breakers**.

Built using:

* **Backend:** FastAPI
* **Database:** PostgreSQL + SQLAlchemy
* **Frontend:** Streamlit + Plotly
* **Market Data:** yfinance

---

# 🚀 Features

### 1️⃣ Institutional Backtesting Engine

* **Bar-by-bar simulation** (not vectorized) for realistic execution.
* **Slippage modeling:** 5 bps execution friction.
* **Commission model:** flat per trade.
* **Decimal precision:** avoids floating-point rounding errors.
* **Circuit Breaker:** stops trading if **daily loss > max allowed %**.

---

### 2️⃣ Strategy Framework

A **pluggable strategy architecture** using an abstract base class.

Included strategies:

* **SMA Crossover Strategy**
  Trend-following system using short/long moving averages.

* **RSI Mean Reversion Strategy**
  Trades oversold / overbought market conditions.

Strategies return standardized signals:

| Signal | Meaning |
| ------ | ------- |
| 1      | Buy     |
| 0      | Hold    |
| -1     | Sell    |

---

### 3️⃣ Institutional Trade Metrics

Each trade logs advanced execution metrics:

| Metric          | Description                 |
| --------------- | --------------------------- |
| PnL %           | Profit or loss              |
| MAE             | Maximum Adverse Excursion   |
| MFE             | Maximum Favorable Excursion |
| Entry/Exit time | Execution timestamps        |

These metrics help evaluate **entry quality and trade efficiency**.

---

### 4️⃣ Portfolio Risk Management

The engine implements **institutional-level safeguards**:

* **Max Daily Loss Circuit Breaker**
* Automatic **position flattening**
* Trading halted until **next calendar day**

---

### 5️⃣ Interactive Dashboard

The **Streamlit dashboard** allows interactive strategy testing.

Users can configure:

* Ticker
* Strategy
* Max Daily Loss %

Visualizations include:

* Interactive **Plotly price charts**
* Buy/Sell signal markers
* Performance metrics
* Trade audit trail

Key metrics displayed:

* Total Return
* Win Rate
* Profit Factor
* Total Trades

---

# 🏗️ Project Architecture

```
paper-trading-system
│
├── app
│   ├── database.py        # PostgreSQL connection
│   ├── models.py          # SQLAlchemy models
│   ├── engine.py          # Trading engine logic
│   ├── strategies.py      # Strategy implementations
│   └── main.py            # FastAPI backend
│
├── frontend
│   └── app.py             # Streamlit dashboard
│
├── .env                   # PostgreSQL credentials
└── README.md
```

---

# 🗄️ Database Schema

### trade_log

Stores all executed trades.

| Column      | Description                 |
| ----------- | --------------------------- |
| ticker      | Stock symbol                |
| entry_time  | Trade entry timestamp       |
| exit_time   | Trade exit timestamp        |
| entry_price | Entry price                 |
| exit_price  | Exit price                  |
| pnl_pct     | Profit/Loss %               |
| mae         | Maximum Adverse Excursion   |
| mfe         | Maximum Favorable Excursion |

---

### portfolio_history

Tracks portfolio performance.

| Column            | Description         |
| ----------------- | ------------------- |
| date              | Snapshot date       |
| equity            | Portfolio value     |
| is_circuit_broken | Risk breaker status |

---

### strategy_configs

Stores dynamic strategy parameters using **JSONB**.

Example:

```json
{
  "short_window": 20,
  "long_window": 50
}
```

---

# ⚙️ Installation

### 1️⃣ Clone Repository

```bash
git clone https://github.com/yourusername/paper-trading-system.git
cd paper-trading-system
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
```

Activate:

**Windows**

```bash
venv\Scripts\activate
```

**Mac/Linux**

```bash
source venv/bin/activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

Main dependencies:

* fastapi
* uvicorn
* sqlalchemy
* psycopg2
* streamlit
* plotly
* pandas
* yfinance
* requests

---

### 4️⃣ Setup PostgreSQL

Create database:

```sql
CREATE DATABASE trading_system;
```

Add credentials to `.env`

```
DB_HOST=localhost
DB_PORT=5432
DB_NAME=trading_system
DB_USER=postgres
DB_PASSWORD=password
```

---

# ▶️ Running the System

### Start Backend API

```bash
python -m uvicorn app.main:app --reload
```

Backend runs at:

```
http://127.0.0.1:8000
```

---

### Launch Frontend Dashboard

```bash
python -m streamlit run frontend/app.py
```

Dashboard runs at:

```
http://localhost:8501
```

---

# 🧪 Example Test

Inputs:

```
Ticker: AAPL
Strategy: sma
Max Daily Loss: 2%
```

The system will:

1. Download market data
2. Run the strategy
3. Simulate execution
4. Apply slippage and commission
5. Enforce risk limits
6. Display results in the dashboard

---

# 📊 Example Dashboard Output

Metrics displayed:

* Total Return
* Win Rate
* Profit Factor
* Total Trades

Additional analytics:

* Buy/Sell markers on chart
* Trade history
* MAE / MFE analysis

---

# 🧠 Design Philosophy

This system is designed to mirror **institutional quant infrastructure**, focusing on:

* Execution realism
* Risk management
* Modular architecture
* Strategy extensibility

Unlike typical retail backtesting systems that rely on vectorized calculations, this engine uses **bar-by-bar simulation**, allowing for **real-time decision logic and risk enforcement**.

---

# 🔮 Future Improvements

Potential upgrades include:

* Multi-asset portfolio backtesting
* Reinforcement learning strategies
* Walk-forward optimization
* Monte Carlo robustness testing
* Real broker API integration
* Event-driven architecture
* Distributed backtesting


---

# 👨‍💻 Author

**MUKUL ANAND**

---

⭐ If you find this project useful, consider giving it a **star on GitHub**.
