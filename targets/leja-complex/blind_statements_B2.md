# Blind reconstruction B2 — statements only (target leja-complex, problem N162: the separated complex Key Lemma without (H))

Curated by Paata Ivanisvili. Written by the coordinator on 2026-12-20 (Pacific).

**Allowed reading.**
- The N162 sheet `problems/N162-*/problem.tex`.
- The file `paper/leja-complex/main.tex` (our verified paper). Use only that file from the paper's folder. Its definitions
  and results may be used as proved:
  - the switching sequences, the quotient R_n and I_τ (equations `eq:Itau`, `eq:Xj`);
  - Definition `def:ckl` (CKL_sep(τ;A,C));
  - Propositions `prop:ckl-P`, `prop:packing` and `prop:ckl-known`.
- Published literature, cited precisely. Download it to /tmp only.

**Forbidden.** Every other file in `targets/leja-complex/`: all constructor, audit, blind and statements files, all
`code_*` folders, `AUDIT.md` and `NOTE.md`. Do not read the git log or diffs of that folder.

## Notation

- For an integer k = Σ_i b_i 2^i with b_i ∈ {0,1}, put s(k) = Σ_i b_i and φ₂(k) = Σ_i b_i 2^{−i−1}.
- Let v_k = exp(2πi φ₂(k)), the bit-reversal ordering of the dyadic roots of unity, starting at v_0 = 1.
- For q ≥ 1 let β^{(q)} = (y_0, …, y_q) with y_0 = 0 and y_j = v_{j−1} for 1 ≤ j ≤ q.
- **Stacks.** Let N ≥ 2 and w = (w_0, w_1, …, w_N) with w_0 = 0 and w_1, …, w_N distinct points of the unit circle 𝕋.
  - Let σ(w) = min_{1≤a<b≤N} |w_a − w_b|.
  - For λ > 1 and L ≥ 1 put r_k = λ^{k−L} (1 ≤ k ≤ L).
  - The stack Y = Y_{L,λ}(w) = (y_0, …, y_{LN}) has y_0 = 0 and y_{(k−1)N+t} = r_k w_t for 1 ≤ k ≤ L, 1 ≤ t ≤ N. So the
    blocks are copies of w∖{0} on the circles of radii r_1 < … < r_L = 1, innermost first, each in the same order.

## Claims to reconstruct (no hypothesis on Sudler products is assumed anywhere)

**U1 (binary block).** For every q ≥ 1, I_1(β^{(q)}) = 2^{s(q−1)}. In particular I_1(β^{(2^p)}) = 2^p.

**U2 (stacking).** In the setting above:
- (a) Y ⊂ D̄, the points of Y are pairwise distinct, |y_i − y_0| ≤ 1 for all i ≥ 1, and
  |y_i − y_j| ≥ λ^{1−L} min{σ(w), 1 − λ^{−1}} for all 0 ≤ i < j ≤ LN.
- (b) If λ ≥ 3, then I_1(Y) ≥ (1 − λ^{−1})^{L−1} I_1(w)^L.
- (c) For every λ > 1, I_1(Y) ≤ (1 + λ^{−1})^{L−1} I_1(w)^L.

**U3 (consequence).** Let w = β^{(2^p)} and λ = 3.
- (a) I_1(Y_{L,3}(w)) = (2/3)^{L−1} 2^{pL}, and (D, Δ) = (1, 3^{1−L}2^{−p}) is an admissible pair in Definition `def:ckl`.
- (b) Hence, unconditionally, CKL_sep(τ;A,C) fails on the closed unit disc D̄, and so on ℂ, for every τ ∈ (0,1], every
  A ≥ 0 and every C > 0. That is, Problem `prob:ckl` has a negative answer.
- (c) With L = p, I_1 ≥ exp(c (log(D/Δ))²) for some absolute c > 0 and all p ≥ 1. So I_1 is not bounded by any
  polynomial in D/Δ.

## What to write

Write `targets/leja-complex/blind_reconstruction_B2.md`, with any code in `targets/leja-complex/code_blind_B2/`.
- Give each claim (U1, U2(a), U2(b), U2(c), U3(a), U3(b), U3(c)) a verdict: VALID, VALID WITH FIXES, INVALID (with a
  counterexample), or NOT RECONSTRUCTED.
  - NOT RECONSTRUCTED means you could not find a proof, and you must name the smallest missing step. It is not a verdict
    that the claim is false.
- Each verdict must rest on your own complete proof.
- Check carefully that the configurations satisfy every hypothesis of Definition `def:ckl` exactly as the paper states
  it, including which pairs must be Δ-separated and how D is measured.
- Numerical checks (exact or high-precision I_1 for small cases) are welcome as evidence, not as proof.
- Report any literature that already contains a separated planar configuration with I_τ super-polynomial in D/Δ, or
  settles Problem `prob:ckl`.
- Start the file with a Pacific timestamp from `TZ=America/Los_Angeles date`.
