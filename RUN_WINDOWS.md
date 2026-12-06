# Running EventTrade Engine on Windows

## 1. Install prerequisites

Use Python **3.11 64-bit**. For the native extension, install **Visual Studio Build Tools** and select **Desktop development with C++** plus a current Windows SDK.

## 2. Create a clean environment

From the repository root in Command Prompt:

```bat
py -3.11 -m venv .venv
.venv\Scripts\activate.bat
```

Verify that the virtual environment is first:

```bat
where python
python --version
```

## 3. Install

```bat
python -m pip install --upgrade pip setuptools wheel
python -m pip install -e ".[dev]"
```

The install compiles the C++ extension using MSVC.

## 4. Verify

```bat
python -c "import eventtrade; print('EventTrade', eventtrade.__version__)"
python -m pytest -q .\eventtrade\tests .\tests
```

## 5. Start the dashboard

```bat
python interface\server.py
```

Open `http://localhost:5050`.

## 6. Benchmark Python vs C++

Python core:

```bat
set EVENTTRADE_USE_CPP=
python benchmarks\order_book_benchmark.py --orders 20000
```

C++ binding:

```bat
set EVENTTRADE_USE_CPP=1
python benchmarks\order_book_benchmark.py --orders 20000
```

## Troubleshooting

If `eventtrade.binding` fails to build, confirm that `cl.exe` is available from a Visual Studio Developer Command Prompt or that the C++ Build Tools workload is installed. Do not copy a `.pyd` from another machine or Python version into the repository; native binaries are generated locally and ignored by Git.
