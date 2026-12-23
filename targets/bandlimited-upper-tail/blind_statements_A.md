Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `bandlimited-upper-tail`, problem N095(b))

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheets `problems/N095-*/problem.tex` (in particular items (8), (10), (13), (14), (19) and (22) with their proofs in brief
  and credits, and "Still open") and `problems/N094-*/problem.tex` (item (7));
- the verified files behind those items, with their audit and blind files: `targets/kostlan-lower-tail/` (item (8)),
  `targets/kostlan-upper-tail/` (item (10)), `targets/trig-lower-tail/` and `targets/trig-upper-tail/` (items (13), (14)),
  `targets/bandlimited-lower-tail/` (item (19)), `targets/algebraic-upper-tail/` (item (22)), `targets/bandlimited-variance/` (N094
  item (7)) and `targets/nodal-concentration-bf/` (item (1));
- the literature: Nazarov–Sodin (2009, 2016, 2020), Lakshmi Priya, Rozenshein, Muirhead–Wigman (arXiv:2406.09659), McAuley
  (arXiv:2601.04002), Stein–Weiss, the NIST Digital Library of Mathematical Functions, Cheeger–Gromov–Taylor, and anything else in
  print. Keep third-party sources in /tmp.

**Forbidden:**
- every other file in `targets/bandlimited-upper-tail/` (constructor report, code, audits, `AUDIT.md`);
- the in-flight folders `targets/highlevel-variance-order/`, `targets/dini-threshold/`, `targets/bandlimited-variance-lebesgue/`, and any
  other folder under `targets/` not named above;
- the planning notes `targets/*_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`, and the git history of this target.

**Write only** `targets/bandlimited-upper-tail/blind_reconstruction_A.md` and code in
`targets/bandlimited-upper-tail/code_blind_A/`.

## Setting
- m ≥ 2, 0 ≤ α < 1. (M, g) is the round unit sphere 𝕊^m or the flat torus 𝕋^m = ℝ^m/2πℤ^m, V = 0, and f_T = Σ ξ_jφ_j is the ensemble of
  N095 item (19): (φ_j) is a real orthonormal eigenbasis of −Δ_g with eigenvalues λ_j, the sum runs over α²T² ≤ λ_j ≤ T², and the ξ_j are
  i.i.d. N(0, 1). D_T is the number of terms.
- ν_α is the Nazarov–Sodin constant (components per unit volume) of the stationary field on ℝ^m whose spectral measure is the normalized
  Lebesgue measure on {α ≤ |ξ| ≤ 1} (covariance ∫e^{i⟨x, ξ⟩}dρ̂_α(ξ)).
- N(f_T) is the number of connected components of Z(f_T), N^{≥δ}(f_T) the number of those of (geodesic) diameter ≥ δ/T, and Ω(f_T) the
  number of nodal domains (components of {f_T ≠ 0}).
- "For all T ≥ 1" means for all T ≥ 1 for which the band is non-empty. s_2 := 2 and s_m := m/(m − 1) for m ≥ 3.

## Claims
**P1 (flat tori).** Let M = 𝕋^m with 0 < α < 1 (for α = 0 the ensemble is the ball ensemble of items (13)–(14)). For every ε > 0 and
δ ∈ (0, 1] there are c, C > 0 with P{N(f_T) > (ν_α vol(M) + ε)T^m} ≤ C e^{−cT} and P{N^{≥δ}(f_T) > (ν_α vol(M) + ε)T^m} ≤ C e^{−cT^{s_m}}
for all T ≥ 1.

**P2 (the round sphere 𝕊²).** Let M = 𝕊², 0 ≤ α < 1. For every ε > 0 and δ ∈ (0, 1] there are c, C > 0 with
P{N(f_T) > (ν_α vol(M) + ε)T²} ≤ C e^{−cT} and P{N^{≥δ}(f_T) > (ν_α vol(M) + ε)T²} ≤ C e^{−cT²} for all T ≥ 1.

**P3 (round spheres of every dimension m ≥ 3).** The two bounds of P1 (speeds T and T^{s_m}) hold for M = 𝕊^m, m ≥ 3, and every
0 ≤ α < 1.

**P4 (two-sided concentration and nodal domains).** With item (19), for M = 𝕊^m (0 ≤ α < 1) and M = 𝕋^m (0 < α < 1):
P{|N(f_T) − ν_α vol(M)T^m| > εT^m} ≤ C e^{−cT} for all T ≥ 1, and the same for Ω(f_T). Almost surely Ω(f_T) = N(f_T) + 1 on 𝕊^m and
N(f_T) + 1 − m ≤ Ω(f_T) ≤ N(f_T) + 1 on 𝕋^m.

**P5 (literature).** No exponential upper-tail bound for N(f_T) at the level of the mean (deviations of order ε·E N(f_T)) was published
for band-limited ensembles with 0 ≤ α < 1 on 𝕊^m or with 0 < α < 1 on 𝕋^m; [NS16, §1.6.3] records exponential concentration for
ensembles that do not consist of eigenfunctions as open.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with
  the precise missing step). If you follow the scheme of items (10) or (14), write out every step where the sphere or the annulus
  changes the argument, and say explicitly which steps carry over unchanged and why.
- The points to be most careful about on 𝕊^m: joint exponential bounds for complex suprema or tube integrals of f_T with constants that do
  not grow with T (the covariance of f_T decays only polynomially); independence at finite range after a smooth spectral split, with
  kernel bounds uniform up to the antipodal point; joint densities of (f_T, ∇f_T) at separated points; and the parameter order.
- Constants are not to be chased.
- For every imported result, state it with its exact hypotheses and check them, in particular every statement you take from the
  verified targets listed above (say exactly which, and which of their inputs are specific to Kostlan's ensemble or to the torus).
- A literature check for P5, with the searches done.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
