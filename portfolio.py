import csv

portfolio = []

print("================================")
print(" STOCK PORTFOLIO TRACKER")
print("================================")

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
    ticker = input("Enter Stock Name: ")
    buy_price = get_positive_number("Enter Buy Price: ")
    quantity = get_positive_number("Enter Quantity: ")
    current_price = get_positive_number("Enter Current Price: ")

    investment, current_value, profit_loss = calculate_profit_loss(
        buy_price, quantity, current_price
    )

    percentage = (profit_loss / investment) * 100

    print("Investment:", investment)
    print("Current Value:", current_value)
    print("Profit/Loss:", profit_loss)
    print("Profit Percentage:", percentage, "%")

    portfolio.append({
        "Ticker": ticker,
        "Buy Price": buy_price,
        "Quantity": quantity,
        "Current Price": current_price,
        "Investment": investment,
        "Current Value": current_value,
        "Profit/Loss": profit_loss,
        "Percentage": percentage,
    })

    choice = input("Add another stock? (yes/no): ")
    if choice.lower() != "yes":
        break
total_investment = sum(stock["Investment"] for stock in portfolio)
total_current_value = sum(stock["Current Value"] for stock in portfolio)

total_profit_loss = total_current_value - total_investment

if total_investment > 0:
    overall_percentage = (total_profit_loss / total_investment) * 100
else:
    overall_percentage = 0

print("\n===== PORTFOLIO SUMMARY =====")
print("Total Investment:", total_investment)
print("Total Current Value:", total_current_value)
print("Total Profit/Loss:", total_profit_loss)
print("Overall Profit Percentage:", round(overall_percentage, 2), "%")
print("\n========== PORTFOLIO SUMMARY ==========")

for stock in portfolio:
    print(stock["Ticker"], "Profit/Loss:", round(stock["Profit/Loss"], 2),
          "Percentage:", round(stock["Percentage"], 2), "%")

print("---------------------------------------")
print("Total Investment:", round(total_investment, 2))
print("Current Value:", round(total_current_value, 2))
print("Total Profit/Loss:", round(total_profit_loss, 2))
print("Overall Profit Percentage:", round(overall_percentage, 2), "%")
with open("portfolio_summary.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=portfolio[0].keys())
    writer.writeheader()
    writer.writerows(portfolio)

print("\nPortfolio saved successfully!")