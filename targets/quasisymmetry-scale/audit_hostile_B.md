STATUS: IN PROGRESS (2026-12-08 12:25 UTC) — hostile audit B (with literature check) of `constructor_B.md` v2 (2026-12-08 11:35 UTC) and `code_B/`. Sections 2.1–2.4 drafted; numerics running; literature pending.

# Hostile audit B — target quasisymmetry-scale, N083 / P034-Q3 (second pass)

## 2. Detailed checks (draft)

### 2.1 Lemma 1.1 (Mehler–Heine for F_{n,j}) — VALID
- (−n)_k(n+1)_k = ∏_{i<k}(n−i)(n+1+i) and (n−i)(n+1+i) = λ_n − i(i+1) ∈ [0, λ_n] for i ≤ n (the product vanishes for k > n): majorant
  |a_k| ≤ (λ_nξ)^k/(k!(1+j)_k) ≤ (c²/2)^k/(k!)², since λ_n sin²(y/2n) ≤ (1+1/n)y²/4 ≤ c²/2. Termwise limits and dominated convergence: correct.
- d/dy(y^{−j}J_j) = −y^{−j}J_{j+1} (DLMF 10.6.6) and j_{j,1} < j_{j+1,1} (interlacing): Λ_j decreases on [0, j_{j,1}]. Correct.
- Numerics (`code_auditB/lemma_checks.py mh`): max_{[0,c]}|F_{n,j}(sin²(y/2n)) − Λ_j(y)| ≈ 0.5/n for j = 0..4, c = j_{j,1} − 0.01.

### 2.2 Lemma 1.2 (erf bounds) — VALID
(i) contour [Z, Z+∞) is legitimate (on [T, T+Z], Re u² ≥ T² − |Z|² when Re Z > 0); ∫₀^∞e^{−2t ReZ−t²}dt ≤ min(1/(2ReZ), √π/2). (ii), (iii) correct.
Random tests: ratios ≤ 0.9989 and 0.9976; (iii) = 0.25 to 40 digits.

### 2.3 Lemma 2.1 (the jump function S) — VALID, one presentational fix (F3)
- Identities: Z² = −2A²(cosh ζ − 1), Re Z = 2A cosh(x/2) sin(y/2), Re Z² = 2A²(1 − cosh x cos y), s(ζ̄) = −conj s(ζ), s odd, s(iy) = erf(2A sin(y/2)): checked.
- ∂̄ bookkeeping: ∂_{w̄}h(Im w) = (i/2)h′(Im w); χs + (1−χ)sgn = sgn + χ(s − sgn) is smooth (1 − χ = 0 near ℝ) and its ∂̄ is (i/2)χ′(s − sgn) = g;
  ∂̄(1/(πζ)) = δ. So ∂̄S = 0 in 𝒟′ and S is entire (Weyl). Correct (g is C^∞, bounded, integrable; the convolution identity follows by Fubini).
- Symmetry: χ even ⇒ χ′ odd ⇒ g(w̄) = −conj g(w) ⇒ v(ζ̄) = −conj v(ζ) ⇒ S(ζ̄) = −conj S(ζ) ⇒ S_j ∈ iℝ. Correct.
- **Gap (F3, presentational):** §4 uses "S odd" (in the proof that S_k(ζ̄) = −conj S_k(ζ)), but Lemma 2.1 does not state or prove it. It is true:
  s odd and χ(Im(−w)) = χ(Im w) ⇒ g(−w) = g(w) ⇒ v(−ζ) = −v(ζ) (substitute w ↦ −w) ⇒ S odd. Add one line.
- Constants (recomputed, `lemma_checks.py const`): 1/(2√(3π)) = 0.16287; ‖g‖₁ coefficient 1.71007; ‖wg‖_∞ 0.78100; ‖wg‖₁ 8.52755 (A ≥ 1 used to
  absorb 2/A³ ≤ 2/A²); 2·0.163 + 1.71/π = 0.87031 ≤ 0.88; (1.71+8.6)/π + 2·0.79 = 4.8618 ≤ 4.9; max u/cosh u = 0.662743 (u = 1.19968);
  (S1) coefficient (1.32549 + 4π/3)/√(2π) = **2.199878 ≤ 2.2** (margin 1.2·10⁻⁴, but correct). On L: cos y ≤ −1/2, sin(|y|/2) ≥ √3/2; on
  [π/2, 4π/3]: cos y ≤ 0, sin(y/2) ≥ sin(π/4). An explicit even C^∞ χ (exp(−1/t) gluing) has max|χ′| = 0.955 ≤ 1 (the text's justification
  "transition length 2π/3 > 2" is odd — length > 1 suffices — but harmless).
- (S1) case split (y ≥ 4π/3: S − 1 = −v; π/2 ≤ y ≤ 4π/3: S − 1 = χ(s−1) − v), (S2) (sin(y/2) ≥ y/π on [0, π], erfc decreasing, symmetry for σ = −1),
  (S3) (|sinh(ζ/2)|² = sinh²(x/2) + sin²(y/2) ≤ cosh²(x/2)), (S4) (Cauchy on r_j = log j − log log j − log(4kA²); both "large j" conditions hold
  eventually): all correct.
- **Independent construction of S** (`code_auditB/jump_S.py`, explicit χ, v by midpoint quadrature with a Gaussian subtraction at the
  singularity; quadrature error ≤ 10⁻⁸): S is entire to quadrature accuracy (mean-value defect on circles crossing the gluing layer
  ≤ 8·10⁻⁸ for A = 1, ≤ 7·10⁻¹⁰ for A = 1.5, whereas the unglued χs + (1−χ)sgn has defect 3·10⁻⁴–9·10⁻⁴ resp. 2·10⁻⁶–3·10⁻⁶);
  S odd and S(ζ̄) = −conj S(ζ) to 10⁻¹⁸; max|v| = 1.5·10⁻³ (A=1; bound 4.4·10⁻²), 6.8·10⁻⁶ (A=1.5; bound 6.9·10⁻⁴);
  max|ζv| = 5.1·10⁻³ (bound 0.244), 2.3·10⁻⁵ (bound 3.8·10⁻³); (S1): max |ζ||S − sgn Im ζ| over |Im ζ| ∈ [π/2, 3π], |x| ≤ 15 is
  0.137·η_A (A = 1) and 0.211·η_A (A = 1.5), attained on |Im ζ| = π/2; (S2): ratio ≤ 0.957 (A=1), 0.9993 (A=1.5; tight only at y = 0,
  where both sides are ≈ 1 — the bound is trivially sharp there because S(0) = 0).

### 2.4 Obstructions — first findings
- **Lemma 5.2 and Proposition 5.3 are false as stated (hypothesis n > c/π too weak); fix F1.** The proof squares the bound a ≥ 1 − r²/6,
  which needs 1 − c²/(6n²) > 0, i.e. n > c/√6. Counterexamples for c/n ∈ (√6, π): (a) n = 2, c = 6, U/n = {2.9 < r < 3, |φ| < d}:
  λ₁^D(U_n) ≥ (π/2d)²/sin²2.9 (Wirtinger in φ) while n²λ^flat(U)(1 − c²/6n²)^{−2} ≤ 4[(π/0.1)² + (π/2d)²/2.9²]; for d = 0.01 this is
  4.3·10⁵ > 1.6·10⁴. (b) Proposition 5.3 with n = 2, c = 6, one diameter (α = π), w = 6.06: the hypothesis holds for every f ∈ ℋ₂∖{0}
  (all of D(0,6) lies within 6 < w of the diameter), the conclusion reads 6 ≤ 6.06 + 3.8317/(1 − 1.5) = −1.60. With "n > c/√6" (or
  simply n ≥ c) both proofs are correct. No application is affected (all use n → ∞ with c fixed).
