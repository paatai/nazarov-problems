# Blind reconstruction A — statements-only brief (target `rm-upper-tail`, problem N095(a), dimensions m ≥ 3)

Curated by Paata Ivanisvili.

You are a BLIND RECONSTRUCTOR. Prove or refute each claim below independently, from the statements alone.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheet `problems/N095-*/problem.tex`;
- verified material, used as published input:
  - the planar Bargmann–Fock results (sheet items (1), (5), (6)): the final paper `paper/nodal-concentration-bf/main.tex` and
    the folder `targets/nodal-concentration-bf/`;
  - the planar analytic class (sheet item (9)): the folder `targets/analytic-upper-tail/`;
  - Kostlan's ensemble on S^m (sheet items (8), (10)): the folders `targets/kostlan-lower-tail/` and
    `targets/kostlan-upper-tail/`;
- the literature, including:
  - Nazarov–Sodin, arXiv:1507.02017 (NS16);
  - Beliaev–Muirhead–Rivera, *A covariance formula for topological events of smooth Gaussian fields*, Ann. Probab. (2020),
    arXiv:1811.08169 (BMR20);
  - McAuley, arXiv:2601.04002 (McA26);
  - Duminil-Copin–Rivera–Rodriguez–Vanneuville, arXiv:2108.08008;
  - any other published paper, and textbooks.

**Forbidden:** every file in `targets/rm-upper-tail/` other than this brief, and the folder `targets/rm-lower-tail/`. Write only
`targets/rm-upper-tail/blind_reconstruction_A.md` and code in `targets/rm-upper-tail/code_blind_A/`.

## Setting
- m ≥ 3 (the case m = 2 is on the sheet already). W is white noise on ℝ^m and F = q*W.
- The class 𝒜_m: q: ℝ^m → ℝ, q ≢ 0, q extends holomorphically to the tube T_τ := {x + iy ∈ ℂ^m : |y| < τ} for some τ > 0, and
  |q(x + iy)| ≤ A(1 + |x|)^{−β} on T_τ, for some A < ∞ and β > m.
- K is the covariance of F. ν > 0 is the Nazarov–Sodin constant of F.
- S ⊂ ℝ^m is a bounded open convex set containing 0. N_S(R; F) is the number of components of F^{−1}(0) contained in RS, and
  N^{≥δ}_S(R; F) counts those of diameter ≥ δ.
- The Bargmann–Fock field on ℝ^m is q(x) = (2/π)^{m/4}e^{−|x|²}, with covariance e^{−|x−y|²/2}.

## Claims
- **V1 (upper tail at speed R).** For every q ∈ 𝒜_m and ε > 0 there are c > 0 and C, R_0 < ∞ such that
  P{N_S(R; F) > (ν + ε) vol(RS)} ≤ Ce^{−cR} for R ≥ R_0.
- **V2 (large components).** For every q ∈ 𝒜_m, ε > 0 and δ ∈ (0, 1] there are c > 0 and C, R_0 < ∞ such that
  P{N^{≥δ}_S(R; F) > (ν + ε) vol(RS)} ≤ Ce^{−cR^{m/(m−1)}} for R ≥ R_0.
- **V3 (two-sided concentration).** If q ∈ 𝒜_m and |K(x)| ≤ Ce^{−b|x|^α} for |x| ≥ 1, with b > 0 and α ≥ m/(m − 1) (for example
  Bargmann–Fock), then P{|N_S(R; F) − ν vol(RS)| > ε vol(RS)} ≤ Ce^{−cR} for R ≥ R_0. You may use the lower tail of BMR20,
  Corollary 1.6; check all of its hypotheses for these fields.
- **V4 (examples).** The Bargmann–Fock kernel belongs to 𝒜_m for every τ and β. For γ > m/2 and τ < 1, the kernel
  (1 + |x|²)^{−γ} belongs to 𝒜_m (with β = 2γ), and the covariance of the corresponding field decays only polynomially.
- **V5 (literature).** Before this work, no exponential or stretched-exponential upper tail for the number of nodal components
  of a stationary Gaussian field on ℝ^m, m ≥ 3, that is not an eigenfunction field (in particular for Bargmann–Fock) was in
  print.

You may organise the proofs as you like and use any route.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with a counterexample or the exact failing step), or
  NOT RECONSTRUCTED (with what is missing). For V5: KNOWN (citation) or NEW AS FAR AS WE CAN TELL (searches done).
- Check every hypothesis of each external theorem you use, and the measurability of the counts and events.
- Answer these questions:
  - What limits the speed to R in V1, and to R^{m/(m−1)} in V2? What statement would give the speed R^m?
  - What replaces the polynomial structure that the Kostlan proof has on the faces of its cells?
  - Where exactly is β > m used?
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
