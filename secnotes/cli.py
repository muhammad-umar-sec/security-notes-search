import argparse
import os
import sys

from .llm import ask_llm
from .search import NotesIndex


def excerpt(text: str, limit: int = 380) -> str:
    return text if len(text) <= limit else text[:limit].rsplit(" ", 1)[0] + " ..."


def answer(index: NotesIndex, question: str, k: int, use_llm: bool) -> str:
    hits = index.search(question, k)
    if not hits:
        return "No relevant passages found in the notes."
    lines = []
    if use_llm:
        if os.environ.get("ANTHROPIC_API_KEY"):
            lines += [ask_llm(question, hits), ""]
        else:
            lines += ["(LLM mode skipped: set ANTHROPIC_API_KEY to enable it. Showing retrieved passages.)", ""]
    lines.append("Sources:")
    for i, (score, chunk) in enumerate(hits, 1):
        lines.append(f"[{i}] {chunk.label}  (score {score:.2f})")
        lines.append(f"    {excerpt(chunk.text)}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Search a small set of security notes.")
    p.add_argument("question", nargs="*", help="your question (omit for interactive mode)")
    p.add_argument("--notes", default="notes", help="folder of markdown notes")
    p.add_argument("--top", type=int, default=3, help="number of passages to retrieve")
    p.add_argument("--llm", action="store_true", help="also ask an LLM to write a cited answer")
    a = p.parse_args(argv)
    index = NotesIndex(a.notes)
    if a.question:
        print(answer(index, " ".join(a.question), a.top, a.llm))
        return 0
    print("Ask a security question (blank line to quit).")
    while True:
        try:
            q = input("> ").strip()
        except EOFError:
            break
        if not q:
            break
        print(answer(index, q, a.top, a.llm), "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
