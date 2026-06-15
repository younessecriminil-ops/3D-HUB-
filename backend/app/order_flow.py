from datetime import datetime
from typing import Dict, List, Tuple
from app.models import Order, OrderFlowAgg, OrderFlowSnapshot, OrderSide
import json


class OrderFlowProcessor:
    """Processes and aggregates order flow data."""
    
    def __init__(self, price_level_precision: int = 2):
        """
        Initialize processor.
        price_level_precision: round prices to N decimals for aggregation.
        """
        self.price_level_precision = price_level_precision
        self.orders: List[Order] = []
    
    def add_orders(self, orders: List[Order]):
        """Add orders to the processor."""
        self.orders.extend(orders)
    
    def load_from_jsonl(self, filepath: str):
        """Load orders from JSONL file."""
        orders = []
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                for line in f:
                    data = json.loads(line)
                    order = Order(
                        order_id=data.get('order_id', ''),
                        timestamp=datetime.fromisoformat(data['timestamp']),
                        side=OrderSide(data['side']),
                        price=float(data['price']),
                        volume=float(data['volume']),
                        status=data.get('status', 'filled')
                    )
                    orders.append(order)
        except Exception as e:
            print(f"Error loading JSONL: {e}")
        self.orders = orders
        return len(orders)
    
    def aggregate_by_price_level(self) -> Dict[float, OrderFlowAgg]:
        """Aggregate orders by price level."""
        agg_map: Dict[float, Dict] = {}
        
        for order in self.orders:
            level = round(order.price, self.price_level_precision)
            
            if level not in agg_map:
                agg_map[level] = {
                    'buy_volume': 0.0,
                    'sell_volume': 0.0,
                    'trades_count': 0
                }
            
            if order.side == OrderSide.BUY:
                agg_map[level]['buy_volume'] += order.volume
            else:
                agg_map[level]['sell_volume'] += order.volume
            
            agg_map[level]['trades_count'] += 1
        
        # Convert to OrderFlowAgg objects
        result = {}
        for price_level, data in agg_map.items():
            buy_vol = data['buy_volume']
            sell_vol = data['sell_volume']
            result[price_level] = OrderFlowAgg(
                timestamp=datetime.now(),
                price_level=price_level,
                buy_volume=buy_vol,
                sell_volume=sell_vol,
                net_volume=buy_vol - sell_vol,
                trades_count=data['trades_count']
            )
        
        return result
    
    def calculate_snapshot(self) -> OrderFlowSnapshot:
        """Calculate current order flow snapshot."""
        if not self.orders:
            return OrderFlowSnapshot(
                timestamp=datetime.now(),
                bid_ask_spread=0.0,
                total_buy_volume=0.0,
                total_sell_volume=0.0,
                order_imbalance=0.0,
                aggregates=[]
            )
        
        agg_by_level = self.aggregate_by_price_level()
        
        total_buy = sum(a.buy_volume for a in agg_by_level.values())
        total_sell = sum(a.sell_volume for a in agg_by_level.values())
        total = total_buy + total_sell
        
        imbalance = (total_buy - total_sell) / total if total > 0 else 0.0
        
        # Calculate spread (difference between highest buy and lowest sell)
        prices = [o.price for o in self.orders]
        spread = (max(prices) - min(prices)) if prices else 0.0
        
        return OrderFlowSnapshot(
            timestamp=datetime.now(),
            bid_ask_spread=spread,
            total_buy_volume=total_buy,
            total_sell_volume=total_sell,
            order_imbalance=imbalance,
            aggregates=sorted(agg_by_level.values(), key=lambda x: x.price_level)
        )
    
    def get_top_imbalanced_levels(self, limit: int = 10) -> List[OrderFlowAgg]:
        """Get price levels with highest imbalance."""
        agg = self.aggregate_by_price_level()
        sorted_agg = sorted(
            agg.values(),
            key=lambda x: abs(x.net_volume),
            reverse=True
        )
        return sorted_agg[:limit]
