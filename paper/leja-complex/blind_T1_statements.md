# Blind check T1 — statements-only brief (paper `leja-complex`, problem N162)

Curated by Paata Ivanisvili.

You are a BLIND RECONSTRUCTOR. Prove or refute the claims below independently.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- `paper/leja-complex/main.tex` and `main.pdf` (revision 2), for definitions and the results of §§7–8 and Problem 10.1;
- the problem sheet `problems/N162-*/problem.tex`;
- the literature (Andrievskii–Nazarov; Chkifa, arXiv:1503.01731; potential theory textbooks).

**Forbidden:**
- `paper/leja-complex/AUDIT_paper_*.md`, `code_audit*/` and `REVISIONS.md`;
- everything in `targets/leja-complex/`.

Write only `paper/leja-complex/blind_T1.md` and code in `paper/leja-complex/code_blind_T1/`.

## Notation (from main.tex)
- **τ-Leja:** for 0 < τ ≤ 1, a finite sequence x_0, …, x_{n−1} of points of a compact K ⊂ ℂ is τ-Leja if
  Π_{j<k}|x_k − x_j| ≥ τ max_{z∈K} Π_{j<k}|z − x_j| for k = 1, …, n−1 (equation (eq:tauleja)).
- **Bit-reversal points:** v_0, v_1, … on the unit circle 𝕋 (§8; v_0, …, v_3 = 1, −1, i, −i), and
  ω_t(z) = Π_{s<t}(z − v_s). Lemma 8.1 (lem:binary): |ω_t(z)| ≤ 2^{σ_1(t)} for |z| ≤ 1, with equality at z = v_t.
- **Stack:** for N = 2^p, V_N = (0, v_0, …, v_{N−1}). Y_{L,3}(V_N) is the stack of §8 with b = 3:
  0, r_1v_0, …, r_1v_{N−1}, r_2v_0, …, r_Lv_{N−1}, where r_m = 3^{m−L}.
- **The rest is as in the paper:** I_τ, scale pairs (Definition 7.1), Corollary 8.6 and Theorem 8.7.

## Claims
**T1 (stacks are tails of τ-Leja sequences of finite unions of discs).** Let L ≥ 2, p ≥ 1, N = 2^p, and let
0 < τ < Π_{j=1}^{L−2}(1 − 3^{−jN}); for L = 2 the product is empty, so every τ < 1 is allowed. Then there are parameters
0 < η < ε_L < ε_{L−1} < … < ε_2 < 1 with the following properties. Put a_m = r_m(1 + ε_m) for 2 ≤ m ≤ L, and let K be the
union of:
- the closed discs of radius η about 0 and about the points r_1v_t (0 ≤ t < N);
- the closed discs B_{m,t} with diameter the segment [r_mv_t, a_mv_t] (2 ≤ m ≤ L, 0 ≤ t < N).

Then:
- (a) these discs are pairwise disjoint, so K is a regular, uniformly perfect compact set;
- (b) the finite sequence
  a_Lv_0, …, a_Lv_{N−1}, a_{L−1}v_0, …, a_{L−1}v_{N−1}, …, a_2v_0, …, a_2v_{N−1}, 0, r_1v_0, …, r_1v_{N−1}, r_2v_0, …,
  r_Lv_{N−2}
  is τ-Leja in K;
- (c) with x = r_Lv_{N−1} ∈ K and k = (L−1)N, the configuration (x_k, …, x_{n−1}, x) is exactly Y_{L,3}(V_N).

**T2 (consequence for Problem 10.1 of revision 2).** For every τ ∈ (0, 1), A ≥ 0 and C > 0 there are:
- a regular compact K ⊂ ℂ;
- a τ-Leja sequence x_0, …, x_{n−1} in K;
- 0 ≤ k ≤ n − 2 and x ∈ K ∖ {x_k, …, x_{n−1}};
- D ≥ Δ > 0 for which y = (x_k, …, x_{n−1}, x) satisfies the hypotheses of Definition 7.1,

such that I_τ(y) > C(D/Δ)^A. So Problem 10.1 of revision 2, with constants independent of K, has a negative answer for every
τ < 1.

**T3 (scope).** Say whether T1/T2 bear on:
- Question 1.1 (polynomial growth of Lebesgue constants);
- the τ = 1 case of Problem 10.1;
- Problem 10.1 with constants allowed to depend on τ and K.

## What to deliver
- For T1 and T2: VALID (with your own complete proof, including explicit or explicitly constrained choices of η and the
  ε_m), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED.
- Say whether the threshold Π_{j=1}^{L−2}(1 − 3^{−jN}) is what your proof gives, or whether you get a different one.
- Numerics in `code_blind_T1/` are welcome as evidence (high-precision evaluation of the ratios in (eq:tauleja)), never as
  proof (at most 2 cores, `nice -n 10`).
