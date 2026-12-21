# Blind reconstruction A — statements-only brief (target `whitenoise-longrange`, problem N225, Q2: long-range white-noise fields)

Curated by Paata Ivanisvili.

You are a BLIND RECONSTRUCTOR (level 1: hypotheses and claimed conclusions only). Prove or refute the claims below independently, with
your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheet `problems/N225-*/problem.tex` (items (3)–(4) are the short-range case of the claims below);
- the verified short-range proof (N225 items (3)–(4)): every file in `targets/whitenoise-variance-lower/`. You may cite it by section,
  but for every step you cite, check whether it uses q ∈ L¹, β > d, or continuity of q̂ — that is exactly what the claims below remove;
- the literature, in particular Beliaev–McAuley–Muirhead: BMM20 (arXiv:1905.09759), BMM22 (arXiv:1908.10708), BMM24 (arXiv:2205.09085),
  BMM25 (arXiv:2303.07823); McAuley (arXiv:2601.04002); McAuley–Muirhead (arXiv:2501.14707); Nazarov–Sodin (NS20, J. Math. Phys. 61
  (2020)); Azaïs–Wschebor; Adler–Taylor; Bogachev, *Gaussian Measures*; Grafakos, *Classical Fourier Analysis*; anything else in print.
  Download third-party sources to /tmp only.

**Forbidden:**
- every other file in `targets/whitenoise-longrange/` (constructor report, audits);
- every other target folder;
- `targets/NINTH_PASS_CANDIDATES.md`, `targets/TENTH_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`, and the git history of this target.

Write only `targets/whitenoise-longrange/blind_reconstruction_A.md` and code in `targets/whitenoise-longrange/code_blind_A/`.

## Setting
- d ≥ 2, W is white noise on ℝ^d, and F = q*W, i.e. F(x) = W(q(x − ·)), a centred stationary Gaussian field with covariance
  K(x) = ∫ q(x + z) q(z) dz. Fourier transform: f̂(ξ) = ∫ f(x) e^{−iξ·x} dx, extended to L² and to tempered distributions.
- **(H′)** q ∈ C³ is real, q ≢ 0, and |∂^α q(x)| ≤ A(1 + |x|)^{−β} for all x and all |α| ≤ 3, for some A < ∞ and **β > d/2**. (For β ≤ d
  the covariance need not be integrable; e.g. q = ⟨x⟩^{−β}, ⟨x⟩ := (1 + |x|²)^{1/2}, has K(x) ≍ |x|^{d−2β} for β < d.)
- **(D)** There are ω ∈ ℝ^d \ {0} and an integer k ≥ 1 such that the distributional derivative q̃ := (ω·∇)^{2k} q is a C³ function with
  |∂^α q̃(x)| ≤ A′(1 + |x|)^{−β′} for |α| ≤ 3, for some A′ < ∞ and β′ > d, and q̂(ω) := (−1)^k |ω|^{−4k} q̃^(ω) ≠ 0. (Since q̃ ∈ L¹, q̃^ is
  continuous; q̂(ω) is the value at ω of the continuous representative of the L² transform q̂ off the hyperplane ω^⊥.)
- For a level ℓ and ⋆ ∈ {LS, ES}: N_LS(O) and N_ES(O) are the numbers of connected components of {F = ℓ} and of {F ≥ ℓ} contained in the
  open set O. Λ_R := (−R, R)^d (the open cube, as in items (3)–(4) of the sheet), and B(R) := {|x| < R} (the open ball, as in Q2).

## Claims
**W1 (long-range volume-order lower bound).** Assume (H′) and (D). For every ℓ ∈ ℝ and ⋆ ∈ {LS, ES} there are c > 0 and R_0 < ∞ such that
Var N_⋆(Λ_R) ≥ c R^d for all R ≥ R_0.

**W2 (a sufficient condition for (D)).** Let k ≥ 1 and β > d/2 with 2k > d − β, and let q ∈ C^{2k+3} be real, q ≢ 0, with
|∂^α q(x)| ≤ A(1 + |x|)^{−β−|α|} for |α| ≤ 2k + 3. Then q̂ has a continuous representative g on ℝ^d \ {0}, g ≢ 0, and (D) holds (with this
k and β′ = β + 2k) for every ω ≠ 0 with g(ω) ≠ 0.

**W3 (examples).**
- (a) q = ⟨x⟩^{−β} with d/2 < β ≤ d satisfies (H′), and (D) for every ω ≠ 0; its covariance is not integrable.
- (b) For 0 < a < d let K(x) = ⟨x⟩^{−a} (the Cauchy covariance) and let q be defined by q̂ = K̂^{1/2}. Then
  |∂^α q(x)| ≲ (1 + |x|)^{−(d+a)/2−|α|} for all α, so W1 applies, and cR^d ≤ Var N_⋆(Λ_R) ≤ CR^{2d−a} for R ≥ R_0 at every level and for
  both counts (the upper bound from BMM25, Corollary 2).
- (c) q = cos(η·x)⟨x⟩^{−β}, d/2 < β ≤ d, η ≠ 0: (D) holds for every ω ≠ 0 with ω ⊥ η.

**W4 (the ball).** Under the hypotheses of item (3) of the sheet (β > d, no (D)), and also under (H′) + (D):
Var N_⋆(B(R)) ≥ c R^d for R ≥ R_0, every ℓ and ⋆.

**W5 (other operators).** W1 remains true if (ω·∇)^{2k} in (D) is replaced by P(∂) for a real polynomial P with P(iω) ≠ 0, with
q̂(ω) := q̃^(ω)/P(iω), and ω = 0 allowed. Example: q = ⟨x⟩^{−β} Σ_{m=1}^n cos(η_m·x), d/2 < β ≤ d, with P(∂) = Π_m (Δ + |η_m|²)^N for N
large; if the non-zero η_m span ℝ^d, then (D) itself fails for every ω ≠ 0.

**W6 (novelty).**
- For d ≥ 3, no lower bound of any polynomial order for Var N_⋆ of a continuous stationary field with non-integrable covariance was in print.
- For d = 2, BMM22 (Theorem 2.7) gives a stronger lower bound at levels where a one-sided Dini derivative of the mean component density is
  non-zero, but these conditions were not verified in print for any field of the class of W1. In particular, they were not verified for
  the level-set count at ℓ = 0, for the Cauchy fields of W3(b), or for non-isotropic kernels.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the
  precise missing step).
- Constants are not to be chased.
- For every imported result, state it with its exact hypotheses and check them, in particular every lemma of BMM24/BMM25 you use (the
  stratified Morse lemmas, the covariance formula), the Gaussian support theorem, and every step you take from
  `targets/whitenoise-variance-lower/`.
- For W4, say exactly what replaces the box-specific lemmas of BMM25 near the boundary sphere.
- A literature check for W6.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
