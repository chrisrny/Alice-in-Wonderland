import sys
import requests

URL = "https://www.gutenberg.org/cache/epub/{id}/pg{id}.txt"


def download_book(book_id):
    try:
        res = requests.get(URL.format(id=book_id), timeout=30)
        res.raise_for_status()
        return res.text
    except requests.RequestException:
        print(f"Error: could not download book {book_id}", file=sys.stderr)
        sys.exit(1)
