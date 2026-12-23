# AUDIT — dirichlet-convex (N137 / P006-Q3)

## Blind reconstruction, level 1 (bc-814fb154…, `blind_reconstruction.md`), finished 2026-12-07 00:07 PT
Given only Claim C (axis-parallel ellipses E_{a,b}: the limit ρ(a,b) = lim L_λ/L̃_λ exists and max{1, 0.0864 log(a/2b)} ≤ ρ ≤ 3.12 + 0.434 log⁺(a/2b);
hence no absolute C for convex W). Verdicts: (1) decisive lower bound **VALID**, ρ ≥ κ log(a/(2b)) with κ = π/(4√3 B(½,¼)) = 0.08647, also
ρ ≥ 0.12228 log(a/b) − 0.11767; (2) existence of the limit **VALID** (ρ depends only on a/b); (3a) ρ ≥ 1 **VALID**; (3b) upper bound **VALID**, in the
stronger form ρ ≤ 2.893 (a/b ≤ 2), ρ ≤ 2.989 + 0.2901 log(a/(2b)) (a/b ≥ 2); consequence (no absolute C) **VALID**. Supplement, not part of the
claim: ρ/log(a/b) → Γ(¾)/(2Γ(¼)) = 0.16899 (via a standard Lindeberg bound), consistent with constructor A's numerical slope ≈ 0.169.
Numerics (evidence): direct ratios agree with the limit formula within 0.05–0.7% for a/b ≤ 512.
Coordinator's comparison with `constructor_A.md` (§3–§4): the same route — Poisson summation of a smoothed indicator, joint equidistribution of the
phases λh(ξ+m) (non-degeneracy because h(·+m) is singular at −m; constructor's Lemma B3), the random-phase limit (Theorem B), and the column m₁ = 0
aliases for the log(a/b) growth (Corollary C); the constant 0.0864 is the same expression π/(4√3 B(½,¼)) in both. Hostile audit pending.

## Hostile audit with literature-novelty duty (bc-c9e4c6c2…, `audit_hostile.md`), finished 2026-12-07 00:15 PT
Audited `constructor_A.md` Version 2. **Fatal errors: none found.**
- Theorem B (Lemmas S, U, B0, B3; parts (i)–(iii)) **VALID**. Re-derived line by line. Poisson summation, Parseval, Erdős–Turán, van der Corput
  (Titchmarsh 5.9), the Bessel asymptotics and the identity theorem for real-analytic functions are all used within their hypotheses. The limit order
  (λ → ∞, then η → 0, N₀ → ∞, ε → 0) is correct.
- Corollary C **VALID**. Constants recomputed: 0.086468 ≥ 0.0864, 3.1140 ≤ 3.12, 0.43301 ≤ 0.434; each inequality brute-force checked.
- "The answer to (P) is NO" **ESTABLISHED**: (P+) fails along fixed axis-parallel ellipses; (P−) is not refuted. The reading (P) in `NOTE.md`
  (absolute constants) is faithful: the source lists the W-dependent comparison for polygons as already known. Fixed eccentric ellipses are legitimate.
- Proposition D, Theorem E (uses the classical (F4)), Theorem G (uses (F4) locally), Remark F: **VALID**.
- Theorem A (conditional derivation) **VALID WITH FIXES**. Fix A1: add the displayed bound from the proof of polygon Theorem 1′ (hostile-VALID) to its
  conditional tag.
- Required fix L1 (literature). Theorem B(ii) with a = b proves that lim N^{-1/2}∫_Q|D_N| exists for circular partial sums: this is the case m = 2, α = 0
  of the Babenko (1971; transl. 2018) / Shapiro (1975) problem, which Liflyand called "the main open problem in this subject" (2006) and still unsolved (2018).
  This must be cited. Also cite Podkorytov 1977, Yudin–Yudin 1977 and Liflyand–Podkorytov–Skopina 2026 for the order of the upper bound in Corollary C
  and for L̃ ≍ (λb)^{1/2}.
- Numerics (independent code): direct L, L̃ for a/b = 1, 4, 16, 64 (and the disc to λ = 1600, a/b to 1024, orientation 0.618) converge toward the
  limit formulas at rate λ^{-1/2}. Our model Λ agrees with the constructor's to 0.15% (axis-parallel) and 0.015% (rotated). The growth slope ≈ 0.169 of
  the ratio in log(a/b) is consistent with the blind reconstruction's 0.16899.
- Novelty: Theorem B(ii), the lower bound of Corollary C, the negative answer to [NP]'s question, and Proposition D are NEW AS FAR AS WE CAN TELL. The
  upper-bound order in Corollary C is KNOWN. Theorems E and G are PARTLY KNOWN (orders classical, constants new). Remark F is folklore-type. Theorem A is
  PARTLY KNOWN.

## Coordinator's conclusion (2026-12-07 00:16 PT)
- **N137 / (P): answer NO — VERIFIED (passed hostile audit and blind reconstruction).** Hostile: Theorem B and Corollary C VALID, the answer
  established, the reading with absolute constants faithful; blind (level 1): every part of Claim C VALID, with the same constant 0.0864.
- Verified in both checks: for axis-parallel centred ellipses E_{a,b} (a ≥ b > 0, the disc included) λ^{−1/2}L_λ and λ^{−1/2}L̃_λ converge, to the
  random-phase formula and (2/π)∫_Q A, and max{1, 0.0864 log(a/2b)} ≤ lim L_λ/L̃_λ ≤ 3.12 + 0.434 log⁺(a/2b). For the disc this gives the existence
  of lim L_λ/√λ for circular partial sums (case m = 2, α = 0 of the Babenko–Shapiro problem; new as far as the hostile audit could tell).
- Hostile-checked only (VALID, not blind-reconstructed): Theorem B for centred ellipses of every orientation, Proposition D, Theorems E and G,
  Remark F; Theorem A conditional (fix A1 applied). The supplement ρ(a,b)/log(a/b) → Γ(¾)/(2Γ(¼)) of the blind reconstruction is not hostile-checked.
  *Update (22 December 2026, 23:18 PT):* Theorem B, Proposition D, Theorem E and Remark F have been checked again since then: both audits of `paper/dirichlet-convex`
  (Theorems 1.2, 1.6, 1.7 and Proposition 1.8 there) derived them independently and found them valid. Theorem G still has the hostile audit only.
- Open: (P−), the lower inequality with an absolute constant, for general convex W.

