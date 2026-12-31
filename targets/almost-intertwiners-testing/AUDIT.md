Curated by Paata Ivanisvili

# AUDIT — target `almost-intertwiners-testing` (problem N013; 29 December 2026, PT)

**Subject.** Nazarov and Volberg (J. Anal. Math. 87 (2002), Section 7) ask "what can be said about Z if it almost intertwines two singular unitary operators?". They add that the question "leads again to two-weight Hilbert transform and to the critirea of its boundedness". Since 21 December the sheet describes all Z with compact ZU₁ − U₂Z (Part A). It named as open: conditions on the spectral measures, which can be tested, for the existence of a bounded X with a given commutator of rank ≥ 2. Rank one is the two-weight problem for the Hilbert transform. All three votes of the status panel of 22 December (`catalog/recheck/panel_1.md`, `panel_2.md`, `panel_3.md`) named exactly this as the missing piece.

## Verdict (29 December 2026, 21:12 PT): VERIFIED (two hostile audits and a blind reconstruction with an independent proof)

Notation: K = BA* of rank ≤ r; σ = M_A, w = M_B the r×r matrix spectral measures; T_ρf(ξ) = ∫dσ(ζ)f(ζ)/(ξ−ρζ); 𝒜 the matrix Poisson-A₂ constant; 𝔗_ρ, 𝔗_ρ* the constants of the tests on 1_I(e₀+ζ̄e₁) and 1_I(e₀+ξe₁), I an arc.

1. **Theorem 1 (two-weight theorem with matrix measures).** ‖T_ρ‖ ≤ C(r)(𝒜 + 𝔗_ρ + 𝔗_ρ*) for all finite matrix measures σ, w of size r and all ρ < 1; C(r) does not depend on ρ, σ, w.
2. **Theorem 2 (commutators).** For unitary U₁, U₂ there is a bounded X with XU₁ − U₂X = BA* if and only if 𝒜 < ∞ and sup_ρ(𝔗_ρ + 𝔗_ρ*) < ∞. The least norm m of X satisfies 𝒜 + sup𝔗 + sup𝔗* ≤ 6m and m ≤ C(r)(𝒜 + sup𝔗 + sup𝔗*).
3. **Addition of audit 1 (A₂ is not needed in Theorem 2).** 𝒜 ≤ C_r t, where t is the supremum over ρ, arcs and constant vectors e of both test quotients. So the tests alone are necessary and sufficient in Theorem 2. *Second reader (finished 21:42 PT, EX/n013_Diii_second_reader.md): first an independent proof from the statement alone, then the proof of audit 1: VALID, no change.*

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_S.md` | 2de598d17cc224bfc84319bb083f2712 | the audited text, Theorems 1 and 2 with proofs |
| `blind_statements_S.md`, `level2_hints_S.md` | see the exchange folder | statements given to the blind reader; the hints were not used |
| `audit_hostile_1.md` (EX/n013_audit_hostile_1.md) | 699d2259dff7d4e686ac2977cd49808d | hostile audit 1; its "Supplement" is item 3 |
| `audit_hostile_2.md` (EX/n013_audit_hostile_2.md) | 00893e8b86b29cc9ebd1035acaf97938 | hostile audit 2 |
| `blind_reconstruction.md` (EX/n013_blind_reconstruction.md) | 164e42cf1d7e2a7ca8d4492e910040e7 | blind reconstruction, level 1 |
| `code_audit_1/`, `code_audit_2/` (EX/n013_audit1_code/, EX/n013_audit2_code/) | | numerical controls |

## Checks

- **Hostile audit 1** (finished 20:46 PT): Theorems 1 and 2, Lemmas 1–6, Propositions 7 and 8 and Section 9 VALID; three cosmetic remarks; the supplement.
- **Hostile audit 2** (finished 21:12 PT; no contact with audit 1): the same claims VALID, every formula derived again by hand; own derivation for r = 1 and comparison with the published theorem; four cosmetic remarks. It explains where the known difficulty (the energy term) is overcome: the differences annihilate affine functions, and the exponent of the tail becomes larger than 2.
- **Blind reconstruction** (level 1, statements only; finished 20:54 PT): Theorem 2 with the same constant 6; Theorem 1 exactly as stated, with a different proof and with C(r) = Cr^{5/2}, C absolute (the constructor's proof gives e^{Cr}).
- Numerical tests are evidence only; no proof depends on them.
- All checks were made by automated readers.

## Which proof is in the paper

`paper/matrix-two-weight-cauchy` uses the proof of Theorem 1 of the blind reconstruction. It is shorter to state: polynomials of degree 1 become constant vectors for a measure of size 2r, and then only tests on constants occur in the main estimate. It gives C(r) = Cr^{5/2}. The integrator, who had also written audit 1, read it line by line and found no gap. The constructor's proof (averages g_P, Lemmas 1–4 there) stays in `constructor_S.md`. The reduction of Theorem 2 to Theorem 1 is the same in all texts. The addition (item 3) is Proposition 1.3 of the paper; its proof in Section 10 combines the local step of the second reader with the tail and Poisson steps of audit 1.

**The final paper goes further than the text checked above.** Theorems 1.1 and 1.2 are stated and proved there with tests on 1_I e for constant vectors e only, and Theorem 1.4 says that the constants grow at least like log r and that the tests are not sufficient for trace class commutators of infinite rank. Both paper auditors read these proofs line by line and recomputed the constants: VALID (`paper/matrix-two-weight-cauchy/AUDIT_paper_1.md`, `AUDIT_paper_2.md`). Auditor 2 had first worked from the statements alone: for Theorem 1.4 he found another proof (it uses the same quoted theorem of Goldberg and of Nazarov, Pisier, Treil and Volberg), for the constant vectors a strategy with three open estimates. So there is no blind reconstruction for the constant vectors. On the sheet these statements are (iv) and (v) of Part D.

## Fixes and remarks of the audits, and where they were carried out

| Source | Remark | Where |
|---|---|---|
| audit 1, 1 | credit for the notation B[Q], a_{P,Q}, b_{S,Q} and the first tail estimate to arXiv:2612.32079 | paper, Section 1.5 (D[Q] there); sheet, Part D, "Known and new" |
| audit 1, 2 | hypothesis of 6.1 of the constructor's text | not needed: the paper expands the kernel in another way (Lemma 4.1) |
| audit 1, 3; audit 2, 1 | details of 9.2 (indicators suffice for r = 1) | the remark is not in the paper; for r = 1 the paper refers to the published theorem |
| audit 2, 2 | the conditions do not depend on the choice of A and B | paper, after Theorem 1.2 |
| audit 2, 3 | matrix A₂ counterexample (arXiv:2402.06961, arXiv:2605.19637) | paper, Section 12.2; sheet, Part D |
| audit 2, 4 | further places on the sheet that called the question open | all changed (first page, Section 2, Summary, "What this says", list "Open") |

## Known and new

r = 1: known in substance (Lacey, Sawyer, Shen, Uriarte-Tuero; Lacey; Hytönen); there indicators suffice as test functions. For r ≥ 2 neither the two-weight theorem with two matrix measures for the Hilbert or Cauchy transform nor a criterion by tests for commutators was found in the literature (searches of the constructor and of both auditors, 29 December 2026). Known neighbours: dyadic (well localized) operators with matrix measures (Bickel, Culiuc, Treil, Wick 2019), one matrix weight (Treil, Volberg 1997), the regularization criterion for commutators (Kapustin 2015, no tests). Added after paper audit 2: sufficient conditions for the Hilbert transform between L² spaces with two different matrix weights (Kerr, arXiv:0906.4028; Cruz-Uribe, Isralowitz, Moen 2018); the joint Poisson-A₂ condition for two matrix measures (Liaw, Treil 2020, Section 6.2).

*Taken from the literature:* random dyadic grids and good arcs (Nazarov, Treil, Volberg); differences that annihilate polynomials of degree ≤ 1, which make an energy condition unnecessary, and the operators a_{P,Q}, b_{S,Q} (Li, Shen, Volberg, Wick, arXiv:2612.32079, 19 December 2026, unrefereed; no result of it is used without proof); the λ-determinant device and the matrix Carleson embedding theorem (Culiuc, Treil 2019). *New:* averages with respect to matrices of Poisson type and their square function and embedding theorems; the embedding theorem with contractive transport; the theorem itself for r ≥ 2; the criterion for commutators.

## Status: "solved" by a vote of 3 to 0 (29 December 2026)

The source asks an open-ended question and fixes no target. So the label is a judgment.

| Member | Vote | Report |
|---|---|---|
| A | solved, 75 to 25 | `catalog/recheck/panel_N013_A.md` (EX/panels/panel_A_N013.md) |
| B | solved, 60 to 40 | `catalog/recheck/panel_N013_B.md` (EX/panels/panel_B_N013.md) |
| C | solved, 70 to 30 | `catalog/recheck/panel_N013_C.md` (EX/panels/panel_C_N013.md) |

Common reasons: rank one, the only special case that the source names, is settled in the literature by the kind of criterion to which the source points; Part D gives this kind of criterion for every finite rank; Part A describes all Z with a compact commutator; the piece that all three votes of 22 December ("partial") named as missing is removed. Strongest objection of all three members: in the source "almost" means "up to a compact operator", and for compact commutators of infinite rank there is no criterion. This is said next to the label.

Remarks of the members and where they were carried out: the words "open-ended question", the credit for rank one and the sentence on infinite rank stand next to the label (first page); "Not settled" (first page); Section 2, "Status", revised with the date; Cotlar and Sadosky (1979) named (Section 2, Part A comment (2)); C(r) ≤ Cr^{5/2} (Part D, comment (5)). Not carried out, because nobody has checked them: the remark of A that for infinite rank a criterion would have to decide the boundedness of arbitrary matrices, the remark of C that the tests do not suffice for infinite rank, and the statement (4′) of the record of Part A.

## What stays open

Compact commutators of infinite rank (the tests are not sufficient there, not even for trace class); the best dependence on r, between log r and r^(11/2). Parts B and C of the sheet are not touched.

31 December 2026, 05:50 PT: **the label of N013 goes back from "solved" to "partial"** (commit 1c5ada82e). Two readers who applied the stricter rule of 30 December voted for partial, 60:40 and 70:30 (`catalog/recheck/strict_1231_1.md`, `strict_1231_5.md`): the source defines "almost" by a compact operator, and the criterion of this target covers finite rank only. Then a theorem on compact commutators of any rank was added (`targets/almost-intertwiners-compact/AUDIT.md`, Part E of the sheet); with it two of three readers voted for solved (70:30, 65:35), one for partial (60:40; `catalog/recheck/panel_N013_E_1.md`, `_4.md`, `_5.md`); three of three were asked for. The theorems of this target, their checks and the paper do not change. Open: which compact commutators of infinite rank occur, already for trace class.
