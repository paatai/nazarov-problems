# AUDIT — bergman-angular-mass (N062)

## First pass (constructor A; `constructor_A.md`, md5 daf9254e5828d9c30e62be1e716fdcb1, commit a3632e8f)
Claims: A1 (direct linear-moment bound δ(ε) ≥ (1 − (2C₀₀−1)cos ε)/(2C₀₀(1 − cos ε)) for ε ≤ π/2, and max(1/(2C₀₀), |cos ε|/(1+|cos ε|)) for
ε ≥ π/2); A2 (C₀₀ ≤ g(α) = 2(α+1)Γ(α)/Γ(1+α/2)², hence C₀₀ < 5.0543, ≤ 16/π); A2′ (δ(ε) > 0 for ε > 83.697°, explicit, δ(π/2) ≥ 0.0989);
A3 (the Marshall–Smith duality plus Huang's theorem, conditional on Huang, ≤ 84.39°); A4 (C₀ ≤ 5.6114); A5 (C₀₀ > π/2); A6 (linear-moment
arguments cannot reach ε ≤ 30°); B1 (half-plane transplantation); C1 (polynomial infima positive and attained); C2 (symmetric pair of
sectors: μ_f(Σ_ε ∪ −Σ_ε) ≥ ((1/C₀₀ − cos ε)/(1 − cos ε))‖f‖₁; real-coefficient half-version); C3 (bounded L¹-doubling); numerics B2, B3, C4, C5.
- Hostile audit A (bc-3bba6ed0…, `audit_hostile_A.md`, md5 aa037667603f6fdb8b7b4df95b8aaec7), finished 09:59 PT: **no fatal error.** A1 and A3
  VALID WITH FIXES (two A1 table entries rounded up; A3 needs n_j increasing); A2 (with Liu 2015 cited for Lemma 1.3), A2′ (83.697°), A4, A5,
  A6, B1, C1, C2, C3 VALID; the "at most 84.39°" claim correct; all stored optimizers reproduce. **Serious S1 (novelty only):** A1 is KNOWN in
  substance — Ortel–Smith 1988 §2 (Proc. AMS 104, pp. 500–501) contains the direct linear-moment proof with an explicit range (ε > 85.914° with
  C < 7); A1 is its sharper form. NEW AS FAR AS WE CAN TELL, all incremental: the constants of A2/A4, the threshold 83.70°, A6, B1, C2.
- Blind reconstruction A, level 1 (bc-137c2d94…, `blind_reconstruction_A.md`, md5 53b9cf1be34b330321bb177da22cc01e), finished 09:38 PT, from
  `blind_statements_A.md`: R1 (A1, both ranges), R2 (A2; g(1.14) = 5.0542274…, best over α 5.0542263), R3 (A4 with a STRONGER constant: C₀ <
  5.0543 from the exact kernel norm, interval-certified; a simpler route gives 5.358), R4 (threshold arccos(1/(2C−1)) = 83.69699993° for
  C = 5.0543; δ(π/2) ≥ 0.098927), R5 (C2), R6 (C3 and C1, by compactness) — all **proved**, no extra hypothesis.

## Coordinator's verdict (10:00 PT)
**VERIFIED (hostile audit + blind reconstruction), with the fixes of `audit_hostile_A.md`:** the explicit bounds **C₀₀ < 5.0543 and C₀ < 5.0543**
(blind's sharper C₀; constructor's 5.6114 also valid) for the Bergman-space constants ‖f‖₁ ≤ C‖Re f‖₁, and hence, by the Ortel–Smith
linear-moment argument in its sharp form (A1, credited to Ortel–Smith 1988 §2), **the angular-mass inequality without univalence holds with an
explicit δ(ε) for every sector of half-angle ε > 83.70°** (previously explicit: 85.91°; δ(π/2) ≥ 0.0989); the symmetric two-sector bound (C2,
nontrivial for ε > 78.59°); linear-moment arguments cannot reach ε ≤ 30° (A6); bounded-doubling and polynomial classes (C1, C3; routine). New as far
as we can tell but **incremental**. **N062: PARTIAL (modest; incremental).** Open: the question for small sectors; the missing step is the
half-plane lemma. Paper: a short note `paper/bergman-angular-mass/`.
