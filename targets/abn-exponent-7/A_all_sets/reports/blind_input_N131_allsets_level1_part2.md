Curated by Paata Ivanisvili

# N131, all measurable sets: input for a blind reader, part 2 (level 1, statements only)

**Notation.** f^(ξ) = ∫f(x)e^{−2πixξ}dx; |X| = Lebesgue measure; X+(−a,a) = the a-neighbourhood. C, C_0, c, c_6 denote absolute positive constants.
(N) [Nazarov, may be used] For measurable S, Σ of finite measure and f ∈ L²(S): ‖f‖² ≤ C_0e^{C_0|S||Σ|}∫_{ℝ∖Σ}|f^|².

**Setting.** h > 0, s_k = 2^kh. "Blocks" = finitely many disjoint bounded intervals of lengths ≤ β with mutual distances ≥ h; S = a measurable subset of their union; β < s_{n+1}. 𝒢 ⊂ {1,…,n} is a set of levels and t_k ∈ (0,1] for k ∈ 𝒢, such that two different blocks of lengths ≥ s_k have distance ≥ t_ks_k for every k ∈ 𝒢. Nothing is assumed at the levels k ∉ 𝒢 (except the distance ≥ h). t̃_k := min{2^{(i−k)/2}t_i : i ∈ 𝒢, i ≥ k}, Θ := Σ_{k∈𝒢}t̃_k.
Σ is a finite union of bounded intervals, f ∈ L²(S), and ℓ = log t, where t ≥ 2 is a bound for log(‖f‖²/∫_{ℝ∖Σ}|f^|²)+2, for the numbers of blocks and of components of Σ, and for all ratios of lengths that occur (in units h in x and 1/h in ξ).

**Theorem 12.** For every block I
 log(∫_I|f|²/∫_{ℝ∖Σ}|f^|²) ≤ C_0|S∩I|·|Σ+(−a,a)|·{1+Ce^{−c_6Θ}(1+β/h)}+Cℓ², a = Cℓ⁴/h.
(Another fixed power of ℓ in a and in the additive term is good enough.)

**Theorem 12′.** Let T ≥ 2, let all blocks lie in one interval of length ≤ hT², Λ_0 := ∫_{ℝ∖Σ}|f^|²+e^{−3C_0T}‖f‖². No condition on |Σ| and on the number of components of Σ. Let Z be a union of intervals [jρ,(j+1)ρ), j ∈ ℤ, ρ = T(log T)^{10}/h, a = (log T)^5/h. Then for T ≥ C and every block I
 log(∫_I|f|²/Λ_0) ≤ C|S∩I|{|Z|+|(Σ+(−a,a))∖Z|·(1+Ce^{−c_6Θ}(1+β/h))}+C(log T)².

**Lemma G (geometry only).** Let c_6 ∈ (0,1/4]. There are η ∈ (0,1/100), c ∈ (0,1/10), C, depending on c_6 only, with the following property. Let a finite family of disjoint intervals with mutual distances ≥ h be given, n := (1/h)Σ(|I|+h) ≥ C. Then for all members K with |K| ≤ hn^η, except at most Cn^{1−η/2} of them, there are disjoint intervals (blocks) with mutual distances ≥ h that cover all members, K being one of the blocks, a set 𝒢 of positive integers and t_k ∈ (0,1] (k ∈ 𝒢), such that two different blocks of lengths ≥ s_k have distance ≥ t_ks_k for k ∈ 𝒢, and e^{−c_6Θ}(1+β/h) ≤ Cn^{1−c}; here β = the longest block, and Θ, t̃_k are formed with the levels k ∈ 𝒢 with s_k ≤ β.

**Task.** Prove Theorem 12, Theorem 12′ (Theorem 12 or its proof may be used) and Lemma G, or show that a statement is false or needs a further hypothesis. If time is short: first Theorem 12, then Lemma G, then Theorem 12′.
