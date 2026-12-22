Curated by Paata Ivanisvili

# Statements only — sums of two central Cantor sets (problem N190)

Level 1. Prove or refute the statements below from this file alone. No proof and no method is indicated here.

## Definitions

- For 0 < a < 1/2 let C_a = {(1−a) Σ_{j≥0} ω_j a^j : ω_j ∈ {0,1}} ⊂ [0,1], the central Cantor set of ratio a. Its Hausdorff dimension is d_a = log 2/log(1/a), and its thickness is τ(a) = a/(1−2a).
- C_a + λC_b = {x + λy : x ∈ C_a, y ∈ C_b}. Leb is Lebesgue measure on ℝ.
- For a set E ⊂ {0,1,2,…} the lower density is lim inf_{N→∞} #(E ∩ [0,N))/N.

## Claims

**Theorem 1 (a named pair below the thickness line).** Let a = 0.2826 and b = 0.3755 (exact decimals, i.e. a = 1413/5000, b = 751/2000). Then:
- (i) d_a + d_b > 1, log b/log a is irrational, and τ(a)·τ(b) < 1;
- (ii) C_a + C_b contains the interval [0.7, 1.3];
- (iii) for every real λ ≠ 0 the set C_a + λC_b contains a nondegenerate interval; in particular Leb(C_a + λC_b) > 0.

(For τ(a)·τ(b) ≥ 1 a statement of this kind follows from Newhouse's gap lemma; (i) says that the gap lemma does not apply to this pair.)

**Theorem 2 (the pair 1/3, 1/4).** The set {λ ∈ ℝ∖{0} : Leb(C_{1/3} + λC_{1/4}) = 0} is a G_δ set that is dense in ℝ. In particular there are uncountably many λ > 0 with Leb(C_{1/3} + λC_{1/4}) = 0, and equally many with Leb(C_{1/4} + λC_{1/3}) = 0, although d_{1/3} + d_{1/4} > 1 and log 3/log 4 is irrational.

## Published theorem that may be used as a black box (for Theorem 2 only)

Let A = {Σ_{k≥0} ε_k 3^k} and B = {Σ_{k≥0} ε_k 4^k}, where ε_k ∈ {0,1} and all but finitely many ε_k are 0. **Then the lower density of A + B is 0.** Source: G. Tsoukalas et al., *Advancing mathematics research with AI-driven formal proof search*, Science 394 (2026), no. 6820, 234–239, DOI 10.1126/science.aej2213; statement and proof in Appendix B.4 of arXiv:2605.22763v2 (an answer to Erdős problem 125).

For Theorem 1 no black box is needed. A computer-assisted proof must use exact rational (or rigorous interval) arithmetic, and must state precisely what the computation verifies and why this implies the claim.

## Not claimed

- Nothing about Leb(C_{1/3} + C_{1/4}), or about any single explicitly given λ in Theorem 2.
- No optimality of the interval in Theorem 1 (ii), and no statement for other pairs (a, b).
- No statement about the natural measures on C_a + λC_b (absolute continuity is not claimed in Theorem 1).
