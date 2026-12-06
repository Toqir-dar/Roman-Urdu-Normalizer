# Member 3: Rule-Based Roman Urdu Normalizer

This module provides a conservative reusable baseline driven by the v4 training-safe lexicon. It replaces only unambiguous exact spelling variants. Canonical words, unknown words, punctuation, and whitespace stay intact. Annotation metadata can protect English (`lang: EN`), named entities (`lang: NE`), and uncertain tokens (`ambiguous: true`). Without annotations, English and unknown words are naturally retained because they have no lexicon mapping; visibly capitalized words are treated as possible names.

## Lexicon

The default project lexicon is `dataset/data/v4/lexicon_trainsafe.tsv`. It is a tab-separated file with `canonical`, `urdu`, `type`, `variant`, and train/evaluation metadata columns. The module reads `canonical` and `variant`, ignores evaluation-only rows, and declines conflicting variant mappings. Pass a path explicitly; no drive-specific path is used.

## Install and use

Python 3.9+ is sufficient; there are no third-party dependencies.

```python
from pathlib import Path
from member3.rule_baseline import RuleBasedNormalizer

normalizer = RuleBasedNormalizer(
    Path("dataset/data/v4/lexicon_trainsafe.tsv")
)
print(normalizer.normalize("bhot apki movie!"))
# bohat aapki movie!

annotations = [{"lang": "UR"}, {"lang": "EN"}, {"lang": "NE"}]
print(normalizer.normalize("bhot movie Ali", annotations))
# bohat movie Ali
```

`normalize_tokens` accepts a token sequence and returns a normalized list. Annotations can be aligned dictionaries (for example `[{"lang": "UR"}, ...]`) or indexed/token-keyed mappings. Annotation fields follow v4 names: `lang` and `ambiguous`.

## Tests

From the repository root, run:

```bash
python -m unittest member3.tests.test_rule_baseline
```
