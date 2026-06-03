# target_files/word_frequency.py
from collections import Counter
import re


def get_top_words(text: str, top_n: int = 5) -> list[tuple[str, int]]:
    """
    Complexity: O(n), where n — symbols in a text.
    Space Complexity: O(k), where k — unique words.
    """
    if not text:
        return []

    words = re.findall(r'\b\w+\b', text.lower())

    word_counts = Counter(words)

    return word_counts.most_common(top_n)