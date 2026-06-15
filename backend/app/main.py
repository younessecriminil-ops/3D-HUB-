from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
import json
from pathlib import Path
from app.order_flow import OrderFlowProcessor

BASE = Path(__file__).resolve().parents[2]
DATA_FILE = BASE / 'sample_data' / 'sample_ticks.jsonl'

app = FastAPI(title='3D Hub API')
app.mount('/', StaticFiles(directory=str(BASE / 'frontend'), html=True), name='frontend')

# Global order flow processor (loaded once)
order_flow_proc = None

def get_order_flow_processor():
    global order_flow_proc
    if order_flow_proc is None:
        order_flow_proc = OrderFlowProcessor(price_level_precision=2)
        if DATA_FILE.exists():
            order_flow_proc.load_from_jsonl(str(DATA_FILE))
    return order_flow_proc

@app.get('/api/data')
async def get_data():
    records = []
    try:
        if not DATA_FILE.exists():
            return JSONResponse(status_code=404, content={'error': 'sample data not found'})
        with DATA_FILE.open('r', encoding='utf-8') as f:
            for line in f:
                records.append(json.loads(line))
    except Exception as e:
        return JSONResponse(status_code=500, content={'error': str(e)})
    return {'data': records}

@app.get('/api/order-flow/snapshot')
async def order_flow_snapshot():
    """Get current order flow snapshot."""
    try:
        proc = get_order_flow_processor()
        snapshot = proc.calculate_snapshot()
        return {
            'timestamp': snapshot.timestamp.isoformat(),
            'bid_ask_spread': snapshot.bid_ask_spread,
            'total_buy_volume': snapshot.total_buy_volume,
            'total_sell_volume': snapshot.total_sell_volume,
            'order_imbalance': snapshot.order_imbalance,
            'aggregates': [
                {
                    'price_level': agg.price_level,
                    'buy_volume': agg.buy_volume,
                    'sell_volume': agg.sell_volume,
                    'net_volume': agg.net_volume,
                    'trades_count': agg.trades_count
                }
                for agg in snapshot.aggregates
            ]
        }
    except Exception as e:
        return JSONResponse(status_code=500, content={'error': str(e)})

@app.get('/api/order-flow/imbalances')
async def order_flow_imbalances(limit: int = 10):
    """Get top price levels by imbalance."""
    try:
        proc = get_order_flow_processor()
        top = proc.get_top_imbalanced_levels(limit=limit)
        return {
            'imbalances': [
                {
                    'price_level': agg.price_level,
                    'buy_volume': agg.buy_volume,
                    'sell_volume': agg.sell_volume,
                    'net_volume': agg.net_volume
                }
                for agg in top
            ]
        }
    except Exception as e:
        return JSONResponse(status_code=500, content={'error': str(e)})

if __name__ == '__main__':
    import uvicorn
    uvicorn.run('app.main:app', host='127.0.0.1', port=8000, reload=True)
