# EventTrade Engine

EventTrade Engine is an event-driven trading and backtesting framework built around a Python orchestration layer and an optional C++ order-book core. It is designed as an engineering project first: the repository demonstrates event dispatch, order lifecycle management, pre-trade risk checks, exchange abstraction, portfolio state, backtesting, native bindings, testing, and local performance measurement.

> This repository is a derivative modernization of the open-source AsyncAlgoTrading/aat project. See `NOTICE` and `LICENSE` for attribution and license details.

## What it demonstrates

- **Async event engine** — market data and internal events are routed through asynchronous handlers.
- **Order lifecycle** — strategies submit orders through risk and execution managers before exchange handling.
- **Order book** — price levels, matching, cancellations, partial fills, and order flags are implemented in Python with an optional C++ binding.
- **Order flags** — Fill-or-Kill, All-or-None, and Immediate-or-Cancel behavior is covered by regression tests.
- **Pre-trade risk** — configurable maximum order quantity, order notional, projected position quantity, open-order count, and a kill switch.
- **Portfolio state** — positions, cash, prices, realized/unrealized values, and history are tracked by the portfolio subsystem.
- **Backtesting** — strategies run against historical CSV market data using the same event model.
- **Engineering dashboard** — the local Flask interface exposes the engine pipeline, backtest analytics, order-book depth, risk decisions, event traces, and measured benchmark results.
- **C++ / Python interoperability** — the native layer is exposed through pybind11 and can be selected with `EVENTTRADE_USE_CPP=1` after compilation.

## Architecture

```text
Market Data
    │
    ▼
Event Dispatcher ─────► Strategy
                           │
                           ▼
                      Risk Manager
                           │
                    approved / rejected
                           │
                           ▼
                    Execution Manager
                           │
                           ▼
                 Exchange / Order Book
                           │
                      fills / events
                           │
                           ▼
                    Portfolio Manager
```

The local demonstration layer is deliberately separate from the core engine:

```text
Browser
  │
  ▼
Flask API
  ├── engine overview
  ├── order-book demo
  ├── risk evaluation
  ├── measured benchmark
  └── isolated backtest worker ──► TradingEngine
```

See [ARCHITECTURE.md](ARCHITECTURE.md) for a subsystem-by-subsystem explanation.

## Quick start — Windows

Use **Python 3.11 64-bit** and Visual Studio Build Tools with **Desktop development with C++** installed.

```bat
py -3.11 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install --upgrade pip setuptools wheel
python -m pip install -e ".[dev]"
python -m pytest -q .\eventtrade\tests .\tests
python interface\server.py
```

Open `http://localhost:5050`.

Full Windows instructions are in [RUN_WINDOWS.md](RUN_WINDOWS.md).

## Run a backtest directly

```bat
python interface\run_backtest.py sma_crossover
```

Available demo strategies:

- `buy_and_hold`
- `sma_crossover`
- `stop_percent`

## Run the benchmark

Python path:

```bat
python benchmarks\order_book_benchmark.py --orders 20000
```

Native C++ path after the extension is built:

```bat
set EVENTTRADE_USE_CPP=1
python benchmarks\order_book_benchmark.py --orders 20000
```

The benchmark prints measured throughput and average operation time. Do not publish or use performance numbers on a resume until they are measured on the target machine.

## Repository layout

```text
eventtrade/              Core Python package
  config/                Enums and dynamic configuration loading
  core/                  Domain models, order book, instruments, positions
  cpp/                   Native C++ implementation and pybind11 bindings
  engine/                Event loop and dispatch managers
  exchange/              CSV, synthetic, and test exchange adapters
  strategy/              Strategy base classes and analytics
  tests/                 Core regression tests
interface/               Flask engineering demo and backtest worker
benchmarks/              Reproducible local performance measurements
data/sample/             Small historical dataset used by the demo
docs/                    Focused component documentation
examples/                Usage guidance
config/                   Runnable local engine configuration
tests/                    Repository-level integration/contract tests
```

## Design choices

**Why keep both Python and C++?** Python makes the strategy/event layer easy to extend; the C++ layer demonstrates how performance-sensitive domain models can be exposed without rewriting the orchestration layer.

**Why run web backtests in a subprocess?** `TradingEngine` owns event-loop/application state. A fresh process makes repeated requests deterministic and prevents singleton/event-loop state from leaking between runs.

**Why remove old live-provider adapters?** The repository is intended to demonstrate the engine itself. Legacy broker/provider integrations that required external credentials or deprecated APIs were removed so the remaining code is runnable, testable, and focused.

## Testing

```bat
python -m pytest -q .\eventtrade\tests .\tests
```

The suite covers enums, instruments, order/trade models, order-book matching and flags, periodic behavior, portfolio calculations, compatibility helpers, risk controls, and interface contracts.

## Attribution and license

This repository contains derivative work based on AsyncAlgoTrading/aat and retains the Apache License 2.0 terms. Upstream attribution is documented in [NOTICE](NOTICE). Bundled third-party C++ libraries retain their own notices/licenses inside `eventtrade/cpp/third/`.


## Revamp notes

See `PROJECT_CHANGES.md` for a concise kept/modified/removed/added change report.

