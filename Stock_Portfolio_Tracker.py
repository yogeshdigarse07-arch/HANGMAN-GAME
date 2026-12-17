import csv

def stock_portfolio_tracker():
    # 1. Hardcoded dictionary of stock prices
    stock_prices = {
        "AAPL": 180,
        "TSLA": 250,
        "GOOGL": 140,
        "MSFT": 370,
        "AMZN": 145
    }
    
    portfolio = {}
    total_investment = 0

    print("=== Stock Portfolio Tracker ===")
    print("Available Stocks:", ", ".join(stock_prices.keys()))
    print("Type 'done' when you are finished adding stocks.\n")

    # 2. User inputs stock names and quantity
    while True:
        ticker = input("Enter stock ticker (or 'done'): ").strip().upper()
        
        if ticker == 'DONE':
            break
            
        if ticker not in stock_prices:
            print(f"❌ '{ticker}' is not in our price list. Please choose from: {', '.join(stock_prices.keys())}\n")
            continue
            
        try:
            quantity = int(input(f"Enter quantity for {ticker}: "))
            if quantity <= 0:
                print("❌ Quantity must be greater than zero.\n")
                continue
        except ValueError:
            print("❌ Invalid input. Please enter a whole number for quantity.\n")
            continue

        # Add to portfolio (handles duplicate entries by adding to existing quantity)
        portfolio[ticker] = portfolio.get(ticker, 0) + quantity
        print(f"✅ Added {quantity} shares of {ticker}.\n")

    # 3. Calculate and display total investment value
    print("\n--- Portfolio Summary ---")
    if not portfolio:
        print("Your portfolio is empty.")
        return

    for ticker, qty in portfolio.items():
        price = stock_prices[ticker]
        value = price * qty
        total_investment += value
        print(f"{ticker}: {qty} shares @ ${price} = ${value:,}")

    print("-" * 25)
    print(f"Total Investment Value: ${total_investment:,}")

    # 4. Optionally save the result in a .csv file
    save_choice = input("\nWould you like to save this summary to a CSV file? (y/n): ").strip().lower()
    if save_choice == 'y':
        filename = "portfolio_summary.csv"
        with open(filename, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Stock Ticker", "Quantity", "Price per Share ($)", "Total Value ($)"])
            
            for ticker, qty in portfolio.items():
                price = stock_prices[ticker]
                writer.writerow([ticker, qty, price, price * qty])
                
            writer.writerow([])
            writer.writerow(["TOTAL INVESTMENT", "", "", total_investment])
            
        print(f"💾 Portfolio successfully saved to '{filename}'!")

if __name__ == "__main__":
    stock_portfolio_tracker()