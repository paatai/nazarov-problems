# Constructor E (fifth pass) — uncentered-maximal-dimension (N029): fixed λ ∈ (0,1), p ≥ 1 + λ

Status (2026-12-10, final save; numerics in §7 done): target not reached (neither a dimension-free bound for all p nor a decaying family).
Proved: structural upper bounds for cubes (the gain at fixed λ < 1 is exponentially small in p, in every dimension), growth of all
natural ball families for fixed λ (so route (B) through the centred fixed points is closed), an exact obstruction showing that the
fourth-pass mechanism cannot be repaired by any per-level argument, a reduction of the missing two-level gain inequality to
its "steep" levels, and a conditional dimension-free range p ≤ 1 + λ/(8C(1−λ²)) from an outside-mass lemma (OM_C) for the
λ-transport, which is proved on ℝ and for the cube in every dimension.

## 0. Summary

Notation as in the paper: K centrally symmetric convex body, ‖·‖ = ‖·‖_K, 𝒦 = {c + rK}, λS = c + λrK for S = c + rK,
M_λ f(x) = sup{⟨|f|⟩_S : S ∈ 𝒦, x ∈ λS}, R^λ_p(f) = ‖M_λ f‖_p^p/‖f‖_p^p, c_K(n,p,λ) = inf_f R^λ_p(f) = (1 + ε*_K(n,p,λ))^p,
γ = γ_n(λ) = ∫₀¹ λnu^{n−1}/(λ+u) du > λ/(1+λ). For f ≥ 0: E_t = {f > t}, m(t) = |E_t|, Φ(t) = ∫(f − t)₊, U_t = {M_λ f > t},
D(t) = |U_t ∖ E_t|, J = ∫₀^∞ t^{p−2}Φ(t) dt = ‖f‖_p^p/(p(p−1)).

1. **Proposition E1 (cubes: monotone in n, exponentially small in p)** [proved]. For every λ ∈ [0,1], n ≥ 1, p > 1:
   c_cube(n+1,p,λ) ≤ c_cube(n,p,λ) ≤ c_cube(1,p,λ) ≤ R^λ_p(1_{[0,1]}) = 1 + 2((1+λ)/2)^p/(p−1).
   Hence ε*_cube(n,p,λ) ≤ 2((1+λ)/2)^p/(p(p−1)) in every dimension, ε*_cube(n,p,λ) converges as n → ∞, and for cube indicators
   1 + γ_n(λ)^p/(p−1) ≤ inf_E R^λ_p(1_E) ≤ 1 + 2((1+λ)/2)^p/(p−1). **For fixed λ < 1 every dimension-free lower bound for cubes must
   decay exponentially in p**, whereas for λ = 1 the verified bound is 1/(1 + 64A₀²(p−1)²). So no argument giving a gain polynomial in
   1/p (in particular no small modification of the fourth pass) can work for λ < 1.
2. **Proposition E2 (balls: every natural family grows for fixed λ)** [proved]. For the Euclidean ball and every λ ∈ (0,1]:
   (a) f = φ(|x|), φ ≥ 0 non-increasing: M_λ f(x) ≥ ½ f(x/√(1+λ²)), so R^λ_p(f) ≥ 2^{−p}(1+λ²)^{n/2};
   (b) slabs f_R = 1_{[0,1]}(x₁)1_{|x'|≤R}: liminf_{R→∞} R^λ_p(f_R) ≥ 2^{−p} λ √((n+2)/2);
   (c) the centred fixed points f_n = min(1, |x|^{2−n}) are radial non-increasing, so R^λ_p(f_n) ≥ 2^{−p}(1+λ²)^{n/2} → ∞ for every
   fixed λ > 0 and p > n/(n−2). **Route (B) through the centred fixed points and Theorem G(b) is closed**: ϑ_n(λ) ≥ (1+λ)^{n−2} is
   informative only for λ = O(1/n).
3. **Proposition E3 (no gain near the top; the per-level route fails)** [proved]. K = [−1,1]ⁿ, Q = [−1,1]ⁿ, f = 1_Q: M_λ f ≤ (1+λ)/2 off Q
   and M_λ f = 1 on int Q. So for every t ∈ [(1+λ)/2, 1), D(t) = 0 although Φ(t) = (1 − t)|Q| > 0: the per-level gain inequality
   t D(t) ≥ cΦ(t) is false for every c > 0, in every dimension, and the levels with D(t) > 0 carry at most p((1+λ)/2)^{p−1}·J of J.
   So Lemma D3 (good levels carry J/2) and with it the fourth-pass proof cannot hold for λ < 1 and large p; any proof must compare a
   level t of f with a lower level θt of M_λ f, θ ≤ (1+λ)/2. [failed]: the repair routes "shrink / re-centre the bodies", "bodies
   whose λ-cores touch ∂U from inside", "control the outside mass of the transport by the level-set structure" (Remark E4).
4. **Proposition E5 (what the λ-transport proves)** [proved; the hypothesis is on f]. If the outside part of the λ-transport satisfies
   B(t) := ∫_{ℝⁿ∖U_t}(t − f)ρ_t ≤ βt|U_t| for a.e. t with β ≤ γ/(8(p−1)), then R^λ_p(f) ≥ 1 + γ²/(γ² + 32(p−1)²A_K²). By E3 the
   hypothesis fails at the top levels of cube indicators once p − 1 > 1/(4(1−λ)); it isolates the quantity a repair must control.
5. **Proposition E6 (distribution-only arguments fail)** [proved]. For q ≥ 1/(1−γ) and f = min(1, ‖x‖^{−n/q}) ∈ L^p (p > q), the
   level-set inequalities γ∫_{U_s} f ≤ s|U_s| (thm:lsK) at all levels s > 0, together with E_s ⊂ U_s, are satisfied by the choice
   U_s = E_s (D ≡ 0): these inequalities alone imply no gain. So for p > 1/(1−γ) a proof needs input beyond the level-set inequality.
6. **Proposition E7 (the two-level gain inequality at non-steep levels)** [proved]. For 0 < θ < γ and t > 0:
   if m(θt) ≤ (γ/θ)m(t) then θt·D(θt) ≥ γΦ(t). With the implication (Lemma E8, [proved]) "(M2_θ) at all levels ⟹
   R^λ_p(f) ≥ 1 + cθ^{p−1}/(p−1) for every p", this reduces the target to the **steep levels** m(θt) > (γ/θ)m(t).
7. **Missing lemma (ML_θ)** [open] (§6): there are θ ∈ (0,1) and c > 0 depending only on λ such that θt·|{M_λ f > θt} ∖ {f > θt}|
   ≥ c∫(f − t)₊ for all n, K, f and all steep levels t. Evidence for: indicators (all K, n), radial ball functions (E2), the
   one-dimensional case (positive centred bounds); E1 forces θ ≤ (1+λ)/2. Evidence against: none found. Caveat: for continuous f in
   high dimension almost all levels are steep, so (ML_θ) is essentially the target restated per level, not a small lemma. Why it is hard: at steep
   levels (power tails) the gain is a first-order drift effect (the choice of direction of the shifted body), which no family of
   bodies centred at the transport variable can see (E3, E6).
7a. **Smallest concrete missing lemma (OM_C)** [open] (§6.1): ∫_{ℝⁿ∖U}ρ_{U,K,λ} ≤ C(1−λ)|U| for all n, K, open U of finite measure
   (a purely geometric statement about the λ-transport, no f). **Proposition E9**: (a) [proved] (OM_1) holds on ℝ, with the exact
   constant 1 − λ + λlog(2λ/(1+λ)) for intervals; (b) [proved] for U = K = cube, in every dimension, the outside mass is between
   ½(1−λ)|U| and (3/2)(1−λ)|U| (exact formula, limit (1−λ)/(1+λ)|U|), so the factor 1 − λ is necessary and the flat-facet worst case
   of E3 satisfies (OM_{3/2}); (c) [conditional on
   (OM_C)] c_K(n,p,λ) ≥ 1 + λ²/(λ² + 32(1+λ)²(p−1)²A₀²) for 1 < p ≤ 1 + λ/(8C(1−λ²)): dimension-free, and a range of p larger than
   p < 1 + λ when 1 − λ² < 1/(8C).
8. [numerical] §7: brute-force confirmation of the one-dimensional formula M_λ1_{[0,1]}(x) = (1+λ)/(2x) and of R^λ_p(1_{[0,1]}) (E1(b)),
   of the bound M_λ1_Q ≤ (1+λ)/2 off Q for n ≤ 10 (E3; sharp), of the exponential decay in n of the ball cap fraction, and of E9
   (r(λ) by quadrature; cube outside mass → (1−λ)/(1+λ) by Monte Carlo up to n = 200) (`code_E/`).

## 1. Preliminaries

Facts used from the paper (version 4, verified): lem:density (for every λ, |M_λ f − M_λ g| ≤ M_λ|f − g| ≤ M_1|f − g|, so c_K(n,p,λ) is
the infimum over bounded compactly supported f and over f ∈ C_c^+), lem:transport and thm:coverage for every λ ∈ (0,1]
(ρ_t = ρ_{U_t,K,λ}(y) = ∫_{U_t} 1_{S_λ(c)}(y)|S_λ(c)|^{−1} dc, S_λ(c) = c + λ^{−1}δ_t(c)K, ∫gρ_t = ∫_{U_t}⟨g⟩_{S_λ(c)}dc,
ρ_t ≥ γ on U_t), thm:lsK (∫_{U_t} f ≤ t|U_t|/γ), the proof of Theorem A (cap estimates for M_1), lem:L2cov (its proof uses only that
S(c) is centred at c, so it holds verbatim for S_λ(c): ∫ρ_t² ≤ A_K²|U_t|, ∫(ρ_t − Λ)₊ ≤ A_K²|U_t|/Λ), lem:levels.

**Lemma E0 (cores)** [proved]. For S = c + rK, λ ∈ [0,1], x ∈ ℝⁿ: x ∈ λS ⟺ x + (1−λ)rK ⊂ S.
*Proof.* (⇒) If ‖x − c‖ ≤ λr and w ∈ K, then ‖x + (1−λ)rw − c‖ ≤ λr + (1−λ)r = r. (⇐) With h_K(u) = max_{w∈K}⟨w,u⟩, the inclusion
gives ⟨x − c, u⟩ + (1−λ)r h_K(u) ≤ r h_K(u) for every u, i.e. ⟨x − c, u⟩ ≤ λr h_K(u) for every u, so x − c ∈ λrK (K is closed and
convex; for λ = 0 this says x = c). ∎
So M_λ f(x) is the supremum of ⟨f⟩_S over the bodies S that contain the body x + (1−λ)r(S)K centred at x. Consequently, at level t the
bodies whose average is forced to be ≤ t by M_λ f ≤ t on ℝⁿ ∖ U_t are those containing x + (1−λ)r(S)K for some x ∉ U_t; for λ < 1
they contain a neighbourhood of a point of ℝⁿ ∖ U_t.

## 2. Cubes: monotonicity in n and exponential decay in p

**Proposition E1** [proved]. Let K = [−1,1]ⁿ (axis-parallel cubes), λ ∈ [0,1], p > 1. Then
(a) c_cube(n+1,p,λ) ≤ c_cube(n,p,λ) for every n ≥ 1;
(b) on ℝ, M_λ 1_{[0,1]} = 1 on (0,1) and M_λ 1_{[0,1]}(x) = (1+λ)/(2x) for x ≥ 1, = (1+λ)/(2(1−x)) for x ≤ 0; hence
    R^λ_p(1_{[0,1]}) = 1 + 2((1+λ)/2)^p/(p−1);
(c) consequently, for every n: c_cube(n,p,λ) ≤ 1 + 2((1+λ)/2)^p/(p−1), ε*_cube(n,p,λ) ≤ 2((1+λ)/2)^p/(p(p−1)), and the infimum of
    R^λ_p over indicators of sets of finite positive measure in ℝⁿ is at most 1 + 2((1+λ)/2)^p/(p−1).

*Proof.* (a) We follow the proof of Theorem A of the paper (Section sec:cubes) and indicate the only change. Let f be bounded, f ≠ 0,
supp f ⊂ [−1,1]ⁿ, and F_T(x,y) = f(x)1_{[0,T]}(y) on ℝⁿ × ℝ, ‖F_T‖_p^p = T‖f‖_p^p. A cube of ℝ^{n+1} is S = Q × I with Q a cube of ℝⁿ
and I an interval of the same half-side r, and since the norm is ℓ^∞, λS = λQ × λI (product of the cores). If (x,y) ∈ λS, then
x ∈ λQ, and ⟨F_T⟩_S = ⟨f⟩_Q·|I ∩ [0,T]|/|I| ≤ ⟨f⟩_Q ≤ M_λ^{(n)}f(x). Hence M_λF_T(x,y) ≤ M_λ^{(n)}f(x) for all (x,y), and
∫_{ℝⁿ×[0,T]}(M_λF_T)^p ≤ T‖M_λ^{(n)}f‖_p^p. On the caps ℝⁿ × (ℝ ∖ [0,T]) we use M_λF_T ≤ M_1F_T (λS ⊂ S) and the paper's estimate
∫_{caps}(M_1F_T)^p = O(1 + log T + T^{n+1−np}) = o(T). So R^λ_p(F_T) ≤ R^{λ,(n)}_p(f) + o(1) as T → ∞, i.e.
c_cube(n+1,p,λ) ≤ R^{λ,(n)}_p(f). Taking the infimum over f (lem:density, and the invariance of R^λ_p under translations and dilations)
gives (a). If f = 1_E then F_T = 1_{E×[0,T]} is again an indicator, which gives the statement on indicators in (c).
(b) Let f = 1_{[0,1]}. For x ∈ (0,1) the interval [x − r, x + r] ⊂ [0,1] (r small) has x ∈ λS and average 1, and M_λ f ≤ 1.
Let x ≥ 1 and S = [c − r, c + r] with |x − c| ≤ λr. Then c + r ≥ x + (1−λ)r ≥ 1, so S ∩ [0,1] ⊂ [max(0, c − r), 1], and c ≥ x − λr gives
|S ∩ [0,1]| ≤ min{1, 1 − x + (1+λ)r}₊. If r ≤ x/(1+λ), then ⟨f⟩_S ≤ (1+λ)/2 − (x − 1)/(2r) ≤ (1+λ)/2 − (x − 1)(1+λ)/(2x) = (1+λ)/(2x)
(the middle expression increases with r); if r > x/(1+λ), then ⟨f⟩_S ≤ 1/(2r) < (1+λ)/(2x). Equality: r = x/(1+λ), c = x − λr = r,
S = [0, 2x/(1+λ)] ⊃ [0,1], ⟨f⟩_S = (1+λ)/(2x), and |x − c| = λr. So M_λ f(x) = (1+λ)/(2x) for x ≥ 1; x ≤ 0 follows by the reflection
y ↦ 1 − y. Then ‖M_λ f‖_p^p = 1 + 2∫₁^∞((1+λ)/(2x))^p dx = 1 + 2((1+λ)/2)^p/(p−1), and ‖f‖_p^p = 1.
(c) By (a) and induction, c_cube(n,p,λ) ≤ c_cube(1,p,λ) ≤ R^λ_p(1_{[0,1]}). Then (1 + ε*)^p ≤ 1 + x with x = 2((1+λ)/2)^p/(p−1) gives
ε* ≤ (1+x)^{1/p} − 1 ≤ x/p. ∎

Remarks. (i) At λ = 1 this is the value (p+1)/(p−1) of the slab in the paper; at λ = 0 it gives the centred cube operator
c_cube(n,p,0) ≤ 1 + 2^{1−p}/(p−1) in every dimension.
(ii) With Theorem DF(d) (|{M_λ1_E > t}| ≥ γ|E|/t): for cubes and every n, 1 + γ_n(λ)^p/(p−1) ≤ inf_E R^λ_p(1_E) ≤ 1 + 2((1+λ)/2)^p/(p−1),
so the restricted (indicator) gain lies between (λ/(1+λ))^p/(p−1) and 2((1+λ)/2)^p/(p−1), uniformly in n: exponential in p, with
rates in [λ/(1+λ), (1+λ)/2] that we do not identify.
(iii) For λ = 1 the verified bound is c_K − 1 ≥ 1/(1 + 64A₀²(p−1)²) (Corollary D5), polynomial in 1/p. By (c), for λ < 1 the true gain
for cubes is at most 2((1+λ)/2)^p/(p−1): exponentially small. This is a structural obstruction to any extension of the fourth-pass
argument that would keep its form; a dimension-free theorem for fixed λ < 1 must produce a gain of the form ≲ θ^p with θ ≤ (1+λ)/2.
(iv) ε*_cube(n,p,λ) is non-increasing in n, so ε*_cube(∞,p,λ) := lim_n ε*_cube(n,p,λ) exists for every λ; for λ = 1 it is positive
(Theorem E of the paper); for λ ∈ [0,1) its positivity is exactly the cube case of the target.

## 3. Balls: natural families grow for every fixed λ > 0

**Proposition E2** [proved]. Let K be the Euclidean unit ball and λ ∈ (0,1].
(a) If f(x) = φ(|x|) with φ ≥ 0 non-increasing, then M_λ f(x) ≥ ½ f(x/√(1+λ²)) for x ≠ 0; hence R^λ_p(f) ≥ 2^{−p}(1+λ²)^{n/2}
    whenever 0 ≠ f ∈ L^p.
(b) For f_R(x) = 1_{[0,1]}(x₁)1_{\{|x'|≤R\}}, R^λ_p(f_R) ≥ 2^{−p} λ √((n+2)/2) (1 − r₀/R)^{n−1}, r₀ = ½√((n+2)/2).
(c) For n ≥ 3 and p > n/(n−2), the centred fixed points f_n = min(1, |x|^{2−n}) satisfy R^λ_p(f_n) ≥ 2^{−p}(1+λ²)^{n/2}.

*Proof.* (a) Let x ≠ 0, c = x/(1+λ²), r = λ|x|/(1+λ²) and B = B(c, r). Then |x − c| = λ²|x|/(1+λ²) = λr, so x ∈ λB. For y ∈ B with
c·(y − c) ≤ 0 (a half of B, since c ≠ 0), |y|² = |c|² + 2c·(y − c) + |y − c|² ≤ |c|² + r² = |x|²/(1+λ²), so f(y) ≥ φ(|x|/√(1+λ²)).
As f ≥ 0, ⟨f⟩_B ≥ ½φ(|x|/√(1+λ²)), which is the pointwise bound. Then ‖M_λ f‖_p^p ≥ 2^{−p}∫φ(|x|/√(1+λ²))^p dx = 2^{−p}(1+λ²)^{n/2}‖f‖_p^p.
(b) As in the proof of Theorem G(b) of the paper: if Z is the first coordinate of a uniform point of the unit ball, E Z² = 1/(n+2),
and Chebyshev gives P(|Z| ≤ 1/(2r₀)) ≥ 1 − 4r₀²/(n+2) = ½; so the ball B((½, x'), r₀) has at least half of its volume in the slab
{0 ≤ y₁ ≤ 1}, and it lies in {|y'| ≤ R} if |x'| ≤ R − r₀. Its λ-core B((½, x'), λr₀) contains every (x₁, x') with |x₁ − ½| ≤ λr₀. So
M_λ f_R ≥ ½ on a set of measure 2λr₀ ω_{n−1}(R − r₀)^{n−1}, while ‖f_R‖_p^p = ω_{n−1}R^{n−1}.
(c) f_n is radial and non-increasing, and f_n ∈ L^p exactly for p > n/(n−2); apply (a). ∎

Consequences. (1) For every fixed λ ∈ (0,1] and p > 1, R^λ_p(f_n) → ∞ exponentially: the superharmonic fixed points of M_0 are far from
extremal for M_λ once λ is fixed and n grows. The pointwise constant of Theorem G(b), ϑ_n(λ) ≥ (1+λ)^{n−2}, then gives only
ε*_ball(n,p,λ) ≤ ϑ_n(λ) − 1, which is useless unless λ = O(1/n); so Theorem G(b) is a statement about λ ≲ 1/n. (2) Every tested
family of balls (radial, slabs, fixed points) has ratio → ∞, as for λ = 1 (Conjecture conj:ball). A decaying family for balls, as
asked in route (B), would have to be neither radial nor slab-like. We conjecture (no proof) c_ball(n,p,λ) → ∞ for every fixed λ > 0.

## 4. The obstruction: no gain at the top levels

**Proposition E3** [proved]. Let K = [−1,1]ⁿ, λ ∈ [0,1), Q = [−1,1]ⁿ and f = 1_Q. Then M_λ f(x) ≤ (1+λ)/2 for every x ∉ Q, and
M_λ f = 1 on int Q. Consequently, for every t ∈ [(1+λ)/2, 1): U_t = int Q, D(t) = 0 and Φ(t) = (1 − t)|Q| > 0. Moreover
∫_{\{t : D(t) > 0\}} t^{p−2}Φ(t) dt ≤ p((1+λ)/2)^{p−1} J.

*Proof.* Let x ∉ Q, say x_i > 1 for some i (the case x_i < −1 is symmetric), and let S = c + r[−1,1]ⁿ with x ∈ λS. Then |x_i − c_i| ≤ λr,
so c_i − r ≥ x_i − (1+λ)r > 1 − (1+λ)r, and the fraction of S in Q is at most that of [c_i − r, c_i + r] in [−1,1], which is at most
(1 − (c_i − r))/(2r) < (1 + λ)r/(2r) = (1+λ)/2. So M_λ f(x) ≤ (1+λ)/2. On int Q small cubes centred at x give 1. Since |∂Q| = 0,
for (1+λ)/2 ≤ t < 1 we get U_t = int Q = E_t up to null sets. Finally J = |Q|∫₀¹t^{p−2}(1−t)dt and the levels with D > 0 lie in
(0, (1+λ)/2), so ∫_{\{D>0\}} t^{p−2}Φ(t) dt ≤ |Q|∫₀^{(1+λ)/2} t^{p−2} dt = |Q|((1+λ)/2)^{p−1}/(p−1) = p((1+λ)/2)^{p−1} J,
because J = |Q|/(p(p−1)). ∎

General bodies. The same argument gives, for every K and every x ∉ K, M_λ1_K(x) ≤ 1 − τ_K(u, λ), where u is the normal of a
hyperplane {⟨y,u⟩ = h_K(u)} separating x from K and τ_K(u,λ) = |{w ∈ K : ⟨w,u⟩ ≥ λh_K(u)}|/|K| (if x ∈ λS, S = c + rK, then
⟨c,u⟩ > h_K(u) − λrh_K(u), and S ∖ K ⊃ c + r{w ∈ K : ⟨w,u⟩ ≥ λh_K(u)}). The marginal of the uniform measure on K in direction u is
symmetric and unimodal (Brunn), so τ_K(u,λ) ≤ (1−λ)/2, with equality for the cube and u = ±e_i. For the ball,
τ_B(λ) = ½I_{1−λ²}((n+1)/2, ½) is exponentially small in n (§7(C)), so this upper bound becomes trivial: the obstruction E3 is a
statement about bodies with flat facets (cube-like). For balls E2(a) gives a large gain at the levels t < ½ (whether the levels
t ∈ (½, 1) of 1_B also gain is not proved here).

**Remark E4 (the repair routes)** [proved where stated]. Let U = U_t and c ∈ U.
(1) *Bodies inside Ū.* A body S ⊂ Ū with λS ∩ (ℝⁿ∖U) ≠ ∅ must contain a neighbourhood of a point of ∂U (Lemma E0, λ < 1), so
it exists only where U has interior boundary points (int Ū ∖ U ≠ ∅); for f = 1_Q and t > (1+λ)/2 there are none. Shrinking S_λ(c) into
Ū destroys ⟨f⟩_S ≤ t: for f = 1_Q, the bodies inside Q have average 1 > t. [failed]
(2) *Centred bodies whose λ-cores touch ∂U from inside.* A body centred at c has λ-core c + λrK ⊄ U iff λr ≥ δ(c); so the admissible
centred bodies are exactly c + rK with r ≥ δ(c)/λ, the smallest being S_λ(c), which is the fourth-pass choice. No other centred
family exists. [failed as a repair; it is the only centred choice]
(3) *Controlling the outside mass.* In the transport inequality ∫(f − t)ρ_t ≤ 0 the outside part is B(t) = ∫_{ℝⁿ∖U}(t − f)ρ_t ≥ 0. For
f = 1_Q and t ∈ ((1+λ)/2, 1), every admissible family (centred or not) leaves D(t) = 0 by E3, so B(t) absorbs the whole gain term
γΦ(t) at these levels, and these levels carry all but a fraction p((1+λ)/2)^{p−1} of J. So no bound of B(t) by the level-set structure
at the same level can exist, and the fourth-pass combination of levels (lem:levels with half of J) is impossible. [failed]
(4) *Level-set inequality for small excess.* See Proposition E6: the level-set inequality at all levels sees no gain on power tails.
[failed for p > 1/(1−γ)]

**Proposition E5 (what the λ-transport does prove)** [proved; the hypothesis is a property of f]. Let λ ∈ (0,1], γ = γ_n(λ),
A = A_K, p > 1, f ∈ C_c^+, f ≠ 0, and assume that for almost every t ∈ (0, max f)
  B(t) := ∫_{ℝⁿ∖U_t}(t − f)ρ_t ≤ β t |U_t|,  with β ≤ γ/(8(p−1)).
Then ‖M_λ f‖_p^p ≥ (1 + γ²/(γ² + 32(p−1)²A²))‖f‖_p^p.
*Proof.* Fix such t and write U = U_t, E = E_t, ρ = ρ_t. M_λ f is lower semicontinuous and ≥ f (f is continuous), so U is open,
E ⊂ U and f ≤ t on ℝⁿ ∖ U; U has finite measure (M_λ ≤ M_1). For c ∈ U, λS_λ(c) = c + δ(c)K contains z_c ∉ U, so
⟨f⟩_{S_λ(c)} ≤ M_λ f(z_c) ≤ t, and lem:transport gives ∫fρ ≤ t∫ρ < ∞, i.e. ∫_U(f − t)ρ ≤ ∫_{ℝⁿ∖U}(t − f)ρ = B(t) (both sides finite).
Since ρ ≥ γ on U (thm:coverage) and 0 ≤ t − f ≤ t on U ∖ E: ∫_U(f − t)ρ ≥ γΦ(t) − t∫_{U∖E}ρ. With lem:L2cov (q = 2, valid for the
centred bodies S_λ(c)): ∫_{U∖E}ρ ≤ Λ D(t) + A²|U|/Λ. So, with |U| = m(t) + D(t),
  γΦ(t)/t ≤ ΛD(t) + (A²/Λ + β)(m(t) + D(t)).
Put ε = γ/(4(p−1)) and Λ = A²/(ε − β); since β ≤ ε/2, Λ ≤ 2A²/ε = 8(p−1)A²/γ and A²/Λ + β = ε. This is the inequality of
Proposition prop:gain with κ_n replaced by γ and A_K²/Λ by ε, and the first proof of thm:everyp (lem:levels with η = 1/(2(p−1)))
gives ‖M_λ f‖_p^p − ‖f‖_p^p ≥ γ‖f‖_p^p/(4(p−1)(Λ + ε)) ≥ γ‖f‖_p^p/(32(p−1)²A²/γ + γ). ∎
For λ = 1, B ≡ 0 (ρ vanishes a.e. off U), and E5 is Theorem E(a) with 16 replaced by 32. By E3 the hypothesis fails at the top levels of
cube indicators: there D(t) = 0, so ∫_{U∖E}ρ = 0 and B(t) ≥ ∫_U(f − t)ρ ≥ γΦ(t) = γ(1 − t)|Q|, while βt|U| ≤ γ|Q|/(8(p−1)) is smaller
once 1 − t > 1/(8(p−1)). A repair would have to show that
the levels where B(t) is large are compensated at lower levels; E3 shows that the compensation can be exponentially small in p.

**Proposition E6 (distribution-only arguments fail beyond p = 1/(1−γ))** [proved]. Let λ ∈ (0,1], γ = γ_n(λ), q ≥ 1/(1−γ), p > q,
and f = min(1, ‖x‖^{−n/q}). Then f ∈ L^p, and for every s > 0, γ s^{−1}∫_{E_s} f ≤ m(s). Consequently the sets V_s := E_s satisfy
all the constraints that thm:lsK and M_λ f ≥ f impose on U_s (E_s ⊂ V_s and γ∫_{V_s} f ≤ s|V_s| for every s > 0), with |V_s ∖ E_s| = 0:
no lower bound on D(s) beyond D(s) ≥ 0 follows from these inequalities.
*Proof.* ∫_{‖x‖>1}‖x‖^{−np/q} dx < ∞ iff p > q (polar coordinates for ‖·‖). For s ≥ 1, E_s = ∅. For 0 < s < 1, m(s) = |K|s^{−q} and
Φ(s) = ∫_s^1 m = |K|(s^{1−q} − 1)/(q − 1) < s m(s)/(q − 1) (q > 1 since γ > 0). So γ s^{−1}∫_{E_s}f = γ(Φ(s)/s + m(s)) < γ(1 + 1/(q−1))m(s)
= γq m(s)/(q − 1) ≤ m(s), because q ≥ 1/(1−γ) ⟺ γq/(q−1) ≤ 1. With V_s = E_s this is γ∫_{V_s}f ≤ s|V_s|. ∎
For such f the true gain is positive (for balls it is exponentially large, E2(a)); it comes from shifting the body towards the mass (a
first-order "drift" effect), which neither the level-set inequality nor a centred transport can see.

## 5. The two-level gain inequality

**Lemma E8 (two-level gain ⟹ bound for every p)** [proved]. Let θ ∈ (0,1], c > 0, and suppose that for an f ∈ L^p_+, f ≠ 0, and almost
every t > 0, θt·D(θt) ≥ cΦ(t). Then ‖M_λ f‖_p^p ≥ (1 + cθ^{p−1}/(p−1))‖f‖_p^p.
*Proof.* E_s ⊂ U_s up to a null set (M_λ f ≥ f a.e.), so ‖M_λ f‖_p^p − ‖f‖_p^p = ∫₀^∞ ps^{p−1}D(s)ds. Substitute s = θt:
= θ^p∫₀^∞ pt^{p−1}D(θt)dt ≥ θ^{p−1}c∫₀^∞pt^{p−2}Φ(t)dt = cθ^{p−1}pJ = cθ^{p−1}‖f‖_p^p/(p−1). ∎
With E1(c) this forces cθ^{p−1} ≤ 2((1+λ)/2)^p for all p (cubes), i.e. θ ≤ (1+λ)/2: the level shift θ < 1 is necessary (E3).

**Proposition E7 (non-steep levels)** [proved]. Let λ ∈ (0,1], γ = γ_n(λ), 0 < θ < γ, 0 ≤ f ∈ L^p, t > 0, and suppose
m(θt) ≤ (γ/θ)m(t) ("t is not steep"). Then θt·D(θt) ≥ γΦ(t).
*Proof.* Let s = θt. U_s has finite measure, E_t ⊂ E_s ⊂ U_s up to null sets, and thm:lsK gives γ∫_{U_s}f ≤ s|U_s|. Hence
|U_s| ≥ (γ/s)∫_{E_t}f = (γ/s)(Φ(t) + t m(t)) = γΦ(t)/(θt) + (γ/θ)m(t) ≥ γΦ(t)/(θt) + m(s), i.e. D(s) ≥ γΦ(t)/(θt). ∎
So (M2_θ) with c = γ holds at every non-steep level; with Lemma E8 restricted to the non-steep levels N_θ:
‖M_λ f‖_p^p − ‖f‖_p^p ≥ pθ^{p−1}γ∫_{N_θ}t^{p−2}Φ(t)dt. The gain is dimension-free whenever the non-steep levels carry a fixed fraction of
J; for indicators every t < 1 is non-steep (m(θt) = m(t)), which recovers Theorem DF(d) up to constants.

## 6. The missing lemma

**(ML_θ) Steep-level gain** [open]. There are θ ∈ (0, γ_∞(λ)) with γ_∞(λ) = λ/(1+λ), and c > 0, depending only on λ, such that for
every n, every symmetric convex body K ⊂ ℝⁿ, every f ∈ C_c^+ and every t > 0 with |{f > θt}| > (γ_n(λ)/θ)|{f > t}|,
  θt·|{M_λ f > θt} ∖ {f > θt}| ≥ c∫(f − t)₊.
With E7 and E8 this gives c_K(n,p,λ) ≥ 1 + min(c, γ)θ^{p−1}/(p−1) for every p > 1, n and K: the target (A) with the gain of the form
θ^p that E1 shows to be necessary.

Evidence for. (i) Indicators: no level is steep (E7 covers them; Theorem DF(d)). (ii) Balls, radial non-increasing f: E2(a) gives
M_λ f ≥ ½ f(·/√(1+λ²)), i.e. |{M_λ f > θt}| ≥ |{M_λ f > t/2}| ≥ (1+λ²)^{n/2} m(t) for θ ≤ ½, so radial functions are far from
extremal; this gives θt·D(θt) ≥ (θ/(2C))(1+λ²)^{n/2}Φ(t) at every level where m(θt) ≤ ½(1+λ²)^{n/2} m(t) and Φ(t) ≤ C t m(t)
(e.g. all levels of the power tails of E6 once θ^{−q} ≤ ½(1+λ²)^{n/2}, with C = 1/(q−1)). (iii) Power tails f = min(1, ‖x‖^{−n/q}) (all levels
steep): for cubes, a shifted small cube S = x − λr e_i + r[−1,1]ⁿ at a typical point x of a facet of the level set, r ≍ ‖x‖/n, has
⟨f⟩_S ≥ (1 + cλ²/q) f(x) (first-order drift; heuristic computation, not written out), which gives a dimension-free multiplicative
gain on the whole tail. (iv) Dimension one: the centred inequality is known for all p (Pérez Lázaro; Zbarsky), so some gain exists; the
per-level form (ML_θ) on ℝ is not known to us.
(v) Tents f = (1 − ‖x‖_∞)₊ for cubes (all levels steep in high dimension, see the caveat below): near the middle of a facet of
E_t = (1−t)Q, f is affine, f(y) = 1 − y₁, and the cube centred at x − λr e₁ of half-side r ≤ t/(1−λ) has average f(x) + λr; this
suggests that a shell of relative width ≍ λ/n around E_t lies in U_t, i.e. D(t) ≥ c(λ)m(t) ≥ c(λ)Φ(t)/(1 − t) with c(λ) independent
of n, which is (ML_θ) with θ = 1 at these levels (heuristic: a typical boundary point of a cube in high dimension is within O(1/n) of a
ridge, which forces r ≲ (1 − t)/n; not written out).
Caveat (limits of the reduction). For continuous f in high dimension most levels are steep: for f = (1 − ‖x‖)₊, m(θt)/m(t) =
((1 − θt)/(1 − t))ⁿ exceeds γ/θ for all t ≥ t₀ with t₀ = O(1/n). So E7 covers essentially the functions close to indicators, and
(ML_θ) carries the whole difficulty: it is the target restated per level, in the form that E1, E3 and E8 show to be necessary
(level shift θ ≤ (1+λ)/2, gain of order θ^{p−1}), not a small lemma.
Evidence against. None found: no tested family has ratio decreasing to 1 (E2; cubes are bounded below along every family we know, and
E1 shows only exponential smallness in p, not decay in n).
Why it is the right missing piece. E3 shows that some θ < 1 is necessary; E6 shows that at steep levels the level-set inequality is
blind; Remark E4(2) shows that centred families are forced to be S_λ(c) and cannot see the direction of the drift. The fourth pass needed
centred bodies only for the L² bound (Bourgain); a proof of (ML_θ) would need a family of non-centred bodies (shifted towards the mass)
with an overlap bound that does not come from the centred maximal operator — this is where the dimension enters.

### 6.1 The smallest concrete missing lemma: outside mass of the λ-transport (partial target)

For U ⊂ ℝⁿ open of finite measure write ρ_U = ρ_{U,K,λ} for the λ-transport density (bodies S_λ(c), c ∈ U, as in §1). By Tonelli,
∫_{ℝⁿ∖U}ρ_U = ∫_U |S_λ(c) ∖ U|/|S_λ(c)| dc.

**(OM_C)** [open]. ∫_{ℝⁿ∖U}ρ_{U,K,λ} ≤ C(1−λ)|U| for every n, every symmetric convex body K, every λ ∈ (0,1] and every open U of finite
measure, with C an absolute constant.

**Proposition E9** (a) [proved] (n = 1, K = [−1,1]) For every open U ⊂ ℝ of finite measure,
∫_{ℝ∖U}ρ_U ≤ r(λ)|U| with r(λ) = 1 − λ + λ log(2λ/(1+λ)) = (1−λ)/2 + O((1−λ)²) ≤ 1 − λ, with equality in the first inequality when U
is an interval. So (OM_1) holds on ℝ.
(b) [proved] (cube in cube; the factor 1 − λ is necessary and sufficient) For K = [−1,1]ⁿ and U = int[−1,1]ⁿ,
  ∫_{ℝⁿ∖U}ρ_U = (1 − (2λ/(1+λ))(1 − qⁿ) − e_n)|U|,  q = (1−λ)(3+λ)/4,  0 ≤ e_n ≤ (1−λ)ⁿ.
Hence ½(1−λ)|U| ≤ ∫_{ℝⁿ∖U}ρ_U ≤ ½(2+λ)(1−λ)|U| ≤ (3/2)(1−λ)|U| for every n (so (OM_{3/2}) holds for this U), and
∫_{ℝⁿ∖U}ρ_U/|U| → (1−λ)/(1+λ) as n → ∞.
(c) [proved, conditional on (OM_C)] If (OM_C) holds, then for every n, K, λ ∈ (0,1) and 1 < p ≤ 1 + λ/(8C(1−λ²)),
  c_K(n,p,λ) ≥ 1 + λ²/(λ² + 32(1+λ)²(p−1)²A₀²),
with A₀ Bourgain's dimension-free bound for A_K. This is dimension-free and its range of p is larger than p < 1 + λ (Corollary DF(c))
as soon as 1 − λ² < 1/(8C); its range tends to all p as λ → 1, consistently with the case λ = 1.
*Proof.* (a) Let U = ⋃_j I_j (disjoint bounded open intervals; bounded since |U| < ∞). For c ∈ I_j the nearest point of ℝ ∖ U is an
endpoint of I_j, so δ(c) = dist(c, ℝ ∖ I_j), S_λ(c) is the body of the λ-transport of I_j, and |S_λ(c) ∖ U| ≤ |S_λ(c) ∖ I_j|. By
translation and dilation invariance it suffices to compute for I = (−1,1). For c ∈ [0,1): δ = 1 − c, S_λ(c) = [c − (1−c)/λ, c + (1−c)/λ],
|S_λ(c)| = 2(1−c)/λ; it exceeds 1 by (1−c)(1−λ)/λ and lies below −1 by ((1−c)/λ − (1+c))₊, which is positive iff c < c₀ = (1−λ)/(1+λ). So
the outside fraction is (1−λ)/2 + ½(1 − λ(1+c)/(1−c))₊, and, using (1+c)/(1−c) = −1 + 2/(1−c), c₀(1+λ) = 1 − λ, 1 − c₀ = 2λ/(1+λ),
∫₀¹ (outside fraction) dc = (1−λ)/2 + ½[c₀ + λc₀ + 2λ log(1 − c₀)] = 1 − λ + λ log(2λ/(1+λ)) = r(λ).
By symmetry the same holds on (−1,0], so ∫_{ℝ∖I}ρ_I = r(λ)|I|; summing over j gives (a). Since 2λ ≤ 1 + λ, r(λ) ≤ 1 − λ; with
ε = 1 − λ, λ log(2λ/(1+λ)) = −ε/2 + ε²/8 + O(ε³).
(b) Lower bound. For c ∈ U, δ(c) = 1 − ‖c‖_∞; choose i with |c_i| = ‖c‖_∞, say c_i ≥ 0. The i-th side of S_λ(c) = c + (δ/λ)[−1,1]ⁿ
meets [−1,1] in length ≤ 1 − (c_i − δ/λ) = δ + δ/λ, a fraction ≤ (1+λ)/2 of its length 2δ/λ. So |S_λ(c) ∖ U|/|S_λ(c)| ≥ (1−λ)/2;
integrate over U.
Exact formula. Let c be uniform in U, g_i = 1 − |c_i| (i.i.d. uniform on (0,1)), x = δ = min_i g_i, R = x/λ. The inside fraction is
I(c) = ∏_i |[c_i − R, c_i + R] ∩ [−1,1]|/(2R). On {x < λ} we have R < 1 ≤ 1 + |c_i|, so only the end near ±sign(c_i) can leave [−1,1],
and the i-th factor is φ_x(g_i) with φ_x(g) = (1 + λg/x)/2 for g < x/λ and 1 otherwise; the minimal coordinate gives (1+λ)/2. Given
x, the other n − 1 gaps are i.i.d. uniform on (x,1), and ∫_x^1 φ_x(g)dg = (1 − x/λ) + x(1−λ)(3+λ)/(4λ) = 1 − ax with a = (1+λ)²/(4λ).
The density of x is n(1−x)^{n−1}, so E[I; x < λ] = ((1+λ)/2)∫₀^λ n(1 − ax)^{n−1}dx = ((1+λ)/(2a))(1 − (1 − aλ)ⁿ) = (2λ/(1+λ))(1 − qⁿ),
since aλ = (1+λ)²/4 ≤ 1 and 1 − aλ = q. Finally e_n := E[I; x ≥ λ] ∈ [0, P(x ≥ λ)] = [0, (1−λ)ⁿ], and ∫_{ℝⁿ∖U}ρ_U/|U| = 1 − E[I].
Upper bound: qⁿ ≤ q, so 1 − E[I] ≤ (1−λ)/(1+λ) + 2λq/(1+λ) = (1−λ)(2+λ)/2.
(c) Let f ∈ C_c^+, f ≠ 0, and t ∈ (0, max f). Since f ≥ 0, B(t) = ∫_{ℝⁿ∖U_t}(t − f)ρ_t ≤ t∫_{ℝⁿ∖U_t}ρ_t ≤ C(1−λ)t|U_t|. As γ = γ_n(λ) >
λ/(1+λ), β := C(1−λ) ≤ γ/(8(p−1)) whenever p − 1 ≤ λ/(8C(1−λ²)). Proposition E5 gives R^λ_p(f) ≥ 1 + γ²/(γ² + 32(p−1)²A_K²); the
right side increases with γ, and A_K ≤ A₀ (Bourgain 1986, see the paper). Take the infimum over f (lem:density). ∎
Consistency with E1 and E3: the conclusion of (c) lies below the upper bound 1 + 2((1+λ)/2)^p/(p−1) of E1 in its range of p, and for
f = 1_Q, at the top levels of E3 the inequality B(t) ≥ γ(1−t)|Q| is compatible with B(t) ≤ C(1−λ)t|Q| (t ≥ (1+λ)/2, C ≥ 1).
Evidence for (OM_C). (i) E9(a): n = 1, all U, C = 1. (ii) The reduction in the proof of (a) works in every dimension: it suffices to
treat connected U (δ(c) is the distance to the complement of the component of c). (iii) Cube in cube: E9(b), C = 3/2 in every
dimension, limit (1−λ)/(1+λ) (confirmed by Monte Carlo up to n = 200, §7(D)); this is the flat-facet case that E3 identifies as the
worst case for the top levels.
(iv) Euclidean K: a ball of radius r crosses a hyperplane at distance λr in a fraction τ_B(λ), exponentially small in n (§7(C));
for U a ball or a slab the outside fraction is exponentially small except near the centre (heuristic). (v) Cross-polytope U with cube
K, or cube U with cross-polytope K: the outside fraction is a large-deviation probability, exponentially small (heuristic).
Evidence against. None found. The risk is a connected U whose complement fills a fixed fraction of the shells
(c + (δ(c)/λ)K) ∖ (c + δ(c)K) for most c ∈ U; the shell has relative volume 1 − λⁿ, which is close to 1 when n(1−λ) ≫ 1, so a
dimension-free C requires that this does not happen.

## 7. Numerics (evidence only) — `code_E/`

Script `code_E/check_E1_E3.py` (numpy/scipy, one thread, 12 s), output `code_E/check_E1_E3_output.txt`. All items [numerical].

(A) E1(b). Brute force of M_λ1_{[0,1]}(x) = sup{|[c−r,c+r] ∩ [0,1]|/(2r) : |x − c| ≤ λr} over 4000 radii (log grid) × 801 centres,
λ ∈ {0.25, 0.5, 0.75}, x ∈ {1.02, …, 10}: agreement with (1+λ)/(2x) to relative error ≤ 2.9·10^{−3} (grid values slightly below the
formula, as they must be for a supremum over a grid), and value 1 at interior points. Quadrature of the brute-force values on [1, 40]
plus the exact tail reproduces R^λ_p(1_{[0,1]}) = 1 + 2((1+λ)/2)^p/(p−1) for p ∈ {2, 4, 8} to within 0.3% (e.g. λ = 0.5, p = 8:
1.02866 numerically vs 1.02860).
(B) E3. Q = [−1,1]ⁿ, n ∈ {2, 3, 5, 10}, λ ∈ {0.25, 0.5, 0.75}; points x with x₁ = 1 + d, d ∈ {10^{−3}, 10^{−2}, 10^{−1}, 1} (sometimes also
a second coordinate outside), 2·10⁵ random admissible cubes per point (x ∈ λS) followed by Nelder–Mead refinement. The largest average
found never exceeds (1+λ)/2 and reaches (1+λ)/2 − d/2 at d = 10^{−3} (e.g. n = 3, λ = 0.75: 0.874500 vs bound 0.875). This is the
value of the cube S = (1 + d − λ)e₁ + [−1,1]ⁿ at x = (1+d)e₁ (x ∈ λS, average (1 + λ − d)/2), so the constant (1+λ)/2 in E3 is sharp.
(C) Remark after E3. Cap fraction of the Euclidean ball τ_B(λ) = ½ I_{1−λ²}((n+1)/2, 1/2) (regularised incomplete beta; classical
formula): for λ = 0.5 it is 0.25, 0.156, 0.041, 6.9·10^{−5} at n = 1, 3, 10, 50, so the upper bound 1 − τ_B of the general-body version of
E3 becomes trivial for balls in high dimension, consistent with E2(a).
(D) E9. Script `code_E/check_E9_outside_mass.py` (4 s), output `code_E/check_E9_outside_mass_output.txt`. On ℝ, quadrature with
2·10⁶ nodes reproduces r(λ) = 1 − λ + λlog(2λ/(1+λ)) to 6 digits for λ ∈ {0.1, …, 0.99}. For K = U = (−1,1)ⁿ, Monte Carlo
(2·10⁵–2·10⁶ samples) gives outside mass/|U| = 0.333, 0.143, 0.0526 for λ = 0.5, 0.75, 0.9 at n = 10, 50, 200, i.e. (1−λ)/(1+λ), and the
values for n = 1, 2, 5 lie between the bounds of E9(b).

## 8. Novelty remarks

- E1(b) is an elementary computation; the consequence that, for cubes and fixed λ < 1, the best dimension-free gain is at most
  2((1+λ)/2)^p/(p−1), exponentially small in p, while for λ = 1 it is at least of order p^{−2}, is NEW AS FAR AS WE CAN TELL (IJN only
  say that ε must tend to 0 as λ → 0; the paper's Section sec:lambda and Remark rem:thresholds do not discuss the order in p for λ < 1).
  The monotonicity E1(a) is the proof of Theorem A with one observation (cores of products are products of cores).
- E2 is the λ-version of Theorem G(a),(b) of the paper; the point that it closes route (B) through the centred fixed points for fixed λ
  is new here; elementary.
- E3, E5, E6, E7, E8 are elementary; E3 and E6 are obstruction statements about methods, E7 is the non-steep half of a two-level gain
  inequality; we found no such statements in the literature (quick searches only; to be checked by the hostile audit).
- E9 and the formulation (OM_C): the λ-transport is the third pass's; isolating its outside mass as the single geometric quantity that
  controls a dimension-free range of p, the exact cube formula and the one-dimensional bound appear to be new (elementary).

## 9. Ledger

| Item | Statement | Status | Depends on |
|---|---|---|---|
| E0 | x ∈ λS ⟺ x + (1−λ)r_S K ⊂ S | [proved] | — |
| E1 | cubes: c_cube(n+1,p,λ) ≤ c_cube(n,p,λ) ≤ 1 + 2((1+λ)/2)^p/(p−1); ε* ≤ 2((1+λ)/2)^p/(p(p−1)); indicators between 1 + (λ/(1+λ))^p/(p−1) and 1 + 2((1+λ)/2)^p/(p−1) | [proved] | proof of Thm A (caps), lem:density, Thm DF(d) |
| E2 | balls: radial non-increasing R ≥ 2^{−p}(1+λ²)^{n/2}; slabs ≥ 2^{−p}λ√((n+2)/2); fixed points → ∞ | [proved] | — |
| E3 | cubes: M_λ1_Q ≤ (1+λ)/2 off Q; no gain at levels [(1+λ)/2, 1); gain levels carry ≤ p((1+λ)/2)^{p−1}J | [proved] | — |
| E4 | repair routes (bodies in Ū; centred λ-cores; outside mass; small excess) | [failed] (proved obstructions) | E0, E3, E6 |
| E5 | outside-mass hypothesis B(t) ≤ β t vol(U_t), β ≤ γ/(8(p−1)) ⟹ R ≥ 1 + γ²/(γ² + 32(p−1)²A_K²) | [proved, hypothesis on f] | lem:transport, thm:coverage, lem:L2cov, lem:levels |
| E6 | power tails: the level-set inequality detects no gain for p > q ≥ 1/(1−γ) | [proved] | thm:lsK |
| E7 | non-steep levels: m(θt) ≤ (γ/θ)m(t) ⟹ θt D(θt) ≥ γΦ(t) | [proved] | thm:lsK |
| E8 | two-level gain at a.e. level ⟹ R ≥ 1 + cθ^{p−1}/(p−1) | [proved] | layer cake |
| ML_θ | steep-level two-level gain, θ, c depending only on λ (essentially the target per level, see the caveat in §6) | [open] | — |
| OM_C | ∫ outside U of ρ_{U,K,λ} ≤ C(1−λ) vol(U), all n, K, U (smallest concrete missing lemma) | [open] | — |
| E9(a) | OM_1 on ℝ, exact constant 1 − λ + λ log(2λ/(1+λ)) for intervals | [proved] | — |
| E9(b) | cube in cube: exact formula; ½(1−λ) ≤ outside mass/vol(U) ≤ ½(2+λ)(1−λ), limit (1−λ)/(1+λ) | [proved] | — |
| E9(c) | OM_C ⟹ c_K(n,p,λ) ≥ 1 + λ²/(λ² + 32(1+λ)²(p−1)²A₀²) for p ≤ 1 + λ/(8C(1−λ²)) | [conditional on OM_C] | E5, Bourgain |
| §6.1(iv)–(v) | OM for balls and cross-polytopes (exponentially small outside mass) | [heuristic] | — |
| §7(D) | quadrature of r(λ); Monte Carlo of the cube outside mass, n ≤ 200 | [numerical] | `code_E/` |
| §6(iii),(v) | drift gain for power tails and tents on cubes | [heuristic] | — |
| conj | c_ball(n,p,λ) → ∞ for fixed λ > 0 | [open] | evidence E2 |
| §7 | brute force: 1D formula and R^λ_p(1_{[0,1]}); sharpness of (1+λ)/2 in E3 for n ≤ 10; ball cap fraction | [numerical] | `code_E/` |
