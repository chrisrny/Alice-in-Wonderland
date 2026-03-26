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

def get_tokens(book_id):
    try:
        text = download_book(book_id)[:30000]
        return [w.lower() for w in nltk.word_tokenize(text) if w.isalpha()]
    except Exception:
        return []

def compute_similar(book_id):
    target_tokens = get_tokens(book_id)
    if not target_tokens:
        return []
    target_counts = Counter(target_tokens)
    target_norm = np.linalg.norm(list(target_counts.values()))

    scores = {}
    
    for bid in BOOKS:
        if bid == book_id:
            continue
            
        ref_tokens = get_tokens(bid)
        if not ref_tokens:
            continue
            
        ref_counts = Counter(ref_tokens)
        ref_norm = np.linalg.norm(list(ref_counts.values()))
        
        if ref_norm > 0:
            dot_product = sum(target_counts[w] * ref_counts[w] for w in target_counts.keys() & ref_counts.keys())
            scores[bid] = dot_product / (target_norm * ref_norm)

    return [BOOKS[bid] for bid in sorted(scores, key=scores.get, reverse=True)[:5]]