Curated by Paata Ivanisvili

# STATUS — paper/cauchy-pv-zero-density

**Status: draft 1, before the paper audits** (21 December 2026, PT).

- Title: "Positive measures in the plane with vanishing principal-value Cauchy transform". 17 pages, `amsart`.
- Target: `targets/cauchy-pv-zero-density` (problem N054, question recorded by Jaye and Nazarov, J. Anal. Math. 135 (2018), Section 1.2).
- Verification of the results: `targets/cauchy-pv-zero-density/AUDIT.md` (hostile audit A: VALID WITH FIXES; blind reconstruction A, level 1: C1–C6 VALID;
  coordinator's verdict of 14:42 PT: VERIFIED). The paper itself has not been audited yet.
- Files and md5 sums:

| File | md5 |
|---|---|
| `main.tex` (816 lines) | 3051fd27282b360789a4cde68758951c |
| `main.pdf` (17 pages) | 1d1891cd90df95476c91f3a020edbc11 |

- Compilation: `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no warnings, no undefined references, no overfull or underfull
  boxes. Auxiliary files removed.

## Decision needed: the blind report changed after the verdict

`blind_reconstruction_A.md` was edited at 14:56 PT, after the verdict (verdict version md5 107307c0c015efc8c5e070b59448898d, committed; current version md5
017526ac0b019b53d5f7bb5dfd7a7a56, not committed). Its Section 9, item 3 used to list the localized Radó problem as open. The new Section 9 claims, with
proofs, and marked there as not audited by anybody else:

- Theorem R: if f is continuous and ∂̄f = πν with a complex measure ν, then |ν|({f = 0}) = 0. This is statement (B) of Proposition 10.1 of the paper.
- Theorem A: Theorem 1 of the paper holds for all finite complex measures.
- Theorem B: Theorem 2 of the paper holds for complex measures with finite upper linear density |ν|-a.e.

The writer read these proofs line by line and found no gap. That is one reading, not a hostile audit and not a blind reconstruction, and the novelty of
Theorem R has not been searched. So the paper does **not** claim R, A or B. It also does not say that the complex case of Theorem 1 is open or unknown, although
the brief asked for this: Section 10.2 proves the equivalence of (A) and (B), says that (B) holds for positive measures, and ends with "We do not treat (B) for
general complex measures here." This sentence has to be revisited when the status of the new Section 9 is settled. If R and A are confirmed, then Theorem 1 can be
stated for complex measures, and the hypothesis on the phase in the last assertion of Theorem 4 is superfluous.

## Source versions

C = `constructor_A.md` (md5 32fdf1b942c64ac393d86deef7dde046); H = `audit_hostile_A.md` (md5 642deb08adfc64c5052d9ea81507506a; only its closing lines differ from
the version of the verdict); B = `blind_reconstruction_A.md`, verdict version (md5 107307c0…). From the current version of B only one step is used: the short Fubini
argument for the points of K in the proof of Proposition 10.1 (B, new Section 9.2).

## Map: statements of the paper → sources

| Paper | Source |
|---|---|
| Theorem 1 | C Theorem 1; B C1 |
| Theorem 2 | C Theorem 2; B C2 |
| Corollary 1.1 (a), (b) | C Corollary (a), (b); B Section 2, "Consequences" |
| Theorem 3 | C Theorem 2'; B C3 |
| text after Theorem 3 (equilibrium, S-property, length on [0,1]) | C, paragraph after Theorem 2'; H 2.5; B Section 7, "Around C3" |
| Theorem 4 and the example after it | C Corollary 2; B C4 |
| Theorem 5 | C Theorem 3; B C5 |
| text after Theorem 5 (credits) | C Section 8; H Section 5; B Section 7 |
| Section 1.4 (method, history, novelty) | H F1–F4 and Section 5; C Section 8 (heuristic: "Credit", last sentence); B Section 7 and 1.4 |
| Lemma 2.1, (2.6) | B (7); C (7.3) |
| Lemma 2.1, (2.7) | elementary; used only in Proposition 10.1 |
| Lemma 2.1, (2.8) | B 3.2, "Principal values" |
| Lemma 3.1 (entropy inequality) | B Lemma 1 (this proof); C Lemma 1 |
| Remark 3.2 (identity) | B, parenthesis after (1), and Section 9, item 4; C Claims A–C; H R2 |
| Corollary 3.3, (3.9) | C Lemma 1 |
| Corollary 3.3, (3.10) | H R3; C (3.3) |
| Lemma 4.1, (4.4), (4.5) | B Lemma 2 and 1.3 (α), (β) |
| Lemma 4.2 | B Lemma 2 (first part) and 1.3, "Upper bound" |
| Section 5 (proof of Theorem 1), Remark 5.1 | B 1.3; H F5 |
| Theorem A (Tolsa) | Tolsa, GAFA 2007, Theorem 1.1, read in the author's version; C Section 6; B Section 2; H 2.4 |
| Lemma 6.1 | C and B, proofs of Theorem 2 / C2 |
| Lemma 7.1 and the text after the proof of Theorem 3 | B Lemma 3, (8), (9) and the last parenthesis of Section 4 |
| Section 8 | B Section 5; C proof of Corollary 2 |
| Theorem B (De Giorgi) | Ambrosio–Fusco–Pallara, Theorem 3.59; B 3.2; C Section 6bis |
| Sections 9.1, 9.2, 9.3, 9.4 | B 3.1, 3.2, 3.3; C Section 6bis |
| Remark 9.1 (compact support is automatic) | H R1 |
| Remark 9.2 (support; more complex solutions) | C Section 6bis, "Support" and Remark (2) |
| Section 10.1: arcsine measure; area measure; liminf; quantitative form | B C6; H R4; B Section 9, item 2; H R3 |
| Proposition 10.1 and the text after it | B Section 9, items 1 and 3; H Section 5 (Král; Gardiner–Sjödin) |
| Section 10.3 | C Section 7, "Open", (b) |

## Deviations from the sources

1. Lemma 3.1 assumes W = a log|z| + b + o(1) at infinity and W harmonic outside a compact set (B: equality outside a disc). So it contains both B Lemma 1 and
   C Lemma 1. The proof integrates over the sublevel sets {W < T} instead of discs; the boundary term is (3.4).
2. Lemma 4.1 is stated for complex measures and also for δ = 0; both are needed in Proposition 10.1.
3. The localization in Theorem 1 is the gluing of B. The sweeping of C (Step 2), the transversality argument and the Poincaré–Hopf count of C are not used.
4. Theorem 5: the proofs are those of B (fixed ζ instead of normal families; principal values from means over discs; short energy proof of uniqueness). The
   description of the support is not part of the theorem; Remark 9.2 quotes it from Martínez-Finkelshtein–Rakhmanov, Lemma 5.5.
5. Theorem 5(d) keeps the verified hypothesis "compactly supported". Remark 9.1 shows that it is automatic, with more details than H R1.
6. Proposition 10.1: B only sketches the equivalence. The paper gives a complete proof. Added steps: zero linear density of |ν| when the Cauchy transform is
   continuous, from (2.7); absolute convergence; the values at the points of K, needed when K has positive area.
7. Remark 9.2: "Jordan domain with rectifiable boundary" instead of "any bounded domain with rectifiable boundary".
8. The complex case is not called open (see "Decision needed").
9. Not mentioned: numerics; Conjecture 5.13 of Martínez-Finkelshtein–Rakhmanov and the unrefereed 2026 preprint about it; the recent papers that H and B list as
   having no overlap.

## Points about the sources

- No mathematical error was found in C, H or the verdict version of B.
- Melnikov–Poltoratski–Volberg, Theorem 5.4: the arXiv version omits the hypothesis that the harmonic measure is absolutely continuous; the published version has it. The
  paper quotes the published version. C is correct here.
- C, B and the sheet do not say that the critical points in the Carleson–Jones–Wolff formula are counted with multiplicity; the paper does (1.3).

## Bibliography

All 29 entries are cited. Volume, year and pages were checked on 21 December 2026: Crossref for most entries; title pages of the open-access files for Tolsa–Verdera,
Jones–Poltoratski, Carleson and Alessandrini–Magnanini; Numdam for Hopf; arXiv for Cufí–Tolsa–Verdera. For Léger the last page number is taken from the bibliography
of Tolsa 2007.

- *Statements read in the source by the writer:* Tolsa 2007 (Theorem 1.1, Corollary 1.2), Tolsa–Verdera, Melnikov–Poltoratski–Volberg (published version),
  Jones–Poltoratski (introduction), Martínez-Finkelshtein–Rakhmanov (arXiv), Carleson p. 121, Alessandrini–Magnanini (introduction; display (1.6) is not legible in the
  text layer, so its form is taken from H), Ambrosio–Ponce–Rodiac Theorem 1.1, both papers of Rodiac (introductions), Cufí–Tolsa–Verdera, both papers of Jaye–Nazarov.
- *Theorem numbers confirmed through quotations by other authors:* Ambrosio–Fusco–Pallara, Theorems 2.83 and 3.59.
- *Not opened by the writer (no access or not needed); attributions as in H, B or in the papers that quote them:* Jones–Wolff ((0.1), Lemma 3.1), Wolff, Mattila (paper and
  book), Tolsa 2000, Léger, Volberg, Stahl, Gonchar–Rakhmanov, Bergkvist–Rullgård, Hopf, Radó, Král, Gardiner–Sjödin, Evans–Gariepy.

## What an auditor should check first

1. Lemma 3.1: Step 1 (signs, the limit κ → 0), Step 2 (connected complement, rotation number), and the boundary term (3.4) for the o(1) version.
2. Section 5: the constants a, M_0, M_1 do not depend on δ; the gluing; (5.3) against (5.4).
3. Lemma 4.1, in particular (4.2) and the case δ = 0.
4. Proposition 10.1 and Remark 9.1: here the written proofs go beyond the sources.
5. Section 9.1, Step 1 (the identity (9.4) at fixed ζ).
