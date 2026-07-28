stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 145,
    "MSFT": 330
}
portfolio = {}
total_investment = 0 # 

print("Available stocks:", ", ".join(stock_prices.keys())) # Join operator here adds all stock prices in a single line
print("Enter 'done' when you're finished adding stocks.\n")


while True: # jab tak value sahi hai loop chalega
    stock_name = input("Enter stock name (or 'done' to finish): ").upper() # upper as all stock are in uppercase

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print(f"Sorry, {stock_name} is not in our price list. Try again.\n")
        continue

    quantity = int(input(f"Enter quantity of {stock_name}: ")) # loop ke andar

    
    value = stock_prices[stock_name] * quantity
    total_investment += value


    portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity

    print(f"Added {quantity} shares of {stock_name} (${value})\n")


print("\n--- Portfolio Summary ---")
for stock, qty in portfolio.items(): # qty = quantity
    print(f"{stock}: {qty} shares each ${stock_prices[stock]} = ${qty * stock_prices[stock]}")

print(f"\nTotal Investment: ${total_investment}")


save = input("\nSave this summary to a file? (yes/no): ").lower()

if save == "yes":
    filename = input("Enter a filename to save as (without extension like .txt or .csv): ") # enter file name you wanna save as
    filename = filename + ".txt"  # add the extension automatically

    with open(filename, "w") as file:
        file.write("--- Portfolio Summary ---\n")
        for stock, qty in portfolio.items():
            file.write(f"{stock}: {qty} shares each ${stock_prices[stock]} = ${qty * stock_prices[stock]}\n")
        file.write(f"\nTotal Investment: ${total_investment}\n")

    print(f"Saved to {filename}")