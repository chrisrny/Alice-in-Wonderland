import re
import nltk
from collections import Counter
from utils.downloader import download_book

nltk.download("punkt_tab", quiet=True)


def compute_topics(book_id):
    text = download_book(book_id)

    sections = re.split(r"(?:^|\n)(?:CHAPTER|Chapter)\s+(?:[IVXLCDM]+|\d+)", text, flags=re.MULTILINE)
    sections = [s.strip() for s in sections if len(s.strip()) > 200]

    if not sections:
        return {}

    result = {}
    for i, section in enumerate(sections):
        words = [w.lower() for w in nltk.word_tokenize(section) if w.isalpha() and len(w) >= 3]
        freq = Counter(words)
        result[i + 1] = [w for w, _ in freq.most_common(10)]

    return result
