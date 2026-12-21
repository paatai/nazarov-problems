# Blind reconstruction A — statements-only brief (target `kostlan-lower-tail`, problem N095(b))

Curated by Paata Ivanisvili.

You are a BLIND RECONSTRUCTOR. Prove or refute the claims below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheets `problems/N095-*/problem.tex` and `problems/N094-*/problem.tex`;
- the verified material:
  - on N095, part (a), in the plane: `paper/nodal-concentration-bf/` (the paper with the lower tail at the optimal speed
    for planar fields q∗W, and its audits) and `targets/nodal-concentration-bf/`;
  - on N094, Kostlan's ensemble: `targets/kostlan-variance/`;
- the literature, in particular:
  - F. Nazarov, M. Sodin, *Asymptotic laws for the spatial distribution and the number of connected components of zero sets
    of Gaussian random functions*, J. Math. Phys. Anal. Geom. 12 (2016) (NS16), Theorems 1 and 3 and §2.2;
  - D. Beliaev, S. Muirhead, A. Rivera, *A covariance formula for topological events of smooth Gaussian fields*,
    arXiv:1811.08169 (Ann. Probab. 48 (2020)) (BMR20);
  - A. Rivera, H. Vanneuville, *Quasi-independence for nodal lines*, arXiv:1711.05009 (RV19);
  - M. McAuley, arXiv:2601.04002 (2026);
  - A. Aguirre, H. H. Nguyen, J. Wang, arXiv:2402.08773;
  - L. D. Pitt, *Positively correlated normal variables are associated*, Ann. Probab. 10 (1982), and J. D. Esary,
    F. Proschan, D. W. Walkup, *Association of random variables*, Ann. Math. Statist. 38 (1967).

**Forbidden:**
- every other file in `targets/kostlan-lower-tail/` (constructor reports, audits, code);
- `targets/SIXTH_PASS_CANDIDATES.md`.

Write only `targets/kostlan-lower-tail/blind_reconstruction_A.md` and code in `targets/kostlan-lower-tail/code_blind_A/`.

## Setting
Let m ≥ 1 and n ≥ 1. Kostlan's ensemble on 𝕊^m is f_n(x) = Σ_{|α|=n} (n!/α!)^{1/2} ξ_α x^α, with α ∈ ℤ_{≥0}^{m+1} and
ξ_α i.i.d. N(0,1), so that E f_n(x) f_n(y) = (x·y)^n. N(f_n) is the number of connected components of
Z(f_n) = {x ∈ 𝕊^m : f_n(x) = 0}. The Bargmann–Fock field F_BF on ℝ^m has covariance e^{−|u−v|²/2}, and ν_BF > 0 is its
Nazarov–Sodin constant (NS16, Theorem 1). The projective angle is δ(x, y) = arccos(|x·y|) for x, y ∈ 𝕊^m, and
δ(E, E′) = inf{δ(x, y) : x ∈ E, y ∈ E′} for sets.

The sheet's question (b) asks for exponential concentration of N(f_n) at speed n^{m/2}, the volume of 𝕊^m(√n). The claims
below concern the lower tail only.

## Claims
**K0 (normalization).** E N(f_n) = (ν_BF + o(1)) vol(𝕊^m) n^{m/2} as n → ∞, with vol the Riemannian volume of 𝕊^m. So
n_∞ = ν_BF vol(𝕊^m) on the sheet.

**K1 (lower tail at speed n^{m/2}).** For every m ≥ 1 and ε > 0 there are c > 0 and C < ∞, depending only on m and ε, such
that for all n ≥ 1
  P{ N(f_n) < (ν_BF − ε) vol(𝕊^m) n^{m/2} } ≤ C exp(−c n^{m/2}).
For m = 2 this is exp(−cn).

**K2 (the speed is optimal along even degrees).** For every m ≥ 1 there are C′ < ∞ and n_* such that
P{N(f_n) = 0} ≥ exp(−C′ n^{m/2}) for every even n ≥ n_*. Hence, for 0 < ε < ν_BF, K1 fails along even n if n^{m/2} in the
exponent is replaced by any g(n) with g(n)/n^{m/2} → ∞.

**K3 (a finite-range decomposition).** There are constants C_m, c_m > 0 and n_0 such that for every n ≥ n_0 and r ≥ 1 with
2r ≤ √n there are centred Gaussian fields F_r and G_r on 𝕊^m, jointly Gaussian with f_n and with C³ paths, such that
f_n = F_r + G_r and:
- (a) *finite range:* if E_1, …, E_k ⊂ 𝕊^m satisfy δ(E_i, E_j) > C_m r/√n for all i ≠ j, then the families
  (F_r(x))_{x∈E_1}, …, (F_r(x))_{x∈E_k} are mutually independent;
- (b) *uniform smallness:* for 0 ≤ k ≤ 3, every x ∈ 𝕊^m and all unit tangent vectors v_1, …, v_k at x, the variance of
  n^{−k/2} ∂_{v_1} ⋯ ∂_{v_k} G_r(x) is at most C_m exp(−c_m r²), uniformly in n ≥ n_0;
- (c) |E G_r(x) G_r(y)| ≤ C_m exp(−c_m n δ(x, y)²) for all x, y ∈ 𝕊^m;
- (d) the law of the triple (f_n, F_r, G_r) is invariant under O(m+1).

The derivatives in (b) may be taken in any fixed smooth charts adapted to the scale 1/√n. If your proof of K1 does not need
K3, or needs a weaker form of it, say so; the shape matters, not the constants.

**K4 (novelty).** For m ≥ 2, no lower-tail bound for N(f_n) at a speed better than n^{m/(m+2)} was previously known
(BMR20, Corollary 2.18 of the arXiv version). For m = 1, Aguirre–Nguyen–Wang (Theorem 2.9) give a two-sided bound at
speed √n up to a logarithmic factor.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT
  RECONSTRUCTED (with the precise missing step).
- Constants are not to be chased.
- For every imported result, state it with its exact hypotheses and check them, in particular:
  - NS16 Theorems 1 and 3 and the identification of the local limit of Kostlan's ensemble at scale 1/√n;
  - every lemma you take from the planar paper `paper/nodal-concentration-bf/`: say exactly which statement you use and
    why its hypotheses hold on the sphere;
  - Pitt's theorem and the Esary–Proschan–Walkup inequality, if you use association.
- Say what happens for odd n in K2.
- A literature check for K4: is any lower-tail bound at speed n^{m/2} known for Kostlan's ensemble, m ≥ 2?
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
