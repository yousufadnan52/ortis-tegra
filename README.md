# Ortis Tegra | Portfolio analytics

[Open the interactive dashboard](https://yousufadnan52.github.io/ortis-tegra/)

Ortis Tegra tracks how a portfolio changes over time and shows how to spot errors that a total can hide. It combines **10 simulated investments** with **250 historical exchange rates** to compare values in US dollars across 2025.

## How can the total be right when the records are wrong?

Open **Reconciliation** to see a purchase missing from the internal records. The bank recorded two shares at €50 each. The internal records still show the €100 as cash.

| What we check | Internal records | Bank statement | Difference |
|---|---:|---:|---:|
| Shares owned | 10 | 12 | −2 |
| Cash | €500 | €400 | +€100 |
| Total value at €50 per share | €1,000 | €1,000 | €0 |

The two errors cancel out. Checking shares and cash separately catches both, so the dashboard flags the report for review. Select **Replay with missing purchase included** to see both differences clear.

This example uses a separate sample account. The dashboard shows the correction without changing the underlying data.

## Explore the portfolio

| Question | Where to look |
|---|---|
| How much did the portfolio grow or fall? | **Overview** shows the total value, percentage change and cash balance. Pick dates or move the slider. Hover over the chart to inspect a day. |
| Where is the money invested? | **Overview** groups investments by industry. **Holdings & exposure** lets you search, sort and filter by industry or currency. Compare each investment’s share of the total and its gain or loss since the opening date. |
| How did the portfolio compare with the market? | **Performance & risk** compares the fund with a simulated stock index or a mix of 80% stocks and 20% cash. Select a month to compare returns for the same dates. |
| How large were the losses along the way? | **Performance & risk** shows the largest fall from a previous high and whether the portfolio recovered. It also measures how much daily returns varied. |
| Was the extra return worth the risk? | Adjust the assumed risk-free rate to see how the Sharpe ratio changes. This measure compares the return above that rate with how much returns fluctuate. |

Hover over an information icon or open the **Glossary** for definitions.

## How the analysis works

1. **Collect the data.** [Python](fetch_fx.py) downloads the Federal Reserve’s [daily dollar value of one euro](https://fred.stlouisfed.org/series/DEXUSEU) from FRED. The [saved CSV](eurusd.csv) covers January 2 through December 31, 2025. Dates without a published rate are excluded.
2. **Put everything in one currency.** [Python](build.py) pairs each simulated price with the rate for that date. [DuckDB SQL](valuation.sql) multiplies shares by price, converts euro amounts to dollars and rounds each holding to cents. This produces 2,500 daily holding values.
3. **Check the totals.** The build checks that every date has ten distinct investments. It adds $650,000 in cash and verifies that the holdings shown for each date add up to the reported portfolio value, also called net asset value (NAV).
4. **Compare periods.** [JavaScript](template.html) recalculates returns and risk measures for the dates you select. HTML and CSS display the results. GitHub Pages hosts the dashboard, so visitors can explore it without signing in.

**What’s real and what’s simulated?** The exchange rates are historical. The companies, share prices, holdings and comparison indexes are simulated. The portfolio holds the same number of shares throughout the year and excludes fees, dividends, liabilities and cash flows. The results illustrate the analysis.

<details>
<summary>Calculation assumptions</summary>

- The opening cost uses the first available exchange rate. The value on each later date uses that day’s rate.
- Period return is ending value divided by starting value, minus one. The first and last months can cover partial months.
- Volatility uses the sample standard deviation of daily returns multiplied by the square root of 252. The Sharpe ratio converts the annual risk-free rate (4% by default) to a daily rate using the same convention.
- The mixed benchmark starts with 80% in the index and 20% in cash. Cash earns no interest and the weights drift as the index moves.

</details>

## Run locally

Open `index.html` in a browser. The dashboard works offline.

To rebuild it with Python 3.12, run these commands from the repository root.

```sh
python -m pip install -r requirements.txt
python build.py
```

Run `python fetch_fx.py` before rebuilding only if you want to refresh the 2025 snapshot. The [browser tests](test_dashboard.py) require Playwright and Chromium at `/usr/bin/chromium`.
