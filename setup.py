"""Setuptools build configuration for EventTrade Engine.

The project exposes a pure-Python engine by default and also builds an optional
native C++ extension at ``eventtrade.binding`` from the vendored C++ sources.
"""

from pathlib import Path
import os
import sys

from setuptools import Extension, find_packages, setup

ROOT = Path(__file__).resolve().parent
PACKAGE_NAME = "eventtrade-engine"
VERSION = "1.0.0"

if sys.version_info < (3, 9):
    raise RuntimeError("EventTrade Engine requires Python 3.9 or newer.")

long_description = (ROOT / "README.md").read_text(encoding="utf-8")

requires = [
    "Flask>=3.0",
    "matplotlib>=3.7",
    "numpy>=1.24",
    "pandas>=2.0",
    "pybind11>=2.10",
    "pytz>=2023.3",
    "traitlets>=5.9",
]

requires_dev = [
    "black>=24.0",
    "flake8>=7.0",
    "mypy>=1.8",
    "pytest>=8.0",
    "pytest-cov>=5.0",
]

sources = [
    "eventtrade/cpp/src/config/enums.cpp",
    "eventtrade/cpp/src/config/parser.cpp",
    "eventtrade/cpp/src/core/instrument/instrument.cpp",
    "eventtrade/cpp/src/core/exchange/exchange.cpp",
    "eventtrade/cpp/src/core/data/data.cpp",
    "eventtrade/cpp/src/core/data/event.cpp",
    "eventtrade/cpp/src/core/data/order.cpp",
    "eventtrade/cpp/src/core/data/trade.cpp",
    "eventtrade/cpp/src/core/position/account.cpp",
    "eventtrade/cpp/src/core/position/cash.cpp",
    "eventtrade/cpp/src/core/position/position.cpp",
    "eventtrade/cpp/src/core/order_book/price_level.cpp",
    "eventtrade/cpp/src/core/order_book/collector.cpp",
    "eventtrade/cpp/src/core/order_book/order_book.cpp",
    "eventtrade/cpp/src/python/binding.cpp",
]

extension = Extension(
    "eventtrade.binding",
    define_macros=[("HAVE_SNPRINTF", "1")],
    include_dirs=[
        "eventtrade/cpp/include",
        "eventtrade/cpp/third/date/",
        "eventtrade/cpp/third/pybind11/",
        "eventtrade/cpp/third/pybind11_json/",
        "eventtrade/cpp/third/nlohmann_json/",
    ],
    extra_compile_args=["/std:c++14"] if os.name == "nt" else ["-Wall", "-std=c++14"],
    sources=sources,
)

setup(
    name=PACKAGE_NAME,
    version=VERSION,
    description="Event-driven trading, order-book, risk, and backtesting engine",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="Varun Dixit",
    license="Apache-2.0",
    install_requires=requires,
    extras_require={"dev": requires_dev},
    python_requires=">=3.9,<3.12",
    classifiers=[
        "Development Status :: 4 - Beta",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: C++",
    ],
    keywords="event-driven trading backtesting risk order-book cpp pybind11",
    packages=find_packages(exclude=["eventtrade.cpp*", "eventtrade.tests*"]),
    include_package_data=True,
    zip_safe=False,
    entry_points={
        "console_scripts": [
            "eventtrade=eventtrade.__main__:main",
            "eventtrade-synthetic-server=eventtrade.exchange.synthetic.server:main",
            "eventtrade-view-results=eventtrade.strategy.calculations:main",
        ]
    },
    ext_modules=[extension],
)
