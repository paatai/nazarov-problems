Curated by Paata Ivanisvili.

# Blind reconstruction B — statements-only brief (target `local-asymmetry-sharp`, two extensions of the verified results on N081 and N083(a))

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheets `problems/N081-*/problem.tex`, `problems/N082-*/problem.tex`, `problems/N083-*/problem.tex`;
- `targets/local-asymmetry-sharp/constructor_A.md` (verified: it proves the version of B3 with log in place of log²; you may use its lemmas and Steps 1–4 of its §7 as proved);
- the verified files behind the N083 sheet: `targets/quasisymmetry-scale/` and `paper/quasisymmetry-scale/`;
- the literature: Nazarov–Polterovich–Sodin (NPS), Amer. J. Math. 127 (2005), arXiv:math/0402412v2; Nazarov–Sodin, arXiv:math/0410341; Astala–Iwaniec–Martin (quasiregular maps
  and elliptic equations in the plane); anything else in print. Keep third-party sources in /tmp.

**Forbidden:**
- every other file in `targets/local-asymmetry-sharp/`: `audit_hostile_A.md`, `audit_hostile_B.md`, `blind_statements_A.md`, `blind_reconstruction_A.md`, `AUDIT.md`, `code_audit_*`, `code_blind_A`;
- every other folder under `targets/`; `STATE.md`, `PROGRESS.md`, planning notes and briefs in `targets/`, and the git history.

**Write only** `targets/local-asymmetry-sharp/blind_reconstruction_B.md` and code in `targets/local-asymmetry-sharp/code_blind_B/`.

## Setting
𝔻 = {|z| < 1} ⊂ ℂ; |E| is Lebesgue measure. (S, g) is a compact connected surface without boundary with a C^∞ Riemannian metric; Δ_g f + λf = 0, f real, f ≢ 0; metric discs D have radius
R < inj(S); ½D is the concentric disc of half the radius; ratio(f, D) = Area({f > 0} ∩ D)/Area(D).

## Claims
**B1 (all planar elliptic equations in divergence form, measurable coefficients).** For every Λ ≥ 1 there is c(Λ) > 0 with the following property. Let A: 𝔻 → ℝ^{2×2} be measurable (not necessarily symmetric)
with A(z)ξ·ξ ≥ Λ^{−1}|ξ|² and |A(z)ξ| ≤ Λ|ξ| for almost every z and all ξ. Let u ∈ W^{1,2}_loc(𝔻) be a real, continuous, nonconstant weak solution of div(A∇u) = 0 with u(0) = 0. Then
|{|z| < 1/4 : u(z) > 0}| ≥ c(Λ)/log(3 + β), β = log(sup_{|z|<3/4}|u| / sup_{|z|<1/8}|u|).
Equivalently: the real part of every nonconstant K-quasiregular map w of 𝔻 with Re w(0) = 0 satisfies this with a constant depending on K only. (The order 1/log β is sharp already for harmonic functions, NPS Theorem 6.1. The
quasiconformal change of variables alone gives only a power (log β)^{−K} up to lower-order factors.)

**B2 (small zero-order term).** For every Λ there are ε(Λ), c(Λ) > 0: if A is as in B1 and symmetric, q ∈ L^∞(𝔻) is real with ‖q‖_∞ ≤ ε(Λ), and F ∈ W^{1,2}_loc(𝔻), F ≢ 0, is a real continuous weak solution of div(A∇F) + qF = 0 with
F(0) = 0, then the conclusion of B1 holds for F.

**B3 (larger discs: the square of the logarithm).** There are λ_0 ≥ 3 and b > 0, depending only on g, such that for λ ≥ λ_0, every eigenfunction f with eigenvalue λ and every metric disc D of radius R ∈ [λ^{−1/2}, inj(S)) with {f > 0} ∩ ½D ≠ ∅,
ratio(f, D) ≥ (b/log λ)·(1 + log² min(R√λ, log λ)).
Consequently there is an absolute b′ > 0 such that for every c ≥ 1 and n ≥ n_0(c) every nonzero spherical harmonic f of degree n on 𝕊² satisfies ratio(f, B(x, c/n)) ≥ b′(1 + log²c)/log(n(n+1)) on the caps centred at its zeros x.

**B4 (literature).** B1–B3 are not in print. Check NPS and the works that cite it, the literature on solutions of planar elliptic equations with measurable coefficients (Alessandrini, Magnanini, Astala–Iwaniec–Martin, Logunov–Malinnikova and others), and
say precisely which ingredients are known.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise missing step). Order of priority: B1, B3, B2, B4.
- Constants are not to be chased.
- For every imported result, state it with its exact hypotheses and check them, with the numbering of the version you read.
- Numerics in `code_blind_B/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
