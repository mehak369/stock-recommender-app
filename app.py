from flask import Flask, render_template, request
from stock_fetcher import fetch_stock_data
from risk_analysis import categorize_risk
from recommendation import recommend_stocks

app = Flask(__name__)

# Homepage
@app.route("/")
def home():
    return render_template("index.html")

# Recommendation endpoint
@app.route("/recommend", methods=["POST"])
def recommend():
    budget = float(request.form["budget"])
    risk = request.form["risk"].capitalize()

    stock_symbols = ["AAPL", "MSFT", "GOOGL", "TSLA", "AMZN"]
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

    return render_template("index.html", recommendations=recommendations)

if __name__ == "__main__":
    app.run(debug=True)
