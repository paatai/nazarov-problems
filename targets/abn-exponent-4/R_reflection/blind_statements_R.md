Curated by Paata Ivanisvili

# N131: statements for a blind reconstruction, level 1, file R (reflection)

S, Σ ⊂ ℝ finite unions of closed intervals, Σ = Σ_1∪…∪Σ_N its components, PW_{tΣ} = {F ∈ L²(ℝ) : F^ = 0 off tΣ}, F = ΣF_j the parts with frequencies in tΣ_j, 𝐅 = (F_1,…,F_N). δ(S,Σ) = inf{∫_{ℝ∖S}|F|² : F ∈ PW_Σ, ‖F‖_2 = 1}, A(S,Σ) = limsup_{t→∞}(1/2πt)log(1/δ(S,tΣ)). S_s = S+[−s,s]. p_{s,w}(v) = sup{|Σv_jF_j(w)| : ∫_{ℝ∖S_s}|F|² ≤ 1} (v ∈ ℂ^N, w ∈ ℂ), |V|_{s,w} = min{(∫_{ℝ∖S_s}|F|²)^{1/2} : 𝐅(w) = V}, e = (1,…,1). You may use Nazarov's inequality δ(S,Σ) ≥ c e^{−C|S||Σ|} (absolute constants), the case in which one of the two sets is an interval (A(S,Σ) ≤ |S||Σ|/2), and standard theorems of analysis (name them).

Order: R4 (for a suitable sequence of t and suitable small enlargements S_s, s = s(t) in [s_0, 2 s_0], s_0 arbitrarily small), then R5.

**R4 (reflection).** If S^r = 2c−S and S^r∩(−∞,c) ⊂ S, then for the same subsequence p_{s,2c−x}(v) ≤ e^{o(t)}p_{s,x}(v) for x ≤ c.

**R5 (the main claim; it may be proved with or without R4).** Let S contain an interval [a,b] and S ⊂ [a−(b−a)/3, b+(b−a)/3]. Then A(S,Σ) ≤ |S||Σ|/2 for every finite union Σ. The same holds if S = [a,b]∪S_2, S_2 an interval, S ⊂ [a, b+(b−a)/2].
