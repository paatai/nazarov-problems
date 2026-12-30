Curated by Paata Ivanisvili

# STATUS: paper/bilipschitz-factorization-perturbative

Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied).

Version 1.1, 29 December 2026, 22:57 PT. "A C¹ version of the factorization of Nazarov, Polterovich and Sodin". 23 pages, 18 references, `amsart`. Problem N082. Targets `targets/bilipschitz-factorization-literal` (Theorem 1.1) and `targets/bilipschitz-factorization-3` (Sections 4–8, second approach).

| File | md5 |
|---|---|
| `main.tex` | `f5969a1dcc38f2db6b40f7eb7f9f7745` |
| `main.pdf` | contains a time stamp, changes with every build |
| `AUDIT_paper_1.md` | `bd41bf3d578f3b766fd78f12c6c9dfe5` |
| `AUDIT_paper_2.md` | `9ebf30a9fceb3681984588bf8366cd1b` |
| `code/check_identities.py` | unchanged; symbolic check of (2.2), (2.9), (7.2) and of the Beltrami equation in 2.6; no proof depends on it |
| `code_audit1/` | small programs of audit 1 and the replacements of the merge (`merged_fixes.py`, `merged_fixes.diff`) |

Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no undefined references, no overfull boxes. All numbers of theorems, lemmas, equations and references are those of version 1.0.

## The two paper audits (29 December 2026)
Both auditors read version 1.0 (`main.tex` md5 `692be9ccacfb47deea024ff8b0448ee1`, 22 pages) completely and independently, 21:26–21:50 PT and 21:26–22:19 PT. Both verdicts: ACCEPT WITH FIXES, 0 fatal, 0 major. Both derived every proof again by hand, read Sections 2 and 5–8 twice, and call every theorem and lemma valid. No theorem, proof or constant was changed; the fixes concern sentences about the results, about the literature, and notation.

| Fix | Source | Place in version 1.1 |
|---|---|---|
| Abstract: φ given before F must not be constant in the half disc | A1-1a | abstract |
| Abstract: the constant c of Theorem 4.2 depends on q₀ (q = λq₀); the statement on the conformally invariant norm is for φ bounded from above and below | A2-3, A1-1b | abstract |
| Section 1.4: K fixed, h from 𝔻 onto 𝔻 with h(0) = 0, F depends on K and L | A2-2, A1-2a | Section 1.4 |
| Section 1.4: potentials q = λq₀, c = c(q₀) | A2-3 | Section 1.4 |
| Section 1.4: two-sided bounds for φ in the statement on the invariant norm | A1-2b | Section 1.4 |
| Section 1.5: A symmetric in [CZZ25]; the loss is in the estimates of [LMNN25]; [Iv0] treats constant q | A2-5, A1-7, A2-4 = A1-4a | Section 1.5 |
| Proof of Proposition 2.5: another letter for the conformal map | A2-6 | Section 2.4 |
| Remark 2.9: the construction agrees with that of [NPS] only up to second order | A2-1 = A1-5 | Remark 2.9 |
| Heading sentence of Section 4.2 and text after Theorem 4.2: which solutions φ are excluded by which theorem | A1-3, A1-3b | Section 4.2 |
| Text after Theorem 4.4: "K-qc with K = C²" instead of "C²-qc"; reference to Remark 6.1, where the proof is only indicated | A2-8, A2-7 = A1-8 | Section 4.2; label in Section 6.1 |
| Text after Theorem 4.6: two-sided bounds; what [Iv0] excludes; Theorem 4.1 contains it for all smooth q ≢ 0 in ½𝔻 | A2-4, A1-4b | Section 4.2 |
| (5.2): the middle term is compared on the circle only; the outer bound holds in the closed disc | A1-6 | after Lemma 5.3 |
| "K-qc with K = C²" | A2-8 | Section 8.2, twice |

Two texts for one place: for Remark 2.9 (first part), Section 1.4 (first fix), Remark 6.1 and [Iv0] the text of audit 2 was taken, in the first two with an addition from audit 1. Audit 1 wrote "small constant potentials" for [Iv0]; "small" was dropped, because Theorems A and H of [Iv0] hold for every constant q ≠ 0.

**Optional points that were applied** (short, checked in both readings or directly in the source): the reason for the exchange of z and z′ in the proof of Lemma 2.7 (A2, a); |μ| ≤ κ in ℂ in the proof of Lemma 2.8 (A1, 2); "in which no areas are transported by a map h" for [Iv1] (A2, d).

**Optional points that were not applied:**
1. A2 (b): Section 3 refers to the file `constructor_C.md` of this repository. A reader of the PDF alone cannot open it. A public address is needed, or the sentence should be deleted; this is a decision of the coordinator. Nothing in the paper depends on it.
2. A2 (c): numbers that show how small λ has to be before Theorem 4.2 gains over the trivial estimate. They come from a numerical experiment that only one auditor made.
3. A1 (1): an additional reference (arXiv:2407.21145, Section 6.2) for bi-Lipschitz maps in neighbouring cases. It is not needed, and it would change the numbers of the references.

**Not checked by either auditor:** the pages of the books [Ahl], [LV], [GT] and of the paper [CL] (theorem numbers from memory, or through papers that quote them), and the journal version of [NPS]. The novelty searches are not exhaustive.

## Contents
- Theorem 1.1: the printed question of N082, answer yes: h ∈ C^{1,1/8} up to the circle, ‖Dh−I‖, ‖φ−1‖ ≤ C‖q‖ in C^{1/8}(closed disc), φ = 1 on the nodal set and on the circle. Corollary 1.2: the area bound named in the source.
- Section 3: idea of the two older proofs (constructor C, constructor A). No proof is given there and nothing depends on it.
- Sections 4–8: φ a positive *solution*. Theorem 4.1 (φ before F, each one-sided bound; contains (A1) of the sheet; Corollary 5.8 contains (A2)), Theorem 4.2 (constants ≥ 1+c‖q‖log(1/‖q‖) for q = λq₀), Theorem 4.3 (scale-invariant smallness), Theorem 4.4 (category), Theorem 4.5 (large potentials), Theorem 4.6 (the map of the source). The remark at the end of Section 7 contains (A4). (A3) is contained in Theorem 4.2 up to the domain of F.
- Open: one F against all positive solutions φ, for small max|q| and an arbitrary constant.

## Sources of the proofs, and who has read what
R_C, R_B = blind readers (level 1, own proofs); H_B, H_C = hostile auditors of constructors B and C; W = writer of the paper (the same reader as H_B). P1, P2 = the two paper auditors; they read everything below, independently of each other and of W.

| Statement | Source of the proof in the paper | Read before the paper audits by |
|---|---|---|
| Theorem 1.1 (Section 2) | blind_reconstruction_C.md, merged with W's own write-up | R_C (author), W |
| Corollary 1.2 | source and constructor C | W, H_C (similar remark) |
| Theorems 4.1, 5.1 | structures and flux: constructor B; angle lemma, limit on one disc, solutions by a fixed point: R_B | W; the parts of B also by H_B |
| Theorem 4.2 | constructor B with repair F2 | H_B, W; R_B has an own proof |
| Theorem 4.3 | energy lemma: constructor B; coordinate log(1/z): R_B | H_B, W; R_B has an own proof |
| Theorem 4.4 | constructor B and R_B | H_B, W |
| Theorem 4.5 (K-quasiconformal h) | audit_hostile_B.md, R1 | W only |
| Theorem 4.6 | R_B, Section 8 | R_B (author), W; constructor B has another proof (H_B) |

Audit 2 also computed the construction of Section 2 numerically for 16 examples with up to 68 nodal domains (AUDIT_paper_2.md, Section 6): the quotient sup|Dh−I|/‖q‖ stayed below 0.3 in all of them. This is evidence only.

Source files (md5): `constructor_C.md` 05614838e77654568dbcdf8fa2b387fe, `audit_hostile_C.md` 6d1e2eaade752605499e8a2efd4709fd, `blind_reconstruction_C.md` 014c8a1084a23d0cc2b2c680c48dd62a, `constructor_A.md` c640e3510b34bd661dafa307a6670bd7, `audit_hostile_A.md` 53784141b08ebf461e7f0867f4ceef3f, `constructor_B.md` f74e9f42703eea57b74aa80660562a7d, `audit_hostile_B.md` 5455a258fd8cbbdbd785638c82b5d135, `blind_reconstruction_B.md` fb11720ad9e388cf9ffcf954e33ebbe2.

## Versions
- 1.0, 29 December 2026, 21:02 PT: draft, 22 pages, `main.tex` md5 692be9ccacfb47deea024ff8b0448ee1.
- 1.1, 29 December 2026, 22:57 PT: this version, after the two paper audits. FINAL.

All audits were made by automated readers, not by human referees.
