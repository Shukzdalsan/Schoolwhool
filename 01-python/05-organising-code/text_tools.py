"""Clean and count the words in product reviews."""


def tokenise(review: str) -> list[str]:
    """Return the words of a review, lowercased, without . , ! or ?"""
    text = review.strip().lower()
    for mark in ".,!?":
        text = text.replace(mark, "")
    return text.split()


def count_words(tokens: list[str], stop_words: frozenset[str] = frozenset()) -> dict[str, int]:
    """Return how many times each token appears, leaving out the stop words."""
    counts: dict[str, int] = {}
    for token in tokens:
        if token not in stop_words:
            counts[token] = counts.get(token, 0) + 1
    return counts


def top_words(counts: dict[str, int], n: int = 5) -> list[tuple[str, int]]:
    """Return the n most common words as (word, count) pairs, most common first."""
    return sorted(counts.items(), key=lambda pair: pair[1], reverse=True)[:n]


def shout(text):
    return text.upper()
