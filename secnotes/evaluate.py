"""Measure retrieval quality on a small labelled question set (hit@1 and hit@3)."""
import json
from pathlib import Path

from .search import NotesIndex


def evaluate(questions_path: str = "eval/questions.json", notes: str = "notes") -> dict:
    index = NotesIndex(notes)
    cases = json.loads(Path(questions_path).read_text(encoding="utf-8"))
    hit1 = hit3 = 0
    misses = []
    for case in cases:
        sources = [c.source for _, c in index.search(case["q"], 3)]
        hit1 += bool(sources) and sources[0] == case["expect"]
        ok3 = case["expect"] in sources
        hit3 += ok3
        if not ok3:
            misses.append((case["q"], case["expect"], sources))
    n = len(cases)
    return {"questions": n, "hit@1": hit1 / n, "hit@3": hit3 / n, "misses": misses}


if __name__ == "__main__":
    r = evaluate()
    print(f"Questions: {r['questions']}  hit@1: {r['hit@1']:.0%}  hit@3: {r['hit@3']:.0%}")
    for q, expect, got in r["misses"]:
        print(f"MISS: {q!r} expected {expect}, got {got}")
