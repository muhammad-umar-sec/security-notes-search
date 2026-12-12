# Security Notes Search

A small **retrieval system** for security notes, written in Python with no third-party packages.
Ask a question in plain English and it returns the most relevant passages with their sources.
Optionally, an LLM can turn those passages into a short answer that cites them.

It is built around the idea that an answer is only as trustworthy as the evidence behind it, so
every result shows exactly which note and section it came from.

## How it works

```
question  ->  tokenise + light stemming  ->  BM25 ranking over note sections  ->  top passages
                                                                                      |
                                              optional: LLM answers using ONLY these passages
```

1. **Chunking.** Each note is split into sections (one per `##` heading). The note title and heading
   are indexed with the text, so they help retrieval.
2. **Ranking.** BM25, implemented from scratch in `secnotes/bm25.py`. Stopwords are removed and a light
   stemmer makes `queries` match `query` and `hashes` match `hash`.
3. **Optional LLM answer.** With `--llm` and an `ANTHROPIC_API_KEY`, the top passages are sent to the model
   with instructions to answer only from them, cite them as `[1]`, `[2]`, and say so when the notes do not
   contain the answer. If nothing relevant is retrieved, the model is never called.

## Run it

Requires Python 3.10 or newer. Nothing to install.

```bash
python -m secnotes "How do I detect DNS beaconing?"
python -m secnotes "why is ECB mode insecure" --top 2
python -m secnotes            # interactive mode
```

Optional LLM answers:

```bash
export ANTHROPIC_API_KEY=your-key-here      # Windows PowerShell: $env:ANTHROPIC_API_KEY="your-key-here"
python -m secnotes "What does verifying a digital signature prove?" --llm
```

Never commit your key. Without a key, `--llm` prints a notice and shows the retrieved passages instead.
The model name can be changed with the `ANTHROPIC_MODEL` environment variable.

## Tests and evaluation

```bash
python -m unittest -v          # unit tests, including the prompt builder with a fake LLM
python -m secnotes.evaluate    # hit@1 and hit@3 on a labelled question set
```

`eval/questions.json` holds 17 questions, each with the note that should be retrieved. On the current notes
the correct note is the top result for 94% of questions and in the top three for 100%.
This is a small set that I wrote myself, so it checks for regressions rather than proving general quality.

## The notes

`notes/` contains 14 short notes I wrote in my own words from what I learned in my cybersecurity degree:
SSH brute force, encoded PowerShell, DNS beaconing, Run-key persistence, masquerading, hashing and salting,
symmetric and asymmetric encryption, digital signatures, Diffie-Hellman, block cipher modes,
false-positive tuning, incident response phases, evidence handling and a log sources cheat sheet.
Add your own `.md` files with `#` and `##` headings and they are picked up automatically.

## Limitations and next steps

- BM25 matches words, not meaning. A question that shares no words with a note will miss it. Embeddings would
  help with synonyms, at the cost of an extra dependency and a model.
- The stemmer is deliberately simple and English only.
- The notes are short summaries, not authoritative references. Check the official documentation for decisions
  that matter.
- Next steps: an embedding-based retriever compared against BM25 on the same evaluation set, and a small web front end.

## Author

Muhammad Umar. B.Sc. Cyber Security, Curtin University Dubai.
