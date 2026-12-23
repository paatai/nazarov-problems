**22 December 2026, 19:35 PT: outdated status sentences corrected.** Notes in Section 1.3 and in Section 9, question (1): the upper tail holds at the natural speed L^m in every dimension m ≥ 2 (`paper/nodal-upper-tail-every-dimension`, Theorem 1.2). New reference [Iva26]. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. `main.tex` md5 `e8ade4b57208d07b1de1c76f5e08a3a4`, `main.pdf` md5 `39e3695fda38cd3a54c37618b966b216`, 23 pages. The text before (commit 807d3bcb): `main.tex` md5 `674249bff5cf9c809d5fb765f5cbcbfc`, `main.pdf` md5 `749760d53916d8c10bea43907d3c8f7e`. Other md5 sums and page numbers in this file are older.

# Status — paper/nodal-upper-tail-ensembles

- **Title:** "Exponential concentration of the number of nodal components for Kostlan's ensemble and for band-limited ensembles".
- **Target:** N095 (catalogue P100-Q3), part (b): Nazarov–Sodin, exponential concentration of the nodal count for ensembles on compact manifolds that do not
  consist of Laplace eigenfunctions. Source of the question: arXiv:1507.02017 v1, §1.6.3 (quoted in §1.1, compared with the arXiv PDF).
- **Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)**, Monday 21 December 2026, 17:25 PT. The results have passed the hostile audit and the blind reconstruction and are recorded on the
  problem sheet as items (27) and (28) of N095; reports in `targets/natural-upper-tail-kostlan/` ([K] below) and `targets/natural-upper-tail-bandlimited/` ([B] below). The paper gives ONE proof for all
  ensembles. It is assembled from the verified steps; the steps that are new in the text (N1–N11 below) were checked by both paper audits, which found all of them, and every numbered statement, correct.
- **Paper audits** (both of `main.tex` md5 7199db3f69ac2814d0de4dc5b2ff8d08, `main.pdf` md5 c9f43f13748c4a4ebf81a80042dcd9cd): `AUDIT_paper_1.md` (md5 5f899df9c32c60cff6e96c99cc1e7cac): ACCEPT WITH FIXES, FATAL 0, MAJOR 0,
  MINOR 11 (M1–M11). `AUDIT_paper_2.md` (md5 8b2f601a27f7c5ca9912ddb4f81c3b4e): ACCEPT WITH FIXES, FATAL 0, MAJOR 0, MINOR 10 (F1–F10).
- **Applied fixes:** all of M1–M11 and F1–F10: credit and scope of cited results (M1/F1, M5/F2, F3, M6/F4), Proposition 1.5 at every level (M2/F5), bounded L and T (M3/F7, M4), abstract (M11/F6), notation and wording (M7–M10, F8–F10).
  Where both audits treat one point, the text is that of F1, F2, F4, F7 and M2. Added in the same spirit: "in the proof of" before [KS26, Theorem 4.1], and |f − ℓ| instead of "small values" in §1.4 and §1.5. Open problems unchanged: none concerns fields of finite smoothness.
- **Paper:** `main.tex`, `main.pdf`, 23 pages (text up to p. 22, references pp. 22–23), amsart 11pt, author line "Curated by Paata Ivanisvili", pdfauthor set, Creator/Producer empty. The acknowledgment sentence occurs
  once, in the unnumbered Acknowledgments subsection; no other mention of tools, models, companies or e-mail addresses. No code and no numerics in the paper.
- **Build:** three pdflatex passes in this folder, `TZ=America/Los_Angeles`; final log without errors, warnings, overfull or underfull boxes, undefined references. Auxiliary files removed.
- **md5:** `main.tex` 674249bff5cf9c809d5fb765f5cbcbfc, `main.pdf` 749760d53916d8c10bea43907d3c8f7e (Monday 21 December 2026, 17:25 PT).

## Paper statement → source in targets → verified?

[K] = `natural-upper-tail-kostlan/constructor_A.md`, [B] = `natural-upper-tail-bandlimited/constructor_A.md`; "sheet (n)" = item (n) of the N095 sheet. "new" refers to the list below.

| Paper | Source | Verified? |
|---|---|---|
| Theorem 1.1 (upper tail, speed L²), (K), every level | [K] Theorems 1, 2, 5; sheet (27) | statement VERIFIED; proof here partly new (N1, N7, N8) |
| Theorem 1.1, (T) and (S), level 0 | [B] Theorems 1, 2; sheet (28) | statement and proof VERIFIED (same proof, rewritten; N3, N5) |
| Theorem 1.1, (T) and (S), levels ℓ ≠ 0 | — | **new (N2)**; same proof, with f − ℓ in place of f |
| Theorem 1.2 (lower tail, speed L^m) | sheet (8), (17) for (K); (13), (19) for flat (T), (S) | statement VERIFIED for these ensembles by other proofs; **proof new (N9)**; for general coefficients also the statement |
| Corollary 1.3(a) | [K] Theorems 1, 2, 5, Corollary 12.1; sheet (8), (17), (27) | statement VERIFIED; the mean at levels ℓ ≠ 0 is Lemma 8.1 (N10) |
| Corollary 1.3(b) | [B] Corollary 1, Theorem 2, §11.2; sheet (13), (19), (28) | VERIFIED |
| Theorem 1.4 (joint tails), (T), (S), disjoint sets | [B] Theorem 4(ii), §7.4 | VERIFIED at level 0 |
| Theorem 1.4, (K) | [K] Theorem 3 (centres 2/√n apart) | VERIFIED for separated balls; **without separation new (N11)** |
| Proposition 1.5 (lower bound for (K)) | [K] Proposition 12.9 | VERIFIED at level 0, rewritten in the normalised chart; levels ℓ ≠ 0 added by M2/F5 (same proof with f − ℓ) |
| (P1)–(P5) for (T) | [B] §3 (G1)–(G5) | VERIFIED; (P2) is new (N3) |
| (P1)–(P5) for (S) | [B] §9 | VERIFIED for the orthogonal projection chart; **gnomonic chart new (N5)**; (P2) new (N3) |
| (P1)–(P5) for (K) | [K] §§1, 3, 6.1–6.4 | norms and decay VERIFIED in another chart; **normalised chart, tube inequality new (N1, N4)** |
| Lemma 2.1 (energies) | [B] blind reconstruction (1.3)(b) (same mechanism, real integral) | new in this form (N3) |
| Lemma 4.1 | [B] Lemma 4.1 | VERIFIED |
| Lemma 4.2 (half of the peaks are low) | [B] Lemma 4.2 (q = 1), [K] Lemma 4.1 (q = 2, re-centred charts) | VERIFIED for each q; one text for both (N6) |
| Lemmas 4.3, 4.4 (averaging, choice) | [B] Lemmas 4.3, 4.4; [K] Lemma 5.1, Corollary 5.2 | VERIFIED |
| Lemma 5.1 (Kergin) | [K] Lemma 6.2 (proof), [B] Lemma 5.1 (statement for holomorphic functions) | VERIFIED; the proof of [K] is used for functions holomorphic in a ball |
| Lemmas 5.2, 5.3 (densities) | [B] Lemmas 5.3, 5.4; [K] Lemma 6.4, Proposition 6.5 | VERIFIED; one text for both, with the parameter ϑ (N6) |
| Proposition 6.1 | [K] Lemma 7.1, Proposition 7.2; [B] Proposition 6.2 | VERIFIED; Step 3 (large suprema) new (N3) |
| Proposition 6.2 (core estimate) | [B] §§7.1–7.3; [K] §8 | VERIFIED |
| Lemma 7.1 | [B] Lemma 5.5(i)–(iii); **(iii) new (N8)** | (i), (ii) VERIFIED |
| Lemma 7.2 (duality) | [B] Lemmas 4.0, 8.2(o) | new proof (N8) |
| Lemmas 7.3–7.6, proof of Theorem 1.1 | [B] Lemmas 8.2, 8.3, §§8.4–8.7, [BL] Lemma 12.1 | VERIFIED for (T), (S); new for (K) (N7) |
| Lemma 8.1 (means for (K)) | [K] Lemma 12.6 (upper bound), [K] blind reconstruction 9.3 | **lower bound and assembly new (N10)**; not needed at ℓ = 0 (NS16) |

## New in the text compared with the verified reports

- **N1 (one framework).** Order q = 2 for (K), q = 1 for (T), (S), linear scale L, speed L² for the upper tail. For (K) all functions are considered on the complexified sphere {z·z = 1}, so that they grow only in
  imaginary directions, |h(χ_c(s))| ≤ e^{2|Im s|²}‖h‖. Therefore the suprema need not be re-centred at every point, as they are in [K] §3.
- **N2 (levels).** The proof is written for f − ℓ throughout. For (T), (S) the reports treat ℓ = 0 only, and the N095 sheet still lists non-zero levels among the open points of item (19); it can now be updated for the torus and the sphere (both paper audits found N2 correct).
- **N3 (local energies).** (P2), Lemma 2.1, Lemma 3.1: a quadratic form 𝔢_c(h), the integral of |h|² over the complexified manifold with the weight e^{−A₁(L|Im z|)^q}(1+d(x(z),c))^{−m−1}, controls h on all complex balls about c. It replaces the weighted
  tube inequality (G2) with Borell–TIS in [B] and Lemma 3.2 of [K]. New to check: (3.4) for q = 2, and Step 3 of Proposition 6.1.
- **N4 (tube inequality for (K)).** (3.2) for Kostlan's ensemble by Schur's test from the kernel bound (3.14) at complex points.
- **N5 (windows on the sphere).** Gnomonic chart for (K) and (S), homogenisation Q♯, (3.11), (3.12). In [B] §9 the chart is the orthogonal projection. The factors of the window and the estimates are otherwise those of [B] §9 (G3).
- **N6 (one text for q = 1, 2).** Lemmas 4.2, 5.2, 5.3; the decay hypothesis (P3)(c) "for every ϑ there is γ(ϑ)" makes the conjugation step of [B] Lemma 5.4 work for both q.
- **N7 (bulk for (K)).** Isoperimetry as in [B] §8 instead of the finite-range decomposition of `targets/kostlan-upper-tail/`. As a consequence the great k-spheres of [K] §11 and the exponential moments of zeros on arcs are not needed.
- **N8 (elementary replacements).** Lemma 7.1(iii): the expected number of peaks (on faces of every dimension) is bounded by a volume argument instead of the Kac–Rice formula and the non-degeneracy of critical points. Lemma 7.2: components in a convex set and nodal domains with closure in it are equal
  in number, by Alexander duality.
- **N9 (lower tail).** Theorem 1.2 is proved by the same comparison as Theorem 1.1, started from an event of probability ≥ η²/C given by the second moment.
- **N10 (means).** Lemma 8.1: two-sided limit for the mean of N(f_n − ℓ) at every level, by the local limit in tiles and uniform integrability from Theorem 1.4.
- **N11 (joint tails).** One statement for all ensembles: sets in balls of radius R/L with overlap at most k₀, no separation. For (K) the report assumes centres 2/√n apart.

## Check before the audits

Two independent readers went through a frozen earlier version (16:17 PT): one through Sections 2, 3, 5 and Lemma 4.1, the other through Sections 4, 6, 7, 8. No fatal error and no wrong exponent was found. All their findings are applied:
- a condition D ≥ C₅r was missing in (3.9) (harmless, since γ is taken large);
- a geodesic ball of the torus is not a Euclidean ball in the chart, only a convex set (end of §6.3); the order of the argument with (P1) and (P4) in §6.3;
- the reason for ν < ∞ in Lemma 8.1 (a bound Cs^m with C independent of s is needed); C₁₂ ≥ 1 in §7.5; the source of the C² convergence of τ_j;
- clashes of notation (φ for the interpolated function in §5.2, ζ for the second point in (3.14), Schur's sums for fixed i′ in Lemma 5.3).
**Not seen by the two readers**, only reread by the author of the text: the corrected passages, that is §3.1 (notation β), (3.9) and the two sentences after it, the Schur sum in the proof of Lemma 5.3, §6.3 (constants Ĉ₀, r̂_i, and "Components"), the
second claim in Lemma 7.1(i), the first lines of §7.5, the bracket on ν < ∞ and the convergence of τ_j in Lemma 8.1; also the sentence on bounded L in §2.1 and the reference [Sod16] in §1.1. Both paper audits have since read the whole text, including these passages.

## Fixes demanded by the audits of the reports

- [K] F1 (Theorem 3 is not Lemma U_K^{(k)} of the older file): the paper makes no reference to that lemma. F2 (credit): Diatta–Lerario Theorem 8 with its speed n, Gayet–Welschinger, Ancona, Gass–Stecconi, Ancona–Letendre, Ancona–Gass–Letendre–Stecconi, Kergin, Micchelli–Milman, Micchelli are credited in §1.4.
  F3 (conditions on C₀): stated in the proofs of Propositions 6.1, 6.2. F4 (small n): §2.1 and the end of §6.3. F5: not applicable (other bulk). F6 ("natural", "optimal" only for m = 2): §1.3, §9.
- [B] F1, F2 (credit for Kergin interpolation): §1.4, Lemma 5.1. F3 (independence, variance depending only on the degree, every integer of the interval): §1.2 (S). F4 (consistency of the open problems): §9. F5 (both parities): §1.2, §9(3). F6 (bounded T, sets that need not form a partition): Theorem 1.4 and the end of §6.3.
  F7 (invariance under O(m+1)): §3.1. F8 (wording of the proposition): Proposition 6.1.
- Not used, because only one check looked at them: addition A1 and sketch S1 of the hostile audit of [K]; remarks 1–3 in §7 of the hostile audit of [B].

## Literature check (21 December 2026)

All arXiv items and Sod16 were opened (PDFs in /tmp, not in the repository) and the quoted theorem numbers were compared with the text: NS09 Theorem 1.1; Sod16 Question 7 (author's version on his web page; volume record in Crossref, page numbers from the reference lists of Roz17, LP26, AGLS25); NS16 §1.6.3, Theorems 1 and 3, §2.2; Roz17 Theorem 1.3; LP26 Theorems 1.6, 1.9; RV19 Theorem 1.4 and the quoted remark; BMR20 Corollaries 1.6, 2.18; McA26 Corollary 2.5;
DL22 Theorem 8; MW26 Theorems 1.2, 1.5; BW18 (1.6); SW19 (1.4); Kergin interpolation in GS24, AL25, AGLS25. Journal data were checked against Crossref (volume, issue, pages). Only the bibliographic record, not the text, was opened for Ker80, MM80, Mic80, Bor75, SC78; Lemma 5.1 is proved in the paper, and Bor75, SC78 are cited for the
Gaussian isoperimetric inequality only. Page numbers of Roz17 are taken from the earlier audited paper `paper/nodal-concentration-bf`.
Added by the paper audits: ANW25, KS26, Mil64, NZ24. At the merge their journal data were compared with Crossref, and ANW25 Theorem 2.9, KS26 Theorem 4.1 with its proof, and NZ24 Theorem 1.4 were read in the arXiv versions; for Mil64 only the record was checked.

## Third reader (after the merge; 21 December 2026, 17:51 PT)

A reader who had not written, audited or merged the paper read the final version completely and compared it with the audited draft, the two audits and the verified reports (`CONFIRM.md`, md5 b7d4b73ca0b2892cc2fb1efa2ff7028b). Verdict: **CONFIRMED WITH CORRECTIONS**. Corrections applied: C1 (Section 9, problem (4): what exactly is open for other ensembles). No theorem or proof was changed. The statements that were new in the paper (N2, N9, N11: every level, lower tail, joint tails without separation) have since also passed a blind reconstruction (`targets/natural-upper-tail-bandlimited/blind_reconstruction_L.md`, level 1: L1–L3 VALID) and are recorded on the N095 sheet.
