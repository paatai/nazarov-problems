# Blind reconstruction A — statements-only brief (target `maxima-basin-tails`, problem N067(b))

Curated by Paata Ivanisvili.

You are a BLIND RECONSTRUCTOR. Prove or refute the claims below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheets `problems/N067-*/problem.tex` and `problems/N066-*/problem.tex`;
- the verified material:
  - on N067: `paper/gef-basins/` and `targets/gef-basins/`, with the definitions, the Palm framework, measurability, and the
    toolkit lemmas "maximum disk", "trap", "flow", "sink" and "sectors";
  - on N066: `targets/basin-tails/`, with Theorem U, Lemma U2, the flower certification and the small-ball Lemma 4.1;
- the literature:
  - F. Nazarov, M. Sodin, A. Volberg, *Transportation to random zeroes by the gradient flow*, GAFA 17 (2007),
    arXiv:math/0510654, Theorems 1.2 and 1.4;
  - L. Gass, M. Stecconi, on finiteness of moments of the number of critical points of Gaussian fields (arXiv:2305.17586);
  - L. D. Abreu (2022).

**Forbidden:**
- every other file in `targets/maxima-basin-tails/` (constructor reports, audits, code);
- `targets/SIXTH_PASS_CANDIDATES.md`.

Write only `targets/maxima-basin-tails/blind_reconstruction_A.md` and code in `targets/maxima-basin-tails/code_blind_A/`.

## Setting
f(z) = Σ_{k≥0} ξ_k z^k/√(k!) is the Gaussian entire function (ξ_k i.i.d. standard complex Gaussians), and
U(z) = log|f(z)| − |z|²/2. Basins of zeros for the gradient flow of U, the local maxima of U, and the Palm measure P⁰ at the
local maxima (intensity 1/(3π)) are as in `paper/gef-basins/`. M(m) is the number of basins whose closures contain the local
maximum m, and M is its value at the typical maximum under P⁰. The sheet's question (b) asks for the order of decay of
P⁰{M > N} as N → ∞; nothing about it is in the literature or in the verified material.

## Claims
**G1 (upper bound).** There are absolute constants C, c > 0 with P⁰{M ≥ N} ≤ C exp(−c√N (log N)^{3/2}) for all N ≥ 2.

**G2 (a deterministic area lemma).** On the almost sure event where every basin has area π, the following holds. If N
distinct basins have the local maximum m in their closures, then one of them has diameter at least c√N, with c an absolute
constant.

**G3 (a second moment).** E[X²] < ∞, where X is the number of local maxima of U in the unit square [0,1)².

**G4 (a robust star; deterministic).** There is an absolute constant N₀ with the following property. Let N ≥ N₀ and
½ ≤ R ≤ √N/3, and let f be an entire function with sup_{|z|≤R+½}|f(z) − (z^N − R^N)| ≤ (R/2)^N/(100N). Then:
- U_f = log|f| − |z|²/2 has a nondegenerate local maximum m with |m| ≤ 2^{−N};
- for each of the N zeros of f near the circle |z| = R, the basin of that zero contains m in its closure;
- hence M_f(m) ≥ N.

If your proof needs a different tolerance, a different range of R or a different N₀, say so; the shape matters, not the
constants.

**G5 (small-ball cost).** For the GEF, the probability that λf satisfies the hypothesis of G4 for some λ ∈ ℂ∖{0} is:
- at least exp(−CN²) for R = √N/3;
- at least exp(−½N² log N − CN²) for R = ½.

**G6 (lower bound).** There is an absolute C with P⁰{M ≥ N} ≥ exp(−CN²) for all N ≥ 1. In particular
P⁰{M ≥ N} ≥ exp(−½N² log N − CN²).

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT
  RECONSTRUCTED (with the precise missing step).
- Constants are not to be chased.
- For every imported result, state it with its exact hypotheses and check them, in particular:
  - the Palm conversion from the maxima in a unit square to P⁰;
  - the measurability of the events used;
  - the hypotheses of the moment theorem used for G3.
- Say whether exp(−CN²) or exp(−½N² log N − CN²) is the right lower bound for your method, and why.
- A short literature check: is any tail bound for M known?
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
