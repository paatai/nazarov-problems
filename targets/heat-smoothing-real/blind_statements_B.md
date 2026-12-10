# Blind statements B — heat-smoothing-real (N213), second pass

For the BLIND RECONSTRUCTION only. Do not read `constructor_B.md`, `code_B/`, `audit_hostile_B.md` or `code_hostile_B/`. You may
read `targets/ROLES.md`, `NOTE.md`, `constructor_A.md`, `AUDIT.md` (up to and including the first-pass verdict) and the paper
`paper/heat-smoothing-real/main.tex` (Problem prob:L1 at lines 172–174, Lemma refl at lines 205–211, the facts (F1)–(F5), Lemma deriv,
Corollary D, Proposition prop:linf, Problem prob:sym at lines 464–466).

## Notation
Ω_n = {−1,1}^n with the uniform measure, ‖f‖_p = (E|f|^p)^{1/p}, w_S = ∏_{i∈S} x_i. σ_i flips coordinate i; D_i f = ½(f − f∘σ_i),
E_i f = ½(f + f∘σ_i), Δ = Σ_i D_i (so Δw_S = |S| w_S). 𝒫^n_k: real functions of degree ≤ k; 𝒯^n_d: real functions whose Walsh spectrum
lies on {|S| ≥ d} (tails of level d). g is symmetric if it is invariant under permutations of the coordinates.

## Statements
- **R1.** Let p = 2m with m an odd positive integer. For every n, every 0 ≤ k ≤ n and every real g ∈ 𝒫^n_k:
  Σ_{i=1}^n ‖D_i g‖_p^p ≤ min{mk, n} ‖g‖_p^p, and hence ‖Δg‖_p ≤ n^{1−1/p} (min{mk, n})^{1/p} ‖g‖_p.
  The same bounds hold for complex-valued g of degree ≤ k.
- **R2 (Problem prob:L1 at p ∈ {6, 10, 14, …}).** For p = 2m, m odd, and 0 < ε < 1/m: ‖Δg‖_p ≤ (mε)^{1/p} n ‖g‖_p for all n and all
  real (or complex) g of degree ≤ εn. In particular Problem prob:L1, and hence Problem prob:sym, holds at these p with c = 1 − (mε)^{1/p}.
- **R3 (top tails).** For p = 2m, m odd, 1 ≤ d ≤ n, λ = n − n^{1−1/p}(min{m(n−d), n})^{1/p} and every real f ∈ 𝒯^n_d, t ≥ 0:
  ‖Δf‖_p ≥ λ‖f‖_p, ‖e^{−tΔ}f‖_p ≤ e^{−λt}‖f‖_p and E[(Δf)|f|^{p−2}f] ≥ λ‖f‖_p^p.
- **R4 (transfer to odd multiples).** Let 1 < q < ∞, r = max{q, q′}, m ≥ 1 odd, 0 < c < 1, K₀ ≥ 0. If ‖Δh‖_q ≤ (1−c) n ‖h‖_q for every real
  h ∈ 𝒫^n_{K₀} (resp. every symmetric real h ∈ 𝒫^n_{K₀}), then for every real (resp. symmetric real) g ∈ 𝒫^n_k with mk ≤ K₀:
  (1/n) Σ_i ‖D_i g‖_{mq}^{mq} ≤ (1 − c^r)^{q/r} ‖g‖_{mq}^{mq} and ‖Δg‖_{mq} ≤ (1 − c^r)^{1/(mr)} n ‖g‖_{mq}.
- **R5 (localization).** Let 1 < p < ∞; a_p = (p/2) log(2p − 1), b_p = ½ if p ≥ 2, and a_p = ((4 − p)/2) log 3, b_p = 1 − p/4 if 1 < p < 2.
  For every real f on Ω_n of degree ≤ k and every λ ≥ 0: E[|f|^p 1{|Σ_i x_i| ≥ s}] ≤ 2e^{−λ} ‖f‖_p^p with s = (2n(a_p k + λ)/b_p)^{1/2}.

## What to report
For each Ri: proved / false (counterexample) / not reconstructed; extra hypotheses; constants (yours versus the stated ones).
Priority: R1, R2, R4, R3, R5. Small exhaustive or random numerical checks on small cubes are welcome as evidence.
