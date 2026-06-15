from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import List, Optional


class OrderSide(str, Enum):
    BUY = "buy"
    SELL = "sell"


class OrderStatus(str, Enum):
    PENDING = "pending"
    FILLED = "filled"
    CANCELLED = "cancelled"


@dataclass
class Order:
    """Represents a single trade order."""
    order_id: str
    timestamp: datetime
    side: OrderSide
    price: float
    volume: float
    status: OrderStatus = OrderStatus.FILLED


@dataclass
class OrderFlowAgg:
    """Aggregated order flow data (volume profile snapshot)."""
    timestamp: datetime
    price_level: float
    buy_volume: float
    sell_volume: float
    net_volume: float  # buy_volume - sell_volume
    trades_count: int


@dataclass
class OrderFlowSnapshot:
    """Snapshot of current order flow state."""
    timestamp: datetime
    bid_ask_spread: float
    total_buy_volume: float
    total_sell_volume: float
    order_imbalance: float  # (buy_vol - sell_vol) / total
    aggregates: List[OrderFlowAgg]
