Curated by Paata Ivanisvili

# Blind reconstruction A — target `barker-larman-planar-2` (problem N116)

FIRST VERSION, saved early (Monday 21 December 2026, before midnight PT). Level 1 only: `blind_statements_A.md`. To be completed.

## Verdict (preliminary)

| Claim | Verdict | Status |
|---|---|---|
| Theorem 1 | believed VALID | route found at level 1, details being written |

## Route (level 1, own method)

Notation: e(x) = tan(π/4 + x/2), e\*(x) = −e(−x) = tan(x/2 − π/4), 𝓔_e[g](s) = e(g(s)−s) − e(s−g^{−1}(s)).

1. *Reduction to a circle map.* Bodies K = −K near the disc of radius √2 correspond to diffeomorphisms σ of ℝ near the identity with σ(θ+π) = σ(θ)+π (the tangent at θ+π/2+(σ(θ)−θ) is the next tangent through the end point of the chord). ℓ_K is π/2-periodic if and only if 𝓔_e[σ] is π/2-periodic; Rot K = K if and only if σ commutes with the shift by π/2.
2. *Two maps of one interval.* Take σ = g on J, σ = (h^{−1} shifted by π/2) on J+π/2, identity elsewhere (mod π), where g, h are diffeomorphisms of J with g, h > id inside J and g−id, h−id flat at the end points. Condition: 𝓔_e[g] = 𝓔_{e\*}[h] on J.
3. *One-sided problem.* By the reflection s → −s it is enough to start from exact translations g = s+a₀, h = s+b₀ (b₀ = B(a₀)) and to land both families flatly at a point X.
4. *Real-time smoothing.* g is prescribed: displacement a_r = 2^{−r}a₀ on short plateaus, slow transitions in between, plus tiny corrections on the plateaus. The defect of h on the r-th plateau is a 1-periodic function with exactly zero mean (flux identity). Transitions transport it without loss up to O(a_r^∞). On the r-th plateau all Fourier modes with |j| ≤ c/a_r are removed by a correction of g; higher modes are superpolynomially small and are removed later. Everything is an explicit forward iteration, no equation has to be solved.
