# Blind reconstruction A — statements-only brief (target `bang-degree`, problems N143, N144, N145)

Curated by Paata Ivanisvili.

You are a BLIND RECONSTRUCTOR. Prove or refute each claim below independently, from the statements alone.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheets `problems/N143-*/problem.tex`, `problems/N144-*/problem.tex` and `problems/N145-*/problem.tex`;
- the literature, including:
  - [NSV] F. Nazarov, M. Sodin, A. Volberg, *Lower bounds for quasianalytic functions, I*, Math. Scand. 95 (2004),
    arXiv:math/0208233;
  - A. Rainer's papers on the Bang degree (arXiv:2606.08183, arXiv:2610.21725, arXiv:2208.04006);
  - Rainer–Schindl on composition in ultradifferentiable classes;
  - textbooks, e.g. Borwein–Erdélyi on polynomial inequalities.

**Forbidden:** every file in `targets/bang-degree/` other than this brief, including NOTE.md. Write only
`targets/bang-degree/blind_reconstruction_A.md` and code in `targets/bang-degree/code_blind_A/`.

## Setting
- A: {1, 2, …} → (0, ∞) is non-decreasing, and M_j = Π_{i≤j} A(i), with M_0 = 1. So {M_j} is logarithmically convex, as in
  [NSV, (1.3)–(1.4)].
- C_A is the set of real f ∈ C^∞([0,1]) with ‖f^{(j)}‖_{[0,1]} ≤ M_j for all j ≥ 0.
- For real L ≥ 0 and θ > 0:
  - S_A(L, N) := Σ_{L<j≤N} 1/A(j);
  - N_A^{(θ)}(e^{−L}) := max{N ∈ ℤ_{≥0} : S_A(L, N) < θ};
  - N_A := N_A^{(e)}.
- The Bang degree of f ∈ C_A is 𝔫_f = N_A(‖f‖_{[0,1]}) [NSV, (1.6)]. A is quasianalytic if Σ 1/A(j) = ∞.
- φ is a real-analytic diffeomorphism of [0,1] onto itself, real-analytic on a neighbourhood of [0,1], with κ := max|φ′|.
- A class A′, non-decreasing with values in (0, ∞], so that M′ is log-convex, is **admissible** (for A and φ) if
  f∘φ ∈ C_{A′} for every f ∈ C_A.
- N145 asks (sheet, precise restatement) whether some admissible class satisfies 𝔫_{f∘φ} ≤ C𝔫_f + C′ for all f ∈ C_A, with
  the left side computed in C_{A′}.

## Claims
- **B1 (analytic type).** If M_k ≤ α^k k! for all k, there is r = r(α, φ) > 0 such that A′(j) = j/r is admissible and
  N_{A′}(ε) ≤ e^{e/r}(N_A(ε) + 2) for all ε ∈ (0, 1]. So the linear bound of N145 holds.
- **B2 (upper threshold).** If A(j)/j → ∞, then for every δ > 0 some admissible class satisfies
  N_{A′}(ε) = N_A^{((κ+δ)e)}(ε) for all sufficiently small ε.
- **B3 (lower bound for compositions).** If A(j)/j → ∞, with no further regularity, then for every q < κ there is c > 0 with
  W_j := sup_{f∈C_A} ‖(f∘φ)^{(j)}‖_{[0,1]} ≥ c q^j M_j for all j ≥ 0.
- **B4 (window lemma).** Let A(j)/j → ∞, q > 0 and c ∈ (0, 1]. There are R_L → 0 (as L → ∞) such that for every
  non-decreasing A′ with values in (0, ∞] and M′_j ≥ c q^j M_j (j ≥ 1), and all integers N > L ≥ 0,
  S_{A′}(L, N) ≤ q^{−1} S_A(L, N) + R_L.
- **B5 (no linear bound for slow classes).** Let A be quasianalytic with A(j)/j → ∞, and let κ > 1, i.e. φ ∉ {x, 1 − x}.
  Then for every θ < κe there is ε_θ > 0, depending only on (A, φ, θ), such that every admissible class satisfies
  N_{A′}(ε) ≥ N_A^{(θ)}(ε) for 0 < ε ≤ ε_θ. Hence inf over admissible A′ of N_{A′}(ε)/N_A(ε) → ∞ as ε → 0, and no admissible
  class satisfies the linear bound of N145.
- **B6 (dichotomy).** For quasianalytic A with A(j)/j either bounded or tending to ∞, and φ ∉ {x, 1 − x}: the linear bound of
  N145 holds for some admissible class iff sup_j A(j)/j < ∞.
- **B7 (the class j log j).** For A(j) = j log(j + e), N_A^{(θ)}(e^{−L}) = L^{e^θ + o(1)} as L → ∞. Consequently:
  - every admissible class has liminf_{ε→0} log N_{A′}(ε) / log N_A(ε) ≥ γ := exp(e(κ − 1));
  - for every δ > 0 some admissible class has lim log N_{A′} / log N_A = exp(e(κ + δ − 1)).
- **B8 (N143(a), polynomials in a fixed class).** Write ‖P‖_{C_A} := sup_j ‖P^{(j)}‖/M_j, and let T_d be the Chebyshev
  polynomial. Then
  max{𝔫_P : P a real polynomial, deg P ≤ d, ‖P‖_{C_A} = 1} = N_A(e^{−Λ_A(d)}), where Λ_A(d) := max_{0≤j≤d} log(2^j T_d^{(j)}(1)/M_j).
  The maximum is attained by a multiple of T_d(2x − 1). Asymptotically:
  - for A(j) = j/r it equals e^{e/r}(2 arcsinh(√r)·d + O(log d));
  - for A(j) = j log(j + e) it equals d^{e^e + o(1)}.
- **B9 (N143(b)).** Let G_r be the closed r-neighbourhood of [0,1] in ℂ. Let f be analytic on a neighbourhood of G_r with
  ‖f‖_{G_r} = 1, so f ∈ C_{j/r}, and put 𝔅_f := log(‖f‖_{G_r}/‖f‖_{[0,1]}). Then
  e^{e/r}⌊𝔅_f⌋ − 1 ≤ 𝔫_f < e^{e/r}(⌊𝔅_f⌋ + 1).
- **B10 (N144, product and derivative).**
  - (a) Let C_A be regular in the sense of [NSV] (γ := sup_s sA′(s)/A(s) < ∞, with A extended as in [NSV, (1.7)]). For nonzero
    f, g ∈ C_A, fg ∈ C_{2A} and 𝔫^{(2A)}_{fg} ≤ N_A^{(2e)}(e^{−C_γ(𝔫_f + 𝔫_g + 1)}), with C_γ depending only on γ. In the Cauchy
    class A = j/r this bound is linear in 𝔫_f + 𝔫_g.
  - (b) If f ∈ C_A, f ≢ 0, vanishes somewhere on [0,1], then f′/A(1) ∈ C_{A(·+1)} and its Bang degree in that class is at most
    N_A(e^{−(𝔫_f + 2 + log⁺A(1))}) − 1.

You may organise the proofs differently. If a claim is false as stated, find the corrected statement.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with a counterexample or the exact failing step), or
  NOT RECONSTRUCTED (with what is missing).
- Check every hypothesis of each external theorem you use (e.g. [NSV, Theorem B], V. A. Markov's inequality, Faà di Bruno).
- Comment on the reading of N145: why must admissible classes be log-convex for the question to be non-trivial?
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
- A literature check: is any lower bound for the Bang degree under a change of variables, or any of B1–B10, already in print?
