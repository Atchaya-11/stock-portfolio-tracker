import csv
import os

portfolio = []

print("================================")
print(" STOCK PORTFOLIO TRACKER")
print("================================")


# Load S&P 500 stock dataset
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


def get_positive_number(message):
    while True:
        try:
            value = float(input(message))

            if value > 0:
                return value

            print("Value must be greater than zero!")

        except ValueError:
            print("Please enter a valid number!")


def calculate_profit_loss(buy_price, quantity, current_price):
    investment = buy_price * quantity
    current_value = current_price * quantity
    profit_loss = current_value - investment

    return investment, current_value, profit_loss


while True:

    ticker = input("\nEnter Stock Ticker: ").strip().upper()

    if sp500_stocks and ticker not in sp500_stocks:
        print("Invalid ticker! Please enter an S&P 500 stock ticker.")
        continue

    if ticker in sp500_stocks:
        print("Company Name:", sp500_stocks[ticker])

    buy_price = get_positive_number("Enter Buy Price: ")
    quantity = get_positive_number("Enter Quantity: ")
    current_price = get_positive_number("Enter Current Price: ")

    investment, current_value, profit_loss = calculate_profit_loss(
        buy_price, quantity, current_price
    )

    percentage = (profit_loss / investment) * 100

    print("\nInvestment:", round(investment, 2))
    print("Current Value:", round(current_value, 2))
    print("Profit/Loss:", round(profit_loss, 2))
    print("Profit Percentage:", round(percentage, 2), "%")

    portfolio.append({
        "Ticker": ticker,
        "Company": sp500_stocks.get(ticker, "Unknown"),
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