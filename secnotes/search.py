from .bm25 import BM25
from .loader import Chunk, load_notes


class NotesIndex:
    def __init__(self, folder: str = "notes") -> None:
        self.chunks: list[Chunk] = load_notes(folder)
        self.ranker = BM25([c.index_text for c in self.chunks])

    def search(self, query: str, k: int = 3) -> list[tuple[float, Chunk]]:
        scored = zip(self.ranker.scores(query), self.chunks)
        ranked = sorted(scored, key=lambda x: x[0], reverse=True)
        return [(s, c) for s, c in ranked[:k] if s > 0]
