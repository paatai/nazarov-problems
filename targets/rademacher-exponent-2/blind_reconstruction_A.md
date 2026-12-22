Curated by Paata Ivanisvili

# Blind reconstruction A — target `rademacher-exponent-2` (problem N080)

Level 1 (hypotheses and claims only). FIRST VERSION, saved early on Monday 21 December 2026, about 22:00 PT; to be refined.

## Verdict table (preliminary)

| Claim | Verdict | Comment |
|---|---|---|
| Theorem 1 | VALID (own proof) | the proof gives the stronger bound exp(C log²(2/μ(E))), without the factor max{1, log log} |
| Corollary 2 | VALID | upper bound from Theorem 1, lower bound from Section 4 of Nazarov–Nishry–Sodin (checked, one typo) |
| Corollary 3 | VALID | the proof gives (Cp)^{2p}, without the factor (log(e+p))^p |

## Outline of the proof (details to follow)

Notation: L = log(2/μ(E)), ε² = μ(E)^{-1}∫_E|f−b|²dμ, f = Σ a_m φ_m, H_δ = L²((0,δ), ds/δ), e_m(s) = e(ms).

1. *Few bad directions.* For E' ⊂ Q and b there is V ⊂ L²_RF with dim V ≤ C₁ log(2/μ(E')) + 1 and ∫_{E'}|g−cb|² ≥ ½ μ(E')‖g‖² for g ⊥ V, c ∈ ℂ (Hanson–Wright for the projection onto V).
2. *Random shifts.* Let δ be a scale such that for at least half of the points (ω,x) ∈ E the density of E_ω in (x,x+δ) is at least 1−c₀. For N = 4n i.i.d. uniform shifts t_k ∈ (0,δ), n ~ CL, the set ∩(E−t_k) has measure ≥ ¼(1−c₀)^N μ(E) with probability ≥ ¼(1−c₀)^N. For such t the N shifts f_{t_k} have an (N−n)-dimensional space of linear combinations of norm ≤ e^{CL}ε.
3. *Sampling lemma.* For any n+1 frequencies, with probability ≥ 1−e^{−AN/8} all p in their span satisfy (Σ_k|p(t_k)|²)^{1/2} ≥ e^{−An}‖p‖_{H_δ} (N ≥ 2(n+1), A ≥ A₀). Proof with a determinant as potential and the Turán-type lemma.
4. *Approximate spectrum.* There is Λ ⊂ ℤ, |Λ| = n, with Σ_m |a_m|² dist²_{H_δ}(e_m, span{e_λ: λ∈Λ}) ≤ e^{CL}ε² (exchange argument with Gram determinants).
5. *Local approximation.* By Parseval in x, for every ω, ∫_𝕋 dist²_{H_δ}(f(ω,x+·), span{e_λ}) dx equals the sum in 4.
6. *Spreading.* With δ the median over E of the maximal good scale, the Turán-type lemma carries the smallness from E to a set of measure ≥ (1+c)μ(E), at the cost of a factor e^{CL}; if the median is 1, it gives ‖f‖² ≤ e^{CL}ε² directly.
7. At most CL steps, total loss e^{CL²}.
