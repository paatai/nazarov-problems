Curated by Paata Ivanisvili

# N191 (packing measure of C_a + λC_b): blind reconstruction of statements 1–8b

Level 1. Input: `blind_inputs/n191_5_blind_statements.md` (md5 ea267b3aea101966127144de00e086f1). Started: see `n191_5_blind_started.txt`.

## Status table

| Statement | Verdict |
|---|---|
| 8 (Theorem E) | PROVED as stated (Section 3; uses Shmerkin's L^q theorem, uniform version) |
| 8b (Theorem F) | PROVED as stated (Section 4) |
| 1 (Lemma 1), 2 (Theorem P) | PROVED as stated (Section 1) |
| 3 (Lemma 2), 4 (Lemma 3), 5 (Theorem H) | PROVED as stated (Section 5) |
| 6, 7, 7b, 7c | PROVED as stated (Section 6) |
| 9 | a comment, consistent with 1–8 (Section 7) |

## Plan

Key point for 8 and 8b: split Σ_c 2^{−t(c)} over near-coincident configurations c of depth m at the density of non-zero digits.
- Dense part, t(c) ≥ ρ(m+m'): exponentially small, uniformly in λ and J. Reason: tilt the digit law from P(0) = 1/2 to P(0) = 1/2−δ and use the Frostman exponent of the
 tilted projected measure (Shmerkin's L^q theorem, uniform in the phase; a, b < 1/3 gives separation of the digits −1, 0, 1, and s < 1 leaves room).
- Sparse part, t(c) < ρ(m+m'): there are few such c in the weight 2^{−t(c)} (entropy H(ρ)), and each c is near-coincident only for λ in an interval of length ≲ a^m. So its integral against a β-Frostman
 measure in λ is ≲ 2^{H(ρ)(m+m')}a^{mβ}, summable for small ρ = ρ(β). Fatou in n and Theorem P finish.
- Theorem F: the same with b as the parameter; b ↦ b^K/a^J has logarithmic derivative K/b, and Ahlfors regularity bounds the number of relevant K by J^β.

## 0. Conventions

W = [w₋,w₊], w₋ = (1−2a)/2, w₊ = 2/(1−2b). a = b^θ, so 2^{−n} = a^{nd_a}, 2^{−nθ} = a^{nd_b}. (1−a)Σ_{i≥n}a^i = a^n; hence C_a ⊂ [0,1], U ∈ [1−2a,1], V ∈ [1−2b,1]. (0.1)
#KK(J) ≤ κ₀ := 1+log(w₊/w₋)/log(1/b). λ_{JK} = b^{−ξ_J−i} with i = ⌊Jθ+log_{1/b}λ⌋−K. (0.2) Constants C may depend on a, b and on a compact interval [Λ₁,Λ₂] ∋ λ, not on λ itself.

## 1. Statement 1 (Lemma 1) and statement 2 (Theorem P), every pair

**Proof of Lemma 1.** Let Q be a level-n cylinder with dist(π(Q),π(p)) ≤ a^n. diam π(Q) ≤ a^n+λb^{k(n)} ≤ (1+λ)a^n, so |π(q)−π(p)| ≤ (2+λ)a^n for all q ∈ Q. Let J (K) be the first index < n (< k(n)) at which the digits w (w') of Q and p differ, J := n (K := k(n)) if there is none.
Write π(q)−π(p) = A+λB. If J < n, then |A| = a^Ju, u ∈ [1−2a,1]; if K < k(n), then |B| = b^Kv, v ∈ [1−2b,1]; if J = n (K = k(n)), then |A| ≤ a^n (|B| ≤ b^{k(n)} ≤ a^n).
(α) J ≥ n−c₁. Then λ(1−2b)b^K ≤ (2+λ)a^n+a^{n−c₁} if K < k(n), so K ≥ k(n)−C'. Such Q agree with p in the first n−c₁ digits w and the first k(n)−C' digits w': at most N₀ := 2^{c₁+C'} cylinders.
(β) J < n−c₁. If K = k(n), then (1−2a)a^J ≤ (2+2λ)a^n, impossible for large c₁. So K < k(n). If A and B had the same sign, |A+λB| ≥ (1−2a)a^J > (2+λ)a^n for large c₁. So A = ea^Ju, B = −eb^Kv, e = ±1, and |u−λ_{JK}v| ≤ (2+λ)a^{n−J}. (1.1)
By (0.1), λ_{JK} ≥ λ_{JK}v ≥ 1−2a−(2+λ)a^{c₁} ≥ w₋ and λ_{JK} ≤ (1+(2+λ)a^{c₁})/(1−2b) ≤ w₊ for large c₁: K ∈ KK(J). Here e = w_J(Q)−w_J(p) = −(w'_K(Q)−w'_K(p)), so w_J(p) = (1−e)/2 ≠ w'_K(p) = (1+e)/2.
Let N_{JK}(p,n) be the number of these Q with first differences (J,K) (0 if K ≥ k(n)). This gives M_n ≤ N₀+ΣΣN_{JK} and N_{JK} = 0 unless w_J(p) ≠ w'_K(p). (c₁, N₀ are uniform for λ ∈ [Λ₁,Λ₂].)
*Expectation.* Let q be independent of p with law μ. E_pN_{JK} = 2^{n+k(n)}P(first differences of p and Q(q) are (J,K), opposite signs, dist(π(Q(q)),π(p)) ≤ a^n) ≤ 2^{n+k(n)}·2^{−J−1}2^{−K−1}·½·P(|U−λ_{JK}V| ≤ (2+λ)a^{n−J}), since given the first differences and signs, u and v are distributed as
U and V. With 2^{k(n)} ≤ 2·2^{nθ} = 2a^{−nd_b}, 2^{−K} = b^{Kd_b} = (λ_{JK}a^J/λ)^{d_b} this is ≤ ¼(λ_{JK}/λ)^{d_b}a^{−(n−J)s}P(|U−λ_{JK}V| ≤ (2+λ)a^{n−J}). By (0.2) the sum over K ∈ KK(J) is ≤ φ_{n−J}(ξ_J).
*Integral.* ∫₀¹φ_m dx = E∫_ℝ¼(b^{−x}/λ)^{d_b}a^{−ms}1{b^{−x} ∈ W, |U−b^{−x}V| ≤ (2+λ)a^m}dx; for given (U,V) the set of z = b^{−x} is in an interval of length ≤ 2(2+λ)a^m/(1−2b), and dx = dz/(z log(1/b)). So ∫₀¹φ_m ≤ Ca^{m(1−s)}.
*Configurations.* J ≥ J_λ: for K ≤ −1, λ_{JK} ≥ λa^{−J}/b > w₊. So the i in φ_m(ξ_J) correspond to K ∈ KK(J). A configuration c of depth m has probability P(c) = 2^{−(m+m'−t)}4^{−t} = 2^{−(m+m')−t(c)}, and a^{−ms} = 2^{m+mθ} ≤ 2^{m+m'}. The event {|U−λ_{JK}V| ≤ (2+λ)a^m} is contained in the union of the cylinders
of the c near-coincident at (J,K). Hence φ_m(ξ_J) ≤ ¼(w₊/λ)^{d_b}Σ_KΣ_c2^{−t(c)}. ∎

**Proof of Theorem P.** Let n be one of the infinitely many n, A_n := {p: w_J(p) = 0 = w'_K(p) for all J ∈ H(n), K ∈ KK(J)}; μ(A_n) ≥ ε₀ := 2^{−H(1+κ₀)}. On A_n, N_{JK} = 0 for J ∈ H(n). So ∫_{A_n}M_n dμ ≤ N₀+Λ, and with t := 2(N₀+Λ)/ε₀: μ(G_n) ≥ ε₀/2 for G_n := A_n∩{M_n ≤ t}.
G := limsup G_n (over these n) has μ(G) ≥ ε₀/2. If p ∈ G, then for infinitely many n, ν^λ(B(π(p),a^n)) ≤ M_n(p)2^{−n−k(n)} ≤ t·a^{ns}. So liminf_{r→0}ν^λ(B(x,r))r^{−s} ≤ t for every x ∈ π(G), a ν^λ-measurable (analytic) subset of C_a+λC_b with ν^λ(π(G)) ≥ μ(G) > 0. By the density theorem for packing measures,
P^s(C_a+λC_b) ≥ P^s(π(G)) ≥ c_s ν^λ(π(G))/t > 0. ∎

## 2. The dense part: a bound uniform in λ and J (0 < a, b < 1/3, s < 1, θ ∉ Q)

[Sh] = P. Shmerkin, *On Furstenberg's intersection conjecture, self-similar measures, and the L^q norms of convolutions*, Ann. of Math. 189 (2019), arXiv:1609.07802. I use Theorem 1.11 (L^q dimension of dynamically driven self-similar measures; the
convergence is **uniform in the phase x ∈ X**), for the model of Lemma 7.1; that the hypotheses hold is shown in the proof of Theorem 7.2.

For p ∈ (1/3,1/2] let P_p be the law under which all δ_i, δ'_i are independent with P_p(0) = p, P_p(±1) = (1−p)/2 (P_{1/2} = P), and s_p := s·log₂(1/p) = log(1/p)[1/log(1/a)+1/log(1/b)]. Note a^{s_p} = p^{1+θ}. (2.1)

**Lemma A.** Let p ∈ (1/3,1/2], s_p < 1, ε > 0, W' ⊂ (0,∞) compact. There is C with P_p(|U−zV−x| ≤ r) ≤ Cr^{s_p−ε} for all z ∈ W', x ∈ ℝ, 0 < r ≤ 1.
*Proof.* Let Δ = pδ₀+½(1−p)(δ₁+δ₋₁), η_a = *_{i≥0}S_{a^i}Δ, η_b likewise. U = (1−a)+(1−a)aX_a with X_a ∼ η_a, V = (1−b)+(1−b)bX_b, η_b symmetric. So up to a translation and a dilation by (1−a)a, U−zV has the law η_a*S_{z'}η_b, z' = z(1−b)b/((1−a)a) in a compact set W''. Let ϱ(z',r) := sup_x(η_a*S_{z'}η_b)(B(x,r)).
*Separation.* A non-zero polynomial P with coefficients in {−2,…,2}, degree ≤ n and first non-zero coefficient at i satisfies |P(a)| ≥ a^i(1−2a/(1−a)) ≥ a^n(1−3a)/(1−a) > 0; the same for b. This is the hypothesis of [Sh, Theorem 7.2] (a, b < 1/3; θ ∉ Q).
Let λ₁ = max(a,b), λ₂ = min(a,b) (a ≠ b as θ ∉ Q); by z' → 1/z' we may take the measure with ratio λ₁ unscaled (r changes by a bounded factor). By [Sh, Lemma 7.1, Theorem 1.11] for every q > 1
 lim_{k→∞}−log₂Σ_{I∈𝒟_k}(η₁*S_yη₂)(I)^q/((q−1)k) = min{1, D_q}, D_q := (1/(q−1))·log(1/‖Δ‖_q^q)·[1/log(1/a)+1/log(1/b)],
uniformly for y in the fundamental interval Y = [λ₂/λ₁,1/λ₁) of the scalings by powers of λ₂. ‖Δ‖_q^q = p^q+2((1−p)/2)^q and p > (1−p)/2, so D_q → s_p < 1 as q → ∞. Fix q with (1−1/q)(min{1,D_q}−ε/4) > s_p−ε. For k ≥ k₀ and all y ∈ Y every dyadic interval of level k has
mass ≤ 2^{−k(1−1/q)(min{1,D_q}−ε/4)} ≤ 2^{−k(s_p−ε)}; this is the claim for y ∈ Y (D_q ≥ s_p).
*All scalings.* Let y > 0, yλ₂^j ∈ Y. If j ≥ 0, η₁*S_yη₂ is a convolution of a probability measure with η₁*S_{yλ₂^j}η₂, so its ϱ is not larger. If j = −j' < 0, then η₁*S_{yλ₂^{−j'}}η₂ = ζ*(η₁*S_yη₂), ζ a finitely supported measure having an atom of mass ≥ p^{j'}; so ϱ(y,r) ≤ p^{−j'}ϱ(yλ₂^{−j'},r). For y in a compact
subset of (0,∞), j' is bounded. ∎

**Lemma B (dense part).** Let ρ₀ > 0, A₀ ≥ 1, W' ⊂ (0,∞) compact. There are κ > 0 and C with
 Σ{2^{−t(c)}: c of depth m, t(c) ≥ ρ₀(m+m'), the cylinder of c contains a point with |U−zV| ≤ A₀a^m} ≤ C2^{−κm} for all z ∈ W', m ≥ 1.
*Proof.* Since s < 1 we can fix p ∈ (1/3,1/2) with s_p < 1. The cylinder of c has P_p-mass p^{m+m'−t}((1−p)/2)^t = p^{m+m'}2^{−t}((1−p)/p)^t, and at all its points |U−zV| ≤ A₁a^m (A₁ depends on A₀, W'). Different c have disjoint cylinders (in the space of digits). So with κ₁ := log((1−p)/p) > 0 and Lemma A
 Σ_c2^{−t(c)}e^{κ₁t(c)} ≤ p^{−(m+m')}P_p(|U−zV| ≤ A₁a^m) ≤ Cp^{−(m+m')}a^{m(s_p−ε)} ≤ (C/p)a^{−εm},
by (2.1) and m' ≤ mθ+1 (the sum is over all c as in the lemma without the condition on t(c)). If t(c) ≥ ρ₀(m+m') ≥ ρ₀m, then 2^{−t(c)} ≤ e^{−κ₁ρ₀m}2^{−t(c)}e^{κ₁t(c)}. Choose ε := κ₁ρ₀/(2log(1/a)). ∎

## 3. Statement 8 (Theorem E)

0 < a, b < 1/3, s < 1, θ ∉ Q. h(x) := −x log₂x−(1−x)log₂(1−x). For 0 < ρ₀ ≤ ½: Σ_{t<ρ₀N}binom(N,t) ≤ 2^{h(ρ₀)N}. (3.1)

**Lemma C (sparse part).** Let 0 < Λ₁ < Λ₂, β > 0 and let ϱ be a finite Borel measure on [Λ₁,Λ₂] with ϱ(B(λ,r)) ≤ C_ϱr^β. For J ≥ 0, m ≥ 1 and λ put S_m(J,λ) := Σ_{K∈KK(J)}Σ{2^{−t(c)}: c of depth m near-coincident at (J,K), t(c) < ρ₀(m+m')}. If 0 < ρ₀ ≤ ½ and h(ρ₀)(1+θ) ≤ ½βlog₂(1/a), then
 ∫S_m(J,λ)dϱ(λ) ≤ Ca^{βm/2} for all J ≥ 0, m ≥ 1.
*Proof.* Fix J. If λ_{JK} ∈ W for some λ ∈ [Λ₁,Λ₂], then b^K/a^J ∈ [w₋/Λ₂,w₊/Λ₁]; this holds for at most κ₁' values of K (independent of J). Fix such a K and c, and let U_c, V_c be the values for the continuation of c by zeros. If c is near-coincident at (J,K) for λ, then |U_c−λ(b^K/a^J)V_c| ≤ Ca^m (the cylinder
has diameter ≤ Ca^m in U and in V, and λ_{JK} ≤ w₊), so λ lies in an interval of length ≤ 2Ca^m·a^J/(b^KV_c) ≤ C'a^m. Its ϱ-measure is ≤ C''a^{βm}. There are binom(m+m',t)2^t configurations with t(c) = t. By (3.1), ∫S_m dϱ ≤ κ₁'C''a^{βm}Σ_{t<ρ₀(m+m')}binom(m+m',t) ≤ Ca^{βm}2^{h(ρ₀)(m(1+θ)+1)} ≤ C a^{βm/2}. ∎

**Proof of Theorem E.** Let T_n(λ) := Σ_{J_λ≤J<n}φ_{n−J}(ξ_J) (φ and ξ_J depend on λ) and E' := {λ > 0: T_n(λ) → ∞}. (λ,m,J) ↦ φ_m(ξ_J) is a finite sum of products of Borel functions of λ (P(|U−zV| ≤ r) is upper semicontinuous in (z,r)), so E' is a Borel set.
If λ ∉ E', then T_n(λ) ≤ Λ for some Λ and infinitely many n; Theorem P with H(n) = {0 ≤ J < min(J_λ,n−c₁)}, |H(n)| ≤ J_λ, gives P^s(C_a+λC_b) > 0. So {λ: P^s(C_a+λC_b) = 0} ⊂ E'.
Suppose dim_H E' > 0. By countable stability dim_H(E'∩[Λ₁,Λ₂]) > 0 for some 0 < Λ₁ < Λ₂, and by Frostman's lemma for Borel sets there are β > 0 and a measure ϱ ≠ 0 with compact support in E'∩[Λ₁,Λ₂] and ϱ(B(λ,r)) ≤ C_ϱr^β. Choose ρ₀ = ρ₀(β) as in Lemma C. For λ ∈ [Λ₁,Λ₂] and J ≥ J_λ, Lemma 1 gives, with m = n−J,
 φ_m(ξ_J) ≤ C Σ_{K∈KK(J)}Σ_c2^{−t(c)} ≤ C[κ₀·C2^{−κm}+S_m(J,λ)], (3.2)
where the configurations with t(c) ≥ ρ₀(m+m') are estimated by Lemma B (z = λ_{JK} ∈ W, A₀ = 2+Λ₂), uniformly in λ and J. Hence
 ∫T_n dϱ ≤ CΣ_{m≥1}2^{−κm}ϱ(ℝ)+CΣ_{0≤J<n}∫S_{n−J}(J,λ)dϱ(λ) ≤ C+CΣ_{m≥1}a^{βm/2} ≤ C* for all n.
By Fatou's lemma ∫liminf_nT_n dϱ ≤ C* < ∞, so liminf_nT_n(λ) < ∞ for ϱ-almost every λ. But T_n → ∞ on E' ⊃ spt ϱ and ϱ ≠ 0: a contradiction. So dim_H E' = 0. ∎

*Remarks.* (1) The proof shows more: ϱ({λ: P^s(C_a+λC_b) = 0}) = 0 for every measure ϱ with ϱ(B(λ,r)) ≤ Cr^β, β > 0. (2) The addition "e.g. every pair with s < log 2/log 3" is correct: then d_a, d_b < log 2/log 3, i.e. a, b < 1/3. (3) Where the hypotheses are used: a, b < 1/3 and θ ∉ Q in Lemma A
(separation for the digits −1, 0, 1; uniform L^q theorem), s < 1 in the choice of p with s_p < 1. For s = 1 the choice of p is impossible.

## 4. Statement 8b (Theorem F)

λ = 1; b ∈ I = [b₁,b₂] ⊂ (0,1/3) is the parameter; θ(b) = log(1/a)/log(1/b) ≤ θ₂ := θ(b₂), s(b) = d_a+d_b ≤ d_a+d_{b₂} < 1; V = V_b, φ_m, ξ_J, m' = ⌈mθ(b)⌉ depend on b. ϱ is the given measure: C^{−1}r^β ≤ ϱ(B(x,r)) ≤ Cr^β for x ∈ spt ϱ, 0 < r ≤ r₀; so ϱ(B(x,r)) ≤ C'r^β for all x, r, and ϱ has no atoms.
The constants C below depend on a, I, ϱ only. W* := [w₋,2/(1−2b₂)] ⊃ W(b).
Let ρ₀ ∈ (0,½] satisfy h(ρ₀)(1+θ₂) ≤ ½βlog₂(1/a), and S_m(J,b) := Σ_{K∈KK(J)}Σ{2^{−t(c)}: c of depth m near-coincident at (J,K), t(c) < ρ₀(m+m')} (for the parameter b).

**Lemma D.** There is J₀ with ∫S_m(J,b)dϱ(b) ≤ Cm·a^{βm/2} for all J ≥ J₀, m ≥ 1.
*Proof.* Fix J ≥ J₀. For K ≥ 1 let T_K := {b ∈ I: b^K/a^J ∈ W*}. If T_K ≠ ∅, then K = (Jlog(1/a)−log z)/log(1/b) with z ∈ W*, b ∈ I, so C^{−1}J ≤ K ≤ CJ (J₀ large).
*(i) The number of K with T_K∩spt ϱ ≠ ∅ is ≤ CJ^β.* Choose b_K ∈ T_K∩spt ϱ. If |b'−b_K| ≤ 1/K, then |Klog b'−Klog b_K| ≤ C₉ (J₀ large), so b'^K/a^J ∈ W** := [e^{−C₉}w₋,e^{C₉}·2/(1−2b₂)]. A given b' satisfies this for at most C values of K. Hence the balls B(b_K,1/K) have overlap ≤ C, and
Σ_Kϱ(B(b_K,1/K)) ≤ Cϱ(ℝ). By regularity (1/K ≤ r₀) each term is ≥ C^{−1}K^{−β} ≥ C^{−1}J^{−β}.
*(ii) One configuration.* Fix K, m, an integer m'₀, and strings c = ((δ_i)_{i≤m},(δ'_i)_{i≤m'₀}). Let B_c be the set of b ∈ T_K with ⌈mθ(b)⌉ = m'₀ for which c is near-coincident at (J,K). Claim: ϱ(B_c) ≤ C(a^m/K)^β. Let U_c, V_{b,c} belong to the continuation by zeros. As b^{m'₀} ≤ a^m, near-coincidence
gives |U_c−(b^K/a^J)V_{b,c}| ≤ Ca^m, hence |F(b)| ≤ C₁₀a^m for F(b) := Klog b+log V_{b,c}−log(a^JU_c), if Ca^m ≤ ½(1−2a). F is defined on all of I, |∂_blog V_{b,c}| ≤ C since V_{b,c} ≥ 1−2b₂, so F'(b) ≥ K/b−C ≥ K for K ≥ C (J₀ large). So B_c is contained in an interval of length ≤ 2C₁₀a^m/K. For the
finitely many m with Ca^m > ½(1−2a), use that T_K is contained in an interval of length ≤ C/K. ∎(ii)
*(iii) Sum.* m'₀ takes at most C m values, all ≤ mθ₂+1. By (i), (ii), K ≥ C^{−1}J and (3.1)
 ∫S_m(J,b)dϱ ≤ Σ_{m'₀}Σ_{K: T_K∩spt ϱ≠∅}Σ_{t<ρ₀(m+m'₀)}binom(m+m'₀,t)·C(a^m/J)^β ≤ Cm·J^β·2^{h(ρ₀)(m(1+θ₂)+1)}·a^{βm}J^{−β} ≤ Cm·a^{βm/2}. ∎

**Proof of Theorem F.** All functions of b used below are Borel (as in Section 3). By Lemma D, ∫Σ_{J₀≤J<n}S_{n−J}(J,b)dϱ(b) ≤ CΣ_{m≥1}m a^{βm/2} < ∞ uniformly in n. By Fatou, liminf_nΣ_{J₀≤J<n}S_{n−J}(J,b) < ∞ for ϱ-almost every b. The set of b with θ(b) ∈ ℚ is countable, hence ϱ-null.
Fix b outside these two null sets. Increase J₀, if necessary, so that J₀ ≥ J_λ (λ = 1) for all b ∈ I (2b/(1−2b) < 2, so J_λ ≤ 1+log 2/log(1/a)). By Lemma 1 and Lemma B for this b (0 < a, b < 1/3, s(b) < 1, θ(b) ∉ ℚ; constants C(b), κ(b) > 0 may depend on b),
 Σ_{J₀≤J<n}φ_{n−J}(ξ_J) ≤ C(b)Σ_{m≥1}2^{−κ(b)m}+CΣ_{J₀≤J<n}S_{n−J}(J,b).
So the left side is ≤ Λ(b) for infinitely many n, and Theorem P with H(n) = {0 ≤ J < J₀} gives P^{s(b)}(C_a+C_b) > 0. ∎

*Remark.* Ahlfors regularity is used only in (i): the scale of the parameter is 1/J, and the number of relevant K has to be compensated by ϱ(interval of length a^m/J). For λ as parameter this problem does not occur.

## 5. Statements 3, 4, 5 (a and b algebraic, θ ∉ ℚ)

𝕂 := ℚ(a,b) ⊂ ℝ, h_ab := absolute logarithmic Weil height. M ≥ 1, Λ₀ > 0 are fixed; C, C_i depend on a, b, M, Λ₀ only (not on λ ∈ (0,Λ₀], n, J). An M-sparse c of depth m near-coincident at (J,K) has truncations of every depth m₀ ≤ m with the same property, since a^m ≤ a^{m₀}. (5.1)
**Matveev** (form of Bugeaud–Mignotte–Siksek, Ann. of Math. 163 (2006), Thm 9.4): α₁,α₂,α₃ ∈ 𝕂 positive, x_i ∈ ℤ, |x_i| ≤ B, α₁^{x₁}α₂^{x₂}α₃^{x₃} ≠ 1 ⟹ |α₁^{x₁}α₂^{x₂}α₃^{x₃}−1| ≥ exp(−C_𝕂A₁A₂A₃(1+log B)), A_i = max{[𝕂:ℚ]h_ab(α_i),|log α_i|,0.16}. (5.2)

**Lemma 5.1.** (i) There is c₂ > 0 with h_ab(a^xb^y) ≥ c₂max(|x|,|y|) for x, y ∈ ℤ. (ii) There are τ ≥ 1, c > 0 with ‖qθ‖ ≥ cq^{−τ} for q ≥ 1.
*Proof.* θ ∉ ℚ means that a, b are multiplicatively independent. (i) (x,y) ↦ h_ab(a^xb^y) is subadditive and homogeneous under ℤ, so it extends to a seminorm 𝒩 on ℝ². If 𝒩(v) = 0, v ≠ 0, then by Dirichlet's theorem there are infinitely many w ∈ ℤ² at bounded distance from ℝv, so 𝒩(w) ≤ C for them; infinitely many different numbers
a^xb^y ∈ 𝕂 of bounded height contradict Northcott's theorem. So 𝒩 is a norm. (ii) Let x be the integer next to qθ; x ≤ Cq. By (5.2) (α₃ = 1), |a^qb^{−x}−1| ≥ exp(−C(1+log(Cq))) = cq^{−C}; and |a^qb^{−x}−1| ≤ C|qlog(1/a)−xlog(1/b)| = C'‖qθ‖ if ‖qθ‖ is small. ∎

**Statement 3 (Lemma 2).** *Proof.* Let J₁ < J₂ be alive at n, m := n−J₂ ≥ 1 (for m ≤ 0 nothing is to prove), Δ := J₂−J₁. Since n−J₁ ≥ m, by (5.1) there are M-sparse c₁, c₂ of depth m near-coincident at (J₁,K₁), (J₂,K₂), K_i ∈ KK(J_i). Let U_i, V_i be points of the cylinders with |U_i−λ_{J_iK_i}V_i| ≤ (2+Λ₀)a^m. Put the positions of the non-zero
digits on one scale: 𝒫 := {j: δ_j ≠ 0 in c₁ or c₂, j ≤ m} ∪ {j/θ: δ'_j ≠ 0 in c₁ or c₂, j ≤ m'}; #𝒫 ≤ 4M. (b^j = a^{j/θ}.)
Let Y := C_Mlog(2Δ) ≥ 2 (C_M large) and suppose m ≥ Y^{4M+1}. The 4M+1 intervals (Y^i,Y^{i+1}], 0 ≤ i ≤ 4M, are disjoint, so one of them contains no point of 𝒫. With L := Y^i ≥ 1: every point of 𝒫 is ≤ L or > LY, and LY ≤ m. Let U_i⁰, V_i⁰ be formed with the digits at positions ≤ L only. Then |U_i−U_i⁰|, |V_i−V_i⁰| ≤ Ca^{LY}, U_i⁰ ≥ 1−2a,
V_i⁰ ≥ 1−2b, so λ_{J_iK_i} = (U_i⁰/V_i⁰)(1+O(a^{LY})). Now λ_{J₁K₁}/λ_{J₂K₂} = a^Δb^{−Δ'}, Δ' := K₂−K₁, |Δ'−θΔ| ≤ C as both λ's are in W. With γ := V₁⁰U₂⁰/(U₁⁰V₂⁰):
 |a^Δb^{−Δ'}γ−1| ≤ C₃a^{LY}. (5.3)
U_i⁰ = (1−a)·(a sum of ≤ M+1 terms ±a^j, j ≤ L), so h_ab(U_i⁰) ≤ C+log(M+1)+MLh_ab(a) ≤ CL, the same for V_i⁰ (exponents ≤ θL). So h_ab(γ), |log γ| ≤ C₄L.
*If a^Δb^{−Δ'}γ = 1:* c₂Δ ≤ h_ab(a^Δb^{−Δ'}) = h_ab(γ) ≤ C₄L ≤ C₄(C_Mlog(2Δ))^{4M}; so Δ ≤ E_M.
*If it is ≠ 1:* by (5.2), with B ≤ CΔ, C₃a^{LY} ≥ exp(−C₅L(1+log(CΔ))) ≥ exp(−C₆Llog(2Δ)). Taking logarithms and dividing by L ≥ 1, Ylog(1/a) ≤ C₇+C₆log(2Δ) ≤ C₈log(2Δ). For C_M > C₈/log(1/a) this is impossible.
So m ≥ Y^{4M+1} implies Δ ≤ E_M, i.e. J₂−J₁ ≤ E_M or n−J₂ < (C_Mlog(2(J₂−J₁)))^{4M+1}. ∎

**Lemma 5.2 (discrepancy).** If ‖qθ‖ ≥ cq^{−τ} for q ≥ 1 (τ ≥ 1), η := 1/(1+τ), then for all x₀ ∈ ℝ, N ≥ 1 and every arc 𝒜 ⊂ ℝ/ℤ: |#{0 ≤ J < N: x₀+Jθ ∈ 𝒜}−N|𝒜|| ≤ C N^{1−η}.
*Proof.* Erdős–Turán: the left side is ≤ C(N/H+Σ_{h≤H}(1/h)min(N,1/‖hθ‖)) ≤ C(N/H+Σ_{h≤H}h^{τ−1}/c) ≤ C(N/H+H^τ) for every H ≥ 1. Take H = ⌈N^{1/(1+τ)}⌉. ∎

**Statement 4 (Lemma 3).** *Proof.* If D(J) ≥ L, then by (5.1) an M-sparse c of depth L is near-coincident at (J,K) for some K ∈ KK(J). There are at most CL^{2M} M-sparse configurations of depth L (positions and signs of ≤ M non-zero digits among L, and among L' ≤ θL+1). For a fixed c, near-coincidence means |u−λ_{JK}v| ≤ (2+Λ₀)a^L for a point (u,v)
of its cylinder, so λ_{JK} lies in W and in an interval of length ≤ Ca^L that depends on c only. As λ_{JK} = b^{−ξ_J−i}, i ∈ ℤ, the point ξ_J lies in an arc 𝒜_c of length ≤ Ca^L. ξ_J = frac(Jθ+log_{1/b}λ); by Lemmas 5.1(ii), 5.2 at most C(Na^L+N^{1−η}) of the J < N have ξ_J ∈ 𝒜_c, uniformly in λ. Sum over c. ∎ (η = 1/(1+τ).)

**Statement 5 (Theorem H).** *Proof.* Fix λ, put Λ₀ := λ; E_M, C_M, C'_M, η as in statements 3, 4. Let m₁(N) := (C_Mlog(4N))^{4M+1} (C_M ≥ 1). Let n ∈ (N,2N].
(a) Let J₁ < J₂ < n be alive at n with n−J₂ ≥ m₁(N). As 2(J₂−J₁) ≤ 4N, the second alternative of statement 3 fails, so J₂−J₁ ≤ E_M. Hence at most E_M+1 indices J are alive at n with n−J ≥ m₁(N).
(b) Call n bad if some J ≥ 0 is alive at n with μ_* < n−J < m₁(N). For fixed m = n−J the number of such n is ≤ #{0 ≤ J < 2N: D(J) ≥ m}. By statement 4 the number of bad n ∈ (N,2N] is
 ≤ Σ_{m>μ_*}C'_Mm^{2M}·2Na^m + C'_Mm₁(N)^{2M+1}(2N)^{1−η}.
Choose μ_* = μ_*(M,ε,λ) such that the first sum is ≤ εN/2, then N_ε such that the second term is ≤ εN/2 for N ≥ N_ε. So at most εN of the n ∈ (N,2N] are bad if N ≥ N_ε.
(c) If N ≥ N_ε and n is not bad, H_M(n) consists of at most J_λ indices J < J_λ, at most c₁+μ_*+1 indices J ≥ n−c₁−μ_*−1 (these include the J alive at n with n−J ≤ μ_*), and at most E_M+1 indices from (a). If N < N_ε, then |H_M(n)| ≤ n ≤ 2N_ε. So H := max{J_λ+c₁+μ_*+E_M+2, 2N_ε} has the required property. ∎

## 6. Statements 6, 7, 7b, 7c

**Statement 6 (Corollary C).** *Proof.* Let H_M(n), H be as in statement 5 with ε = ¼ and X_n := Σ_{J<n−c₁, J∉H_M(n)}φ_{n−J}(ξ_J). There are Λ₁ and infinitely many N with Σ_{N<n≤2N}X_n ≤ Λ₁N. For such N at most N/4 of the n ∈ (N,2N] have X_n > 4Λ₁, and at most N/4 have |H_M(n)| > H. So some n ∈ (N,2N] has X_n ≤ 4Λ₁ and |H_M(n)| ≤ H. As N → ∞
this gives infinitely many n, and Theorem P applies. ∎

**Lemma 6.1.** Let 0 < a, b < 1/3, s < 1, θ ∉ ℚ, λ > 0, ρ > 0. There are C, κ > 0 with φ_m(ξ_J) ≤ C2^{−κm}+CΣ_{K∈KK(J)}Σ{2^{−t(c)}: c of depth m near-coincident at (J,K), t(c) < ρ(m+m')} for all J ≥ J_λ, m ≥ 1.
*Proof.* Lemma 1 (last assertion) and Lemma B with ρ₀ = ρ, z = λ_{JK} ∈ W, A₀ = 2+λ, summed over the ≤ κ₀ values of K. ∎

**Statement 7 (Corollary D).** *Proof.* Let N < n ≤ 2N, J < n−c₁, J ∉ H_M(n), m := n−J. Then J ≥ J_λ, and J is not alive at n: D(J) < m, so no M-sparse configuration of depth m is near-coincident at (J,K), K ∈ KK(J). So every configuration in the sum of Lemma 6.1 has max(t_U,t_V) > M, and φ_m(ξ_J) ≤ C2^{−κm}+C·Med(J,m). Hence
 Σ_{N<n≤2N}Σ_{J<n−c₁, J∉H_M(n)}φ_{n−J}(ξ_J) ≤ CN+CΣ_{N<n≤2N}Σ_{0≤J<n}Med(J,n−J) ≤ CN+CΣ_{J<2N}Σ_{m≥1}Med(J,m), (6.1)
because (n,J) ↦ (J,n−J) is injective. Divide by N, take liminf and use statement 6. ∎

**Statement 7b (Proposition G).** (Any pair with ‖qθ‖ ≥ cq^{−τ}, τ ≥ 1; for algebraic a, b this holds by Lemma 5.1.) *Proof.* Let ψ_m(z) := ¼(z/λ)^{d_b}a^{−ms}P(|U−zV| ≤ (2+λ)a^m)1_W(z), so φ_m(x) = Σ_iψ_m(b^{−x−i}). For fixed (U,V) the set {z: |U−zV| ≤ r} is an interval, so z ↦ P(|U−zV| ≤ r) is an average of indicators of intervals and has
total variation ≤ 2 on ℝ. Hence Var_{ℝ/ℤ}(φ_m) ≤ Var(ψ_m) ≤ Ca^{−ms}. For 1 ≤ m ≤ c_Glog N the pairs (n,J) with n−J = m, N < n ≤ 2N, 0 ≤ J < n−c₁ correspond to a block of at most N consecutive J. By Koksma's inequality, Lemma 5.2 (for blocks: change x₀) and ∫₀¹φ_m ≤ Ca^{m(1−s)}
 Σ_{J in the block}φ_m(ξ_J) ≤ N∫₀¹φ_m+C N^{1−η}Var(φ_m) ≤ CNa^{m(1−s)}+CN^{1−η}a^{−ms}.
Sum over 1 ≤ m ≤ c_Glog N: the first terms give ≤ CN, the second ones ≤ CN^{1−η}a^{−s c_Glog N} = CN^{1−η+s c_Glog(1/a)} = CN^{1−η/2}. ∎

**Statement 7c (Corollary G).** *Proof.* (i) Let H_M(n) be as in statement 5 (ε = ¼). Split the sum over J ∉ H_M(n) into n−J ≤ c_Glog N and n−J > c_Glog N. The first part is ≤ CN after summation over n ∈ (N,2N] by 7b (θ is of finite type by Lemma 5.1(ii)). For the second part argue as for (6.1), with m > c_Glog N only:
 Σ_{N<n≤2N}Σ_{J<n−c₁, J∉H_M(n)}φ_{n−J}(ξ_J) ≤ CN+CΣ_{J<2N}Σ_{m>c_Glog N}Med(J,m). Divide by N, take liminf, use statement 6.
(ii) Now a, b need not be algebraic. For J ≥ J_λ, Lemma 6.1 gives φ_m(ξ_J) ≤ C2^{−κm}+C·Non(J,m). With 7b for m ≤ c_Glog N:
 Σ_{N<n≤2N}Σ_{J_λ≤J<n−c₁}φ_{n−J}(ξ_J) ≤ CN+CΣ_{J<2N}Σ_{m>c_Glog N}Non(J,m) ≤ Λ₁N for infinitely many N. For such N some n ∈ (N,2N] has Σ_{J_λ≤J<n−c₁}φ_{n−J}(ξ_J) ≤ Λ₁. Theorem P with H(n) = {J < J_λ, J < n−c₁} gives P^s(C_a+λC_b) > 0. ∎

## 7. Attempts to refute, and tests

- *Statement 8, exact coincidences.* For λ = a^Jb^{−K}(1−a)/(1−b) the zero configuration is near-coincident at (J,K) for every depth, so φ_m(ξ_J) ≥ c for all m. This is one J (H(n) absorbs it). To violate the criterion one needs infinitely many J with deep sparse coincidences; such λ exist (Liouville-type), but Lemma C shows that they form a set of
 dimension 0. No contradiction.
- *Statement 8, dense configurations.* For s·log₂3 > 1 the difference sets are so large that every J may have coincidences at all depths, with 3^{m+m'} configurations. Lemma B says that their total weight still decays. Numerical check (`n191_5_blind_code/tests.py`, ρ₀ = ½, 1500 values of z, among them exact coincidences U/V of depth 3): for a = 0.1, b = 0.12
 (s = 0.628) the maximal dense part for m = 2,…,9 is 4.5, 4.2, 2.7, 1.2, 0.66, 0.30, 0.14, 0.05, while the sparse part stays near 4–5; for a = 0.2, b = 0.07 (s = 0.691): 8.3, …, 1.05, 0.72. For a = 0.2, b = 0.25 (s = 0.931) no decay is visible up to m = 9; the rate given by the proof is there only e^{−0.11m}.
- *Statement 8b.* A measure ϱ that is only β-Frostman could charge many of the ≈ J intervals T_K; then step (i) of Lemma D fails and the bound loses a factor J^{1−β}. Regularity is really used by this proof; I do not claim that it is necessary.
- *Statement 2* with one permanently alive J (example above): the factor μ(A_n) ≥ 2^{−H(1+κ₀)} is harmless. *Statement 5:* small N is covered by the trivial bound: H_M(n) has at most n elements.
- *Statement 9* is a comment, not a claim to be proved. It is consistent with 1–8: they give no explicit pair with λ = 1 and s < 1.

## 8. Self-audit

| Step | What could fail | Checked |
|---|---|---|
| Lemma 1 | constants 1/4, (2+λ), W | recomputed; c₁ large (uniform on compact λ-sets) |
| Theorem P | infinitely many n, not all n | limsup of the G_n; packing density theorem needs only liminf_{r→0} |
| Lemma A | uniformity in z | [Sh, Thm 1.11] is uniform in the phase; other scalings by self-similarity |
| Lemma B | room for the tilt | needs s_p = s·log₂(1/p) < 1 with p < 1/2, i.e. s < 1; and p > 1/3 so that the digit 0 is the most likely one |
| Lemma C | number of K for a fixed J | bounded, since a^J/b^K is bounded above and below on [Λ₁,Λ₂] |
| Theorem E | measurability of the exceptional set | replaced by the Borel set E' = {T_n → ∞} |
| Theorem F | m' and V depend on b | sum over the ≤ Cm values of m'; F'(b) ≥ K |
| Statement 3 | exact vanishing of the linear form | excluded by h_ab(a^xb^y) ≥ c₂·max of the moduli of x, y for J₂−J₁ > E_M |
| Statement 3 | constants independent of λ | λ is eliminated by the quotient λ_{J₁K₁}/λ_{J₂K₂} |
| Statement 5 | alive J of intermediate depth | statement 4 for depths ≤ (log N)^{O(1)}, statement 3 beyond |

## 9. Record

Level 1. Lemma 3.3 of cantor-sums-algebraic was not needed. Project files read: CHECK_BRIEF.md, OWN_VM_RULES.md, blind_inputs/n191_5_blind_statements.md; nothing of the excluded list was opened. Source read: arXiv:1609.07802 (TeX: Theorem 1.11, Lemma 1.7, Lemma 7.1, Theorem 7.2 with proof). Quoted from memory: density theorem for packing measures
(Taylor–Tricot; Mattila, *Geometry of Sets and Measures*, Thm 6.11), Matveev in the form of Bugeaud–Mignotte–Siksek, Northcott, Erdős–Turán, Koksma, Frostman for Borel sets. No novelty search.
Started Tue Dec 29 10:53:24 PM PST 2026; finished Tue Dec 29 11:04:04 PM PST 2026.
