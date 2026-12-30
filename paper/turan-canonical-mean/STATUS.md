Curated by Paata Ivanisvili

# STATUS: paper/turan-canonical-mean (problem N129)

Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)

"The canonical mean and Turán's lemma for measurable sets". **Version 1.0**, 30 December 2026, 11:17 PT, 25 pages, amsart, 23 references. Problem N129; it stays PARTIAL (the paper says what is left, Theorem 1.4). Problem N125 (solved): Theorem 4.1 proves the stronger hypothesis (H) of that sheet. Targets: `targets/turan-constant-four-T`, `-Z`, `-C2` (second text C2b), `-C3`.

| file | md5 |
|---|---|
| main.tex | c840abd1cdae3d1729098ab78891b4c0 |
| main.pdf | 6605252300a9d4cee09936fbdb4b476c (contains a time stamp) |
| code/constant9.py, constant9_output.txt | 3a2b5b84451a0e445ba5fdf984cbaa83, ffdc0f9498695e8fea5879342c3124e2 |
| code/test_key_inequality.py (evidence only) | d0ca1b30d082c1e8b5a271c30a92adad |
| code/test_comparison.py (evidence only) | 7af8137b6f6f2a003d6072e29afc1583 |

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no undefined references, no overfull boxes.

## The two paper audits

`AUDIT_paper_1.md` (md5 b787291fb76ab171578ec2c58304b273, 10:06–10:54 PT) and `AUDIT_paper_2.md` (md5 fa3e6c0c547cc81c669cc97d49ff010d, 10:06–10:35 PT) read version 0.9 completely (md5 7d781e365fcb6867ed5373b868061aa6). Both: 0 fatal, 0 major, 5 minor issues; 2 and 3 cosmetic ones. **Both auditors derived every proof again, also all parts that had one reader before** (bold in the table below): Sections 5, 6 and 7 in the new arrangement, the numbers 0.11 and 9, Lemmas 4.2, 8.3 and 8.4, Theorems 1.3 and 1.4. Auditor 2 repeated the computation of Lemma 7.4 with his own program (same bound 2.18745); auditor 1 has another bound (2.17715). All changes: `REVISIONS.md`. Programs of auditor 1: `code_audit1/`.

## What the paper proves

**Theorem 1.1 (main theorem).** (a) A = 4 for all n and all real frequencies if |E| ≤ δ₀|I|. (b) A = 4 for all E if the spread is at most κ(n−1)/|I|, or if all gaps are at most 0.65/|I|. (c) A = 9 for all E and all frequencies, with the geometric mean over E. No other factors. Theorem 1.2: (a) and (b) for the canonical mean. Theorem 1.3: mixtures, constant 4 up to e^{o(n)}. Theorem 1.4: only sums with a spread between κm/|I| and Km/|I| are left for the question whether the constant tends to 4. The number 9 is what the proof gives; no work was done on smaller constants. A computer is used only for one elementary inequality in two real variables (Lemma 7.4, a few seconds).

## Who has read what

"Both checks" = hostile audit and blind reconstruction of the source text. "Printed proof" says how far the proof in the paper differs from the source. **Bold = one reader before the paper audits; both paper auditors have derived these parts.** The integrator read version 0.9 twice, line by line. This table is from version 0.9.

| printed statement | source | readers of the source | printed proof |
|---|---|---|---|
| Lemmas 2.1–2.3 (canonical measure, key inequality) | constructor Z, Lemmas 3, 4; constructor T, Lemma 4.1 | both checks (Z and T) | short version by the integrator; Lemma 2.3(b), (c) are new forms |
| Lemma 2.5 (maximizers have all zeros in A) | T, Lemma 3.6; C2b, Lemma C4 | both checks | the same |
| Lemma 3.2, (3.1)–(3.3) (factorization) | blind Z, 2.3 | integrator | standard |
| Lemma 3.3 (crude lower bound) | C2b, D0; blind Z, 3.4(i) | both checks | the same |
| Proposition 3.4 (S ≥ 3m, small sets) | Z, Proposition 5 | both checks | the same |
| Lemma 3.5 (reflected zeros, function F) | C3, Step 4 | hostile C3; blind C3 has its own version | the same |
| Proposition 3.6 (S ≥ Km, all sets) | C2b, Proposition B | both checks | combination of the constructor's and the blind proof; **the estimate log(2/δ) − B(δ) ≥ 0.11 by hand is new** |
| Theorem 4.1 (zeros in discs) | T, Theorem Q; blind T has another proof | both checks | constructor's proof; **the growth lemma (Lemma 4.2) is simplified** |
| Section 5 (small spread, small gaps, no loss) | Theorem S of T; blind C3, Section 2 | statement for small spread and base point 0: both checks | **one proof for both kinds of lists and all base points, by the integrator** |
| Section 6 (small sets, constant 4) | Theorem T | both checks (two complete proofs, both different from the printed one) | **new arrangement: Lemma 6.1 and the weight from blind Z, the functional W and Lemma 6.4 from T, Lemmas 6.5 and 6.6 new** |
| Remark 6.7 | Theorem Z with the gain 1/100 | both checks | consequence |
| Section 7 (constant 9) | C3, Theorem 5 | hostile C3: valid, line by line; blind C3 proves 20 | critical point from blind C3; **the treatment of v (fixed point at log 9) and Lemma 7.4 are new** |
| Lemma 8.1 (few different frequencies) | C2b, D1 | both checks | the same |
| Lemma 8.2 (clusters) | C2b, D2 | both checks | the same |
| **Lemma 8.3 (runs of a progression)** | **C3, Theorem 3** | **hostile C3 only** | **other proof with [L4, Prop. 8.2], by the integrator** |
| **Lemma 8.4 (a few changes of a list; Lemma 2 of C3)** | **C3, Lemma 2** | **hostile C3, integrator** | the same |
| **Theorem 1.3 (mixtures; Theorem 4 of C3 with correction F1)** | **C3, Theorem 4** | **hostile C3, integrator** | the same, with the canonical mean |
| **Theorem 1.4 (what is left)** | **consequence.md, Theorem R(ii)** | **integrator only** | the same |

Sources (md5): constructor_T.md c2bcf7696c804e48b136ef9eaa021cdb, audit_hostile_T.md 0fb503ef9ad86ecf46340aa402bbe245, blind_reconstruction_T.md 11ee80637657f49628db5e1e436256da, consequence.md 05c4358f4bfe5293260a6b0c9b2e87ab (all in `targets/turan-constant-four-T/`); constructor_Z.md 30e6d3efcf335073b3c813cda879630f, audit_hostile_Z.md ca879e5c227301b28ea57e0d7d7eb887, blind_reconstruction_Z.md 1e20e27763187f7df61d4b8dfc0ead0d (`-Z/`); constructor_C2b.md 190745438e52d6ad7b6adfbbe12f53a5, audit_hostile_C2b.md 7f944f13e5c6420db8959641445200b7, blind_reconstruction_C2b.md 1bdffe2301e8668743d4ce9ee1845070 (`-C2/`); constructor_C3.md 89993c4977e9698914aa4023a967def5, audit_hostile_C3.md aff17d0604f9a64253ae24cd523d605b, blind_reconstruction_C3.md 81e4096adde37125f12e018f9252f69c (`-C3/`).

## Results that are quoted without proof

| place | quoted | from |
|---|---|---|
| (1.1) with some absolute A | Nazarov, Theorem 1.5 | literature |
| Lemma 3.1; proof of 3.2; proof of 3.5(d) | Lemmas 3.1, 3.2, 2.1 | [L5] paper/turan-constant-four-sets (final 1.1, md5 2105cf42e89f69a49562bf99717fea38) |
| Lemma 3.5 | Cartwright class | Levin, Lecture 17 |
| Lemma 5.1 (small gaps) | Corollary 2.2(b) (Voorhoeve) | [L3] paper/turan-measurable-gaps (final 1.1, md5 f40a88bf20885836dae214f1cf9573ab) |
| Lemma 5.2 | area theorem | Goluzin's book |
| Lemma 8.1; 8.2; 8.3 | (4.2) and Proposition 3.2; Lemma 6.2; Lemma 8.1 and Proposition 8.2 | [L4] paper/turan-constant-four-lists (final 1.1, md5 a108fd3e781dadeb0cb946e9c8f4d438) |
| (9.1) | Corollary 1.2: the bound with B(x) → 0 for x → 0 | [S] paper/small-exceptional-sets (final 1, md5 e70763daad7cd56437f16b6c62642ae3) |
| Remark 9.2 (only a remark) | Theorem 11.1 | [L2] paper/turan-measurable-progressions (final 2) |

## Credits that matter

Theorem 4.1 answers the question that `paper/exponential-polynomial-zeros` (Section 4.1) and the sheet N125 called open. It is equivalent to the non-vanishing part of Theorem 1.2 in the preprint of J. Novak, arXiv:2203.10746, for the integral of Harish-Chandra, Itzykson and Zuber. There the necessary bounds are proved for the Taylor coefficients of order at most N (Theorem 4.9); for larger orders a mechanism is described, with details for the order N+1 without external fields (Section 4.7). We could not complete this step. The proof in the paper is independent. Smaller discs: Tijdeman 1971, Hayman 1973.

## Not in the paper

The case of large sets and a spread between κm and Km (open). Rates in Theorem 1.3. A smaller constant than 9.
