Curated by Paata Ivanisvili

# AUDIT — target `almost-intertwiners-compact` (problem N013, Part E of the sheet; 31 December 2026, PT)

**Subject.** Nazarov and Volberg (J. Anal. Math. 87 (2002), Section 7) ask "what can be said about Z if it almost intertwines two singular unitary operators?"; "almost" means "up to a compact operator". Part D of the sheet (`targets/almost-intertwiners-testing`) decides which commutators of finite rank occur. For compact commutators of infinite rank the sheet had only the form of Z with auxiliary operators (Part A). For this reason two readers who applied the stricter rule of 30 December voted for "partial" (05:20 PT, `catalog/recheck/strict_1231_1.md`, `strict_1231_5.md`). This target treats compact commutators of any rank. It is a partial result: it does not give the criterion that is missing.

## Verdict (31 December 2026, 05:38 PT): VERIFIED ((i) to (iv): hostile audit, valid with fixes, and blind reconstruction, level 1; (v): a second hostile audit, valid, and blind reconstruction, level 1; all fixes entered)

Notation: U₁, U₂ unitary, X: H₁ → H₂ bounded, K = XU₁ − U₂X, P_E = 1_E(U₁), Q_E = 1_E(U₂). Nothing is assumed about the spectral types.

1. **(i) Known (Kasparov's lemma).** K is compact if and only if Q_F X P_E is compact for every two disjoint closed arcs E, F.
2. **(ii)** Every X with compact K is the sum of an exact intertwiner and a compact operator if and only if no point of σ_ess(U₁) ∩ σ_ess(U₂) is an accumulation point of σ(U₁) ∪ σ(U₂). Otherwise there are counterexamples with ‖K‖₁ as small as one likes.
3. **(iii)** Otherwise all sequences of matrices Z_N ∈ M_N(ℂ), ‖Z_N‖ ≤ w_N, are coded into operators K_Z of trace class such that K_Z = XU₁ − U₂X for a bounded X if and only if sup‖Z_N‖ < ∞; the least norm of X is sup‖Z_N‖.
4. **(iv)** If w_N → ∞, tests of the form ‖X_N u‖, ‖X_N^* v‖ with vectors that are chosen independently of K decide this only if their number is at least e^{c(N−1)} for all large N.
5. **(v)** If the condition in (ii) holds, σ(U₁) ∩ σ(U₂) is finite, and for a bounded K there is a bounded X with XU₁ − U₂X = K if and only if at each common point λ 1_{λ}(U₂)K1_{λ}(U₁) = 0 and certain integrals with the weight |ζ−λ|⁻² are finite; these are finitely many conditions. Together with (iii): if the condition in (ii) holds, finitely many explicit conditions decide which bounded K occur; if it fails, the question contains, already for trace class, the question which sequences of matrices are bounded.

**What this does not say.** If the condition in (ii) fails, it gives no criterion for K in terms of the spectral measures, and it does not exclude one. (iv) is only on vectors that do not depend on K; the test vectors of Part D depend on K. If an operator in (iii) is formed with eigenvectors and all its blocks are invertible, tests of the kind of Part D do decide correctly (reason 3 in the vote of reader 4); so it is no evidence against such tests. The direct extension of the tests of Part D to infinite rank is not sufficient for trace class, by Part D, (v).

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_K.md` | b3998616a72985a0b96cf696e4b4322a | statements and proofs, version 4: version 1 (cc5317954e42a2715d39ae3033e198da, audited), version 2 (6950e283427b287fba0358619a4c5a4a) with F1 to F7, version 3 (944ac1e9055b35aea2ae483a4e4a3fbd, audited in its new parts) with (v), now with G1 to G3 |
| `audit_hostile_K.md` | 8b6140a4e69abfa12b3b7e60d5f64155 | hostile audit of version 1 |
| `blind_statements_K.md`, `blind_reconstruction_K.md` | 233ca4ac986e75a34c2f6e10b2764157, 9868d7199b8cd850019ca2e7b239345f | statements (i) to (iv) and their blind reconstruction, level 1 |
| `audit_hostile_K5.md` | ab0c8410d31e067c7320550d507579a4 | hostile audit of (v) and of the entered fixes (version 3) |
| `blind_statements_K5.md`, `blind_reconstruction_K5.md` | af4d50a72790d779de2bd68115998a30, fa908ac5b4fb6147d5342b8756039811 | statement (v) and its blind reconstruction, level 1 |

## Checks

- **Hostile audit of (i) to (iv)** (05:24 to 05:27 PT): statements and proofs correct, no gap; VALID WITH FIXES. The fixes F1 and F2 correct comments that said more than (iv) proves.
- **Blind reconstruction of (i) to (iv)** (05:23 to 05:26 PT, from the statements alone): PROVED, level 1. Its proof of (i) uses a contour integral for the blocks; its proof of (iv) is a direct construction. It adds remarks (Section 7 there), among them: the trace norm can be replaced by any prescribed decrease of the singular numbers.
- **(v)** was found by reader 5 (own remark in his vote, `catalog/recheck/panel_N013_E_5.md`). Hostile audit (05:37 PT): VALID, three small additions G1 to G3. Blind reconstruction (05:36 to 05:37 PT, from the statement alone): PROVED, level 1, with the closed graph theorem in place of Douglas' lemma.
- **The text on the sheet.** The integrator wrote Part E from the constructor's text and read the proofs again. One more reader compared it with that text, checked the shortened proofs, (v) with an own argument, and the changed passages; his corrections are entered.
- **Only on the sheet, not in `constructor_K.md`,** and read by the integrator and this reader, not by the auditors: comment (3) of Part E on the singular numbers (from the blind reconstruction), comment (4) on Part C, the general form of Kasparov's lemma in Section 2, the credit to Johnson and Parrott. The same holds for the remark in comment (3) on the tests of Part D, which is from the vote of reader 4.
- All checks were made by automated readers.

## Fixes of the audits, and where they were carried out

| Fix | Content | Where |
|---|---|---|
| F1 | (iv) is only on tests with vectors chosen independently of K | constructor, "What this says"; sheet, item 3 of the first section, "Not settled", Part E, comment (2) |
| F2 | the tests of Part D depend on K; "a criterion cannot be expected" does not follow from (iv) | constructor, "Comparison with finite rank"; sheet, header, Part E, comments (2), (3) |
| F3 | the passage to adjoints also for (iii), (iv) | constructor and sheet, "The blocks" |
| F4 | averages: U₁ = U₂, condition (c) of Part C, rank at most 5 (and 3) | constructor, last section; sheet, Part E, comment (4) |
| F5 | singularity plays no role in (ii) | constructor; sheet, comment (1) |
| F6, F7 | choice of the points and arcs; empty lists; c depends on the lists | constructor and sheet |
| G1 | why (v) consists of finitely many conditions: (b) makes the eigenspaces finite-dimensional where an integral has to be checked | constructor and sheet, statement (v) |
| G2 | what "dichotomy" means | constructor; sheet, comment (2) |
| G3 | end points of the arcs; Douglas' lemma for the adjoint equation | constructor and sheet, proof of (v) |

## Known and new

(i) is known: G. G. Kasparov, Izv. Akad. Nauk SSSR Ser. Mat. 39 (1975), 796–838, §3, Proposition 4; N. Higson, J. Roe, Analytic K-homology, Oxford 2000, Lemma 5.4.7. (The two places are taken from later papers that quote the lemma, for example V.-T. Luu, thesis, Pennsylvania State University 2005, Lemma 2.2.7, and arXiv:1210.6420; the two originals were not opened.) That the lemma answers this question of the source was not found in the literature. In this project the remark is from member A of the status panel of 29 December 2026 (`catalog/recheck/panel_N013_A.md`, remark (b)); his remark (a) is a special case of (iii), for two diagonal operators whose eigenvalues tend to 1.

Near (ii): B. E. Johnson, S. K. Parrott, J. Funct. Anal. 11 (1972), 39–61, Theorem 2.1: an operator that commutes with a commutative von Neumann algebra modulo compact operators is the sum of an operator in the commutant and a compact operator. For algebras that are not weakly closed they say in the introduction that this is "rather rare" and announce an example at the end of Section 2. (Read: the introduction.) So the phenomenon in (ii) was known; the exact condition for one pair of unitary operators, (iii), (iv) and (v) were not found in the literature. No long search was made; all are simple. For (v): R. G. Douglas, Proc. Amer. Math. Soc. 17 (1966), 413–415 (range inclusion); M. Rosenblum, Duke Math. J. 23 (1956), 263–269 (disjoint spectra).

A criterion for an arbitrary bounded K that is not a test is known: sup_n ‖Σ_{k<n} U₂^{−k−1}KU₁^k‖ < ∞ (Lin and Sine 1983; Badea 2002), see also Rosenblum 1969 and Kapustin 2015 on the sheet.

## The label of N013: "partial" again

| When | Rule | Votes | Reports |
|---|---|---|---|
| 29 December 2026 | rules of the panels | 3 of 3 for "solved" (75:25, 60:40, 70:30) | `catalog/recheck/panel_N013_A.md`, `_B.md`, `_C.md` |
| 31 December, before Part E | stricter rule of 30 December | 2 of 2 for "partial" (60:40, 70:30) | `catalog/recheck/strict_1231_1.md`, `strict_1231_5.md` |
| 31 December, with Part E | the same | 2 of 3 for "solved" (reader 1: 70:30, reader 5: 65:35), 1 for "partial" (reader 4: 60:40, 05:37 PT; a first vote of 05:31 PT, "solved", 60:40, is withdrawn) | `catalog/recheck/panel_N013_E_1.md`, `_5.md`, `_4.md` |

Three votes of three were asked for; so the label is "partial". Reason of reader 4: the sheet itself says that the source expects criteria of two-weight type; for compact commutators of infinite rank none is known, and Part E does not exclude one. The readers had the old sheet and version 2 of `constructor_K.md`.

## What is open

A criterion in terms of the two spectral measures for the compact commutators of infinite rank that occur, at least for those of trace class; or a theorem that there is none. By (iii), outside of the case in (v) it would have to decide which sequences of matrices are bounded. There is no paper on this part.
