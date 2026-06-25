import requests

base_url = "http://api.marketstack.com/v1/"
access_key = "1735818f42299f5ac18f5518d3139208"
def get_stock_data(symbol):
    url = f'{base_url}eod?access_key={access_key}&symbols={symbol}'
    response = requests.get(url)

    if response.status_code == 200:
        stock_data = response.json()
        print(stock_data)
    else:
        print(f'data fetching failed {response.status_code}')

stock_symbol = "GOOGL"       
get_stock_data(stock_symbol)

