import unittest
from pathlib import Path

from member3.rule_baseline import RuleBasedNormalizer


LEXICON = Path(__file__).resolve().parents[2] / "dataset" / "data" / "v4" / "lexicon_trainsafe.tsv"


class RuleBaselineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.normalizer = RuleBasedNormalizer(LEXICON)

    def test_lexicon_variants(self):
        examples = [("bhot", "bohat"), ("bahoot", "bohat"), ("khubsorat", "khoobsurat"),
                    ("apki", "aapki"), ("hamen", "hamein"), ("yah", "yeh"),
                    ("shauhar", "shohar"), ("masroofe", "masroof"),
                    ("mubtalaa", "mubtala"), ("bht", "bohat")]
        for source, expected in examples:
            with self.subTest(source=source):
                self.assertEqual(self.normalizer.normalize(source), expected)

    def test_canonical_english_unknown_and_punctuation(self):
        self.assertEqual(self.normalizer.normalize("bohat"), "bohat")
        self.assertEqual(self.normalizer.normalize("hello"), "hello")
        self.assertEqual(self.normalizer.normalize("xyzzy"), "xyzzy")
        self.assertEqual(self.normalizer.normalize("bhot!!!"), "bohat!!!")
        self.assertEqual(self.normalizer.normalize("bhot, apki."), "bohat, aapki.")

    def test_annotations_protect_english_names_and_ambiguity(self):
        self.assertEqual(self.normalizer.normalize("bhot", [{"lang": "EN"}]), "bhot")
        self.assertEqual(self.normalizer.normalize("bhot", [{"lang": "NE"}]), "bhot")
        self.assertEqual(self.normalizer.normalize("bhot", [{"ambiguous": True}]), "bhot")
        self.assertEqual(self.normalizer.normalize("bhot", {"bhot": {"lang": "NE"}}), "bhot")

    def test_mixed_text_and_spacing(self):
        self.assertEqual(self.normalizer.normalize("bhot good movie"), "bohat good movie")
        self.assertEqual(self.normalizer.normalize("bhot   apki"), "bohat   aapki")
        self.assertEqual(self.normalizer.normalize(""), "")
        self.assertEqual(self.normalizer.normalize(None), "")

    def test_capitalization(self):
        self.assertEqual(self.normalizer.normalize("BHOT"), "BOHAT")
        self.assertEqual(self.normalizer.normalize("bHot"), "bohat")
        self.assertEqual(self.normalizer.normalize("Bhot"), "Bhot")
        self.assertEqual(self.normalizer.normalize("hello Bhot"), "hello Bhot")

    def test_token_api(self):
        self.assertEqual(self.normalizer.normalize_tokens(["bhot", "hello", "!"]), ["bohat", "hello", "!"])
        self.assertEqual(self.normalizer.normalize_tokens(["bhot"], [{"ambiguous": True}]), ["bhot"])


if __name__ == "__main__":
    unittest.main()
