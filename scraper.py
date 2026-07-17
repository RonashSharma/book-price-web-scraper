import json
import requests
from bs4 import BeautifulSoup

URL = "https://books.toscrape.com/catalogue/page-1.html"


def scrape_books(url):
    all_books = []

    while url:

        response = requests.get(url)

        if response.status_code != 200:
            print("Failed to retrieve the specified webpage.")
            break

        response.encoding = response.apparent_encoding

        soup = BeautifulSoup(response.text, "html.parser")

        books = soup.find_all("article", class_="product_pod")

        for book in books:

            title = book.h3.a["title"]

            price_text = book.find("p", class_="price_color").text

            currency = price_text[0]

            price = float(price_text[1:])

            all_books.append({
                "title": title,
                "currency": currency,
                "price": price
            })

        next_button = soup.find("li", class_="next")

        if next_button:

            next_page = next_button.a["href"]

            url = "https://books.toscrape.com/catalogue/" + next_page

        else:

            url = None

    return all_books


def save_to_json(data):
    with open("books.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


def main():
    books = scrape_books(URL)

    if books:
        save_to_json(books)
        print(f"{len(books)} books saved successfully.")
    else:
        print("No data found.")


if __name__ == "__main__":
    main()