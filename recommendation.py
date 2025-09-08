def recommend_stocks(stock_data, budget, risk_level):
    filtered = [s for s in stock_data if s["risk"] == risk_level and s["current_price"] <= budget]
    sorted_stocks = sorted(filtered, key=lambda x: x["change_percent"], reverse=True)
    return sorted_stocks[:5]
