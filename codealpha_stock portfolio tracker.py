
# Stock prices (hardcoded dictionary)
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 320
}

portfolio = {}
total_investment = 0

print("=== Stock Portfolio Tracker ===")

# Input number of stocks
n = int(input("How many different stocks do you want to add? "))

# Taking user input
for i in range(n):
    stock = input("\nEnter stock name (AAPL, TSLA, GOOG, MSFT): ").upper()
    qty = int(input("Enter quantity: "))

    if stock in stock_prices:
        value = stock_prices[stock] * qty
        portfolio[stock] = qty
        total_investment += value
    else:
        print("Stock not found in database!")

# Output result
print("\n=== Portfolio Summary ===")
for stock, qty in portfolio.items():
    print(f"{stock}: {qty} shares")

print(f"\nTotal Investment Value: ${total_investment}")

# Optional: Save to file
save = input("\nDo you want to save result to file? (yes/no): ").lower()

if save == "yes":
    with open("portfolio.txt", "w") as file:
        file.write("Stock Portfolio Summary\n\n")
        for stock, qty in portfolio.items():
            file.write(f"{stock}: {qty} shares\n")
        file.write(f"\nTotal Investment: ${total_investment}\n")

    print("Data saved to portfolio.txt successfully!")