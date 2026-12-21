Curated by Paata Ivanisvili

# AUDIT — target `bernstein-extremal-structure` (N155; fourteenth pass, fixed target)

Origin: `targets/FOURTEENTH_PASS_BRIEF.md` (Conjecture 7.1 of Nazarov–Peherstorfer–Volberg–Yuditskii, arXiv:0903.3652).

## Constructor A (bc-8ca0d632; delivered 13:28 PT)
`constructor_A.md` md5 bf0dca89d0b198dcc3c003b458c41ac4, 503 lines; `code_A/` (evidence only).

**STATUS: PROVED** (constructor) for every p > 0 that is not an even integer, with the right-hand side of (7.6) read as sgn(x)|x|^p (for p = 1 as printed).

**Theorems.** 1: F = z^p + (−1)^{[p/2]}μ(p)cos φ, conformal map onto the region above a simple curve, L_0 sin v sinh u = sgn(x)|x|^p with L_0 = μ(p)/|sin(πp/2)|,
v increases strictly to π, ψ(z) = z + iπ + c_1/z + O(|z|^{−3}) in the closed half-plane. 2: uniqueness of (L, ψ) if v → π. 3: classification of the symmetric
solutions: none for L < L_0, exactly one for each L ≥ L_0; v → 0 for L > L_0. 4: the printed equation is false for p ≠ 1. Corollary 5: the alternation
conditions of Lubinsky's Theorem 1.2(b) do not characterize the extremal function. Corollary 6: alternation points of F.

**Launched 13:38 PT:** hostile audit A (bc-4a12bbf5), blind A at level 1 (bc-5a97e203; claims B1–B9 in `blind_statements_A.md`), both due 14:55 PT.

## Hostile audit A (bc-4a12bbf5; delivered 14:07 PT): VALID WITH FIXES
`audit_hostile_A.md` md5 fd700fe95b0ab39aa46f9cf5da283a84, 135 lines; `code_audit_A/`. No fatal error and no gap; Theorems 1–4 and Corollaries 5, 6 are valid. F1: a misprint in Section 8,
second line (read "f_k = lim n^{p−2k} r_k^{(m)}"). F2: the criterion in the last sentence of Corollary 5 is a case of a theorem of Akhiezer (1965, Theorem 1); the file's proof is independent.
F3: Lubinsky's Remark (b) was read in the author's version of November 2005; his Remark (a) on Akhiezer's condition is also wrong by Theorem 1. F4: sheet text (the class in part 3 in full,
disclosure sentence, references). F5: last digits of two numerical values. The corrected right-hand side sgn(x)|x|^p agrees with formulas (7.5) and (5.3) of the source.

## Blind reconstruction A, level 1 (bc-5a97e203; delivered 14:08 PT): VALID
`blind_reconstruction_A.md` md5 270e7333802ca4cbf327fb78137c5166, 396 lines; `code_blind_A/` (evidence only). B1–B8 proved with own proofs, B9 (literature) confirmed as far as the searches reach. No
correction to the statements. A different route: the best polynomials and the polynomials with one alternation point fewer are treated together; monotonicity of v by comparison of the convex curve
cosh ψ(ℝ) with hyperbolas; uniqueness for fixed L by a linear Riemann–Hilbert argument for ψ_1 − ψ_2.

## Verdict (coordinator, 2026-12-21 14:20 PT): VERIFIED
Both checks passed on the constructor's file (md5 bf0dca89…). Recorded on the N155 sheet with the audit's patch (all fixes that concern the sheet). Conjecture 7.1 of Nazarov, Peherstorfer, Volberg and
Yuditskii is true for p = 1 as printed, and for every p > 0 that is not an even integer with the right-hand side sgn(x)|x|^p. F1, F2 and F5 concern the constructor's file, which stays as
delivered; this record contains the corrections.
