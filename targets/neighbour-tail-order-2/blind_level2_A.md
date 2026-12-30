Curated by Paata Ivanisvili

# N066, text T3: statements of the key lemmas for Theorems 2 and 3 (level 2 file, statements only, no proofs)

Opened by the coordinator for the blind reader on 30 December 2026. Record the time when you open it. Notation as in the statements file; M, K, N, Lambda, G, H etc. are defined where they first occur below. The first block is the definition of the regular event.


## 6. Proof of Theorem 2


**6.0. Conventions.**


**6.1. The good event.**

> **Lemma 6.** P*(𝒢_*(f)^c) ≤ Ce^{−cM}.

**6.2. Local bounds along the curve.**

> **Lemma 7.** Let 𝒢_*(f) hold, let γ be a descending separatrix of a saddle s ∈ D(0,1), −∞ ≤ r < τ(γ), diam γ([r,τ(γ))) ≥ 1/2, and w = γ(r) (w = s if r = −∞). Then |f_w(ζ)| ≥ ½|f_w(0)| for |ζ| ≤ 2/K, and |X| ≤ K, |D^jX| ≤ K^{j+1} (j = 1,2,3) in D(w,1/K).
> The same holds for w = s_1 in the situation of Theorem 2.

**6.3. The curve meets short orthogonal segments only once.**

> **Lemma 8.** (i) Let r ∈ (−∞,r_2), z = γ(r), x = |X(z)|, and let Σ_z be the segment with centre z and half-length x/(20K²) that is orthogonal to X(z). Then γ((−∞,r_2]) ∩ Σ_z = {z}.
> (ii) r_1 ≤ N³.

**6.4. The two ends of the curve.**

> **Lemma 9.** (i) As long as |γ(r)−s| ≤ 10ϱ_0, d|γ−s|/dr ≥ (3/2)|γ−s|. So |γ(r)−s| ≤ ϱ_0e^{3r/2} for r ≤ 0, |X(γ(r))| ≥ |γ(r)−s| there, and γ reaches ∂D(s,3ϱ_0) before the time 1.
> (ii) Let W be the branch of the stable manifold of s_1 on the side from which γ arrives, let e_a be the unit vector tangent to W at s_1 that points in the direction of arrival, and put z = s_1 − xe_a + y·ie_a. In D(s_1,2ϱ_0), W is a graph y = ψ(x), 0 < x, with |ψ(x)| ≤ K³x², |ψ'| ≤ N^{−1/4}, and on W
>   ẋ = −λ_1'x(1+O(N^{−1/4})),  X/|X| = e_a(1+O(N^{−1/4})),  |X(z)| ≥ λ_1'|z−s_1|/2 for all z ∈ D(s_1,2ϱ_0).
>   The distance between γ(r_1) and W is ≤ 4e^{−t}.
> (iii) |s−s_1| ≥ 3ϱ_0, and γ reaches ∂D(s,3ϱ_0) before the time r_1.

**6.5. The connecting curve and its two variations.**

> **Lemma 10.** Let D = |X(z_1)| and let H ≥ 1 be a bound for |h|, |h'|, |h''| in the discs of radius e^{−3M} about the points of Γ. Then
>   De^{−2r_1}φ'(0) = Im 𝔫(h) + O(e^{−t/2}H),
>   De^{−2r_1}(φ''(0;h)+φ''(0;ih)) = 𝔮(h) + O((e^{−t/2}+|𝔫(h)|)e^{N^4}H²),
> where φ(θ;h), φ(θ;ih) belong to the families f+θg and f+θig.
> **Lemma 11 (regular dependence).** Let g be entire with |g_w(ζ)| ≤ M for |w| ≤ 2M, |ζ| ≤ 8, and let F_θ = cos θ·f + sin θ·g. Then s, γ (up to Σ), s_1 and W ∩ Σ have continuations s_θ, γ_θ, s_{1,θ}, W_θ ∩ Σ for |θ| ≤ ℓ_1 := exp(−N⁴/2), and the function φ(θ) extends to an analytic function in the complex disc |θ| ≤ ℓ_1, bounded by 1.
> So |φ^{(j)}(θ)| ≤ e^{4N⁴}, j = 1,2,3, for real |θ| ≤ ℓ_1/2. The same holds for the families f+θg.

**6.6. Choice of the test function.**

> **Lemma 12.** There is p ∈ 𝒫 such that (i) the points Γ(r), r d-maximal, lie in one disc D(z_*,w), where z_* = Γ(r_*), J_p(r_*) = Ψ(p); (ii) |⟨e_a,s_1−p⟩| ≥ N^{−2}|s_1−p|.

**6.7. One of the two variations is not small.**

> **Proposition 13.** At least one of the following holds:
> (S) |𝔫(h_{p'})| ≥ e^{2Ψ(p)−2N^{10}} for some p' with |p'−p| ≤ ϱ_0/(100n);
> (F) |𝔫(h_♭)| ≥ e^{2Ψ(p)−n²/10},  or  |𝔮(h_♭)| ≥ e^{2Ψ(p)}n^{−4}.

**6.8. End of the proof of Theorem 2.**


## 7. Theorem 3: all macroscopic separatrices


**7.0. Conventions.**


**7.1. Slow motion.**

> **Lemma 14.** (i) |c(r)| ≥ 1−3K^{3/2}x(r)^{1/2} for 0 ≤ r ≤ T.
> (ii) Let I be an interval on which x ≤ 20η. Where |c_R| ≤ ½, c_R' ≤ −1. So c_R has at most one zero t in I; c_R > 0 before t and c_R < 0 after t; c_R ≥ ½ at the times ≤ t−1 of I, c_R ≤ −½ at the times ≥ t+1 of I. We call t a *stop*.
> (iii) If c_R ≥ ½ on [r,r_1] ⊂ I, then |c_I(r)| ≤ 2K²e^{−(r_1−r)}+CK³x(r) and x'/x ≤ CK^{3/2}x^{1/2}+c_I² at r. If t is the stop of I and r ∈ I, r ≥ t, then x'/x ≥ 1 on [t,r], and ∫_t^r(1+c_R)^+du ≤ 1.
> (iv) Call *slow interval* a maximal subinterval of [0,T] on which x ≤ 2η and which contains a point with x ≤ η. There are at most m_0 slow intervals, and the complement of their union has the length ≤ K^{41}. A slow interval starts at a time > 0 with c_R ≥ 1; if it has no stop, then c_R > 0 on it, and c_R ≥ ½ except in its last unit of time.
> **Lemma 15 (one long leg).** Let γ be as in 𝓕_3. There are times 0 < r_a < r_2 ≤ T in one slow interval, with Y := ρ(r_a) an integer, such that
> (a) ρ ≤ Y on [0,r_a], r_a ≥ 8Δ;   (b) ρ(r_2) = Y+Δ, and the slow interval has no stop in [r_a,r_2+Δ/2];   (c) on [r_a,r_2]: c_R ≥ 0.9, |c_I| ≤ K^{−16}, x ≥ e^{−Y+7Δ}, and r_2−r_a ≤ 2Δ.

**7.2. Constraint times.**

> **Lemma 16.** (a) Let r ∈ [0,r_2]∖∪E_i and let t(r) be the first of the times t_1,…,t_{k+2} that is ≥ r. Then ρ(u)−ρ(r) ≥ ½(u−r)−3 log Λ for r ≤ u ≤ t(r). So ∫_r^{t(r)}e^{−2u}x(u)du ≤ Λ³e^{−2r}x(r).
> (b) If t_i ≤ u ≤ r, r ∈ E_i, then e^{−2u}x(u) ≤ 3e^{−2r}x(r), and ρ(r) ≤ ρ(t_i).   (c) ∫_0^{r_2}(1+x+|c_I|)dr ≤ T².

**7.3. The box and the window.**

> **Lemma 17 (window).** For |ϑ| ≤ 4ℓ the separatrix γ_ϑ of the saddle s_ϑ near s has the form (7.6) for 0 ≤ r ≤ r_a. ω_ϑ(r) and σ_ϑ(r) are analytic in ϑ, |ω_ϑ(r)|+|σ_ϑ(r)| ≤ G^{−8}, and
>      e^{−2ρ(r)}ω_ϑ(r) = ϑ·Im V(r)+O(|ϑ|²G^{1/2}).                                          (7.8)
> **Lemma 18.** (a) |ω^W_ϑ| ≤ G^{−9} on [r_a,r_2]. φ is analytic in |ϑ| ≤ 2ℓ, |φ| ≤ e^{−2Y}, φ(0) = 0, φ'(0) = Im V_g(r_2).
> (b) Let ϑ be real, |ϑ| ≤ 2ℓ, and suppose that γ_ϑ also has a leg as in Lemma 15 with the same Y (and Δ). Then |φ(ϑ)| ≤ G e^{−2(Y+Δ)}.
> (c) Let ϑ be real, |ϑ| ≤ 2ℓ, and g ∈ B (the proof uses only g ∈ 4B). The function f' = f_ϑ and its separatrix γ' = γ_ϑ have, near the times t_i, stops t_i' (i ≤ k), and near r_a a time r_a' with ρ'(r_a') = Y; |t_i'−t_i| ≤ G^{−6}, |ρ'(t_i')−ρ(t_i)| ≤ G^{−6}, 𝔇' = {t_i'} is admissible in 7.2 if 𝔇 is the set of all stops with x ≤ x_d in (0,r_a), and Lemmas 14, 16, 17 and (7.5) hold for
> (f',γ',𝔇') on [0,r_a']. If ‖g'‖_* ≤ M and g' ∈ 2B(f,γ,𝔇), then |Im V^{f'}_{g'}(t_i')−Im V^f_{g'}(t_i)| ≤ ¼e^{−ρ(t_i)} for i ≤ k+1. The same holds if g' ∈ 2B(f',γ',𝔇').

**7.4. The second variation with constraints.**

> **Lemma 19.** If V_g(r_2) = 0, then φ_{f,γ,g}''(0)+φ_{f,γ,ig}''(0) = 𝔮(g/f).
> **Proposition 20.** Let f ∈ 𝒢_*, let γ be a separatrix as in 𝓕_3 with a leg [r_a,r_2] as in Lemma 15, and let 𝔇 be as in 7.2. There is an entire function g_1 with Fock norm ‖g_1‖ = 1 such that V_{g_1}(t_i) = 0 for 1 ≤ i ≤ k+2 and |φ_{f,γ,g_1}''(0)| ≥ exp(−Λ⁴).

**7.5. End of the proof of Theorem 3.**


**7.6. Proof of Proposition 20: test functions.**

> *It is enough to find k+3 test functions h_0,…,h_{k+2}, numbers M_j ≥ e^{−Λ²} and σ ∈ {1,−1} with σ𝔔(h,h) ≥ Σ|c_j|²M_j for all h = Σc_jh_j, c_j ∈ ℂ.*                      (7.13)
> **Lemma 21 (far contributions).** Let P_h(r) = log|h'(γ(r))|−r. Then w^{1/2}|V̇_h(r)| = e^{P_h(r)}, and w^{1/2}|Ṽ_h(r)| ≤ 3Λ³sup e^{P_h}, where the supremum is over [r,t(r)], or over [t_i,r] if r ∈ E_i. For r' ∈ [r,t(r)] also w(r)^{1/2}|∫_r^{r'}dV_h| ≤ 3Λ³sup_{[r,r']}e^{P_h}.

**7.7. The choice of ζ.**

> **Lemma 22.** All ζ ∈ 𝒜 except for a set of area ≤ ¼|𝒜| have the following properties. Let 𝒩 = 𝒩(ζ) = {r ∈ [0,r_2] : J_ζ(r) ≥ Ψ(ζ)−K}.
> (Z1) |u(r)−u(r')| ≤ w_0 := K^{10}Λ^{−1/2} for r, r' ∈ 𝒩.   (Z2) |Re(ζe_a(t))|, |Im(ζe_a(t))| ≥ φ_1|ζ| for all stops t ∈ (0,r_a) and for t = r_a.
> (Z3) For every i ≤ k+1: either J_ζ(t_i^♯) < Ψ(ζ)−D_1, or J_ζ(r) ≤ Ψ(ζ)+D_1−½νΛ|u(r)−u(t_i^♯)| for all r ∈ [0,r_2].
> (Z4) There is no leg time r ∈ 𝒩 with |y(r)−1| ≤ 2φ_1.
> **Lemma 23 (near a stop).** Let t be a stop in (0,r_a), or t = r_a. Put q = γ(t), x_c = x(t) ≤ 2η, e_a = e_a(t), e_b = κ_tie_a (κ_t = 1 if t = r_a), λ' = |F(q)|−1, λ = |F(q)|+1, and let 0 < ϖ ≤ K^{−20}. Write X = X_ae_a+X_be_b on γ.
> (a) Let r_0 < t, γ([r_0,t]) ⊂ D(q,ϖ), [r_0,t] in the slow interval of t, and q−γ(r) = Ae_a+Be_b. For r_0 ≤ r ≤ t: X_a ≥ x/2, A ≥ 0,
>      X_a = X_a(t)+λ'A+O(K³ϖA),   |X_b| ≤ C(min(1,x_c²/A²)+K³ϖ)X_a,   |B| ≤ C(x_c+K³ϖA).
> (b) Let t be a stop, r_0 > t, γ([t,r_0]) ⊂ D(q,ϖ), [t,r_0] in the slow interval, and γ(r)−q = Ae_a+Be_b. For t ≤ r ≤ r_0: X_b ≥ x/2, B ≥ 0,
>      X_b = X_b(t)+λB+O(K³ϖB),   |X_a| ≤ C(x_c+K³ϖX_b),   |A| ≤ C(x_c log(2+B/x_c)+K³ϖB).

**7.8. Type A.**

> **Lemma 24.** Let ζ be generic, of type A. No time of 𝒩 belongs to an exit phase E_i or is a constraint time. Every r ∈ 𝒩 has one of the following properties:
> (hf) |y(r)| ≥ Y_0/10, |Re y(r)| ≤ 6K²|y(r)|^{1/2};
> (sl) |y(r)| < Y_0/10, r is a leg time, |1−c_R(r)|+|c_I(r)| ≤ ε_A, |Re y(r)−1| ≤ φ_1/2, |Im y(r)| ≥ φ_1.
> Im y has the same sign σ(ζ) at all points of 𝒩.

**7.9. Type B.**

