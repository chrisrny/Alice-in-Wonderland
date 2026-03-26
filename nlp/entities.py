import nltk
from nltk import ne_chunk, pos_tag_sents, word_tokenize
from nltk.tree import Tree
from collections import Counter

from utils.downloader import download_book


def compute_entities(book_id):
    text = download_book(book_id)
    sample = text[:40000]

    sentences = nltk.sent_tokenize(sample)
    tokenized = [word_tokenize(s) for s in sentences]
    tagged = pos_tag_sents(tokenized)

    characters = []
    locations = []

    for sent in tagged:
        tree = ne_chunk(sent)
        for subtree in tree:
            if not isinstance(subtree, Tree):
                continue
            name = " ".join(w for w, _ in subtree.leaves())
            if len(name) < 2:
                continue
            if subtree.label() == "PERSON":
                characters.append(name)
            elif subtree.label() in ("GPE", "GSP", "LOCATION", "FACILITY"):
                locations.append(name)

    return {
        "characters": [n for n, _ in Counter(characters).most_common()],
        "locations": [n for n, _ in Counter(locations).most_common()]
    }
