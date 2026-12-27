"""CodeAlpha Python Programming Internship (M1) - Task 2: Stock Portfolio Tracker.

Calculates total investment value and portfolio allocation percentages using
hardcoded stock prices, with optional export to CSV or TXT files.
"""

from __future__ import annotations

import csv
from datetime import datetime
from pathlib import Path

STOCK_PRICES: dict[str, float] = {
    "AAPL": 180.00,
    "TSLA": 250.00,
    "GOOGL": 175.00,
    "MSFT": 420.00,
    "AMZN": 190.00,
    "NVDA": 135.00,
    "META": 520.00,
    "NFLX": 680.00,
}


def display_available_stocks(prices: dict[str, float]) -> None:
    """Display supported stock tickers and hardcoded prices (USD/share)."""
    print("\nAvailable Stocks (USD/share):")
    print("-" * 30)
    for ticker, price in prices.items():
        print(f"  {ticker:<8} ${price:>8,.2f}")
    print("-" * 30)


def get_positive_quantity(prompt: str) -> int | None:
    """Prompt until a positive integer is entered, or return None on blank."""
    while True:
        raw = input(prompt).strip()
        if not raw:
            return None
        try:
            quantity = int(raw)
            if quantity > 0:
                return quantity
            print("Quantity must be greater than 0. Please try again.")
        except ValueError:
            print("Please enter a valid whole number.")


def collect_portfolio(prices: dict[str, float]) -> dict[str, int]:
    """Collect stock tickers and share quantities from user input."""
    portfolio: dict[str, int] = {}
    print("\nEnter stock holdings. Type 'list' for tickers or 'done' to finish.")

    while True:
        try:
            ticker = input("\nStock ticker: ").strip().upper()
        except (KeyboardInterrupt, EOFError):
            print("\nInput stopped.")
            break

        if ticker == "DONE":
            break
        if ticker == "LIST":
            display_available_stocks(prices)
            continue
        if not ticker:
            continue
        if ticker not in prices:
            print(f"'{ticker}' is not supported. Type 'list' to see valid tickers.")
            continue

        quantity = get_positive_quantity(f"Quantity of {ticker} (blank to cancel): ")
        if quantity is None:
            print("Entry cancelled.")
            continue

        portfolio[ticker] = portfolio.get(ticker, 0) + quantity
        print(f"Added {quantity} share(s) of {ticker} (total: {portfolio[ticker]}).")

    return portfolio


def calculate_summary(
    portfolio: dict[str, int], prices: dict[str, float]
) -> tuple[list[dict[str, str | int | float]], float]:
    """Compute per-holding value, allocation percentage, and total investment."""
    total_investment = sum(qty * prices[ticker] for ticker, qty in portfolio.items())
    rows: list[dict[str, str | int | float]] = []

    for ticker, qty in sorted(portfolio.items()):
        unit_price = prices[ticker]
        total_value = qty * unit_price
        allocation_pct = (total_value / total_investment * 100) if total_investment > 0 else 0.0
        rows.append(
            {
                "ticker": ticker,
                "quantity": qty,
                "unit_price": unit_price,
                "total_value": total_value,
                "allocation_pct": allocation_pct,
            }
        )

    return rows, total_investment


def build_summary_lines(
    rows: list[dict[str, str | int | float]], total_investment: float
) -> list[str]:
    """Format aligned portfolio summary lines for console and TXT output."""
    lines = [
        "=" * 62,
        "PORTFOLIO SUMMARY",
        "=" * 62,
        f"{'Ticker':<10}{'Qty':>8}{'Unit Price':>14}{'Total Value':>16}{'Allocation':>14}",
        "-" * 62,
    ]
    for row in rows:
        unit_str = f"${row['unit_price']:,.2f}"
        total_str = f"${row['total_value']:,.2f}"
        alloc_str = f"{row['allocation_pct']:.2f}%"
        lines.append(
            f"{row['ticker']:<10}{row['quantity']:>8}{unit_str:>14}{total_str:>16}{alloc_str:>14}"
        )
    grand_total_str = f"${total_investment:,.2f}"
    lines.extend(
        [
            "-" * 62,
            f"{'TOTAL INVESTMENT':<32}{grand_total_str:>16}{'100.00%':>14}",
            "=" * 62,
        ]
    )
    return lines


def save_to_csv(
    rows: list[dict[str, str | int | float]], total_investment: float, filepath: Path
) -> None:
    """Export portfolio summary to a CSV file ready for Excel or Pandas."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with filepath.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(
            [
                "Timestamp",
                "Ticker",
                "Quantity",
                "Unit Price (USD)",
                "Total Value (USD)",
                "Allocation (%)",
            ]
        )
        for row in rows:
            writer.writerow(
                [
                    timestamp,
                    row["ticker"],
                    row["quantity"],
                    f"{row['unit_price']:.2f}",
                    f"{row['total_value']:.2f}",
                    f"{row['allocation_pct']:.2f}",
                ]
            )
        writer.writerow([])
        writer.writerow(["TOTAL INVESTMENT", "", "", "", f"{total_investment:.2f}", "100.00"])


def save_to_txt(
    rows: list[dict[str, str | int | float]], total_investment: float, filepath: Path
) -> None:
    """Export formatted portfolio summary to a TXT file."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    lines = [f"Generated: {timestamp}"] + build_summary_lines(rows, total_investment)
    filepath.write_text("\n".join(lines) + "\n", encoding="utf-8")


def prompt_export(
    rows: list[dict[str, str | int | float]], total_investment: float
) -> None:
    """Ask the user whether to export the summary as CSV, TXT, or both."""
    print("\nSave report?")
    print("  1. CSV (.csv)")
    print("  2. Text (.txt)")
    print("  3. Both (.csv and .txt)")
    print("  4. Skip")

    choice = input("Select an option (1-4): ").strip()
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    if choice in {"1", "3"}:
        csv_path = Path(f"portfolio_summary_{stamp}.csv")
        save_to_csv(rows, total_investment, csv_path)
        print(f"Saved CSV report to: {csv_path.resolve()}")

    if choice in {"2", "3"}:
        txt_path = Path(f"portfolio_summary_{stamp}.txt")
        save_to_txt(rows, total_investment, txt_path)
        print(f"Saved TXT report to: {txt_path.resolve()}")

    if choice not in {"1", "2", "3"}:
        print("Report not saved.")


def main() -> None:
    print("=== CodeAlpha Stock Portfolio Tracker ===")
    display_available_stocks(STOCK_PRICES)
    portfolio = collect_portfolio(STOCK_PRICES)

    if not portfolio:
        print("\nNo stocks entered. Exiting.")
        return

    rows, total_investment = calculate_summary(portfolio, STOCK_PRICES)
    print("\n" + "\n".join(build_summary_lines(rows, total_investment)))
    prompt_export(rows, total_investment)


if __name__ == "__main__":
    main()
