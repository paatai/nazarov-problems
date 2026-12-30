Curated by Paata Ivanisvili

**Corrected copy (integrator, 30 December 2026).** The text that was audited is `audited/BOUND_FINAL_D.md` (md5 ccfd41e94a2de12bdfe7d1784dcee6d8). The additions of the hostile audit are carried out and marked [FIX D-...]. No statement is changed. many_intervals.md is in `../E_two_intervals/`. See `../AUDIT.md`.

# N131: a bound for the short clusters of a set that does not depend on the partner (final version, self-contained)

**Status.** 30 December 2026, line D. Complete proof, no computer. This file replaces `universal_bound_D.md` (Theorem D1) and `universal_bound_levels_D.md` (Theorem D6) for the audit: Theorem 1 below is D6, Corollary 2 is D1 (it follows from Theorem 1). Quoted without proof: Nazarov's inequality with some constant (N), the elementary facts (F1)-(F4) about Martin functions, Riesz' rearrangement inequality, and, only for part (d), Lemma 23 of `../energy/many_intervals.md`.

## 0. Definitions

e(s) = e^{2πis}, f^(ξ) = ∫f(x)e(−xξ)dx, PW_G = {F ∈ L²(ℝ) : F^ = 0 a.e. off G}. A *finite union* is a finite union of disjoint bounded closed intervals of positive length (its components). The *hull* of a set is the smallest interval that contains it. |·| is Lebesgue measure. S, Σ are finite unions, t ≥ 1.

*Exponents.* δ(S,Σ) = min{∫_{ℝ∖S}|F|² : F ∈ PW_Σ, ‖F‖_2 = 1}, A(S,Σ) = limsup_{t→∞}(2πt)^{−1}log(1/δ(S,tΣ)); A(S,Σ) = A(Σ,S). For x ∈ S we write **A_x(S,Σ) ≤ B** if for every ε > 0 there is C with |F(x)|² ≤ Ce^{2πt(B+ε)}∫_{ℝ∖S}|F|² for all t ≥ 1 and F ∈ PW_{tΣ}; *uniformly* on a set of points x if C does not depend on x. For η ∈ Σ, A_η(Σ,S) is the same with exchanged roles. After a scaling this means: |f^(tη)|² ≤ Ce^{2πt(B+ε)}∫_{ℝ∖tΣ}|f^|² for all f ∈ L²(S), t ≥ 1.

*Universal bounds and admissible pairs.* β ≥ 0 is a *universal bound* for a union K of components of Σ if A_η(Σ,S) ≤ β|S| uniformly for η ∈ K, for every finite union S. (κ,β), κ, β ≥ 0, is an *admissible pair* of Σ if A_x(S,Σ) ≤ κu_S(x)+β|S| uniformly for x ∈ S, for every finite union S.

*Martin functions.* For a finite union G of bounded intervals (we take the interiors) D_G = ℂ∖(ℝ∖G), and u_G > 0 is the harmonic function in D_G with u_G = 0 on ℝ∖G and u_G(z) = |Im z|+O(1). It is continuous and subharmonic in ℂ. P[φ] is the Poisson integral of φ in both half-planes; u_G(z) = |Im z|+P[u_G](z). For bounded continuous φ on ℝ∖G, E_zφ(X_τ) is the bounded harmonic function in D_G with boundary values φ (exit from G). Facts: (F1) u_G ≤ ½|G| on ℝ. (F2) u_G ≤ u_{G′} if G ⊂ G′. (F3) If v is subharmonic in ℂ, v ≤ C+πσ|Im z|, v ≤ φ on ℝ∖G, then v ≤ E_zφ(X_τ)+πσu_G. (F4) u_{G+(−r,r)} → u_G uniformly for r → 0.

*Clusters.* A cluster of Σ is a union of components of Σ. For a finite union K let A*(K) = sup{A(S,K) : |S| = 1}, A*_+(K) = lim_{h→0+}A*(K+[−h,h]).

## 1. Results

Σ = K_1∪…∪K_P, P ≥ 2, where the K_i are clusters with disjoint hulls. h_1 is the length of the hull of K_1, σ_i that of K_i, i ≥ 2; M := max_{i≥2}σ_i, and **we assume M ≤ h_1**. Distances of clusters are distances of their hulls. For 0 ≤ τ < M let A(τ) = {i ≥ 2 : σ_i > τ},
  X(τ) = the smallest distance of K_1 from the K_i, i ∈ A(τ); g(τ) = min{X(τ), the smallest distance of two of the K_i, i ∈ A(τ)};
  V(τ) = ((X(τ)+h_1)/(X(τ)+M))^{1/2}.

**Theorem 1.** For every finite union S and every τ_* ∈ [0,M]:
 (a) for i ≥ 2, A_η(Σ,S) ≤ |S|·½∫_0^{σ_i}V(τ)(g(τ)+M)/(g(τ)+τ)dτ uniformly for η ∈ K_i;
 (b) A_η(Σ,S) ≤ β(τ_*)|S| uniformly for η ∈ K_2∪…∪K_P, where
  β(τ_*) = ½∫_0^{τ_*}V(τ)(g(τ)+M)/(g(τ)+τ)dτ+V(τ_*)·((g(τ_*)+M)/π)·log cot(π(g(τ_*)+τ_*)/(4(g(τ_*)+M)));
 (the second term is 0 for τ_* = M);
 (c) A_x(S,Σ) ≤ (h_1−M)u_S(x)+β(τ_*)|S| uniformly for x ∈ S; so (h_1−M,β(τ_*)) is an admissible pair of Σ;
 (d) A_η(Σ,S) ≤ A*_+(K_i)·V(0)(g(0)+M)/g(0)·|S| uniformly for η ∈ K_i, i = 1,…,P.

**Corollary 2.** Let the clusters have mutual distances ≥ g > 0, let h_1 ≥ h_2 ≥ … be the lengths of their hulls, E = ((g+h_1)(g+h_2))^{1/2} and B⁺ = (E/π)log cot(πg/(4(g+h_2))). Then B⁺ is a universal bound for K_2∪…∪K_P, (h_1−h_2,B⁺) is an admissible pair of Σ, A(S,Σ) ≤ (B⁺+½(h_1−h_2))|S| for all S, and (E/g)A*_+(K_i) is a universal bound for K_i, i ≥ 1.
[FIX D-6, remark: For σ_i → 0 the bound is larger than the one of Lemma 24 (one_set.md) by a factor ≤ 4/π; for h_1 = M it is (1.2) of constructor_A.md.]
*Proof.* Theorem 1 with τ_* = 0: X(0) ≥ g(0) ≥ g, V decreases in X (h_1 ≥ M = h_2), (y+M)log cot(πy/(4(y+M))) and (y+M)/y decrease in y; and V(g+M) = E for X = g(0) = g. [y ↦ (y+M)log cot(πy/(4(y+M))): with φ = πy/(4(y+M)) ∈ (0,π/4) the derivative is log cot φ−(π/2−2φ)/sin 2φ, and this is < 0, because it is 0 at φ = π/4 and its derivative in φ is 2(π/2−2φ)cos 2φ/sin²2φ > 0.] ∎

**Lemma 3 (removal, noise rule).** Let Σ_b be a union of components of Σ, Σ_b ≠ Σ, and let b be a universal bound for Σ_b (as part of Σ). If β is a universal bound for a union K of components of the set Σ∖Σ_b, then b+β is a universal bound for K as part of Σ. If (κ,β) is an admissible pair of Σ∖Σ_b, then (κ,b+β) is one of Σ.

## 2. Tools

**2.1.** (N) There are c_0 > 0, C_0 (depending on S, Σ) with δ(S,tΣ) ≥ c_0e^{−C_0t}.

**Lemma 4.** *There is C_1 such that for 0 < h ≤ ¼, t ≥ 1, F ∈ PW_{tΣ}, ∫_{ℝ∖S}|F|² ≤ 1: ‖F‖_2 ≤ C_1e^{C_1t} and |F| ≤ C_1h^{−1}e^{C_1ht} on ℝ∖(S+[−h,h]).*
*Proof.* The first bound is (N). N(z) = log‖F(z+·)‖_{L²(−h/2,h/2)} is subharmonic, N(z) ≤ Ct+Ct|Im z|. Let x ∈ ℝ∖(S+[−h,h]). For real x′, |x′−x| ≤ h/2, x′+(−h/2,h/2) does not meet S, so N(x′) ≤ 0. In the half-discs over (x−h/2,x+h/2) the harmonic measure of the half-circle at z is ≤ C|z−x|/h; so N(z) ≤ Cht for |z−x| ≤ h², and |F(x)|² ≤ (πh⁴)^{−1}∫_{|z−x|<h²}|F|²dA ≤ Ch^{−2}e^{Cht}. ∎

*The class 𝓕(t) = 𝓕(t;S,Σ):* all F ∈ PW_{tΣ} with |F| ≤ 1 on ℝ∖S, ∫_{ℝ∖S}|F|² ≤ 1, ‖F‖_2 ≤ C_1e^{C_1t}. For F ∈ PW_{tΣ} let F_i be the part with frequencies in tK_i; so F = ΣF_i.

**Lemma 5 (transfer).** *Let i be fixed, and let β_S (S any finite union) be numbers with sup{log|F_i(x)| : x ∈ ℝ, F ∈ 𝓕(t;S,Σ)} ≤ πt(β_S+o(1)), t → ∞. Suppose that the same holds with Σ+[−h,h] (clusters K_i+[−h,h]) and numbers β_{S,h}, and β_{S+[−h,h],h} → β_S for h → 0. Then A_η(Σ,S) ≤ β_S uniformly for η ∈ K_i. In the same way bounds log|F(x)| ≤ πt(B_S(x)+o(1)), uniform in x ∈ S and continuous under S → S+[−h,h], give A_x(S,Σ) ≤ B_S(x).*
*Proof.* The last claim: by Lemma 4 cF h e^{−Cht} ∈ 𝓕(t;S+[−h,h],Σ). First claim: put Σ_h = Σ+[−h,h]; let f ∈ L²(S), ∫_{ℝ∖tΣ}|f^|² ≤ 1, and F^ = f^1_{tΣ_h}. Then ‖F−f‖_2 ≤ 1, so ∫_{ℝ∖S}|F|² ≤ 1, and by Lemma 4 [FIX D-1: the constant C_1 can be taken the same for all 0 < h ≤ h_0, because PW_{tΣ_h} ⊂ PW_{tΣ_{h_0}} and ℝ∖(S+[−h_0,h_0]) ⊂ ℝ∖(S+[−h,h])] |F_i| ≤ Ch^{−1}exp(πt(β_{S+[−h,h],h}+Ch+o(1))) on ℝ. Let k^ be a convolution of ⌈t⌉+1 normalized indicator functions with k^ = 1 on tK_i+[−ht,ht], k^ = 0 on the other clusters of tΣ_h, 0 ≤ k^ ≤ 1; so |k(x)| ≤ Ct(C/|x|)^t, and F_i = F∗k. As ‖F‖_2 ≤ Ce^{Ct}, the contribution of S to F_i(x) is ≤ e^{−t}(1+|x|)^{−1} for |x| ≥ L, and that of ℝ∖S has L²-norm ≤ 1. Hence ∫_{t(K_i+[−h,h])}|f^|² = ∫|F_i|² ≤ 2L sup|F_i|²+C. *Pointwise bound:* let ξ ∈ tK_i, N(z) = log‖f^(z+·)‖_{L²(−½,½)}; N ≤ Ct+C|Im z|, and N ≤ log μ on (ξ−½ht,ξ+½ht) for t ≥ 1/h, where μ² = 1+the integral just estimated. As in Lemma 4 N(z) ≤ log μ+C(h) for |z−ξ| ≤ 1; so |f^(ξ)|² ≤ C′(h)μ². Let h → 0. ∎

**2.2. The kernel K_ϱ.** For continuous φ with compact support let K_ϱ∗φ(x) be the mean value of P[φ] over the disc {|z−x| < ϱ}, and λ(ϱ) = 4ϱ/3; this is the mean value of π|Im z| over this disc.

**Lemma 6.** *K_ϱ(x) = (2/(π²ϱ))f(x/ϱ), f(x) = 1+((1−x²)/(2x))log|(1+x)/(1−x)|. K_ϱ is even and decreasing in |x|, ∫K_ϱ = 1, K_ϱ ≥ 2/(π²ϱ) on [−ϱ,ϱ], and K_ϱ(x)/λ(ϱ) → 1/(π²x²) for ϱ → 0, locally uniformly in x ≠ 0.*
*Proof.* The mean value of |Im z|/(π|z−x|²) over |z| = s is (1/π²)∫_0^πs sinφ dφ/(s²+x²−2sx cosφ) = (π²x)^{−1}log|(x+s)/(x−s)|; integrate against 2s ds/ϱ². With L = ½log|(1+x)/(1−x)|, x > 0, f′(x) = (x−(1+x²)L)/x² < 0, because L > x for x < 1 and L > 1/x for x > 1; f(1) = 1, f(x) = 2/(3x²)+O(x^{−4}) at ∞. ∎

**Lemma 7.** *Let w_e(q) = (2e/π²)q^{−1}(e²−q²)^{−1/2}. Then ∫_0^ew_e(q)log|(q+q′)/(q−q′)|dq = 1 for 0 < q′ ≤ e.*
*Proof.* Let e = 1, I(q′) = ∫_0^1log|(q+q′)/(q−q′)|q^{−1}(1−q²)^{−1/2}dq. For 0 < q′ < 1 I′(q′) = 2p.v.∫_0^{π/2}dφ/(sin²φ−q′²) = 0. I is continuous on (0,1], I(1) = ∫_0^{π/2}log((1+sinφ)/(1−sinφ))dφ/sinφ = Σ_k(2/(2k+1))∫_0^{π/2}sin^{2k}φ dφ = π arcsin 1 = ½π². ∎

## 3. The excess of a partner

For a finite union S let θ_S = v+iu_S be holomorphic in ℂ_+ and X_S = θ_S′ = ∂_yu_S+i∂_xu_S. Re X_S is the Poisson integral of the function that is 0 on S and equal to X_S on ℝ∖S, where
 (3.1) X_S(x) = 1+(1/π)∫_Su_S(y)(x−y)^{−2}dy > 1, x ∈ ℝ∖S.
[∂_yu_S = 1+∂_yP[u_S]; on S u_S is harmonic and symmetric with respect to ℝ, so ∂_yu_S = 0 there.] On S X_S is imaginary. Near the end points of S X_S = O(|x−e|^{−1/2}), and X_S(z) = 1+O(|z|^{−2}) at ∞.

**Lemma 8.** *Let Δ ≥ 0, s > 0. Then s|S|+∫_{ℝ∖S}min{s,½Δ(X_S−1)}dx ≤ (s(s+Δ))^{1/2}|S|.*
*Proof.* Let Δ > 0 (Δ = 0 is trivial) and c > 1. ψ = Re arccos(X_S/c) is subharmonic in ℂ_+: arccos is holomorphic off (−∞,−1] and [1,∞); as Re X_S > 0, the first half-line is not met; Re arccos is ≥ 0 and 0 on the second one. 0 ≤ ψ ≤ ½π, since Re X_S > 0. The boundary values are ½π on S and arccos(min{1,X_S/c}) on ℝ∖S; ψ(iy) = arccos(1/c)+O(y^{−2}), y → ∞. ψ(iy) is at most the Poisson integral of the boundary values; subtract arccos(1/c), multiply by πy, y → ∞ (the integrand is O(x^{−2}) at ∞):
 (3.2) ∫_{ℝ∖S}[arccos(1/c)−arccos(min{1,X_S/c})]dx+arccos(1/c)|S| ≤ ½π|S|.
Let c_* = 1+2s/Δ, l(c) = (Δ/π)c(c_*²−c²)^{−1/2} for 1 < c < c_*, and J(x) = ∫_1^{c_*}l(c)[arccos(1/c)−arccos(min{1,x/c})]dc for x ≥ 1. J(1) = 0, J is constant on [c_*,∞), and for 1 < x < c_*
  J′(x) = ∫_x^{c_*}l(c)(c²−x²)^{−1/2}dc = (Δ/2π)∫_{x²}^{c_*²}((c_*²−v)(v−x²))^{−1/2}dv = ½Δ.
So J(x) = min{½Δ(x−1),s}; for x ≥ c_* this says ∫l(c)arccos(1/c)dc = s. Moreover ½π∫l dc = ½Δ(c_*²−1)^{1/2} = (s(s+Δ))^{1/2}. Integrate (3.2) with the weight l(c). ∎

## 4. The level scheme

**4.1. Notation.** Let 0 = τ_0 < … < τ_L = τ_* be a partition that contains all σ_i < τ_*. For 1 ≤ k ≤ L let A_k = {i ≥ 2 : σ_i ≥ τ_k}; this is A(τ) for τ ∈ (τ_{k−1},τ_k); X_k, g_k are the values of X, g there. If τ_* < M, there is one more level k = L+1 with A_{L+1} = A(τ_*), X_{L+1} = X(τ_*), g_{L+1} = g(τ_*). Δ := h_1−M ≥ 0, σ_1 := h_1. Let 0 = ε_0 = ε_0′ < ε_1 < ε_1′ < ε_2 < … < ε′_{L+1} be small, r > 0 small, and 0 < ϱ < r/2 so small that 2π(diam Σ+M)ϱ ≤ ½(ε_k−ε_{k−1}′) for all k. S_a := S+(−a,a). C depends only on P; t ≥ t_0, where t_0 depends on everything that has been fixed; λ = λ(ϱ). [FIX D-2: t_0 depends neither on F ∈ 𝓕(t) nor on the choice of the U_k; the U_k are chosen independently of ϱ. If i ≥ 2 and i ∉ A_k, then σ_i ≤ τ_{k−1}, because the partition contains all σ_i < τ_*.]
Let F ∈ 𝓕(t), W_0 = 0, U_0 = ℝ, and for k ≥ 1
  b_i^k = (log|F_i|−W_{k−1}−ε_kt)^+ (i ∈ A_k∪{1}), α^k = max_{i∈A_k∪{1}}b_i^k, w^k = max_{i∈A_k}b_i^k, Z_k = {α^k > 0}∪S_{2r},
U_k = a finite union of open intervals with {α^k ≥ (ε_k′−ε_k)t}∪S_{2r} ⊂ U_k ⊂ Z_k, and W_k = W_{k−1}+π(τ_k−τ_{k−1})t·u_{U_k} (k ≤ L). The functions b_i^k are continuous on ℝ and vanish for large |x|, because F_i(x) → 0 at ∞; so U_k exists. By u_U = |Im z|+P[u_U]
 (4.1) W_{k−1}(z) = πτ_{k−1}t|Im z|+P[W_{k−1}](z).
*Induction hypotheses for k ≥ 2 (nothing for k = 1):* U_{k−1} ⊂ … ⊂ U_1;
 (4.2) log|F_i| ≤ W_{k−1}+ε_{k−1}′t on ℝ for i ≥ 2, σ_i ≤ τ_{k−1};
 (4.3) log|F_i| ≤ W_{k−1}+ε_{k−1}′t on ℝ∖U_{k−1} for all i ≥ 1.
By (4.3) and ε_{k−1}′ < ε_k, α^k = 0 on ℝ∖U_{k−1}, so Z_k ⊂ U_{k−1}. W_{k−1} is harmonic in D_{U_{k−1}}, since D_{U_{k−1}} ⊂ D_{U_j} for j ≤ k−1.

**4.2. The functions v_i^k.** Let c_i be the centre of the hull of tK_i and v_i^k(z) = (log|e(−c_iz)F_i(z)|−W_{k−1}(z)−ε_kt)^+, i ∈ A_k∪{1}. v_i^k = b_i^k on ℝ. *v_i^k is subharmonic in ℂ:* this is clear in D_{U_{k−1}}, and on ℝ∖U_{k−1} v_i^k = 0 by (4.3), v_i^k ≥ 0. As F_i has its frequencies in an interval of length tσ_i, log|e(−c_iz)F_i(z)| ≤ P[log|F_i|](z)+πσ_it|Im z|; with (4.1)
 (4.4) v_i^k ≤ P[b_i^k]+π(σ_i−τ_{k−1})t|Im z|.

**4.3. Step 1: harmonic extension into S.** *On ℝ∖S_{2r} we have w^k ≤ α^k ≤ w^k+C.* [Let α^k(x) = b_1^k(x) > w^k(x). As |F(x)| ≤ 1, |F_1(x)| ≤ 1+Σ_{i≥2}|F_i(x)| ≤ 1+Pe^{W_{k−1}+ε_{k−1}′t}+Pe^{W_{k−1}+ε_kt+w^k} by (4.2).] Let w̄^k = w^k, ᾱ^k = α^k on ℝ∖S_{2r}, and for x ∈ S_{2r} (exit from S_{2r})
  w̄^k(x) = E_xw^k(X_τ)+π(M−τ_{k−1})tu_{S_{2r}}(x), ᾱ^k(x) = E_xα^k(X_τ)+π(h_1−τ_{k−1})tu_{S_{2r}}(x).
By (4.4) and (F3) w^k ≤ w̄^k and α^k ≤ ᾱ^k on ℝ. Subtracting,
 (4.5) ᾱ^k ≤ w̄^k+πΔtu_{S_{2r}}+C on ℝ.
 (4.6) *For every radius ϱ′ > 0: K_{ϱ′}∗w̄^k−w̄^k ≥ −(M−τ_{k−1})λ(ϱ′)t on ℝ.*
[V(z) = P[w̄^k](z)+π(M−τ_{k−1})t|Im z| is equal to E_zw^k(X_τ)+π(M−τ_{k−1})tu_{S_{2r}}(z): in both half-planes both functions are harmonic with the same boundary values and their difference is bounded. So V is harmonic in D_{S_{2r}}. For x ∈ ℝ∖S_{2r} V(x) = w^k(x) = v(x), v := max_{i∈A_k}v_i^k subharmonic, v ≤ V in ℂ. So V is subharmonic in ℂ; take the mean value over {|z−x| < ϱ′}.]

**4.4. Step 2: which gap counts.** Put e(x) = ½Δ(X_{S_{2r}}(x)−1) for x ∈ ℝ∖S_{2r}, 1+ε = (1−ϱ/r)^{−2}.
 (4.7) *If x_0 ∈ ℝ∖S_{3r} and α^k(x_0) > 0, then*
  K_ϱ∗w̄^k(x_0)−w̄^k(x_0) ≥ −λt·max{(1+ε)e(x_0)−(X_k+τ_{k−1}), −(g_k+τ_{k−1})}−C.
*Proof.* Let M_0 = max{log|F_i(x_0)| : i ∈ A_k∪{1}} = α^k(x_0)+W_{k−1}(x_0)+ε_kt. Let F^1,…,F^m, m ≥ 2, be the F_i, i ∈ A_k∪{1}, ordered by the position of the clusters, L_l = F^1+…+F^l, L_0 = 0. As F^l = L_l−L_{l−1}, |L_l(x_0)| ≥ ½e^{M_0} for some l ≥ 1; and |L_m(x_0)| ≤ 1+Pe^{W_{k−1}(x_0)+ε_{k−1}′t} < ½e^{M_0} by (4.2); so l ≤ m−1. Let ζ/t be the right end point of the hull of the l-th of these clusters, L the sum of all F_i (1 ≤ i ≤ P) with K_i to the left of ζ/t (this cluster included), R = F−L. By (4.2) |L(x_0)| ≥ ¼e^{M_0}. Put
  H(z) = e(−ζz)R(z) (Im z > 0), H(z) = −e(−ζz)L(z) (Im z < 0), Φ(z) = (2πi)^{−1}∫_Ie(−ζs)F(s)(s−z)^{−1}ds, I = (x_0−2ϱ,x_0+2ϱ).
I does not meet S. On I H_+−H_− = e(−ζx)F = Φ_+−Φ_−; so H−Φ is holomorphic in D = {|z−x_0| < ϱ}. We have |Φ| ≤ C_2t in D, also for the boundary values on ℝ, for t ≥ t_0: |F| ≤ 1 on I and |F′| ≤ e^{Ct} (Bernstein); subtract the value of e(−ζs)F(s) at s = Re z and split the integral at |s−Re z| = e^{−C′t}. Let
  q(z) = (log|H−Φ|−W_{k−1}(z)−½(ε_k+ε_{k−1}′)t)^+, z ∈ D.
q is subharmonic in D: in D∩D_{U_{k−1}} this is clear, and at x ∈ D∩ℝ∖U_{k−1} |(H−Φ)(x)| ≤ |L(x)|+C_2t ≤ Pe^{W_{k−1}(x)+ε_{k−1}′t}+C_2t by (4.3), so q(x) = 0 (for k = 1 the set ℝ∖U_0 is empty).
*Upper bound.* Let d_i be the distance of ζ/t from the hull of K_i. For K_i to the right of ζ/t and Im z > 0, log|e(−ζz)F_i(z)| ≤ P[log|F_i|](z)−2πd_it|Im z|; the same on the left for Im z < 0. For i ∈ A_k∪{1} log|F_i| ≤ b_i^k+W_{k−1}+ε_kt on ℝ, hence by (4.1)
  log|e(−ζz)F_i(z)|−W_{k−1}(z)−½(ε_k+ε_{k−1}′)t ≤ ½(ε_k−ε_{k−1}′)t+P[b_i^k](z)−(2πd_i+πτ_{k−1})t|Im z|,
and b_i^k ≤ w̄^k (i ∈ A_k), b_1^k ≤ ᾱ^k ≤ w̄^k+πΔtu_{S_{2r}}+C. For the other i the left side is negative by (4.2), and Φ is negligible as well. For z ∈ D, s ∈ S_{2r} we have |s−x_0| ≥ r, |s−z| ≥ (1−ϱ/r)|s−x_0|, so by (3.1) for S_{2r}
  P[u_{S_{2r}}](z) = (|Im z|/π)∫u_{S_{2r}}(s)|s−z|^{−2}ds ≤ (1+ε)|Im z|(X_{S_{2r}}(x_0)−1), πΔtP[u_{S_{2r}}](z) ≤ 2π(1+ε)e(x_0)t|Im z|.
Therefore in the upper half of D q ≤ ½(ε_k−ε_{k−1}′)t+P[w̄^k]+s_+t|Im z|+C, where s_+ is the maximum of the numbers −(2πd_i+πτ_{k−1}), i ∈ A_k, K_i to the right of ζ/t, and, if K_1 lies on the right, of 2π(1+ε)e(x_0)−(2πd_1+πτ_{k−1}). (The right side is positive by the choice of ϱ.) In the lower half of D the same holds with s_−, formed with the clusters on the left. [FIX D-3: s_+ and s_− are maxima over non-empty sets, since 1 ≤ l ≤ m−1.] If K_i, K_j lie on different sides, d_i+d_j is their distance. So
  ½(s_++s_−) ≤ π·max{(1+ε)e(x_0)−(X_k+τ_{k−1}), −(g_k+τ_{k−1})}.
*Mean value.* The mean of |Im z| over each half of D is λ/π. So q(x_0) ≤ ½(ε_k−ε_{k−1}′)t+K_ϱ∗w̄^k(x_0)+½(s_++s_−)λt/π+C, and q(x_0) ≥ M_0−log 8−W_{k−1}(x_0)−½(ε_k+ε_{k−1}′)t = α^k(x_0)+½(ε_k−ε_{k−1}′)t−log 8 ≥ w̄^k(x_0)+½(ε_k−ε_{k−1}′)t−log 8. This is (4.7). ∎

**4.5. Step 3: excess and measure.** Let γ_k = g_k+τ_{k−1}, s_k = g_k+M, and ẽ_k = s_k on S_{3r}, ẽ_k = min{s_k,((1+ε)e−(X_k−g_k))^+} on ℝ∖S_{3r}. By (4.6) (with ϱ) and (4.7), as s_k−γ_k = M−τ_{k−1},
 (4.8) K_ϱ∗w̄^k−w̄^k ≥ −λt(ẽ_k−γ_k)−C on Z_k, and w̄^k = 0 on ℝ∖Z_k.
Let s′ = X_k+M ≥ s_k. For 0 ≤ y ≤ s′ (y−(X_k−g_k))^+ ≤ (s_k/s′)y, since s′−(X_k−g_k) = s_k. So ẽ_k ≤ (s_k/s′)(1+ε)min{s′,e} on ℝ∖S_{3r}, and Lemma 8 for S_{2r}, s = s′ gives, as s′+Δ = X_k+h_1,
 (4.9) ∫ẽ_kdx ≤ s_k|S_{3r}∖S_{2r}|+(1+ε)(s_k/s′)(s′(s′+Δ))^{1/2}|S_{2r}| → s_k((X_k+h_1)/(X_k+M))^{1/2}|S| (ϱ/r → 0, r → 0).
As ∫(K_ϱ∗w̄^k−w̄^k)dx = 0 and the integrand is ≥ 0 off Z_k, (γ_k−C/(λt))|Z_k| ≤ ∫ẽ_kdx. In the order t → ∞, ϱ → 0, r → 0:
 (4.10) limsup|Z_k| ≤ |S|·((X_k+h_1)/(X_k+M))^{1/2}(g_k+M)/(g_k+τ_{k−1}), uniformly in F ∈ 𝓕(t).

**4.6. Step 4: induction.** Let k ≤ L. If i ≥ 2 and σ_i = τ_k, then by (4.4) v_i^k ≤ C_F+π(τ_k−τ_{k−1})t|Im z|, and v_i^k = b_i^k ≤ (ε_k′−ε_k)t on ℝ∖U_k. By (F3) log|F_i| ≤ W_{k−1}+ε_kt+(ε_k′−ε_k)t+π(τ_k−τ_{k−1})tu_{U_k} = W_k+ε_k′t on ℝ. With (4.2) for k this is (4.2) for k+1. (4.3) for k+1: for x ∉ U_k and i ∈ A_k∪{1} α^k(x) ≤ (ε_k′−ε_k)t and W_{k−1} ≤ W_k; for the other i use (4.2).

## 5. Rearrangement at the last level

Let τ_* < M, k = L+1, w̄ = w̄^k, Z = Z_k, ẽ = ẽ_k, γ = γ_k = g(τ_*)+τ_*, s = s_k = g(τ_*)+M, E_1 = ∫ẽ dx, γ′ = γ−C/(λt), |Z| = 2e. By (4.10) e is bounded. We show
 (5.1) max_ℝw̄ ≤ t(E_1+o(1))·log cot(πγ/(4s)), first t → ∞, then ϱ → 0 (and then r → 0).
Let w̄* be the symmetric decreasing rearrangement of w̄. For 0 < q < e choose G ⊂ Z, |G| = 2q, {w̄ > c} ⊂ G ⊂ {w̄ ≥ c} for some c ≥ 0. By Riesz' inequality (K_ϱ is symmetric decreasing) and (4.8)
 (5.2) ∫_{−q}^q(w̄*−K_ϱ∗w̄*)dx ≤ ∫_G(w̄−K_ϱ∗w̄)dx ≤ λt∫_G(ẽ−γ′)dx ≤ λtΨ(q), Ψ(q) := min{2qs,E_1}−2qγ′.
Write w̄*(x) = ν((|x|,e]) with a measure ν ≥ 0. The left side of (5.2) is ∫Q(q,q′)dν(q′), Q(q,q′) = 2min(q,q′)−∫_{−q}^q∫_{−q′}^{q′}K_ϱ(x−x′)dx′dx ≥ 0, and by Lemma 6 Q(q,q′)/λ → (2/π²)log|(q+q′)/(q−q′)| for q ≠ q′, ϱ → 0. Fix ϱ_1 > 0. [FIX D-4: If e < ϱ_1, then w̄*(ϱ_1) = 0 and there is nothing to prove. e_max does not depend on ϱ, since 1+ε ≤ 4. w̄* is continuous, because w̄ is.] By Lemma 7, Fatou's lemma, scaling and compactness, ∫_0^ew_e(q)Q(q,q′)dq ≥ (2/π²−o(1))λ for ϱ → 0, uniformly for ϱ_1 ≤ q′ ≤ e ≤ e_max. So, multiplying (5.2) by w_e(q) and integrating,
 (5.3) (1−o(1))w̄*(ϱ_1) ≤ tB, B = e∫_0^eΨ(q)q^{−1}(e²−q²)^{−1/2}dq.
Let 2a = E_1/s. If a ≥ e, then Ψ(q) = 2q(s−γ′) and B = πe(s−γ′) ≤ πa(s−γ′). If a < e, put sinϑ = a/e; since ∫_a^eq^{−1}(e²−q²)^{−1/2}dq = e^{−1}log cot(ϑ/2),
  B = a(2sϑ−πγ′)/sinϑ+2as log cot(ϑ/2), dB/dϑ = −a(2sϑ−πγ′)cosϑ/sin²ϑ.
So B is at most its value at ϑ = πγ′/(2s) (at ϑ = ½π one gets the bound of the case a ≥ e): B ≤ 2as log cot(πγ′/(4s)) = E_1log cot(πγ′/(4s)).
*From w̄*(ϱ_1) to max w̄ = w̄(x_1).* By (4.6) with a small radius r′ the mean of w̄(x_1)−w̄ ≥ 0 with respect to K_{r′}(x_1−·) is ≤ (4/3)Mr′t; K_{r′} ≥ 2/(π²r′) on [−r′,r′]; so {|x−x_1| < r′ : w̄(x) < w̄(x_1)−√r′t} has measure ≤ (2π²/3)Mr′^{3/2} ≤ r′ for small r′, and w̄*(r′/2) ≥ max w̄−√r′t. Take ϱ_1 = r′/2, t → ∞, ϱ → 0, r′ → 0. This gives (5.1). ∎

## 6. End of the proof of Theorem 1

(a) Let σ_i = τ_l (choose τ_* ≥ σ_i). By 4.6, (F1), U_k ⊂ Z_k and (4.10), log|F_i| ≤ W_l+ε_l′t ≤ ½πtΣ_{k≤l}(τ_k−τ_{k−1})|Z_k|+ε_l′t on ℝ. Let t → ∞, ϱ → 0, r → 0, ε → 0 and refine the partition; the integrand in (a) is piecewise continuous. This is the bound of Lemma 5; it is linear in |S| and continuous under Σ → Σ+[−h,h].
(b) If τ_* = M, this follows from (a). Let τ_* < M. By (5.1), (4.9) and 4.6, log|F_i| ≤ W_L+ε_{L+1}t+w̄ ≤ πt(β(τ_*)|S|+o(1)) for i ∈ A_{L+1}, and log|F_i| ≤ W_L+ε_L′t for the other i ≥ 2. Use Lemma 5.
(c) Let τ_* < M. By (4.5) log|F_1| ≤ W_L+ε_{L+1}t+ᾱ^{L+1} ≤ W_L+ε_{L+1}t+max w̄+πΔtu_{S_{2r}}+C on ℝ. With (b), (F4) and Lemma 5 this is (c). If τ_* = M, then |F_1| ≤ 1+Σ_{i≥2}|F_i| ≤ (P+1)e^{W_L+ε_L′t} on ℝ∖S; the function (log|e(−c_1z)F_1|−W_L−ε_L′t−log(P+1))^+ is subharmonic in ℂ (it vanishes on ℝ∖U_L ⊂ ℝ∖S), ≤ C_F+πΔt|Im z|, and 0 on ℝ∖S; by (F3) it is ≤ πΔtu_S.
(d) By 4.3 for k = 1 and the definition of Z_1, |F_i| ≤ Ce^{ε_1t} on ℝ∖Z_1 for all i, and |Z_1| is estimated by (4.10) with k = 1, τ_0 = 0 [FIX D-5: (4.10) for k = 1 contains only τ_0]. *Quoted* (Lemma 23 of many_intervals.md): for a finite union K and ε > 0 there is C(K,ε) with ‖G‖_2² ≤ C(K,ε)exp((2πA*_+(K)+ε)|Z|t)∫_{ℝ∖Z}|G|² for all G ∈ PW_{tK}, all measurable Z of finite measure, t > 0. Fix x_0 ∈ ℝ, κ > 0 and put G(x) = F_i(x)φ(x−x_0), φ(x) = sin(πκtx)/(πκtx). G has its spectrum in t(K_i+[−κ,κ]), |φ| ≤ 1, φ(0) = 1, ∫_{ℝ∖Z_1}|G|² ≤ C(κ)e^{2ε_1t}. So |F_i(x_0)|² = |G(x_0)|² ≤ Ct‖G‖_2² ≤ C(κ)t·exp((2πA*_+(K_i+[−κ,κ])+κ)|Z_1|t+2ε_1t), uniformly in x_0 and F. Let t → ∞, then κ → 0 (A*_+(K_i+[−κ,κ]) → A*_+(K_i)), and use Lemma 5. ∎

## 7. Proof of Lemma 3

Let F ∈ PW_{tΣ}, ∫_{ℝ∖S}|F|² ≤ 1, F = F_b+F_a, F_b the part with frequencies in tΣ_b, f = F1_S. Then ∫_{ℝ∖tΣ}|f^|² ≤ ∫_{ℝ∖S}|F|² ≤ 1, so |f^(tη)|² ≤ Ce^{2πt(b|S|+ε)} on Σ_b, and F^−f^ = (F1_{ℝ∖S})^ has L²-norm ≤ 1. Hence ‖F_b‖_2² = ∫_{tΣ_b}|F^|² ≤ C_εte^{2πt(b|S|+ε)}. So F_a = F−F_b has ‖F_a‖_{L²(ℝ∖S)} ≤ C_εte^{πt(b|S|+ε)}, and F_a ∈ PW_{t(Σ∖Σ_b)}. If (κ,β) is an admissible pair of Σ∖Σ_b, then |F_a(x)|² ≤ C_εt²e^{2πt(b|S|+κu_S(x)+β|S|+2ε)}, and |F_b(x)|² ≤ t|Σ_b|‖F_b‖_2². This is the second claim. For the first claim let f ∈ L²(S), ∫_{ℝ∖tΣ}|f^|² ≤ 1. Then ∫_{ℝ∖t(Σ∖Σ_b)}|f^|² ≤ 1+∫_{tΣ_b}|f^|² ≤ C_εte^{2πt(b|S|+ε)}, and the definition of β gives |f^(tη)|² ≤ C_εte^{2πt(b|S|+β|S|+2ε)} for η ∈ K. ∎
