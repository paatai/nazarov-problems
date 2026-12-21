Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `highlevel-variance-order`, problem N225)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheet `problems/N225-*/problem.tex` (items (1)–(9), with their proofs in brief, credits, "Not covered" and "What
  remains");
- the verified files behind items (3), (8) and (9), with their audit and blind files: `targets/whitenoise-variance-lower/` (item (3)),
  `targets/whitenoise-longrange/` (item (8)) and `targets/longrange-variance-order/` (item (9));
- the literature: Beliaev–McAuley–Muirhead (arXiv:1807.10209 = BMM18, arXiv:1905.09759 = BMM20, arXiv:1908.10708 = BMM22,
  arXiv:2205.09085 = BMM24, arXiv:2303.07823 = BMM25), McAuley (arXiv:2601.04002), McAuley–Muirhead (arXiv:2501.14707), Gayet
  (arXiv:2104.05276), Azaïs–Wschebor (*Level Sets and Extrema of Random Processes and Fields*), Azaïs–Delmas (arXiv:1911.02300),
  Cheng–Schwartzman, and anything else in print. Keep third-party sources in /tmp.

**Forbidden:**
- every other file in `targets/highlevel-variance-order/` (constructor report, code, audits, `AUDIT.md`);
- the in-flight folders `targets/bandlimited-upper-tail/`, `targets/dini-threshold/`, `targets/bandlimited-variance-lebesgue/`, and any
  other folder under `targets/` not named above;
- the planning notes `targets/*_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`, and the git history of this target.

**Write only** `targets/highlevel-variance-order/blind_reconstruction_A.md` and code in
`targets/highlevel-variance-order/code_blind_A/`.

## Setting
- d ≥ 2, W is white noise on ℝ^d and F = q ∗ W, i.e. F(x) = W(q(x − ·)).
- **(H′):** q ∈ C³(ℝ^d) is real, q ≢ 0, and |∂^γ q(x)| ≤ A(1 + |x|)^{−β} for |γ| ≤ 3, for some A < ∞ and β > d/2. No isotropy.
- K(x) = E F(x)F(0), σ² = K(0), Λ = Cov ∇F(0) (positive definite). Z := ∇²F(0) + σ^{−2}F(0)Λ, a centred Gaussian symmetric matrix, and
  H_u := −(u/σ²)Λ + Z for u ∈ ℝ. φ_σ is the density of N(0, σ²).
- For a symmetric matrix H, ind H is the number of its negative eigenvalues. For k = 0, …, d put
  p_k(u) := (2π)^{−d/2}(det Λ)^{−1/2} φ_σ(u) E[|det H_u| 1{ind H_u = k}].
- N_ES(R; ℓ) and N_LS(R; ℓ) are the numbers of connected components of {F ≥ ℓ}, resp. {F = ℓ}, contained in the open cube
  Q_R = (−R, R)^d. ν_⋆(ℓ) := lim_{R→∞}(2R)^{−d} E N_⋆(R; ℓ), which exists and is finite (item (9)).
- Dini derivatives: D⁺g(ℓ) = limsup_{δ↓0}(g(ℓ+δ) − g(ℓ))/δ and D₋g(ℓ) = liminf_{δ↓0}(g(ℓ) − g(ℓ−δ))/δ.
- **(RV_d):** K(x) = |x|^{−α}L(|x|)(Θ(x/|x|) + o(1)) as |x| → ∞, with 0 < α < d, L slowly varying, Θ continuous and positive on the
  unit sphere. (Item (9) assumes this with 0 < α < min(2, d).)

## Claims
**P1 (inequalities for the mean densities).** Under (H′), for all ℓ ∈ ℝ and δ > 0,
ν_ES(ℓ) − ν_ES(ℓ+δ) ≥ ∫_ℓ^{ℓ+δ}(p_d − p_{d−1})(u) du and ν_LS(ℓ) − ν_LS(ℓ+δ) ≥ ∫_ℓ^{ℓ+δ}(p_d − p_{d−1} − p_0)(u) du.
At finite R: there is C depending only on q and d such that for R ≥ 1,
E N_⋆(R; ℓ) − E N_⋆(R; ℓ+δ) ≥ (2R)^d ∫_ℓ^{ℓ+δ}(p_d − p_{d−1} − 1{⋆ = LS}p_0) − C(1 + |ℓ| + δ)^{d−1}R^{d−1}δ, and the same holds with
p_d − Σ_{k<d}p_k in the integrand. (The error is proportional to δ.)

**P2 (high levels).** Under (H′) there are u_0 < ∞ and c, C > 0 with p_d(u) ≥ c u^d φ_σ(u) and
Σ_{k<d}p_k(u) ≤ C(1 + u)^d e^{−cu²}φ_σ(u) for u ≥ u_0. Hence there is ℓ_0 = ℓ_0(q) such that for every ℓ ≥ ℓ_0 there is c_ℓ > 0 with
ν_⋆(ℓ+δ) − ν_⋆(ℓ) ≤ −c_ℓ δ for 0 < δ ≤ 1 and both ⋆; in particular D⁺ν_⋆(ℓ) < 0 for ℓ ≥ ℓ_0, ν_⋆ is strictly decreasing on
[ℓ_0, ∞), and D₋ν_LS(ℓ) > 0 for ℓ ≤ −ℓ_0. The strict decrease also holds at finite R: for ℓ ≥ ℓ_0 there is R_1(ℓ) with
E N_⋆(R; ℓ) − E N_⋆(R; ℓ+δ) ≥ c_ℓ′(2R)^d δ for R ≥ R_1(ℓ) and 0 < δ ≤ 1.

**P3 (an explicit threshold).** Let s² = E‖Z‖_F² (Frobenius norm) and let μ ≤ M be the extreme eigenvalues of Λ/σ². Then
p_d > Σ_{k<d}p_k on (ℓ_*, ∞) with ℓ_* = (s/μ) max(2√2, (2^{d+1}(1 + M/μ)^d (2d − 1)!!)^{1/(2d)}), and every conclusion of P2 (and
of P4, P5) holds at every ℓ > ℓ_* (LS also at ℓ < −ℓ_*). If K(x) = k(|x|²) is isotropic with k(0) = 1, then
ℓ_* = 2(2(2d − 1)!!)^{1/(2d)} (d(d + 2)k″(0) − dk′(0)²)^{1/2}/|k′(0)|.

**P4 (variance at explicit levels, from item (9)).** Under the hypotheses of item (9) (with 0 < α < min(2, d)), for ⋆ = ES with
ℓ ≥ ℓ_0, for ⋆ = LS with |ℓ| ≥ ℓ_0, and for the number of components of {F ≤ ℓ} contained in Q_R with ℓ ≤ −ℓ_0, there are c(ℓ) > 0 and
R_0(ℓ) with Var ≥ c(ℓ)R^{2d−α}L(R) for R ≥ R_0(ℓ); under the additional hypotheses of (9), Var ≍ R^{2d−α}L(R) at these levels.

**P5 (the same levels for every 0 < α < d).** Assume (H′) and (RV_d). At the levels of P4, Var N_⋆(R; ℓ) ≥ c(ℓ)R^{2d−α}L(R) for
R ≥ R_0(ℓ) (this includes 2 ≤ α < d when d ≥ 3). If moreover q ∈ C⁴ with |∂^γq(x)| ≤ A(1 + |x|)^{−β} for |γ| ≤ 4, and the support of the
spectral measure |q̂(ξ)|²dξ contains a non-empty open set, then Var N_⋆(R; ℓ) ≍ R^{2d−α}L(R) at these levels. For
q(x) = (1 + |x|²)^{−β/2} with d/2 < β < d this is R^{3d−2β}.

**P6 (balls).** P1 at finite R, the finite-R part of P2, and the lower bound of P5 hold for the numbers of components contained in the
open ball B(0, R), with |B(0, R)| in place of (2R)^d.

**P7 (literature).** For d = 2: P1 follows from [BMM18, Theorem 1.9], P2 for isotropic fields is [BMM18, Corollary 1.19] with a better
threshold, and P4 for isotropic fields follows from item (9) (or [BMM22, Theorem 2.7]) with [BMM18, Corollary 1.19]. For d ≥ 3,
P1, P2, P4 and P5 were not published for any field on ℝ^d, and neither was P5 for 2 ≤ α < d in any dimension; [BMM18, Remark 1.11]
expects P1 in higher dimensions, and [Gayet, Theorem 1.11] gives the asymptotics of the nodal density as ℓ → ∞, which does not control
its increments.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with
  the precise missing step).
- Constants are not to be chased.
- For every imported result, state it with its exact hypotheses and check them, in particular every statement you take from the verified
  targets listed above (say exactly which), the stratified Morse lemmas of [BMM25], and the Kac–Rice theorems you use (with weights or
  marks), with the numbering of the version you read.
- Say exactly where α < 2 is used in item (9) and why it is not needed in P5.
- For P7: exact citations of anything that implies a claim, or say that none was found, with the searches done.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
