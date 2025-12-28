import requests
from bs4 import BeautifulSoup
import csv

URL = "https://quotes.toscrape.com/"

def scrape_quotes():
    response = requests.get(URL)
    soup = BeautifulSoup(response.text, "html.parser")

    quotes = []

    for quote in soup.find_all("div", class_="quote"):
        text = quote.find("span", class_="text").get_text()
        author = quote.find("small", class_="author").get_text()
        quotes.append([text, author])

    return quotes


def save_to_csv(data):
    with open("quotes.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Quote", "Author"])
        writer.writerows(data)


if name == "__main__":
    quotes = scrape_quotes()
    save_to_csv(quotes)
    print(f"Saved {len(quotes)} quotes to quotes.csv")
