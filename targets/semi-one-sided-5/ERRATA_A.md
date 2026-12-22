Curated by Paata Ivanisvili

# Errata and additions to constructor_A.md (semi-one-sided-5)

Tuesday 22 December 2026, 09:55 PT. constructor_A.md is frozen (md5 66daa992f71c400f6029ebe323692742) and is not changed.

**E1 (important). Inequality (S) is false.** The hypothesis of Proposition 4 fails for K = {6} and the measure with three atoms of masses
M·(0.167, 0.673, 0.16) at the points e^{2πix}, x = 0.3556, 0.9791, 0.5985, with M = 11.934: the minimizer v has ‖v‖² = 57.68700 and
∫|v|²dμ̄ = 78.93355, while Ψ_1(‖v‖²) = 72.74515 (ratio 1.0851; the same digits with 200, 400 and 1000 bits, `code_A/s_counterexample.py`).
The hill climbs quoted in Section 7 used M ≤ 8 and did not reach this region.
*Consequences.* Withdrawn: the words "numerical evidence for both is strong" (status paragraph) and "numerical evidence §7" (claim
ledger) as far as (S) is concerned, and candidate (i) in Section 8. Not affected: Theorem 1, Corollary 1.1, Theorem 2, Proposition 3, and
Proposition 4 itself (an implication; its hypothesis is false in general). Not affected: Conjecture X; in this example cost_μ(K)² = 57.7,
while D(M,1)² = 1+4M² = 570.7.

**E2 (what is left of Proposition 4).** The proof of Proposition 4 needs (S) only for those M with cost_{Mμ̄}(K) > D(M,|K|). Indeed, let c, d, Γ be as
there and suppose c(M_1) > d(M_1). Let a = max{M ∈ [0,M_1] : c(M) ≤ d(M)}; then c(a) = d(a), and on (a,M_1] we have c > d ≥ 1 and (S), so
(Γ∘c)′ ≤ 1 and Γ(c(M_1)) ≤ Γ(d(a)) + M_1 − a = M_1, that is, c(M_1) ≤ d(M_1), a contradiction. So (S) is needed only at configurations where
Conjecture X already fails, which is a statement about a first point of crossing and not a method.
