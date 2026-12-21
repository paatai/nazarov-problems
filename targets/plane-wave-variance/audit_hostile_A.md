# Hostile audit A — target `plane-wave-variance` (problem N225, Q2, random plane wave)

Curated by Paata Ivanisvili

Role: hostile auditor (with literature duty). Version audited: `constructor_A.md`, md5 3c7a8e4f78d6eb139786c589bd40e67b
(573 lines), and `code_A/` (check_constants.py, check_constants.out). Sources re-read for comparison: the verified N087 proof
(`targets/nodal-concentration/constructor_A.md`, `audit_hostile.md`, `AUDIT.md`). `blind_reconstruction_A.md` was NOT read.
Executable checks: `code_audit_A/` (run with `OMP_NUM_THREADS ≤ 2 nice -n 10`, at most 2 cores).

**Bottom line.** Theorem C′: **VALID WITH FIXES** (one minor measurability/wording fix, M1; no mathematical step fails).
Corollary V: **VALID** (given Theorem C′; no fix). Novelty: new as far as my independent search can tell (§8). Details §11.

## 0. Status log
- 2026-12-20 23:36 PT — audit started; protocol, constructor_A.md, code_A/, N087 constructor/audit read.
- 2026-12-20 23:40 PT — file created (skeleton). Line-by-line audit in progress.
- 2026-12-20 23:46 PT — §6 (framework, Lemmas P1–P6, net), §7 (Lemmas 2, G, 3′, B, 4′) checked; literature readings of Priya
  and BMM verified in the arXiv TeX (downloaded to /tmp only). Findings so far in §1–§3 below.
- 2026-12-20 23:57 PT — `code_audit_A/check_framework.py`, `check_arith.py` complete, both ALL OK (outputs `.out`).
- 2026-12-21 00:05 PT — §3 written; independent literature search done (§8).
- 2026-12-21 00:09 PT — `code_audit_A/mc_nodal.py` (Monte Carlo of N(R), R ≤ 80) done, ALL OK.
- 2026-12-21 00:14 PT — §4–§7 and §9–§12 written; file reordered (no content removed).
- 2026-12-21 00:16 PT — final pass (protocol naming rule checked). Audit complete.

Map from the task's checklist to this file: item 1 (framework, measurability) §2; items 2–3 (P4 uses, Lemma G, Lemma 3′) §3;
item 4 (Lemma B, stability, F_−, final bound, small ε) §3, §6; item 5 (Prop. 5′) §4; item 6 (Lemmas 7′–10′, Prop. 11′) §5;
item 7 (Corollary V) §7; item 8 (literature) §1, §8; code §9.

## 1. Literature readings of the constructor (verified in the arXiv TeX sources, /tmp only)
- **Priya, arXiv:2012.10302 (v1, TeX `18Dec_Paper1_final.tex`).** Theorem `thmrpw` (TeX l. 371–377): for F_ν stationary with
  spectral measure ν on S¹ without atoms, P(|N_R(F_ν)/(πR²) − c_NS(ν)| > ε) ≤ A exp(−a_ν ε^{16}/ω_ν(1/R)) for every ε > 0,
  R > 0. For the RPW the TeX states it explicitly (l. 470–472): ≤ A e^{−aε^{16}R}. Internally ε^{15.625} (l. 1229–1233,
  concentration around the median). Theorem `thmlowerbound` (l. 385–390): P(N_R/(πR²) ≤ κ) ≥ e^{−C_κR}, so rate R is sharp.
  Priya's §2.2 (l. 446–455) is the J_n(r)cos nθ example (nodal length ≥ 2nR in B(R)). **The constructor's reading is
  correct.** Integrating ε^{16} gives Var ≲ R^{4−1/8}, and BMM state this is the previous best bound (next item).
- **BMM, arXiv:2303.07823 (v2 TeX `BMM_VarianceFormula.tex`).** Theorem "Variance upper bound" (l. 422 ff.) and the
  following corollary, item (2) (l. 438–446): for the monochromatic random wave, Var[N_⋆(R)] ≤ cR^{(3d+1)/2}. Remark
  (l. 457): "for the nodal set of the RPW the attained bound cR^{7/2} improves the previously best-known bound cR^{4−1/8}
  [pri20] (and moreover is valid at all levels)", and the bound is "not necessarily [of the correct order] in the oscillating
  case due to the fact that we have K̃ ≈ |K| instead of K". l. 298: they expect super-volume order ≍ R^{d+1} = R³ for most
  levels. **The constructor's reading is correct.** (N_⋆(R) counts components in the box Λ_R; the constructor's Remark 2
  transfers Theorem C′ to boxes; I checked that transfer, last item of §3.)
- The N225 sheet's quantity (components of Z(F) contained in the open ball B(R), covariance J_0(2π|u|)) is the constructor's
  N(R) after the dilation x ↦ 2πx. Consistency: BMM22's Var ≥ cR³ at levels ℓ ≠ 0 does not conflict with R^{10/3+γ}
  (10/3 > 3); a level-ℓ Gaussian fluctuation of size R^{3/2} gives tails ≈ exp(−cε²R), which is below exp(−cε^{3+γ}R).

## 2. Gaussian framework (§6.1–§6.2) — VALID (one wording fix, M1)
Checked line by line:
- (FB1) Neumann/Graf: J_0(|x−y|) = Σ_{k∈ℤ}J_k(r)J_k(r′)e^{ik(θ−θ′)} = J_0J_0 + 2Σ_{k≥1}J_kJ_k(cos kθ cos kθ′ + sin kθ sin kθ′)
  = Σ_j e_j(x)e_j(y). Correct (J_{−k} = (−1)^kJ_k). Numerically re-checked (code_audit_A/check_framework.py).
- (FB2) Jacobi–Anger e^{ix·λ(ψ)} = Σ_k i^kJ_k(r)e^{ik(ψ−θ)} gives E[e^{imψ}](x) = i^mJ_m(r)e^{imθ} for all m ∈ ℤ, hence
  e_{k,c} = E[i^{−k}√2 cos kψ], e_{k,s} = E[i^{−k}√2 sin kψ]. The φ_j are orthonormal in complex L²(σ); for real a ∈ ℓ²,
  φ_a := Σa_jφ_j is complex-valued but ‖φ_a‖ = ‖a‖ and h_a = Eφ_a is real. Also ‖Σ_{j>J}a_je_j‖_∞ ≤ ‖Σ_{j>J}a_jφ_j‖ → 0, so
  the series for h_a converges uniformly on ℝ². Correct.
- (FB3) For x ∈ ℂ², |x| ≤ T: |x·λ(ψ)| ≤ T (Cauchy–Schwarz; the stated √2T is weaker, harmless); (x·λ)^q is a
  trigonometric polynomial of degree q, orthogonal to φ_j for q < k(j); |φ_j| ≤ √2. So |e_j(x)| ≤ √2(√2T)^{k(j)}e^{√2T}/k(j)!.
  Correct.
- Ω_0 is a Borel linear subspace (countable union over M of closed sets {|ζ_j| ≤ M(1+j) ∀j}), contains ℓ², full measure
  (Σ_j P(|ζ_j| > j) < ∞). For ζ ∈ Ω_0 the series converges absolutely and locally uniformly on ℂ² (factorial decay beats the
  linear growth of |ζ_j|), so u_ζ is entire, real on ℝ², Δu_ζ + u_ζ = 0 (derivatives of locally uniformly convergent holomorphic
  series). F = u_ζ under γ_∞ is centred Gaussian with covariance J_0(|x−y|) by (FB1): it is the RPW. u_{ζ+a} = u_ζ + h_a for
  a ∈ ℓ² (linearity of absolutely convergent series). ℓ²-invariance of Ω_0: Ω_0 is a linear space containing ℓ². Correct.
- (Iso): γ_∞ is a centred Radon Gaussian measure on the Fréchet space ℝ^ℕ with Cameron–Martin space ℓ². Priya's Result 3.6
  (TeX l. 665) quotes Bogachev Thm 4.3.3 with the closed unit ball U_H and a measurable A, exactly as used. The closed unit
  ball B of ℓ² is compact in ℝ^ℕ (Tychonoff + Fatou), so A + tB is the continuous image of the Borel set A × tB (analytic),
  hence universally measurable. Correct.
- (Lévy′): Φ(x + t) ≤ γ(A + tB) ≤ γ(U) ≤ 3/4 gives x ≤ 0.6745 − t; for t ≥ 1.35, x < −t/2 and Φ(−t/2) ≤ ½e^{−t²/8}; for
  t < 1.35, 2e^{−t²/8} > 1.59. Correct. (The ℓ² normalization is the right one: coefficients are N(0,1), so there is no
  (2n+1) factor as on S².)
- (GC′): A = {Ψ ≤ M} ⊂ Ω_0, γ(A) ≥ ½ (right-continuity of the distribution function), A + (s/L)B ⊂ {Ψ ≤ M + s} because Ω_0
  is ℓ²-invariant and Ψ is L-Lipschitz along ℓ². Median ≤ (2EΨ²)^{1/2} for Ψ ≥ 0 by Markov. Correct.
- Lemma P5 (Bulinskaya): (F, ∂_1F, ∂_2F): ℝ² → ℝ³ has C¹ paths and a bounded density N(0, diag(1,½,½)) at 0 (uniform in x),
  so a.s. no critical zero (Azaïs–Wschebor Prop. 6.11 hypotheses hold). |∇F|² ~ Exp(1), P(|∇F| ≤ B) = 1 − e^{−B²} ≤ B²,
  P(|F| ≤ A) ≤ (2/π)^{1/2}A ≤ A. F(x) ⊥ ∇F(x) (∇J_0(|·|)(0) = 0; jointly Gaussian and uncorrelated). Correct.
- Measurability of N(R): on Ω_0 ∖ E_sing, {N(R) ≥ k} is the trace of the preimage, under the Borel map ζ ↦ u_ζ|_{D̄(R)} ∈
  C(D̄(R)) (pointwise limit of continuous partial sums into a separable metric space), of the open set ⋃ B(u_{ζ_0}, μ(ζ_0)).
  I re-derived the choice of μ: W_Γ ⊂ r_0-neighbourhood (so (a) holds through |∇u_0| > ν) and W_Γ ⊂ D(R) (so C_Γ ⊂ D(R));
  Lemma 2 does not need regularity of the perturbed function. Correct.
- **M1 (measurability wording; minor).** Two statements are missing but true. (i) E_sing is Borel: {ζ ∈ Ω_0 : u_ζ has a
  critical zero in D̄(n)} is the preimage of a closed subset of C¹(D̄(n)) under a Borel map (closed by compactness of D̄(n));
  take the union over n. (ii) In the F_+ branch of Theorem C′, the target set "{N(R) > m_R}" must be read as
  U_+ := {ζ ∈ Ω_0 ∖ E_sing : N(R;u_ζ) > m_R} ∪ E_sing, which is Borel with γ_∞(U_+) = P(N(R) > m_R) ≤ ½. This matters
  because ζ + a may be singular: the stability claim at the regular point ζ still gives N(R; u_{ζ+a}) ≥ N(R;u_ζ) − εR²/2
  (Lemma 2 needs no regularity of f + g), but N(R;·) was only shown Borel off E_sing. In the F_− branch the target
  {N(R) < m_R} ∪ E already contains E_sing ⊂ E, so it is Borel as written. All other sets fed into (Lévy′)/(GC′) are Borel:
  E_nd (per cell, "contains an α-critical point" is a closed condition on u|_{D_i} in C¹), E_A (closed condition on u_ζ over a
  compact set), E_small, E_big (finitely many continuous functionals), U in Prop. 5′ (Fubini), F_+ ∖ E, F_−, 𝔉 = E_nd ∖ E_A.

## 3. Deterministic planar lemmas (§6.3–§7)
- **Lemma P1** — VALID. The circle mean M_x(s) = u(x)J_0(s) (radial solution bounded at 0), κ = ∫ψJ_0(|z|) ∈ [J_0(1), 1],
  κ∂^βu(x) = (−1)^{|β|}∫u(y)(∂^βψ)(y − x)dy, Cauchy–Schwarz. The proof bounds every ∂^βu, |β| ≤ 2, so |∇²u| may be read as
  the Frobenius norm (C_0 absorbs the factor), which dominates the operator norm used in the Taylor step of Prop. 5′.
- **Lemma P2** — VALID. Schur-test proof re-derived (|λ − λ′| = 2|sin(t/2)| ≥ 2|t|/π; ∫e^{−2ρ²t²/π²}dt = π^{3/2}/(√2ρ)).
  Independent exact check (`check_framework.py`): translating x_0 to 0 multiplies φ by a unimodular factor and the Fourier
  modes are orthogonal on circles, so ∫_{D(x_0,ρ)}|Eφ|² = 2πΣ_k|ĉ_k|²∫_0^ρJ_k(r)²r dr. Hence the sharp constant is
  S(ρ) := sup_k (2π/ρ)∫_0^ρJ_k²r dr. Computed from the closed form (ρ²/2)(J_k² − J_{k−1}J_{k+1}): sup_{ρ∈[0.05,1600]} S(ρ) =
  2.706 (at ρ ≈ 1.45, k = 0), S(200) = 2.003, S(1600) = 2.0002, against C_AH = 6.49. The reduction identity itself was
  checked against direct quadrature to 1e−9.
- **Lemma P3, P6** — VALID. Test function (u − δ)_+ ∈ H¹_0(Ω) gives λ_1(Ω) ≤ 1; Faber–Krahn holds for every open set of
  finite area. P6(a)–(c) and the injectivity argument re-derived (Jordan curve theorem; Γ_1 ∪ ext(Γ_1) connected, unbounded).
- **Lemma P4** — VALID. P = u·e^{x_3} is harmonic iff Δu + u = 0. Evans §2.2 Thm 7 with n = 3: C_k = (2^{4}·3·k)^k/α(3),
  so |∂^k_eP(p)| ≤ (48k/ρ)^k sup_{B(p,ρ)}|P| ≤ (48k/ρ)^k e^{ρ} sup_{D(x,ρ)}|u| (the ball B((x,0),ρ) ⊂ ℝ³ has |x_3| < ρ and
  horizontal section inside D(x,ρ)). The restriction of the entire u to the complex line x + ℂe is entire with Taylor
  coefficients ∂_e^ku(x)/k!; k^k/k! ≤ e^k and 48e|y|/ρ ≤ ½ give the factor 2. Rotation: harmonicity and the sup are rotation
  invariant (no need for u∘Q ∈ 𝒮). Numerically (`check_arith.py`): exact complex values of √2J_k(r)cos kθ (mpmath, k ≤ 15,
  ρ ∈ {1,4,16}, |y| = ρ/(96e)) give worst ratio 0.18 to the bound, with a conservative (grid) estimate of the sup.
  Both uses are inside the hypothesis |y| ≤ ρ/(96e): Lemma G (|τ| ≤ 2R ≤ 522R/(96e) = 2.0003R) and Lemma 7′ (§5).
- **(FB3) check.** Exact (60-digit) evaluation at 300 random complex points: worst ratio to √2(√2T)^ke^{√2T}/k! is 0.064.
  (A first double-precision quadrature version reported a spurious violation of size 10^{34}: the true values, e.g.
  (T/2)^{29}/29!, lie far below the roundoff of an O(1) integrand. Recorded so nobody re-runs that naive test.)
- **Net, (S_r)** — VALID. #{i : |x − z_i| < r} ≤ π(r+½)²/(π/4) = (2r+1)²; |I| ≤ (2R_+ + 1)² (the constructor's
  (2R_+ + 3)² is weaker; both are ≤ 9R² for R ≥ 83); Σ_iH^{(r)}_{h}(z_i)² = ∫h²·#{i : |y−z_i| < r}dy ≤ M_r∫_{D(R_++r)}h² ≤
  7M_r(R + 80)‖a‖² ≤ 14M_rR‖a‖² (R ≥ 80). Greedy-net test: multiplicities 4, 13, 41, 176 against 9, 25, 81, 361
  (r = 1, 2, 4, 9).
- **Lemma 2** — VALID (identical to the verified N087 Lemma 2; the plane only changes "compact S²" into "finite length ⇒
  limit exists in ℝ²", and Γ is compact because it is a bounded component). It needs no regularity of F_1 + G.
- **Lemma G** — VALID. For |w| ≤ 2R, (k, s + iτ) = (k,s) + i(0,τ) with |(k,s)| < √5R < 3R and |τ| ≤ 2R ≤ 522R/(96e)
  (= 2.0003R). Lemma P4 (ρ = 522R; D((k,s),522R) ⊂ D(525R)), then Lemma P1 on D(525R), unit discs inside D(526R):
  |G| ≤ 2C_0e^{523R} off E_grid. Jensen with G(0) = u(k,0) (vertical lines) or u(0,k) (horizontal lines), |G(0)| > e^{−2R}:
  n(R)log2 ≤ ∫_R^{2R}n(t)dt/t ≤ 525R + log(2C_0). Real zeros (k,t) ∈ D(R) have |t| < R, so they are zeros of G in
  {|w| ≤ R}. #{k ∈ ℤ : |k| < R} ≤ 2R + 1, so ≤ 4R + 2 lines. The arithmetic holds for R ≥ 26 for every C_0 ≤ 10⁴ (C_0 only
  enters through log(2C_0)), and P(E_grid) ≤ (4R+2)(2/π)^{1/2}e^{−2R} + π(526R)²e^{−2R} ≤ e^{−R} for all R ≥ 20. E_grid needs
  no Lévy-robustness: it is only used at the unperturbed point (F_+ branch) or at the perturbed point, which is then
  required to lie outside E (F_− branch).
- **Lemma 3′** — VALID. (Large) If both coordinate projections of Γ had length < L/√2 then diam Γ < L. The open interval
  (a,b) ⊂ (−R,R) (Γ is a compact subset of D(R)) contains ≥ ⌈b − a⌉ − 1 ≥ L/√2 − 1 ≥ L/4 integers (L ≥ 4). For each such
  k, the two arcs of Γ ∖ {p, q} (x_i(p) = a, x_i(q) = b) each meet {x_i = k} by the intermediate value theorem, at two
  distinct points of Γ ⊂ D(R), on a line with |k| < R: these points are counted in Z_grid. Distinct components are disjoint,
  so #{diam ≥ L} ≤ Z_grid/(L/2). (Small) d(Γ,z) < 2 and diam Γ < L give Γ ⊂ D(z, L + 2), so conv(Γ) ⊂ D(z, L+2) and P6
  applies; (L+2)² ≤ 2.25L² for L ≥ 4. (Choice) mL² = R²/L = m^{1/3}R^{4/3} with L = (R²/m)^{1/3} ≥ 4; for m > R²/64,
  m^{1/3}R^{4/3} > R²/4. All re-derived and checked in `check_arith.py`.
- **Lemma B** — VALID. N(R) − N(R−1) counts Γ ⊂ D(R) with Γ ⊄ D(R−1). Large: Lemma 3′ with L = √R ≥ 4. Small: Γ has a
  point x_Γ with |x_Γ| ≥ R − 1 and Γ ⊂ D(x_Γ, L), so ins(Γ) ⊂ conv(Γ) ⊂ {R − 1 − L < |x| < R}, area π(L+1)(2R − L − 1) ≤
  4πR^{3/2}; P6 for the open (non-convex) annulus counts Γ with ins(Γ) ⊂ G, which is what is needed.
- **Lemma 4′** — VALID (y ∈ D̄(z_i,1) ⇒ D(y,1) ⊂ D(z_i,2); (S_2)).
- **Remark 2 (boxes)** — I checked the listed changes: P6 (Λ_R convex), Lemma G (points (k,t) ∈ Λ_R have |t| < R; the
  Jensen disc is unchanged), Lemma B (Λ_R ∖ Λ_{R−1−L} has area ≤ 8R(L+1); a point of Γ outside Λ_{R−1} has a coordinate
  ≥ R − 1 in absolute value, so Γ ⊂ D(x_Γ, L) stays in the layer), W_Γ ⊂ Λ_R for Γ ⊂ Λ_{R−1} (Euclidean distance dominates
  the sup-distance). Correct; so Corollary V also holds for BMM's box count N_⋆(R) at level 0.

## 4. Proposition 5′ (exceptional set E_nd) — VALID
- **Step 1.** Lipschitz constant: ‖H^{(2)}_h‖²_{L²(D(R_++3))} = ∫h(y)²|{x ∈ D(R_++3) : |x−y| < 2}|dy ≤ 4π∫_{D(R_++5)}h² ≤
  4π·7(R+45)‖a‖² ≤ 56πR‖a‖² (R ≥ 45). Lower bound on E_A: the y_j are ≥ 2 apart, the D(y_j,1) are disjoint inside D(R_++3),
  and D(x,2) ⊃ D(y_j,1) for x ∈ D(y_j,1), so Ψ ≥ (K_2/2)(πδ′)^{1/2}R. Upper bound on the median: H = H^{(2)}_F(0) has
  Lipschitz constant √14 (Lemma P2 with ρ = 2), EH² = 4π, median ≤ √(8π) = m_2, so E(H−s)_+² ≤ 28e^{−(s−m_2)²/28}
  (s ≥ m_2); K_2/2 = m_2 + √(28 log(36/δ′)) gives δ′/36; EΨ² = π(R+43)²E(H − K_2/2)_+² ≤ 4πR²·28δ′/36 (R ≥ 43);
  median Ψ ≤ (56πδ′/9)^{1/2}R ≤ (K_2/4)(πδ′)^{1/2}R iff K_2 ≥ 4(56/9)^{1/2} = 9.978, and K_2 ≥ 2m_2 = 10.03. **Tight but
  correct** (checked over δ ∈ [1e−12, ½]). (GC′) with s = (K_2/4)(πδ′)^{1/2}R: exponent K_2²δ′R/1792 ≥ 100.5·δR/(1444·1792)
  = δR/25748 ≥ δR/26000. Correct.
- **Step 2.** Greedy choice with centres ≥ 9 apart discards ≤ M_9 = 361 cells per choice: ≥ c_2δR² α-critical points,
  pairwise ≥ 7 apart, in D̄(R_++1); maximizers y_j ≥ 5 apart in D̄(R_++2), so ζ ∉ E_A gives |J_1| < δ′R² = c_2δR²/4. Correct.
- **Step 3.** D(x_j,2) disjoint in D(R_++3): Σ_jH^{(2)}_h(x_j)² ≤ 14R‖a‖²; |J_2| ≤ 14Rτ²/η_0² = c_2δR²/4 exactly; for j ∉ J_2,
  |h|, |∇h| ≤ C_0H^{(2)}_h(x_j) < η on D̄(x_j,1); |J_3| ≥ c_2δR² − c_2δR²/4 − c_2δR²/4 = c_2δR²/2. Correct.
- **Step 4.** Taylor on [x_j, y] with |∇²u| < K on D̄(x_j,1) ⊃ D̄(x_j,γ): |u| ≤ α + αγ + Kγ²/2, |∇u| ≤ α + Kγ. Correct.
- **Step 5.** U is Borel ((x,ζ) ↦ (u_ζ(x), ∇u_ζ(x)) is jointly Borel; Fubini). Markov + Fubini + stationarity + independence of
  F(0) and ∇F(0): P(U) ≤ π(R+42)²·A·B²/(c_2πδγ²R²/2) ≤ 8AB²/(c_2δγ²) (R ≥ 42). Arithmetic: 2α_* = λ²/K ≤ λ/K iff λ ≤ 1
  (true: c_2δ/(128K) ≤ 1); Kγ = λ, so B ≤ 2λ; Kγ²/2 = λ²/(2K) = α_* exactly, so A ≤ 4α_* = c_2δ/(64K²); AB² ≤ c_2δγ²/16 and
  P(U) ≤ ½. (The actual values give P(U) bound ≤ 0.094 over the whole parameter range; `check_arith.py`.) 𝔉 + τB ⊂ U is
  shown directly from Steps 2–4 (ζ + a ∈ Ω_0, u_{ζ+a} = u_ζ + h_a), so N087's audit fix F1 (Lévy radius) is indeed not
  needed. τ² = c_2³δ³R/(56·256²·C_0⁶K_2⁴) ≍ δ³R/log²(e/δ). Monotonicity E_nd(α,δ) ⊂ E_nd(α_*,δ) for α < α_*. Correct.

## 5. Lemma J, Lemmas 7′–10′, Proposition 11′ — VALID
- **Lemma J** — VALID (N087's verified lemma; s = 1/100, r_J = 1 − e^{−0.02}, k = ⌈16π/r_J⌉ + 1 = 2540, arcs 2π/k ≤ r_J/8).
- **Lemma 7′** — VALID. (i) ≤ πr²/A_0 ≤ 9/j_{0,1}² = 1.556 < 2 components inside D(z,r). (ii) every other component meeting
  D(z,2) ⊂ D(z,r) is connected and not inside D(z,r), so it meets ∂D(z,r); distinct components give distinct points: ≤ Z_r
  (finite since G ≢ 0 on |w| = 1). This also covers unbounded components. (iii) Re-derived: cos(φ_1+iφ_2) =
  cos φ_1 cosh φ_2 − i sin φ_1 sinh φ_2 etc. give x = z + r cosh φ_2 e(φ_1), y = r sinh φ_2 e(φ_1 + π/2); |x − z| ≤
  3 cosh 0.02 = 3.0006, |y| ≤ 3 sinh 0.02 = 0.06000 < 16/(96e) = 0.06131; D(x,16) ⊂ D(z,19.001) ⊂ D(z,20). |w| = e^{−φ_2}
  maps |φ_2| < 2s onto 𝒜. Lemma J with M = 2e^{16}sup_{D(z,20)}|u| ≥ 2e^{16}m_r. Constants C_10, C_11 correct.
- **Lemma 8′** — VALID. Positive definiteness proof re-derived: x·λ(ψ_0 + it) = (x·λ(ψ_0))cosh t + i(x·λ(ψ_0 + π/2))sinh t,
  |e^{ix_j·λ}| = e^{−b_j sinh t}, ψ_0 chosen with distinct b_j (finitely many exclusions), smallest b_j dominates as t → ∞,
  induction. The density bound (2π)^{−m/2}(det Σ)^{−1/2} gives C_m^{sb} = (2/π)^{m/2}(det Σ)^{−1/2}. 60-digit Gram
  determinants (points on the circle of radius 5/2): all positive definite for m ≤ 20, 24, 30; det = 0.5305 (m = 3), 0.0266
  (6), 0.0128 (7), 2.8e−6 (10), 1.7e−11 (12), 3.5e−30 (16), 1.4e−61 (20), 1.7e−205 (30); C_m^{sb} = 0.70, 1.58, 1.82, 62,
  1.6e4, 1.4e13, 2.9e28, 2.7e99. Exact Gaussian orthant probabilities (scipy CDF) at m = 3, 6 and η ∈ {0.05, 0.1, 0.3} are
  below C_m^{sb}η^m (ratio → 1 as η → 0, as it must: the density is maximal at 0).
- **Lemma 9′** — VALID. |h| ≤ C_0H^{(4)}_h(z_i) on D̄(z_i,3); (S_4) gives #{bad shifts} ≤ θ′R²/2 exactly; s_A(u+h) ≤ s_A(u) +
  max_{annulus}|h| ≤ 2η; P(U) ≤ 9R²·C_m^{sb}(2η)^m·2/(θ′R²) = ½ exactly (since (2η)^m = θ′/(36C_m^{sb})); τ_s²/8 = c′θ′η²R.
- **Lemma 10′** — VALID. H^{(22)}_u ≥ H^{(21)}_u(z_i) ≥ K_3 on D(z_i,1); multiplicity M_1 = 9; Lipschitz (6776πR)^{1/2}
  (484·7(R+63) ≤ 6776R for R ≥ 63); median bound needs 4ℓ_22/√30 ≤ K_3/12: 9.063 ≤ 2m_22/12 = 9.191. c_10 correct.
- **Proposition 11′** — VALID. |Bad| < 2θ³R²; for i ∈ S ∖ Bad, Lemma 7′ on the circle where s_A is attained, with
  sup_{D̄(z_i,20)}|u| < C_0K_3(θ³) and m_r > η_m(θ³): k_0 = C_10 + C_11 log(C_0K_3/η_m) ≤ C′_m log(e/θ) (K_3 ≍ log^{1/2},
  log(1/η_m) ≍ (3/m)log(1/θ)); components near S ∩ Bad by Lemma 3′ (needs ζ ∉ E_sing ∪ E_grid ⊂ E_ML): ≤ 2^{1/3}C_7θR².
  Probability: θ³η_m(θ³)² = ¼(36C_m^{sb})^{−2/m}θ^{3+6/m}. Correct.

## 6. Theorem C′ — VALID WITH FIXES (fix M1 only)
- **Parameters.** log(e/θ) = log(e/ε) + log A + log log(e/ε) ≤ (2 + log A)log(e/ε), so C_m^{ML}θ log(e/θ) ≤
  C_m^{ML}(2 + log A)ε/A ≤ ε/4 for A = A(m) large (e.g. A = 389 if C^{ML} = 10; `check_arith.py`).
- **Stability claim.** |B_f| < δR² = θR²/2 off E_nd(α,δ); |B_g| ≤ 14M_2C_0²Rρ²/α² = θR²/2 exactly (Lemma 4′); |B| < θR², so
  Prop. 11′ applies with S = B. Γ ⊂ D(R−1) compact ⇒ W_Γ = {d(·,Γ) < 1} ⊂ D(R). Every x ∈ W_Γ lies in a cell D_i (cells cover
  D̄(R_+) ⊃ D(R)) with |z_i − Γ| ≤ |z_i − x| + d(x,Γ) < 2, so i ∉ B: x is not α-critical for f and |g(x)| < α; finitely many
  cells cover W_Γ (compactness of W̄_Γ), so sup_{W_Γ}|g| < α. Lemma 2 with μ = ν = α (W_Γ = {d < μ/ν}) gives distinct
  bounded components C_Γ ⊂ W_Γ ⊂ D(R) of Z(f+g), all counted by N(R; f+g). Then N(R;f+g) ≥ N(R−1;f) − C_m^{ML}θ log(e/θ)R²
  ≥ N(R;f) − C_BR^{3/2} − εR²/4 ≥ N(R;f) − εR²/2 (Lemma B, ε ≥ ε_R = 4C_BR^{−1/2}). Correct.
- **F_+ branch.** (F_+ ∖ E) + ρB ⊂ U_+ (M1(ii)), γ_∞(U_+) ≤ ½ ≤ ¾, so P(F_+ ∖ E) ≤ 2e^{−ρ²/8}. Correct after M1.
- **F_− branch.** For ζ ∈ F_−, ‖a‖ ≤ ρ, ζ + a ∉ E: the claim at the base point ζ + a (regular, outside E) with shift −a gives
  N(R;u_ζ) ≥ N(R;u_{ζ+a}) − εR²/2, i.e. N(R;u_{ζ+a}) < m_R − εR²/2 < m_R. So F_− + ρB ⊂ {N(R) < m_R} ∪ E, a Borel set of
  measure ≤ ½ + P(E) ≤ ¾ when P(E) ≤ ¼. Correct; this is the right way round (no Lévy-robustness of E is needed).
- **Final bound.** P(|N − m_R| > εR²) ≤ P(F_+ ∖ E) + P(E) + P(F_−) ≤ 4e^{−ρ²/8} + P(E) ≤ 4e^{−ρ²/8} + 4P(E); for P(E) > ¼ the
  bound exceeds 1. Correct.
- **Exponents.** ρ² = θRα²/(28M_2C_0²), α = α_*(θ/2) ≍ θ/log(e/θ): ρ² ≍ θ³R/log²(e/θ) ≳_m ε³R/log⁵(e/ε); P(E_nd) ≍ same;
  P(E_ML) ≤ 4exp(−c_mθ^{3+6/m}R) with θ^{3+6/m} ≥ c_mε^{3+6/m}/log^{3+6/m}(e/ε) ≥ c_mε^{3+6/m}/log⁵(e/ε) (3 + 6/m ≤ 5,
  log(e/ε) ≥ 1); e^{−R} is smaller. Correct.
- **Small ε / small R.** For ε < ε_R: ε^{3+6/m}R/log⁵ ≤ ε³R ≤ (4C_B)³R^{−1/2} ≤ (4C_B)³; for R < R_0 the exponent is ≤ c_mR_0;
  C′_m ≥ exp(c_m((4C_B)³ + R_0)) makes the bound ≥ 1. If ε_R ≥ 1 every ε ∈ (0,1) falls in this range. Correct.

## 7. Corollary V — VALID (given Theorem C′)
- a.s. N(R) ≤ R²/j_{0,1}² = 0.1729R² (P6), so m_R ∈ [0, 0.173R²] and |N − m_R| ≤ 0.173R² < 0.18R²; layer-cake
  E(N − m_R)² = R⁴∫_0^{0.18}2εP(|N − m_R| > εR²)dε uses only ε < 1 (N087's audit fix F3 does not arise here).
- ε_0 = KR^{−1/p}(log R)^{6/p} ≥ R^{−1/p} (K ≥ 1, R ≥ e²); log(e/ε) ≤ 1 + (log R)/p ≤ log R (p ≥ 3, log R ≥ 2); ε^pR ≥
  K^p(log R)⁶; tail ≤ C′_mR^{−c_mK^p} ≤ C′_mR^{−4} (K^p ≥ 4/c_m); contribution ≤ 0.18²C′_m ≤ 0.04C′_m; main part ≤ ε_0²R⁴ =
  K²R^{4−2/p}(log R)^{12/p}; ε_0 ≥ 0.18 and R < e² are trivial. Exponent identity 4 − 2/p = 10/3 + 4/(3m+6) checked
  (m = 3: 3.6; 6: 3.5; 7: 3.4815; 12: 3.4286; 100: 3.3464). m = 6 gives exactly 7/2 (+ logs); m = 7 is the first m below 7/2,
  so the claim "m ≥ 7 is needed to beat 7/2" is correct for this route. Var N(R) ≤ E(N − m_R)². Correct; no fix.

## 8. Independent literature search (done 2026-12-21 00:05 PT; sources in /tmp only)
Queries (arXiv API, sorted by date, all years): `abs:"random plane wave" AND abs:{variance, "nodal domains", components}`;
`abs:"nodal components" AND abs:concentration`; `abs:"monochromatic random wave" AND abs:components`;
`abs:"monochromatic" AND abs:"component count"`; `abs:"number of nodal domains" AND abs:variance`;
`abs:"nodal domains" AND abs:"exponential concentration"`; `ti:nodal AND ti:variance`; `abs:"excursion set components" AND
abs:variance`; full date-sorted sweeps of `cat:math.PR AND abs:nodal` (121 hits), `cat:math.PR AND abs:excursion AND
abs:Gaussian` (137), `cat:math.PR AND abs:"plane wave"` (14), `abs:"Berry" AND abs:"random wave" AND abs:"nodal"` (18),
`abs:"spherical harmonics" AND abs:"nodal domains"`, `abs:"Nazarov-Sodin" AND abs:"concentration"`, `abs:"component count"
AND abs:"variance"`. Citation graph (an open bibliographic citation index): all works citing BMM25 (DOI 10.1214/23-AIHP1430; 5 works) and Priya's
journal version (DOI 10.1214/25-aihp1574; 5 works). Five general web searches (RPW component variance below R^{7/2};
concentration exponent better than ε^{16}; RPW nodal domains variance 2025–2026; improved Nazarov–Sodin exponent / n^{10/3};
the working paper named by the constructor).

Findings (every candidate post-2022 paper was opened, abstract or TeX):
- **Priya's paper is now published:** "Concentration for the nodal component count of Gaussian Laplace eigenfunctions",
  Ann. Inst. H. Poincaré Probab. Statist. 62(3) (Aug 2026) 1926–1968, DOI 10.1214/25-aihp1574. The journal abstract matches
  arXiv v1; the journal full text is paywalled, so the exponent ε^{16} is verified only in arXiv v1 (the only arXiv version).
  The constructor cites both (§4 (L1)), correctly.
- **BMM25** = arXiv:2303.07823v2 (Oct 2025), AIHP 61(1) (Feb 2025) 713–745: Thm 4 / Cor. 2(2), R^{7/2} for the RPW, still
  described as best known.
- **McAuley, arXiv:2601.04002v2 (Jan/Feb 2026)**, "Limit theorems for non-local functionals of smooth Gaussian fields via
  quasi-association": centred moment bounds and superpolynomial concentration for component counts, but only under
  |K(x)| ≤ C(1+|x|)^{−β} with β > d or β > 2(n+1) (TeX l. 170–190, 316–347). The RPW has β = 1/2: not covered. Its
  introduction (TeX l. 121–129) still lists only the BMM-type upper bound for long-range or oscillating correlations.
- **Gass–Marinucci–Peccati–Pistolato–Stecconi, arXiv:2512.17076** ("Universal cancellations in uniform random waves"):
  norm-constrained non-Gaussian waves, vanishing of the 1st/2nd chaos projections (Cor. `c:splendid1`, incl. Betti numbers).
  No variance bound for the Gaussian RPW component count.
- **The working paper named by the constructor** ("Two-Sided Bounds for the Random Plane Wave Nodal Count and a Sharp Circle
  Criterion", deposited 15 Dec 2026 on a preprint repository): its abstract bounds only the mean density
  (0.02628 < 4ν < 0.18856); no variance or concentration statement. The constructor's description is accurate.
- Others opened and not relevant to N(R): Beliaev–Hegde 2606.15630 (excursion-volume fluctuations → fractional Gaussian
  field); Stecconi–Todino 2607.09946 (nodal volume variance on manifolds); Gass–Peccati 2512.17524 (nodal volume tightness;
  says integrability fails for Berry's model); Smutek 2402.18219 (phase singularities); Cheng–Liu–Shao–Xu 2610.37240 and
  McAuley AAP 2026 (unbounded excursion component, fast decay); McAuley–Muirhead 2501.14707 (discrete GFF); Feldheim–
  Feldheim–Priya (1D zero overcrowding); Hegde 2612.12353 (critical point holes); Nazarov–Sodin 2006.07730 (lower bound
  n^σ on S², and the remark that ε^{15} gives n^{4−2/15}).

**Conclusion:** I found no bound below R^{7/2} for Var N(R) of the RPW (nodal or any level) and no concentration exponent
better than ε^{16} (RPW) or ε^{15} (sphere, Nazarov–Sodin) in the literature through Dec 2026. The result is not already
known as far as this search can tell. Caveat: journal full texts and commercial academic search engines were not used;
arXiv, the open citation index and general web search were.

## 9. Executable checks (`code_audit_A/`, all re-runnable; outputs saved as `.out`)
- `check_framework.py` (ALL OK): (FB1) Graf to 2.8e−15 for |x|,|y| < 57; (FB2) e_j = Eφ_j to 1.7e−15, φ_j orthonormal, h_a
  real; (FB3) exact 60-digit check, worst ratio 0.064; Lemma P2 by the exact Fourier–Bessel reduction (sharp constant 2.706
  ≤ 6.49); greedy-net multiplicities; Lemma P5 moments (Var ∂F = ½, Cov(F, ∂F) = 0).
- `check_arith.py` (ALL OK): Lemma P4 on exact complex modes (45 cases, worst ratio 0.18); Evans 48k, k^k/k! ≤ e^k;
  Lemma G arithmetic (522/(96e) = 2.0003, counts valid for R ≥ 26, C_0 ≤ 10⁴) and P(E_grid) ≤ e^{−R} (R ≥ 20); Lemmas 3′
  and B inequalities; |I| ≤ 9R²; (S_r); Prop. 5′ over δ ∈ [1e−12, ½], C_0 ∈ {1, 3, 30, 1e4} (Step 1 margins, A, B, P(U),
  Step 3 identity, τ² ≍ δ³/log²); the tail bound E(H − s)_+² ≤ 2L²e^{−(s−m)²/(2L²)}; Lemma 7′ geometry and the
  complexified-circle formula; Lemma J covering; Lemma 8′ Gram determinants (60 digits) and exact orthant probabilities;
  Lemmas 9′, 10′ margins; Prop. 11′ (2^{1/3} ≤ 1.26); A(m) exists; Corollary V exponents and log inequalities.
  (A first 4M-sample Monte Carlo of Lemma 8′ at η = 0.1 gave 7.22e−4 > 6.97e−4, a 1.9σ fluctuation; 80M samples gave
  6.96e−4 ± 2.9e−6 and the exact CDF is 6.917e−4 ≤ 6.974e−4. The script now uses the exact CDF.)
- `mc_nodal.py` (ALL OK; exact-in-law RPW sample by a 256-direction plane-wave sum, covariance error 2.4e−15 on the window;
  grid h = 0.1; nodal components counted as adjacent (positive, negative) domain pairs, Γ ⊂ D(R) if all interface midpoints
  are in D(R)):

  | R | samples | E N/R² | max N/R² (FK bound 0.173) | Var N | E Z_grid/R² (Rice 1.414) | max (N(R)−N(R−1))/R^{3/2} | Lemma 3′ ratio |
  |---|---|---|---|---|---|---|---|
  | 10 | 4000 | 0.0059 | 0.040 | 0.5 | 1.386 | 0.095 | 0.068 |
  | 20 | 2000 | 0.0093 | 0.030 | 3.5 | 1.402 | 0.034 | 0.071 |
  | 40 | 1000 | 0.0116 | 0.021 | 17.8 | 1.410 | 0.020 | 0.034 |
  | 80 | 400 | 0.0132 | 0.018 | 80.2 | 1.412 | 0.010 | 0.023 |

  E N/R² increases towards the expected ≈ 0.0147 (boundary loss O(1/R)); Z_grid matches the Rice value, and is ~5e−4 of the
  Lemma G bound; the Lemma 3′ ratio is the worst observed #{max projection ≥ L/√2}/(Z_grid/(L/2)) at L = R^{2/3} (≤ 1 required).
  Empirical variance growth exponents 2.78, 2.33, 2.17 (R: 10→20→40→80), consistent with the Bogomolny–Schmit heuristic R²
  and far below 10/3. These are sanity checks only; they test definitions and the deterministic inequalities, not the theorem.

## 10. Required fixes (exact list)
- **M1 (minor; measurability wording).** In §6.1 add: "E_sing is Borel: for each n, {ζ ∈ Ω_0 : u_ζ has a critical zero in
  D̄(n)} is the preimage of a closed subset of C¹(D̄(n)) under the Borel map ζ ↦ u_ζ|_{D̄(n)}." In the proof of Theorem C′,
  F_+ branch, replace "(F_+ ∖ E) + ρB ⊂ {N(R) > m_R}, a set of probability ≤ ½" by "(F_+ ∖ E) + ρB ⊂ U_+ :=
  {ζ ∈ Ω_0 ∖ E_sing : N(R;u_ζ) > m_R} ∪ E_sing, a Borel set of probability ≤ ½ (the perturbed point may be singular; the
  stability claim only uses Lemma 2 at the regular base point)."
- No other fix is required. Optional cosmetic notes (no change of any statement): in (FB3) |x·λ(ψ)| ≤ T suffices; in Lemma P1
  read |∇²u| as the Frobenius norm; |I| ≤ (2R_+ + 1)²; the final bound of Theorem C′ can be stated as 4e^{−ρ²/8} + P(E) when
  P(E) ≤ ¼.

## 11. Verdicts
- **Theorem C′ — VALID WITH FIXES.** Fix: M1 only (§10). Every mathematical step was re-derived (§2–§6) and every explicit
  constant re-checked numerically (§9); none fails. The exponent ε^{3+6/m}/log⁵(e/ε) at rate R stands for every m ≥ 3, hence
  c(ε) = c_γε^{3+γ} for every γ > 0 (not "ε^{3+o(1)}" with an explicit o(1): c_γ → 0 super-exponentially as γ → 0, because
  C_m^{sb} grows super-exponentially; constructor's Remark 1 says this correctly).
- **Corollary V — VALID** (given Theorem C′; no fix). For every γ > 0, Var N(R) ≤ E(N(R) − m_R)² ≤ C_γR^{10/3+γ} for all
  R ≥ 1; this improves BMM25's R^{7/2} (any γ < 1/6, i.e. m ≥ 7) at the nodal level, for discs and (Remark 2) for boxes.
  BMM25 remains the best known bound at levels ℓ ≠ 0.

## 12. Novelty assessment and residual risks
- **Novelty.** As far as my independent search can tell (§8), both results are new: no published or posted bound below R^{7/2}
  for the RPW nodal component count, and no concentration exponent better than Priya's ε^{16} (rate R). The method is a
  credited transplant of this project's verified N087 sphere argument into Priya's planar Gaussian framework; the genuinely
  planar ingredients (Lemma G: Jensen on grid lines with the harmonic-lift bound P4; Lemma B: boundary layer; the short
  Agmon–Hörmander proof P2) are elementary but, as far as I can tell, new in this use. Credits in the constructor's §11.2 are
  accurate.
- **Residual risks (none affects the verdicts).** (1) Constants are not effective in any useful sense (C_J astronomically
  large; C_m^{sb} super-exponential in m), so only "for every γ > 0" may be claimed. (2) Cited inputs are used within their
  hypotheses: Bogachev Thm 4.3.3 (closed unit ball, measurable A), Faber–Krahn for bounded open sets, Bulinskaya's lemma
  (Azaïs–Wschebor 6.11), Evans §2.2 Thm 7. (3) Literature coverage: journal full texts and commercial academic search engines
  were not used (arXiv, the open citation index and web search were). (4) Per protocol, the blind reconstruction is still required before the
  result counts as verified.
