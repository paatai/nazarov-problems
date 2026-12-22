Curated by Paata Ivanisvili

# Deep check A (first independent check): N203, sample complexity of worst-case trace reconstruction

FIRST VERSION (Dec 21, 2026, evening, Pacific time; will be updated). Sources and scripts only in `/tmp`; no git write.

## 1. Verdict (provisional)

- **N203: PARTIALLY SOLVED**, whatever the outcome of the checks. The question asks for the number of traces ("how many samples are needed"); the sheet restates this as "determine the growth of T(n)" and singles out "is T(n) bounded by a polynomial?". The claimed theorems answer the second question (no) but leave a gap in the first one: n^{c log log n} ≤ T(n) ≤ exp((log n)^{O(1)}).
- **Superpolynomial lower bound** T(n) ≥ n^{c log(q³ log n)} (c < 1/(4 log 2)): read completely once, line by line; no gap found so far. Second pass and numerical tests in progress.
- **Quasipolynomial upper bound** (Burudgunte–Valiant–Wang): not yet read.

## 2. First-pass table for the lower bound (details to be added)

| Item of the manuscript | First-pass verdict |
| --- | --- |
| Reduction q → δ = min(q,1/2), Hellinger facts | VALID |
| Lemma 2.1 (scales), Definition 2.2 (invariant) | VALID |
| Lemma 3.1 (multilinear moments) | VALID |
| Lemma 3.2 (overlap of consecutive powers) | VALID |
| Paired hiding | VALID |
| Lemma 3.3 (clipping) | VALID |
| Section 4: seed with exponent 2.20 (Lemmas 4.2–4.4, Proposition 4.1) | VALID |
| Section 5: nested words, Lemmas 5.2, 5.3 | VALID |
| Section 6: random windows, Lemma 6.1 | VALID |
| Section 7: Lemma 7.1, forced binary subtree, closure | VALID |
| Section 8: transfer, two-point test, every success probability s > 0 | VALID |
