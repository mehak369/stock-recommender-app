import requests
from config import API_KEY, BASE_URL

def fetch_stock_data(symbol):
    url = f"{BASE_URL}/quote?symbol={symbol}&token={API_KEY}"
    response = requests.get(url)
    return response.json()
