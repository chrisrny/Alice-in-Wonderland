import nltk
from collections import Counter
from utils.downloader import download_book

nltk.download("punkt_tab", quiet=True)


def compute_summary(book_id):
    text = download_book(book_id)[:50000].replace("\r\n", "\n").replace("\r", "\n")
    sentences = nltk.sent_tokenize(text)
    words = [w.lower() for w in nltk.word_tokenize(text) if w.isalpha()]
    freq = Counter(words)

    scores = {sent: sum(freq[w.lower()] for w in nltk.word_tokenize(sent) if w.isalpha()) for sent in sentences}

    top = set(sorted(scores, key=scores.get, reverse=True)[:3])
    return " ".join(s[:200] for s in sentences if s in top)
