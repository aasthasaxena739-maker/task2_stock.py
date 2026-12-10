stock_prices = {
"AAPL": 180,
"TSLA": 250,
"GOOGL": 140,
"AMZN": 190,
"MSFT": 420
}

portfolio = {}
total_investment = 0

print("===== STOCK PORTFOLIO TRACKER =====")

n = int(input("Enter number of stocks: "))

for i in range(n):

    name = input("Enter stock name: ").upper()
    quantity = int(input("Enter quantity: "))

if name in stock_prices:
    investment = stock_prices[name] * quantity

    portfolio[name] = investment
    total_investment += investment

    print("Investment:", investment)

else:
    print("Stock not available!")

print("\n===== PORTFOLIO SUMMARY =====")

for name, value in portfolio.items():
    print(name, ":", value)

    print("Total Investment:", total_investment)

    with open("portfolio.txt", "w") as file:
        file.write("Stock Portfolio Report\n")

for name, value in portfolio.items():
    file.write(f"{name}: {value}\n")

file.write(f"Total Investment: {total_investment}\n")

print("Report saved successfully!")