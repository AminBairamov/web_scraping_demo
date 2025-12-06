import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://books.toscrape.com/"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

titles = []
prices = []

for book in soup.select(".product_pod"):
    title = book.h3.a["title"]
    price = book.select_one(".price_color").get_text()

    titles.append(title)
    prices.append(price)

df = pd.DataFrame({
    "title": titles,
    "price": prices
})

df.to_csv("books.csv", index=False)

print("Scraping completed. Saved to books.csv")
