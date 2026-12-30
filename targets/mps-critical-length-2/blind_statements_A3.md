Curated by Paata Ivanisvili

# Statements for a blind check (N138, constructor A, second theorem: frequencies in θ+½ℤ)

**Setting.** e(x) = e^{2πix}, I = [−½, ½]. For θ ∈ ℝ let θ+½ℤ = {θ+m/2 : m ∈ ℤ}. The numbers λ_1 < … < λ_N are called 1-separated if λ_{j+1}−λ_j ≥ 1 for 1 ≤ j < N.

**Claim 1.** There is an absolute constant c > 0 such that for all θ ∈ ℝ, all N ≥ 1, all 1-separated λ_1 < … < λ_N in θ+½ℤ and all a_1, …, a_N ∈ ℂ
  ∫_I |Σ_{j=1}^N a_j e(λ_j t)| dt ≥ c Σ_{j=1}^N |a_j|/j.
There is no condition on the size of the gaps λ_{j+1}−λ_j except that they are ≥ 1.

**Claim 2 (stronger form).** Under the same hypotheses
  ∫_I |Σ_{j=1}^N a_j e(λ_j t)| dt ≥ c Σ_{k≥0} 2^{−k/2} (Σ_{2^k≤j<2^{k+1}, j≤N} |a_j|²)^{1/2}.

**Claim 3.** For every 1 < s < 2, with 1/s+1/s' = 1, there is a constant C_s such that under the same hypotheses
  (Σ_{j=1}^N |a_j|^{s'})^{1/s'} ≤ C_s (∫_I |Σ_{j=1}^N a_j e(λ_j t)|^s dt)^{1/s}.

**Example.** The claims apply to a 1-separated union of n runs of L consecutive elements, alternately in ℤ and in ½+ℤ, with constants that do not depend on n and L.

**Task.** Decide whether the claims are true and prove (or refute) them independently.
