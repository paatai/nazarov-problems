# Blind reconstruction A — statements-only brief (target `riesz-sphere`, problem N047)

Curated by Paata Ivanisvili.

You are a BLIND RECONSTRUCTOR. Prove or refute the claims below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheet `problems/N047-*/problem.tex`;
- the verified material on the same problem:
  - `paper/riesz-max-principle/main.tex` and `main.pdf`: the kernel identities (I0)–(I2), Lemma "moments", the in-plane
    maximum principle, Theorems C, D and E, and Lemma "thickening";
  - `targets/riesz-max-principle/` (its constructor reports, audits and `AUDIT.md`);
- the literature, for example:
  - Eiderman–Nazarov–Volberg, arXiv:1109.2260 (ENV14);
  - Eiderman–Nazarov, arXiv:1701.04500 (EN18);
  - Brauchart–Dragnev–Saff, Potential Anal. 41 (2014);
  - Caffarelli–Silvestre (2007).

**Forbidden:**
- every other file in `targets/riesz-sphere/` (constructor reports, audits, code);
- `targets/SIXTH_PASS_CANDIDATES.md`.

Write only `targets/riesz-sphere/blind_reconstruction_A.md` and code in `targets/riesz-sphere/code_blind_A/`.

## Notation
- For a finite positive Borel measure ν on ℝ^n and 0 < s < n:
  - R^sν(x) = ∫(y − x)|y − x|^{−s−1} dν(y);
  - U_ν(x) = ∫|x − y|^{1−s} dν(y);
  - θ_ν = sup_{x∈ℝ^n, r>0} ν(B(x,r))/r^s.
- ρ_m(s) = Γ((m−s)/2)Γ((m+1)/2)/(Γ(m/2)Γ((m+1−s)/2)) for m ≥ 1 and 0 < s < m. It is the sharp planar constant of the sheet's item (A),
  and ρ_m(s) → ∞ as s ↑ m.
- **Sphere class 𝒮(m,d).** Let m ≥ 2 and d ≥ m+1. A round m-sphere S ⊂ ℝ^d is an m-dimensional round sphere in an (m+1)-dimensional
  affine subspace, and σ is its surface measure. The class consists of the measures μ = fσ with f ≥ 0 continuous on S and f ≢ 0.
- Λ(μ) = sup_{supp μ}|R^sμ|.
- C_sph(m,d,s) = sup over μ ∈ 𝒮(m,d) of sup_{ℝ^d}|R^sμ|/Λ(μ), with values in [1, ∞].
- C*(n,s) is the best constant of the problem in ℝ^n, for μ = ρ dm_n with ρ ≥ 0 continuous and compactly supported (sheet).

## Claims
**B1 (the main claim: the maximum principle on round spheres).** Let m ≥ 2, d ≥ m+1, m−1 ≤ s < m and s > 1. Then:
- 0 < Λ(μ) < ∞ for every μ ∈ 𝒮(m,d);
- θ_μ ≤ C(m,s)Λ(μ);
- C_sph(m,d,s) < ∞.

Moreover, C_sph(m,d,s) = O((m − s)^{−1}) as s ↑ m, for fixed m and d. The target case is m = 2, d = 3, 1 < s < 2: round spheres in ℝ³.

**B2 (all of (0,2) in ℝ³).** C_sph(2,3,s) < ∞ for every 0 < s < 2. More generally, C_sph(m,d,s) < ∞ for 0 < s < 1 and for
m−1 ≤ s < m with s > 1.
- Allowed inputs: the sheet's verified item (D) for s = 1, and Theorem 2.3 of EN18 for 0 < s < 1.
- EN18 concerns absolutely continuous measures; check the transfer to μ = fσ.

**B3 (on the sphere itself).** Under the hypotheses of B1:
- sup_S|R^sμ| ≤ √3·Λ(μ);
- sup_S U_μ = sup_{supp μ} U_μ.

**B4 (an in-plane maximum principle without compact support).** Let m ≥ 2, m−1 ≤ s < m and s > 1. Let ν ≠ 0 be a finite
positive Borel measure on ℝ^m with ν(B(x,r)) ≤ A r^β for all x and r > 0, for some A < ∞ and β > s. No compact support is
assumed.
- Then sup_{ℝ^m} e·R^sν ≤ max{0, sup_{supp ν} e·R^sν} for every unit vector e ∈ ℝ^m.
- Hence sup_{ℝ^m}|R^sν| = sup_{supp ν}|R^sν|.
- The verified paper proves this for ν = f dz with f ∈ C_c(ℝ^m) real.

**B5 (a growth lemma).** Let m ≥ 2 and 1 < s < m. Let ν be a finite positive Borel measure on ℝ^m with ν(B(x,r)) ≤ A r^β for
some β > s, and put L = sup_{ℝ^m}|R^sν|.
- Then L < ∞, and ν(B̄(ξ,r)) ≤ c(m,s)·L·r^s for all ξ ∈ ℝ^m and r > 0.
- Here c(m,s) depends only on m and s, and c(m,s) = O(ρ_m(s)) as s ↑ m.

**B6 (sharpness of the order).** For 1 < s < m, C_sph(m,d,s) ≥ (1 + ρ_m(s)²)^{1/2}. With B1, this gives
C_sph(m,d,s) ≍ (m − s)^{−1} as s ↑ m.
- The sheet's item (C) proves the corresponding bound for C*(d,s), with a different measure class.
- Decide B6 for the sphere class itself. If you can prove only C_sph(m,d,s) ≥ ρ_m(s) − o(1), or a bound of order
  (m − s)^{−1}, say so.

**B7 (a reduction).** Let m ≥ 3 and 1 < s < m−1. If C*(m,s) < ∞, then C_sph(m,d,s) < ∞ for every d > m.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT
  RECONSTRUCTED (with the precise missing step).
- Constants are not to be chased. Only the order in s as s ↑ m matters, for B1, B5 and B6.
- For every imported result, state it with its exact hypotheses and check them.
- A short literature check: is B1 (or B3) already known for vector Riesz transforms of measures on spheres?
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
