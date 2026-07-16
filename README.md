# Book Price Web Scraper

## Project Overview

This project is a simple Python web scraper that extracts book information from the **Books to Scrape** website. It sends an HTTP request to the webpage, parses the HTML using BeautifulSoup, extracts the book title, currency, and price, and stores the collected data in a JSON file.

The scraper automatically follows all available pages using pagination until no additional pages are found.

---

## Features

- Scrapes all books from the website
- Extracts book title
- Extracts currency symbol
- Extracts book price
- Saves the data as a JSON file
- Uses pagination to scrape multiple pages automatically

---

## Technologies Used

- Python
- Requests
- BeautifulSoup4
- JSON

---

## Project Structure

```text
Book-Price-Web-Scraper/

├── books.json
├── scraper.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## How It Works

1. Sends an HTTP GET request to the website.
2. Downloads the HTML page.
3. Parses the HTML using BeautifulSoup.
4. Extracts the title, currency, and price of each book.
5. Moves to the next page automatically using pagination.
6. Repeats until no more pages are available.
7. Saves the collected data into `books.json`.

---

## Sample Output

```json
[
    {
        "title": "A Light in the Attic",
        "currency": "£",
        "price": 51.77
    },
    {
        "title": "Tipping the Velvet",
        "currency": "£",
        "price": 53.74
    }
]
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/RonashSharma/book-price-web-scraper.git
```

Move into the project directory:

```bash
cd book-price-web-scraper
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the scraper:

```bash
python scraper.py
```

---

## Learning Outcomes

Through this project, I learned:

- Sending HTTP requests using the Requests library
- Parsing HTML documents with BeautifulSoup
- Extracting structured information from web pages
- Working with pagination in web scraping
- Exporting scraped data to JSON format
- Managing a Python project using Git and GitHub

---

## Author

**Ronash Sharma**

Bachelor of Science in Computer Science and Information Technology (B.Sc. CSIT)

GitHub: https://github.com/RonashSharma

LinkedIn: https://www.linkedin.com/in/ronash-sharma-5349913a1