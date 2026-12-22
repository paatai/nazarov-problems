Curated by Paata Ivanisvili

# density-zero-spectrum-3 — Constructor A: N161 has a positive answer

STATUS: **PROVED** (22 December 2026, Pacific time; not yet audited). There is a nonzero F ∈ L¹(ℝ) ∩ L^∞(ℝ) that vanishes outside a set of finite measure and whose spectrum has uniform density zero. This answers the question of Nazarov and Olevskii (Remark at the end of §2 of *A function with support of finite measure and "small" spectrum*) in the affirmative. The construction gives general functions, not indicators. The indicator version stays open.

## 0. Claims

For F ∈ L¹(ℝ) the *spectrum* is Q = closure of {ξ : F̂(ξ) ≠ 0}. Its *uniform density* is D*(Q) = lim_{R→∞} sup_{x∈ℝ} |Q ∩ (x−R, x+R)|/(2R). The limit exists by Fekete's lemma, and D* is invariant under dilations and translations.

**Theorem 1.** *There are a function F ∈ L¹(ℝ) ∩ L^∞(ℝ), F ≢ 0, and a measurable set S ⊂ ℝ with |S| < ∞ such that F = 0 almost everywhere on ℝ∖S and D*(spec F) = 0. One can take F real-valued. One can also arrange spec F ∩ (−X, X) = ∅ for some X > 0.*

Since L¹ ∩ L^∞ ⊂ L², F is an example in the sense of the question.

**Lemma 3 (one stage, the core).** Stated in Section 4: given a compactly supported smooth G, a frequency cut-off θ and the error ê = Ĝ(1−θ), it constructs finitely many pulse trains P_k, supported on a set of small measure, such that G − ΣP_k has a much smaller error outside an explicit set of "copies". The copies are unit intervals with small density at every scale.

## Claim ledger

| # | Claim | Tag |
|---|---|---|
| L1 | Lemma 1 (pulse trains: transform formula, support, norms) | [proved] |
| L2 | Lemma 2 (time tails of a band-limited piece of a compactly supported function) | [proved] |
| L3 | Lemma 3 (one stage) | [proved] |
| L4 | Lemma 4 (geometry of the copies; uniform density) | [proved] |
| T1 | Theorem 1 | [proved] |
| N1 | Numerical illustrations: copy structure and uniform tails (`code_A/check_encoding.py`); one full stage of Lemma 3 with toy parameters (`code_A/check_stage.py`) | [numerical] |
| O1 | Indicator version; D*(spec 1_S) < 1 for some 0 < \|S\| < ∞ | [open], not touched |

## 1. Conventions

**Fourier transform.** In the proofs f̂(x) = ∫ f(t)e^{−itx}dt, so (fg)^ = (1/2π) f̂ * ĝ. In the normalization F̂(ξ) = ∫F(t)e^{−2πitξ}dt used in the source, the spectrum is our spectrum divided by 2π. Dilations do not change D*.

**Fixed functions.**
- ψ ∈ C_c^∞(−1,1): even, ψ ≥ 0, ∫ψ = 1.
- ρ ∈ C_c^∞(−1,1): 0 ≤ ρ ≤ 1, ρ = 1 on [−½,½].
- χ ∈ C_c^∞(−1,1): 0 ≤ χ ≤ 1, Σ_{i∈ℤ}χ(x−i) = 1 for all x. (At most two terms are nonzero at each x.)
- η ∈ C^∞(ℝ): 0 ≤ η ≤ 1, η = 0 on (−∞,0], η = 1 on [1,∞).

For a compact interval I = [a,b] and 0 ≤ u < v put
Φ_{I;u,v}(x) = η((x−a+v)/(v−u)) · η((b+v−x)/(v−u)).
Then Φ_{I;u,v} = 1 on [a−u, b+u] and Φ_{I;u,v} = 0 outside (a−v, b+v), and |Φ_{I;u,v}^{(q)}| ≤ C_q (v−u)^{−q} for every q ≥ 0.

**Constants.** Fix an integer r ≥ 2 (in Section 6, r = 130). C denotes positive constants that depend only on r and on the fixed functions; C may change from line to line.

Elementary facts:
(1.1) ψ̂ is real, |ψ̂| ≤ 1, |1 − ψ̂(u)| ≤ u²/2, |ψ̂(u)| ≤ C(1+|u|)^{−r}, |ρ̂(u)| ≤ C(1+|u|)^{−r}.
The second one: ψ is even, so 1 − ψ̂(u) = ∫ψ(t)(1−cos tu)dt ≤ u²∫ψ(t)t²/2 dt ≤ u²/2. The last two are integrations by parts.

## 2. Pulse trains

**Lemma 1.** *Let λ > 0, 0 < w < π/λ, H ∈ C_c^∞(ℝ), t_n = 2πn/λ (n ∈ ℤ). Put μ = Σ_n (2π/λ) H(t_n) δ_{t_n} (a finite sum), ψ_w(t) = w^{−1}ψ(t/w), and P = μ * ψ_w.*
- (i) P̂(x) = ψ̂(wx) Σ_{m∈ℤ} Ĥ(x−λm) *for all x ∈ ℝ; the series converges absolutely.*
- (ii) *P vanishes outside the union of the intervals (t_n−w, t_n+w) with H(t_n) ≠ 0. If H = 0 off [−T,T] and λT ≥ 2π, then |{P ≠ 0}| ≤ 4wλT/π, and the total variation satisfies ‖μ‖ ≤ 4T‖H‖_∞.*
- (iii) ‖P‖_1 ≤ ‖μ‖, |μ̂| ≤ ‖μ‖ *everywhere, and* ‖P‖_∞ ≤ (2π/λ)‖H‖_∞‖ψ‖_∞/w.

*Proof.* (i) For K ∈ C_c^∞(ℝ) and a > 0 the Poisson summation formula reads Σ_n K(na) = a^{−1}Σ_m K̂(2πm/a). Take K(t) = H(t)e^{−itx} and a = 2π/λ. Then K̂(ζ) = Ĥ(ζ+x) and
μ̂(x) = Σ_n (2π/λ)H(t_n)e^{−it_nx} = Σ_m Ĥ(x+λm) = Σ_m Ĥ(x−λm).
Ĥ is a Schwartz function, so the series converges absolutely. Finally P̂ = μ̂·ψ̂_w and ψ̂_w(x) = ψ̂(wx).
(ii) The first statement is clear. The number of n with |t_n| ≤ T is at most λT/π + 1 ≤ 2λT/π, since λT/π ≥ 2. Every pulse has length 2w, and ‖μ‖ ≤ (2π/λ)(2λT/π)‖H‖_∞.
(iii) ψ_w ≥ 0 and ∫ψ_w = 1 give the first two bounds. The pulses are disjoint, because t_{n+1}−t_n = 2π/λ > 2w. So |P| ≤ max_n (2π/λ)|H(t_n)| ‖ψ‖_∞/w. ∎

## 3. Time tails of a piece

**Lemma 2.** *Let G ∈ L¹(ℝ), G = 0 off [−T′,T′]. Let 𝔪 ∈ C^∞(ℝ) be supported in an interval of length 2 with |𝔪^{(r)}| ≤ B. Put g(t) = (1/2π)∫Ĝ(x)𝔪(x)e^{itx}dx. If T ≥ 4T′, then ∫_{|t|≥T/2}|g(t)|dt ≤ C B ‖G‖_1 T^{1−r}.*

*Proof.* g = G * h with h(s) = (1/2π)∫𝔪(x)e^{isx}dx. After r integrations by parts, |h(s)| ≤ (1/2π)|s|^{−r}∫|𝔪^{(r)}| ≤ (B/π)|s|^{−r}. If |t| ≥ T/2 ≥ 2T′ and |u| ≤ T′, then |t−u| ≥ |t|/2. Hence |g(t)| ≤ ‖G‖_1(B/π)(|t|/2)^{−r}. Integrate over |t| ≥ T/2 and use r ≥ 2. ∎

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

## 5. Geometry of the copies

**Lemma 4.** *Let the parameters be as in Lemma 3 and Q″ = ∪_{0≤k<N}∪_{1≤|m|≤M}(I_{k,m}+[−1,1]). Then:*
- (i) Q″ ⊂ {x : 3Ω ≤ |x| ≤ 3T/w};
- (ii) *the 2NM intervals I_{k,m}+[−1,1] (0 ≤ k < N, 1 ≤ |m| ≤ M) are pairwise disjoint;*
- (iii) |Q″ ∩ W| ≤ 40|W|/T + 16 *for every interval W;*
- (iv) |Q″| ≤ 8NM ≤ 2Λ/T.

*Proof.* The interval I_{k,m}+[−1,1] is [c_{k,m}−2, c_{k,m}+2], where c_{k,m} = i_k+λ_km. For m ≥ 1, c_{k,m} = (Λm−Ω) + k(1+κm). For m ≤ −1, c_{k,m} = (−Λ|m|−Ω) − k(κ|m|−1).
For fixed m the centres lie in an interval of length (N−1)(1+κ|m|) ≤ N(1+κM) ≤ Λ/4: for m ≥ 1 in [Λm−Ω, Λm−Ω+Λ/4], for m ≤ −1 in [−Λ|m|−Ω−Λ/4, −Λ|m|−Ω]. Call this the m-th group. Consecutive centres of one group are at distance 1+κ|m| or κ|m|−1, hence at least T−1 ≥ 15.
(i) For every point of Q″ we have |x| ≥ Λ−Ω−2 ≥ 3Ω, since Λ ≥ 4Ω+10. Also |x| ≤ ΛM+Ω+Λ/4+2 ≤ ΛM+Λ/2. Since M ≤ AT+1, ΛM ≤ ATΛ+Λ = T/w+Λ. And Λ = 1/(Aw) ≤ T/w. So |x| ≤ T/w+3Λ/2 ≤ 3T/w.
(ii) Inside a group the centres are at distance ≥ 15 > 4. The thickened groups have length ≤ Λ/4+4. Thickened groups of the same sign are separated by gaps ≥ Λ−Λ/4−4 ≥ Λ/2. Groups of different signs are separated by (−3Ω, 3Ω).
(iii) Let |W| = R. By the separations in (ii), W meets at most 2(2R/Λ+1) thickened groups. Suppose W meets p intervals of the m-th group. Their centres lie in W+[−2,2] and are ≥ T−1 apart, so (p−1)(T−1) ≤ |W∩𝒢_m|+4, where 𝒢_m is the thickened group. Hence p ≤ |W∩𝒢_m|/(T−1)+2. Each interval has length 4, and the sets W∩𝒢_m are disjoint. Therefore
|Q″∩W| ≤ 4R/(T−1) + 8(4R/Λ+2) ≤ 8R/T + 32R/Λ + 16 ≤ 40R/T + 16,
since Λ ≥ T.
(iv) There are 2NM intervals of length 4, and Λ ≥ 4NκM = 4NTM. ∎

## 6. Proof of Theorem 1

**6.1 Choices.** Let r = 130 and F_0 = ψ. Then F_0 ∈ C_c^∞(−1,1), ‖F_0‖_1 = 1, F̂_0 = ψ̂ and F̂_0(0) = 1. Integration by parts gives |F̂_0(x)| ≤ K_0|x|^{−r} for x ≠ 0, with K_0 = ‖ψ^{(r)}‖_1. Put w_0 = 1 and θ_0 = 0. Let T_1 be large; how large is fixed in 6.3–6.7, depending only on r and the fixed functions. Put T_{j+1} = T_j^6 and a_j = 4^j.

**6.2 The recursion.** For s ≥ 1 and j ≥ s put v_{s,s−1} = δ_s/2 and v_{s,j} = δ_s(2−2^{s−j}), where δ_s = T_s^{−1/2}. Let 𝒞_s be the set of copy intervals I^{(s)}_{k,m} (0 ≤ k < N_s, 1 ≤ |m| ≤ M_s) of stage s, and
θ_j = Σ_{s=1}^{j}Σ_{I∈𝒞_s}Φ_{I; v_{s,j−1}, v_{s,j}}.

Stage j ≥ 1 is Lemma 3 with the following data:
- G = F_{j−1}, T′ = T_{j−1}+1 (T′ = 1 for j = 1), K = K_{j−1}, w_* = w_{j−1};
- θ = θ_{j−1}, δ_0 = 1 for j = 1 and δ_0 = δ_{j−1}/2 for j ≥ 2;
- T = T_j, a = a_j, θ′ = θ_j.

Its parameters are denoted Ω_j, N_j, δ_j = T_j^{−1/2}, κ_j = T_j, A_j, M_j, Λ_j, w_j, and its pulse trains P_{j,k}. Put F_j = F_{j−1} − Σ_kP_{j,k}, K_j = K_{j−1} + CT_j‖ê_{j−1}‖_1 (the constant of Lemma 3(c)), and ê_j = F̂_j(1−θ_j).

*The hypotheses of Lemma 3 hold at every stage.*
- F_{j−1} ∈ C_c^∞ vanishes off [−T_{j−1}−1, T_{j−1}+1], by Lemma 3(a) at stage j−1.
- |F̂_{j−1}(x)| ≤ K_{j−1}(w_{j−1}|x|)^{−r}, by Lemma 3(c).
- T_j = T_{j−1}^6 ≥ max(4T_{j−1}+4, 16).
- *Cut-offs.* Let H_s = {x : 3Ω_s ≤ |x| ≤ 3T_s/w_s}. By Lemma 4(i), Q″_s ⊂ H_s. Since Ω_{s+1} ≥ T_{s+1}/w_s > T_s/w_s, the sets H_s are pairwise disjoint and lie further from 0 as s grows. The support of Φ_{I;v_{s,j−1},v_{s,j}} lies in I+(−2δ_s,2δ_s) ⊂ I+[−1,1] ⊂ Q″_s. By Lemma 4(ii) and the disjointness of the H_s, the summands of θ_j have pairwise disjoint supports. So θ_j ∈ C^∞ and 0 ≤ θ_j ≤ 1.
- The summand of (s, I) in θ_j equals 1 on I+[−v_{s,j−1}, v_{s,j−1}]. This set contains the support of the same summand in θ_{j−1}. So θ_j = 1 on supp θ_{j−1}. Since v_{j,j−1} = δ_j/2, θ_j = 1 on I+[−δ_j/2,δ_j/2] for I ∈ 𝒞_j. So θ_j is admissible as θ′.
- The transition widths of θ_{j−1} are v_{s,j−1}−v_{s,j−2}. They equal δ_s2^{s−j+1} for s < j−1 and δ_{j−1}/2 for s = j−1. All of them are ≥ δ_{j−1}/2. Indeed, for s < j−1, 2^{j−1−s} ≤ 4^{6^{j−1−s}−1} ≤ T_s^{(6^{j−1−s}−1)/2} = (T_{j−1}/T_s)^{1/2}, since T_s ≥ 16. Hence |θ_{j−1}^{(q)}| ≤ C_q(δ_{j−1}/2)^{−q}, the hypothesis of Lemma 3 with δ_0 = δ_{j−1}/2.
- In addition, supp θ_j ⊂ Q := ∪_{s≥1}Q″_s for every j. (6.0)

**6.3 Sizes.** Put ε_j = ‖ê_j‖_1 + ‖ê_j‖_∞; note ê_0 = ψ̂. For T_1 large we show by induction:
- (I1) 1/w_j ≤ T_j^{16} and N_j ≤ T_j^4 for j ≥ 1;
- (I2) K_j ≤ L and ‖F_j‖_1 ≤ L for j ≥ 0, where L = K_0 + 1 + (C+2)T_1ε_0;
- (I3) ε_j ≤ T_j^{−40} for j ≥ 1.

(I1) By Lemma 3(e), N_1 ≤ 3T_1 ≤ T_1^4 and 1/w_1 ≤ 10·16·27·T_1^7 ≤ T_1^{16}. For j ≥ 2, (I1) at stage j−1 gives N_j ≤ 3T_j/w_{j−1} ≤ 3T_jT_{j−1}^{16} = 3T_j^{1+8/3} ≤ T_j^4. Then 1/w_j ≤ 10·16^j·N_j³T_j⁴ ≤ 270·16^jT_j^{15} ≤ T_j^{16}, because T_j ≥ T_1^j ≥ 270·16^j if T_1 ≥ 4320.
(I2) By Lemma 3(b),(c), K_j ≤ K_{j−1} + CT_jε_{j−1} and ‖F_j‖_1 ≤ ‖F_{j−1}‖_1 + 2T_jε_{j−1}. The increments are ≤ (C+2)T_1ε_0 for j = 1. For j ≥ 2 they are ≤ (C+2)T_jT_{j−1}^{−40} = (C+2)T_{j−1}^{−34}, whose sum is ≤ 1 for T_1 large.
(I3) Lemma 3(d) at stage j gives
ε_j ≤ C(1+1/w_j)[N_j(K_{j−1} + δ_0^{−r}‖F_{j−1}‖_1)T_j^{1−r} + ε_{j−1}T_j^{1−r/2}].
- j = 1: δ_0 = 1, so ε_1 ≤ C·2T_1^{16}[3T_1(K_0+1)T_1^{1−r} + ε_0T_1^{1−r/2}] ≤ C′T_1^{17−r/2} = C′T_1^{−48} ≤ T_1^{−40}.
- j ≥ 2: δ_0^{−r} = 2^rT_{j−1}^{r/2} = 2^rT_j^{r/12}, so
ε_j ≤ C·2T_j^{16}[T_j^4·2^{r+1}L·T_j^{r/12+1−r} + T_{j−1}^{−40}T_j^{1−r/2}] ≤ C′L(T_j^{21−11r/12} + T_j^{17−r/2}) ≤ 2C′LT_j^{−48}.
This is ≤ T_j^{−40}, because L ≤ CT_1 and T_j ≥ T_1^6. Here C′ depends only on r and the fixed functions.

**6.4 Convergence.** By Lemma 3(b), Σ_k‖P_{j,k}‖_1 ≤ 2T_jε_{j−1}. This is ≤ 2T_{j−1}^{−34} for j ≥ 2. Also Σ_k‖P_{j,k}‖_∞ ≤ 2A_j‖ψ‖_∞ε_{j−1}. Since A_j = 4^jN_jT_j ≤ 4^jT_j^5, this is ≤ 2‖ψ‖_∞4^jT_{j−1}^{−10} for j ≥ 2. So F_j converges in L¹(ℝ) and uniformly to a function F ∈ L¹ ∩ L^∞.

**6.5 Support.** Let S = [−1,1] ∪ ∪_{j,k}{P_{j,k} ≠ 0}. By Lemma 3(a), |S| ≤ 2 + Σ_j 3/4^j = 3. Every F_j vanishes off S, and a subsequence converges almost everywhere. So F = 0 a.e. on ℝ∖S.

**6.6 Spectrum.** Every Q″_s is a finite union of compact intervals contained in H_s, and inf{|x| : x ∈ H_s} = 3Ω_s → ∞. So every bounded set meets only finitely many Q″_s, and Q is closed. Let x ∉ Q. By (6.0), θ_j(x) = 0, so F̂_j(x) = ê_j(x) and |F̂_j(x)| ≤ ε_j → 0. Since F_j → F in L¹, F̂_j(x) → F̂(x). Thus F̂ = 0 off the closed set Q, and spec F ⊂ Q. In particular spec F ∩ (−3Ω_1, 3Ω_1) = ∅.

*D*(Q) = 0.* Fix η ∈ (0,1) and s_0 with 40/T_{s_0} ≤ η. Let W be an interval of length R ≥ 1. The sets H_s^+ = H_s ∩ [0,∞) are disjoint intervals, ordered by s and each of length ≥ Λ_s. Those with s ≥ s_0 that meet W have consecutive indices s_a ≤ s ≤ s_b, and H_s^+ ⊂ W for s_a < s < s_b. For such middle s, Lemma 4(iv) gives |Q″_s| ≤ 2Λ_s/T_s ≤ η|H_s^+|, and the sum of these terms is ≤ ηR. For s ∈ {s_a, s_b}, Lemma 4(iii) gives |Q″_s ∩ W| ≤ 40R/T_s + 16 ≤ ηR + 16. Treat W ∩ (−∞,0] in the same way. Put c(η) = Σ_{s<s_0}|Q″_s| < ∞. Then
|Q ∩ W| ≤ c(η) + 2(ηR + 2(ηR+16)) = c(η) + 6ηR + 64.
So sup_x|Q∩(x−R,x+R)|/(2R) ≤ 3η + (c(η)+64)/(2R), hence D*(Q) ≤ 3η for every η, and D*(spec F) ≤ D*(Q) = 0.

**6.7 F ≢ 0.** At stage 1, ê_0 = F̂_0 = ψ̂, and the piece with i_{k_0} = 0 (k_0 = Ω_1) has ĝ_{1,k_0}(y) = ψ̂(y)χ(y)/ψ̂(w_1y). Let x_0 = λ_{1,k_0}, the centre of I^{(1)}_{k_0,1}. In F̂_1(x_0) = ψ̂(x_0) − Σ_kψ̂(w_1x_0)Σ_mĤ_{1,k}(x_0−λ_{1,k}m) the term k = k_0, m = 1 equals
ψ̂(w_1x_0)(ĝ_{1,k_0}(0) + D_{k_0}(0)) = ψ̂(w_1x_0)(1 + D_{k_0}(0)).
Here ψ̂(w_1x_0) ≥ ½, because w_1x_0 ≤ 2/A_1 ≤ 1, and |D_{k_0}(0)| ≤ CT_1^{1−r} (Step 3 of Lemma 3).
The other terms: x_0 is at distance ≥ T_1/2 from every other copy interval I^{(1)}_{k,m} with m ≠ 0 (centres of one group are ≥ T_1−1 apart, groups are ≥ Λ_1/2 apart), and at distance ≥ Λ_1−Ω_1−1 ≥ T_1/2 from every [i_k−1,i_k+1]. As in (4.3)–(4.4), their sum is ≤ C‖ψ̂‖_1T_1(T_1²/2)^{−r} + C‖ψ̂‖_1T_1^{1−r} ≤ CT_1^{1−r}. Also |ψ̂(x_0)| ≤ K_0Λ_1^{−r}.
Hence |F̂_1(x_0)| ≥ ¼ for T_1 large. And |F̂(x_0)−F̂_1(x_0)| ≤ Σ_{j≥2}‖F_j−F_{j−1}‖_1 ≤ Σ_{j≥2}2T_{j−1}^{−34} ≤ ⅛, so F̂(x_0) ≠ 0.

**6.8 Real-valued examples.** F̄ vanishes off S and its transform is \overline{F̂(−·)}, so spec F̄ = −spec F. Thus Re F and Im F vanish off S, and their spectra lie in Q ∪ (−Q). Upper Banach density is subadditive, so D*(Q ∪ (−Q)) ≤ 2D*(Q) = 0. At least one of Re F, Im F is nonzero. The normalization with 2π only dilates the spectrum. ∎

## 7. What this means for the question of the sheet

- **The question (N161) is answered: YES.** The function of Theorem 1 is bounded, integrable, can be taken real, and its spectrum has a gap around 0.
- *Still open, not touched here:*
 - the indicator version, and even D*(spec 1_S) < 1 for some 0 < |S| < ∞;
 - the growth of h*(R) = sup_x|Q∩(x−R,x+R)| (not examined; it is o(R) here);
 - whether a *Riesz skeleton* Λ+[−W,W] with full periodizations carries an example (Problem 1 of `paper/density-zero-spectrum`). Our spectrum is built from many arithmetic progressions, not from a Riesz skeleton.
- *Relation to the first pass.* Theorem B of the first pass (no indicators on separated skeletons) is untouched. With Theorem 1 it shows that the indicator case is really harder: general functions with D* = 0 exist. The exclusions of the first pass (Benedicks periodization, supports with periodic gaps, separated Riesz-type spectra for indicators) do not apply to this construction. Its spectrum has no such structure, and its support contains pulses on many different lattices.
- *Where the earlier obstructions broke.* The nonlinear iterations of Nazarov–Olevskii type double the spectrum. The present construction is linear: errors are encoded, never squared. The first-pass note says that exact vanishing "seems to need multiplication by functions of the full current state". Here it comes instead from sampling: the pulses occupy a set of small measure, and only the copies of the error at high frequencies remain.

## 8. Literature

**Read in full for this work.**
- F. Nazarov, A. Olevskii, arXiv:1701.09114 (the source; proof of the Theorem and the Remark).
- P. P. Kargaev, A. L. Volberg, *Three results concerning the support of functions and their Fourier transforms*, Indiana Univ. Math. J. **41** (1992), 1143–1164, DOI 10.1512/iumj.1992.41.41057. Section 2 realizes a small function on (−π,π) as the transform of Σ_n sgn(λ_n)·1_{[n−|λ_n|,n+|λ_n|]} by an implicit function theorem. Section 3 iterates this at the dilated scales N_0⋯N_k and gets |{φ̂ = 0}| = ∞ with a support of finite measure. The idea of killing the transform on windows with sums of short intervals is theirs; our single pulse train is a smooth variant of it.

**Method, credit.** The formula of Lemma 1(i) is the classical spectrum of sampled (pulse-amplitude modulated) signals. It is textbook material in signal theory. The new points are:
1. unit pieces of the error with *different sampling rates in arithmetic progression*, so that the copies have small density at every scale (Lemma 4);
2. the exact in-band identity, from the pre-division by ψ̂(w·);
3. growing cut-offs, so that old transition zones carry no error;
4. a recursion in which all losses are polynomial and all gains are arbitrarily high powers.

**Novelty: NEW AS FAR AS WE CAN TELL.** The question appears only in [NO]. None of its 7 citing works (2017–2024) treats uniform density (checked in the first pass, 2026-12-06). The project's literature sweeps of December 2026 (`catalog/recheck/sweep2_E1.md`, `sweep3_F.md`) found nothing. Web searches on 22 December 2026 for the statement and for multi-rate pulse constructions returned only the source and textbook sampling theory. A Zenodo record of 6 December 2026 on uniform density of translational tilings at level zero is about a different question (already classified in `sweep3_F.md`). I did not search the Russian-language literature beyond the references above.

**Numerical illustration (no proof depends on it).** `code_A/check_encoding.py` tests a variant with slowly varying widths, for one piece at rate λ = 40. Between T = 20 and T = 80, the largest value of the transform at distance ≥ ½ from all copies drops from 3·10^{−5} to below 10^{−9}. The bound holds uniformly for the copies m = 1, 10, 100, 1000, 10000. `code_A/check_stage.py` runs one full stage of Lemma 3 with toy parameters (11 pieces, rates 300+20k, T = 10, 20, 40, 80). As T grows, the error in the band falls from 2.5·10^{−4} to 2·10^{−10}, relative to max|Ĝ|. The transform at distance ≥ ½ from the copies falls from 10^{−2} to 1.5·10^{−7}. The copies have the predicted shape.

## 9. Steps an auditor should attack hardest

1. **Lemma 3, Step 1.** The exact identity in the band: ψ̂(wx) ≥ ½ on [−Ω−1,Ω+1], the pre-division, and the m = 0 term.
2. **Lemma 3, Step 4.** Uniformity of the bound (4.5) in the piece k and in *all* m ≠ 0, including the damped copies |m| > M. Here the index M = ⌈AT⌉ enters only through wΛM ≥ T.
3. **θ′ = 1 on supp θ.** Without this, the error in the transition zones of the old cut-offs would never decrease. Check the growing radii v_{s,j}, the disjointness of the supports, and the derivative bound with δ_0 = δ_{j−1}/2.
4. **Section 6.3.** The exponents: 1/w_j ≤ T_j^{16}, N_j ≤ T_j^4, ε_j ≤ T_j^{−40} with r = 130 and T_{j+1} = T_j^6. The constant L contains T_1, and it must be beaten by T_j ≥ T_1^6.
5. **Lemma 4(iii) and Section 6.6.** The density bound must hold for every window position and length. The end stages of a window need Lemma 4(iii). Only finitely many stages have 40/T_s > η.
6. **Section 6.7.** The main term at x_0 is ≥ ½(1−o(1)), and all other terms are o(1) as T_1 → ∞.

## 10. Proposed sheet text (LaTeX, for `problems/N161-*/problem.tex`, section "Our progress")

```latex
\textbf{Answer: yes.} There are $F\in L^1(\R)\cap L^\infty(\R)$, $F\not\equiv0$, real-valued, and a set $S$ of finite measure
such that $F=0$ a.e.\ on $\R\setminus S$ and the spectrum $Q$ of $F$ has uniform density zero:
$\lim_{R\to\infty}\sup_x|Q\cap(x-R,x+R)|/(2R)=0$. One can also arrange $Q\cap(-X,X)=\emptyset$ for some $X>0$.

\emph{Proof in brief.} Start with $F_0\in C_c^\infty$. At stage $j$ the current function has a small error, the part of its
transform outside the allowed set. Split the error in a large band into $N_j$ pieces with transforms in unit intervals and
encode piece $k$ by a sum of pulses of width $w_j$ at the points $2\pi n/\lambda_k$, $|2\pi n/\lambda_k|\le T_j$, with
$\lambda_k=\Lambda_j+T_jk$. The pulses occupy a set of measure at most $3\cdot4^{-j}$. In the band the encoded function
equals the piece up to an error faster than any power of $T_j$; dividing the piece by the transform of the pulse makes the
main term exact. Elsewhere its transform consists of copies of the piece at $i_k+\lambda_km$ and of tails smaller than any
power of $T_j$. For fixed $m$ the copies of all pieces form an arithmetic progression with step $1+T_jm$. So they have
measure at most $40R/T_j+16$ in every window of length $R$, and the copies of all stages together have uniform density zero.
With $T_{j+1}=T_j^6$ all losses are polynomial in $T_j$ and all gains are high powers. The corrections converge in $L^1$ and
$L^\infty$, and the errors tend to $0$. The limit vanishes off a set of measure at most $3$, and its transform vanishes off
the copies.

\emph{Credit.} Killing a transform on windows with sums of short intervals goes back to Kargaev and Volberg \cite{KV}. The
transform of a pulse train is the classical spectrum of a sampled signal. New are the many sampling rates in arithmetic
progression and the recursion.

\noindent\emph{Still open:} the indicator version, and even whether $D^*(\operatorname{spec}1_S)<1$ for some $S$ with
$0<|S|<\infty$; whether a Riesz skeleton carries an example.
```
Bibliography entry `KV` is already on the sheet (P.~P.~Kargaev, A.~L.~Volberg, Indiana Univ.\ Math.\ J.\ \textbf{41} (1992), 1143--1164).

## Errata after the audit (22 December 2026, PT)

The text above is unchanged (its md5 was f6318f021dd425e08c7101a9f5a1877b). Items 1–4 are the fixes F1–F4 of `audit_hostile_A.md`; item 5 comes from `audit_hostile_B.md`. No statement and no proof changes. Section 10 is superseded by the sheet N161.

1. (6.6, last display) A window (x−R,x+R) has length 2R. So the bound is 6η+(c(η)+64)/(2R), not 3η+(c(η)+64)/(2R). The conclusion D*(Q) = 0 is the same.
2. (6.3, (I2)) ‖F_j‖₁ ≤ L uses K₀ ≥ 1. This is true: ‖g‖₁ ≤ ‖g′‖₁ for g ∈ C_c^∞(−1,1), so K₀ = ‖ψ^{(r)}‖₁ ≥ ‖ψ‖₁ = 1.
3. (Scope; Sections 7 and 10) The function F is not an indicator function. The example of Nazarov and Olevskii for the density in (−R,R) is one. For F = 1_S the question of uniform density stays open.
4. (Section 10) For fixed m the copies form an arithmetic progression with step 1+T_jm if m > 0 and T_j|m|−1 if m < 0; read "with step at least T_j−1".
5. (Credit; Section 8) To be added: Men'shov's correction method with a separate frequency for each piece (A. M. Olevskii, Russian Math. Surveys 40 (1985), no. 3, 181–224, Section 1), the correction theorems with sparse spectrum of Arutyunyan (1984), Kislyakov and Ivanisvili–Kislyakov (2010), where the set for the spectrum contains arbitrarily long intervals, and A. B. Aleksandrov, St. Petersburg Math. J. 19 (2008), 327–374, Theorem 5.12 (L^p, p < 1).
6. (Stronger result) Theorem 1 is contained in Theorem 1′ of `blind_reconstruction_A.md`: the measure of the spectrum in windows of length 2R can grow arbitrarily slowly.
