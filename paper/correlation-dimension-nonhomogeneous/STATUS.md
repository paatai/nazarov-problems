Curated by Paata Ivanisvili

# STATUS — paper/correlation-dimension-nonhomogeneous

Status: draft 1, before the paper audits

- Title: "Non-homogeneous self-similar measures whose convolutions lose correlation dimension". 15 pages, `amsart`.
- Target: `targets/correlation-dimension-nonhomogeneous` (problem N188; question in Nazarov–Peres–Shmerkin, Israel J. Math. 187 (2012), Section 5). Target verdict: `AUDIT.md` there (md5 aea7c0435f4b01ac67bcd3f4ca624904), VERIFIED, 21 December 2026, 21:43 PT.
- Written 21 December 2026, 21:45–22:30 PT.

| File | md5 |
|---|---|
| `main.tex` (646 lines) | 6bf09482877ec74ffe7975f359030451 |
| `main.pdf` (15 pages) | 790f8a823c79c49fa9056301f101c894 |
| `code/constants.py` | e6e83dec49a517997446b104405f2412 |

- Compilation: `TZ=America/Los_Angeles nice -n 5 pdflatex -interaction=nonstopmode main.tex`, three runs; no errors, no warnings, no undefined references, no overfull or underfull boxes. Auxiliary files removed.
- `code/constants.py` (Python standard library, a few seconds): all decimal expansions in the text, by interval arithmetic with rational end points. The proofs that the identities fail do not use it.

## Source versions

C = `constructor_A.md` (md5 695db88dd32cd87719bf6c2f197005ba, the audited version; the present file, md5 8131cddb14bcc04c4f295339b03c2dd8, differs only by the errata at the end); C2 = `constructor_A2.md` (md5 e39334126e63009335d01bc98ab52085); H = `audit_hostile_A.md` (md5 8198ae4e923b88cb39a6c89e42bd564f); B = `blind_reconstruction_A.md` (md5 a5a376da2a2c85cd13464f5c879de1f2).

## Map: statements of the paper, sources, number of checks

"Twice" means: hostile audit and blind reconstruction. **"One check before the paper audits"** means: hostile audit only (or, where stated, the auditor's own addition).

| Paper | Source | Checks |
|---|---|---|
| Theorem 1 (a), (b) | C Theorem 1; B Lemma 2, Sections 2–3 | twice |
| Theorem 1 (c) | C Theorem 2; B Section 4 | twice |
| Theorem 2 (a) | C Proposition 3″; B Extra 1 | twice |
| Theorem 2 (b)(i) | C Theorem 3; B Section 5 | twice |
| Theorem 2 (b)(ii) | C Theorem 3′; B Extra 1 | twice |
| Theorem 2 (c) | B Extra 2 (with the explicit bound); C2 Theorem B and Corollary D′ (strict drop) | twice for the strict drop; explicit bound: B, and the general computation in Proposition 9 |
| Proposition 3 | C Proposition 4 | **one check before the paper audits** (for t = ±3^k, respectively ±24^k: twice) |
| Theorem 4 | C2 Theorem A (i)–(iii) | **one check before the paper audits** |
| Theorem 5 | C2 Theorem B | **one check before the paper audits** |
| Corollary 6 | C2 Corollary D | **one check before the paper audits** |
| Proposition 7, and the remark after its proof | C2 Proposition C; the shorter proof of the first part is H, Section 8 | **one check before the paper audits** |
| Theorem 8 | C2 Theorem E | **one check before the paper audits** (B Extra 3 has another planar example for q = 2) |
| Remark 4.2 (ratios 1/20, 1/21, 1/420) | H Section 7 | **one check before the paper audits** (addition of the auditor; counts and constants recomputed for the paper in exact arithmetic) |
| Remark 5.1 (slices) | C Proposition 5 | pairs of Theorem 1: twice; pairs of Theorem 2(b): **one check before the paper audits** |
| Remark 7.1 | H, Section 6, optional addition | **one check before the paper audits** |
| Lemmas 2.1, 2.2 | B Facts A, B | elementary; used in B, read again in the target audit |
| Lemma 2.3 | C Lemma A | hostile audit; B uses its own version of the argument |
| Lemma 2.4 | C (12), C2 proof of Theorem A(iii) | hostile audit |
| Lemma 2.5 | C Lemma B, B Lemma 1; part (b) and the bounds in (c) are standard | (a) twice |
| Lemma 4.1, Proposition 9 | B Section 5 and Extras 1, 2 (pinned walk), written for general q and general weights | the stated cases: twice |

The table shows the state when draft 1 was written. The blind reconstruction of the statements of C2 was finished later; see the next section.

## After draft 1: second blind reconstruction, and text for the next version

B2 = `blind_reconstruction_A2.md` (md5 9f0eabf408f7a98f862468c200aa1e58, final version of 22:38 PT): all statements of C2 that were given to it are VALID, with own proofs. `main.tex` is unchanged (it is with the paper auditors).

**Checks, new state.**

| Paper (draft 1) | Now |
|---|---|
| Theorem 4; Theorem 5; Corollary 6; Theorem 8 as stated in draft 1 | twice (B2, Sections 3, 4, 5, 6) |
| Proposition 7, the equivalence | twice (B2, Section 5) |
| Proposition 7, second assertion (different maps), and the remark after the proof | **one check** (not among the statements given to B2) |
| Proposition 3 for general t | **one check** for these pairs; the two steps of the proof (comparison of affine copies, Baire) are Fact B and Lemma 4 of B2, used there for Theorem 4(c) |
| Remark 4.2; Remark 5.1 for the pairs of Theorem 2(b) | **one check** |
| Remark 7.1 | **one check**; correct but superseded, dropped in the next version (the words 1122 and 2211 coincide as well) |

**`additions.tex`** (md5 8df5988179e9ced90f30663dbfb54f3b): text for the next version, with marks that say what each block replaces. It compiles on its own. A trial merge into a copy of draft 1 gives 16 pages without warnings.

| Block | Content | Source | Checks |
|---|---|---|---|
| 1, 3 | Theorem 8 (a): D_q^+(Π_eμ) ≤ log(2^q−1)/(2(q−1)log(1/λ)), replaces the bound with z_q | B2, Section 8.1 (mirror symmetry) | B2, and the writer. The proof in the text is different and shorter: classes of words with equal maps, and Lemma 4.1 with θ = 2^{q−1} |
| 1, 3 | (b): one dense G_δ set for all q > 1 | B2, Section 8.4 | B2, and the writer |
| 1, 3 | (c): exact value for q = 2 and almost every γ | B2, Section 8.2, for λ ≤ 1/40 and e = e_0 | B2, and the writer. All constants were computed again; the same proof works for λ ≤ 1/10. The extension to all e = R_{kγ}e_0 (equation (7.2)) is by the writer |
| 2 | Upper bound in Lemma 4.1 | writer, from the exact formula in the proof | writer; also compared with exact values for k < 60 |
| 4a (optional) | the bound in Theorem 4(a) can be attained | B2, Section 8.5(a) | B2, and the writer |
| 4b (optional) | Theorem 5 contains the strict inequalities in Theorem 2(b)(i) and (c) | target `AUDIT.md`, table of checks | recomputed by the writer |

None of the blocks has been seen by the hostile audit of the target. A referee should check first: the constants 31/90 and 499/810 and the arcs in the proof of (c); the number 2^{L(w)} of words in a class in the proof of (a).

Numerical evidence (not in the paper): for four random parameter sets and all words with S = 0 of length at most 12, the classes of equal projected maps are exactly the classes of equal |S| (60 digits). Measured exponents for q = 2 at e_0 and R_γe_0 lie slightly below the bound and increase to it.

**Lemma 3 of B2 (merging, countable alphabet).** Not used. It needs that the tilted weights of the resonant pairs have sum 1. For Theorem 1 this sum is less than 1 (0.993 in (a), 0.955 in (c) with c = 1/100), and the bound has to be compared with 1. For the Hausdorff measures in Theorem 2(b)(ii) it is 0.823. So the lemma gives only the strict inequalities in Theorem 2(b)(i) and (c), without the bounds, and these are contained in Theorem 5 (Block 4b). The proof of Theorem 5 would not become shorter.

**At the merge:** insert the blocks, replace the last test in `code/constants.py` (the new line is in the header of `additions.tex`; tested), and apply the fixes of the paper audits.

## Corrections from the checks

- F1: "at least some exact relations" (end of Section 1.3); the same wording for planar measures (after Theorem 8), as asked in H, Section 8.
- F2: every example contains an exact relation, nothing is claimed without one (abstract, Section 1.3).
- F3: the open set condition in the theorem of Shmerkin and Usuki (Section 1.3; Section 1.5 for the planar case).
- F4: hypotheses of the sub-system bound in the idea of the proofs (Section 1.6) and in Lemma 2.3.
- F5: the sentence "plausible" of Shmerkin and Usuki is attributed to slices (Section 1.3).
- F6: the quotation from Shmerkin 2019, remark d) after Corollary 8.3, and the references Usuki, Theorem 1.7, and Bárány–Kolossváry–Troscheit, Section 1.2.2 (Section 1.6).
- B, Section 8, caveat (i): for natural measures and large q the failure follows from Shmerkin 2019, Lemmas 1.7 and 1.8 (Section 1.6).
- H, Section 8, fix of Proposition 4.1 of C2: not needed, the proposition is not in the paper.

## Deviations from the reports

1. Theorem 2 is proved with all balanced words and the pinned random walk (B) instead of first-return words (C). Proposition 9 treats all q > 1 and all weights at once; for the weights in the theorem it gives the verified bounds.
2. Theorem 1 uses the sub-system bound (C) and the hand computations of B.
3. Corollary 6: the proof that the two sequences meet is shorter than in C2; it does not need that every meeting is found.
4. Proposition 7: the proof uses only the numbers of letters of the words, not primitive roots.
5. Theorem 5: the stopping set is defined by the first meeting with contraction at most ρ, as in C2; the factorization into primitive pairs is not used.
6. Equation (1.8) for z_q is written as (1−z²)^{1/2} = (2^q−2)z²/4, which is equivalent to the equation in C2.
7. Not in the paper: C2 Theorem A (iv), Corollary D′, Theorem E′, Proposition 4.1, Lemma 4.2, the inequality (M), all heuristic remarks; numerical experiments.

## Points that a referee should check first

1. Lemma 2.3: stopping words, and the sign of T.
2. Proposition 9: the coincidences for fixed w depend only on ζ, and the powers of 2 and 24 in the last three displays.
3. Theorem 5: the pairs in 𝒮 have disjoint cylinders of total tilted mass 1, and both pairs of (1.6) belong to 𝒮.
4. Corollary 6: the reading order, and that a meeting is found before a further letter is needed.
5. Theorem 8: the return words contain no rotation; the tilted weight is 1/2 per letter for every q.
6. Section 1.3: which notion of non-resonance is answered, and what stays open.

## Bibliography

All 13 entries are cited. Data checked on 21 December 2026 (Crossref, arXiv, publishers' records). The statements quoted from the papers were read in the arXiv versions, whose numbering is used; Hutchinson, Theorem 5.3(1), and Mattila, Theorems 4.14 and 8.10 and Chapter 9, were read in the texts. No journal reference was found for arXiv:2308.11399, 2501.13729, 2509.07888 and 2611.00962; they are called unrefereed preprints.
