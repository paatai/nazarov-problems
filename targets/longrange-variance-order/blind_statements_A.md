# Blind reconstruction A — statements-only brief (target `longrange-variance-order`, problem N225)

Curated by Paata Ivanisvili.

You are a BLIND RECONSTRUCTOR (level 1). Prove or refute the claims below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheet `problems/N225-*/problem.tex` (items (1)–(8), with their proofs in brief and credits) and the N095 sheet;
- the verified records on component-count variances and white-noise fields: every file in `targets/whitenoise-variance-lower/`
  (N225 items (3)–(4)), `targets/whitenoise-longrange/` (N225 item (8)) and `targets/rm-lower-tail/` (N095 item (11));
- the literature, in particular:
  - D. Beliaev, M. McAuley, S. Muirhead: arXiv:1807.10209 (BMM18), arXiv:1905.09759 (BMM20), *Fluctuations of the number of
    excursion sets of planar Gaussian fields* (BMM22), arXiv:2205.09085 (BMM24), arXiv:2303.07823 (BMM25);
  - M. McAuley, arXiv:2601.04002, and his other 2025–2026 papers;
  - F. Nazarov, M. Sodin, arXiv:1507.02017 (NS16);
  - N. H. Bingham, C. M. Goldie, J. L. Teugels, *Regular Variation* (1987); S. Saks, *Theory of the Integral* (1937).

**Forbidden:**
- every other file in `targets/longrange-variance-order/` (constructor report, audits, code);
- every other target folder not listed above, in particular the in-flight folders `algebraic-upper-tail`,
  `algebraic-variance-limit` and `fiid-o2`;
- `targets/*_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`, and the git history of this target.

Write only `targets/longrange-variance-order/blind_reconstruction_A.md` and code in `targets/longrange-variance-order/code_blind_A/`.

## Setting
- d ≥ 2. W is white noise on ℝ^d (an isonormal Gaussian process on L²(ℝ^d)), and F(x) = W(q(x − ·)).
- **(H′):** q ∈ C³(ℝ^d) is real, q ≢ 0, and |∂^α q(x)| ≤ A(1 + |x|)^{−β} for |α| ≤ 3, with β > d/2. So q is square integrable but
  need not be integrable. K(x) = E F(x)F(0) = (q ∗ q̃)(x), q̃(z) = q(−z).
- Λ(R) = [−R/2, R/2]^d. For ⋆ = LS let X_⋆ = {F = ℓ}; for ⋆ = ES let X_⋆ = {F ≥ ℓ}. N_⋆(R, ℓ) is the number of connected
  components of X_⋆ contained in the open box Λ(R)° (meeting Λ(R) but not ∂Λ(R)). ν_⋆(ℓ) := lim_{R→∞} R^{−d} E N_⋆(R, ℓ).
- Dini derivatives of g at ℓ: D⁺g, D₊g (limsup and liminf of (g(ℓ+δ) − g(ℓ))/δ, δ ↓ 0) and D⁻g, D₋g (limsup and liminf of
  (g(ℓ) − g(ℓ−δ))/δ). **(DC) at ℓ:** one of D⁺ν_⋆(ℓ) < 0, D₊ν_⋆(ℓ) > 0, D⁻ν_⋆(ℓ) < 0, D₋ν_⋆(ℓ) > 0 holds.
- Fix ψ ∈ C_c^∞(ℝ^d), ψ ≥ 0, ∫ψ = 1, and put ψ_T(x) = T^{−d}ψ(x/T), σ_T² = ∫∫ψ_T(x)ψ_T(y)K(x − y) dx dy and
  m_T = (K ∗ ψ_T)/σ_T².
- **(LF):** there are α ∈ (0, 2), a measurable slowly varying L, constants c_0 > 0, 0 < λ_* ≤ λ^* < ∞ and T_0 with
  (LF1) σ_T² ≥ c_0 T^{−α}L(T) and (LF2) λ_* ≤ |m_T(0)| ≤ λ^* for T ≥ T_0, and
  (LF3) lim_{κ→∞} limsup_{T→∞} sup_{|x|_∞ ≤ T/κ} |m_T(x) − m_T(0)| = 0.
- **(RV):** for |x| ≥ 1, K(x) = |x|^{−α}L(|x|)(Θ(x/|x|) + ε(x)), with α ∈ (0, min(2, d)), L measurable and slowly varying,
  Θ : S^{d−1} → (0, ∞) continuous, and ε(x) → 0 as |x| → ∞.
- **(S):** the support of the spectral measure |q̂(ξ)|² dξ contains a non-empty open set.

## Claims
**P1 (the mean density).** Under (H′), for ⋆ ∈ {LS, ES} and every ℓ ∈ ℝ: the limit ν_⋆(ℓ) exists and equals
sup_{R≥1} R^{−d} E N_⋆(R, ℓ); it is finite and positive; ν_⋆ is locally Lipschitz on ℝ and ν_⋆(ℓ) → 0 as |ℓ| → ∞. Moreover
R^d ν_⋆(ℓ) − C(1 + |ℓ|)^{d−1}R^{d−1} ≤ E N_⋆(R, ℓ) ≤ R^d ν_⋆(ℓ) for all ℓ and all R ≥ 1, with C independent of ℓ and R.

**P2 (the lower bound).** Under (H′) and (LF), if (DC) holds at ℓ, there are c > 0 and R_0 with
Var N_⋆(R, ℓ) ≥ c R^{2d−α} L(R) for all R ≥ R_0, for both counts and every d ≥ 2.

**P3 (such levels exist).** Under (H′), for every a ∈ ℝ the sets {ℓ > a : ν_⋆′(ℓ) exists and is < 0} and
{ℓ < a : ν_⋆′(ℓ) exists and is > 0} have positive Lebesgue measure; in particular (DC) holds on an uncountable set of levels.

**P4 (regular variation).** Under (H′) and (RV), (LF) holds with the same α and L, and T^α L(T)^{−1} σ_T² converges to a positive
finite limit.

**P5 (the matching upper bound).** Under (RV), (S), and (H′) with q ∈ C⁴ and the decay bound for |α| ≤ 4: for every ℓ,
Var N_⋆(R, ℓ) ≤ C R^{2d−α} L(R) for R ≥ R_0. Hence Var N_⋆(R, ℓ) ≍ R^{2d−α} L(R) at every level where (DC) holds.

**P6 (the example).** For q(x) = (1 + |x|²)^{−β/2} with d/2 < β < d/2 + 1, all hypotheses of P2–P5 hold with α = 2β − d and
L ≡ 1; so Var N_⋆(R, ℓ) ≍ R^{3d−2β} at every (DC) level, for both counts and in every d ≥ 2.

**P7 (novelty).** For d = 2 these statements are essentially in BMM22. For d ≥ 3, no lower bound Var N_⋆(R, ℓ) ≥ c R^{2d−α} (or
any bound of larger order than the volume) was published for any field with a non-integrable covariance.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED
  (with the precise missing step).
- Constants are not to be chased.
- For every imported result, state it with its exact hypotheses and check them, in particular every statement you take from the
  verified targets listed above (say exactly which) and from BMM22 and BMM25 (numbering of the version you read).
- Say exactly where α < 2 is used in P2, and what fails for α ≥ 2.
- A literature check for P7, with the searches done.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
