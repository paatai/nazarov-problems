Curated by Paata Ivanisvili

# STATUS — paper/correlation-dimension-nonhomogeneous

Status: draft 1, before the paper audits

- Title: "Non-homogeneous self-similar measures whose convolutions lose correlation dimension". 15 pages, `amsart`.
- Target: `targets/correlation-dimension-nonhomogeneous` (problem N188; question in Nazarov–Peres–Shmerkin, Israel J. Math. 187 (2012), Section 5). Target verdict: `AUDIT.md` there (md5 f150d5e48615843c89bcbde761254d52), VERIFIED, 21 December 2026, first part 21:43 PT, second part 22:38 PT.
- Written 21 December 2026, 21:45–22:30 PT.

| File | md5 |
|---|---|
| `main.tex` (646 lines) | 6bf09482877ec74ffe7975f359030451 |
| `main.pdf` (15 pages) | 790f8a823c79c49fa9056301f101c894 |
| `code/constants.py` | e6e83dec49a517997446b104405f2412 |

- Compilation: `TZ=America/Los_Angeles nice -n 5 pdflatex -interaction=nonstopmode main.tex`, three runs; no errors, no warnings, no undefined references, no overfull or underfull boxes. Auxiliary files removed.
- `code/constants.py` (Python standard library, a few seconds): all decimal expansions in the text, by interval arithmetic with rational end points. The proofs that the identities fail do not use it.

## Source versions

C = `constructor_A.md` (md5 695db88dd32cd87719bf6c2f197005ba, the audited version; the present file, md5 8131cddb14bcc04c4f295339b03c2dd8, differs only by the errata at the end); C2 = `constructor_A2.md` (md5 e39334126e63009335d01bc98ab52085); H = `audit_hostile_A.md` (md5 8198ae4e923b88cb39a6c89e42bd564f); B = `blind_reconstruction_A.md` (md5 a5a376da2a2c85cd13464f5c879de1f2); B2 = `blind_reconstruction_A2.md` (md5 9f0eabf408f7a98f862468c200aa1e58, finished after draft 1).

## Map: statements of draft 1, sources, number of checks

"Twice" means: hostile audit and blind reconstruction. **"One check before the paper audits"** means: hostile audit only (or, where stated, the auditor's own addition). The table agrees with the target file `AUDIT.md` (state of 22:51 PT). Changed since draft 1 was written: Proposition 3, Theorems 4, 5, 8, Corollary 6 and the equivalence in Proposition 7 now have two checks.

| Paper | Source | Checks |
|---|---|---|
| Theorem 1 (a), (b) | C Theorem 1; B Lemma 2, Sections 2–3 | twice |
| Theorem 1 (c) | C Theorem 2; B Section 4 | twice |
| Theorem 2 (a) | C Proposition 3″; B Extra 1 | twice |
| Theorem 2 (b)(i) | C Theorem 3; B Section 5 | twice |
| Theorem 2 (b)(ii) | C Theorem 3′; B Extra 1 | twice |
| Theorem 2 (c) | B Extra 2 (with the explicit bound); C2 Theorem B and Corollary D′ (strict drop) | twice for the strict drop; explicit bound: B, and the general computation in Proposition 9 |
| Proposition 3 | C Proposition 4; B2 Fact B, Section 3 (iii), Lemma 4 | twice |
| Theorem 4 | C2 Theorem A (i)–(iii); B2 Section 3 | twice |
| Theorem 5 | C2 Theorem B; B2 Section 4 | twice |
| Corollary 6 | C2 Corollary D; B2 Section 5 | twice |
| Proposition 7, the equivalence | C2 Proposition C; H Section 8 (shorter proof); B2 Section 5 | twice |
| Proposition 7, second assertion (different maps), and the remark after the proof | C2 Proposition C | **one check before the paper audits** |
| Theorem 8 | C2 Theorem E; B2 Section 6 | twice; replaced by a sharper form in the next version, see below |
| Remark 4.2 (ratios 1/20, 1/21, 1/420) | H Section 7 | **one check before the paper audits** (addition of the auditor; counts and constants recomputed for the paper in exact arithmetic) |
| Remark 5.1 (slices) | C Proposition 5 | pairs of Theorem 1: twice; pairs of Theorem 2(b): **one check before the paper audits** |
| Remark 7.1 | H, Section 6, optional addition | **one check before the paper audits**; correct but superseded, dropped in the next version (the words 1122 and 2211 coincide as well) |
| Lemmas 2.1, 2.2 | B Facts A, B | elementary; used in B, read again in the target audit |
| Lemma 2.3 | C Lemma A; B2 Lemma 2 | twice |
| Lemma 2.4 | C (12), C2 proof of Theorem A(iii); B2 Fact B | twice |
| Lemma 2.5 | C Lemma B, B Lemma 1; part (b) and the bounds in (c) are standard | (a) twice |
| Lemma 4.1, Proposition 9 | B Section 5 and Extras 1, 2 (pinned walk), written for general q and general weights | the stated cases: twice |

## Text for the next version: `additions.tex`

`additions.tex` (md5 a11c1922e3899044b2d2994b8a682c93) contains the text that goes into `main.tex` together with the corrections of the two paper audits. `main.tex` is unchanged until both have reported. Marks in the file say what each block replaces. The file compiles on its own. A trial merge into a copy of draft 1 gives 17 pages without warnings.

"Twice" means here: B2, and the hostile reading of B2 by the author of the hostile audit (`AUDIT.md`, "Further remark, two checks" and "Third reading of the second report").

| Block | Content | Source | Checks |
|---|---|---|---|
| 1, 3 | Theorem 8 (a): D_q^+(Π_eμ) ≤ log(2^q−1)/(2(q−1)log(1/λ)) for every q > 1 and e = R_{kγ}e_0; replaces the bound with z_q | B2 Section 8.1 | twice. The proof in the text counts words of fixed length in classes of 2^L words, as the second check does; Lemma 4.1 replaces the generating function |
| 1, 3 | (b): the same bound for D_q^−, one dense G_δ set of directions for all q > 1 | B2 Sections 6, 8.4 | twice |
| 1, 3 | (c): for q = 2, λ ≤ 1/40 and almost every γ the bound is the exact value | B2 Section 8.2 | twice for e = e_0. For the other e = R_{kγ}e_0 it follows from (7.2), which is the checked comparison of directions for k and −k |
| 2 | Lemma 4.1 with an upper bound | writer, from the exact formula in the proof | by the writer only. It is used for P(N ≥ n) ≤ C·3^{−n/2} in the proof of (c); this estimate was checked twice, with another proof (eigenfunction 3^{−k/2}) |
| 4a (optional) | the bound in Theorem 4(a) can be attained | B2 Section 8.5(a) | twice |
| 4b (optional) | Theorem 5 contains the strict inequalities in Theorem 2(b)(i) and (c) | target `AUDIT.md`, table of checks | twice |

The statements are checked; the wording of the blocks has been read only by the writer. A referee should check first: the constants 0.08 and 0.14 in the proof of (c) (exact values at λ = 1/40: 121/1560 and 7999/60840), the 2k arcs, and the number 2^{L(w)} of words in a class.

Not claimed in (c), in agreement with `AUDIT.md`: any explicit γ, λ > 1/40, other q.

**Lemma 3 of B2 (merging, countable alphabet).** Not used. It needs that the tilted weights of the resonant pairs have sum 1. For Theorem 1 this sum is less than 1 (0.993 in (a), 0.955 in (c) with c = 1/100), and the bound has to be compared with 1. For the Hausdorff measures in Theorem 2(b)(ii) it is 0.823. So the lemma gives only the strict inequalities in Theorem 2(b)(i) and (c), without the bounds, and these are contained in Theorem 5 (Block 4b). The proof of Theorem 5 would not become shorter.

**At the merge:** insert the blocks, replace the last test in `code/constants.py` (the new line is in the header of `additions.tex`; tested), apply the corrections of the paper audits, and update this file.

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
