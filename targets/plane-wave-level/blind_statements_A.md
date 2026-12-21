# Blind reconstruction A — statements-only brief (target `plane-wave-level`, problem N225, levels ℓ ≠ 0)

Curated by Paata Ivanisvili.

You are a BLIND RECONSTRUCTOR. Prove or refute each claim below independently, from the statements alone.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheet `problems/N225-*/problem.tex`;
- the verified nodal-level material, used as published input. It proves, for the nodal count N(R) of the random plane wave,
  P(|N(R) − m_R| > εR²) ≤ C_γ exp(−c_γ ε^{3+γ}R) and Var N(R) ≤ C_γR^{10/3+γ}; it passed a hostile audit (with a
  measurability fix M1) and a blind reconstruction. You may read the folder `targets/plane-wave-variance/` (its
  `constructor_A.md`, `audit_hostile_A.md`, `blind_reconstruction_A.md`, `AUDIT.md` and code);
- the verified N087 material it transplants (`paper/nodal-concentration/main.tex`, `targets/nodal-concentration/`);
- the literature, including:
  - Beliaev–McAuley–Muirhead, *Fluctuations of the number of excursion sets of planar Gaussian fields*, Probab. Math. Phys.
    3 (2022), arXiv:1908.10708 (BMM22);
  - Beliaev–McAuley–Muirhead, AIHP 61 (2025), arXiv:2303.07823 (BMM25);
  - L. Priya M.E., AIHP 62 (2026), arXiv:2012.10302;
  - Nazarov–Sodin, Amer. J. Math. 131 (2009);
  - any other published paper, and textbooks.

**Forbidden:** every file in `targets/plane-wave-level/` other than this brief. Write only
`targets/plane-wave-level/blind_reconstruction_A.md` and code in `targets/plane-wave-level/code_blind_A/`.

## Setting
- F is the random plane wave on ℝ²: the centred stationary Gaussian field with E F(x)F(y) = J_0(|x − y|), so ΔF + F = 0.
- ℓ ∈ ℝ is a fixed level, and D(R) = {|x| < R}.
- N_ℓ(R) is the number of connected components of {F = ℓ} contained in D(R).
- N^<_ℓ(R) is the number of bounded components V of {F < ℓ} with V̄ ⊂ D(R) ("pits").
- N^>_ℓ(R) is the number of bounded components U of {F > ℓ} with Ū ⊂ D(R) ("islands").
- m_R, m^<_R, m^>_R are medians of N_ℓ(R), N^<_ℓ(R), N^>_ℓ(R).
- −F is again a random plane wave, so islands at level ℓ have the law of pits at level −ℓ.
- Constants c, C may depend on ℓ (uniformly for ℓ in compact sets) and on the indicated parameters.

## Claims
- **L1 (pits at ℓ ≥ 0).** Fix ℓ ≥ 0. For every γ > 0 there are c, C > 0 such that for all R ≥ 1 and ε ∈ (0, 1),
  P(|N^<_ℓ(R) − m^<_R| > εR²) ≤ C exp(−c ε^{3+γ} R), and Var N^<_ℓ(R) ≤ C_γ R^{10/3+γ}.
  Equivalently (F ↦ −F), the same holds at every ℓ ≤ 0 for N^>_ℓ(R), the number of components of {F ≥ ℓ} contained in D(R).
- **L2 (variance at every level).** For every ℓ ∈ ℝ and γ > 0 there is C_γ such that for all R ≥ 1,
  Var N_ℓ(R) + Var N^>_ℓ(R) + Var N^<_ℓ(R) ≤ C_γ R^{10/3+γ}.
- **L3 (lower tail at speed R).** Fix ℓ ≥ 0. There are c, C > 0 such that for all R ≥ 1 and ε ∈ (0, 1),
  P(N^>_ℓ(R) < m^>_R − εR²) + P(N_ℓ(R) < m_R − εR²) ≤ C exp(−c ε⁸ R / log⁴(e/ε)).
  If you obtain the lower tail at speed R with a different power of ε, report the power you get.
- **L4 (rectangles; BMM's counts).** Let D be an open rectangle centred at 0, N_ES(RD, ℓ) the number of components of
  {F ≥ ℓ} contained in RD, and N_LS(RD, ℓ) the number of components of {F = ℓ} contained in RD. For every ℓ ∈ ℝ and γ > 0,
  Var N_ES(RD, ℓ) + Var N_LS(RD, ℓ) ≤ C_γ R^{10/3+γ}. Combined with BMM22's lower bound this gives
  cR³ ≤ Var ≤ C_γR^{10/3+γ} for N_ES at ℓ ∈ (−∞, 0) ∪ (0, 0.87) ∪ [1, ∞) and for N_LS at |ℓ| ≥ 1 (check these level ranges
  against BMM22).
- **L5 (an obstruction).** Let ℓ > 0, j_{1,2} ≈ 7.0156 the second positive zero of J_1, c := ℓ/J_0(j_{1,2}) and
  z := (j_{1,2}, 0). For every n ≥ 20 the function u_n(x) := cJ_0(|x|) + (c/10)J_n(|x|) cos nθ (polar coordinates) satisfies
  sup_{ℝ²}|u_n| ≤ 1.1c and max_{2≤|x−z|≤3}|u_n(x) − ℓ| ≥ 0.6c, while {u_n = ℓ} has at least n/17 − 2 components contained in
  D(z, 2).
- **L6 (literature).** Before this work, no variance bound below R^{7/2} and no concentration bound at speed R was in print
  for N_ℓ, N_ES or N_LS of the random plane wave at any level ℓ ≠ 0.

You may organise the proofs as you like and use any route.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with a counterexample or the exact failing step), or
  NOT RECONSTRUCTED (with what is missing). For L6: KNOWN (citation) or NEW AS FAR AS WE CAN TELL (searches done).
- Check every hypothesis of each external theorem you use, and the measurability of the counts and events.
- Answer these questions:
  - Where does your proof of L1 use ℓ ≥ 0? Does the same argument work for the islands N^>_ℓ at ℓ > 0? If not, what fails?
  - Islands have no area lower bound. How does your proof of L2 control N^>_ℓ and N_ℓ?
  - In L3, how are small or shallow islands handled? Do you also get the upper tail?
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
