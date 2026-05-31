import requests
from bs4 import BeautifulSoup
import pickle

def scrape_page(page_url):
    response = requests.get(page_url)
    soup = BeautifulSoup(response.text, 'html.parser')
    return soup

def extract_books_data(soup):
    books_data = {}
    articles = soup.find_all('article', class_='product_pod')
    for article in articles:
        title = article.h3.a['title']
        price = article.find('p', class_='price_color').text
        books_data[title] = price
    return books_data

base_url = "https://books.toscrape.com/catalogue/page-{}.html"
books_info = {}

for page in range(1, 51):  # Zakładamy, że jest 50 stron
    page_url = base_url.format(page)
    soup = scrape_page(page_url)
    books_data = extract_books_data(soup)
    books_info.update(books_data)

with open('books.pickle', 'wb') as f:
    pickle.dump(books_info, f)

print("Scraping zakończony i dane zapisane do books.pickle")