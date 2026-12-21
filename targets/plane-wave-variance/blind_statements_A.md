# Blind reconstruction A — statements-only brief (target `plane-wave-variance`, problem N225, Q2)

Curated by Paata Ivanisvili.

You are a BLIND RECONSTRUCTOR. Prove or refute each claim below independently, from the statements alone.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheet `problems/N225-*/problem.tex`;
- the verified N087 material, used as published input. N087 proves the analogous concentration theorem on S² for random
  spherical harmonics, with c(ε) = c_γ ε^{3+γ} and Var ≤ C_γ n^{10/3+γ}; it passed a hostile audit, a blind reconstruction
  and two paper audits. You may read:
  - the paper `paper/nodal-concentration/main.tex`;
  - the folder `targets/nodal-concentration/`;
- the literature, including:
  - Nazarov–Sodin, Amer. J. Math. 131 (2009);
  - L. Priya M.E., *Concentration for the nodal component count of Gaussian Laplace eigenfunctions*, AIHP 62 (2026),
    arXiv:2012.10302;
  - Beliaev–McAuley–Muirhead, AIHP 61 (2025), arXiv:2303.07823;
  - Bogachev, *Gaussian Measures*;
  - textbooks.

**Forbidden:** every file in `targets/plane-wave-variance/` other than this brief. Write only
`targets/plane-wave-variance/blind_reconstruction_A.md` and code in `targets/plane-wave-variance/code_blind_A/`.

## Setting
- F is the random plane wave on ℝ²: the centred stationary Gaussian field with E F(x)F(y) = J_0(|x − y|), so ΔF + F = 0.
  The sheet's normalization J_0(2π|u|) differs by a dilation, which changes only constants.
- D(R) = {|x| < R}. N(R) is the number of connected components of Z(F) = F^{−1}(0) contained in D(R), and m_R is a median
  of N(R).
- {z_i}_{i∈I} is a maximal 1-separated subset of the closed disc of radius R + 40, and D_i := D̄(z_i, 1).
- A point x is α-critical for u if |u(x)| ≤ α and |∇u(x)| ≤ α.
- Constants c, C, R_0 below are absolute unless indices show what they depend on.

## Claims
- **W1 (concentration).** For every γ > 0 there are c_γ > 0 and C_γ < ∞ such that for all R ≥ 1 and ε ∈ (0, 1),
  P(|N(R) − m_R| > εR²) ≤ C_γ exp(−c_γ ε^{3+γ} R).
- **W2 (variance).** For every γ > 0 there is C_γ with Var N(R) ≤ C_γ R^{10/3+γ} for all R ≥ 1.
- **W3 (zeros on the grid).** For R ≥ R_0, with probability at least 1 − e^{−R}, the total number of zeros of F on the lines
  {x_1 = k} and {x_2 = k} (k ∈ ℤ, |k| < R), counted inside D(R), is at most CR².
- **W4 (boundary layer).** For R ≥ R_0, with probability at least 1 − e^{−R}, N(R) − N(R − 1) ≤ C R^{3/2}.
- **W5 (components near few cells).**
  - (a) For R ≥ R_0, with probability at least 1 − e^{−R}, the following holds simultaneously for every finite P ⊂ ℝ² with
    #P = m ≥ 1: the number of components of Z(F) contained in D(R) at distance < 2 from P is at most C m^{1/3} R^{4/3}.
  - (b) For every integer m ≥ 1 there are c_m > 0 and C_m < ∞ such that for θ ∈ (0, 1/2] and R ≥ R_0, outside an event of
    probability at most C_m exp(−c_m θ^{3+6/m} R), the following holds for every S ⊂ I with |S| ≤ θR²: the number of
    components of Z(F) contained in D(R) at distance < 2 from {z_i : i ∈ S} is at most C_m θ log(e/θ) R².
- **W6 (exceptional set).** There are c, c_5 > 0 such that for δ ∈ (0, 1/2], 0 < α ≤ cδ/log(e/δ) and R ≥ R_0, the
  probability that at least δR² of the cells D_i contain an α-critical point of F is at most 3 exp(−c_5 δ³ R / log²(e/δ)).

You may organise the proof differently. If you reach W1 and W2 by another route, say so; W3–W6 then need a verdict only for
the parts you use.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with a counterexample or the exact failing step), or
  NOT RECONSTRUCTED (with what is missing).
- Check every hypothesis of each external theorem you use. In particular:
  - Gaussian isoperimetry for the infinite-dimensional Gaussian measure of F, and the identification of its Cameron–Martin
    space;
  - measurability of N(R) and of the events used;
  - how the lack of a deterministic nodal-length bound in the plane is handled.
- Say explicitly where the S² argument of N087 uses finite dimension or compactness, and what replaces it in the plane.
- State which ingredient is responsible for beating R^{7/2}. Taking only W5(a), i.e. without the multiplicity statement
  W5(b), what exponent do you get?
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
- A literature check: is any concentration exponent better than Priya's ε^{16}, or any variance bound below R^{7/2} for the
  nodal component count of the random plane wave, already in print?
