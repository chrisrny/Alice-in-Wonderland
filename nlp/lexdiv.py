import collections
import nltk

from utils.downloader import download_book


def compute_lexical_diversity(book_id):
    text = download_book(book_id)
    tokens = [t.lower() for t in nltk.word_tokenize(text) if t.isalpha()]

    tok = len(tokens)
    typ = len(set(tokens))
    hap = sum(1 for c in collections.Counter(tokens).values() if c == 1)

    return {
        "tok": tok,
        "typ": typ,
        "hap": hap,
        "ttr": round(typ / tok, 4) if tok > 0 else 0,
        "mwl": round(sum(len(t) for t in tokens) / tok, 4) if tok > 0 else 0,
        "mwf": round(tok / typ, 4) if typ > 0 else 0
    }
