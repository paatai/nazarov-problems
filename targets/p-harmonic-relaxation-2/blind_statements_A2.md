Curated by Paata Ivanisvili

# Statements for a blind reconstruction (level 1), addition — lower bounds for asynchronous ℓ^p-relaxation, every order of updates (problem N218)

Task: prove or refute each statement from this file alone. No other file of the project should be read.

## Definitions

G = (V,E) is a finite connected simple graph, V = I ⊔ B, I ≠ ∅ (interior vertices), B ≠ ∅ (boundary vertices), n := |I|. Let 1 < p < ∞. For f: V → ℝ and u ∈ I, 𝓜f(u) := argmin_{y∈ℝ} Σ_{v~u}|y − f(v)|^p, the sum over all neighbours of u in G. Updating f at u ∈ I means replacing f(u) by 𝓜f(u) and leaving all other values unchanged; values on B never change.
Given f₀: V → [0,1] and an arbitrary (deterministic) sequence u_1, u_2, … in I, f_t is obtained from f_{t−1} by updating it at u_t. h is the p-harmonic extension of f₀|_B: h = f₀ on B, h(u) = 𝓜h(u) for u ∈ I (it exists and is unique). τ_p(ε) := min{t ≥ 0: max_V|f_t − h| ≤ ε}, with τ_p(ε) = ∞ if there is no such t. log is the natural logarithm.

## Claims

**Theorem 7 (1 < p < 2).** For every p ∈ (1,2) there are c_p > 0 and n_p, depending only on p, such that for every n ≥ n_p and every ε ∈ (0,1/2] there are a graph G as above with |I| = n, |B| ≤ 2, and a profile f₀: V → [0,1] such that for every sequence of updates

  τ_p(ε) ≥ c_p n^{2p/(p−1)} ε^{−(2−p)/(p−1)}.

**Theorem 8 (constant boundary data).** For every p ∈ (1,∞) there are c_p > 0 and n_p, depending only on p, such that for every n ≥ n_p there is a graph G as above with |I| = n, |B| = 1 such that for f₀ = 1 on I, f₀ = 0 on B, for every sequence of updates and every ε ∈ (0,1/2]

  τ_p(ε) ≥ c_p n^{2p/(p−1)} log(1/ε).

(The graph and f₀ may depend on n, p and, in Theorem 7, on ε, but not on the sequence of updates.)

## What may be used

Textbook facts. No published theorem is needed. A statement similar to Theorem 7 is in C. Gan, Y. Peres, J. Zuo, arXiv:2512.05424v2, Theorem 4.8 (unrefereed); the reconstruction should not rely on it.

## What is NOT claimed

- No values of the constants.
- For p > 3 the exponent 2p/(p−1) < 3 in Theorem 8 is not claimed to be optimal.
- No dependence on the average degree is stated.
