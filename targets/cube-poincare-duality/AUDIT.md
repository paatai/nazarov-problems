Curated by Paata Ivanisvili

# AUDIT — target `cube-poincare-duality` (N207 and N205; fourteenth pass, own choice of the constructor)

Origin: `targets/FOURTEENTH_PASS_BRIEF.md`, area F (sharp L^p Poincaré constant on the discrete cube).

## Constructor A (bc-cd121e92; delivered 13:49 PT)
`constructor_A.md` md5 11c33c8732dd24d3b0c6e5860403ca6a, 273 lines; `code_A/` (exact certificate, part of the proof).

**STATUS: PROVED** (constructor). Not verified yet.

**Theorems.** For every p in [4/3, 2], every n and every real f on {−1,1}^n: E|f|^p − |Ef|^p ≤ E|∇f|^p, with equality for p < 2 only for constants and c·x_j. So
c_p = T_p = κ_p = 1 on [4/3, 2], and both forms of the N205 question near p = 2 have the answer no. Dual form: |Eg|^q + E|∇Δ^{−1}(g − Eg)|^q ≤ E|g|^q for 2 ≤ q ≤ 4.
Method: a sum-of-squares certificate at q = 4 (rational matrices, exact arithmetic), exact real interpolation for 2 < q < 4, duality. A proof without a computer for
Hilbert-valued f and p close to 2; the Gaussian version. Open: 1 < p < 4/3 (c_p < 1 for p ≤ 1.1122 by the N205 sheet).

**Launched about 14:10 PT:** hostile audit A (bc-ed7167b0), due 15:25 PT; blind A at level 1 (bc-3317b1ec; claims C1–C8 in `blind_statements_A.md`), due 15:30 PT.

## Hostile audit A (bc-ed7167b0; 14:30 PT; `audit_hostile_A.md`, md5 6e93869d2fa3a5a2004dc88405dc2180)
**No fatal error; every main claim is correct.** Theorems A, B, H, Corollary C and the N205 consequences VALID; Theorem Q and the Gaussian corollary VALID WITH FIXES (F1: one missing sentence in the proof of Lemma 3.1; F3, F4: a side
remark and a density step). The certificate was re-verified from the printed matrices and table with independent code: positive definiteness in exact arithmetic, the identity (3.3) as a polynomial identity in all 11 cases of empty sets and by brute
force for all quadruples of subsets of {1,…,n}, n ≤ 7. Numerics found no violation, and the same search does find R_p < 1 at p = 1.1 and 1.05, where the verified N205 result predicts it.
- **F2** (wording): "first exact values for 1 < p < 2"; at p = 1 the value is claimed in unrefereed 2026 preprints. **F5, F6** (credits): Zhang–Yang (constant π/2 in the dual inequality), Ivanisvili–Volberg (f ≥ 0), Ivanisvili–Li–van Handel–Volberg (the duality).
- **F7**: sheet texts in `code_audit_A/n207_sheet.diff` and `n205_sheet.diff` (applied only after the blind reconstruction).
- Novelty: new as far as the auditor can tell for all theorems; the Gaussian corollary only for sign-changing functions outside the range already on N205.
- Extra (not covered by a second check): T_p ≥ (2/π)^{4−3p} for 1 < p ≤ 4/3 (§7, item 3).
- The final paper `paper/poincare-cube-lp` states the uniform inequality near p = 2 as its main open problem (Problem 1.10); Theorem B answers it.

## Blind reconstruction A, levels 1 and 2, final (bc-3317b1ec; 16:03 PT; `blind_reconstruction_A.md`, md5 cf30b0aa52a67b178fdb78f53a97fbfd)
**C1–C7 VALID.** Level 1 (statements only): the main inequality in all dimensions for 54/29 ≤ p ≤ 2, and for 4/3 ≤ p ≤ 2 if n ≤ 6. Level 2 (statements of the lemmas K1–K4 without proofs): the rest, 4/3 ≤ p < 54/29 in all dimensions, with an own exact certificate for the quartic inequality and own proofs of the interpolation and duality steps, equality cases included.

## Coordinator's verdict (16:20 PT)
**VERIFIED** (level 2). N205 is recorded as solved: the question of the source, whether s_{p'} is the sharp constant, has the answer no for every p in (1,2). For 4/3 ≤ p < 2 this is Theorem A. For 1 < p < 4/3 it follows from the bound κ_p^p ≥ (2/π)^(4−3p), which has both checks in the target `cube-poincare-even-exponents`, and from s_4 < 0.743, s_6 < 0.617 and the monotonicity of s_q; the coordinator checked this short deduction by hand and numerically.
The value of the constant for 1 < p < 4/3 stays open. N207 is recorded as partial (c_p = T_p = 1 on [4/3, 2]). The report was corrected with `code_audit_A/constructor_A_fixes.diff`. Credits added on the sheet of N207: Ben Efraim–Lust-Piquard 2008, Theorem 5.1, and Hytönen–Naor 2013 (found by the two paper audits).
