Curated by Paata Ivanisvili

# N131, blind statements for limit_theorem.md (reflection theorem)

S, Σ ⊂ ℝ finite unions of closed intervals, Σ = Σ_1∪…∪Σ_N its components, PW_{tΣ} = {F ∈ L²(ℝ) : F^ = 0 off tΣ}, F = ΣF_j the parts with frequencies in tΣ_j, 𝐅 = (F_1,…,F_N). δ(S,Σ) = inf{∫_{ℝ∖S}|F|² : F ∈ PW_Σ, ‖F‖_2 = 1}, A(S,Σ) = limsup_{t→∞}(1/2πt)log(1/δ(S,tΣ)). S_s = S+[−s,s]. p_{s,w}(v) = sup{|Σv_jF_j(w)| : ∫_{ℝ∖S_s}|F|² ≤ 1} (v ∈ ℂ^N, w ∈ ℂ), |V|_{s,w} = min{(∫_{ℝ∖S_s}|F|²)^{1/2} : 𝐅(w) = V}, e = (1,…,1). You may use Nazarov's inequality δ ≥ c e^{−C|S||Σ|}, the L² theorem for ∂̄ in bundles with semipositive curvature, and the determinant inequality (Theorem 2 of the main report).

**R1 (gluing).** Let Ω be a bounded domain, Ω_η = {w ∈ Ω : dist(w,∂Ω) < η}, η ≥ t^{−K}, 𝐆 : Ω → ℂ^N holomorphic, |𝐆·e| ≤ 1 on Ω∖S_s ∩ ℝ, |𝐆(w)|_{s,w} ≤ 1 on Ω_η. Then |𝐆(w)|_{s,w} ≤ t^C on Ω. (C depends on S, Σ, Ω, K.)

**R2 (flatness and local form).** For a suitable choice s = s(t) ∈ [s_0,2s_0] and a subsequence of t → ∞ there is a discrete set Z in U = ℂ∖(ℝ∖int S_{lim s}) such that near every w_0 ∈ U∖Z
 p_{s,w}(v) = max_k e^{tRe α_k(w)}|C_{k,t}v|·e^{o(t)} with holomorphic α_k independent of t and constant linear maps C_{k,t}.

**R3 (reality).** For the same subsequence |V̄|_{s,w} ≤ e^{o(t)}|V|_{s,w}, uniformly for V ∈ ℂ^N and w in compact sets.

**R4 (reflection).** If S^r = 2c−S and S^r∩(−∞,c) ⊂ S, then for the same subsequence p_{s,2c−x}(v) ≤ e^{o(t)}p_{s,x}(v) for x ≤ c.

**R5 (corollary).** Let S contain an interval [a,b] and S ⊂ [a−(b−a)/3, b+(b−a)/3]. Then A(S,Σ) ≤ |S||Σ|/2 for every finite union Σ. The same holds if S = [a,b]∪S_2, S_2 an interval, S ⊂ [a, b+(b−a)/2].
