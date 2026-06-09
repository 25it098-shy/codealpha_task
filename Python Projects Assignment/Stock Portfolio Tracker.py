Task 2: Stock Portfolio Tracker
stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 320
}

total_investment = 0

n = int(input("Enter number of stocks: "))

for i in range(n):
    stock_name = input("Enter stock name: ").upper()
    quantity = int(input("Enter quantity: "))

    if stock_name in stocks:
        total_investment += stocks[stock_name] * quantity

print("Total Investment Value =", total_investment)

with open("portfolio.txt", "w") as file:
    file.write("Total Investment Value = " + str(total_investment))
