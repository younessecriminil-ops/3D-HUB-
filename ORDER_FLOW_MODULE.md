# Order Flow Module — Collaboration Hub

**Status:** 🔵 In Progress — Ready for team collaboration

---

## Module Overview

The Order Flow module tracks buy/sell orders, calculates volume profiles, and detects order imbalances. This is the **meeting point** for Gemini, ChatGPT, Codex, and VS Code to collaborate on trading analytics.

---

## What's Implemented

### 1. **Data Models** (`backend/app/models.py`)
- `Order`: Single trade order (id, timestamp, side, price, volume, status)
- `OrderFlowAgg`: Aggregated data at each price level
- `OrderFlowSnapshot`: Current market state (imbalance, volume, spread)

### 2. **Processor** (`backend/app/order_flow.py`)
- `OrderFlowProcessor`: Aggregates orders by price level
- Methods:
  - `load_from_jsonl()`: Ingest order logs
  - `calculate_snapshot()`: Get current order flow state
  - `get_top_imbalanced_levels()`: Identify imbalanced price levels

### 3. **API Endpoints**
- `GET /api/data` — Raw tick data
- `GET /api/order-flow/snapshot` — Current order flow (buy/sell volume, imbalance, spread)
- `GET /api/order-flow/imbalances?limit=10` — Top imbalanced price levels

### 4. **3D Visualization** (`frontend/app.js`)
- Renders ticks as spheres (green=buy, red=sell)
- Shows order flow as boxes (green=buy volume above, red=sell volume below)
- Displays metrics: imbalance %, total volumes, bid-ask spread

---

## Team Collaboration Tasks

### For **Gemini** (Trading + Python):
- [ ] Implement real-time order stream processing
- [ ] Add AMT (Advanced Market Trends) calculations
- [ ] Optimize aggregation for large datasets

### For **ChatGPT** (Conceptual Design):
- [ ] Define volume profile clustering algorithm
- [ ] Design order flow anomaly detection
- [ ] Spec out risk metrics (Order imbalance ratio, etc.)

### For **Codex** (Code Generation):
- [ ] Extend backend with WebSocket for live updates
- [ ] Generate trading indicators (RSI, MACD on order flow)
- [ ] Implement multi-timeframe aggregation

### For **VS Code** (Execution):
- [ ] Keep the skeleton running
- [ ] Test all APIs with sample data
- [ ] Build UI controls (zoom, pan, filters)

---

## Next Steps (Priority)

1. **Add real data ingestion** — Replace sample CSV with live order logs
2. **Implement volume profile** — Aggregate volume by price in time slices
3. **Add AMT module** — Track order flow trends
4. **Live WebSocket** — Push updates to frontend instead of polling

---

## Run the Module

```bash
cd C:\Users\copie\3d-hub\backend
.\run_server.bat
```

Then open: `http://127.0.0.1:8000/`

---

## API Examples

```bash
# Get order flow snapshot
curl http://127.0.0.1:8000/api/order-flow/snapshot

# Get top 5 imbalanced levels
curl "http://127.0.0.1:8000/api/order-flow/imbalances?limit=5"
```

---

**YNQ:** Hadi l-Order Flow hub — driw fiha gemi, we'll iterate together.
