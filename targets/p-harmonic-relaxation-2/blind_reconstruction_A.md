Curated by Paata Ivanisvili

# Blind reconstruction (level 1) of the statements in `blind_statements_A.md` (problem N218)

**EARLY VERSION (22:58 PT, 21 December 2026).** Verdict table and routes first; full proofs are being written.

| Claim | Verdict | Status of the proof |
|---|---|---|
| Theorem 1 (p ≥ 2, n^{β_p} log(1/ε)) | VALID | complete proof found (follows from 1′) |
| Theorem 1′ (n³D^{θ_p} log(1/ε)) | VALID | complete proof found |
| Theorem 2 (1 < p < 2) | VALID | complete proof found |
| Theorem 3 (sharpness) | VALID | complete proof found |
| Theorem 4 (p = 2, every graph) | VALID | complete proof found |
| Theorem 5 (every order of updates) | VALID | complete proof found |
| Theorem 6 (consensus) | VALID | complete proof found |

## Route in a few lines

1. *Elliptic estimate (main step).* If g ≥ h, g = h on B and 0 ≤ g − 𝓜g ≤ η on I, then max(g − h) ≤ C_p η n² D^{θ_p} for p ≥ 2, and max(g − h) ≤ C_p(η^{p−1} n^p D + η) for 1 < p < 2 (if osc h ≤ 1, g − h ≤ 1).
   For p ≥ 2: secant conductances c(e) = (φ(∇g) − φ(∇h))/(∇g − ∇h), φ(s) = |s|^{p−2}s; potential ψ of the top set {g − h ≥ M/2} in the network c; the total p-harmonic flow of h, and the flow of g − h, that visit {ψ > r} are
   bounded through the unit current of ψ; ordering the vertices of {ψ > r} by h (by g − h) gives the sum of the conductances inside {ψ > r}; dyadic sum over r.
2. *Barrier.* The function G with G − 𝓜G = η on I, G = h on B satisfies G ≤ h + 1/4 if η = c/(n²D^θ). Each sweep lowers the smallest s with f ≤ G + s by η. This is Theorem 5.
3. *No factor log n for random updates.* Exponential moments: for the solution Y of Σφ(a_z + Y − X_z) = 0, where Σφ(a_z) = 0, one has exp(θ(Y − 1/4)) ≤ Σ p_z exp(θX_z) with weights p_z that depend only on a. Blocks of Cn steps
   play the role of sweeps; the vertices missed in a block cost only a small constant factor.
4. *Lower bounds.* Lollipop (2 ≤ p ≤ 3) or path (p ≥ 3) with an explicit g such that 𝓜g ≥ (1 − η)g, plus the coupon collector bound for ε near 1.
5. *p = 2.* Dual random walk, number of jumps separated from the clocks; lower bound by Σ_t 𝐄f_t(u) = n E_u[H_B].
6. *Consensus.* Dissipation inequality 𝓓 ≥ c 𝓔^{p/(p−1)}/(nD^θ) and dyadic summation over the energy.
