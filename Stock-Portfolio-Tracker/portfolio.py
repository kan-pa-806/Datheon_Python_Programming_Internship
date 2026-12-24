
import csv

DATA_FILE = "constituents.txt"
PRICE_FILE = "stock_prices.csv"
OUTPUT_FILE = "portfolio_summary.csv"


def load_stocks():
    stocks = {}

    with open(DATA_FILE, "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            symbol = row["Symbol"].strip().upper()
            stocks[symbol] = row["Security"]

    return stocks


def load_prices():
    prices = {}

    with open(PRICE_FILE, "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            symbol = row["Symbol"].strip().upper()
            prices[symbol] = float(row["Current Price"])

    return prices


def main():
    stocks = load_stocks()
    prices = load_prices()
    portfolio = {}

    print("\n===== STOCK PORTFOLIO TRACKER =====")
    print("Available stocks:", len(stocks))

    while True:
        symbol = input("\nEnter stock symbol (DONE to finish): ").strip().upper()

        if symbol == "DONE":
            break

        if symbol not in stocks:
            print("Invalid stock symbol!")
            continue

        if symbol not in prices:
            print("Current price not available in CSV!")
            continue

        try:
            buy_price = float(input("Enter buy price: "))
            quantity = int(input("Enter quantity: "))
            current_price = prices[symbol]

            if buy_price <= 0 or quantity <= 0:
                print("Enter values greater than zero!")
                continue

            portfolio[symbol] = {
                "symbol": symbol,
                "company": stocks[symbol],
                "buy_price": buy_price,
                "quantity": quantity,
                "current_price": current_price
            }

            print("Current Price:", current_price)
            print("Stock added successfully!")

        except ValueError:
            print("Please enter valid numbers!")

    total_invested = 0
    total_value = 0

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Symbol", "Company", "Buy Price", "Quantity",
            "Current Price", "Invested Amount",
            "Current Value", "Gain/Loss %"
        ])

        for stock in portfolio.values():
            invested = stock["buy_price"] * stock["quantity"]
            value = stock["current_price"] * stock["quantity"]
            percentage = ((value - invested) / invested) * 100

            total_invested += invested
            total_value += value

            print(f"\n{stock['symbol']} - {stock['company']}")
            print(f"Invested Amount: {invested:.2f}")
            print(f"Current Value: {value:.2f}")
            print(f"Gain/Loss: {percentage:.2f}%")

            writer.writerow([
                stock["symbol"],
                stock["company"],
                stock["buy_price"],
                stock["quantity"],
                stock["current_price"],
                invested,
                value,
                round(percentage, 2)
            ])

    print("\n===== TOTAL SUMMARY =====")
    print("Total Invested:", round(total_invested, 2))
    print("Total Value:", round(total_value, 2))
    print("Total Gain/Loss:", round(total_value - total_invested, 2))
    print("\nReport saved successfully!")


if __name__ == "__main__":
    main()
