from stock_fetcher import fetch_stock_data
from risk_analysis import categorize_risk
from recommendation import recommend_stocks

stock_symbols = ["AAPL", "MSFT", "GOOGL", "TSLA", "AMZN"]

budget = float(input("Enter your investment budget: "))
risk = input("Enter preferred risk level (Low / Medium / High): ").capitalize()

all_stock_data = []

for symbol in stock_symbols:
    data = fetch_stock_data(symbol)
    if data and "c" in data and data["c"] != 0:
        change = ((data['c'] - data['pc']) / data['pc']) * 100
        all_stock_data.append({
            "symbol": symbol,
            "current_price": data['c'],
            "change_percent": change,
            "risk": categorize_risk(change)
        })

recommendations = recommend_stocks(all_stock_data, budget, risk)

print("\nTop Recommendations:")
for stock in recommendations:
    print(f"{stock['symbol']} | Price: ${stock['current_price']} | Risk: {stock['risk']} | Change: {stock['change_percent']:.2f}%")
