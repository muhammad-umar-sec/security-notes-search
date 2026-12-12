import unittest

from secnotes.bm25 import stem, tokenize
from secnotes.evaluate import evaluate
from secnotes.llm import build_prompt, ask_llm
from secnotes.loader import load_notes
from secnotes.search import NotesIndex


class TestTokenising(unittest.TestCase):
    def test_stemming_matches_plurals(self):
        self.assertEqual(stem("queries"), "query")
        self.assertEqual(stem("hashes"), "hash")
        self.assertEqual(stem("attacks"), "attack")
        self.assertEqual(stem("class"), "class")

    def test_stopwords_removed(self):
        self.assertNotIn("the", tokenize("the dns beacon"))


class TestLoading(unittest.TestCase):
    def test_chunks_have_sources_and_headings(self):
        chunks = load_notes("notes")
        self.assertGreater(len(chunks), 20)
        self.assertTrue(all(c.source.endswith(".md") and c.heading and c.text for c in chunks))


class TestSearch(unittest.TestCase):
    def setUp(self):
        self.index = NotesIndex("notes")

    def test_top_result_is_relevant(self):
        hits = self.index.search("detect DNS beaconing regular intervals", 3)
        self.assertEqual(hits[0][1].source, "dns_beaconing.md")

    def test_nonsense_query_returns_nothing(self):
        self.assertEqual(self.index.search("xyzzy plugh", 3), [])

    def test_retrieval_quality_threshold(self):
        r = evaluate()
        self.assertGreaterEqual(r["hit@3"], 0.9, r["misses"])


class TestLlmStep(unittest.TestCase):
    def setUp(self):
        self.hits = NotesIndex("notes").search("what is salting", 2)

    def test_prompt_contains_numbered_sources(self):
        prompt = build_prompt("what is salting", self.hits)
        self.assertIn("[1]", prompt)
        self.assertIn("Question: what is salting", prompt)

    def test_fake_sender_is_parsed(self):
        sent = {}

        def fake(payload):
            sent.update(payload)
            return {"content": [{"type": "text", "text": "A salt is random data [1]."}]}

        self.assertEqual(ask_llm("what is salting", self.hits, sender=fake), "A salt is random data [1].")
        self.assertIn("ONLY", sent["system"])

    def test_no_hits_means_no_llm_call(self):
        def boom(_):
            raise AssertionError("LLM must not be called without evidence")

        self.assertIn("cannot answer", ask_llm("x", [], sender=boom))


if __name__ == "__main__":
    unittest.main()
