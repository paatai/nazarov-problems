Curated by Paata Ivanisvili

# Statements for a blind check (N058: square function and singular integrals, all pairs (s,d); constructor A)

**Setting.** d≥2 an integer, 0<s<d real. All measures are non-negative Borel measures on ℝ^d. ν has *growth* Λ if ν(B(x,r))≤Λr^s for all x∈ℝ^d, r>0. Fix φ∈C^∞([0,∞)), non-negative and non-increasing, φ=1 on [0,1), supp φ⊂[0,2). For a finite measure ν
R_tν(x)=∫(x−y)t^{−s−1}φ(|x−y|/t)dν(y), S_ν(x)²=∫_0^∞|R_tν(x)|²dt/t.
For an odd kernel K∈C^1(ℝ^d∖{0}) and δ>0 let T_{K,δ}ν(x)=∫_{|x−y|>δ}K(x−y)dν(y). For M≥1 let 𝒦(s,M) be the class of odd K∈C^M(ℝ^d∖{0}) with |∂^βK(u)|≤|u|^{−s−|β|} for all |β|≤M.
For an integer N≥4 let ||k||_N=Σ_{m≤N}sup_x|D^mk(x)| (operator norms), and let 𝒦_0 be the set of all k∈C^N(ℝ^d) with support in the closed unit ball, ||k||_N≤1, and ∫_0^∞k(ϱω)ϱ^{s−1}dϱ=0 for every unit vector ω. For a finite measure ν put
A_ν(x,t)=sup_{k∈𝒦_0}|t^{−s}∫k((y−x)/t)dν(y)|, x∈ℝ^d, t>0.
For a locally finite measure μ let 𝒮_μf=S_{fμ} (the same formulas with f dμ in place of dν).

**Theorem 1.** Let 0<s<d and N≥4. There is a constant C, depending only on s, d, N, φ, such that for every Λ>0 and every finite measure ν with growth Λ
∫∫_0^∞A_ν(x,t)²(dt/t)dν(x)≤C(∫S_ν²dν+Λ²ν(ℝ^d)).

**Theorem 2.** Let 0<s<d. There are M and C, depending only on s, d, φ, such that for every Λ>0, every finite measure ν with growth Λ, every δ>0 and every K∈𝒦(s,M)
∫|T_{K,δ}ν|²dν≤C(∫S_ν²dν+Λ²ν(ℝ^d)).

**Corollary 3.** Let 0<s<d and let μ be a locally finite measure without atoms such that 𝒮_μ is bounded on L²(μ) with norm 𝒩. Then for every K∈𝒦(s,M) (M as in Theorem 2) the operators f→T_{K,δ}(fμ) are bounded on L²(μ) with norm at most C𝒩, uniformly in δ>0.

**Task.** Decide whether the statements are true, and prove or refute them independently. Say also whether your proof uses condition (iv) of the source (Wolff energy for s∉ℤ, Jones energy for s∈ℤ).
