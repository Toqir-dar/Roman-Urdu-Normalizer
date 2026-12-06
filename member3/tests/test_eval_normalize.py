import unittest

from member3.eval_normalize import cer_counts, levenshtein, rate, wer_counts


class MetricTests(unittest.TestCase):
    def test_levenshtein_manual_cases(self):
        self.assertEqual(levenshtein("kitten", "sitting"), 3)
        self.assertEqual(levenshtein("", "abc"), 3)
        self.assertEqual(levenshtein("same", "same"), 0)
        self.assertEqual(levenshtein(["a", "b"], ["a", "c"]), 1)

    def test_cer(self):
        self.assertEqual(cer_counts("cat", "cut"), (1, 3))
        self.assertEqual(cer_counts("ab", "abc"), (1, 3))
        self.assertEqual(cer_counts("a  b", "a b"), (0, 3))
        self.assertEqual(cer_counts("café", "cafe\u0301"), (0, 4))

    def test_wer(self):
        self.assertEqual(wer_counts("a cat sat", "the cat sat"), (1, 3))
        self.assertEqual(wer_counts("a cat", "a big cat"), (1, 3))
        self.assertEqual(wer_counts("a big cat", "a cat"), (1, 2))
        self.assertEqual(wer_counts("A  CAT", "a cat"), (0, 2))

    def test_empty_reference_policy(self):
        self.assertEqual(cer_counts("", ""), (0, 0))
        self.assertEqual(wer_counts("word", ""), (1, 0))
        self.assertEqual(rate(0, 0), 0.0)
        self.assertEqual(rate(2, 0), 2.0)


if __name__ == "__main__":
    unittest.main()
