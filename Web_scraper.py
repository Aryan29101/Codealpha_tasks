import requests
from bs4 import BeautifulSoup
import csv

BASE_URL = "http://quotes.toscrape.com/page/{}/"


def scrape_quotes():
    all_quotes = []
    page = 1

    while True:
        url = BASE_URL.format(page)
        response = requests.get(url)

        # Stop when we reach a page that doesn't exist (site returns 404)
        if response.status_code != 200:
            break

        soup = BeautifulSoup(response.text, "html.parser")
        quote_blocks = soup.find_all("div", class_="quote")

        # Stop if no more quotes are found on the page
        if not quote_blocks:
            break

        for block in quote_blocks:
            text = block.find("span", class_="text").get_text(strip=True)
            author = block.find("small", class_="author").get_text(strip=True)
            tags = [tag.get_text(strip=True) for tag in block.find_all("a", class_="tag")]

            all_quotes.append({
                "quote": text,
                "author": author,
                "tags": ", ".join(tags)
            })

        print(f"Scraped page {page} — {len(quote_blocks)} quotes found")
        page += 1

    return all_quotes


def save_to_csv(data, filename="quotes.csv"):
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["quote", "author", "tags"])
        writer.writeheader()
        writer.writerows(data)
    print(f"\nSaved {len(data)} quotes to {filename}")


if _name_ == "_main_":
    quotes = scrape_quotes()
    save_to_csv(quotes)
