from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean
from sqlalchemy.dialects.postgresql import JSONB
from .database import Base

class TradeLog(Base):
    __tablename__ = "trade_log"

    id = Column(Integer, primary_key=True)

    ticker = Column(String)

    entry_time = Column(DateTime)
    exit_time = Column(DateTime)

    entry_price = Column(Float)
    exit_price = Column(Float)

    pnl_pct = Column(Float)

    mae = Column(Float)
    mfe = Column(Float)


class PortfolioHistory(Base):
    __tablename__ = "portfolio_history"

    id = Column(Integer, primary_key=True)

    date = Column(DateTime)

    equity = Column(Float)

    is_circuit_broken = Column(Boolean)


class StrategyConfigs(Base):
    __tablename__ = "strategy_configs"

    id = Column(Integer, primary_key=True)

    strategy_name = Column(String)

    parameters = Column(JSONB)