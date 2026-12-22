Curated by Paata Ivanisvili

# Status — paper/cantor-sums

**Status: DRAFT 1, waits for two paper audits.** (05:46 PT, Tuesday 22 December 2026)

- Title: *Sums and convolutions of two central Cantor sets*. 15 pages.
- Problems: N189 and N190 (F. Nazarov, Y. Peres, P. Shmerkin, arXiv:0905.3850, Sections 4 and 5; Y. Peres, P. Shmerkin). Both stay partial.
- `main.tex` md5 c015bbebf2055ccc022d49762b960eaf (696 lines), `main.pdf` md5 8f78323500303b1b0e6be4c9e0a75033.
- Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory. No errors, no warnings, no undefined references, no over- or underfull boxes. Only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Results and where they come from

| In the paper | Source | Checks before the paper |
|---|---|---|
| Theorem 1, Corollaries 2, 3 (zero–one law; stable intersection) | `targets/cantor-sums-pisot-2`; sheet N190, Proposition D | audit and blind reconstruction: VALID |
| Theorem 4, Corollary 5, Remarks 3.4, 3.6 (Pisot pairs) | `targets/cantor-sums-pisot`; sheet N190, Theorem B | both VALID |
| Theorem 6, Proposition 4.2 for Q_0 (the pair 0.2826, 0.3755) | `targets/cantor-sums-2` (first proof: `targets/cantor-sums-measure`); sheet N190, Theorem A | both VALID |
| Theorem 7 (computable ratio outside E) | `targets/cantor-convolution-explicit-pair`; sheet N189, Theorem A | both VALID |
| Theorem 8, Proposition 7.1 (computable scaling; condition at λ = 1) | `targets/cantor-convolution-integers`; sheet N189, Theorem B and part C | both VALID |

There is no folder `targets/cantor-sums`; the first work on N190 is in `targets/cantor-sums-measure`. The companion paper `paper/packing-cantor-sums` (N191) is about d_a+d_b ≤ 1 and is cited as [Iv]; no result is repeated.

## Items that only one reader had checked: PLEASE CHECK LINE BY LINE

1. **Remark 4.3 and Proposition 4.2 for Q_1** (pairs of Pisot numbers below the thickness line, no null scaling). Source: Theorem C (ii), (iii) of `targets/cantor-sums-2/audit_hostile_A.md`, Section 6; not on the sheet. I checked the proof line by line and verified property (P) for the whole rectangle with a program of my own (`code/return_set.py`, two different tests); the auditor's two programs are different ones. The introduction mentions the result, with a reference to the remark.
2. **Remark 2.5**, second part: if there is no null scaling, then |C_a+λC_b| ≥ c·min(1,|λ|) for all λ. Source: Theorem 1* of `targets/cantor-sums-pisot-2/audit_hostile_A.md`. Its first part, the criterion with arbitrarily small measures, is on the sheet.
3. **Remark 5.2** (a* can be chosen transcendental). Source: Section 9 of `targets/cantor-convolution-explicit-pair/audit_hostile_A.md`, here with other constants.
4. **Remark 6.2** (λ* can be chosen transcendental). On the sheet N189; proof by the blind reconstruction, read by the recorder.

## Deviations from the reports

- Theorem 1 is proved with one-sided inclusions only (Proposition 2.2 and Lemma 2.3). This is the proof of Theorem 1* of the audit; the reports use invariance under a^{±1}, b^{±1}. Proposition 2.2 is stated for arbitrary compact sets in place of [1, 1/b]. The law of pure types is proved (Lemma 2.4), not only quoted.
- Theorem 4(i) is stated with Λ*, not with Λ (Remark (1) of the sheet), and it uses Theorem 1: one null scaling is constructed with nested intervals, and Baire's theorem is not needed at that place. Theorem 4(ii) is proved by the argument in Section 6.2 of the blind reconstruction of `cantor-sums-pisot-2`.
- In Theorem 6 the statement for all λ follows from Corollary 2, because the return set has interior points; so the range of μ need not cover a factor 1/b.
- Section 7.1: the argument that the method of Theorem 4(i) cannot give λ = 1 is Remark (4) in part B of the sheet N190.
- Not used: Branch's text was not opened again; it is quoted as on the sheet. Left out: numerical experiments for (1+√2, q) and for null scalings, the sufficient condition at λ = 1, the rectangles Q_1 and Q_3 of the audit of `cantor-sums-2`.

## Fixes demanded by the audits, all built in

- `cantor-sums-pisot-2` F1–F7: the novelty is stated as "combines two known arguments"; credits to Pourbarat (arXiv:1306.5880, 2411.14861), Peres–Schlag–Solomyak, Simon–Vágó; the criterion with small measures; pure type in (c); stable intersection in Corollary 3; restriction to sets with interior points; no number of its Section 5.1 is used.
- `cantor-sums-2` F1, F5: credits to Mendes–Oliveira 1994, Pourbarat 2015, 2018 and 2023 (Example 2); Theorem 6 is presented as an explicit example of a known phenomenon.
- `cantor-sums-pisot` F1–F4: credits to Salem, to the anonymous preprint, to Newhouse and Astels, Perron's criterion.
- `cantor-convolution-explicit-pair`: "computable", not "explicit"; credits to Schnorr, Lerma, Turing, Becher–Figueira; range 3 ≤ M ≤ 722.
- `cantor-convolution-integers`: exactly three pairs; Shmerkin–Solomyak, Theorem D; the web article; p ≥ 3 in Proposition 7.1; the corrected wording of the digit condition.

## Programs (`code/`)

- `return_set.py` finds and checks the sets of Proposition 4.2 in exact integer arithmetic (about 1 minute for Q_0, 2 to 3 minutes for Q_1); output in `return_set_output.txt`. For Q_0 it reproduces the numbers of the blind reconstruction of `cantor-sums-2`.
- `check_constants.py` checks all numerical inequalities of the text with rational enclosures; output in `check_constants_output.txt`.

## What a referee should check first

1. Lemma 2.3 (semicontinuity and scaling of the three functions) and Proposition 2.2.
2. The statement (P) in Proposition 4.2, and that it makes 𝓡 a return set with interior points for every (a,b) in Q.
3. Section 5.3: the count (5.3), and that U_{k,N} is computable.
4. Remark 4.3.
5. The credits in Section 1.3. I opened, on 22 December 2026: Nazarov–Peres–Shmerkin, Shmerkin 2014, Shmerkin–Solomyak, Simon–Vágó, Pourbarat (arXiv:1306.5879, 1306.5880v12, 2411.14861v4), Eroğlu (arXiv version), Nguyen, the anonymous preprint and the web article. Quoted from the project's reports without opening them again: Moreira–Yoccoz, Newhouse, Astels, Mendes–Oliveira, Pourbarat 2018 and 2023, Salem, Schnorr, Rute, Lerma, Becher–Figueira(–Picchi), Peres–Schlag–Solomyak, Senge–Straus, Stewart, Tsoukalas et al., Takahashi, Gorodetski–Luna–Wood, Branch. Quoted from memory: Cassels, Chapter VIII (theorem of Pisot; not used in a proof). Bibliographic data were checked with Crossref or arXiv, except Cassels, Branch, Lerma, the anonymous preprint and the web article.

## Source files (md5)

| File | md5 |
|---|---|
| `targets/cantor-sums-pisot-2/constructor_A.md` (with errata) | 0494099d981b4212db385cbcba90f511 |
| `targets/cantor-sums-pisot-2/audit_hostile_A.md` | fdefc6ed4f146823502f202b563e5816 |
| `targets/cantor-sums-pisot-2/blind_reconstruction_A.md` | 629b19ac026c473e4b1f8437b01b24df |
| `targets/cantor-sums-2/constructor_A.md` | 7fe4bf875e5467dde921286837b5380b |
| `targets/cantor-sums-2/audit_hostile_A.md` | 4af69dab3463731c204d9215dfb79f19 |
| `targets/cantor-sums-2/blind_reconstruction_A.md` | 89c57137029a715cffcff8cf499358c9 |
| `targets/cantor-sums-pisot/constructor_A.md` | 88f95288014825bf50e4115a508610f6 |
| `targets/cantor-sums-pisot/audit_hostile_A.md` | 13a3bc67dc65f16e4f63b6bada662c7f |
| `targets/cantor-sums-pisot/blind_reconstruction_A.md` | a6aa68777693df2de64bc4f5c737611f |
| `targets/cantor-convolution-explicit-pair/constructor_A.md` | bd6c732b4700af81c6cc425bcab4ccd3 |
| `targets/cantor-convolution-explicit-pair/audit_hostile_A.md` | 57f4ff34b736b22dfb0201994368fa57 |
| `targets/cantor-convolution-explicit-pair/blind_reconstruction_A.md` | 8d4c45b0e5dacfbac54bccb262b605ab |
| `targets/cantor-convolution-integers/constructor_A.md` | 63e1ef05530ffdfec68c262737a222b5 |
| `targets/cantor-convolution-integers/audit_hostile_A.md` | bcab50f5e97d4a5b378a335d995334dd |
| `targets/cantor-convolution-integers/blind_reconstruction_A.md` | ebf83f25ec92d60a48c7a61b210cb359 |
| sheet N189, `problem.tex` | bcd5c72403df2f4b52ca1385d7f197f8 |
| sheet N190, `problem.tex` | 8ab4b2e12f96a7592fea139811e12a8f |
