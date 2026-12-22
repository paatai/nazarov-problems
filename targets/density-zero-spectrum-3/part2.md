
## 4. One stage

**Lemma 3.** *Input.*
- G ∈ C_c^∞(ℝ), G = 0 off [−T′,T′]; K ≥ 0 and 0 < w_* ≤ 1 with |Ĝ(x)| ≤ K(w_*|x|)^{−r} for all x ≠ 0;
- θ ∈ C^∞(ℝ), 0 ≤ θ ≤ 1, and 0 < δ_0 ≤ 1 with |θ^{(q)}| ≤ B_0δ_0^{−q} for 0 ≤ q ≤ r. (B_0 ≥ 1 is fixed; constants C may also depend on B_0.)
- T ≥ max(4T′, 16) and a ≥ 1.

*Put ê = Ĝ(1−θ) and*
Ω = ⌈T/w_*⌉, N = 2Ω+1, δ = T^{−1/2}, κ = T, A = aNT, M = ⌈AT⌉, Λ = ⌈4N(1+κM) + 4Ω + 10⌉, w = 1/(AΛ),
*and, for k = 0,…,N−1, i_k = k−Ω and λ_k = Λ+κk.*

*Pieces.* ĝ_k = ê·χ(·−i_k)/ψ̂(w·), g_k = (1/2π)∫ĝ_k(x)e^{i(·)x}dx, H_k = g_k ρ(·/T), and P_k is the pulse train of Lemma 1 for H = H_k, λ = λ_k and width w.

*Copies.* I_{k,m} = [i_k−1, i_k+1] + λ_k m, 0 ≤ k < N, m ∈ ℤ.

*Let θ′ ∈ C^∞(ℝ) be any function with 0 ≤ θ′ ≤ 1, θ′ = 1 on supp θ, and θ′ = 1 on I_{k,m}+[−δ/2,δ/2] for all k and 1 ≤ |m| ≤ M. Put G′ = G − Σ_kP_k and ê′ = Ĝ′(1−θ′). Then:*
- (a) *P_k ∈ C_c^∞(ℝ) vanishes off (−T−1, T+1), and Σ_k|{P_k ≠ 0}| ≤ 3/a.*
- (b) Σ_k‖P_k‖_1 ≤ 2T‖ê‖_1 *and* Σ_k‖P_k‖_∞ ≤ 2A‖ψ‖_∞‖ê‖_1.
- (c) |Ĝ′(x)| ≤ (K + CT‖ê‖_1)(w|x|)^{−r} *for x ≠ 0.*
- (d) ‖ê′‖_∞ + ‖ê′‖_1 ≤ C(1+1/w)[N(K + δ_0^{−r}‖G‖_1)T^{1−r} + ‖ê‖_1T^{1−r/2}].
- (e) w ≤ w_*, N ≤ 3T/w_*, 1/w ≤ 10a²N³T⁴, *and λ_k ≤ 2Λ for all k.*

*Remark.* Only the L¹ norm of ê enters the new error in (d), and it is multiplied by T^{1−r/2}. The first term in (d) comes from the frequencies outside the band [−Ω,Ω] and from the time tails of the pieces. It does not contain ê, but it is multiplied by T^{1−r}.

*Proof.* **Preliminaries.** (e): N = 2⌈T/w_*⌉+1 ≤ 2T/w_*+3 ≤ 3T/w_*, since T/w_* ≥ 16. M ≤ AT+1 ≤ 2AT, and 4N+4Ω+11 ≤ NTM, so Λ ≤ 5NTM ≤ 10NAT² and 1/w = AΛ ≤ 10NA²T² = 10a²N³T⁴. Also 1/w ≥ Λ ≥ 4Ω ≥ 1/w_*. Finally κN ≤ 4N(1+κM) ≤ Λ gives λ_k ≤ 2Λ.
Moreover w λ_k ≤ 2wΛ = 2/A < π, and λ_kT ≥ 2π. Since w(Ω+1) ≤ (Ω+1)/(AΛ) ≤ 1/A ≤ 1, (1.1) gives ψ̂(wx) ≥ ½ for |x| ≤ Ω+1. So ĝ_k is well defined, ĝ_k ∈ C_c^∞ is supported in [i_k−1, i_k+1], and |ĝ_k| ≤ 2|ê|χ(·−i_k). As Σ_kχ(·−i_k) ≤ 1,
(4.0) Σ_k‖ĝ_k‖_1 ≤ 2‖ê‖_1.
H_k ∈ C_c^∞ vanishes off (−T,T), so Lemma 1 applies.

**(a)** By Lemma 1(ii) and w ≤ 1, P_k vanishes off (−T−1,T+1), and |{P_k ≠ 0}| ≤ 4wλ_kT/π ≤ 8wΛT/π = 8T/(πA) = 8/(πaN). Sum over the N values of k.

**(b)** ‖H_k‖_∞ ≤ ‖g_k‖_∞ ≤ ‖ĝ_k‖_1/(2π). By Lemma 1, ‖P_k‖_1 ≤ ‖μ_k‖ ≤ 4T‖H_k‖_∞ ≤ (2T/π)‖ĝ_k‖_1. By (4.0),
(4.1) Σ_k‖μ_k‖ ≤ (4T/π)‖ê‖_1 ≤ 2T‖ê‖_1.
Also ‖P_k‖_∞ ≤ (2π/λ_k)‖H_k‖_∞‖ψ‖_∞/w ≤ (2π/Λ)·AΛ‖ψ‖_∞·‖ĝ_k‖_1/(2π) = A‖ψ‖_∞‖ĝ_k‖_1. Sum with (4.0).

**(c)** |P̂_k(x)| = |ψ̂(wx)||μ̂_k(x)| ≤ C(w|x|)^{−r}‖μ_k‖ by (1.1). Use (4.1) and w ≤ w_*.

**(d)** *Step 1 (exact identity).* Let D_k = Ĥ_k − ĝ_k = −(g_k(1−ρ(·/T)))^. By Lemma 1(i), P̂_k(x) = ψ̂(wx)Σ_mĤ_k(x−λ_km). The term m = 0 is
ψ̂(wx)ĝ_k(x) + ψ̂(wx)D_k(x) = ê(x)χ(x−i_k) + ψ̂(wx)D_k(x).
Since Ĝ = Ĝθ + ê,
Ĝ′ = Ĝθ + E_1 − E_2 − E_3, where
E_1 = ê(1 − Σ_kχ(·−i_k)), E_2 = ψ̂(w·)Σ_kD_k, E_3(x) = ψ̂(wx)Σ_kΣ_{m≠0}Ĥ_k(x−λ_km).
θ′ = 1 on supp θ, so (1−θ′)Ĝθ = 0 and
(4.2) ê′ = (1−θ′)(E_1 − E_2 − E_3).

*Step 2 (E_1).* If |x| ≤ Ω, every integer i with χ(x−i) ≠ 0 satisfies |i| < Ω+1, hence |i| ≤ Ω, so i is one of the i_k. Therefore Σ_kχ(x−i_k) = 1 and E_1(x) = 0. For |x| > Ω we have |E_1(x)| ≤ |Ĝ(x)| ≤ K(w_*|x|)^{−r}, and w_*Ω ≥ T. So ‖E_1‖_∞ ≤ KT^{−r} and ‖E_1‖_1 ≤ 2Kw_*^{−1}∫_T^∞u^{−r}du ≤ 2Kw_*^{−1}T^{1−r} ≤ 2KNT^{1−r}, because w_*^{−1} ≤ Ω ≤ N.

*Step 3 (E_2).* ĝ_k = Ĝ𝔪_k with 𝔪_k = (1−θ)χ(·−i_k)/ψ̂(w·). On [i_k−1,i_k+1] ⊂ [−Ω−1,Ω+1] we have ψ̂(w·) ≥ ½ and w ≤ 1. By the Leibniz rule and the hypothesis on θ, |𝔪_k^{(r)}| ≤ Cδ_0^{−r}. Since ρ = 1 on [−½,½] and T ≥ 4T′, Lemma 2 gives
|D_k(x)| ≤ ‖g_k(1−ρ(·/T))‖_1 ≤ ∫_{|t|≥T/2}|g_k| ≤ Cδ_0^{−r}‖G‖_1T^{1−r} for all x.
With |ψ̂| ≤ 1 and ∫|ψ̂(wx)|dx = ‖ψ̂‖_1/w we get ‖E_2‖_∞ + ‖E_2‖_1 ≤ C(1+1/w)Nδ_0^{−r}‖G‖_1T^{1−r}.

*Step 4 (E_3 where θ′ < 1).* The transform of ρ(·/T) is ζ ↦ Tρ̂(Tζ), so Ĥ_k = (1/2π)ĝ_k * (Tρ̂(T·)). If y has distance d from [i_k−1,i_k+1], then by (1.1)
(4.3) |Ĥ_k(y)| ≤ (1/2π)‖ĝ_k‖_1 sup_{|ζ|≥d}T|ρ̂(Tζ)| ≤ C‖ĝ_k‖_1T(1+Td)^{−r}.
Fix x with θ′(x) < 1 and fix k. Let d_m = dist(x, I_{k,m}), the distance of x−λ_km from [i_k−1,i_k+1]. Let m_1 minimize d_m. For m ≠ m_1 take nearest points p ∈ I_{k,m}, q ∈ I_{k,m_1} to x. Then |m−m_1|λ_k − 2 ≤ |p−q| ≤ d_m + d_{m_1} ≤ 2d_m, so d_m ≥ |m−m_1|λ_k/4 ≥ |m−m_1|Λ/4. By (4.3)
(4.4) Σ_{m≠m_1}|Ĥ_k(x−λ_km)| ≤ C‖ĝ_k‖_1T Σ_{l≥1}2(TlΛ/4)^{−r} ≤ C‖ĝ_k‖_1T^{1−r}.
The term m = m_1 occurs in E_3 only if m_1 ≠ 0.
- If d_{m_1} ≥ δ/2, then |Ĥ_k(x−λ_km_1)| ≤ C‖ĝ_k‖_1T(Tδ/2)^{−r} ≤ C‖ĝ_k‖_1T^{1−r/2}, because Tδ = T^{1/2}.
- Let d_{m_1} < δ/2. Then x ∈ I_{k,m_1}+[−δ/2,δ/2]. As θ′(x) < 1, we must have |m_1| ≥ M+1. So |x| ≥ Λ(M+1) − Ω − 2 ≥ ΛM. By (4.3) |Ĥ_k(x−λ_km_1)| ≤ C‖ĝ_k‖_1T.

Multiply by |ψ̂(wx)|, sum over k and use (4.0). For all x with θ′(x) < 1,
(4.5) |E_3(x)| ≤ C‖ê‖_1 [T^{1−r/2}|ψ̂(wx)| + T|ψ̂(wx)|·1_{|x|≥ΛM}].
Here wΛM = M/A ≥ T, so |ψ̂(wx)| ≤ C(w|x|)^{−r} ≤ CT^{−r} for |x| ≥ ΛM, and ∫_{|x|≥ΛM}|ψ̂(wx)|dx ≤ Cw^{−1}(wΛM)^{1−r} ≤ Cw^{−1}T^{1−r}. Also ∫|ψ̂(wx)|dx ≤ C/w. Since 2−r ≤ 1−r/2,
‖(1−θ′)E_3‖_∞ + ‖(1−θ′)E_3‖_1 ≤ C(1+1/w)‖ê‖_1T^{1−r/2}.

*Step 5.* Insert Steps 2–4 into (4.2). ∎
