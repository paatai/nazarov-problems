# Blind reconstruction A — statements-only brief (target `ns09-lower-tail`, problem N095: lower tails at the volume speed)

Curated by Paata Ivanisvili.

You are a BLIND RECONSTRUCTOR (level 1: hypotheses and claimed conclusions only). Prove or refute the claims below independently, with
your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheet `problems/N095-*/problem.tex`. Its items (1), (8) and (11) are recorded results whose lower-tail inequalities the
  claims below would reprove; you may read the sheet, but not the folders or papers where those items are proved;
- the literature, for instance: Nazarov–Sodin NS09 (arXiv:0706.2409) and NS16 (arXiv:1507.02017); Sodin's lecture notes on random nodal
  portraits; Basu–Dembo–Feldheim–Zeitouni (arXiv:1709.06760); Rivera–Vanneuville (arXiv:1711.05009); Beliaev–Muirhead–Rivera
  (arXiv:1811.08169); Beliaev–Muirhead–Wigman (arXiv:1901.09000); Lakshmi Priya (arXiv:2012.10302); McAuley (arXiv:2601.04002);
  Bogachev, *Gaussian Measures*; Azaïs–Wschebor; Adler–Taylor; anything else in print. Download third-party sources to /tmp only.

**Forbidden:**
- every other file in `targets/ns09-lower-tail/` (constructor report, audits, code);
- every other target folder, in particular `targets/trig-lower-tail/`, `targets/rm-lower-tail/` and `targets/kostlan-lower-tail/`;
- the folder `paper/nodal-concentration-bf/`;
- `targets/*_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`, and the git history of this target.

Write only `targets/ns09-lower-tail/blind_reconstruction_A.md` and code in `targets/ns09-lower-tail/code_blind_A/`.

## Setting
- F is a centred stationary Gaussian field on ℝ^m, m ≥ 1, with continuous sample paths, covariance
  K(x) = E F(x)F(0) = ∫ e^{iλ·x} dρ(λ), and spectral measure ρ (finite and symmetric).
- H is the Cameron–Martin space (the reproducing-kernel Hilbert space of K):
  H = {h_g(x) = ∫ e^{iλ·x} g(λ) dρ(λ) : g ∈ L²(ρ), g(−λ) = conj(g(λ))}, with ‖h_g‖_H = ‖g‖_{L²(ρ)}.
  For F = q*W, with W white noise on ℝ^m and q ∈ L²(ℝ^m) real, equivalently H = {q*Φ : Φ ∈ L²(ℝ^m)}, and ‖q*Φ‖_H is the minimum of
  ‖Φ′‖₂ over all Φ′ with q*Φ′ = q*Φ.
- Hypotheses (not all used at once):
  - (ρ1) ∫ |λ|⁴ dρ < ∞;
  - (ρ1′) ∫ |λ|^{2+2α} dρ < ∞ for some α ∈ (m/(m+1), 1];
  - (ρ3) ρ is not supported on a linear hyperplane;
  - **(CM)** there is C_CM < ∞ with Σ_{k∈ℤ^m} sup_{x∈k+[0,1]^m} |h(x)|² ≤ C_CM ‖h‖²_H for every h ∈ H.
- For a bounded open set U and a continuous function g, N(g; U) is the number of connected components of Z(g) = {g = 0} that are
  contained in U.
- Λ_t := (−t/2, t/2)^m. S is a bounded open convex set containing 0, and N_S(R; g) := N(g; RS).
- ν(ℓ) := sup_{t>0} t^{−m} E N(F − ℓ; Λ_t) ∈ [0, ∞].

## Claims

**Z1 (the criterion).** Assume (CM), (ρ1′) and (ρ3). Then:
- N_S(R; F − ℓ) is a random variable, and ν(ℓ) = lim_{t→∞} t^{−m} E N(F − ℓ; Λ_t);
- for every ℓ ∈ ℝ, every bounded open convex S ∋ 0 and every κ < ν(ℓ), there are c = c(κ, ℓ, F) > 0, not depending on S, and
  R_0 = R_0(κ, ℓ, F, S) with
  P{N_S(R; F − ℓ) < κ vol(RS)} ≤ e^{−c vol(RS)} for R ≥ R_0.
No decay of correlations is assumed. Under (ρ1)–(ρ3), ν(0) is the Nazarov–Sodin constant of F.

**Z2 (the condition (CM)).**
- (a) If F = q*W with ∫ sup_{|y|≤1} |q(x + y)| dx < ∞, then (CM) holds.
- (b) If ρ = p dλ with Σ_{j∈ℤ^m} ess sup_{j+[0,1)^m} p < ∞, then (CM) holds. In particular, (CM) holds if p(λ) ≤ C(1 + |λ|)^{−m−η} for
  some η > 0, or if p is bounded with compact support.
- (c) (CM) implies that ρ is absolutely continuous with a bounded density.
- (d) There is ρ = p dλ with p bounded, all moments of ρ finite and (ρ3), for which (CM) fails.

**Z3 (Kostlan's ensemble).** Let f_n(x) = Σ_{|α|=n} ξ_α (n!/α!)^{1/2} x^α on 𝕊^m ⊂ ℝ^{m+1}, with ξ_α i.i.d. N(0, 1), so that
E f_n(x)f_n(y) = (x·y)^n. Let ν_BF(ℓ) be ν(ℓ) for the Bargmann–Fock field on ℝ^m (covariance e^{−|x−y|²/2}). For every m ≥ 1, ℓ ∈ ℝ,
non-empty open U ⊂ 𝕊^m and κ < ν_BF(ℓ), there are c = c(κ, ℓ, m) > 0 and n_0 = n_0(κ, ℓ, m, U) with
P{N(f_n − ℓ; U) < κ vol(U) n^{m/2}} ≤ e^{−c vol(U) n^{m/2}} for n ≥ n_0.
Here N(f_n − ℓ; U) counts the components of {f_n = ℓ} ⊂ 𝕊^m contained in U.

**Z4 (band-limited limit fields).** For 0 ≤ α < 1 and d ≥ 2, let F_α be the stationary field on ℝ^d whose spectral measure is normalized
Lebesgue measure on the annulus {α ≤ |λ| ≤ 1}. Then ν(0) > 0, and for every level ℓ, every ε > 0 and every S as above,
P{N_S(R; F_α − ℓ) < (ν(ℓ) − ε) vol(RS)} ≤ e^{−c vol(RS)} for R ≥ R_0.

**Z5 (the converse).** Let F satisfy (ρ1)–(ρ3), and let S be as above.
- (a) If ρ(B_r(0))/(r^m log(1/r)) → ∞ as r → 0, then P{N_S(R; F) = 0} ≥ ¼ exp(−C log R / ρ(B_{c/R}(0))) = e^{−o(R^m)} for some
  constants c, C > 0 depending on F and S.
- (b) If m ≥ 2, F has C² paths, and the restriction of ρ to some bounded open set is not absolutely continuous with a bounded density,
  then for every ε > 0, lim_{R→∞} R^{−m} log P{N_S(R; F) < ε vol(RS)} = 0.
  (The constructor proves (b) only conditionally on a Kac–Rice upper bound. Prove it in full if you can, or state exactly what is
  missing.)

**Z6 (consequences for the recorded items).**
- Item (11) of the sheet assumes, for F = q*W on ℝ^m: (W1_m) q ∈ C³ with ∂^α q ∈ L² for |α| ≤ 3; (W2_m) |q(x)| ≤ A(1 + |x|)^{−β} with
  β > m; (W3) q ≢ 0. Item (1) is the case m = 2, ℓ = 0. Show whether Z1 and Z2(a) give the displayed lower-tail inequalities of items
  (1) and (11), at every level, with c independent of S.
- Show whether Z3 gives the lower-tail inequality of item (8).
- Say precisely which parts of items (1), (8) and (11) are not given by Z1–Z3.

**Z7 (novelty).** Is any of Z1 (for fields that are not eigenfunction fields, m ≥ 2), Z3, Z4 or Z5(b) in print? Check NS09 and the
works that build on it, NS16 §1.6.3, Sodin's notes, BDFZ20, RV19, BMR20, BMW19 (whose §2.1.3 calls the lower concentration of
band-limited ensembles unknown), Lakshmi Priya and McAuley. Report KNOWN (with exact citation) or NEW AS FAR AS WE CAN TELL, with the
searches done.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with
  the precise missing step).
- For every imported result, state it with its exact hypotheses and check them: Gaussian isoperimetry in the form you use, the
  Cameron–Martin theorem, Bulinskaya-type lemmas, the results of NS16, and the Kac–Rice formula.
- Constants are not to be chased.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`, files < 1 MB).
