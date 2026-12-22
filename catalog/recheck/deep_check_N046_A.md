Curated by Paata Ivanisvili

# N046, first independent check (A) of the claimed solution

FIRST VERSION, saved 21 December 2026, 22:35 PT. The first complete reading is finished; a second, slower pass over every
statement, the comparison with the cited sources and the attack section are still in progress. The verdict below is preliminary.

**Preliminary verdict: SOLVED (unrefereed preprint).** The manuscript contains a complete human-readable proof (47 pages of proof,
independent of the formalization). In the first complete reading every lemma was re-derived and no gap was found. The only
non-elementary external inputs are the existence of dyadic cells (David, Christ) and the David-Semmes theorem
"bilateral weak geometric lemma implies uniform rectifiability".

## Citation

*Riesz transforms and uniform rectifiability in higher codimension*, manuscript without named human authors, unrefereed preprint
dated 24 September 2026, released 6 October 2026, DOI 10.83295/x64v-efgw, 56 pages (version 1; the PDF checked here has
md5 d6fffee5ff44cb0c936f7315c11e479a). Read from the TeX source and the PDF.

## Match

Theorem 1.3, verbatim: "Let d >= 4 and 2 <= n <= d-2 be integers. Let mu be an n-Ahlfors-David regular Radon measure on R^d satisfying
(1.2). Then mu is uniformly n-rectifiable in the sense of Definition 1.2. Its constants theta and M can be chosen in terms of
d, n, C_AD and C_R alone." (1.2) is the uniform L^2(mu) bound for all hard truncations. This is the question of the sheet, with the same
definitions, for the full range of (d,n).

## Statements (first pass; details in the final version)

| Statement | Verdict (first pass) |
|---|---|
| Lemma 1.4 growth | VALID |
| Lemma 1.5 mean-zero pairings | VALID (localization independence also checked numerically) |
| Lemma 1.6 weak limits | VALID |
| Prop. 1.8 dyadic cells | VALID (classical) |
| Lemma 2.1 Bessel | VALID |
| Prop. 2.2 oscillation packing | VALID |
| Lemma 2.4 flat ball or large annulus | VALID |
| Lemma 2.5 annuli and averages | VALID |
| Prop. 2.3 flat seeds | VALID |
| Lemma 3.1, 3.2 planes | VALID |
| Lemma 3.3 planar rigidity | VALID |
| Prop. 3.4 flat limit | VALID |
| Lemma 4.1 energy | VALID (identity also checked numerically) |
| Lemma 4.2 compactness | VALID |
| Prop. 5.1 limit equation | VALID |
| Lemma 5.2 affine rigidity | VALID |
| Lemma 6.1, 6.2, Prop. 6.3, Thm 6.4 | VALID |
| Lemma 7.1 counting | VALID (random test as well) |
| Prop. 7.2 packing | VALID |
| Thm 7.3 (David-Semmes) | cited; hypotheses match |
| Theorem 1.3 | VALID (first pass) |
