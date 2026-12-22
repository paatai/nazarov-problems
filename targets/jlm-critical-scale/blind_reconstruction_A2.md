Curated by Paata Ivanisvili

# Blind reconstruction A2 (level 1): variational formula, rate of convergence, Gaussian bound

- Input: `blind_statements_A2.md`, md5 42f961377a2a30083bdd4a58f789107f, and my own first report `blind_reconstruction_A.md`, md5 13a92e39c91698784adf4cf9b315569b (cited as **A**). Nothing else in the target folder was listed or opened.
- Tuesday 22 December 2026. Start 02:02 PT; first version 02:15 PT.
- Final version 02:28 PT; the proofs are those of the first version, Sections 6–8 and a sharper constant in Section 4.3 were added.
- All proofs were found at level 1.

## 0. Verdicts

| Claim | Verdict | Proof |
|---|---|---|
| Theorem 4: e(Q) exists and is finite if h(Q) < ∞ | VALID | Lemma 5 |
| Theorem 4: p_1(θ) = max{θe(Q)−h(Q)}, attained | VALID | Sections 4.1–4.3 |
| Theorem 4: I(x) = min{h(Q) : e(Q) = x}, attained for every x | VALID | Section 4.4 |
| Theorem 5 | VALID, with better exponents | Section 3 |
| Proposition 11, all parts | VALID | Section 5 |

**Corrections:** none are needed. **Stronger:** in Theorem 5, |p_1(θ)−T^{−1}log E e^{θΦ_T}| ≤ C(1+|θ|)^{9/2}T^{−1/8} for all θ ∈ ℝ and all integers T ≥ 1.

**What was attacked.**
- *Infinite-dimensional noise.* No ball of 𝓧 = ℂ^ℕ is compact. But relative entropy with respect to one fixed probability measure on a Polish space has compact sublevel sets, because this measure is tight. No local compactness is needed (Lemma 6).
- *Φ(T) is neither bounded nor continuous on 𝓧^T;* it is only a measurable function, defined almost surely. Its mean is nevertheless continuous on {h ≤ c}, by Lusin's theorem and since all its exponential moments are finite (Lemma 6).
- *e(Q) is a limit.* It is uniform on {h ≤ c}, with the rate T^{−1/8} (Lemma 5). So e is continuous there.
- *Attainment.* For p_1, large values of h are excluded by (2.5). For I, the set {h ≤ c, e = x} is compact.
- *Ends of the strip.* F_{S_T} is not stationary near 0 and T, where one half of the noise is missing. The negative moments that the proof needs get worse by a factor exp(CJ² log J) only (Lemma 1).
- *Large |θ| in Theorem 5.* The proof has no truncation: the dependence on θ is polynomial in every step.

**Route.** (1) The bounds of A hold for noise restricted to a strip. So Φ(m+n) = Φ(m)+Φ(n)∘σ^m+Δ with log E e^{s|Δ|} ≤ C(1+s)⁸. (2) By the entropy inequality, E_R|Δ| ≤ C(1+h)(m+n)^{7/8} for every law R with entropy ≤ h(m+n). This is all that is needed about dependence. (3) Applied to the tilted laws it gives Theorem 5, applied to Q it gives e(Q). (4) Tilted blocks, averaged over shifts, are nearly optimal; compactness gives an optimal Q; convex duality gives I. (5) Proposition 11: the tilts of A, Lemma 7.1, may also raise frequencies; J_G is the best Gaussian bound.

## 1. Noise in strips

For a Borel set H let F_H(z) = W(1_Hκ_z), κ_z(w) = π^{−1/2}exp(zw̄−|w|²/2), and F̂_H(z) = F_H(z)e^{−|z|²/2} = π^{−1/2}W(1_HK(z,·)). These are the functions F_{W,H} of A, Lemma 3.2; they are entire. A *strip* is a set S = {α < Re w < β} with −∞ ≤ α, β ≤ ∞ and β−α ≥ 1. Its *base* is [α,β]∩ℝ. For real a let F_{S,a}(z) = F_S(a+z)exp(−az−a²/2), so |F_{S,a}(z)| = e^{|z|²/2}|F̂_S(a+z)|. M_a(F_S), m_a(F_S), Y_a(F_S) are defined as in A, Section 2: M_a = max_{|z|≤6}|F_{S,a}|, m_a = max_{|z|≤1}|F_{S,a}|, Y_a = log(M_a/m_a).

For a segment γ ⊂ ℝ without zeros of F_S put Φ_{F_S}(γ) = −(1/2π)Δ_γ arg F_S. This is the flux of A, because ∂_y|z|² = 0 on ℝ. Lemma 2.1 of A is deterministic, so

(1.1) |Φ_{F_S}(γ)| ≤ C_0(1+Y_a(F_S)) for every segment γ ⊂ [a−1,a+1] without zeros of F_S.

**Lemma 1.** The constants do not depend on the strip S.
(a) If a_1,…,a_n are points of the base with |a_j−a_k| ≥ |j−k|/5−1 for all j, k (*spread*), then E exp(qΣ_jY_{a_j}(F_S)) ≤ exp(C(1+q)⁴n) for q ≥ 0.
(b) If γ is a segment of length ≤ 1 in the base, then P(min_γ|F̂_S| ≤ ε) ≤ C√ε for 0 < ε ≤ 1. In particular F_S almost surely has no zeros in the base.

*Proof of (a).* Let q ≥ 1. We bound EΠM_{a_j}^{2q} and EΠm_{a_j}^{−2q}.

*Positive moments.* As in A, ΣM_{a_j}(F_S)² ≤ C_2∫_V|F̂_S|²dA with |V| ≤ Cn. For u ∈ L²(V) we have ∫_VF̂_Sū dA = W(1_Sg_u) and ∫_VF̂ū dA = W(g_u) with the same g_u. So the covariance operator of F̂_S on L²(V) is at most the one of F̂. Its norm is ≤ 2π and its trace is ≤ |V|, and the rest is as in A.

*Negative moments.* By the formula for K, κ_{a+z}(w)exp(−az−a²/2) = κ_z(w−a)e^{−ia Im w}. So F_{S,a}(z) = Σ_kζ_{a,k}z^k/√k! with ζ_{a,k} = W(1_Se_{a,k}), e_{a,k}(w) = e_k(w−a)e^{−ia Im w}, e_k(w) = w̄^ke^{−|w|²/2}/√(πk!). For fixed a the functions e_{a,k} are orthonormal in L²(ℂ).

(1.2) *Let τ_J be the minimum of ∫_{0<Re w<1/2}|Σ_{k<J}c_ke_k|²dA over Σ|c_k|² = 1. Then τ_J ≥ exp(−CJ log(J+1)).* Proof: |Σc_ke_k|² = π^{−1}|p|²e^{−|w|²} with p(w) = Σc̄_kw^k/√k!. Let w_0 = 1/4 and μ = max_{|w−w_0|≤1/8}|p|. By the mean value property on discs of radius 1/8 in D(w_0,1/4), μ² ≤ (64/π)∫_{D(w_0,1/4)}|p|²dA ≤ 64e^{1/4}∫_{0<Re w<1/2}|Σc_ke_k|²dA. By the maximum principle for p(w)(w−w_0)^{1−J} outside the small disc, |p| ≤ μ·10^{J−1} for |w| ≤ 1. By Cauchy's inequality |c_k| ≤ √k! μ10^{J−1}, so 1 ≤ J·J!·100^Jμ². ∎ By the reflection w ↦ −w̄ the same bound holds for −1/2 < Re w < 0.

As S has width ≥ 1, it contains {a < Re w < a+1/2} or {a−1/2 < Re w < a} for every a in the base. So for fixed a the covariance matrix of (ζ_{a,k})_{k<J} is ≥ τ_J·1.

(1.3) *If d = |a−b| and d² ≥ 24J, then |Eζ_{a,k}ζ̄_{b,l}| ≤ 2e^{−d²/16} for k, l < J.* Proof: the left side is at most ∫|e_{a,k}||e_{b,l}|dA. The sets {|w−a| ≥ d/2} and {|w−b| ≥ d/2} cover the plane, so by the Cauchy–Schwarz inequality this is at most the sum of (∫_{|v|≥d/2}|e_k|²)^{1/2} and the same with l. With x = d²/4 ≥ 6J, ∫_{|v|≥d/2}|e_k|²dA = e^{−x}Σ_{i≤k}x^i/i! ≤ 6^ke^{−5x/6} ≤ e^{−x/2}. ∎

Let R = ⌈C_6(J log(J+1))^{1/2}⌉ with a large constant C_6, and split the indices into the R residue classes modulo R. For j ≠ k in one class 𝒦, |a_j−a_k| ≥ |j−k|/10. The covariance matrix Σ^S of (ζ_{a_j,k})_{j∈𝒦,k<J} has diagonal blocks ≥ τ_J·1, and by (1.3) and (1.2) the sums of the absolute values of the other entries of a row are ≤ 4JΣ_{i≥1}exp(−i²R²/1600) ≤ τ_J/2, if C_6 is large. So Σ^S ≥ (τ_J/2)·1. Also Σ^S ≤ Σ^ℂ ≤ (3/2)·1 by the proof of Lemma 2.2 of A. So with N = J|𝒦| the density of the vector is ≤ π^{−N}(2/τ_J)^Ne^{−(2/3)|ζ|²}. As in A, for s ≤ J,

EΠ_{j∈𝒦}m_{a_j}^{−s} ≤ (2(3/τ_J)^J(J!)^{s/2})^{|𝒦|} ≤ exp(CJ²log(J+1)|𝒦|).

Hölder's inequality over the classes gives EΠ_jm_{a_j}^{−2q} ≤ exp(CJ²log(J+1)n/R) if 2qR ≤ J. This holds for some J ≤ Cq²log(q+1), and then J²log(J+1)/R ≤ CJ^{3/2}(log(J+1))^{1/2} ≤ Cq⁴.

*Proof of (b).* For x in the base, E|F̂_S(x)|² = π^{−1}∫_Se^{−|x−w|²}dA(w) ≥ π^{−1}∫_{0<Re v<1/2}e^{−|v|²}dA > 1/4. With this lower bound the proof of Lemma 3.1 of A applies, since only points of ℝ are used in the net. ∎

**Lemma 2 (enlarging a strip).** Let S ⊂ S′ be strips and γ a compact segment in the base of S, |γ| ≥ 1. Then Δ = Φ_{F_{S′}}(γ)−Φ_{F_S}(γ) satisfies log E e^{s|Δ|} ≤ C(1+s)⁸ for s ≥ 0. *C does not depend on S, S′, γ.*

*Proof.* Cut γ in the middle and divide each half into equal pieces of a length λ ∈ [1/2,1], numbered from the outer end. Let a_j be the midpoint of piece j. Then |a_j−a_k| = λ|j−k| and dist(a_j,S′∖S) ≥ (j−1/2)λ ≥ j/5−1. So the pieces of each half form a chain relative to S′∖S in the sense of A, Section 3. The proof of (3.1) in A, Lemma 3.3, applies with F = F_{S′}, F′ = F_S, G = F_{S′∖S}. It uses (2.1), Lemma 2.2 and Lemma 3.1 of A, which are replaced by (1.1), Lemma 1(a) for S and for S′, and Lemma 1(b), and the bound E|Ĝ(z)|² = π^{−1}∫_{S′∖S}e^{−|z−w|²}dA ≤ exp(−dist(z,S′∖S)²). ∎

**Shifts.** For integers a < b let Φ_{[a,b]} = Φ_{F_S}([a,b]) with S = {a < Re w < b}. So Φ(T) = Φ_{[0,T]}. We have K(z+j,w+j) = K(z,w)e^{ij(Im z−Im w)} for j ∈ ℤ. With k_n(z) = ∫_{S_1}K(z,v)φ̄_n(v)dA(v) this gives ∫K(z,w)φ̄_{j,n}(w)dA(w) = e^{ij Im z}k_n(z−j), so for real x

F̂_{{a<Re w<b}}(x) = π^{−1/2}Σ_{j=a}^{b−1}Σ_nk_n(x−j)X_{j,n}, and therefore

(1.4) Φ_{[a,b]} = Φ(b−a)∘σ^a, (σX)_j = X_{j+1}. It is a function of X_a,…,X_{b−1}.

**Corollary 3.** For T, m, n ∈ ℕ and s ≥ 0:
(i) log E e^{s|Φ(T)|} ≤ C(1+s)⁴T;
(ii) Δ_{m,n} := Φ(m+n)−Φ(m)−Φ(n)∘σ^m satisfies log E e^{s|Δ_{m,n}|} ≤ C(1+s)⁸;
(iii) log E exp(s|Φ_T−Φ(T)|) ≤ C(1+s)⁸.

*Proof.* (i) is (1.1) and Lemma 1(a) with the points j−1/2, j ≤ T. For (ii) apply Lemma 2 to the strips {0 < Re w < m} and {m < Re w < m+n} in {0 < Re w < m+n}, with (1.4). (iii) is Lemma 2 with S′ = ℂ. ∎

## 2. Relative entropy

Facts used, for probability measures on a Polish space:

(2.1) H(μ|ν) = sup_f(∫f dμ−log∫e^fdν), f bounded and continuous. So H(·|ν) is convex and weakly lower semicontinuous. For measurable f ≥ 0 and s > 0: ∫f dμ ≤ s^{−1}(H(μ|ν)+log∫e^{sf}dν). For f = 1_A and e^s = 1+1/ν(A): μ(A) ≤ (H(μ|ν)+log 2)/log(1+1/ν(A)).

(2.2) Let ∫e^Xdν < ∞. Then log∫e^Xdν ≥ ∫X dμ−H(μ|ν) if H(μ|ν) < ∞ and X ∈ L¹(μ), with equality for the tilted law μ = R_X = e^Xν/∫e^Xdν if X ∈ L¹(R_X).

(2.3) H decreases under maps. For product measures ν_1⊗ν_2, H(μ|ν_1⊗ν_2) ≥ H(μ_1|ν_1)+H(μ_2|ν_2), with equality if μ = μ_1⊗μ_2.

By (2.3) and shift-invariance, T ↦ H(Q_T|P_T) is superadditive. So h(Q) = sup_TT^{−1}H(Q_T|P_T), and the law of any k consecutive coordinates has entropy at most kh(Q).

**Lemma 4 (nearly additive sequences).** If (x_T)_{T∈ℕ} is real and |x_{m+n}−x_m−x_n| ≤ B(m+n)^{7/8} for all m, n, then x = lim x_T/T exists and |x_T/T−x| ≤ CBT^{−1/8} for all T.

*Proof.* Divide N blocks of length T by the binary tree of A, Lemma 3.4: a node with k ≥ 2 blocks has children with ⌈k/2⌉ and ⌊k/2⌋ blocks. The number of nodes with ⌈log₂k⌉ = h is at most N2^{1−h}. So |x_{NT}−Nx_T| ≤ Σ_{h≥1}N2^{1−h}B(2^hT)^{7/8} ≤ CNBT^{7/8}, that is |x_{NT}/(NT)−x_T/T| ≤ CBT^{−1/8} for all N, T. Comparing x_S/S and x_T/T with x_{ST}/(ST) we see that (x_T/T) is a Cauchy sequence. Then let N → ∞. ∎

**Lemma 5 (e(Q) exists, uniformly).** Let h(Q) < ∞. Then Φ(T) ∈ L¹(Q), the limit e(Q) = lim T^{−1}E_QΦ(T) exists and is finite, and for all T ∈ ℕ and s > 0

(2.4) |e(Q)−T^{−1}E_QΦ(T)| ≤ C(1+h(Q))T^{−1/8},

(2.5) |e(Q)| ≤ s^{−1}(h(Q)+C(1+s)⁴).

*Proof.* Φ(T) is defined P_T-almost surely, hence Q_T-almost surely, because Q_T ≪ P_T. By (2.1) and Corollary 3(i), E_Q|Φ(T)| ≤ s^{−1}(Th(Q)+C(1+s)⁴T). This gives integrability, and (2.5) once the limit exists. By (2.1) and Corollary 3(ii) with s = (m+n)^{1/8}, E_Q|Δ_{m,n}| ≤ s^{−1}((m+n)h(Q)+C(1+s)⁸) ≤ C(1+h(Q))(m+n)^{7/8}. By shift-invariance E_QΦ(n)∘σ^m = E_QΦ(n). So Lemma 4 applies to x_T = E_QΦ(T) with B = C(1+h(Q)). ∎

**Lemma 6 (compactness).** For c ≥ 0 let 𝒦_c be the set of the shift-invariant Q with h(Q) ≤ c, with the weak topology of 𝓧^ℤ; 𝓧 = ℂ^ℕ and 𝓧^ℤ have the product topology and are Polish.
(a) 𝒦_c is convex and compact, and h is convex and lower semicontinuous on the shift-invariant measures.
(b) If f is a measurable function on 𝓧^T with E_Pe^{s|f|} < ∞ for all s > 0, then Q ↦ E_Qf is finite and continuous on 𝒦_c.
(c) e is continuous on 𝒦_c, and it is affine on the convex set {h < ∞}.

*Proof.* (a) Q ↦ Q_T is continuous and affine, so by (2.1) h = sup_TT^{−1}H(·_T|P_T) is convex and lower semicontinuous. Shift-invariance is a closed condition. So 𝒦_c is convex and closed. *Tightness:* 𝓧 is Polish, so π is tight. Let ε > 0. For k ∈ ℤ choose a compact 𝒞_k ⊂ 𝓧 such that (c+log 2)/log(1+1/π(𝓧∖𝒞_k)) ≤ ε2^{−|k|−2}. Every marginal of Q ∈ 𝒦_c on one coordinate has entropy ≤ c with respect to π. So by (2.1) Q(Π_k𝒞_k) ≥ 1−Σ_kε2^{−|k|−2} ≥ 1−ε. The product Π𝒞_k is compact. By Prokhorov's theorem 𝒦_c is compact.

(b) By (2.1), for all Q ∈ 𝒦_c and s > 0, E_Q|f|1_{|f|>M} ≤ s^{−1}(cT+log E_Pexp(s|f|1_{|f|>M})), and the last term tends to 0 for M → ∞ and fixed s. So sup_{Q∈𝒦_c}E_Q|f|1_{|f|>M} → 0. It remains to consider |f| ≤ M. Let ε > 0. By Lusin's and Tietze's theorems there is a continuous g on 𝓧^T with |g| ≤ M and P_T(f ≠ g) ≤ ε. By (2.1), |E_Qf−E_Qg| ≤ 2MQ_T(f ≠ g) ≤ 2M(cT+log 2)/log(1+1/ε) for all Q ∈ 𝒦_c. So E_Qf is a uniform limit of continuous functions of Q ∈ 𝒦_c.

(c) By (b) and Corollary 3(i), Q ↦ T^{−1}E_QΦ(T) is continuous on 𝒦_c. By (2.4) it converges to e uniformly on 𝒦_c. It is affine in Q. ∎

## 3. Theorem 5

For random variables X, Y with finite exponential moments of all orders, (2.2) gives

(3.1) E_{R_Y}(X−Y) ≤ log E e^X−log E e^Y ≤ E_{R_X}(X−Y),

(3.2) H(R_X|P) ≤ 2 log E e^{2|X|}.

(3.1): use (2.2) for X with the law R_Y, for which there is equality for Y, and vice versa. (3.2): H(R_X|P) = E_{R_X}X−log E e^X. Here −log E e^X ≤ E|X| ≤ (1/2)log E e^{2|X|}, and E_{R_X}|X| ≤ (1/2)(H(R_X|P)+log E e^{2|X|}) by (2.1).

Fix θ. Let ℓ_T = log E e^{θΦ_T} and ℓ#_T = log E e^{θΦ(T)}. Consider R_X for X = θΦ(N), θΦ_N, or θ(Φ(m)+Φ(n)∘σ^m) with m+n = N; the two summands of the last one are independent. By (3.2), Corollary 3(i) and Corollary 2.3 of A, H(R_X|P) ≤ C(1+|θ|)⁴N. Let Δ be Δ_{m,n} with m+n = N, or Φ_N−Φ(N). By (2.1) and Corollary 3 with s = (1+|θ|)^{1/2}N^{1/8} ≥ 1,

(3.3) E_{R_X}|Δ| ≤ s^{−1}(C(1+|θ|)⁴N+C(1+s)⁸) ≤ C(1+|θ|)^{7/2}N^{7/8}.

So by (3.1), as log E exp(θ(Φ(m)+Φ(n)∘σ^m)) = ℓ#_m+ℓ#_n,

|ℓ#_{m+n}−ℓ#_m−ℓ#_n| ≤ C(1+|θ|)^{9/2}(m+n)^{7/8}, |ℓ_T−ℓ#_T| ≤ C(1+|θ|)^{9/2}T^{7/8}.

By Lemma 4 the limit of ℓ#_T/T exists. By the second bound it is p_1(θ) = lim ℓ_T/T, and

(3.4) |p_1(θ)−ℓ_T(θ)/T| ≤ C(1+|θ|)^{9/2}T^{−1/8}, |p_1(θ)−ℓ#_T(θ)/T| ≤ C(1+|θ|)^{9/2}T^{−1/8}, θ ∈ ℝ, T ∈ ℕ.

As (1+|θ|)^{9/2} ≤ (1+|θ|)^{11} and T^{−1/8} ≤ T^{−1/11}, this contains Theorem 5. ∎

*Remarks.* 1. No constant in A or here comes from a compactness argument. So C can be computed in principle, and p_1 is a computable function.
2. *A second proof from A alone.* In (4.1) and (4.2) of A take L = T ≥ 1 and q = 2T^{1/10}. By convexity and Corollary 2.3 of A, |∂_θℓ_T| ≤ C(1+|θ|)³T. So replacing pθ or θ/p by θ costs at most Cq^{−1}(1+|θ|)⁴, and the terms with Ψ are at most Cq⁹(1+|θ|)^{10}/T. This gives |p_1(θ)−ℓ_T(θ)/T| ≤ C(1+|θ|)^{10}T^{−1/10} for all real T ≥ 1, which also contains Theorem 5.

## 4. Theorem 4

**4.1. Upper bound.** Let h(Q) < ∞. By (2.2) on 𝓧^T, ℓ#_T(θ) ≥ θE_QΦ(T)−H(Q_T|P_T). Divide by T and let T → ∞. By (3.4) and Lemma 5, p_1(θ) ≥ θe(Q)−h(Q).

**4.2. Nearly optimal measures.** Fix θ and T. Let R = R_{θΦ(T)} on 𝓧^T and η = H(R|P_T) ≤ C(1+|θ|)⁴T. Let Q̃ be the law on 𝓧^ℤ for which the blocks (X_{kT},…,X_{kT+T−1}), k ∈ ℤ, are independent with the law R, and let Q̄ be the mean of its images under σ^i, 0 ≤ i < T. Q̄ is shift-invariant.

*Entropy.* Any nT consecutive coordinates lie in n+1 blocks. So by convexity and (2.3), H(Q̄_{nT}|P_{nT}) ≤ (n+1)η, and h(Q̄) ≤ η/T.

*Flux.* By (1.4), E_{Q̄}Φ(nT) = T^{−1}Σ_{i<T}E_{Q̃}Φ_{[i,i+nT]}. For each i the points kT divide [i,i+nT] into at most n+1 pieces. Apply the binary tree to these pieces. The difference between Φ_{[i,i+nT]} and the sum of the fluxes Φ_{[a,b]} of the pieces is Σ_νΔ_ν, where Δ_ν is a shift of some Δ_{m′,n′}. If the node ν consists of k pieces, then Δ_ν depends on coordinates in at most k blocks, and their joint law has entropy ≤ kη. By (2.1) with s = (kT)^{1/8}, E_{Q̃}|Δ_ν| ≤ C(1+η/T)(kT)^{7/8}. The sum over the nodes is at most C(1+η/T)(n+1)T^{7/8}, as in Lemma 4. All pieces except the first and the last one are full blocks with the mean flux E_RΦ(T); the mean absolute fluxes of the two others are ≤ η+CT. Divide by nT and let n → ∞:

|e(Q̄)−T^{−1}E_RΦ(T)| ≤ C(1+η/T)T^{−1/8} ≤ C(1+|θ|)⁴T^{−1/8}.

As θE_RΦ(T)−η = ℓ#_T(θ) by (2.2), we get with (3.4)

(4.1) θe(Q̄)−h(Q̄) ≥ ℓ#_T(θ)/T−C(1+|θ|)⁵T^{−1/8} ≥ p_1(θ)−C(1+|θ|)⁵T^{−1/8}.

So p_1(θ) = sup{θe(Q)−h(Q) : h(Q) < ∞}.

**4.3. The maximum is attained.** By (2.5) with s = 2|θ|+1, θe(Q) ≤ h(Q)/2+C(1+|θ|)⁴. So θe(Q)−h(Q) ≤ −1/2 if h(Q) > c := 2C(1+|θ|)⁴+1. As p_1(θ) ≥ 0, the supremum is the supremum over 𝒦_c. On this compact set θe−h is upper semicontinuous by Lemma 6. So the supremum is attained.

**4.4. The formula for I.** Let g(x) = inf{h(Q) : h(Q) < ∞, e(Q) = x}, with inf ∅ = ∞. By 4.2, p_1(θ) = sup_x(θx−g(x)) = g\*(θ).

*g is convex:* h is convex and e is affine on {h < ∞}.

*The infimum is attained and g is lower semicontinuous:* let g(x) ≤ c < ∞. There are Q_i ∈ 𝒦_{c+1} with e(Q_i) = x and h(Q_i) → g(x). By Lemma 6 a subsequence converges to some Q ∈ 𝒦_{c+1}, e(Q) = x and h(Q) ≤ g(x), so h(Q) = g(x). Hence {g ≤ c} = e(𝒦_c), the image of a compact set under a continuous map. It is closed.

g is not identically ∞, since g(e(P)) = 0. By the Fenchel–Moreau theorem g = g\*\* = p_1\* = I. By Theorem 1, I is finite on ℝ. So for every x ∈ ℝ the set {h(Q) < ∞, e(Q) = x} is not empty, and the infimum is a minimum. ∎

## 5. Proposition 11

**Existence and uniqueness of λ.** Let δ > 0, G(k) = (k−δ)e^{−k²/2}, and let G take its maximum at k\* > δ. s is positive on ℝ if and only if λ < λ_max := 1/G(k\*). For 0 ≤ λ < λ_max let M(λ) = ∫G/(1−λG)dk. The integrand is dominated locally uniformly in λ, M(0) = −δ√(2π) < 0 and M′(λ) = ∫G²/(1−λG)²dk > 0. For λ ↑ λ_max the integrand increases on k > δ to a function that is ≥ c/(k−k\*)² near k\*, and the part over k < δ stays ≥ −∫_{k<δ}|G|. So M(λ) → ∞, and M has exactly one zero in (0,λ_max).

**J ≤ J_G.** We extend Lemma 7.1 of A.

**Lemma 7.** Let s be a measurable function on ℝ with η ≤ s ≤ 1/η for some η > 0 and s−1 ∈ L¹(ℝ). Let f(k) = (2π)^{−1/2}e^{−k²/2}, m = (1/2π)∫kfs dk/∫fs dk and 𝓗 = (1/2π)∫(s−1−log s)dk. Then I(m) ≤ 𝓗.

*Proof.* We repeat the proof of A, Lemma 7.1, with κ = 1−s, which may now be negative. K has the symbol κ ∈ [1−1/η,1−η]. κ_± ∈ L¹, so 1_JK_±1_J are of trace class, and 1_JK1_J has eigenvalues κ_j ∈ [1−1/η,1−η] with Σ|κ_j| < ∞. The Gaussian law Q with the variances 1−κ_j ∈ [η,1/η] is equivalent to P, and H(Q|P) = Σ_jh(κ_j) with h(t) = −log(1−t)−t. This function is convex and nonnegative on (−∞,1). So Jensen's inequality for the probability densities |ê_j|² gives, as before, H(Q|P) ≤ (|J|/2π)∫h(κ) = |J|𝓗, because h(1−s) = s−1−log s, which is integrable. The estimates of the covariances of G and G′ change only by constants that depend on η. So p_1(θ) ≥ θm−𝓗 for all θ. ∎

The function s of the proposition is continuous and positive and tends to 1 at ±∞, and s−1 = λGs ∈ L¹. By the choice of λ, 2πm = δ. So J(δ) = 2πI(δ/2π) ≤ 2π𝓗 = J_G(δ).

**J_G is the best bound of this kind.** Let s_1 > 0 satisfy ∫Gs_1dk = 0 and ∫(s_1−1−log s_1)dk < ∞. The function t ↦ t−1−log t is convex and its derivative at s is 1−1/s = λG. So s_1−1−log s_1 ≥ s−1−log s+λG(s_1−s), and integration gives

(5.1) ∫(s_1−1−log s_1)dk ≥ J_G(δ).

**δ → ∞.** J_G(δ) ≥ J(δ) ≥ (2/3)δ³−O(δ log δ) by Theorem 3(b). For the upper bound use (5.1) with s_1 = e^{−ψ}, ψ as in A, Section 7.1, with the parameter ω = δ+O(1/δ) for which 2πm = δ. It satisfies ∫(s_1−1−log s_1) ≤ ∫ψ ≤ (2/3)ω³+O(ω log ω) = (2/3)δ³+O(δ log δ).

**δ → 0.** Let 0 < δ ≤ 1 and let λ be small. Then |λG| ≤ 1/2 and M(λ) = ∫G+λ∫G²+O(λ²) = −√(2π)δ+λ(√π/2+O(δ²))+O(λ²), because ∫(k−δ)²e^{−k²}dk = √π/2+√πδ². M is increasing, so λ(δ) = 2√2δ(1+O(δ)). With s = 1/(1−u), s−1−log s = u/(1−u)+log(1−u) = u²/2+O(|u|³). So J_G(δ) = (λ²/2)∫G²+O(λ³) = 4δ²·(√π/2)(1+O(δ)) = 2√πδ²(1+O(δ)). ∎

*Remark.* By Theorem 3(a), J(δ) ~ δ²/(2c_1) = 2√πδ²/ζ(3/2). So J_G/J → ζ(3/2) = 2.612… as δ → 0: the Gaussian bound is sharp at infinity but not at 0.

## 6. Imported facts

Facts (2.1)–(2.3) on relative entropy (variational formula of Donsker and Varadhan, Gibbs' inequality, chain rule); the theorems of Prokhorov, Lusin, Tietze, Fenchel–Moreau; Theorems 1–3 of `blind_statements_A.md`, which are proved in A. From Theorem 1 we use only that p_1 exists (this is also reproved in Section 3) and that I is finite.

*Background.* For i.i.d. sequences in a Polish space the large deviation principle for the empirical process is classical, with the rate function h, which is affine and lower semicontinuous with compact sublevel sets (Donsker and Varadhan; Dembo–Zeitouni, *Large Deviations Techniques and Applications*, Section 6.5.3). Theorem 4 has the form of the contraction principle for it. It does not follow directly, because Φ(T) is neither bounded nor continuous, and it is additive only up to Δ_{m,n}. The proof above does not use the empirical process. No separate search for the statements of this addition was made.

## 7. Numerical checks (`code_blind_A2/`; at most two threads)

They support the proofs and are not part of them.
- `check_prop11.py`: J_G(δ)/(2√πδ²) = 1.00000 for δ ≤ 0.01. J_G(δ)/((2/3)δ³) = 1.074, 1.022, 1.007 for δ = 16, 32, 64, and (J_G(δ)−(2/3)δ³)/(δ log δ) = 4.53, 4.41, 4.34. The shift covariance of K holds to rounding errors. The quantity −log τ_J/(J log(J+1)) of (1.2) is at most 1 for 2 ≤ J ≤ 12.
- `check_variational.py`: the measures Q̄ of Section 4.2 for T = 3, 4, 6, 8, 12, with planar noise. In all cases θe(Q̄)−h(Q̄) < p_1(θ), and T·(p_1(θ)−θe(Q̄)+h(Q̄)) varies little with T: 0.019–0.022 for θ = 1/2, 0.077–0.089 for θ = 1 and 0.31–0.41 for θ = 2 (in the last case with a statistical error of 0.09 for T = 12). This suggests that the true rate is 1/T, much better than what is proved. Also h(Q̄) ≥ e(Q̄)²/(2σ²), the value of I(e(Q̄)) to leading order. For one cut of strips of the lengths m = 1, 2, 4, 8, EΔ² = 0.095, 0.157, 0.169, 0.173: it does not grow, as Corollary 3 says.

## 8. Disclosures

One web search was made for the background in Section 6, after the first version was on file. No result came from a copy of this repository.
