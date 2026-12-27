# Stock Portfolio Tracker

**CodeAlpha Python Programming Internship (M1) — Task 2**

A command-line Stock Portfolio Tracker written in pure Python that calculates total investment value and per-holding allocation percentages using hardcoded stock prices, with optional export to structured `.csv` or formatted `.txt` reports.

## Features

- Hardcoded dictionary of 8 major tickers (`AAPL`, `TSLA`, `GOOGL`, `MSFT`, `AMZN`, `NVDA`, `META`, `NFLX`)
- Interactive CLI with `list` and `done` commands and input validation
- Automatic aggregation when the same ticker is entered multiple times
- Portfolio allocation percentage breakdown per holding
- Optional export to `.csv` (Excel/Pandas ready), `.txt`, or both
- Zero third-party dependencies (Python standard library only)

## Project Structure

```text
CodeAlpha_StockPortfolioTracker/
├── stock_portfolio_tracker.py
├── sample_portfolio_summary.csv
├── sample_portfolio_summary.txt
├── .gitignore
├── LICENSE
└── README.md
```

## Requirements

- Python 3.8+ (no external packages required)

## Usage

```bash
gh repo clone RohitxPrajapati/CodeAlpha_StockPortfolioTracker
cd CodeAlpha_StockPortfolioTracker
python stock_portfolio_tracker.py
```

Enter stock tickers and share quantities when prompted, type `done` to view the summary, and select an export format (`1` CSV, `2` TXT, `3` Both, `4` Skip).

## Sample Output

```text
==============================================================
PORTFOLIO SUMMARY
==============================================================
Ticker         Qty    Unit Price     Total Value    Allocation
--------------------------------------------------------------
AAPL             5       $180.00         $900.00        18.00%
AMZN            10       $190.00       $1,900.00        38.00%
GOOGL            4       $175.00         $700.00        14.00%
TSLA             6       $250.00       $1,500.00        30.00%
--------------------------------------------------------------
TOTAL INVESTMENT                       $5,000.00       100.00%
==============================================================
```

See `sample_portfolio_summary.csv` and `sample_portfolio_summary.txt` for exported file examples.

## Author

**Rohit Prajapati**  
B.Tech CSE (Data Science & Artificial Intelligence) — SRM University Delhi-NCR, Sonepat  
GitHub: @RohitxPrajapati

## License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.
