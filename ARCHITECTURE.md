# EventTrade Engine Architecture

## 1. Core idea

EventTrade separates **market events**, **strategy logic**, **risk**, **execution**, **matching**, and **portfolio state**. The separation makes each subsystem testable and allows the same strategy model to run in simulation/backtest mode without hard-coding a broker.

## 2. Event pipeline

```text
Exchange.tick()
   │
   ▼
TradingEngine.run()
   │ merges asynchronous streams
   ▼
TradingEngine.processEvent()
   │
   ├──► Strategy callbacks
   └──► StrategyManager
           ├── PortfolioManager
           ├── RiskManager
           └── OrderManager
```

`TradingEngine` owns the asyncio loop, merges queued/exchange event streams, and dispatches callbacks registered by `EventHandler` implementations.

## 3. Order path

```text
Strategy.newOrder()
      │
      ▼
StrategyManagerOrderEntryMixin
      │
      ▼
RiskManager.evaluate_order()
      │
  ┌───┴────┐
reject   approve
  │          │
  ▼          ▼
REJECTED   OrderManager
              │
              ▼
            Exchange
              │
              ▼
       OrderBook / execution
```

The risk layer currently supports quantity, notional, projected position, open-order, and kill-switch checks. Defaults are permissive so existing strategies remain backward compatible.

## 4. Order book

The order book maintains sorted bid/ask price levels and uses a collector to stage matching events until a transaction can be committed or reverted. This is important for flags such as Fill-or-Kill and All-or-None, which may need to undo tentative matches.

Supported behavior includes:

- market and limit orders;
- stop-triggered orders;
- partial fills;
- cancellation/change handling;
- Fill-or-Kill;
- All-or-None;
- Immediate-or-Cancel.

The same domain concepts exist in Python and C++. `EVENTTRADE_USE_CPP=1` switches compatible models to the compiled binding when available.

## 5. Native layer

```text
Python API
   │
   ▼
pybind11 binding (`eventtrade.binding`)
   │
   ▼
C++14 domain/order-book implementation
```

The C++ headers live under `eventtrade/cpp/include/eventtrade/`; implementations live under `eventtrade/cpp/src/`. Vendored libraries are isolated under `eventtrade/cpp/third/` and are intentionally not modified by project-wide commenting/refactoring passes.

## 6. Exchange abstraction

The cleaned repository keeps adapters that are useful without external accounts:

- **CSV** — deterministic historical backtests;
- **SyntheticExchange** — generated local events for engine testing;
- **test harness** — internal exchange behavior testing.

Legacy provider-specific adapters were removed because they depended on external/deprecated services and did not improve the local engineering demonstration.

## 7. Portfolio

Portfolio components track position size, prices, investment/notional, realized/unrealized P&L, trades, cash, and their histories. Strategy-facing helpers query this state without coupling strategies directly to exchange implementations.

## 8. Web demonstration

The Flask app is intentionally outside the core package. It exposes:

- `/api/overview` — subsystem descriptions;
- `/api/backtest` — isolated strategy worker;
- `/api/orderbook` — real engine order-book depth;
- `/api/orderbook/simulate` — risk + matching demo;
- `/api/benchmark` — measured order-book workload;
- `/api/health` — local readiness.

No benchmark value is hard-coded into the UI.
