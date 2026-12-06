# Getting Started

## Prerequisites

- Python 3.9–3.11 (Python 3.11 is the recommended tested target for Windows)
- pip/setuptools/wheel
- A C++14 compiler if you want the native binding

## Install

```bash
python -m venv .venv
```

Windows CMD:

```bat
.venv\Scripts\activate.bat
python -m pip install --upgrade pip setuptools wheel
python -m pip install -e ".[dev]"
```

Linux/macOS:

```bash
source .venv/bin/activate
python -m pip install --upgrade pip setuptools wheel
python -m pip install -e ".[dev]"
```

## Verify the package

```bash
python -c "import eventtrade; print(eventtrade.__version__)"
```

Expected project version: `1.0.0`.

## Run tests

```bash
python -m pytest -q ./eventtrade/tests ./tests
```

## Run the engineering dashboard

```bash
python interface/server.py
```

Open `http://localhost:5050`.

## Use the native C++ binding

The editable install builds `eventtrade.binding`. To tell the runtime to use it:

Windows CMD:

```bat
set EVENTTRADE_USE_CPP=1
```

PowerShell:

```powershell
$env:EVENTTRADE_USE_CPP = "1"
```

Then rerun the desired test, CLI, or benchmark command.

## Useful commands

```bash
python interface/run_backtest.py sma_crossover
python benchmarks/order_book_benchmark.py --orders 20000
python -m eventtrade --config config/synthetic.cfg
```
