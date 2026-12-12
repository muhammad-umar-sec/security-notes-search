"""A small BM25 ranker. Standard library only, so the project runs anywhere."""
import math
import re
from collections import Counter

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "can", "do", "does", "for", "from", "how", "in", "is",
    "it", "of", "on", "or", "so", "that", "the", "to", "what", "when", "which", "why", "with", "i", "my",
}


def stem(word: str) -> str:
    """Very light suffix stripping so 'queries' matches 'query' and 'hashes' matches 'hash'."""
    if len(word) > 4 and word.endswith("ies"):
        return word[:-3] + "y"
    if len(word) > 4 and word.endswith(("sses", "shes", "ches", "xes", "zes")):
        return word[:-2]
    if len(word) > 3 and word.endswith("s") and not word.endswith("ss"):
        return word[:-1]
    return word


def tokenize(text: str) -> list[str]:
    return [stem(w) for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOPWORDS]


class BM25:
    def __init__(self, documents: list[str], k1: float = 1.5, b: float = 0.75) -> None:
        self.k1, self.b = k1, b
        self.tokens = [tokenize(d) for d in documents]
        self.lengths = [len(t) for t in self.tokens]
        self.avg_len = sum(self.lengths) / max(len(self.lengths), 1)
        self.freqs = [Counter(t) for t in self.tokens]
        df: Counter[str] = Counter()
        for f in self.freqs:
            df.update(f.keys())
        n = len(documents)
        self.idf = {w: math.log(1 + (n - c + 0.5) / (c + 0.5)) for w, c in df.items()}

    def scores(self, query: str) -> list[float]:
        q = tokenize(query)
        out = []
        for freq, length in zip(self.freqs, self.lengths):
            s = 0.0
            for w in q:
                if w in freq:
                    f = freq[w]
                    denom = f + self.k1 * (1 - self.b + self.b * length / self.avg_len)
                    s += self.idf[w] * f * (self.k1 + 1) / denom
            out.append(s)
        return out
