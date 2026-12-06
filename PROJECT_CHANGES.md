# EventTrade Engine — Revamp Change Report

This document records the repository-level cleanup and modernization performed
for the EventTrade Engine derivative. It is intentionally separate from the
upstream attribution in `NOTICE`.

## Kept

- Asynchronous event-driven trading-engine architecture.
- Core market-domain models: data, events, orders, trades, instruments, accounts,
  cash, positions, and exchanges.
- Python and native C++ order-book implementations.
- pybind11-based Python/C++ binding layer.
- Execution, portfolio, and strategy dispatch subsystems.
- CSV and synthetic exchanges for local/reproducible operation.
- Historical backtesting and calculation utilities.
- Existing regression tests that still cover supported functionality.
- Vendored C++ dependencies and their original license/attribution files.
- Apache-2.0 `LICENSE` and required upstream attribution in `NOTICE`.

## Modified

- Renamed the first-party Python package from the legacy package name to
  `eventtrade` and renamed first-party C++ namespaces/include paths accordingly.
- Renamed package metadata, environment flags, CLIs, tests, fixtures, docs, and
  configuration to EventTrade terminology.
- Modernized Python packaging for Python 3.9–3.11 and removed the obsolete
  `numpy.distutils` compiler hook.
- Updated older pandas, Matplotlib, pytest, and asyncio usage for modern Python
  and dependency versions.
- Replaced obsolete asynchronous-stream and periodic-cache dependencies with
  focused internal implementations.
- Simplified the CMake project and verified the standalone C++ core build.
- Cleaned the runtime so it creates an event loop explicitly when modern Python
  does not provide a default loop.
- Standardized first-party source documentation with module/file purpose
  comments and targeted explanations around non-obvious logic.
- Reworked documentation, setup instructions, CI, build files, and repository
  metadata around the supported local engine use case.

## Removed

- Generated virtual environments, caches, compiled binaries, build directories,
  and package metadata.
- Obsolete live-provider adapters and samples that were no longer suitable for a
  reproducible portfolio project (legacy Coinbase, IEX, TDA, and IB paths).
- Unused Kafka adapter.
- Legacy Tornado/Perspective embedded UI and its unused table integration.
- Stale documentation assets and build scaffolding tied to removed components.
- Obsolete dependencies that were only required by removed or replaced code.
- Noisy normal-path debug prints from the engine loop.

## Added

- Configurable pre-trade `RiskManager` controls:
  - maximum order quantity
  - maximum order notional
  - maximum projected position quantity
  - maximum open orders
  - kill switch
- Structured risk decisions explaining approval/rejection reasons.
- Focused regression tests for the new risk controls.
- Deterministic order-book demonstration service backed by the real `OrderBook`.
- Expanded engineering dashboard with:
  - engine overview
  - backtesting analytics and event trace
  - live order-book simulation
  - risk-control demonstration
  - measured performance benchmark
- Reproducible order-book benchmark reporting throughput and average operation
  latency.
- Architecture/component documentation and a supported example strategy.

## Validation

The final source tree was validated with:

```text
41 Python tests passing
Python source compilation passing
Standalone C++ core CMake build passing
Backtest worker smoke-tested
Order-book benchmark smoke-tested
```

Benchmark values intentionally are not hard-coded into project claims; run the
benchmark on the target machine before quoting performance numbers.
