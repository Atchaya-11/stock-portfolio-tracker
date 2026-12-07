import csv

total_investment = 0
total_current_value = 0

with open("stocks.csv", "r") as file:
    reader = csv.DictReader(file)

    for stock in reader:
        ticker = stock["Ticker"]
        buy_price = float(stock["Buy Price"])
        quantity = int(stock["Quantity"])
        current_price = float(stock["Current Price"])

        investment = buy_price * quantity
        current_value = current_price * quantity

        profit_loss = current_value - investment

        total_investment += investment
        total_current_value += current_value

        print("\nStock:", ticker)
        print("Investment:", investment)
        print("Current Value:", current_value)
        print("Profit/Loss:", profit_loss)

print("\n===== PORTFOLIO SUMMARY =====")

total_profit_loss = total_current_value - total_investment

print("Total Investment:", total_investment)
print("Current Value:", total_current_value)
print("Total Profit/Loss:", total_profit_loss)

if total_investment > 0:
    percentage = (total_profit_loss / total_investment) * 100
    print("Profit/Loss Percentage:", round(percentage, 2), "%")