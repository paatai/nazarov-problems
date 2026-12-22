Curated by Paata Ivanisvili

# Sketch: N134, measures that maximize the cost (semi-one-sided-maximizers)

Tuesday 22 December 2026, started 10:38 PT. Main problem: N134, item 1 of the coordinator's notes. No second problem. Notation of `targets/semi-one-sided-5/constructor_A.md` (frozen) and `constructor_A2.md` (frozen).

## 1. The reduction (10:55 PT; SURVIVES; Theorem 1 of constructor_A.md, by Danskin's envelope theorem)
F(μ) = e^{2μ(𝕋)}cost_μ(K)², m(M) = max over μ ≥ 0, μ(𝕋) = M. The differential of F is 2e^{2M}∫|v|²dν in every direction ν. Consequences:
F increases when mass is added; m has one-sided derivatives everywhere, m′₊(M) = 2e^{2M}V*(M)², where V*(M) is the largest value of max|v| over the maximizers;
so m(M) = 1 + 2∫₀^M e^{2t}V*(t)²dt exactly. The reduction is an identity, not only an inequality: Conjecture X is EQUIVALENT to an integrated bound for V* at maximizers.
Maximizers: |v| = V on the support; V² − |v|² is a nonnegative trigonometric polynomial of degree ≤ max K, so the maximizer has at most max K atoms.

## 2. Ideas for a bound of max|v| at maximizers (11:00–11:45 PT)
(a) *Dilation identity* (SURVIVES as a tool). Poisson smoothing μ ↦ P_r∗μ keeps the mass, δ ↦ δ(rz), and the constraint set is mapped onto itself by u ↦ u(rz).
So for every μ: ∫|D|(|v|²)dμ = Σq|v̂(q)|². At a maximizer the left side is ∫(V²−|v|²)W_μ dm with W_μ ≥ μ(𝕋)/2, and a bathtub argument gives
U := V²/‖v‖² ≤ max(2, (2πf/M)^{1/2}), f the mean frequency of v. FAILS to give (U) below: f can be of order max K (k-periodic maximizers for K = {k}), and with
max K in place of |K| the bound is weaker than the known D(M, max K).
(b) *Measures with bounded density* (the class of [S5, Theorem 1]). For the maximizer E is a superlevel set of |v|², and d log m/dl = 2∫_E|v|²/‖v‖². One needs that
this fraction stays below a constant < 1. Follows from (U); no independent proof found.
(c) *One head position.* Conjecture X for K = {k} says |δ̂(k)|² ≤ 4M²Σ_{i<k}|δ̂(i)|². Numerically true, with the k-periodic measure as maximizer. The route through
Fejér means needs ∫|δ_{<k}|²(F_k∗μ)dm ≤ M‖δ_{<k}‖², which FAILS (ratio 1.22, `code_A/fejer_test.py`).
(d) *Opposite direction:* maximizers with large U for sparse heads (U ≈ n/M on 1 ≤ M ≤ n would make the logarithm necessary for this method). In 96 cases
U ≤ 1.09(1+(n/M)^{1/2}). Larger values came only from searches that had stopped at worse critical points.

## 3. Target of the report
Theorem 1 (exact formula), Proposition 2, Corollary 3 (equivalence for Conjecture X; two sufficient conditions for N134), Proposition 4 and Corollary 5.
Smallest missing lemma: (U) max|v|² ≤ C(1+(|K|/M)^{1/2})‖v‖² for all maximizers of mass M.
