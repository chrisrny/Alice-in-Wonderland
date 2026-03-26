import nltk
import numpy as np
from collections import Counter
from utils.downloader import download_book

nltk.download("punkt_tab", quiet=True)

BOOKS = {
    11: "Alice's Adventures in Wonderland",
    12: "Through the Looking-Glass",
    16: "Peter Pan",
    55: "The Wonderful Wizard of Oz",
    113: "The Secret Garden",
    120: "Treasure Island",
    236: "The Jungle Book",
    108: "The Return of Sherlock Holmes",
    834: "The Memoirs of Sherlock Holmes",
    863: "The Mysterious Affair at Styles",
    1661: "The Adventures of Sherlock Holmes",
    61262: "Poirot Investigates",
    69087: "The Murder of Roger Ackroyd",
    70114: "The Big Four",
    35: "The Time Machine",
    36: "The War of the Worlds",
    84: "Frankenstein",
    159: "The Island of Doctor Moreau",
    164: "Twenty Thousand Leagues under the Sea",
    345: "Dracula",
    68283: "The Call of Cthulhu",
}


def compute_similar(book_id):
    texts = {}
    for bid in BOOKS:
        try:
            texts[bid] = [w.lower() for w in nltk.word_tokenize(download_book(bid)[:30000]) if w.isalpha()]
        except:
            continue

    vocab = list({w for tokens in texts.values() for w in tokens})
    idx = {w: i for i, w in enumerate(vocab)}

    def to_vec(tokens):
        vec = np.zeros(len(vocab), dtype=np.float32)
        for w, c in Counter(tokens).items():
            if w in idx:
                vec[idx[w]] = c / len(tokens)
        return vec

    vectors = {bid: to_vec(tokens) for bid, tokens in texts.items()}
    target = vectors[book_id]

    scores = {
        bid: np.dot(target, vec) / (np.linalg.norm(target) * np.linalg.norm(vec))
        for bid, vec in vectors.items()
        if bid != book_id and np.linalg.norm(vec) > 0
    }

    return [BOOKS[bid] for bid in sorted(scores, key=scores.get, reverse=True)[:5]]
