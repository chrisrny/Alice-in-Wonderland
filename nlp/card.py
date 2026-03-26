from nlp.lexdiv import compute_lexical_diversity
from nlp.topics import compute_topics
from nlp.entities import compute_entities
from nlp.summarize import compute_summary
from nlp.similar import compute_similar


def compute_card(book_id, info):
    return {
        "info": info,
        "lexdiv": compute_lexical_diversity(book_id),
        "topics": compute_topics(book_id),
        "entities": compute_entities(book_id),
        "summary": compute_summary(book_id),
        "similar": compute_similar(book_id),
    }
