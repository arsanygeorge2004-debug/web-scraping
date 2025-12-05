import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://www.bbc.com/news/technology"
response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

articles = soup.find_all("a", class_="gs-c-promo-heading")

data = []

for article in articles:
    title = article.get_text(strip=True)
    link = "https://www.bbc.com" + article.get("href")

    data.append({
        "Title": title,
        "Link": link
    })

df = pd.DataFrame(data)
df.to_csv("bbc_technology_news.csv", index=False)

print(f"Scraping completed! {len(data)} news headlines saved.")
