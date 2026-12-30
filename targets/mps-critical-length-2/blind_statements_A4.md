Curated by Paata Ivanisvili

# Statements for a blind check (N138, constructor A, third theorem)

**Setting.** e(x) = e^{2πix}, I = [−½, ½]. Real numbers λ_1 < … < λ_N are 1-separated if λ_{j+1}−λ_j ≥ 1 for 1 ≤ j < N.

**Claim 1.** Let n ≥ 1 be an integer and 0 ≤ ω < ½. There is a constant c = c(n,ω) > 0 with the following property. If λ_1 < … < λ_N are 1-separated and the residues modulo 1 of the numbers nλ_1, …, nλ_N lie in one arc of ℝ/ℤ of length ω, then for all a_1, …, a_N ∈ ℂ
  ∫_I |Σ_{j=1}^N a_j e(λ_j t)| dt ≥ c Σ_{j=1}^N |a_j|/(1+λ_j−λ_1).

**Claim 2.** For every m ≥ 1 there is c(m) > 0 such that the inequality of Claim 1 holds with c = c(m) for all 1-separated λ_1 < … < λ_N that lie in a union of m cosets of ℤ in ℝ. In particular, if also λ_j−λ_1 ≤ Qj for all j, then
∫_I|Σa_je(λ_jt)|dt ≥ (c(m)/(1+Q)) Σ|a_j|/j. Example: runs of consecutive elements of cosets of ℤ, all gaps between consecutive runs equal to 5/3.

**Claim 3.** Under the hypothesis of Claim 1, with q = 2n and 1/q+1/q' = 1, there is C = C(n,ω) with
  (Σ_{j=1}^N |a_j|^q)^{1/q} ≤ C (∫_I |Σ_{j=1}^N a_j e(λ_j t)|^{q'} dt)^{1/q'}.

**Task.** Decide whether the claims are true and prove (or refute) them independently.
