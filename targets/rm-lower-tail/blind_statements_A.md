# Blind reconstruction A — statements-only brief (target `rm-lower-tail`, problem N095(a), every dimension and level)

Curated by Paata Ivanisvili.

You are a BLIND RECONSTRUCTOR. Prove or refute each claim below independently, from the statements alone.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheet `problems/N095-*/problem.tex`;
- verified material, used as published input:
  - the planar lower tail (sheet item (1)): the final paper `paper/nodal-concentration-bf/main.tex` and the folder
    `targets/nodal-concentration-bf/`;
  - the Kostlan lower tail on S^m (sheet item (8)): the folder `targets/kostlan-lower-tail/` (its constructor file, §9 in
    particular, its audits and its `AUDIT.md`);
- the literature, including:
  - Nazarov–Sodin, *Asymptotic laws for the spatial distribution and the number of connected components of zero sets of
    Gaussian random functions*, J. Math. Phys. Anal. Geom. 12 (2016), arXiv:1507.02017 (NS16);
  - Beliaev–Muirhead–Rivera, *A covariance formula for topological events of smooth Gaussian fields*, Ann. Probab. (2020),
    arXiv:1811.08169 (BMR20);
  - Rivera–Vanneuville, arXiv:1711.05009;
  - McAuley, arXiv:2601.04002 (McA26);
  - any other published paper, and textbooks.

**Forbidden:** every file in `targets/rm-lower-tail/` other than this brief, and the folder `targets/rm-upper-tail/`. Write only
`targets/rm-lower-tail/blind_reconstruction_A.md` and code in `targets/rm-lower-tail/code_blind_A/`.

## Setting
- m ≥ 2, W is white noise on ℝ^m, and F = q*W, i.e. F(x) = W(q(x − ·)), where:
  - (W1_m) q ∈ C³(ℝ^m) and ∂^αq ∈ L²(ℝ^m) for every |α| ≤ 3;
  - (W2_m) |q(x)| ≤ A(1 + |x|)^{−β} for all x, for some A < ∞ and β > m;
  - (W3) q ≢ 0.
- S ⊂ ℝ^m is a bounded open convex set containing 0, and r_S > 0 satisfies B(0, r_S) ⊂ S.
- For a continuous u and a bounded open U, N(u; U) is the number of components of u^{−1}(0) contained in U, and
  N_S(R; u) := N(u; RS). So N_S(R; F − ℓ) counts the components of {F = ℓ} contained in RS.
- Λ°(0, t) := (−t/2, t/2)^m, a_ℓ(t) := E N(F − ℓ; Λ°(0, t)), and ν(ℓ) := lim_{t→∞} t^{−m}a_ℓ(t); ν := ν(0).
- The Bargmann–Fock field on ℝ^m is q(x) = (2/π)^{m/4}e^{−|x|²}, with covariance e^{−|x−y|²/2}.

## Claims
- **T1 (lower tail at speed R^m, every level).** Assume (W1_m), (W2_m), (W3) and let ℓ ∈ ℝ. For every ε > 0 there are c > 0
  and R_0 < ∞ such that P{N_S(R; F − ℓ) < (ν(ℓ) − ε) vol(RS)} ≤ 2e^{−c vol(RS)} for R ≥ R_0. (ℓ = 0 is the main case.)
- **T2 (the constant).** Under (W1_m) and (W3) alone: for every ℓ the limit ν(ℓ) exists and equals sup_{t>0} t^{−m}a_ℓ(t);
  0 < ν(ℓ) ≤ C(q) < ∞ with C(q) independent of ℓ; and ν(0) is the Nazarov–Sodin constant of F.
- **T3 (laws of large numbers).** Under (W1_m), (W2_m), (W3): almost surely liminf_{R→∞} N_S(R; F − ℓ)/vol(RS) ≥ ν(ℓ), and
  N(F − ℓ; Λ°(0, R))/R^m → ν(ℓ) in L¹.
- **T4 (identification).** If in addition q ∈ C⁵ with ∂^αq ∈ L² for |α| ≤ 5, then N(F − ℓ; Λ°(0, R))/R^m → ν(ℓ) almost
  surely and in L², and ν(ℓ) is the constant of McAuley's law of large numbers (McA26, Theorem 2.2) for the field F/‖q‖₂ at
  level ℓ/‖q‖₂. Check his hypotheses.
- **T5 (optimality for Bargmann–Fock).** For the Bargmann–Fock field, p_0 := P{min_{[0,1]^m} F > 0} satisfies 0 < p_0 ≤ ½,
  and for every R > 0 and ℓ ∈ ℝ, P{N_S(R; F − ℓ) = 0} ≥ p_0^{(1+√m/(r_S R))^m vol(RS)}.
- **T6 (β > m is sharp).** Let m/2 < β ≤ m and q_β(x) := (1 + |x|²)^{−β/2}. Then q_β satisfies (W1_m), (W3) and the bound in
  (W2_m) with this β, the field F = q_β*W has ν > 0, and for R ≥ R_0:
  P{N_S(R; F) = 0} ≥ ¼exp(−C R^{2β−m} log R) if β < m, and ≥ ¼exp(−C R^m/log R) if β = m.
  Consequently the conclusion of T1 fails for these kernels; for m = 2, the condition β > 2 of sheet item (1) cannot be relaxed
  to β ≥ 2.
- **T7 (literature).** Before this work, no lower tail at speed R^m was in print for these fields when m ≥ 3, and none at
  speed R^m at any level ℓ ≠ 0 in any dimension m ≥ 2. The previous best is BMR20, Corollary 1.6.

You may organise the proofs as you like and use any route.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with a counterexample or the exact failing step), or
  NOT RECONSTRUCTED (with what is missing). For T7: KNOWN (citation) or NEW AS FAR AS WE CAN TELL (searches done).
- Check every hypothesis of each external theorem you use (in particular those of NS16 in ℝ^m and of McA26).
- Answer these questions:
  - Which steps of the planar proof depend on the dimension? How many derivatives of q do you need in ℝ^m, and why?
  - Where exactly is β > m used?
  - At ℓ ≠ 0, which inputs are not formal consequences of the ℓ = 0 proof, and how do you supply them?
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
