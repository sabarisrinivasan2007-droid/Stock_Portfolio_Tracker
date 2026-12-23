stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 170
}

total_investment = 0

print("===== STOCK PORTFOLIO TRACKER =====")

while True:
    stock_name = input("\nEnter stock name (or 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name in stock_prices:
        quantity = int(input("Enter quantity: "))

        investment = stock_prices[stock_name] * quantity
        total_investment += investment

        print("Stock:", stock_name)
        print("Investment: $", investment)
    else:
        print("Stock not available!")

print("\nTotal Investment: $", total_investment)

with open("portfolio.txt", "w") as file:
    file.write(f"Total Investment: ${total_investment}")

print("Portfolio saved successfully!")
