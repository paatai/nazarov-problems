Curated by Paata Ivanisvili

# N106, second independent reading (reader B): the symmetric Mahler conjecture

**FIRST VERSION, 21 December 2026, 22:55 PT. Verdict for the inequality: VALID, no gap. The reading of the equality cases, of the cited theorems and of the reception is in progress.** The first report (`deep_check_N106_A.md`), the sweep files and `targets/` have not been opened.

## 1. Source

*The symmetric Mahler conjecture and its equality cases*, manuscript without named human authors, dated 22 September 2026, public since 6 October 2026, 26 pages, DOI 10.83295/35f2-3xu3 (version 1). TeX and PDF were taken from the public repository linked in the DOI record; files only in `/tmp/n106b`.

- PDF: md5 `3c90158ddc070a787ad1219f3c007bd4`.
- TeX: `main.tex` `952afe9d19f9af8ededcf0a7b4d2f28b`; `introduction.tex` `88e0c123919ece6deeea7e721ae3ff3c`; `convex-preliminaries.tex` `e091f0163baab82ee3ca9d10d60f073b`; `lens.tex` `a30d023b766073540ee4605391536c86`; `holomorphic-mass.tex` `b9ceecb96ea6a0f59cc59558761cfc2e`; `feasibility.tex` `1c6cdb2b1cce3b58f6330ea2aee26358`; `simplex.tex` `25a8ce1cbeaa927d6175b633da5d37df`; `zero-deficit.tex` `fb2685a5bcce426d159d0e43296b6cae`; `median.tex` `dcf6b5cdb2a280b8c4a6fc4c1b107136`.
- The current head of the repository (20 December 2026) has byte-identical files: no later version, no erratum.

## 2. Match

Question of the sheet (Nazarov, Petrov, Ryabogin, Zvavitch 2010, p. 1): "Let K ⊂ R^n, n ≥ 2, be a convex origin-symmetric body ... Is it true that we always have P(K) ≥ P(B^n_∞)". Theorem 1.1 of the source: "For every integer n ≥ 1 and every origin-symmetric convex body K ⊂ R^n, |K||K°| ≥ 4^n/n!. Equality holds if and only if K is a linear Hanner body." Since P(B^n_∞) = 2^n · 2^n/n! = 4^n/n!, the class, the dimension and the constant are the same. The first sentence answers the question completely.

## 3. Verdict so far

| Statement | Verdict |
|---|---|
| Lemma 2.1, 2.2 (sums, Hanner polytopes) | VALID |
| Lemma 3.1 (lens), Lemma 3.2 (endpoint scaling) | VALID |
| Lemma 4.1 (holomorphic mass) | VALID |
| Lemma 5.1 (S ≥ 1), Lemma 5.2 (no ties) | VALID |
| Proposition 6.1 (simplex identity), Corollary 6.2 (all bodies) | VALID |
| Section 7, Section 8 (equality cases) | in progress |

The details follow in the next version of this file.
