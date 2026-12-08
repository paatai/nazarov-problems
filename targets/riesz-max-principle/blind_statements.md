# Blind reconstruction — statements only (target riesz-max-principle, problem N047)

Allowed reading: `NOTE.md` §§1–5 (source, precise statement, known results, case split, false routes — NOT §6, the claim ledger), the source papers
cited there (download to /tmp only), and published literature with precise references. Forbidden: `constructor_A.md`, `code_A/`, NOTE §6, every audit file,
`AUDIT.md`.

Notation (as in NOTE §2). d ≥ 2, 0 < s < d, K_s(x) = x/|x|^{s+1}, R^sμ(x) = ∫ K_s(y − x) dμ(y). 𝒜_d = {ρ dm_d : ρ ≥ 0 continuous, compactly supported,
ρ ≢ 0}. MP(d,s): sup_{ℝ^d}|R^sμ| ≤ C sup_{supp μ}|R^sμ| for all μ ∈ 𝒜_d; C*(d,s) ∈ [1, ∞] the best constant. θ_μ = sup_{x, r} μ(B(x,r))/r^s. For an affine
m-plane L and f ≥ 0 continuous with compact support on L, μ = f dH^m|_L ("planar measures"; R^sμ is continuous on ℝ^d when s < m).
ρ_m(s) := Γ((m−s)/2) Γ((m+1)/2) / (Γ(m/2) Γ((m+1−s)/2)) for m ≥ 1 and 0 < s < m (so ρ_2(1) = π/2 and ρ_1(s) = Γ((1−s)/2)/(√π Γ(1−s/2))).

## Claims to reconstruct (prove or refute each, with your own proof)

**R1 (sharp planar constant).** Let 2 ≤ m < d and m − 1 ≤ s < m. For every planar measure μ on an m-plane, sup_{ℝ^d}|R^sμ| ≤ ρ_m(s) sup_{supp μ}|R^sμ|,
and the constant ρ_m(s) is best possible for planar measures (approached by a sequence of planar measures). In ℝ³ the planar constant is exactly ρ_2(s) for
s ∈ [1, 2), equal to π/2 at s = 1.

**R2 (lower bounds and blow-up).** (a) For d ≥ 3, 2 ≤ m ≤ d − 1 and 1 ≤ s < m: C*(d,s) ≥ ρ_m(s). (b) For d ≥ 2 and 0 < s < 1: C*(d,s) ≥ ρ_1(s), and
ρ_1(s) ~ 2/(π(1 − s)) → ∞ as s ↑ 1; hence the constant of Eiderman–Nazarov (0 < s < 1) cannot be bounded uniformly near s = 1. (c) Consequently
C*(d,s) → ∞ as s ↑ m for every integer m with 1 ≤ m ≤ d − 1, in particular as s ↑ d − 1 (whereas C*(d,s) = 1 for d − 1 ≤ s < d).

**R3 (curvature boost).** In the ranges of R2: C*(d,s) ≥ (1 + ρ_m(s)²)^{1/2}. In particular C*(3,1) ≥ (1 + π²/4)^{1/2} ≈ 1.8621. (Hint allowed: superpose a
uniform measure on a round m-sphere and a rescaled planar profile at one pole.)

**R4 (s = 1 on spheres in ℝ³).** For μ = f dσ on a round sphere S ⊂ ℝ³ (f ≥ 0 continuous, not ≡ 0) and s = 1: the normal component of R^1μ on S is constant
(= −μ(ℝ³)/(2 · radius) with the sign convention above); sup_S |R^1μ| = sup_{supp μ}|R^1μ|; and sup_{ℝ³}|R^1μ| ≤ C sup_{supp μ}|R^1μ| with an absolute constant C
(the claim is C ≤ 2121).

**R5 (equivalence with the density form).** For 0 < s < d − 1: (V3) sup_{ℝ^d}|R^sμ| ≤ sup_{supp μ}|R^sμ| + C_1(d,s) θ_μ for μ ∈ 𝒜_d, and MP(d,s) holds iff
there is C′ with θ_μ ≤ C′ sup_{supp μ}|R^sμ| for all μ ∈ 𝒜_d.

**R6 (s = 1, any d).** For μ ∈ 𝒜_d: ∫ |R^1μ|² dμ = c²(μ)/6, where c²(μ) is the total Menger curvature (untruncated identity). State whether this is known.

## Output
Write `targets/riesz-max-principle/blind_reconstruction.md`: a status line, a verdict table (VALID / VALID WITH FIXES / INVALID / INCONCLUSIVE per claim, with
the key idea), then complete proofs or counterexamples. Code (if any) in `code_blind/` (single-threaded, < 1 MB). Numerics are evidence only.
