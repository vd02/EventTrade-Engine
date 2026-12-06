# Changelog

## 1.0.0 — EventTrade modernization

### Renamed
- Rebranded the repository to **EventTrade Engine**.
- Renamed the Python package from the legacy identifier to `eventtrade`.
- Renamed C++ include paths, namespaces, environment variables, CLI commands, and test fixture paths consistently.

### Added
- Executable pre-trade risk rules: order quantity, order notional, projected position, open orders, and kill switch.
- Engineering dashboard with engine overview, backtesting, real order-book depth, risk/matching simulation, event traces, and measured performance.
- Reproducible order-book benchmark supporting Python and the optional C++ binding.
- Focused architecture and Windows setup documentation.
- Repository-level tests for branding/interface and risk controls.

### Modernized
- Python 3.11 packaging/build path using setuptools rather than the removed `numpy.distutils` compiler hook.
- Pandas forward-fill calls and Matplotlib shared-axis behavior for modern versions.
- Pytest setup hooks and UTF-8 file handling on Windows.
- Version metadata is now consistent at `1.0.0`.

### Removed
- Generated virtual environments, caches, compiled binaries, and package/build artifacts.
- Legacy provider-specific Coinbase, IEX, TDA, and Interactive Brokers adapters and samples.
- Unused Kafka stub.
- Legacy embedded Tornado/Perspective UI in favor of the focused Flask demonstration interface.
- Stale documentation build assets and unused images.
