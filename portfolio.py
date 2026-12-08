import csv
import os
import yfinance as yf

portfolio = []

print("================================")
print(" STOCK PORTFOLIO TRACKER")
print("================================")


# Load S&P 500 dataset
def load_stocks():
    possible_paths = [
        "sp500_stocks.csv",
        os.path.join("sp500_stocks.csv", "sp500_stocks.csv")
    ]

    for path in possible_paths:
        if os.path.isfile(path):
            try:
                with open(path, "r", encoding="utf-8-sig", newline="") as file:
                    reader = csv.DictReader(file)
                    stocks = {}

                    for row in reader:
                        ticker = row.get("Symbol", "").strip().upper()
                        company = row.get("Security", "").strip()

                        if ticker:
                            stocks[ticker] = company

                    return stocks

            except (OSError, csv.Error) as error:
                print("Dataset error:", error)
                return {}

    print("S&P 500 dataset file not found!")
    return {}


sp500_stocks = load_stocks()
print("S&P 500 Stocks Loaded:", len(sp500_stocks))


# Get positive number
def get_positive_number(message):
    while True:
        try:
            value = float(input(message))

            if value > 0:
                return value

            print("Value must be greater than zero!")

        except ValueError:
            print("Please enter a valid number!")


# Get latest available stock price
def get_live_price(ticker):
    yahoo_ticker = ticker.replace(".", "-")
    stock = yf.Ticker(yahoo_ticker)

    data = stock.history(period="1d", interval="1m", auto_adjust=False)

    if data.empty:
        data = stock.history(period="5d", interval="1d", auto_adjust=False)

    if data.empty:
        raise ValueError("Stock price not available.")

    price = data["Close"].dropna().iloc[-1]

    if price <= 0:
        raise ValueError("Invalid stock price.")

    return float(price)


# Calculate profit and loss
def calculate_profit_loss(buy_price, quantity, current_price):
    investment = buy_price * quantity
    current_value = current_price * quantity
    profit_loss = current_value - investment

    return investment, current_value, profit_loss


# Main program
while True:

    ticker = input("\nEnter Stock Ticker: ").strip().upper()

    if not ticker:
        print("Please enter a ticker!")
        continue

    if sp500_stocks and ticker not in sp500_stocks:
        print("Invalid ticker! Enter an S&P 500 stock ticker.")
        continue

    company_name = sp500_stocks.get(ticker, "Unknown")

    if company_name != "Unknown":
        print("Company Name:", company_name)

    buy_price = get_positive_number("Enter Buy Price: ")
    quantity = get_positive_number("Enter Quantity: ")

    print("\nFetching latest available stock price...")

    try:
        current_price = get_live_price(ticker)
        print("Current Stock Price:", round(current_price, 2))

    except Exception as error:
        print("Unable to fetch stock price:", error)
        print("Please check your internet connection or ticker.")
        continue

    investment, current_value, profit_loss = calculate_profit_loss(
        buy_price, quantity, current_price
    )

    percentage = (profit_loss / investment) * 100

    print("\n========== STOCK DETAILS ==========")
    print("Investment:", round(investment, 2))
    print("Current Value:", round(current_value, 2))
    print("Profit/Loss:", round(profit_loss, 2))
    print("Profit Percentage:", round(percentage, 2), "%")

    portfolio.append({
        "Ticker": ticker,
        "Company": company_name,
        "Buy Price": buy_price,
        "Quantity": quantity,
        "Current Price": current_price,
        "Investment": investment,
        "Current Value": current_value,
        "Profit/Loss": profit_loss,
        "Percentage": percentage
    })

    choice = input("\nAdd another stock? (yes/no): ").strip().lower()

    if choice != "yes":
        break


# Portfolio summary
if portfolio:

    total_investment = sum(stock["Investment"] for stock in portfolio)
    total_current_value = sum(stock["Current Value"] for stock in portfolio)

    total_profit_loss = total_current_value - total_investment

    overall_percentage = (
        total_profit_loss / total_investment
    ) * 100

    print("\n========== PORTFOLIO SUMMARY ==========")

    for stock in portfolio:
        print(
            stock["Ticker"],
            "-",
            stock["Company"],
            "| Profit/Loss:",
            round(stock["Profit/Loss"], 2),
            "| Percentage:",
            round(stock["Percentage"], 2), "%"
        )

    print("---------------------------------------")
    print("Total Investment:", round(total_investment, 2))
    print("Current Value:", round(total_current_value, 2))
    print("Total Profit/Loss:", round(total_profit_loss, 2))
    print("Overall Profit Percentage:", round(overall_percentage, 2), "%")

    with open("portfolio_summary.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=portfolio[0].keys())
        writer.writeheader()
        writer.writerows(portfolio)

    print("\nPortfolio saved successfully!")

else:
    print("No stocks added.")