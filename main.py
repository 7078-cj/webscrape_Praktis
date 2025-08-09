import requests
from bs4 import BeautifulSoup
import csv

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'
}
url = "https://finance.yahoo.com/quote/%5EIXIC/"

response = requests.get(url, headers=headers)

if response.status_code == 200:
    soup = BeautifulSoup(response.content, 'html.parser')
    
    price = soup.find('span', {'data-testid': 'qsp-price'}).text
    change = soup.find('span', {'data-testid': 'qsp-price-change'}).text
    open_price  = soup.find('fin-streamer', {'data-field': 'regularMarketOpen'}).text
    previous_close = soup.find('fin-streamer', {'data-field': 'regularMarketPreviousClose'}).text
    
    if price and change and open and previous_close:
        print(f" Price: {price}")
        print(f" Change: {change}")
        print(f" Open: {open_price}")
        print(f" Previous Close: {previous_close}")
        
        data_csv = [
            [
                ['Price', price],
                ['Change', change],
                ['Open', open_price],
                ['Previous Close', previous_close]
            ]
        ]
        
        with open('data.csv', 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerows(data_csv)
        
    else:
        print("data not found.")
else:
    print(f"Error in scraping, status code: {response.status_code}")
    
