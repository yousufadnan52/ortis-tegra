# Ortis Tegra

[Open the portfolio dashboard](https://yousufadnan52.github.io/ortis-tegra/)

Explore how a simulated USD equity fund changes in value when its euro holdings are translated at historical exchange rates. Select a reporting period, inspect security values and compare performance with a simulated equity index or an 80% equity and 20% cash benchmark.

## Market data and assumptions

[DEXUSEU](https://fred.stlouisfed.org/series/DEXUSEU), U.S. Dollars to Euro Spot Exchange Rate, Board of Governors of the Federal Reserve System (US), H.10, via FRED, Federal Reserve Bank of St. Louis. The [2025 snapshot](eurusd.csv) includes 250 published observations from January 2 through December 31. Missing observations are excluded. FX reference dates determine the reporting calendar.

All names, prices, positions and benchmarks are synthetic. No investment results are claimed. Python generates repeatable equity prices. [DuckDB SQL](valuation.sql) values each holding as units × local price × USD per local currency unit, rounded to cents. USD positions use 1. NAV adds $650,000 cash. Opening cost uses the first observation's FX rate. Holdings stay fixed with no distributions, fees, liabilities or external flows.

Volatility uses sample daily standard deviation and 252-session annualization. The Sharpe ratio uses a configurable annual rate, initially 4%. The blended benchmark holds zero-yield cash without rebalancing. Monthly returns include partial months at the range boundaries.

The reconciliation tab uses a separate fixed example. A missed purchase creates equal and opposite errors in securities and cash, leaving NAV unchanged.

## Run locally

Open index.html directly. All interactions run in the browser. No server or credentials are required.

To rebuild with Python 3.12, run these commands from the repository root.

```sh
python -m pip install -r requirements.txt
python build.py
```

The build reads the bundled CSV offline and checks every NAV against its positions. Run python fetch_fx.py only to refresh the historical snapshot. Browser checks in test_dashboard.py require Playwright and Chromium at /usr/bin/chromium.

GitHub Pages serves index.html from the main branch root.
