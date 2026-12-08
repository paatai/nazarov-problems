# Constructor B — saw-maximal-paths, target (ML-Sat)

Status: first pass, written incrementally. Nothing here is audited.

## 0. Target and summary (updated at the end)
(ML-Sat): d = 2, site percolation with parameter q ≥ 0.99 (p := 1 − q ≤ 0.01; "open" = weight max Θ). N_n := number of
open SAWs of n steps from 0 (all n+1 sites open). Claim: ∃δ > 0 with P(1 ≤ N_n ≤ 2^{δn}) ≤ e^{−δn} for all large n.
By constructor A's S14 this is equivalent to Q1 for every finite law with ν({max Θ}) ≥ 0.99.

Plan: split according to whether the open cluster C(0) reaches ℓ^∞-distance R = ⌈ηn⌉ ("unconfined") or not ("confined").
Unconfined: short open path + oriented contour + DKNPS Theorem 1 for directed paths. Confined: Peierls reductions to a
deterministic statement about near-Hamiltonian walks in fat regions; numerics.

(sections follow)
