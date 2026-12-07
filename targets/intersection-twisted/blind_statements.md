# Blind reconstruction — statements only (target intersection-twisted, problem N107)

Allowed reading: `NOTE.md` §§1–3 only (source questions, notation, known results with exact statements), the sources
`data/src/P068/`, `data/pdf/P068_arxiv.txt`, `data/pdf/P076.txt`, and published literature with precise references (download to /tmp only).
Forbidden: `NOTE.md` §4 and later, `constructor_A.md`, `code_A/`, every audit file, and `AUDIT.md`.

Notation. A star body K ⊂ ℝ^n is a compact set, star-shaped with respect to 0, with positive continuous radial function ρ_K on S^{n−1}
(origin symmetry NOT assumed). ρ_{IK}(u) = |K ∩ u^⊥|_{n−1}; |K| = (1/n)∫_{S^{n−1}} ρ_K^n; Ṽ_1(K, L) = (1/n)∫ ρ_K^{n−1} ρ_L. Busemann ratio
β(K) = |IK|/|K|^{n−1}. d_BM is the Banach–Mazur distance modulo GL(n) (for star bodies: inf{λ ≥ 1 : L ⊆ TK ⊆ λL, T ∈ GL(n)}).
You may use as given (state where you use them):
- [MSY] Milman–Shabelman–Yehudayoff, Invent. Math. 241 (2025) 509–558, Thm 1.1: for a star body K ⊂ ℝ^n, n ≥ 3, I²K = cK for some c > 0 iff K is a
  centred ellipsoid.
- [FNRZ] Fish–Nazarov–Ryabogin–Zvavitch, Adv. Math. 226 (2011) 2629–2642, Thm 1: for d ≥ 3 there is δ_d > 0 such that for every origin-symmetric
  star body L ⊂ ℝ^d with d_BM(L, B_d) < 1 + δ_d, d_BM(I^m L, B_d) → 1.
- Busemann's theorem (IK is convex for origin-symmetric convex K), John's theorem, Blaschke selection, Hölder's inequality with its equality case,
  standard facts on the spherical Radon transform.

## Claims to reconstruct (prove or refute each, with your own proof)

**T1 (monotone Busemann ratio).** For every star body K ⊂ ℝ^n, n ≥ 2: |IK|^n ≤ |K|^{n−1}|I²K|, with equality iff I²K = cK for some c > 0;
equivalently β(IK) ≥ β(K). Moreover I(AK) = |det A| A^{−t} IK and β(AK) = β(K) for all A ∈ GL(n).

**T2 (periodic and twisted points).** Let n ≥ 3, K a star body, m ≥ 1, T ∈ GL(n), and I^m K = TK. Then K is a centred ellipsoid. In particular the
twisted equations IK = TK (T ∈ GL(n)) and I²K = cRK (c > 0, R ∈ SO(n)) have only centred ellipsoids as star-body solutions.

**T3 (rotation is absorbed, without [MSY]).** For n ≥ 2, if I²K = cRK with c > 0 and R ∈ O(n), then RK = K and R(IK) = IK.

**T4 (which T occur).** For n ≥ 3 and m ≥ 1, the equation I^m K = TK has a star-body solution iff T = λAVA^{−1} (m even), resp. T = λA^{−t}VA^{−1}
(m odd), with λ > 0, A ∈ GL(n), V ∈ O(n); the solutions are then exactly the ellipsoids AB_n compatible with T. (Decide whether "iff" and the
description of the solution set are exactly right, including the value of λ.)

**T5 (global attraction for convex bodies).** For n ≥ 3 and every origin-symmetric convex body K ⊂ ℝ^n: d_BM(I^j K, B_n) → 1 and β(I^j K) increases
to β(B_n).

**T6 (dichotomy for star bodies).** For n ≥ 3 and every origin-symmetric star body K: either d_BM(I^j K, B_n) → 1 or d_BM(I^j K, B_n) → ∞.
(A weaker form: either d_BM(I^j K, B_n) → 1, or the classes [I^j K] have no accumulation point in (𝒮_n, d_BM).) Prove the strongest form you can.

## Output
Write `targets/intersection-twisted/blind_reconstruction.md`: a status line, a verdict table (VALID / VALID WITH FIXES / INVALID / INCONCLUSIVE per
claim, with the key idea), then complete proofs or counterexamples. Code (if any) in `code_blind/` (single-threaded, < 1 MB). Numerics are evidence only.
