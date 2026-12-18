# Searchify | Query spelling correction

[View notebook](searchify.ipynb) · [Open in Colab](https://colab.research.google.com/github/matteocasella98/searchify-query-correction/blob/main/searchify.ipynb)

Suggest corrections for misspelled Italian business queries using a small dictionary and a Levenshtein distance implementation written in Python. No external packages or trained model are required.

| Input | Suggested query |
| --- | --- |
| `faturato del trimedtre` | `fatturato del trimestre` |
| `strateggia di marketing` | `strategia di marketing` |
| `vendite al dettaglio 2025` | `vendite al dettaglio 2025` |

## How suggestions are ranked

The algorithm lowercases and splits the query on whitespace. It skips numbers, words of up to three characters and exact matches. For each remaining token, dynamic programming counts the insertions, deletions and substitutions needed to reach each dictionary entry.

The closest candidate wins if its distance is at most three by default. Ties go to the first match in dictionary order. Try lowering the threshold in a new notebook cell after running the examples.

```python
suggest_correction("faturato del trimedtre", searchify_dictionary, max_distance=1)
```

Each comparison takes O(m × n) time and space for strings of length m and n. Scanning every entry works for this small vocabulary. The algorithm ignores context and can change valid words missing from the dictionary.

## Run locally

From the repository directory, use Python 3 in a fresh virtual environment.

```bash
python searchify.py
```

In Colab, run the cells in order. The original comments and examples are in Italian. The standalone script runs the same code as the notebook.

Matteo Casella · ProfessionAI coursework · AI Engineering track
