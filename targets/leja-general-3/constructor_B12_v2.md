Curated by Paata Ivanisvili

# N162, part B12, version 2: the exponent 5/4 — a continuum with min|w_n′(x_k)| ≤ exp(−c(log n)^{5/4}(log log n)^{−1/2})‖w_n‖ along its Leja sequences

Constructor B, 30 December 2026. Version 2 of `constructor_B12.md`, prepared by the integrator: the two fixes and the cosmetic remarks 1, 2 and 5 of the hostile audit are carried out (list in Section 6).
**STATUS.** Hostile audit (`audit_hostile_B12.md`): the Theorem is VALID WITH FIXES, the statement is unchanged; both fixes are local and are carried out here. Blind reconstruction (`blind_reconstruction_B12.md`): PROVED at level 1, with another set and without the inequality (F2); Lemma 1 of [B11] was given to the reader and is quoted there. **One computer-assisted step:** the inequality (F2) of [B10], certified with ball arithmetic.
This text is a quantitative version of `constructor_B10_v2.md` (= [B10]); it uses the lemmas of `constructor_B9_v2.md` (= [B9]) and of [B10], and the Lemmas 1 to 3 in `constructor_B11_lemmas.md` (= [B11]). All constants which are called poly(p) in [B11] are determined up to absolute factors.
A numerical test of the scaling in 1.1 (`code_B/scaling_B12.py`; P_0 = 24, p = 32, …, 512, M = 3p, only states (λ,∅), sample points on the skeleton with |z| ≤ 1): the deviation Ψ−C_2−Π−y−f(k^+)−2k^−, divided by the factor 1+k^+/p, lies between −0.23p² and 0.08p², and D_max−D_min ≈ 0.21p² to 0.28p². The division by this factor would hide a term of the size p·k^+; the auditor repeated the test without it and confirms (1.1) (`code_audit_B12/scaling_raw.py`). For p → ∞ the deviation is not O(p²) but of the order 𝔓.

## 0. Statement

> **Theorem.** There are an absolute constant c > 0, a continuum K ⊂ ℂ with connected complement and a point x_0 ∈ K such that for every Leja sequence (τ = 1) of K which starts at x_0 there are infinitely many n with
>  min_{0≤k<n}|w_n′(x_k)| ≤ exp(−c(log n)^{5/4}(log log n)^{−1/2})‖w_n‖_K, and hence Λ_n ≥ exp(c(log n)^{5/4}(log log n)^{−1/2})/diam K.

The upper bound for all continua is exp(C(log n)²(log log n)^7) (`constructor_B8_v2.md`). The Theorem contains Theorem 2 of [B10].

**Notation.** 𝔓 := p²(log p)². A ≲ B means A ≤ C_aB with an absolute constant C_a, *for p ≥ p_0(𝒪)*. The absolute constants a, c_4, ε′, c_1 are those of [B10], [B11]. K_1 is a large absolute constant, chosen at the end.

In this text k(z) := μ(z)−λ with μ(z) := log(ϱ(z)/r_0)/log X, *without truncation at M*. The truncated index min(M,μ(z)) of [B9] is used only in statements about the index of tips; the conditions k ≥ ¼, k ≥ ½, k ≥ 0 mean the same for both, since λ ≤ M−1. With this k, (1.1) and (1.2) hold for all z ∈ V, because Σ_{λ″<λ}(μ−λ″) = (μ²+μ)/2−((μ−λ)²+(μ−λ))/2 for all μ ≥ λ. For Ψ_1 and 1 ≤ |z| ≤ R_out we have Ψ_1(z) = g(μ)−(q_0/2)(μ−M)², and 0 ≤ (q_0/2)(μ−M)² ≤ (P_0/2)(log R_out/log X)² ≤ C(𝒪)p² ≤ 𝔓 for p ≥ p_0(𝒪); so (2.3) holds too.

## 1. The constants in the landscape

We go through Section 2 of [B9]. Recall q_0 = p·log X ∈ [P_0/2,P_0], log X ≍ 1/p, α = 2p^{−1/2}, |c−c′| ≥ c_ap^{−2}max(|c|,|c′|) for different sites (Lemma 3 of [B9]).

**1.1 Lemma 5 of [B9].** μ = log(ϱ(z)/r_0)/log X, x = Re L(z), L(z) = log(1−z/r_0)/log X.
 (a) *Upper bound of a layer:* log|P_{λ″}(z)| ≤ p·log(1+|z|/r_{λ″}) ≤ q_0(μ−λ″)^++pX^{−|μ−λ″|}; the sum of the errors over all layers is ≤ 2p/(1−X^{−1}) ≲ p².
 (b) *Lower bound, if |z−c| ≥ eϱ(z) for the sites c:* the layers with |μ−λ″| ≥ 1 have the errors p|log(1−X^{−|μ−λ″|})|, with the sum ≤ 2pΣ_{j≥1}|log(1−e^{−j·log X})| ≤ 2p·π²/(6·log X) ≲ p²; the at most two other layers have log|P_{λ″}(z)| ≥ −p·log(2/e). For e = p^{−4} (or any fixed power of p) this is ≲ p·log p.
 (c) *u_S:* log|u_S(z)| ≤ p·log2+q_0k^+, and ≥ −p·log(2/e) if |z−c| ≥ eϱ(z) for c ∈ S. |y+2λ| ≤ p+1.
 (d) *Ψ:* in V, c_ap^{−1/2}ϱ/r_0 ≤ |1−z/r_0| ≤ 2ϱ/r_0; for |z| ≥ 2r_0, |x−μ| ≤ 2r_0/(|z|log X) ≲ pX^{−μ}, and for |z| < 2r_0, |x−μ| ≲ p·log p, μ ≲ p. So |x−μ| ≲ p·log p·X^{−μ} and (q_0/2)|(x²+x)−(μ²+μ)| ≲ p·log p·X^{−μ}(p·log p+μ) ≲ 𝔓. Further (q_0/2)(Im L)² ≤ (q_0/2)(π/log X)² = π²p²/(2q_0) ≲ p².
 Hence, for z ∈ V,
 (1.1) Ψ−Π−y ≥ C_2+f(k^+)+2k^−−C_a(𝔓+k^+), and Ψ−Π−y ≤ C_2+f(k^+)+2k^−+C_a(𝔓+k^+), if |z−c| ≥ p^{−4}ϱ(z) for all c ∈ 𝒱;
 the first inequality of (2.2) of [B9] holds with a constant C_2 ≲ 𝔓. So 12 ≤ D_c ≤ D_max ≲ 𝔓.
**1.2 Lemma 6 of [B9].** The gradient bounds have constants ≤ p^{C_a}; they, (2.4) and the conditions "C(p)s² ≤ 1/20", "C_*s_1 ≤ 1/40", "C(p)s_1 ≤ 1/20" (Section 2 of [B10]) require only s_1 ≤ p^{−C_a}. The condition for the visited wells is log(1/(3s_1)) ≥ C_{**}, C_{**} = 2p·log2+Σ_{i≥1}p·log(1+X^{−i})+p+9 ≲ p². So we can take s_1 = exp(−C_ap²), s = s_1/(11D_max^{1/2}), ρ_0 = s/(320D_max): log(1/ρ_0) ≲ p². The constants in (c), (d) of Lemma 6, and in (2.5) of [B10], are ≲ 𝔓, with a factor of k^+ which is absolute:
 (1.2) ℓ ≥ y^*+f(k^+)−C_a(𝔓+k^+), ℓ ≤ y^*+f(k^+)+3k^−+C_a(𝔓+k^+)+Σ_{c∈𝒱}log^+(2s_1|c|/|z−c′|) in V.
**1.3 The Green function.** In the proof of Lemma 7(c) of [B9] the chain in the corridor has ≤ C_a(M·log X+C(𝒪))/α ≤ C_aP_0M/√p+C(𝒪)√p steps; from the corridor every point of a ring between two layers with distance ≥ c_ap^{−2}ϱ from K_0 is reached by ≤ C_ap·log p further steps; and the points with dist(·,K_0) ≥ ρ_0ϱ/16 by ≤ C_alog(1/ρ_0) ≲ p² further steps. So log(1/γ_0) ≤ C_a(P_0M/√p+p²) for p ≥ p_0(𝒪). In Lemma 7(c), g_0(z) ≥ c_aγ_0(dist(z,K_0)/ϱ(z))^8.
**1.4 The numbers M and N.** We only need N^{−ε′/4} ≤ γ_0; so instead of N = ⌈γ_0^{−4/ε′}⌉ we now take
 (1.3) M := ⌈p^{5/2}(log p)²⌉, N := ⌈exp(K_1𝔓)⌉, m := N^{1−ε′} (as in [B10]).
As P_0M/√p ≲ 𝔓, we have γ_0 ≥ N^{−ε′/4}, if K_1 is large. All conditions of the form N^{c_a} ≥ exp(C_ap²)M^{C_a} in Section 2 and Lemma 3 of [B10] (|dH/dZ| small; the exit probabilities from the tube of the relative width ρ_0; the size of 𝒦) are satisfied for large K_1, p. So the statements of [B10], Sections 2 and 3 (except Lemma 5), hold for the set K_h with these parameters. Moreover log N ≤ 2K_1𝔓 ≤ M/16 for p ≥ p_0.

## 2. The comparison function and the sinks

σ, 𝒱, c′, u, v, V = ℓ−v, y^* are as in [B10], Sections 2, 3; k(z) is defined in Section 0. R_σ := min{|x|: x an unvisited tip} (= ∞, if there is none). μ(z), Ψ_1, μ_Ψ, ℓ_g := Ψ_1−Σ_{c∈𝒱}log|1−z/c′| are as in [B11], 2.2.

**2.1 Constants.** By 1.1(d), |Ψ−Ψ_1| ≲ 𝔓 in V [for 1 ≤ |z| ≤ R_out, μ−M ≤ C(𝒪)p, so (q_0/2)(μ−M)² ≤ C(𝒪)p² ≤ 𝔓 for p ≥ p_0(𝒪)]; and |Σ_cD_cχ_c| ≤ D_max+1 in V. So D_2 ≲ 𝔓 in [B11], 2.2. The proof of Lemma 2 of [B11] gives D_3 = D_2+C_ap²+C_a ≲ 𝔓. So V^+ := ℓ_g−v+D_3 satisfies
 (2.1) V^+ ≥ 0 in ℂ∖⋃_{l∈σ}D_l(1); V^+(z_0) ≤ 2D_3 ≲ 𝔓, if z_0 ∈ K_h, u(z_0) = 0, z_0 not an unvisited tip;
 (2.2) ΔV^+ = 2π(Σ_{l∈σ}δ_{x_{(l)}}+μ_Ψ−Σ_{c∈𝒱}δ_{c′}), and V^+−log|𝓏−2πil| has a value ≥ 0 at x_{(l)}, l ∈ σ;
 (2.3) for |z| ≤ R_out: ℓ_g(z) ≥ y^*+f(k^+)−C_a(𝔓+k^+), and ℓ_g(z) ≤ y^*+f(k^+)+3k^−+C_a(𝔓+k^+), if |z−c′| ≥ p^{−4}|z| for all c ∈ 𝒱
[1.1(a)–(c) hold for all z, not only in V]. The potential of μ_Ψ in a disc B(ζ,|ζ|/4) is ≤ C_ap².

**2.2 Lemma A.** Suppose that there is a point z_1 with |z_1| ≤ R_out, Ng_0(z_1) ≥ (1+c_a)m, V^+(z_1) ≤ N^{ε′}. Let |ζ| ≤ R_out, let B(ζ,|ζ|/2) contain no point c′ (c ∈ 𝒱), η := dist(ζ,{unvisited tips}) ≤ |ζ|/1000, and let (i) ζ ∈ K_h, u(ζ) = 0, ζ not an unvisited tip, and k(ζ) ≥ ½ or (λ,S) = (0,∅); or (ii) η ≥ |ζ|/4000. Then V^+(ζ) ≥ (c_1/2)log N−C_ap².
*Proof.* We apply Lemma 1 of [B11] to V^+ in B(ζ,64η), with δ_* := 2max{δ_l: x_{(l)} ∈ B(ζ,64η)} [D_l(1) ⊂ B(x_{(l)},2δ_l)] and E_0 ≤ C_ap²; there are no poles c′ in this disc. By Koebe's theorem δ_l ≤ 8dist(x_{(l)},K_0)/m. In the case (ii) dist(x_{(l)},K_0) ≤ |x_{(l)}| ≤ 2|ζ| (0 ∈ K_0), so Θ = η/δ_* ≥ c_am. In the case (i) the 𝓏-distance of z_0 ∈ K_h from σ is > m/1000 (Lemma 4 of [B10]), so η ≥ c_adist(z_0,K_0), dist(x_{(l)},K_0) ≤ C_aη and Θ ≥ c_am. So Θ ≥ N^{1/2} in both cases. The number of the unvisited tips in B(ζ,64η) is ≤ N^{C_aε′} ≤ Θ^{c_1} by Lemma 3 of [B11]. Its hypotheses hold: there are no c′ in B(ζ,|ζ|/2) by assumption. (i) ζ = z_0 has 𝓏-distance > m/1000 from all unvisited tips, so ζ ∉ ⋃D_l(1); and η ≥ c_am|dz/d𝓏|(z_0) ≥ c_am²N^{−2} ≥ N^{−2} [|dz/d𝓏| ≥ c_am/N² by the proof of Lemma 8(e) of [B9]]. (ii) η ≥ |ζ|/4000, while D_l(1) ⊂ B(x_{(l)},2δ_l) with 2δ_l ≤ 16|x_{(l)}|/m, so ζ ∉ ⋃D_l(1); and |x_{(l)}| ≥ dist(x_{(l)},K_0) ≥ c_amδ_l ≥ c_amN^{−2} for the nearest unvisited tip gives η ≥ N^{−2}. (The discs D_l(1) of unvisited tips outside B(ζ,64η) may meet this disc near its boundary. This does no harm: the proof of Lemma 1 of [B11] uses Y ≥ 0 only in B(ζ,34η), and these discs D_l(1) do not meet B(ζ,34η), since 2δ_l ≤ C_a|x_{(l)}|/m.) ∎

**2.3 Harnack.** If B(ζ,r), r ≤ |ζ|/4, contains no c′ and no D_l(1) (l ∈ σ) meets it, then V^+ ≤ C_a(V^+(ζ)+p²) in B(ζ,r/2) [V^+ is a positive harmonic function minus the potential of μ_Ψ].

## 3. The process

**Proposition 5′.** Let p ≥ p_0(𝒪), and M, N as in (1.3). Then the assertion of Proposition 6 of [B10] holds for every Leja sequence of K_h which starts at a tip x_0. Moreover, at every time at which (λ,S) ≠ (0,∅),
 (3.1) R_σ ≥ p²r_λ.
*Proof.* Induction on t. (3.1) is stronger than (3.1) of [B10]. Let everything be true before the time t; z_0 := x_t, so u(z_0) = 0; suppose that z_0 is not an unvisited tip. k_0 := k(z_0)^+, r_+ := max(|z_0|,r_λ). By (1.2) and |q(z_0)−1| ≤ 2
 (3.2) v(z_0) ≥ ℓ(z_0)−1 ≥ y^*+f(k_0)−C_a(𝔓+k_0) ≥ y^*−C_a𝔓.
We write "≲ 𝔓" with constants which do not depend on K_1. If (λ,S) ≠ (0,∅), all points c′ satisfy |c′| ≤ 2r_λ ≤ 2p^{−2}R_σ. If (λ,S) = (0,∅), there are none, and k ≥ 0 everywhere.

*Step 1: k_0 ≲ p·log p, and R_σ ≥ (1+10^{−3})|z_0|.*
*Case I: (λ,S) ≠ (0,∅) and |z_0| ≤ R_σ/2.* Only the first claim has to be proved, and we may assume k_0 ≥ 1. Let ζ_1 be a point with |ζ_1| = r_λX^{1/2} and |ζ_1−c′| ≥ p^{−4}|ζ_1| for all c ∈ 𝒱; by (2.1), (2.3) v(ζ_1) ≤ ℓ_g(ζ_1)+D_3 ≤ y^*+C_a𝔓. If σ = ∅, v is constant, and (3.2) gives f(k_0) ≤ C_a(𝔓+k_0). If σ ≠ ∅, let κ_1 := log(3/2)/log X ≲ p. On |z| = 3|z_0|/2 (≤ 3R_σ/4 < R_out) v ≤ ℓ_g+D_3 ≤ H_1 := y^*+f(k_0+κ_1)+C_a(𝔓+k_0). h := H_1−v ≥ 0 is harmonic in B(0,3|z_0|/2), h(z_0) ≤ f(k_0+κ_1)−f(k_0)+C_a(𝔓+k_0) ≤ C_a(pk_0+𝔓), and h(ζ_1) ≥ f(k_0)−C_a𝔓. By Harnack's inequality f(k_0) ≤ C_a(pk_0+𝔓). As f(k_0) ≥ (q_0/2)k_0², k_0 ≲ p+𝔓^{1/2} ≲ p·log p.
*Case II: (λ,S) = (0,∅), or |z_0| > R_σ/2.* Then |c′| ≤ 4p^{−2}|z_0| for all c ∈ 𝒱, and k(z_0) ≥ ½ or (λ,S) = (0,∅).
 (a) V^+(z_0) ≲ 𝔓 by (2.1). [By the maximum principle for w_t all points of K_h with u = 0 lie in ∂K^a∪⋃𝒵_l, so −a ≤ Re 𝓏(z_0) ≤ 0 and |dz/d𝓏|(z_0) makes sense; and the 𝓏-disc of radius m/10 about z_0 does not meet K_0 ∋ 0, because |q| ≤ e^{−m/5} on K_0.] By Lemma 4 of [B10] and Koebe's theorem, dist(z_0,σ) ≥ c_am|dz/d𝓏|(z_0), and (0 ∈ K_0) |z_0| ≥ c_am|dz/d𝓏|(z_0); so by 2.3 there is a point z_1 near z_0 with Ng_0(z_1) ≥ (1+c_a)m and V^+(z_1) ≲ 𝔓. Lemma A can be used. By Lemma A(i) dist(z_0,σ) > |z_0|/1000, if K_1 is large. By 2.3 V^+ ≲ 𝔓 in B(z_0,|z_0|/2001). A point z′ with |z′| = |z_0|, |z′−z_0| = |z_0|/4000 has dist(z′,σ) ≥ |z_0|/2000; so by Lemma A(ii) dist(z′,σ) > |z_0|/1000, and we go on from z′. After C_a steps: V^+(w) ≤ C_a𝔓 and dist(w,σ) > |z_0|/1000 for all |w| = |z_0|. (The number of the steps is absolute, about 25 000; K_1 is chosen after the resulting constants. So K_1 is absolute, but the constant c of the Theorem, c ≈ K_1^{−5/4}, is astronomically small.)
 (b) By (a) and (2.3), v = ℓ_g+D_3−V^+ ≥ y^*+f(k_0)−C_a(𝔓+k_0) on |z| = |z_0|. v is superharmonic, so this is true for |z| ≤ |z_0|. If k_0 ≥ ½, compare with a point ζ_1, |ζ_1| = r_λX^{1/2}, outside the discs D_l(1), with |ζ_1−c′| ≥ p^{−4}|ζ_1|: v(ζ_1) ≤ y^*+C_a𝔓. So f(k_0) ≤ C_a(𝔓+k_0), k_0 ≲ p·log p.
 (c) Suppose R_σ < |z_0|, and let x be an unvisited tip, |x| = R_σ, ζ := (1−1/2000)x. Then dist(ζ,σ) = |x|/2000 ∈ [|ζ|/4000,|ζ|/1000]. There is no c′ in B(ζ,|ζ|/2), and k(ζ) ≥ 0, k(ζ) ≤ k_0 [|ζ| ≥ p²r_λ/2 or λ = 0]. By (2.3) and (b), V^+(ζ) ≤ ℓ_g(ζ)−y^*+C_a𝔓 ≲ 𝔓. This contradicts Lemma A(ii) for large K_1. So R_σ ≥ |z_0|, and by (a) R_σ ≥ (1+10^{−3})|z_0|.

*Step 2: R_σ ≥ p³r_+.* Suppose R_σ < p³r_+. Let B^* := B(0,(1−p^{−5})R_σ). The discs D_l(1), l ∈ σ, lie outside B^*, because D_l(1) ⊂ B(x_{(l)},2δ_l), δ_l ≤ 8|x_{(l)}|/m; and the points c′ are far from ∂B^*. On ∂B^* k ≤ k_0+C_ap·log p ≲ p·log p and k ≥ 0, so v ≤ ℓ_g+D_3 ≤ H := y^*+C_a𝔓 there, hence in B^*. h := H−v ≥ 0 is harmonic in B^*, h(z_0) ≲ 𝔓 by (3.2), and |z_0| ≤ R_σ/(1+10^{−3}) by Step 1. By Harnack's inequality h ≲ 𝔓 for |z| ≤ (1−1/3000)R_σ. So V^+ = ℓ_g−v+D_3 ≤ h+C_a𝔓 ≲ 𝔓 at the points of this disc with k ≥ 0 and |z−c′| ≥ p^{−4}|z|; in particular at ζ := (1−1/2000)x, x ∈ σ, |x| = R_σ. The assumption of Lemma A is satisfied: in Case II by (a); in Case I with z_1 := R_σ/2 > 0, because |z_1| ≥ p²r_λ/2 ≥ r_0 and K_0 does not meet {|arg z| < α}, so that Ng_0(z_1) ≥ Nγ_0 ≥ 2m. [In the state (0,∅) such a point of the positive axis could not be used, if R_σ is much smaller than r_0.] So we get a contradiction to Lemma A(ii), as in (c).

*Step 3: v is almost constant.* |v(z)−v(z′)| ≤ 1/10 for |z|, |z′| ≤ 2r_+. This is trivial for σ = ∅. Otherwise let R′ := p³r_+ ≤ R_σ. As in Step 2, 0 ≤ h := H−v ≲ 𝔓 in |z| ≤ R′/2 for a constant H = y^*+C_a𝔓, so |∇v| ≤ C_a𝔓/R′ in |z| ≤ R′/4, and the oscillation in question is ≤ C_a𝔓p^{−3} ≤ 1/10.

*Step 4: conclusion.* Let c_* ∈ Λ_λ∖S be the site in the definition of y^*; |c_*| = r_λ ≤ r_+. c_* ∈ K_0 ⊂ K^a and |q(c_*)| ≤ e^{−m/5}; so v(c_*) ≤ F(c_*) ≤ ℓ(c_*)+1/10 ≤ y^*+3/10 by (2.5) of [B10]. By Step 3 v(z_0) ≤ y^*+2/5, so ℓ(z_0) = v(z_0)+log|q(z_0)−1| < y^*+2, and by (2.5) of [B10] z_0 ∈ B(c,s_1|c|) for a site c ∈ Λ_λ∖S. So x_t is a second visit in the layer λ, as asserted. By Step 2 all tips with |x| < p³r_λ have been visited, in particular those with an index ≤ λ+7/4; and if λ = M−1, then p³r_{M−1} > R_out for p ≥ p_0(𝒪), so R_σ = ∞. The new state is (λ,S∪{c}) or (λ+1,∅), and R_σ ≥ p³r_λ = p³X^{−1}r_{λ+1} ≥ p²r_{λ+1}; so (3.1) is true for the new state, and it remains true as long as this state lasts, since R_σ is nondecreasing in time. ∎

## 4. The loss, and the proof of the Theorem

**Proposition 6′.** Let p ≥ p_0(𝒪), M, N as in (1.3), n := N+pM−1. Every Leja sequence of K_h which starts at a tip x_0 satisfies min_{k<n}|w_n′(x_k)| ≤ e^{−M}‖w_n‖_{K_h}, and M ≥ 2F(n), F(n) := c(log n)^{5/4}(log log n)^{−1/2}, with an absolute c > 0.
*Proof.* x_n is the second visit number pM. At the time n the state is (M−1,S), |S| = p−1, and σ = ∅ by Proposition 5′; v = y_n is constant. By Step 4, y_n = v(c_*) ≤ y^*+3/10, y^* = y(M−1,S)+τ(c_*) ≤ −2(M−1)+p+1+τ(c_*). Let x_k be a tip next to 0, |x_k| ≤ N^{−ε′/20}r_0. As in Proposition 7 of [B10], log(‖w_n‖/|w_n′(x_k)|) = ℓ(x_k)+log δ_k−y_n with ℓ(x_k) ≥ C_2−1+τ(x_k) ≥ τ(x_k), τ(x_k)−τ(c_*) ≥ −(1+M)/20, log δ_k ≥ −2·log N ≥ −4K_1𝔓. So the left side is ≥ 2M−M/20−4K_1𝔓−p−4 ≥ M for p ≥ p_0, because M ≥ √p·𝔓.
Put 𝓛 := log n; K_1𝔓 ≤ 𝓛 ≤ 3K_1𝔓. Then log 𝓛 ≥ 2·log p, so p = 𝔓^{1/2}/log p ≥ 2(𝓛/(3K_1))^{1/2}/log 𝓛 and M ≥ √p·𝔓 ≥ c_a𝓛^{5/4}(log 𝓛)^{−1/2}. ∎

*Proof of the Theorem.* We repeat Section 5 of [B10]. In Lemma 8 there choose first the removed arc and ϱ, and then p so large (depending on 𝒪, ϱ, A, η) that Proposition 6′ holds, that M/4 ≥ log(1/ϱ), and that the thickness 3N^{−ε′/16} is small enough for the Hausdorff distance; M and N are functions of p now. So every Leja sequence of G̃ which starts at x̃_0 satisfies min_{k<n}|w_n′(x_k)| ≤ ϱ^{−1}e^{−M}‖w_n‖ ≤ e^{−(3/2)F(n)}‖w_n‖_{G̃} for some n ≥ A. In the construction of the sets G_j replace n_j^{−j} by e^{−(3/2)F(n_j)} and 2n_j^{−j} in (5.1) by 2e^{−(3/2)F(n_j)} ≤ e^{−F(n_j)}. The limit set, or its polynomially convex hull, has the asserted property, and Λ_n ≥ |w_n(x_n)|/(|x_n−x_k||w_n′(x_k)|). ∎

*Order of the constants:* P_0 and c_3 (gain lemma); c_4, a, ε′, c_1 ([B10], [B11]); then the absolute constants in "≲ 𝔓" in Sections 1–3, which do not depend on K_1; then K_1; then p_0(𝒪).

## 5. Remarks

1. *Why 5/4 is natural for this construction (heuristic).* An unvisited tip needs V ≥ c·log N in its neighbourhood (Lemma A), and near the active layer v is almost constant and V ≈ f(k) ≈ (q_0/2)k². So unvisited tips begin at k ≈ (log N)^{1/2}. The layer is filled in the right order only if v is constant up to O(1) on it, i.e. if X^k ≥ p^{2}; as X^k = exp(q_0k/p), this means log N ≥ c·p²(log p)². The loss per layer is 2, and the price of a layer in log N is ≈ P_0/√p (width of the corridor), so M ≈ √p·log N. This gives (log n)^{5/4} up to a power of log log n. A better exponent needs another idea; the gap to the upper bound (exponent 2) remains.
2. *Consequences.* For continua, and for uniformly perfect sets, the largest possible growth of Λ_n for Leja sequences lies between exp(c(log n)^{5/4}(log log n)^{−1/2}) and exp(C(log n)²(log log n)^7) ([B8]). The theorem concerns the Leja sequences with one special first point x_0. It says nothing about a single quasidisc or John domain: here p → ∞ along the sequence of the sets G_j, and the relative width p^{−1/2} of the corridors tends to 0.
3. *About Section 3:* the discs in which the maximum principle and Harnack's inequality are used do not touch the poles of v; no poles c′ have to be removed, because by (3.1) all unvisited tips satisfy |x| ≥ p²r_λ after the first second visit.

## 6. Changes against constructor_B12.md

1. The index k(z) is defined without truncation ("To be fixed 1" of the audit, with its exact text, in Section 0; before, the upper bounds in (1.1), (1.2), (2.3) were false for 1 < |z| ≤ R_out). 2. Lemma A: the hypotheses of the new version of Lemma 3 of [B11] are checked ("To be fixed 2"), and the proof is written out. 3. Step 1, Case II (a): size of K_1 (remark 1), meaning of |dz/d𝓏|(z_0) (remark 2). 4. Header: what the numerical test covers (remark 5). 5. Status lines and references. Left out: the list for the auditor.
