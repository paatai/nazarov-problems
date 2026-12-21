# Constructor A — plane-wave-variance (N225, Q2 for the random plane wave)

Curated by Paata Ivanisvili

Role: constructor A (first pass, started 2026-12-21 07:00 UTC). Mechanism assigned: transplant the verified N087 improvement
(c(ε) = c_γ ε^{3+γ} on the sphere, `targets/nodal-concentration/`) to the random plane wave on growing discs D(R), then integrate
the tail as in N096's corollary.

Tags: **[proved]** (full proof written here; NOT yet audited), [conditional on X], [numerical] (evidence only), [failed],
[heuristic]. Nothing here counts as verified until a hostile audit and a blind reconstruction are recorded in `AUDIT.md`.

## 0. Status log
- 07:07 UTC — file created: readings and plan (§1–§3). Literature step in progress.
- 07:15 UTC — literature step done (§4): the target is NOT in the literature; Priya's exponent is ε^{16} (p = 16 > 4).
  Proceeding to the transplant.
- 07:26 UTC — full planar transplant written (§5–§11): Theorem C′ (ε^{3+γ}) and Corollary V (R^{10/3+γ}). Self-review next.
- 07:29 UTC — self-review: fixed a sign in Lemma 8′ and the N095 credit; added Remarks 5–6 (fallbacks: without the
  multiplicity lemma only ε⁹ ⇒ R^{34/9}; m ≥ 7 needed to beat 7/2) and §12 (numerical checks of all explicit numbers).
- 07:32 UTC — final pass: self-contained measurability of N(R) (§6.1), citations re-checked against the arXiv metadata
  (BMM v2 Oct 2025, Theorem 4 / Corollary 2; Priya v1 only, Theorem 1.6 = concentration around c_NS(ν)). Report complete;
  ready for hostile audit (checklist §11.4). No git operations were performed.

## 1. Readings (done before any proof writing)
- `targets/ROLES.md` (protocol), `targets/FIFTH_PASS_CANDIDATES.md` §3 (plan: target Var N(R) ≤ C_γ R^{10/3+γ}; working target
  P(|N(R) − median| > εR²) ≤ C exp(−c_γ ε^{3+γ} R)).
- N225 sheet: Q2 for long-range fields; for the random plane wave (RPW) the order of Var N(R;F) lies between R^η (Nazarov–Sodin
  2020, via local limits) and R^{7/2} (Beliaev–McAuley–Muirhead 2025, Cor. 2).
- N087 (`targets/nodal-concentration/`: NOTE, AUDIT, constructor_A): verified Theorem C — on S², for every m ≥ 3,
  P{|N(f_n)/n² − a_n| > ε} ≤ C'_m exp(−c_m ε^{3+6/m} n / log⁵(e/ε)); Corollary 13: Var N(f_n) ≤ C_γ n^{10/3+γ}.
  Ingredients: Lemma 2 (local stability), Lemma 3 (counting, uses the length bound = Bezout), Lemma 4 (bad cells of a
  perturbation), Prop. 5 (exceptional set, Lipschitz–Gaussian concentration of a local amplitude), Lemma J + Lemma 7 (local
  Bezout bound via Jensen on a circle, analytic continuation), Lemma 8 (small ball on an annulus via Mehler–Heine and J_0),
  Lemmas 9–10 (Lévy / Gaussian concentration), Prop. 11 (multiplicity lemma), Theorem C, Corollary 13.
- N096 (`targets/nodal-variance/`, sheet): the variance corollary n^{10/3+γ} is Corollary 13 of N087 (tail integration).
- N095 (`targets/nodal-concentration-bf/`): planar Bargmann–Fock work; uses Jensen on edges + Borell–TIS for the complexified
  field (credit for the planar edge-zero idea; different field, different rate).
- `catalog/recheck/C.md`, N225 entry: NO CHANGE; Priya (AIHP 62 (2026)) is concentration, not variance asymptotics; McAuley
  arXiv:2601.04002 needs integrable covariance (excludes the RPW).

## 2. Where finite dimensionality / compactness enters the N087 proof (first analysis)
1. (Lévy) and (GC) are applied on the finite-dimensional space H_n with the L²(σ) norm, Gaussian with covariance I/(2n+1).
   Planar substitute: Gaussian isoperimetry / concentration for the (Radon) Gaussian measure of the RPW with respect to its
   Cameron–Martin space H (Borell; Sudakov–Tsirelson; Bogachev, *Gaussian Measures*, Thm 4.3.3 — exactly the tool Priya uses).
2. The Fubini identities (A3), (2.3), (A4): Σ_cells (local L² amplitude)² ≤ C n²‖u‖². Planar substitute: the Agmon–Hörmander
   trace inequality ∫_{D(x_0,ρ)} |h|² ≤ C ρ ‖h‖²_H (n ↔ R: Σ over the ≍R² unit cells of D(R) is ≲ R‖h‖²_H; on S², Σ over n²
   cells is ≲ n‖h‖²_{CM}).
3. (Len) length of Z(u) ≤ C n (Bezout on S²) is used in Lemma 3 (large components) — no deterministic planar analogue (Priya,
   §2.2: J_n(r) cos nθ). Planar substitute: a probabilistic count of zeros on grid lines via Jensen's formula for the
   exponential-type restriction of F to a line, with failure probability e^{−cR}.
4. Lemma 7 uses the harmonic polynomial extension of u to ℝ³ for Cauchy estimates. Planar substitute: the harmonic lift
   P(x_1,x_2,x_3) = u(x_1,x_2)e^{x_3} (Δ_3 P = 0 iff Δu + u = 0).
5. Lemma 8 uses Mehler–Heine; in the plane the covariance is exactly J_0(|x−y|): simpler.
6. New planar issue: N(R) counts components contained in D(R); perturbations can push components across ∂D(R) (boundary layer).

## 3. Plan
- Step 1 (literature): Priya's exact c(ε) and rate; BMM's R^{7/2} argument; McAuley 2026 papers; citing works of BMM 2025.
- Step 2: planar Theorem C' (n ↔ R) with full proofs of the planar replacements (items 1–6 above).
- Step 3: tail integration → Var N(R) ≤ C_γ R^{10/3+γ}.
- Step 4: if something fails, record the exact failing step and the best exponent below 7/2 that survives.

## 4. Literature findings (step 1; searches 2026-12-21 07:05–07:15 UTC)
Sources read in the original TeX (arXiv e-prints downloaded to /tmp, not to the repository).

**(L1) Priya** — L. Priya M.E., *Concentration for the nodal component count of Gaussian Laplace eigenfunctions*, Ann. Inst.
Henri Poincaré Probab. Stat. 62 (2026), no. 3, 1926–1968, DOI 10.1214/25-aihp1574; arXiv:2012.10302 (only v1, Dec 2020; the
published abstract (publisher metadata) matches v1). Numbering below is that of arXiv v1.
- Theorem 1.6: for F_ν stationary with spectral measure ν on S¹ without atoms, for every ε > 0 and R > 0,
  P(|N_R(F_ν)/(πR²) − c_NS(ν)| > ε) ≤ A exp(−a_ν ε^{16}/ω_ν(1/R)), ω_ν the modulus of continuity of the distribution function
  of ν. For the random plane wave ω_ν(1/R) ≍ 1/R, so the bound is **A exp(−a ε^{16} R)**: c(ε) ≍ ε^{16}, rate R.
- Internally (proof of Theorem 4.1, "Choosing the parameters"): α ≃ ε^{25/4}, β ≃ ε^{75/32}, γ ≃ ε^{125/32}, δ ≃ ε^{50/16},
  r ≃ ε^{−51/48}, τ, ρ ≃ ε^{125/16}, and min{τ², δ², ρ²} = ε^{15.625}; the statement rounds to ε^{16}.
- Theorem 1.8: the rate R is sharp: P(N_R/(πR²) ≤ κ) ≥ e^{−C_κ R} (for ν with a positive density, √ψ ∈ C⁵, incl. the RPW).
- Tools (which we reuse, with credit): Gaussian isoperimetry for the Radon Gaussian measure of the field (Result 3.6 =
  Bogachev, *Gaussian Measures*, Thm 4.3.3; Result 3.7; Lemma 3.8); the Cameron–Martin vs L²(B(T)) comparison
  ‖ĥ‖²_{L²(B(T))} ≤ C T² ω_ν(1/T)‖h‖²_H (Lemma 5.1; for the RPW this is ≤ CT‖h‖²_H, an Agmon–Hörmander estimate); a
  probabilistic nodal-length bound outside a few unit discs replacing Yau/Donnelly–Fefferman (Lemma 4.3), needed because no
  deterministic planar length bound exists (§2.2 of Priya: J_n(r)cos nθ has nodal length ≥ 2nR in B(R)).
- Consequence for the variance: integrating the tail gives Var N(R) ≲ R^{4−2/16} = R^{4−1/8} (this is the bound credited to
  Priya by Beliaev–McAuley–Muirhead). Since p = 16 > 4, **Priya's exponent gives nothing below R^{7/2}; the target is not a
  corollary of her theorem.**

**(L2) Beliaev–McAuley–Muirhead (BMM)** — *A covariance formula for the number of excursion set components of Gaussian fields
and applications*, AIHP 61 (2025) 713–745, DOI 10.1214/23-AIHP1430, arXiv:2303.07823 (v1 Mar 2023, v2 Oct 2025).
- Theorem 4 ("Variance upper bound"; theorems and corollaries are numbered separately in the TeX): under their Assumption 1,
  Var[N_⋆(R)] ≤ c R^d ∫_{Λ_{2R}} K̃(x)dx, K̃(x) = sup_{|y−x|≤1}|K(y)|, at every level ℓ, for excursion (ES) and level (LS) sets;
  N_⋆(R) counts components contained in the box Λ_R.
- Corollary 2(2): for the monochromatic random wave, Var[N_⋆(R)] ≤ c R^{(3d+1)/2}; d = 2 gives **R^{7/2}**, from
  |J_0(r)| = O(r^{−1/2}).
- Mechanism: the topological covariance formula (Beliaev–Muirhead–Rivera 2020) along the interpolation f^t = tf + √(1−t²)f̃,
  pivotal intensities bounded by two-point critical-point intensities p_t(x,y), integrability of p_t on the diagonal, then
  |K| instead of K. They note it "is (conjecturally) of the correct order in the regularly varying case, but not necessarily in
  the oscillating case due to the fact that we have K̃ ≈ |K| instead of K". The method is capped at R^{7/2} for the RPW
  (no sign cancellation is used); the same cap was met on S² in N096.

**(L3) McAuley 2026.** arXiv listing (au:McAuley AND cat:math.PR) shows one 2026 paper: M. McAuley, *Limit theorems for non-local
functionals of smooth Gaussian fields via quasi-association*, arXiv:2601.04002 (v1 Jan 7, v2 Feb 25, 2026). It assumes integrable
covariance (excludes the RPW); for long-range fields it says "precise asymptotics have not been established, but lower and upper
bounds are known" and quotes only the regularly varying case R^{2d−α}. McAuley, *Three central limit theorems for the unbounded
excursion component of a Gaussian field*, Ann. Appl. Probab. 36 (2026) 146–205 (arXiv:2403.03033): unbounded component, not the
nodal count. McAuley–Muirhead arXiv:2501.14707 (2025): Gaussian free field. **None improves R^{7/2} in the plane.**

**(L4) Citing works.** Open bibliographic cited-by search: works citing BMM 2025: 5 (McAuley AAP 2026; McAuley 2601.04002; McAuley–Muirhead
2501.14707 (GFF clusters); *Nodal volumes as differentiable functionals of Gaussian fields*, TAMS 2025; arXiv:2507.00704,
*Malliavin differentiability for the excursion measure of a Gaussian field*) — none on the RPW
component-count variance. Works citing Priya: 5 (BMM 2022, 2024, 2025; a 2025 paper on zero over/undercrowding for
1D processes; Hegde, *Critical point holes in smooth Gaussian fields*, arXiv:2612.12353, Dec 2026, hole probabilities for
critical points) — none improves her ε^{16} or the variance. arXiv API: abs:"random plane wave" AND abs:variance;
abs:"monochromatic random wave" AND abs:variance; abs:"random plane wave" AND abs:components — nothing relevant after BMM 2025
(Stecconi–Todino arXiv:2607.09946 concern nodal volume). Web searches (three queries) found, besides the above, only an
unrefereed working paper deposited 15 Dec 2026 on a preprint repository with declared AI assistance, *Two-Sided Bounds for the
Random Plane Wave Nodal Count and a Sharp Circle Criterion*; it bounds the **mean** density ν (0.02628 < 4ν < 0.18856), not the
variance, so it is not a solution claim for Q2.

**Verdict of step 1.** c(ε) ≈ ε^p with p < 4 is **not** in the literature for the RPW (best: Priya, p = 16, rate R); no
improvement of R^{7/2} exists. The target (p = 3 + γ, hence R^{10/3+γ}) is open as far as we can tell. The N225 sheet's
"Previous results" are confirmed (one addition: Priya's p = 16 gives R^{4−1/8}, superseded by BMM).

## 5. Results of this pass (summary; details and full proofs in §6–§10)
Normalization: F is the RPW with E F(x)F(y) = J_0(|x−y|) (spectral measure σ = normalized arc length on the unit circle;
ΔF + F = 0). The sheet's normalization J_0(2π|u|) is a dilation by 2π, which changes only constants. N(R) = number of connected
components of Z(F) contained in the open disc D(R); m_R = a median of N(R).

- **Theorem C' [proved — audit pending] (§9).** For every integer m ≥ 3 there are c_m > 0 and C'_m < ∞ such that for all
  R ≥ 1 and all ε ∈ (0,1),
  $$\mathbb P\{|N(R)-m_R|>\varepsilon R^2\}\le C'_m\exp\Big(-c_m\frac{\varepsilon^{3+6/m}}{\log^5(e/\varepsilon)}\,R\Big).$$
  Hence for every γ > 0: P{|N(R) − m_R| > εR²} ≤ C_γ exp(−c_γ ε^{3+γ} R), i.e. **c(ε) = c_γ ε^{3+γ} at rate R**, instead of
  Priya's ε^{16} (rate R is sharp by Priya's Theorem 1.8).
- **Corollary V [proved — audit pending, given Theorem C'] (§10).** For every γ > 0 there is C_γ with
  **Var N(R) ≤ C_γ R^{10/3+γ}** for all R ≥ 1. This beats R^{7/2} (BMM 2025, Cor. 2) and R^{4−1/8} (Priya).
- New planar ingredients, each [proved — audit pending]: the Cameron–Martin framework on the Fourier–Bessel coefficient space
  (§6.1); Lemma P2 (Agmon–Hörmander, Gaussian-weight proof); Lemma P4 (complex extension bound by the harmonic lift
  u(x)e^{x_3}); Lemma G (zeros on the unit grid lines in D(R) are ≤ C R², outside probability e^{−R}; replaces the spherical
  length bound and Priya's probabilistic length bound); Lemma B (boundary layer of D(R): ≤ C R^{3/2} components);
  planar versions of all N087 lemmas (Lemma 3', Lemma 4', Prop. 5', Lemma 7', Lemma 8', Lemmas 9'–10', Prop. 11').
- Dictionary: sphere degree n ↔ radius R; n² cells of size 1/n ↔ ≍R² unit cells; Σ_cells (local L² amplitude)² ≲ n‖h‖²_{CM}
  on S² ↔ ≲ R‖h‖²_{CM} in D(R) (Agmon–Hörmander); Lévy on H_n ↔ Gaussian isoperimetry on ℓ² (Cameron–Martin space).
- Answer to the task's item 2 (where N087 uses finite dimension/compactness): (i) Lévy and (GC) on the finite-dimensional
  space H_n; (ii) the Fubini identities (A3)/(2.3)/(A4) (normalized L²(σ) on a compact sphere); (iii) the global length bound
  (Len) (Bezout for a polynomial of degree n) in Lemma 3; (iv) the harmonic polynomial extension in Lemma 7; (v) Mehler–Heine in
  Lemma 8. Replacements: (i) isoperimetry on (ℝ^ℕ, γ_∞, ℓ²), (ii) Lemma P2, (iii) Lemma G + Lemma B, (iv) Lemma P4,
  (v) exact covariance J_0. **No truncation of the field is needed**, so no truncation error enters: every exceptional event is
  either Lévy-robust with an exponent polynomial in ε (E_nd, E_small, E_big) or has probability ≤ e^{−R} (E_grid).

## 6. Setting and tools [all proved here or cited with exact references]

### 6.1 The coefficient space (replaces the finite-dimensional space H_n of N087)
Write λ(ψ) = (cos ψ, sin ψ), dσ = dψ/2π, and Eφ(x) := ∫ e^{i x·λ} φ(λ) dσ(λ) for φ ∈ L²(σ), x ∈ ℝ² (so ‖Eφ‖_∞ ≤ ‖φ‖_{L²(σ)}).
Index j = 0, (k,c), (k,s) (k ≥ 1), ordered as j = 0,1,2,… with k(j) = ⌈j/2⌉, and put, for x = r(cos θ, sin θ),
  e_0 = J_0(r),  e_{k,c} = √2 J_k(r) cos kθ,  e_{k,s} = √2 J_k(r) sin kθ.
- (FB1) J_0(|x−y|) = Σ_j e_j(x)e_j(y) (Neumann's addition theorem, the order-0 case of Graf's; Watson, *A Treatise on
  the Theory of Bessel Functions*, Ch. XI: J_0(|x−y|) = Σ_{k∈ℤ} J_k(r)J_k(r′)e^{ik(θ−θ′)}; checked numerically in §12).
- (FB2) By Jacobi–Anger, e^{i x·λ(ψ)} = Σ_k i^k J_k(r) e^{ik(ψ−θ)}, hence J_k(r)e^{±ikθ} = i^{−k} E[e^{±ikψ}](x) and
  e_j = E φ_j with φ_0 = 1, φ_{k,c} = i^{−k}√2 cos kψ, φ_{k,s} = i^{−k}√2 sin kψ — an orthonormal system in L²(σ). So for a
  real a ∈ ℓ², h_a := Σ_j a_j e_j = E φ_a, ‖φ_a‖_{L²(σ)} = ‖a‖_{ℓ²}.
- (FB3) Entire extension. For complex x ∈ ℂ² with |x| ≤ T: (x·λ(ψ))^q is a trigonometric polynomial of degree q in ψ, so it
  is orthogonal to cos kψ, sin kψ for q < k, and |x·λ(ψ)| ≤ √2 T for real ψ; expanding e^{i x·λ} gives
  |e_j(x)| ≤ √2 Σ_{q ≥ k(j)} (√2 T)^q/q! ≤ √2 (√2 T)^{k(j)} e^{√2 T}/k(j)!.
- Ω_0 := {ζ ∈ ℝ^ℕ : sup_j |ζ_j|/(1+j) < ∞}: a Borel linear subspace containing ℓ², of full measure for the standard Gaussian
  product measure γ_∞ (Borel–Cantelli with P(|ζ_j| > j) ≤ e^{−j²/2}). By (FB3), for ζ ∈ Ω_0 the series u_ζ := Σ ζ_j e_j
  converges absolutely and locally uniformly on ℂ²; u_ζ is entire on ℂ², real on ℝ², and Δu_ζ + u_ζ = 0.
  F := u_ζ under γ_∞ is the RPW (covariance (FB1)), and u_{ζ+a} = u_ζ + h_a for a ∈ ℓ².
- 𝒮 := {u_ζ : ζ ∈ Ω_0}. Every u ∈ 𝒮 is a real-analytic solution of Δu + u = 0 with an entire extension to ℂ², and so is
  every h_a. The map ζ ↦ u_ζ|_K ∈ C²(K) (K compact) is Borel on Ω_0 (pointwise limit of continuous partial sums), so all events
  below, defined by closed conditions on u over finitely many compact sets, are Borel. N(R; u_ζ) is Borel on the Borel set
  Ω_0 ∖ E_sing (E_sing as in Lemma P5): if 0 is a regular value of u_0 and Γ_1, …, Γ_k ⊂ D(R) are components of Z(u_0),
  choose ν > 0 and r_0 > 0 with |∇u_0| > ν on the r_0-neighbourhood of ∪Γ_i, and μ := ν·min(r_0, ½d(∪Γ_i, ∂D(R))); then
  Lemma 2 (§7) gives N(R;u) ≥ k whenever sup_{D̄(R)}|u − u_0| < μ. So {N(R;·) ≥ k} ∩ (Ω_0 ∖ E_sing) is the trace of the
  preimage of an open subset of C(D̄(R)).

### 6.2 Gaussian isoperimetry on (ℝ^ℕ, γ_∞) (replaces Lévy on H_n)
**(Iso)** [cited: Borell 1975; Sudakov–Tsirelson 1974; Bogachev, *Gaussian Measures*, AMS 1998, Thm 4.3.3 — the same result
is Priya's Result 3.6.] γ_∞ is a Radon Gaussian measure on ℝ^ℕ with Cameron–Martin space ℓ². With B the closed unit ball of ℓ²,
for every Borel A and t ≥ 0, A + tB (an analytic set, hence universally measurable) satisfies
γ_∞(A + tB) ≥ Φ(Φ^{−1}(γ_∞(A)) + t).

**(Lévy′) [proved].** If A is Borel, t ≥ 0, and A + tB ⊂ U with U Borel, γ_∞(U) ≤ 3/4, then γ_∞(A) ≤ 2e^{−t²/8}.
*Proof.* Assume γ_∞(A) > 0 and put x := Φ^{−1}(γ_∞(A)). By (Iso), 3/4 ≥ γ_∞(U) ≥ Φ(x + t), so x ≤ Φ^{−1}(3/4) − t < 0.675 − t.
If t ≥ 1.35 then x < −t/2 and γ_∞(A) = Φ(x) ≤ Φ(−t/2) ≤ ½e^{−t²/8}. If t < 1.35 then 2e^{−t²/8} > 2e^{−0.23} > 1 ≥ γ_∞(A). ∎

**(GC′) [proved].** If Ψ: Ω_0 → ℝ is Borel, |Ψ(ζ + a) − Ψ(ζ)| ≤ L‖a‖ for all ζ ∈ Ω_0, a ∈ ℓ², and M := inf{t : P(Ψ ≤ t) ≥ 1/2},
then P(Ψ > M + s) ≤ e^{−s²/(2L²)} for s ≥ 0. If Ψ ≥ 0 then M ≤ (2EΨ²)^{1/2}.
*Proof.* A := {Ψ ≤ M} has γ_∞(A) ≥ 1/2, so γ_∞(A + (s/L)B) ≥ Φ(s/L), and A + (s/L)B ⊂ {Ψ ≤ M + s} (Ω_0 is ℓ²-invariant).
So P(Ψ > M + s) ≤ 1 − Φ(s/L) ≤ e^{−s²/(2L²)}. Chebyshev gives P(Ψ ≤ (2EΨ²)^{1/2}) ≥ 1/2. ∎

### 6.3 Deterministic lemmas for u ∈ 𝒮 (H^{(r)}_u(x) := (∫_{D(x,r)} u²)^{1/2})
**Lemma P1 (local L² controls C², "mean-value") [proved].** There is an absolute C_0 ≥ 1 such that for every C² solution of
Δu + u = 0 on ℝ² and every x: |u(x)| + |∇u(x)| + |∇²u(x)| ≤ C_0 H^{(1)}_u(x).
*Proof.* Let M_x(s) be the mean of u over the circle ∂D(x,s). The rotation average ū(y) := (2π)^{−1}∫_0^{2π} u(x + R_φ(y−x))dφ
solves Δū + ū = 0, is smooth and radial about x, so M_x solves M″ + M′/s + M = 0 on (0,∞) and is bounded at 0; hence
M_x(s) = u(x)J_0(s) (the Y_0 component is excluded by boundedness). Fix a radial ψ ∈ C_c^∞(D(0,1)), ψ ≥ 0, ∫ψ = 1, and put
κ := ∫ψ(z)J_0(|z|)dz ∈ [J_0(1), 1] (J_0(1) > 0.76). Polar coordinates give ∫u(y)ψ(y−x)dy = κu(x). Differentiating in x,
κ∂^βu(x) = (−1)^{|β|}∫u(y)(∂^βψ)(y−x)dy, so by Cauchy–Schwarz |∂^βu(x)| ≤ κ^{−1}‖∂^βψ‖_{L²} H^{(1)}_u(x), |β| ≤ 2. ∎

**Lemma P2 (Agmon–Hörmander) [proved; cited: Agmon–Hörmander, J. Analyse Math. 30 (1976); Priya, Lemma 5.1].** For
φ ∈ L²(σ), h = Eφ, x_0 ∈ ℝ² and ρ > 0: ∫_{D(x_0,ρ)}|h|² ≤ C_AH ρ ‖φ‖²_{L²(σ)}, C_AH := e^{1/2}π^{3/2}/√2 < 7.
In particular ∫_{D(x_0,ρ)} h_a² ≤ 7ρ‖a‖² for a ∈ ℓ².
*Proof.* Let w(y) := e^{−|y−x_0|²/(2ρ²)} ≥ e^{−1/2} on D(x_0,ρ). Expanding |h|² and using Fubini and
∫w(y)e^{iy·ξ}dy = 2πρ² e^{i x_0·ξ}e^{−ρ²|ξ|²/2}:
∫w|h|² = 2πρ² ∬ e^{i x_0·(λ−λ′)} e^{−ρ²|λ−λ′|²/2} φ(λ)\overline{φ(λ′)} dσ(λ)dσ(λ′).
By the Schur test (symmetric kernel) this is ≤ 2πρ² ‖φ‖² sup_λ ∫ e^{−ρ²|λ−λ′|²/2}dσ(λ′). With λ′ = λ rotated by t ∈ [−π,π],
|λ−λ′| = 2|sin(t/2)| ≥ 2|t|/π, so the sup is ≤ (2π)^{−1}∫_ℝ e^{−2ρ²t²/π²}dt = √π/(2√2 ρ). Hence
∫_{D(x_0,ρ)}|h|² ≤ e^{1/2}∫w|h|² ≤ e^{1/2}π^{3/2}ρ‖φ‖²/√2. ∎

**Lemma P3 (Faber–Krahn area bound) [proved, from the cited Faber–Krahn inequality].** If u ∈ 𝒮, u ≢ 0, then every bounded
connected component Ω of {u ≠ 0} has area ≥ A_0 := π j_{0,1}² (> 18; j_{0,1} ≈ 2.405 is the first zero of J_0).
*Proof.* Say u > 0 on Ω; u = 0 on ∂Ω. For δ > 0 let v_δ := (u−δ)_+ on Ω, 0 elsewhere: Lipschitz with compact support
{u ≥ δ} ∩ Ω̄ ⊂ Ω, so v_δ ∈ H¹_0(Ω) and ∇v_δ = 1_{u>δ}∇u a.e. Integrating by parts, ∫|∇v_δ|² = ∫∇u·∇v_δ = ∫u v_δ =
∫v_δ² + δ∫v_δ. As δ ↓ 0, ∫v_δ² → ∫_Ω u² > 0 and δ∫v_δ ≤ δ∫_Ω u → 0, so λ_1(Ω) ≤ 1. Faber–Krahn (Chavel, *Eigenvalues in
Riemannian geometry*, Ch. IV) gives λ_1(Ω) ≥ π j_{0,1}²/|Ω|. ∎

**Lemma P4 (complex extension bound) [proved].** For u ∈ 𝒮 (extended to ℂ²), x, y ∈ ℝ², ρ > 0, |y| ≤ ρ/(96e):
|u(x + iy)| ≤ 2e^{ρ} sup_{D(x,ρ)}|u|.
*Proof.* P(x_1,x_2,x_3) := u(x_1,x_2)e^{x_3} is harmonic on ℝ³; after a rotation of the (x_1,x_2)-plane we may take
y = |y|e_1. The interior estimate for harmonic functions (Evans, *PDE*, §2.2, Thm 7: |D^βP(p)| ≤ (2^{n+1}nk)^k
(α(n)r^{n+k})^{−1}‖P‖_{L¹(B(p,r))}, |β| = k, n = 3) gives |∂_1^k u(x)| = |∂_1^k P(x,0)| ≤ (48k/ρ)^k e^{ρ} sup_{D(x,ρ)}|u|.
The function s ↦ u(x + s e_1) (s ∈ ℂ) is entire with Taylor coefficients ∂_1^k u(x)/k!, so, using k^k/k! ≤ e^k,
|u(x+iy)| ≤ e^{ρ} sup_{D(x,ρ)}|u| Σ_k (48 e|y|/ρ)^k ≤ 2e^{ρ} sup_{D(x,ρ)}|u|. ∎

**Lemma P5 (regularity) [cited: Bulinskaya-type lemma, Azaïs–Wschebor, *Level Sets and Extrema of Random Processes and
Fields* (2009), Props. 6.11–6.12; used in the same way in N087 and N095].**
(F(x), ∇F(x)) ~ N(0, diag(1, ½, ½)) for every x (since J_0(r) = 1 − r²/4 + O(r⁴)), F ∈ C², so a.s. 0 is a regular value of F.
E_sing := (ℝ^ℕ ∖ Ω_0) ∪ {ζ ∈ Ω_0 : 0 is a critical value of u_ζ} is a null set. For ζ ∉ E_sing, Z(u_ζ) is a smooth
1-manifold, its bounded components are smooth Jordan curves, and every compact set meets finitely many components.
Moreover |∇F(x)|² is exponential with mean 1, so P(|∇F(x)| ≤ B) = 1 − e^{−B²} ≤ B², and P(|F(x)| ≤ A) ≤ A.

**Lemma P6 (planar Jordan-curve counting) [proved].** Let u ∈ 𝒮, 0 a regular value. For a bounded component Γ write ins(Γ)
for the bounded component of ℝ² ∖ Γ. (a) There is a nodal domain Ω(Γ) ⊂ ins(Γ) with Γ ⊂ ∂Ω(Γ). (b) Γ ↦ Ω(Γ) is injective.
(c) ins(Γ) ⊂ conv(Γ). Consequently, for every open G, #{Γ : ins(Γ) ⊂ G} ≤ |G|/A_0; in particular
#{Γ ⊂ G} ≤ |G|/A_0 for convex open G, and N(R;u) ≤ R²/j_{0,1}².
*Proof.* (a) ∇u ≠ 0 on Γ, so a one-sided open collar of Γ inside ins(Γ) is connected and contained in {u ≠ 0}; it lies in one
nodal domain Ω(Γ), which is connected, disjoint from Γ and meets ins(Γ), so Ω(Γ) ⊂ ins(Γ); Γ lies in the closure of the collar.
(b) If Ω(Γ_1) = Ω(Γ_2) = Ω with Γ_1 ≠ Γ_2, then Γ_2 ⊂ ∂Ω ⊂ ins(Γ_1) ∪ Γ_1, so Γ_2 ⊂ ins(Γ_1). The set Γ_1 ∪ ext(Γ_1) is
connected, unbounded and disjoint from Γ_2, so it lies in ext(Γ_2); but Γ_1 ⊂ ∂Ω ⊂ ins(Γ_2) ∪ Γ_2 — a contradiction.
(c) A point outside conv(Γ) lies in an open half-plane disjoint from Γ, which is connected and unbounded, hence in ext(Γ).
The counting follows from (a), (b) and Lemma P3 (the Ω(Γ) are disjoint, of area ≥ A_0, inside G). ∎

### 6.4 The net (replaces the 1/n-net of N087)
Fix R ≥ R_0 (R_0 a large absolute constant) and put R_+ := R + 40. Let {z_i}_{i∈I} be a maximal 1-separated subset of
D̄(R_+) and D_i := D̄(z_i, 1) (they cover D̄(R_+)). The discs D(z_i, ½) are disjoint, so
#{i : |x − z_i| < r} ≤ M_r := (2r+1)² for all x, and |I| ≤ (2R_+ + 3)² ≤ 9R².
**(S_r) [proved].** For a ∈ ℓ² and 1 ≤ r ≤ 40: Σ_{i∈I} H^{(r)}_{h_a}(z_i)² ≤ M_r ∫_{D(R_+ + r)} h_a² ≤ 14 M_r R ‖a‖²
(Lemma P2, R ≥ 80). Also E H^{(r)}_F(x)² = πr² for every x.

## 7. Stability and counting in D(R)

**Lemma 2 (local stability; N087 Lemma 2 on ℝ²) [proved — audit pending; the proof is N087's with S² → ℝ² and "component" →
"bounded component"].** Let F_1 ∈ C^∞(ℝ²), G ∈ C(ℝ²), μ, ν > 0. Let 𝒮 be the set of bounded components Γ of Z(F_1) such
that, with W_Γ := {x : d(x,Γ) < μ/ν}, (a) every x ∈ W_Γ has |F_1(x)| > μ or |∇F_1(x)| > ν, and (b) sup_{W_Γ}|G| < μ.
Then there are pairwise distinct bounded components C_Γ (Γ ∈ 𝒮) of Z(F_1 + G) with C_Γ ⊂ W_Γ.
*Proof.* Fix Γ ∈ 𝒮. By (a), |∇F_1| > ν on Γ, so Γ is a compact smooth closed curve. V := W_Γ ∩ {|F_1| < μ} is open,
|∇F_1| > ν on V, and X := ∇F_1/|∇F_1|² is smooth on V with |X| < 1/ν and XF_1 ≡ 1.
*Step 1 (flow box).* For p ∈ Γ let φ_p be the maximal integral curve of X in V with φ_p(0) = p, on (s_−, s_+). Then
F_1(φ_p(s)) = s and length(φ_p([0,s])) < |s|/ν. If s_+ < μ, finite length gives φ_p(s) → q as s ↑ s_+, with
F_1(q) = s_+ ∈ (−μ, μ) and d(q,Γ) ≤ s_+/ν < μ/ν, so q ∈ V and the curve extends — a contradiction. So s_± reach ±μ.
Ψ(p,s) := φ_p(s) on Γ × (−μ,μ) is smooth, injective (apply F_1, then flow back) and a local diffeomorphism (∂_sΨ = X is
transversal to the level curve, the flow maps T_pΓ onto its tangent line). So A_Γ := Ψ(Γ × (−μ,μ)) is open, connected,
A_Γ ⊂ W_Γ ∩ {|F_1| < μ}, A_Γ ∩ Z(F_1) = Γ.
*Step 2.* If Ψ(p_k,s_k) → x with |F_1(x)| < μ then s_k → F_1(x) and, Γ being compact, p_k → p along a subsequence, so
x = Ψ(p, F_1(x)) ∈ A_Γ. Thus A_Γ is a connected component of {|F_1| < μ}, and A_Γ ∩ A_{Γ′} = ∅ for Γ ≠ Γ′.
*Step 3.* With μ′ := sup_{W_Γ}|G| < μ, s ↦ (F_1+G)(Ψ(p,s)) = s + G(Ψ(p,s)) is > 0 on (μ′,μ) and < 0 on (−μ,−μ′). So
Z(F_1+G) ∩ A_Γ ≠ ∅ and Z(F_1+G) ∩ A_Γ ⊂ K_Γ := Ψ(Γ × [−μ′,μ′]), a compact subset of A_Γ. A component C of Z(F_1+G) meeting
A_Γ satisfies C ∩ A_Γ = C ∩ K_Γ, open and closed in C, so C ⊂ K_Γ: C =: C_Γ is compact and C_Γ ⊂ A_Γ ⊂ W_Γ. The A_Γ are
disjoint, so the C_Γ are distinct. ∎

**Lemma G (zeros on the unit grid; replaces (Len)) [proved — audit pending].** For an integer line ℓ ∈ {x_1 = k} ∪ {x_2 = k}
(k ∈ ℤ, |k| < R) count the points of Z(u) ∩ ℓ ∩ D(R); let Z_grid(R;u) be the total over these ≤ 4R + 2 lines. Let
E_grid(R) := {ζ ∈ Ω_0 : |u_ζ(k,0)| ≤ e^{−2R} or |u_ζ(0,k)| ≤ e^{−2R} for some k ∈ ℤ, |k| < R}
  ∪ {ζ ∈ Ω_0 : ∫_{D(526R)} u_ζ² > e^{2R}}.
Then (i) Z_grid(R;u_ζ) ≤ C_G R², C_G := 3100, for ζ ∈ Ω_0 ∖ E_grid(R); (ii) P(E_grid(R)) ≤ e^{−R} (R ≥ R_0).
*Proof.* (i) Take the line x_1 = k and G(w) := u(k, w), w ∈ ℂ — entire, |G(0)| = |u(k,0)| > e^{−2R}. For |w| ≤ 2R write
w = s + iτ, so (k,w) = (k,s) + i(0,τ) with |(k,s)| < 3R and |τ| ≤ 2R ≤ 522R/(96e). Lemma P4 with ρ = 522R, then Lemma P1:
|G(w)| ≤ 2e^{522R} sup_{D(525R)}|u| ≤ 2e^{522R}C_0(∫_{D(526R)}u²)^{1/2} ≤ 2C_0e^{523R}.
Jensen's formula gives n(R) log 2 ≤ ∫_R^{2R} n(t)dt/t ≤ log max_{|w|=2R}|G| − log|G(0)| ≤ 525R + log(2C_0), where n(t) counts the
zeros of G in {|w| ≤ t}. Every point (k,t) ∈ Z(u) ∩ D(R) has |t| < R, so this line carries ≤ 760R of them (R ≥ R_0).
Horizontal lines: G(w) := u(w,k). Summing, Z_grid ≤ (4R+2)·760R ≤ 3100R².
(ii) F(k,0), F(0,k) ~ N(0,1), so each of the ≤ 4R+2 small-value events has probability ≤ e^{−2R}; by Markov
P(∫_{D(526R)}F² > e^{2R}) ≤ π(526R)²e^{−2R}. The sum is ≤ e^{−R} for R ≥ R_0. ∎

**Lemma 3′ (counting near a finite set; replaces N087 Lemma 3) [proved — audit pending].** There is an absolute C_7 such that
for ζ ∈ Ω_0 ∖ (E_sing ∪ E_grid(R)), u = u_ζ, and every finite P ⊂ ℝ² with 1 ≤ #P = m:
#{bounded components Γ ⊂ D(R) of Z(u) : d(Γ, P) < 2} ≤ C_7 m^{1/3} R^{4/3}.
*Proof.* (Large.) Let L ≥ 4 and Γ ⊂ D(R), diam Γ ≥ L. Some coordinate projection x_i(Γ) is an interval [a,b] with
b − a ≥ L/√2, and (a,b) contains ≥ L/√2 − 1 ≥ L/4 integers k, all with |k| < R. Γ meets each line {x_i = k} in ≥ 2 points
of D(R) (each of the two arcs of Γ joining a point with x_i = a to a point with x_i = b crosses it). The components are
disjoint, so #{Γ ⊂ D(R): diam Γ ≥ L} ≤ Z_grid/(2·L/4) ≤ 2C_GR²/L (Lemma G). (Small.) If diam Γ < L and d(Γ, z) < 2 then conv(Γ) ⊂ D(z, L+2), so by Lemma P6 at most π(L+2)²/A_0
such Γ per z ∈ P. (Choice.) If m ≤ R²/64, take L := (R²/m)^{1/3} ≥ 4: the total is ≤ (2.25π/A_0)mL² + 2C_GR²/L =
(2.25π/A_0 + 2C_G) m^{1/3}R^{4/3}. If m > R²/64: the total is ≤ N(R;u) ≤ πR²/A_0 ≤ (4π/A_0) m^{1/3}R^{4/3}. ∎

*Remark.* On S², N087 Lemma 3 used Bezout (Len: total length ≤ Cn). In the plane there is no deterministic bound (Priya §2.2:
J_k(r)cos kθ has length ≥ 2kR in D(R)); Lemma G replaces it by a bound on grid zeros that fails with probability ≤ e^{−R},
which is far below every other exceptional probability. Jensen's formula on grid edges for a complexified planar field was
sketched (unaudited) in our N095 work (`targets/nodal-concentration-bf/constructor_A.md` §8(i), with Borell–TIS); here it is
used along whole grid lines, with the deterministic exponential-type bound of Lemma P4, to count crossings of large components.

**Lemma B (boundary layer; new in the plane) [proved — audit pending].** For ζ ∈ Ω_0 ∖ (E_sing ∪ E_grid(R)):
N(R;u_ζ) − N(R−1;u_ζ) ≤ C_B R^{3/2}, C_B := 2C_G + 4π/A_0.
*Proof.* The difference counts components Γ ⊂ D(R) with Γ ⊄ D(R−1). Put L := √R ≥ 4. Those with diam Γ ≥ L number
≤ 2C_GR²/L = 2C_GR^{3/2} (proof of Lemma 3′). If diam Γ < L, Γ contains x_Γ with |x_Γ| ≥ R−1, so
ins(Γ) ⊂ conv(Γ) ⊂ D(R) ∩ D(x_Γ, L) ⊂ 𝒜 := {R − 1 − L < |x| < R}, |𝒜| ≤ 2π(L+1)R ≤ 4πR^{3/2}; Lemma P6 gives
≤ 4πR^{3/2}/A_0 of them. ∎

**Lemma 4′ (cells where a Cameron–Martin shift is large) [proved].** For a ∈ ℓ², α > 0:
#{i ∈ I : max_{D_i}|h_a| ≥ α} ≤ 14 M_2 C_0² R‖a‖²/α².
*Proof.* For y ∈ D_i, D(y,1) ⊂ D(z_i,2), so |h_a(y)| ≤ C_0H^{(1)}_{h_a}(y) ≤ C_0H^{(2)}_{h_a}(z_i) (Lemma P1); each counted i
has H^{(2)}_{h_a}(z_i)² ≥ α²/C_0²; apply (S_2). ∎

## 8. The exceptional set E_nd (planar Proposition 5′)
A point x is **α-critical** for u if |u(x)| ≤ α and |∇u(x)| ≤ α. For α > 0, δ ∈ (0, ½] let
E_nd(α,δ) := {ζ ∈ Ω_0 : at least δR² cells D_i (i ∈ I) contain an α-critical point of u_ζ}.

**Proposition 5′ [proved — audit pending].** There are absolute R_0, c_5 > 0 and, for δ ∈ (0,½], a threshold
α_*(δ) ≥ c δ/log(e/δ) such that for R ≥ R_0 and 0 < α ≤ α_*(δ):
P(E_nd(α,δ)) ≤ 3 exp(−c_5 δ³R/log²(e/δ)).

*Constants.* c_2 := 1/M_9 = 1/361, δ′ := c_2δ/4. Let H := H^{(2)}_F(0). By Lemma P2, H is Lipschitz along ℓ² with constant
√14, and EH² = 4π, so its median is ≤ m_2 := √(8π) and (GC′) gives P(H > m_2 + t) ≤ e^{−t²/28}; hence, for s ≥ m_2,
E(H−s)_+² = ∫_0^∞ 2t P(H > s+t)dt ≤ 28 e^{−(s−m_2)²/28}. Put
K_2 := 2m_2 + 2√(28 log(36/δ′)) (≍ √log(e/δ)), K := C_0K_2, λ := (c_2δ/(128K))^{1/2}, γ := λ/K,
α_* := c_2δ/(256K²), η := α_*, η_0 := η/C_0, τ² := c_2δRη_0²/56.

*Step 1 (local amplitude is large at few separated places).* Let E_A be the set of ζ ∈ Ω_0 for which there are ≥ δ′R²
points y_j ∈ D̄(R_+ + 2), pairwise ≥ 2 apart, with H^{(1)}_{u_ζ}(y_j) ≥ K_2 (a closed condition on u_ζ). Put
Ψ(ζ) := ‖(H^{(2)}_{u_ζ} − K_2/2)_+‖_{L²(D(R_+ + 3))}. Since |x_+ − y_+| ≤ |x−y| and H^{(2)}_u − H^{(2)}_v ≤ H^{(2)}_{u−v},
|Ψ(ζ+a) − Ψ(ζ)| ≤ ‖H^{(2)}_{h_a}‖_{L²(D(R_+ + 3))} ≤ (4π ∫_{D(R_+ + 5)} h_a²)^{1/2} ≤ (56πR)^{1/2}‖a‖ (Lemma P2).
On E_A: for x ∈ D(y_j,1), D(x,2) ⊃ D(y_j,1), so (H^{(2)}_u(x) − K_2/2)_+ ≥ K_2/2; the discs D(y_j,1) are disjoint and lie in
D(R_+ + 3), so Ψ ≥ (K_2/2)(πδ′)^{1/2}R. By stationarity, EΨ² = π(R+43)² E(H − K_2/2)_+² ≤ 4πR²·28·δ′/36, so the median of Ψ is
≤ (2EΨ²)^{1/2} = (56πδ′/9)^{1/2}R ≤ (K_2/4)(πδ′)^{1/2}R (as K_2 ≥ 2m_2 > 10). By (GC′),
P(E_A) ≤ exp(−(K_2²πδ′R²/16)/(2·56πR)) = exp(−K_2²δ′R/1792) ≤ exp(−δR/26000).

*Step 2 (separated α-critical points).* Let ζ ∈ 𝔉 := E_nd(α,δ) ∖ E_A, u := u_ζ. Greedily select bad cells with centres
pairwise ≥ 9 apart; each choice discards ≤ M_9 = 361 cells, so we get m ≥ c_2δR² α-critical points x_j ∈ D_{i_j}, pairwise
≥ 7 apart, in D̄(R_+ + 1). Let J_1 := {j : max_{D̄(x_j,1)} H^{(1)}_u ≥ K_2}. The maximizers y_j ∈ D̄(x_j,1) ⊂ D̄(R_+ + 2) are
pairwise ≥ 5 apart, so ζ ∉ E_A forces |J_1| < δ′R² = c_2δR²/4. For j ∉ J_1, |∇²u| ≤ C_0H^{(1)}_u < K on D̄(x_j,1) (Lemma P1).

*Step 3 (perturbation).* Let a ∈ ℓ², ‖a‖ ≤ τ, h := h_a, J_2 := {j : H^{(2)}_h(x_j) ≥ η_0}. The discs D(x_j,2) are disjoint
and lie in D(R_+ + 3), so Σ_j H^{(2)}_h(x_j)² ≤ ∫_{D(R_+ + 3)}h² ≤ 14R‖a‖² and |J_2| ≤ 14Rτ²/η_0² = c_2δR²/4. For j ∉ J_2
and y ∈ D̄(x_j,1): |h(y)|, |∇h(y)| ≤ C_0H^{(1)}_h(y) ≤ C_0H^{(2)}_h(x_j) < η. Let J_3 := [m] ∖ (J_1 ∪ J_2), |J_3| ≥ c_2δR²/2.

*Step 4 (Taylor, flat).* For j ∈ J_3 and y ∈ D̄(x_j,γ) (γ ≤ 1), Taylor's formula on the segment [x_j,y] gives
|u(y)| ≤ α + αγ + Kγ²/2 and |∇u(y)| ≤ α + Kγ; hence v := u + h satisfies |v(y)| ≤ A := α(1+γ) + Kγ²/2 + η and
|∇v(y)| ≤ B := α + Kγ + η. The discs D(x_j,γ), j ∈ J_3, are disjoint and lie in D(R_+ + 2), so
|{x ∈ D(R_+ + 2) : |v(x)| ≤ A, |∇v(x)| ≤ B}| ≥ (c_2δR²/2)·πγ².

*Step 5 (Gaussian isoperimetry).* Let U := {ζ ∈ Ω_0 : |{x ∈ D(R_+ + 2) : |u_ζ(x)| ≤ A, |∇u_ζ(x)| ≤ B}| ≥ c_2πδγ²R²/2} (Borel).
Steps 2–4 show 𝔉 + τB ⊂ U. By Markov, Fubini, stationarity and Lemma P5 (F(0) ⊥ ∇F(0)),
P(U) ≤ π(R+42)²·A·B²/(c_2πδγ²R²/2) ≤ 8AB²/(c_2δγ²). Now α + η ≤ 2α_* ≤ λ/K ≤ λ (as c_2δ/(128K) ≤ 1), so B ≤ 2λ;
γ = λ/K ≤ 1; A ≤ 3α_* + Kγ²/2 = 3c_2δ/(256K²) + c_2δ/(256K²) = c_2δ/(64K²). Hence AB² ≤ c_2δλ²/(16K²) = c_2δγ²/16 and
P(U) ≤ ½. (Lévy′) gives P(𝔉) ≤ 2e^{−τ²/8}, and
τ² = c_2δRα_*²/(56C_0²) = c_2³δ³R/(56·256²·C_0⁶K_2⁴) ≥ c δ³R/log²(e/δ).
With Step 1: P(E_nd(α,δ)) ≤ 2e^{−τ²/8} + e^{−δR/26000} ≤ 3exp(−c_5δ³R/log²(e/δ)). For α < α_*, E_nd(α,δ) ⊂ E_nd(α_*,δ). ∎

*Remarks.* (1) This is N087 Proposition 5 verbatim in structure (credit: NS 2009 §4.3–4.4 for the scheme; N087 for the
Hessian-truncation Step 1, which turns NS's δ⁵ into δ³/log²). The planar inputs are only Lemma P1 (mean value),
Lemma P2 (Agmon–Hörmander, in Steps 1 and 3) and Gaussian isoperimetry on ℓ² (Steps 1 and 5); Step 4 is simpler than on S²
(no curvature terms). (2) The audit fix F1 of N087 (the Lévy radius) is not needed: 𝔉 + τB ⊂ U is shown directly, and (Iso)
is applied to the Borel set 𝔉 itself.

## 9. Multiplicity, and the concentration theorem

**Lemma J (zeros on a circle; N087) [proved — standard: Jensen + two-constants theorem].** Let s := 1/100,
𝒜 := {e^{−2s} < |w| < e^{2s}}. There is an absolute C_J such that if G is holomorphic on 𝒜, |G| ≤ M on 𝒜 and
m := max_{|w|=1}|G| > 0, then G has at most C_J log(M/m) zeros on {|w| = 1}.
*Proof (N087).* Let r_J := 1 − e^{−2s}; for |w_j| = 1, D(w_j, r_J) ⊂ 𝒜. Let μ_j := max_{D̄(w_j, r_J/4)}|G|, attained at w*. As
D(w*, 3r_J/4) ⊂ D(w_j, r_J), Jensen gives ≤ log(M/μ_j)/log 2 zeros in D(w*, 3r_J/8) ⊃ D(w_j, r_J/8). Lower bound for μ_j: let
|w_0| = 1, |G(w_0)| = m. If w_0 ∈ D̄(w_j, r_J/4), μ_j ≥ m. Otherwise the two-constants theorem for the subharmonic log|G| on
𝒜 ∖ D̄(w_j, r_J/4) gives log m ≤ ω log μ_j + (1−ω) log M, where ω is the harmonic measure of ∂D(w_j, r_J/4) at w_0; by rotation
invariance and compactness ω ≥ ω_0(s) > 0, so log(M/μ_j) ≤ ω_0^{−1}log(M/m). Covering the unit circle by
k = ⌈16π/r_J⌉ + 1 discs D(w_j, r_J/8) gives ≤ k log(M/m)/(ω_0 log 2) zeros. ∎ (C_J is absolute but astronomically large; see
the N087 blind check. Irrelevant for exponents.)

For u ∈ 𝒮 and z ∈ ℝ² let K_0(u;z) := #{components Γ of Z(u) with d(Γ,z) < 2} and
s_A(u;z) := max{|u(x)| : 2 ≤ |x − z| ≤ 3}.

**Lemma 7′ (local Bezout bound, planar) [proved — audit pending].** There are absolute C_10, C_11 such that for
ζ ∈ Ω_0 ∖ E_sing, u = u_ζ, z ∈ ℝ² and r ∈ [2,3] with m_r := max_{∂D(z,r)}|u| > 0:
K_0(u;z) ≤ C_10 + C_11 log(sup_{D(z,20)}|u|/m_r).
*Proof.* (i) Components Γ ⊂ D(z,r): by Lemma P6, at most πr²/A_0 ≤ 9/j_{0,1}² < 2 of them, i.e. at most 1.
(ii) Every other component meeting D(z,2) ⊂ D(z,r) meets ∂D(z,r); so their number is ≤ Z_r := #(Z(u) ∩ ∂D(z,r)).
(iii) φ ↦ u(z + r(cos φ, sin φ)) is entire in φ ∈ ℂ and 2π-periodic, so G(e^{iφ}) := u(z + r(cos φ, sin φ)) defines a function
holomorphic on ℂ ∖ {0}; its zeros on |w| = 1 are exactly the points of Z(u) ∩ ∂D(z,r), and max_{|w|=1}|G| = m_r. For
φ = φ_1 + iφ_2 with |φ_2| < 2s = 0.02: z + r(cos φ, sin φ) = x + iy with x = z + r cosh φ_2 (cos φ_1, sin φ_1),
y = r sinh φ_2 (−sin φ_1, cos φ_1), so |x − z| ≤ 3.001 and |y| ≤ 3 sinh 0.02 < 0.0601 < 16/(96e). Lemma P4 with ρ = 16:
|G| ≤ 2e^{16} sup_{D(x,16)}|u| ≤ 2e^{16} sup_{D(z,20)}|u| on 𝒜. Lemma J: Z_r ≤ C_J log(2e^{16}sup_{D(z,20)}|u|/m_r).
Hence C_10 := 1 + C_J(16 + log 2), C_11 := C_J. ∎
(This is N087 Lemma 7 with the harmonic-polynomial extension t^n|u(ω)| replaced by the harmonic lift of Lemma P4; the N087
audit fix F2 (geometry of the complexified circle) is the explicit computation of x and y above.)

**Lemma 8′ (small ball on the annulus) [proved — audit pending].** For each integer m ≥ 1 there is C_m^{sb} such that for all
z ∈ ℝ² and η > 0: P(s_A(F;z) ≤ η) ≤ C_m^{sb} η^m.
*Proof.* Let x_j := z + (5/2)(cos(2πj/m), sin(2πj/m)), j = 1..m (distinct points of the annulus). The covariance matrix
Σ := (J_0(|x_j − x_k|)) does not depend on z. It is positive definite: Σ c_j c̄_k J_0(|x_j − x_k|) = ∫|Σ_j c_j e^{i x_j·λ}|²dσ(λ),
and if Σ_j c_j e^{i x_j·λ(ψ)} vanished for all real ψ, then, being entire in ψ, it would vanish on ψ_0 + it (t ∈ ℝ) for every
ψ_0; there x_j·λ(ψ_0 + it) = (x_j·λ(ψ_0)) cosh t + i (x_j·λ(ψ_0 + π/2)) sinh t, so |e^{i x_j·λ(ψ_0+it)}| =
e^{−b_j sinh t} with b_j := x_j·λ(ψ_0 + π/2). Choosing ψ_0 so that the b_j are pairwise distinct (each pair excludes two
values of ψ_0), the term with the smallest b_j dominates all others as t → ∞, so its coefficient vanishes; inductively all
c_j = 0. Hence P(s_A ≤ η) ≤ P(max_j |F(x_j)| ≤ η) ≤ (2η)^m (2π)^{−m/2}(det Σ)^{−1/2}. ∎
(Same as N087 Lemma 8 but simpler: the covariance is exactly J_0, so no Mehler–Heine limit and no n_m threshold.)

**Lemma 9′ (few cells with a small annular maximum) [proved — audit pending].** For m ≥ 1 and θ′ ∈ (0,1] let
η_m(θ′) := ½(θ′/(36 C_m^{sb}))^{1/m} and E_small(θ′) := {ζ ∈ Ω_0 : #{i ∈ I : s_A(u_ζ; z_i) ≤ η_m(θ′)} ≥ θ′R²}. Then
P(E_small(θ′)) ≤ 2exp(−c′ θ′ η_m(θ′)² R) with c′ := 1/(8·28·M_4·C_0²).
*Proof.* Write η := η_m(θ′), τ_s² := θ′η²R/(28M_4C_0²). Let ζ ∈ E_small(θ′) and ‖a‖ ≤ τ_s, h := h_a. For y ∈ D̄(z_i,3),
|h(y)| ≤ C_0H^{(1)}_h(y) ≤ C_0H^{(4)}_h(z_i), so by (S_4) #{i : max_{D̄(z_i,3)}|h| ≥ η} ≤ 14M_4C_0²Rτ_s²/η² = θ′R²/2. On the
remaining ≥ θ′R²/2 cells, s_A(u_ζ + h; z_i) ≤ 2η. So E_small(θ′) + τ_sB ⊂ U := {#{i : s_A(u;z_i) ≤ 2η} ≥ θ′R²/2}, and by
Markov and Lemma 8′, P(U) ≤ |I|·C_m^{sb}(2η)^m/(θ′R²/2) ≤ 9R²·θ′/36·2/(θ′R²) = ½. (Lévy′) gives P(E_small) ≤ 2e^{−τ_s²/8}. ∎

**Lemma 10′ (few cells with a large local maximum) [proved — audit pending].** For θ′ ∈ (0,1] let
K_3(θ′) := 2m_{22} + 2ℓ_{22}√(2 log(30/θ′)), m_{22} := √(968π), ℓ_{22} := √154, and
B_big(u) := {i ∈ I : sup_{D̄(z_i,20)}|u| ≥ C_0K_3(θ′)}, E_big(θ′) := {ζ ∈ Ω_0 : #B_big(u_ζ) ≥ θ′R²}. Then
P(E_big(θ′)) ≤ exp(−c_{10}θ′R), c_{10} := (2m_{22})²/(144·2·6776) > 0, for R ≥ R_0.
*Proof.* Write K_3 = K_3(θ′). If i ∈ B_big then for some y ∈ D̄(z_i,20), C_0K_3 ≤ |u(y)| ≤ C_0H^{(1)}_u(y) ≤ C_0H^{(21)}_u(z_i),
so H^{(22)}_u ≥ H^{(21)}_u(z_i) ≥ K_3 on D(z_i,1). Let Ψ(ζ) := ‖(H^{(22)}_{u_ζ} − K_3/2)_+‖_{L²(D(R_+ + 1))}; as in Prop. 5′ Step 1,
‖H^{(22)}_{h_a}‖²_{L²(D(R_+ + 1))} ≤ π·22²·∫_{D(R_+ + 23)}h_a² ≤ 484π·7(R+63)‖a‖², so Ψ is Lipschitz along ℓ² with
constant ≤ (6776πR)^{1/2}. Each point lies in ≤ M_1 = 9 discs D(z_i,1),
so on E_big(θ′), Ψ² ≥ θ′R²·π·(K_3²/4)/9, i.e. Ψ ≥ (K_3/6)(πθ′)^{1/2}R. Let H := H^{(22)}_F(0): Lipschitz constant ℓ_{22}
(Lemma P2), EH² = 484π, median ≤ m_{22}, so E(H−s)_+² ≤ 2ℓ_{22}²e^{−(s−m_{22})²/(2ℓ_{22}²)} for s ≥ m_{22}; at s = K_3/2 this is
2ℓ_{22}²θ′/30. Hence median Ψ ≤ (2EΨ²)^{1/2} ≤ (2·4πR²·2ℓ_{22}²θ′/30)^{1/2} ≤ (K_3/12)(πθ′)^{1/2}R, because
4ℓ_{22}/√30 ≤ 2m_{22}/12 ≤ K_3/12 (numerically 9.06 ≤ 9.19). By (GC′),
P(E_big) ≤ exp(−(K_3²πθ′R²/144)/(2·6776πR)) ≤ exp(−c_{10}θ′R). ∎

**Proposition 11′ (multiplicity lemma, planar) [proved — audit pending].** Fix an integer m ≥ 1, θ ∈ (0,½], R ≥ R_0, and let
E_ML(θ) := E_small(θ³) ∪ E_big(θ³) ∪ E_grid(R) ∪ E_sing. Then
P(E_ML(θ)) ≤ 2exp(−c_m θ^{3+6/m}R) + exp(−c_{10}θ³R) + e^{−R},
and there is C_m^{ML} such that for ζ ∉ E_ML(θ), u = u_ζ, and every S ⊂ I with |S| ≤ θR²:
#{bounded components Γ ⊂ D(R) of Z(u) : d(Γ, z_i) < 2 for some i ∈ S} ≤ C_m^{ML} θ log(e/θ) R².
*Proof.* Probability: Lemmas 9′ (with θ′η_m(θ′)² ≍_m θ^{3+6/m}), 10′, G, P5. Counting: Bad := {i : s_A(u;z_i) ≤ η_m(θ³)} ∪ B_big(u)
has |Bad| < 2θ³R². For i ∈ S ∖ Bad choose r ∈ [2,3] with max_{∂D(z_i,r)}|u| = s_A(u;z_i) > η_m(θ³); Lemma 7′ gives
K_0(u;z_i) ≤ C_10 + C_11 log(C_0K_3(θ³)/η_m(θ³)) =: k_0 ≤ C′_m log(e/θ). If S ∩ Bad ≠ ∅, Lemma 3′ with P = {z_i : i ∈ S ∩ Bad}
bounds the components near S ∩ Bad by C_7(2θ³R²)^{1/3}R^{4/3} ≤ 1.26 C_7 θR². Total ≤ (k_0 + 1.26C_7)θR². ∎
(Credits: N087 Prop. 11 — the combination "local Bezout + small ball + Lévy-robust counting + global counting for the
exceptional cells"; the planar global counting is Lemma 3′.)

**Theorem C′ (concentration for the RPW, ε^{3+γ}) [proved — audit pending].** For every integer m ≥ 3 there are c_m > 0,
C′_m < ∞ such that for all R ≥ 1 and ε ∈ (0,1), with m_R a median of N(R),
P(|N(R) − m_R| > εR²) ≤ C′_m exp(−c_m ε^{3+6/m}R/log⁵(e/ε)).
*Proof.* Let R ≥ R_0 and ε ≥ ε_R := 4C_B R^{−1/2} first. Put θ := ε/(A log(e/ε)) with A = A(m) so large that
C_m^{ML}θ log(e/θ) ≤ ε/4 (possible since log(e/θ) ≤ (2 + log A)log(e/ε)); δ := θ/2; α := α_*(δ) (Prop. 5′);
ρ² := θRα²/(28M_2C_0²); E := E_nd(α,δ) ∪ E_ML(θ).
*Stability claim:* if ζ ∈ Ω_0 ∖ E and ‖a‖ ≤ ρ then N(R; u_ζ + h_a) ≥ N(R; u_ζ) − εR²/2.
Let f := u_ζ, g := h_a, B_f := {i : D_i contains an α-critical point of f} (|B_f| < δR² = θR²/2), B_g := {i : max_{D_i}|g| ≥ α}
(|B_g| ≤ 14M_2C_0²Rρ²/α² = θR²/2, Lemma 4′), B := B_f ∪ B_g. Let Γ ⊂ D(R−1) be a component of Z(f) with d(Γ,z_i) ≥ 2 for all
i ∈ B, and W_Γ := {d(·,Γ) < 1} ⊂ D(R). Each x ∈ W_Γ lies in some D_i, and |z_i − Γ| < 2, so i ∉ B: x is not α-critical for f
and |g(x)| ≤ max_{D_i}|g| < α. Finitely many cells cover W_Γ, so sup_{W_Γ}|g| < α. Lemma 2 (μ = ν = α) gives distinct
components C_Γ ⊂ W_Γ ⊂ D(R) of Z(f+g). Therefore, by Lemma B and Prop. 11′ (S = B),
N(R;f+g) ≥ N(R−1;f) − C_m^{ML}θlog(e/θ)R² ≥ N(R;f) − C_BR^{3/2} − εR²/4 ≥ N(R;f) − εR²/2.
*Concentration:* let F_+ := {N(R) > m_R + εR²}, F_− := {N(R) < m_R − εR²}. By the claim, (F_+ ∖ E) + ρB ⊂ {N(R) > m_R}, a set of
probability ≤ ½, so P(F_+ ∖ E) ≤ 2e^{−ρ²/8} (Lévy′). If ζ ∈ F_−, ‖a‖ ≤ ρ and ζ + a ∉ E, the claim applied at ζ + a with
shift −a gives N(R;u_{ζ+a}) ≤ N(R;u_ζ) + εR²/2 < m_R; so F_− + ρB ⊂ {N(R) < m_R} ∪ E. If P(E) ≤ ¼, (Lévy′) gives
P(F_−) ≤ 2e^{−ρ²/8}; if P(E) > ¼ the final bound below is trivial. In all cases
P(|N(R) − m_R| > εR²) ≤ 4e^{−ρ²/8} + 4P(E).
*Exponents:* θ ≍_m ε/log(e/ε), log(e/θ) ≍ log(e/ε), α ≍ θ/log(e/θ). So ρ² ≍ θ³R/log²(e/θ) ≳_m ε³R/log⁵(e/ε);
P(E_nd) ≤ 3exp(−c δ³R/log²(e/δ)) ≤ 3exp(−c_m ε³R/log⁵(e/ε)); P(E_ML(θ)) ≤ 4exp(−c_m ε^{3+6/m}R/log^{3+6/m}(e/ε)), and
3 + 6/m ≤ 5. This proves the bound for R ≥ R_0, ε ≥ ε_R.
*Remaining ranges:* if ε < ε_R then ε^{3+6/m}R ≤ ε³R ≤ (4C_B)³R^{−1/2} ≤ (4C_B)³, and if R < R_0 the exponent is
≤ c_mR_0; in both cases the bound is ≥ 1 once C′_m ≥ exp(c_m((4C_B)³ + R_0)). ∎

## 10. The variance bound (step 3: tail integration as in N096 / N087 Cor. 13)

**Corollary V [proved — audit pending, given Theorem C′].** For every γ > 0 there is C_γ such that for all R ≥ 1
Var N(R) ≤ E(N(R) − m_R)² ≤ C_γ R^{10/3+γ}.
*Proof.* By Lemmas P5–P6, a.s. N(R) ≤ πR²/A_0 = R²/j_{0,1}² ≤ 0.18R², so m_R ∈ [0, 0.18R²] and |N(R) − m_R| ≤ 0.18R². Hence
E(N − m_R)² = R⁴∫_0^{0.18} 2ε P(|N − m_R| > εR²)dε (all ε used are < 1, as Theorem C′ requires).
Fix m ≥ 3, p := 3 + 6/m, and for R ≥ e² put ε_0 := K R^{−1/p}(log R)^{6/p} with K = K_m ≥ 1. The part ε ≤ ε_0 contributes
≤ ε_0²R⁴. For ε_0 ≤ ε < 0.18: ε ≥ R^{−1/p}, so log(e/ε) ≤ 1 + (log R)/p ≤ log R, and ε^pR ≥ K^p(log R)⁶; Theorem C′ gives
P(|N − m_R| > εR²) ≤ C′_m exp(−c_mK^p log R) ≤ C′_mR^{−4} once K^p ≥ 4/c_m. So this part contributes ≤ 0.04C′_m. Thus
E(N − m_R)² ≤ K²R^{4−2/p}(log R)^{12/p} + C′_m (if ε_0 ≥ 0.18 the bound 0.04R⁴ ≤ ε_0²R⁴ is immediate). Finally
4 − 2/p = 4 − 2m/(3m+6) = 10/3 + 4/(3m+6). Given γ > 0, choose m ≥ 3 with 4/(3m+6) ≤ γ/2 and absorb (log R)^{12/p} into
R^{γ/2}. For 1 ≤ R ≤ e² use E(N − m_R)² ≤ 0.04R⁴. ∎

**Remarks.**
1. *[heuristic, numerical evidence in §12] Effectivity.* The constants produced by this proof are not effective in a useful
   sense: C_m^{sb} in Lemma 8′ involves det Σ for m points on a circle of radius 5/2, which decays super-exponentially in m, so
   the c_γ produced here tend to 0 super-exponentially as γ → 0 (same caveat as N087 audit F5). The statement "for every
   γ > 0" must not be paraphrased as "ε^{3+o(1)}" with an explicit o(1).
2. *[proved — same proof; changes listed] Boxes.* The same bounds hold for the number of nodal components contained in the box
   Λ_R = (−R,R)² (BMM's N_⋆(R) at level 0): Lemma P6 applies as Λ_R is convex; in Lemma G count grid points in Λ_R (|k| < R and
   |t| < R, so the Jensen disc |w| ≤ R still contains them); in Lemma B the layer Λ_R ∖ Λ_{R−1−L} has area ≤ 8R(L+1); use a
   1-net of Λ_{R+40} (|I| ≤ CR²); N ≤ 4R²/A_0.
3. *[heuristic] The exponent 3 is the limit of this route* (as on S², N087 §8): the one-sided stability needs perturbations of
   CM-norm ρ with ρ² ≲ θα²R, θ ≍ ε (multiplicity), and the critical-point count (Step 5 of Prop. 5′, an area bound of order
   AB² ≍ α³) forces α ≲ δ ≍ ε; so ρ² ≲ ε³R and the variance exponent cannot go below 4 − 2/3 = 10/3 by this method.
   Reaching R³ (the order suggested by BMM22's lower bound at ℓ ≠ 0) or R² needs a genuinely two-sided (cancellation) argument.
4. *[heuristic — not rechecked line by line] Other monochromatic waves.* The proof uses: stationarity; spectral measure ν on
   the unit circle with bounded density (for Lemma P2: ∫e^{−ρ²|λ−λ′|²/2}dν(λ′) ≲ 1/ρ); compact spectral support (entire
   extension, Lemma P4); (F(0),∇F(0)) non-degenerate and independent; positive definiteness at m points (Lemma 8′, true when
   spt ν contains an arc). So Theorem C′ and Corollary V should extend to such F_ν (Priya's ω_ν(1/R) ≍ 1/R case).
5. *[proved — sub-case of the proof of Theorem C′] Which ingredient beats 7/2 (fallbacks for step 4 of the task).*
   (a) Without Prop. 11′ (count the components near B by Lemma 3′ alone: ≤ C_7θ^{1/3}R², so θ ≍ ε³, δ ≍ ε³, ρ² ≍ ε⁹R/log²)
   one gets the planar Theorem A′: c(ε) ≳ ε⁹/log²(e/ε) at rate R, which integrates only to Var ≲ R^{4−2/9} = R^{34/9}
   — **worse than 7/2**. (b) With Prop. 11′ and the small-ball exponent m of Lemma 8′, p = 3 + 6/m and Var ≲ R^{4−2/p+o(1)}:
   m = 6 gives exactly R^{7/2+o(1)}, and **m ≥ 7 is needed to beat 7/2** (m = 7: R^{3.482}; m = 12: R^{3.429+o(1)};
   m → ∞: R^{10/3+γ}). So the improvement rests on Lemma 7′ (local Bezout) + Lemma 8′ (small ball with m ≥ 7) + Lemma 9′.
6. *Truncation errors (task step 2).* No truncation of the field is used: the Gaussian measure is handled on the whole
   coefficient space (Gaussian isoperimetry on ℓ²). The only spatial truncation is the boundary layer of D(R) (Lemma B), with
   error C_BR^{3/2} ≤ εR²/4 when ε ≥ 4C_BR^{−1/2}; for smaller ε the bound of Theorem C′ is trivial. Every exceptional
   probability is exp(−c·ε^{power}·R) with power ≤ 3 + 6/m (up to logs), or ≤ e^{−R} (E_grid).

## 11. Novelty, credits, and what would change on the N225 sheet

### 11.1 Novelty (as far as we can tell, after the searches of §4)
| Claim | Tag | New? |
|---|---|---|
| Theorem C′: P(\|N(R) − m_R\| > εR²) ≤ C_γ e^{−c_γ ε^{3+γ}R} for the RPW | [proved — audit pending] | **new as far as we can tell** (best known: ε^{16}, Priya Thm 1.6) |
| Corollary V: Var N(R) ≤ C_γ R^{10/3+γ} | [proved — audit pending, given C′] | **new as far as we can tell** (best known: R^{7/2}, BMM 2025 Cor. 2) |
| Lemma G (grid zeros ≤ CR² off an e^{−R} event) | [proved — audit pending] | elementary (Jensen + exponential type); new in this use as far as we can tell |
| Lemma B (boundary layer ≤ CR^{3/2}) | [proved — audit pending] | elementary |
| Lemma 3′ (≤ C m^{1/3}R^{4/3} components near m points) | [proved — audit pending] | planar analogue of N087 Lemma 3 |
| Lemmas 2, 4′, 7′, 8′, 9′, 10′, Props. 5′, 11′ | [proved — audit pending] | transcriptions of N087 (credited); new as stated for the plane |
| Lemmas P1–P6, (Lévy′), (GC′), Lemma J | [proved] / [cited] | standard (credited) |
| Remark 3 (exponent 3 is the limit of the route) | [heuristic] | — |
| Remark 4 (other monochromatic waves) | [heuristic] | — |

### 11.2 Credits (every ingredient)
- **Nazarov–Sodin** (Amer. J. Math. 131 (2009) 1337–1357): the architecture — one-sided stability of the count under small
  perturbations + concentration of measure; exceptional sets via α-critical points.
- **Priya** (AIHP 62 (2026) 1926–1968; arXiv:2012.10302): the planar framework for the RPW — Radon Gaussian measure and its
  Cameron–Martin norm, Gaussian isoperimetry (her Result 3.6 = Bogachev Thm 4.3.3; Lemma 3.8), the comparison of the
  Cameron–Martin norm with local L² norms (her Lemma 5.1; our Lemma P2 is the RPW case with a short Schur-test proof), the
  recognition that the planar count is not deterministically semi-local and needs a probabilistic substitute (her Lemma 4.3);
  sharpness of the rate R (her Theorem 1.8).
- **N087 (this project; VERIFIED hostile + blind, `targets/nodal-concentration/AUDIT.md`, 2026-12-06)**: local stability (Lemma 2), Hessian truncation in the exceptional-set
  estimate (Prop. 5), the multiplicity lemma (Prop. 11) with local Bezout (Lemma 7), small ball (Lemma 8), Lévy-robust counting
  (Lemmas 9–10), and the parameter choice giving ε^{3+γ} (Theorem C). The present report transplants these to D(R).
- **N096 (this project)**: the tail-integration corollary and the R^{7/2}-type benchmark on S².
- **N095 (this project)**: the idea of Jensen's formula on grid edges for a complexified planar field (sketched there, A §8(i));
  used here in Lemma G to count grid crossings of large components (Lemma 3′, Lemma B).
- Classical: Agmon–Hörmander (J. Analyse Math. 30 (1976)); Faber–Krahn (Chavel, *Eigenvalues in Riemannian geometry*);
  Jensen's formula; the two-constants theorem; Evans, *PDE*, §2.2 Thm 7; Watson, *Bessel functions* (Neumann/Graf addition, Jacobi–Anger);
  Borell (1975), Sudakov–Tsirelson (1974), Bogachev (*Gaussian Measures*, Thm 4.3.3); Bulinskaya's lemma.
- **BMM** (AIHP 61 (2025), Cor. 2): the benchmark R^{7/2} that Corollary V improves; their covariance-formula method is different
  (it does not pass through concentration).

### 11.3 What would change on the N225 sheet (proposal for the coordinator; I did not edit the sheet)
- Header "Our progress": `No progress yet.` → `claimed, audit pending` (Q2, random plane wave, nodal level).
- "Previous results", item *Q2, long-range fields*: add Priya's concentration theorem — L. Priya M.E., AIHP 62 (2026),
  Theorem 1.6 (arXiv v1 numbering): P(|N_R/(πR²) − c_NS| > ε) ≤ A e^{−aε^{16}R} for the RPW (rate R sharp by her Theorem 1.8),
  which integrates to Var N(R) ≲ R^{4−1/8}, superseded by BMM25's R^{7/2}. Add the bibitem (DOI 10.1214/25-aihp1574).
- "Our progress" section (label `claimed, audit pending`): "For the random plane wave, for every γ > 0,
  P(|N(R;F) − m_R| > εR²) ≤ C_γ exp(−c_γ ε^{3+γ}R) (Theorem C′) and hence Var N(R;F) ≤ C_γ R^{10/3+γ} (Corollary V),
  improving R^{7/2} [BMM25, Cor. 2] at the nodal level. Method: Nazarov–Sodin/Priya concentration with the N087 local
  stability, Hessian truncation and multiplicity lemma, transplanted to D(R) via Agmon–Hörmander, Gaussian isoperimetry on
  the Cameron–Martin space ℓ², a grid-zero bound (Jensen + exponential type) and a boundary-layer lemma.
  See targets/plane-wave-variance/."
- After a successful audit: the sentence "So the order of Var N(R;F) for the random plane wave lies between R^η and
  R^{7/2}" becomes "… between R^η and R^{10/3+γ} (for every γ > 0; ours, at the nodal level)". BMM25's bound remains the best
  at levels ℓ ≠ 0. The literature status (PARTIALLY SOLVED) and "What remains" do not change: the order of the variance
  (conjecturally ≍ R³ or ≍ R²) is still open.

### 11.4 Checklist for the auditor (where errors would most likely hide)
1. §6.1: ℓ²-invariance of Ω_0 and the identity u_{ζ+a} = u_ζ + h_a (needed for every use of (Iso)); the claim ‖φ_a‖ = ‖a‖.
2. Lemma P2 constant and the Schur test (only "C ρ" matters).
3. Lemma G: the complexification ρ = 522R and the region D(526R) in E_grid; the Jensen count; P(E_grid) ≤ e^{−R}.
4. Lemma 3′ (Large): the crossing count 2·(L/4) per large component, and that crossing points lie on the lines counted by
   Z_grid.
5. Lemma B and its use in the stability claim (Γ ⊂ D(R−1) is needed so that C_Γ ⊂ D(R)); the threshold ε ≥ 4C_BR^{−1/2} and
   the trivial range below it.
6. Prop. 5′: Step 1 constants (median vs. lower bound on E_A, the margin K_2 ≥ 2m_2 > 10 vs. the needed 9.98 is tight but
   exact); Step 5 arithmetic AB² ≤ c_2δγ²/16.
7. Lemma 7′: complexified circle stays within |y| < 0.0601 and D(z,20); one component at most inside D(z,r).
8. Lemma 10′: the numerical margin 9.06 ≤ 9.19.
9. Theorem C′: the F_− direction (stability applied at ζ + a with shift −a) and the final 4e^{−ρ²/8} + 4P(E).
10. Corollary V: the choice of ε_0 and the exponent 4 − 2/p = 10/3 + 4/(3m+6).

## 12. Numerical checks [numerical — evidence only]
`code_A/check_constants.py` (1 core, `nice -n 10`, ≈5 s; output in `code_A/check_constants.out`, all 36 checks OK) verifies
every explicit number used above: C_AH = 6.4917 < 7; ∫_{D(ρ)}J_0² /ρ ≈ 2 and narrow spectral caps give ratio ≤ 1.99 (Lemma P2 is
not sharp, as expected); Graf's addition formula (FB1) to 1e−15; Var ∂_iF = ½; Φ^{−1}(¾) = 0.6745 and 2e^{−1.35²/8} = 1.59
(Lévy′); J_0(1) = 0.7652 (Lemma P1); A_0 = 18.168, 9/j_{0,1}² = 1.556 < 2, 1/j_{0,1}² = 0.173 (Lemmas P3, 7′, Cor. V);
522/(96e) = 2.0003, 525/log 2 = 757.4 and P(E_grid) ≤ e^{−R} at R = 100, 1000 (Lemma G); |I| ≤ 9R² (R ≥ 83); the Lemma 3′
inequalities at L = 4; the Prop. 5′ Step 1 margin 2.4944 ≤ 2.5066 and 3.865e−5 ≥ 3.846e−5; 3 sinh 0.02 = 0.0600 < 16/(96e) =
0.0613 (Lemma 7′); the Lemma 10′ margin 9.063 ≤ 9.191; positive definiteness of the J_0 Gram matrices for m = 1, 3, 6, 10, 14
points on the circle of radius 5/2 (det = 2.3e−19 at m = 14: the super-exponential decay behind Remark 1); and the identity
4 − 2/(3 + 6/m) = 10/3 + 4/(3m + 6).
