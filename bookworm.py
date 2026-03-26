import argparse
import json
import sys
import pandas as pd

from nlp.lexdiv import compute_lexical_diversity
from nlp.topics import compute_topics
from nlp.entities import compute_entities
from nlp.summarize import compute_summary
from nlp.similar import compute_similar
from nlp.card import compute_card


def get_book_info(book_id):
    df = pd.read_csv("Gutenberg.csv").fillna("")
    book = df[df["Text#"] == book_id]

    if book.empty:
        print(f"Book {book_id} not found", file=sys.stderr)
        sys.exit(1)

    return {
        "id": str(book["Text#"].values[0]),
        "authors": str(book["Authors"].values[0]),
        "bookshelves": str(book["Bookshelves"].values[0])
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(prog="bookworm.py")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--info",      type=int, metavar="ID")
    group.add_argument("--lexdiv",    type=int, metavar="ID")
    group.add_argument("--topics",    type=int, metavar="ID")
    group.add_argument("--entities",  type=int, metavar="ID")
    group.add_argument("--summarize", type=int, metavar="ID")
    group.add_argument("--similar",   type=int, metavar="ID")
    group.add_argument("--card",      type=int, metavar="ID")
    args = parser.parse_args()

    if args.info:
        print(json.dumps(get_book_info(args.info), indent=2))
    elif args.lexdiv:
        print(json.dumps(compute_lexical_diversity(args.lexdiv), indent=2))
    elif args.topics:
        result = compute_topics(args.topics)
        print(json.dumps({str(k): v for k, v in result.items()}, indent=2))
    elif args.entities:
        print(json.dumps(compute_entities(args.entities), indent=2))
    elif args.summarize:
        print(json.dumps(compute_summary(args.summarize), indent=2))
    elif args.similar:
        print(json.dumps(compute_similar(args.similar), indent=2))
    elif args.card:
        info = get_book_info(args.card)
        result = compute_card(args.card, info)
        result["topics"] = {str(k): v for k, v in result["topics"].items()}
        print(json.dumps(result, indent=2))
