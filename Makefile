PYTHON ?= python
CONFIG ?= ./config/synthetic.cfg

install: ## Install EventTrade Engine and development dependencies
	$(PYTHON) -m pip install -e ".[dev]"

run: ## Run the engine with the synthetic configuration
	$(PYTHON) -m eventtrade --config $(CONFIG)

runcpp: ## Run the engine with the compiled C++ implementation enabled
	EVENTTRADE_USE_CPP=1 $(PYTHON) -m eventtrade --config $(CONFIG)

web: ## Start the engineering demonstration dashboard
	$(PYTHON) interface/server.py

backtest: ## Run the default SMA backtest worker directly
	$(PYTHON) interface/run_backtest.py sma_crossover

benchmark: ## Benchmark the Python order-book path
	$(PYTHON) benchmarks/order_book_benchmark.py --orders 20000

benchmark-cpp: ## Benchmark the native C++ order-book path
	EVENTTRADE_USE_CPP=1 $(PYTHON) benchmarks/order_book_benchmark.py --orders 20000

test: ## Run the full Python regression suite
	$(PYTHON) -m pytest -q ./eventtrade/tests ./tests

compile: ## Compile Python sources to catch syntax errors without running them
	$(PYTHON) -m compileall -q eventtrade interface tests benchmarks

lint: ## Run Python linting
	$(PYTHON) -m flake8 eventtrade interface tests benchmarks setup.py

format: ## Apply Black to first-party Python code
	$(PYTHON) -m black eventtrade interface tests benchmarks setup.py

clean: ## Remove generated build/test/runtime artifacts
	find . -name "__pycache__" -type d -prune -exec rm -rf {} +
	find . -name "*.pyc" -delete
	rm -rf build dist *.egg-info .pytest_cache .coverage htmlcov .mypy_cache
	rm -rf _eventtrade_BACKTEST_*

help: ## Show available targets
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "%-22s %s\n", $$1, $$2}'

.DEFAULT_GOAL := help
.PHONY: install run runcpp web backtest benchmark benchmark-cpp test compile lint format clean help
