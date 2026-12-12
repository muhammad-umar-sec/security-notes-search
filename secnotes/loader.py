"""Load markdown notes and split them into searchable chunks (one per '## ' section)."""
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Chunk:
    source: str   # file name, e.g. dns_beaconing.md
    title: str    # the '# ' title of the note
    heading: str  # the '## ' section heading
    text: str     # section body

    @property
    def label(self) -> str:
        return f"{self.source} > {self.heading}"

    @property
    def index_text(self) -> str:
        # The note title and heading are indexed too, so they help retrieval.
        return f"{self.title} {self.heading} {self.text}"


def load_notes(folder: str | Path) -> list[Chunk]:
    chunks: list[Chunk] = []
    for path in sorted(Path(folder).glob("*.md")):
        title, heading, body = path.stem.replace("_", " "), "Overview", []

        def flush() -> None:
            text = " ".join(body).strip()
            if text:
                chunks.append(Chunk(path.name, title, heading, text))

        for line in path.read_text(encoding="utf-8").splitlines():
            if line.startswith("# "):
                title = line[2:].strip()
            elif line.startswith("## "):
                flush()
                heading, body = line[3:].strip(), []
            elif line.strip():
                body.append(line.strip())
        flush()
    return chunks
