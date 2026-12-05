# Paired workshop evaluation

From the source root run `python3 lab/evaluate.py` and `python3 -m unittest discover -s lab -v`. Expect HOLD with five baseline families passing and nine candidate families passing. The lab uses a locked synthetic registry, two precomputed response CSVs, and no network. The SHA-256 in registry.sha256 identifies the fixture as reviewed; it is not a signature. No live evaluation or deployment is made.

Start with [evaluate.py](evaluate.py), [registry.json](registry.json) and [test_evaluate.py](test_evaluate.py). Compare [baseline replies](baseline.csv) with [candidate replies](candidate.csv).
