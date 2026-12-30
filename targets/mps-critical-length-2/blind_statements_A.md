Curated by Paata Ivanisvili

# Statements for a blind check (N138, constructor A)

**Setting.** e(x) = e^{2πix}. A finite set of real numbers λ_1 < λ_2 < … < λ_N is called 1-separated if λ_{j+1} − λ_j ≥ 1 for all 1 ≤ j < N.
For Δ > 1, F. L. Nazarov (1995) proved that there is a constant c(Δ) > 0 with
  ∫_{−Δ/2}^{Δ/2} |Σ_{j=1}^N a_j e(λ_j t)| dt ≥ c(Δ) Σ_{j=1}^N |a_j|/j
for all N, all 1-separated λ_1 < … < λ_N and all a_1, …, a_N ∈ ℂ; let c(Δ) be the largest such constant. He asked whether one can take Δ = 1.

**Claim 1.** For every ε > 0 there are N ≥ 1, a 1-separated set λ_1 < … < λ_N of real numbers, and a_1, …, a_N ∈ ℂ, not all 0, such that
  ∫_{−1/2}^{1/2} |Σ_{j=1}^N a_j e(λ_j t)| dt ≤ ε Σ_{j=1}^N |a_j|/j.
So the inequality with Δ = 1 does not hold with any constant c > 0.

**Claim 2 (quantitative form).** There is an absolute constant C such that for every N ≥ 20 there are λ_j and a_j as in Claim 1 with this N and with ε = C(log log N)^{−1/6}.

**Claim 3.** In Claims 1 and 2 one can take all a_j real, and in Claim 1 one can take all λ_j rational.

**Claim 4.** There is an absolute constant C with c(Δ) ≤ C(log log(1/(Δ−1)))^{−1/6} for 1 < Δ ≤ 1 + 1/100. In particular c(Δ) → 0 as Δ ↓ 1.

**Task.** Decide whether the claims are true and prove (or refute) them independently.
