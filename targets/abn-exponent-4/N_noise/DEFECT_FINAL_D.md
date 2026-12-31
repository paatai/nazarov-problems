Curated by Paata Ivanisvili

**Corrected copy (integrator, 30 December 2026).** The text that was audited is `audited/DEFECT_FINAL_D.md` (md5 bce84d027f81f66b8b42684adab286c7). Two missing steps in the proof of Theorem 1δ (D1, D2) and one remark (D3) of the hostile audit D2 are carried out and marked [FIX D2-...]. No statement is changed. [B] is `../D_bound/BOUND_FINAL_D.md`, one_set.md is in `../O_one_set/`. See `../AUDIT.md`.

# N131: universal bounds that see the defect of the partner (addendum to BOUND_FINAL_D.md, line D)

**Status.** 30 December 2026. Complete proofs, no computer. Lemma 8δ is self-contained (it uses only the elementary facts on the comb map in Section 0). Theorem 1δ is Theorem 1 of `BOUND_FINAL_D.md` ("[B]") with Lemma 8 of [B] replaced by Lemma 8δ; only the two places of the proof that change are written.

## 0. Definitions

S is a finite union of disjoint bounded closed intervals of positive length, |S| its measure. u_S is the function that is harmonic in ℂ∖(ℝ∖int S), 0 on ℝ∖int S, positive on int S, u_S(z) = |Im z|+O(1). m(S) = max_ℝu_S ≤ ½|S|, **d(S) = 1−2m(S)/|S| ∈ [0,1)** (the *defect*; d(S) = 0 for an interval). θ_S = v+iu_S is holomorphic in ℂ_+, X_S = θ_S′. On ℝ∖S X_S is real and > 1; on the interior of S X_S is imaginary; at the end points X_S = O(|x−e|^{−1/2}); Re X_S > 0 in ℂ_+, and X_S(z) = 1+O(|z|^{−2}) at ∞ ([B], Section 3).
*Comb map.* θ_S maps ℂ_+ conformally onto ℂ_+ without the vertical slits [v_j,v_j+iM_j], one for each component S_j of S, M_j = max_{S_j}u_S; S_j is mapped to the two sides of the j-th slit, ℝ∖S one-to-one to ℝ without the points v_j. We add a real constant such that θ_S(z) = z+O(1/z).

For 0 ≤ δ < 1 and c > 1 let m = ½(1−δ), f(w) = |w|(w²−m²)^{−1/2} (|w| > m), α(c) = (2/π)arccos(1/c),
  w_c = mc(c²−1)^{−1/2} (so f(w_c) = c), ρ(w) = (2/π)arccos(f(w)/c) for |w| ≥ w_c (increasing in |w| from 0 to α(c)),
  **μ_δ(c) = 2w_1, where w_1 ≥ w_c is defined by 2∫_{w_c}^{w_1}ρ(w)dw = δ;** μ_1(c) = 1/α(c).

## 1. Lemma 8δ

**Lemma 8δ.** (a) *Let |S| = 1, δ = d(S). Then |S|+|{x ∈ ℝ∖S : X_S(x) ≥ c}| ≤ μ_δ(c) for every c > 1.*
(b) *μ_δ(c) is continuous in (δ,c), decreasing in c, increasing in δ; μ_0(c) = c(c²−1)^{−1/2}, and μ_δ(c) → 1/α(c) for δ → 1, μ_δ(c) → 1 for c → ∞.*
So for all S with d(S) ≤ δ the measure in (a) is ≤ μ_δ(c)|S|. There is equality in (a) if S is an interval (δ = 0).

*Proof of (a).* Fix c.
*Step 1 (unfolding the longest slit).* After a translation the highest slit is [0,im], m = m(S) = ½(1−δ); let S_1 be its component. Let φ(z) = (θ_S(z)²+m²)^{1/2}, the branch with φ(z) = z+O(1/z). θ ↦ (θ²+m²)^{1/2} maps ℂ_+∖[0,im] conformally onto ℂ_+; so φ : ℂ_+ → ℂ_+ is holomorphic and injective, φ maps S_1 onto [−m,m], it is real and increasing on ℝ∖S with |φ| > m there, and it maps the other components S_j into curves in ℂ_+∪ℝ, whose end points are the points b_j = φ(end points of S_j) ∈ ℝ (one point for every j ≥ 2, |b_j| > m). By Herglotz' theorem φ(z) = z−∫dν(t)/(z−t), ν = π^{−1}Im φ dt ≥ 0, carried by S′ = ∪_{j≥2}S_j; so φ′ ≥ 1 on ℝ∖S′.
From θ_S = (φ²−m²)^{1/2} we get
 (1) X_S = Θ(φ)φ′, Θ(w) = w(w²−m²)^{−1/2}; X_S = f(φ)φ′ on ℝ∖S.
φ maps ℝ∖S′ increasingly onto ℝ∖{b_j}, and φ(±R) = ±R+O(1/R). So ∫_{ℝ∖S′}(φ′−1)dx = |S′|. On S_1 the same integral is 2m−|S_1|. Hence
 (2) ∫_{ℝ∖S}(φ′−1)dx = |S′|+|S_1|−2m = 1−2m = δ.
*Step 2 (three mean values).* Let a(ζ) = (2/π)Re arccos ζ for Re ζ ≥ 0: harmonic in {Re ζ > 0}∖[1,∞), 0 ≤ a ≤ 1, a = 1 on the imaginary axis, a = 0 on [1,∞); so a is subharmonic in {Re ζ > 0}. Put α = α(c) = a(1/c),
  U(z) = a(X_S(z)/c), H(w) = a(Θ(w)/c), V(z) = H(φ(z)), z, w ∈ ℂ_+.
U is subharmonic. Θ(w)² = (1−m²w^{−2})^{−1} is real and > 1 only for real w; and Re Θ > 0 in ℂ_+; so Θ(w) ∉ [1,∞) for w ∈ ℂ_+, and H and V are harmonic. All three functions are between 0 and 1, continuous up to ℝ except at finitely many points, and equal to α+O(|z|^{−2}) at ∞. The Poisson formula at iy, multiplied by πy, y → ∞, gives
 (3) ∫_ℝ(U−α)dx ≥ 0, ∫_ℝ(V−α)dx = 0, ∫_ℝ(H−α)dw = 0.
Boundary values: H = 1 on (−m,m), H = ρ on |w| > m, where we put ρ(w) = 0 for m < |w| < w_c. On S_1: U = V = 1. On S′: U = 1, 0 ≤ V ≤ 1. On ℝ∖S: V = ρ(φ), U = a(min{1,f(φ)φ′/c}) by (1). The difference of the first two relations in (3) is therefore
 (4) ∫_{ℝ∖S}[ρ(φ)−U]dx ≤ ∫_{S′}(1−V)dx.
We compute the right side. The second relation in (3) says ∫_{S′}(1−V)dx = (1−α)(|S_1|+|S′|)+∫_{ℝ∖S}(ρ(φ)−α)dx. The third one says 2m(1−α)+∫_{|w|>m}(ρ−α)dw = 0, and with w = φ(x) ∫_{|w|>m}(ρ−α)dw = ∫_{ℝ∖S}(ρ(φ)−α)φ′dx. Subtract and use (2):
  ∫_{S′}(1−V)dx = (1−α)(1−2m)−∫_{ℝ∖S}(ρ(φ)−α)(φ′−1)dx = δ−∫_{ℝ∖S}ρ(φ)(φ′−1)dx.
So (4) becomes
 (5) ∫_{ℝ∖S}[ρ(φ)φ′−U]dx ≤ δ.
*Step 3 (bathtub).* Use the variable w = φ(x) and p(w) = 1/φ′(x) ∈ (0,1]; dx = p dw. For |w| < w_c the integrand in (5) is 0 (ρ = 0 and f(φ)φ′/c ≥ 1). For |w| > w_c put t(w) = 1 if p(w) ≤ f(w)/c, and t(w) = 1−p(w) otherwise. In the first case U = 0; in the second case U = (2/π)arccos(f(w)/(p(w)c)) ≤ ρ(w). So ρφ′−U, multiplied by p, is ≥ ρ(w)t(w), and (5) gives
 (6) ∫_{|w|>w_c}ρ(w)t(w)dw ≤ δ, 0 ≤ t ≤ 1.
The set in (a) is {p ≤ f/c}; it contains all points with m < |w| ≤ w_c. As 1 = 2m+∫_{|w|>m}(1−p)dw by (2),
  |S|+|{X_S ≥ c}| = 2m+∫_{|w|>m}(1−p)dw+∫_{m<|w|<w_c}p dw+∫_{|w|>w_c, p≤f/c}p dw = 2w_c+∫_{|w|>w_c}t dw.
ρ is even and increasing in |w|. So under the condition (6) ∫t dw is largest for the indicator function of {w_c < |w| < w_1}, and the sum is ≤ 2w_1 = μ_δ(c). ∎

*Proof of (b).* Put w = mω, R(ω) = (2/π)arccos(ω(ω²−1)^{−1/2}/c), ω_c = c(c²−1)^{−1/2}, u = 1/(2m) = 1/(1−δ) ≥ 1. Then ∫_{ω_c}^{ω_1}R dω = u−1 and μ_δ = ω_1/u. So continuity is clear. dω_1/du = 1/R(ω_1), and dμ_δ/du = u^{−2}G(u), G(u) = u/R(ω_1)−ω_1. G′(u) = −uR′(ω_1)R(ω_1)^{−3} < 0. For u → ∞: ∫_{ω_c}^∞(α−R)dω+αω_c = 1 (this is ∫(H−α) = 0 for m = 1), so αω_1 = u+o(1), α−R(ω_1) = O(ω_1^{−2}), G(u) → 0. Hence G > 0, and μ_δ increases with δ, with the limit 1/α. For fixed δ, R decreases and ω_c increases if c decreases; so ω_1 increases if c decreases. For c → ∞ ω_c → 1, R → 1 on (1,∞), so ω_1 → u and μ_δ → 1. ∎

*Values* (c = 1+2g/h; V = (1+h/g)^{1/2} is the constant that the averaged Lemma 8 of [B] gives for a short component at distance g from a long one of length h):

| g/h | V | δ = 0 | .05 | .1 | .2 | .3 | 1 |
|---|---|---|---|---|---|---|---|
| 1/3 | 2.00 | 1.25 | 1.37 | 1.43 | 1.50 | 1.56 | 1.69 |
| 1 | 1.41 | 1.06 | 1.12 | 1.15 | 1.19 | 1.21 | 1.28 |
| 2 | 1.22 | 1.02 | 1.06 | 1.07 | 1.10 | 1.11 | 1.15 |
| 5 | 1.10 | 1.004 | 1.02 | 1.03 | 1.04 | 1.05 | 1.06 |

## 2. The universal bounds for partners with small defect

Notation of [B], Section 1: Σ = K_1∪…∪K_P, hulls of lengths h_1 ≥ M = max_{i≥2}σ_i, A(τ), X(τ), g(τ), V(τ) for 0 ≤ τ < M; Δ = h_1−M. Let 0 ≤ δ < 1. We say that β is a *universal bound for K for the partners of defect ≤ δ* if A_η(Σ,S) ≤ β|S| uniformly for η ∈ K, for every finite union S with d(S) ≤ δ; admissible pairs (κ,β) for these partners are defined in the same way (A_x(S,Σ) ≤ κu_S(x)+β|S|). For y ≥ 0 and 0 ≤ τ < M put
  E_δ(y;τ) = min{∫_0^{g(τ)+M}min{y, μ_δ(1+2(a+X(τ)−g(τ))/Δ)}da, V(τ)(g(τ)+M)} (Δ = 0: μ_δ(∞) := 1),
  ζ_δ(τ) = the largest y with (g(τ)+τ)y ≤ E_δ(y;τ),
  B_δ(τ) = (1/π)·sup{e∫_0^e(E_δ(2q;τ)−2q(g(τ)+τ))q^{−1}(e²−q²)^{−1/2}dq : 0 < 2e ≤ ζ_δ(τ)}.
E_δ(·;τ) is concave, E_δ(y;τ) = (g+M)y for small y; so ζ_δ is well defined, and ζ_δ(τ) ≤ V(τ)(g(τ)+M)/(g(τ)+τ).

**Theorem 1δ.** *For all partners S with d(S) ≤ δ and all τ_* ∈ [0,M]:*
 (a) *½∫_0^{σ_i}ζ_δ(τ)dτ is a universal bound for K_i, i ≥ 2;*
 (b) *β_δ(τ_*) = ½∫_0^{τ_*}ζ_δ(τ)dτ+B_δ(τ_*) (B_δ(M) := 0) is a universal bound for K_2∪…∪K_P, and (c) (h_1−M,β_δ(τ_*)) is an admissible pair;*
 (d) *A*_+(K_i)ζ_δ(0) is a universal bound for K_i, i = 1,…,P.*
*Lemma 3 of [B] (removal) holds for these partners with the same proof (the partner is fixed there).*

*Proof.* We follow [B], Sections 4–6. Only 4.5 and the first lines of Section 5 change. ẽ_k is defined as there: s_k = g_k+M on S_{3r}, min{s_k,((1+ε)e−(X_k−g_k))^+} on ℝ∖S_{3r}, e = ½Δ(X_{S_{2r}}−1). For 0 < a < s_k the set {ẽ_k ≥ a} is contained in S_{3r}∪{x ∉ S_{2r} : X_{S_{2r}} ≥ 1+2(a+X_k−g_k)/((1+ε)Δ)}; by Lemma 8δ its measure is
  ≤ |S_{3r}∖S_{2r}|+|S_{2r}|μ_{δ_r}(1+2(a+X_k−g_k)/((1+ε)Δ)), δ_r = d(S_{2r}) → d(S) ≤ δ (r → 0) by (F4).
So for every measurable G ⊂ ℝ
 (4.9δ) ∫_Gẽ_kdx ≤ ∫_0^{s_k}min{|G|,|{ẽ_k ≥ a}|}da, and the right side is ≤ |S|E_δ(|G|/|S|;τ)+o(1), uniformly in G (τ ∈ (τ_{k−1},τ_k); ϱ → 0, then r → 0),
where the second argument of the minimum in E_δ comes from (4.9) of [B]. [μ_δ is continuous and increasing in δ by Lemma 8δ(b), and a ↦ μ_δ(1+2(a+X−g)/Δ) is integrable at 0: μ_δ(1+x) = O(x^{−1/2}).] As ∫(K_ϱ∗w̄^k−w̄^k)dx = 0 and the integrand is ≥ 0 off Z_k, (4.8) gives (γ_k−o(1))|Z_k| ≤ ∫_{Z_k}ẽ_kdx ≤ |S|E_δ(|Z_k|/|S|)+o(1), γ_k = g_k+τ_{k−1}. E_δ is concave and bounded, so limsup|Z_k| ≤ ζ_δ(τ_{k−1}+)|S|; this replaces (4.10). In Section 5, (5.2) holds with Ψ(q) = |S|E_δ(2q/|S|;τ_*)−2qγ′ for 2q ≤ |S| and with an additional term o(1) for 2q > |S|, because |G| = 2q. [FIX D2-D1: With the weight q^{−1} an error o(1) near q = 0 would not be integrable. For 2q ≤ |S| we have ∫_G(ẽ−γ′)dx ≤ 2q(s_k−γ′) = |S|E_δ(2q/|S|;τ_*)−2qγ′ without error, because ẽ ≤ s_k = g(τ_*)+M and E_δ(y;τ_*) = (g(τ_*)+M)y for y ≤ 1 (μ_δ ≥ 1, V ≥ 1). For 2q > |S| (4.9δ) gives |S|E_δ(2q/|S|;τ_*)−2qγ′+o(1), uniformly in q, and there the weight q^{−1} is ≤ 2/|S|. So the error in B_δ is o(1), uniformly for ϱ_1 ≤ e ≤ e_max.] So (5.3) gives max w̄ ≤ πt(B_δ(τ_*)|S|+o(1)), with 2e = |Z| ≤ (ζ_δ(τ_*)+o(1))|S|. The rest of Section 5 (from w̄* to max w̄) and Section 6 are unchanged. [FIX D2-D2: Lemma 5 of [B] requires the bounds also for S+[−h,h], Σ+[−h,h]. By (F4) d(S+[−h,h]) → d(S) ≤ δ; so they hold with max{δ,d(S+[−h,h])} → δ in the place of δ. The numbers ζ_δ(τ), B_δ(τ) are continuous in δ and in the lengths and distances: E_δ(y;τ) is continuous, uniformly in y (dominated convergence, μ_δ ≤ μ_1), it is concave in y, and E_δ(y;τ)−(g+τ)y has a negative slope at y = ζ_δ(τ). On every interval on which A(τ) is constant ζ_δ is continuous and nonincreasing, so the sums converge to the integral in (a).] ∎

*Remarks.* (1) If M → 0 (a short component at distance g from K_1), then ζ_δ(0) → μ_δ(1+2g/h_1): the bound is ½σμ_δ(1+2g/h_1). For δ = 1 this is Theorem 19 of `../energy/one_set.md`. (2) For long pieces the source M|S| dominates, and the gain is small (M = .43, g = ⅓, h_1 = 1: 2β/M = 1.538 for Corollary 2 of [B], and 1.38, 1.48, 1.51, 1.54 for δ = 0, .05, .1, 1).

## 3. How it is used

**Lemma 9 (only partners with small defect matter).** *Let |T| = 1, 0 ≤ δ < 1, and let (κ,β) be an admissible pair of T (for all partners) with κ(1−δ)+2β ≤ 1. If A(S,T) ≤ ½|S| for all S with d(S) ≤ δ, then this holds for all S.* *Proof.* If d(S) > δ, then A(S,T) ≤ κm(S)+β|S| = |S|(½κ(1−d(S))+β) ≤ ½|S|. ∎
[FIX D2-D3, the iteration: With δ_{n+1} = 1−(1−2β_n)/κ_n all partners with δ_{n+1} ≤ d(S) ≤ δ_n are settled. If δ_n ↓ h_* and κ_n is bounded, a partner with d(S) = h_* satisfies A(S,T) ≤ |S|(½κ_n(1−h_*)+β_n) = |S|(½+½κ_n(δ_{n+1}−h_*)) → ½|S|; so only d(S) < h_* remains.] The step can be iterated: with bounds for the partners of defect ≤ δ one gets a new admissible pair and a smaller δ. So with h_*(T) = the limit of these numbers, only partners with d(S) < h_*(T) have to be treated, and all tests ((W), (J), (F), clusters) may use the bounds of Theorem 1δ with δ = h_*(T).
