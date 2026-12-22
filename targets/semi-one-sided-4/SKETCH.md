Curated by Paata Ivanisvili

# Sketch — N134, third constructor pass (semi-one-sided-4)

Started Tuesday 22 December 2026, 02:15 PT. Main problem: N134 (remove the logarithm in Theorem 2.4, or show it is needed). Status notes are updated in place.

## Setting (lemma form)
f(x) = Σ_{k∈K}a_ke(−kx)+c_0+Σ_{m≥1}c_me(mx), |K| = n, ‖f‖_2 ≤ 1, ∫_F|f|² ≤ ρ², |F| ≥ ν. Wanted: |c_0| ≤ C^nρ^θ (for one fixed ν < 1). L = log(1/ρ) = An.

## Idea 1. Exact formula and "telescoping of single costs" (survives as a reduction)
Let D = exp(LΨ), Re Ψ = χ_F, coefficients d_q, r_k = (d_k, d_{k−1}, …, d_0) (reversed prefix). Then sup|c_0| ≈ ρ^ν·cost(K) with
cost(K) = 1/dist(e_0, span{r_k : k ∈ K}) = min{‖v‖_2 : v ∈ H², v(0) = 1, (vD)^(k) = 0 for k ∈ K}.
For one term cost({k}) = ‖r_k‖/‖r_{k−1}‖, so Π_{k∈K}cost({k}) ≤ ‖D‖/|D(0)| ≤ e^{(1−ν)L} (telescoping). If cost(K) ≤ C^n·Π_{k∈K}cost({k}) (or ≤ C^n(‖D‖/|D(0)|)^{1+o(1)}), the lemma holds with θ = 2ν−1 and N134 has a positive answer.
Test: FALSE for general sequences d (two terms can interact with an extra factor |d_Δ|/|d_0|). For D of the form e^{LΨ}, |ψ_m| ≤ 2/π, so one interaction gains at most ~√L. Whether interactions accumulate over n terms is the question.

## Idea 2. Counterexample mechanism
By Idea 1, single-term gains telescope and are harmless. A counterexample to the lemma must therefore use interaction gains for a positive fraction of the terms, with a gain of size L^c per term (L ≈ n log n). Candidate structures: additive resonances (Fibonacci distances k_{s+2} = k_{s+1}+k_s), and threshold sets F^c = {Σ_s cos(2πk_sx+φ_s) > τ} (their Fourier coefficients at the k_s are ~(β/n)^{1/2}, much larger than β/n).

## Idea 3. Sawtooth region
If |F^c| = β, then for |w| ≤ 1−2β/ε the harmonic measure of F^c is ≤ ε, so |h(w)| ≤ Cρ^{1−ε} there. Hence every coefficient at a position p ≤ cL/β is ≤ ρ^{1−ε−η}, whatever the head. If F^c is spread evenly at scale 1/N (every arc of length 1/N meets F^c in a fraction ≤ ε), the target is small with no cost of the head at all. The head matters only through clumps of F^c. Does not close: the positions are usually ≫ L.

## Idea 4. Approximate shifts (fails)
For k_j lacunary without divisibility, a shift t can kill the far terms only approximately (Fibonacci: t = φ^{−j} gives multipliers of size φ^{−(i−j)}). The remaining error is not ≤ ρ, and Jensen's inequality then loses a factor in the exponent at each of n steps: ρ^{ν^n}. Exact killing (Theorem G) has no such loss. So shifts need arithmetic.

## Idea 6. Triangular dual certificate with telescoping pivots (SURVIVES — main result, 03:20 PT)
Dual form: |ĥ(N)| ≤ ‖v‖_2(∫|h|²|D|²)^{1/2}/|D(0)| for every polynomial v with v(0) = 1 and (Dv)^(k) = 0 on K. Build v = 1 + Σ_i c_iz^{m_i}
with m_i ∈ (k_{i−1}, k_i] (so the i-th correction does not touch earlier constraints) and pivot p_i = k_i − m_i chosen where |δ_p|
(δ = D/D(0)) attains its running maximum E(·) on [0, k_i − k_{i−1} − 1]. Then ‖v‖ ≤ Π(1 + E(k_i)/E(k_i − k_{i−1} − 1)), and if
k_i − k_{i−1} > k_{i−r} for all i the product telescopes to 2^n·E(k_n)^r ≤ 2^n ρ^{−r(1−ν)}. Consequence: the lemma holds with C = 2 and
exponent ν − r(1−ν) for every θ-lacunary head (any θ > 1, r = R(θ)) and every F with |F| = ν > r/(r+1): in particular for
⌊(3/2)^j⌋ (r = 4) and Fibonacci (r = 3), the open example of the paper. Checked numerically (exact arithmetic, code_A/check_tel.py).
For Problem Q: no logarithm when the far spectral mass lies in narrow intervals (length < c/a) at lacunary distances, with
unboundedly many scales (beyond Theorems C/D of the paper, which need boundedly many scales).
Limit: a block of consecutive head positions far from the target has pivot range {0}, so each extra element costs a full factor
G = sup|δ_q| ≈ ρ^{−(1−ν)}. Wide spectral intervals at many lacunary distances remain open. The missing piece is a "local block
lemma" (invert a local Toeplitz matrix of the coefficients of D near a large index with a growth-normalized bound).

## Numerics (code_A/run1.py, greedy.py)
Exact costs (Gram formula, 400-bit arithmetic) for threshold sets F^c = {Σcos(2πk_sx+φ_s) > τ} and generic heads (Fibonacci,
⌊4·1.5^s⌋): log(cost)/n decreases with n and stays far below the critical value νA. Dense heads near the target are the most
expensive (cost per term ~ log(cA)). No sign of a counterexample.

## Idea 5. Other sources of extra information in the original problem (looked at, nothing yet)
(a) Several periods ω give the same target but the heads K_ω = {|m| : mω ∈ Σ} have the same scale structure. (b) The tail of f̂ at −∞ is small, but without a rate. (c) Two-sided Amrein-Berthier-Nazarov for f̂_E·χ_{R_−}: the Riesz projection of f_E is not concentrated on a small set when E has many components.
