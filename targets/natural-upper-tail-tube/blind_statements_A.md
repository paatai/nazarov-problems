Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `natural-upper-tail-tube`, problem N095)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheet `problems/N095-*/problem.tex`;
- these verified reports, which you may quote by statement number after checking the hypotheses: `targets/rm-upper-tail/constructor_A.md`, `targets/analytic-upper-tail/constructor_A.md`,
  `targets/kostlan-lower-tail/constructor_A.md`, `targets/nodal-concentration-bf/constructor_B.md`;
- the literature (Nazarov–Sodin 2009, 2016, 2020; Kurlberg–Wigman; Adler–Taylor; Azaïs–Wschebor; Milnor 1964; interpolation in strips; anything else in print). Keep third-party sources in /tmp.

**Forbidden:**
- every other file in `targets/natural-upper-tail-tube/` (constructor report, code, audits, `AUDIT.md`);
- `targets/NATURAL_SPEED_BRIEF.md` and all files in `targets/natural-upper-tail-bf/`, `targets/natural-upper-tail-bandlimited/`, `targets/natural-upper-tail-kostlan/`;
- every other folder under `targets/`; `STATE.md`, `PROGRESS.md`, planning notes and briefs in `targets/`, and the git history of this target.

**Write only** `targets/natural-upper-tail-tube/blind_reconstruction_A.md` and code in `targets/natural-upper-tail-tube/code_blind_A/`.

## Setting
m ≥ 2; q: ℝ^m → ℝ, q ≢ 0; W is white noise on ℝ^m; F = q∗W; q̂ is the Fourier transform; T_r = {x+iy ∈ ℂ^m : |y| < r}.
- **(H)** q extends holomorphically to T_τ for some τ > 0, with |q(x+iy)| ≤ A(1+|x|)^{−β} there, for some A < ∞ and β > m.
- **(L)** ∫ e^{−b|ξ|}|q̂(ξ)|^{−2}dξ < ∞ for some b < ∞. (This follows from |q̂(ξ)|² ≥ c_0e^{−a|ξ|} for all ξ.)
Examples: q = (1+|x|²)^{−γ}, γ > m/2, and q = Π_j sech x_j. The Bargmann–Fock kernel is not covered.

ℓ ∈ ℝ is a level. N(u; A) is the number of components of the zero set of u contained in A; N^{≥δ}(u; A) counts those of diameter at least δ; N_S(R; F−ℓ) = N(F−ℓ; RS);
ν(ℓ) = lim t^{−m}𝔼N(F−ℓ; (0,t)^m) (it exists and is finite). A d-cell, 1 ≤ d ≤ m, is a closed d-dimensional cube of side at most h_0 (a small constant depending on m and τ) parallel to d coordinate directions.
For a d-cell σ let u_σ be the restriction of F−ℓ to the affine hull of σ, and N*(σ) the number of components of {u_σ ≠ 0} that have a critical point of u_σ in σ (for d = 1: the number of zeros of u_σ in σ).

## Claims
**P1 (joint density at all finite point sets).** Under (H) and (L) there are α > 0 and C with: for all n ≥ 1 and all distinct x_1, …, x_n ∈ ℝ^m the Gaussian vector (F(x_j), ∇F(x_j))_{j≤n} is nondegenerate and its density is
at most C^n Π_{i<j} tanh(α|x_i − x_j|)^{−2(m+1)} everywhere. The same holds if at each point only some of the first derivatives are kept.

**P2 (core estimate).** Under (H) and (L), for every ℓ there are D_1, C < ∞ and c > 0 such that for every 1 ≤ d ≤ m, every finite family 𝒯 of d-cells with centres pairwise at distance at least D_1 and all integers κ_σ ≥ 1:
ℙ{N*(σ) ≥ κ_σ for all σ ∈ 𝒯} ≤ Π_σ C exp(−c κ_σ^{p_d}), with p_1 = 1 and p_d = 2/d for d ≥ 2. (If you can only do cells of full dimension d = m, or a slightly different counting quantity that suffices for P4, say so.)

**P3 (joint one-box tails).** Under (H) and (L), for every ℓ and L ≥ 1 there are D, C < ∞ and c > 0 such that for every finite set 𝒞 of centres with pairwise distances at least D and all integers k_c ≥ 1:
ℙ{N(F−ℓ; c+[−L/2, L/2]^m) ≥ k_c for all c ∈ 𝒞} ≤ Π_c C exp(−c k_c^{2/m}).

**P4 (main: upper tail at speed R²).** Under (H) and (L), for every bounded open convex S ∋ 0, ℓ ∈ ℝ and ε > 0 there are c > 0 and C, R_* < ∞ with ℙ{N_S(R; F−ℓ) > (ν(ℓ)+ε)vol(RS)} ≤ Ce^{−cR²} for R ≥ R_*. (For m = 2 this is
the natural speed.)

**P5 (large components).** In the setting of P4, for every δ ∈ (0,1]: ℙ{N^{≥δ}(F−ℓ; RS) > (ν(ℓ)+ε)vol(RS)} ≤ C exp(−cR^{min(m, 2m/(m−1))}). For m = 3 this is the natural speed R³.

**P6 (two-sided; optimality).** (a) |N_S(R; F−ℓ) − ν(ℓ)vol(RS)| > ε vol(RS) has probability at most Ce^{−cR²} (with the verified lower tail of sheet item (11)). (b) If (H) holds and q̂ has no zeros, then for every ε > 0
ℙ{N_S(R; F−ℓ) > (ν(ℓ)+ε)vol(RS)} ≥ e^{−CR^m} for large R. So for m = 2, under (H) and |q̂(ξ)|² ≥ c_0e^{−a|ξ|}, the order R² is exact.

**P7 (algebraic zeros of q̂).** P2–P5 and P6(a) hold with (L) replaced by ∫e^{−b|ξ|}|Q(ξ)|²|q̂(ξ)|^{−2}dξ < ∞ for some polynomial Q ≢ 0; so they hold for R(∂)F, R ≢ 0 a real polynomial.

**P8 (literature).** P1–P5 are not in print; before, the upper tail was known at speed R only (sheet items (12)–(16), as far as they cover this class). Check this.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise missing step). Order of priority: P1, P2, P4 for m = 2, P3, P4 for m ≥ 3, P5, P6, P7, P8.
- Partial success is useful: if you prove P4 for m = 2 and full-dimensional cells only, say exactly what is proved.
- Constants are not to be chased.
- For every imported result, state it with its exact hypotheses and check them, with the numbering of the version you read.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
