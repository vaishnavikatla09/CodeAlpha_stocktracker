stock_prices = {"AAPL": 180, "TSLA": 250, "GOOGL": 140, "MSFT": 330}

print("Available stocks:", ", ".join(stock_prices))

portfolio = {}
total = 0

while True:
    name = input("Enter stock name (or 'done' to finish): ").upper().strip()
    if name == "DONE":
        break
    if name not in stock_prices:
        print("Stock not found. Try again.")
        continue
    try:
        qty = int(input("Enter quantity: "))
    except ValueError:
        print("Please enter a valid number.")
        continue
    portfolio[name] = portfolio.get(name, 0) + qty

print("\n--- Portfolio Summary ---")
for name, qty in portfolio.items():
    value = stock_prices[name] * qty
    total += value
    print(f"{name}: {qty} x ${stock_prices[name]} = ${value}")
print(f"Total investment: ${total}")

with open("portfolio.txt", "w") as f:
    for name, qty in portfolio.items():
        f.write(f"{name}: {qty} shares\n")
    f.write(f"Total investment: ${total}\n")
print("Saved to portfolio.txt")