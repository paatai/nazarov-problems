Curated by Paata Ivanisvili

# Constructor A — target `basin-far-area`: the area of the far part of a basin, and a sampled version of N_z with the exact exponent 7/5

Started 04:48 PT, finished 05:26 PT, December 22, 2026. Status: claimed, audit pending.

## 1. Result box

> f is the Gaussian entire function, B_z the basin (of the gradient flow of U = log|f| − ½|z|²) that contains z, a_z its zero.
>
> **Theorem 1.** For R ≥ 2 and 1 ≤ T ≤ R²/log R: c·exp(−CR⁴T^{−3/2}) ≤ P{|B_z∖D(a_z,R)| ≥ e^{−T}} ≤ C·exp(−cR⁴T^{−3/2}).
>
> **Theorem 2.** Put one uniformly distributed random point into each unit square of the lattice ℤ² (all independent, and independent of f), and let X_z be the number of these points that lie in B_z. Then c·exp(−CN^{7/5}) ≤ P{X_z ≥ N} ≤ C·exp(−cN^{7/5}) for N ≥ 1.
>
> **Lemma 3.** P{there is a connected compact set of diameter ≥ L in D(0,R) on which U ≤ −D} ≤ C·exp(−cLD^{3/2}) for D ≥ C_0 log R, √D ≤ L ≤ 2R.

Theorem 1 contains the three exponents of [NSV] in one formula: T = 1 gives R⁴ (their Theorem 1.6), T = R²/log R gives R(log R)^{3/2} (the lower bound of Theorem 1.3), and the maximum of e^{−T}·exp(−R⁴T^{−3/2}) is attained for T ≈ R^{8/5}, which gives Theorem 1.5. Theorem 2 concerns N066 (Question 12.4 of [NSV]) only indirectly: X_z is N_z with "saddles joined to a_z" replaced by "sample points in B_z". For X_z the exponent 7/5 of the lower bound in `neighbour-tail-lower` is exact.

*Main ideas.* Upper bounds: the flow of −∇U expands areas by the factor e^{2t}, so the points of a basin with travel time ≥ T have total area ≤ πe^{−2T}; and a gradient curve of length R/2 and time ≤ T descends by at least R²/(4T), so its end is a long curve on which |f|e^{−|z|²/2} is very small. For X_z the area bound is raised to the power N: the N coincidences are independent, given f. Lower bounds: one long crest (Theorem 1), the tree of `neighbour-tail-lower` (Theorem 2).

## 2. Claim ledger

| Claim | Status |
|---|---|
| Lemma 3 | [proved], §3 |
| Theorem 1, upper bound | [proved], §4 (uses [NSV], Theorem 1.3) |
| Theorem 1, lower bound | [proved], §5 |
| Theorem 2, upper bound | [proved], §6 (from Theorem 1) |
| Theorem 2, lower bound | [conditional] on the target `neighbour-tail-lower` (audit pending), §6 |
| N_z itself | not treated; see §7 |

*Notation.* |g|_♭(z) = |g(z)|e^{−|z|²/2}. For w ∈ ℂ let f_w(ζ) = f(w+ζ)e^{−ζw̄−|w|²/2} = Σ_kξ_k^{(w)}ζ^k/√k!; it has the law of f, and |f_w(ζ)| = |f|_♭(w+ζ)e^{|ζ|²/2}. By Fact 2 (translation) we may take z = 0. C, c are absolute constants. As |f_w(ζ)| ≤ Σ|ξ_k^{(w)}|/√k! for |ζ| ≤ 1,

(2.1) P{sup_{D(0,R)}|f|_♭ ≥ s} ≤ CR²e^{−cs²} (R ≥ 1, s ≥ 1).

## 3. Proof of Lemma 3

*A constant.* If 𝒦' ⊂ D̄(0,2b) is a continuum of diameter ≥ b/2, then its harmonic measure in D(0,8b)∖𝒦', seen from any point of D̄(0,2b)∖𝒦', is ≥ c_1, an absolute constant (Beurling's projection theorem; see J. Garnett, D. Marshall, *Harmonic measure*, Chapter III). Let c_1 ≤ 1 and

b = (c_1D/100)^{1/2} ≤ √D/10.

If C_0 is large, then b ≥ 1. Let K be a large absolute constant.

*The points.* Let 𝒦 be as in the lemma. The orthogonal projection of 𝒦 to the line through two of its points at distance ≥ L contains an interval of length ≥ L. So there are points x_1,…,x_k ∈ 𝒦, k = ⌊L/((K+2)b)⌋+1, with |x_i−x_j| ≥ (K+2)b|i−j|. Let y_i be a point of the lattice bℤ² with |x_i−y_i| ≤ b. As diam 𝒦 ≥ √D > b, the component 𝒦_i of 𝒦∩D̄(x_i,b/2) that contains x_i has a diameter ≥ b/2 (boundary bumping), and 𝒦_i ⊂ D̄(y_i,2b).

*Local smallness.* Let S = max(1,sup_{D(0,R+9b)}|f|_♭) and suppose S ≤ e^{c_1D/4}. On 𝒦_i−y_i we have |f_{y_i}| ≤ e^{−D+2b²}, and in D(0,8b) |f_{y_i}| ≤ Se^{32b²}. By the two-constants theorem, for |ζ| ≤ 2b

log|f_{y_i}(ζ)| ≤ c_1(−D+2b²)+(1−c_1)(log S+32b²) ≤ −c_1D+34b²+log S ≤ −c_1D/4,

because 34b² = 0.34c_1D ≤ c_1D/2. By Cauchy's estimate on |ζ| = 2b, for 0 ≤ l ≤ b²

|ξ_l^{(y_i)}| ≤ √(l!)(2b)^{−l}e^{−c_1D/4} ≤ (√l/(2b))^le^{−c_1D/4} ≤ e^{−c_1D/4} =: δ.

*Probability for fixed points.* Let y_1,…,y_k ∈ bℤ² with |y_i−y_j| ≥ Kb|i−j|, and M = k(⌊b²⌋+1). The vector (ξ_l^{(y_i)})_{i≤k,l≤b²} is complex Gaussian. Its covariance matrix is I+Δ, where Δ has the entries ⟨e_l^{y_i},e_{l'}^{y_j}⟩, i ≠ j, up to the order and conjugation; here e_l^y is the function with |e_l^y|_♭(y+ζ) = |ζ|^le^{−|ζ|²/2}/√l!, and ⟨g,h⟩ = π^{−1}∫gh̄e^{−|z|²}dA. We have |e_l^y|_♭ ≤ 1, and for l ≤ b², |ζ| ≥ 4b: |e_l^y|_♭(y+ζ) ≤ e^{−|ζ|²/4}; indeed |ζ|^le^{−|ζ|²/4} decreases for |ζ|² ≥ 2l, so it is ≤ (4√l)^le^{−4l} there, and (4√l)^le^{−4l}/√l! ≤ (16e)^{l/2}e^{−4l} ≤ 1. Every point has a distance ≥ ϱ/2 from y_i or from y_j, ϱ = |y_i−y_j| ≥ Kb ≥ 8b; so |⟨e_l^{y_i},e_{l'}^{y_j}⟩| ≤ 2π^{−1}∫_{|ζ|≥ϱ/2}e^{−|ζ|²/4}dA = 8e^{−ϱ²/16}. The row sums of |Δ| are ≤ 16(b²+1)Σ_{j≥1}e^{−K²b²j²/16} ≤ 1/2 for K large. So det(I+Δ) ≥ 2^{−M}, the density of the vector is ≤ (2/π)^M, and

P{|ξ_l^{(y_i)}| ≤ δ for all i ≤ k, l ≤ b²} ≤ (2δ²)^M ≤ e^{−Mc_1D/4} (C_0 large).

*Conclusion.* There are at most (CR)^{2k} choices of (y_i). As M ≥ kb² = kc_1D/100, we have Mc_1D/8 ≥ kc_1²D²/800 ≥ 2k log(CR) if C_0 is large. So the probability in the lemma is ≤ e^{−Mc_1D/8}+P{S > e^{c_1D/4}}. M ≥ (L/((K+2)b))b² = cL√D, so the first term is ≤ e^{−cLD^{3/2}}. By (2.1) the second one is ≤ C(R+D)²exp(−ce^{c_1D/2}), and for D ≥ C_0log R, C_0 large, this is ≤ Ce^{−RD^{3/2}} ≤ Ce^{−LD^{3/2}/2}. ∎

## 4. Theorem 1, upper bound

**Lemma 4.** Let f be such that all basins have the area π, a a zero, and for w ∈ B(a), w ≠ a, let t(w) < ∞ be the time that the gradient curve from w needs to reach a. Then |{w ∈ B(a): t(w) > T}| ≤ πe^{−2T}.

*Proof.* The time-T map of the flow dZ/dτ = −∇U(Z) is defined and injective on this set and maps it into B(a). Since div(−∇U) = 2 outside the zeros, its Jacobian determinant is e^{2T}. ∎

*Proof of the upper bound.* It is enough to consider R ≥ R_0 (else take C large). Let first 1 ≤ T ≤ c_0R²/log R with a small absolute c_0, and put

R' = R⁴T^{−3/2}, D = R²/(12T), T_1 = (T+2)/2 ≤ 3T/2.

R' ≥ R and R' ≤ R⁴. By [NSV], Theorem 1.3, P{diam B_0 > R'} ≤ Ce^{−cR'}. Outside this event B_0 ⊂ D(0,R'). By (2.1) P{sup_{D(0,R')}U > D} ≤ CR'²exp(−ce^{2D}) ≤ Ce^{−R'}, because e^{2D} ≥ R^{1/(6c_0)} and c_0 is small. Suppose that none of these events occurs and that |B_0∖D(a_0,R)| ≥ e^{−T}. As πe^{−2T_1} = πe^{−2}e^{−T} < e^{−T}, by Lemma 4 there is a point w ∈ B_0 with |w−a_0| ≥ R and t(w) ≤ T_1. Let Γ be its gradient curve and p the first point on Γ with |p−a_0| = R/2. The part of Γ between w and p has length ≥ R/2 and time ≤ T_1; by the Cauchy–Schwarz inequality

(R/2)² ≤ (∫|∇U|dt)² ≤ T_1∫|∇U|²dt = T_1(U(w)−U(p)),

so U(p) ≤ D−R²/(4T_1) ≤ D−R²/(6T) = −D. U decreases along Γ. So the part of Γ from p to a_0, together with a_0, is a compact connected set in D(0,R'+1) of diameter ≥ L := R/2 on which U ≤ −D. We have √D ≤ L, and D ≥ C_0log(R'+1) if c_0 is small. By Lemma 3 the probability of this is ≤ Cexp(−cR·(R²/T)^{3/2}) = Cexp(−cR⁴T^{−3/2}).

Now let c_0R²/log R ≤ T ≤ R²/log R. If |B_0∖D(a_0,R)| > 0 then diam B_0 ≥ R, and by [NSV], Theorem 1.3, the probability is ≤ Cexp(−cR(log R)^{3/2}) ≤ Cexp(−c'R⁴T^{−3/2}), because R⁴T^{−3/2} ≤ c_0^{−3/2}R(log R)^{3/2}. ∎

## 5. Theorem 1, lower bound

*Reduction.* It is enough to find R_0, C such that P ≥ exp(−CR⁴T^{−3/2}) for R ≥ R_0, 1 ≤ T ≤ R²/log R: for 2 ≤ R ≤ R_0 the probability is ≥ P{|B_0∖D(a_0,R_0)| ≥ e^{−1}}, a positive constant. Let R ≥ R_0 and

g = 10R/T, ℓ = 21R, ℓ_1 = 3g+3/g+3, q = e^{−gℓ−g²}/(ℓ+ℓ_1), κ = 10^{−3}min(g,1/g);

F_1(ζ) = qζE(ζ), E(ζ) = e^{ζ²/2+gζ}[Φ(ℓ−ζ)−Φ(−ℓ_1−ζ)] = ∫_{−ℓ_1}^{ℓ}(2π)^{−1/2}e^{−u²/2+(u+g)ζ}du,

Φ(ζ) = (2π)^{−1/2}∫_{−∞}^ζe^{−u²/2}du. For real a, b, |Φ(a+ib)| ≤ e^{b²/2}Φ(a) (move the path of integration), and Φ(−a) ≤ e^{−a²/2} for a ≥ 0. Since T ≤ R²/log R, 10(log R)/R ≤ g ≤ 10R. Write ζ = x+iy.

*Size of F_1.* The bracket is equal to Φ(ℓ_1+ζ)−Φ(ζ−ℓ). Hence with d = dist(ζ,[−ℓ_1,ℓ]) it is ≤ 2exp(½y²−½(d²−y²)) in modulus (use the first form for x ≥ 0, the second one for x < 0). As |e^{ζ²/2+gζ}|_♭ = e^{gx−y²} and x ≤ ℓ+d, |E|_♭(ζ) ≤ 2e^{gx−d²/2} ≤ 2e^{gℓ+g²−d²/4}. So |F_1|_♭ ≤ 2(1+d)e^{−d²/4}, and ‖F_1‖² = π^{−1}∫|F_1|_♭²dA ≤ C(ℓ+ℓ_1) ≤ CR.

*The perturbation.* Let 𝒮^+ = {−1/2 ≤ x ≤ 20R+1/2, |y| ≤ 3/2}, and let f be an entire function with

(5.1) |f−F_1|_♭ ≤ ε := ½κqe^{−g/2−9/4} on 𝒮^+.

*Claim:* (5.2) f = qe^{ζ²/2+gζ}(ζ+η) on 𝒮^+, with η analytic, |η| ≤ κ.

Indeed, |e^{ζ²/2+gζ}|_♭ ≥ e^{−g/2−9/4} on 𝒮^+, so f−F_1 contributes at most κ/2 to η. The bracket contributes ζ·(bracket−1), at most |ζ|e^{9/8}(e^{−(ℓ−x)²/2}+e^{−(ℓ_1+x)²/2}). As ℓ−x ≥ R−1/2 and κ ≥ 10^{−4}/R, the first part is ≤ κ/4 for R ≥ R_0. For the second part put s = max(g,1/g) ≥ 1; then ℓ_1−1/2 ≥ 3s+2, and (|x|+3/2)e^{−(ℓ_1+x)²/2} ≤ 2e^{−(ℓ_1−1/2)²/2} for x ≥ −1/2, so it is ≤ 7e^{−(3s+2)²/2} ≤ 10^{−3}/(4s) = κ/4.

*The flow.* By (5.2) U_f = const+gx−y²+log|ζ+η| on 𝒮^+. By Rouché's theorem f has exactly one zero a' in 𝒮^+; |a'| ≤ κ, and it is simple. Write ζ+η = (ζ−a')(1+η_1); η_1 = (η+a')/(ζ−a') is analytic, |η_1| ≤ 8κ for |ζ−a'| ≥ 1/4 and so everywhere on 𝒮^+. By Cauchy's estimate |∇log|1+η_1|| ≤ 40κ ≤ 0.04min(g,1/g) on 𝒮 = {−1/4 ≤ x ≤ 20R+1/4, |y| ≤ 5/4}. Let ζ−a' = X+iY = ρe^{iα}. The ascending curves (z' = ∇U_f(z)) satisfy in 𝒮

(5.3) X' = g+X/ρ²+e_1, Y' = −2y+Y/ρ²+e_2, |e_1|, |e_2| ≤ 0.04min(g,1/g), y = Y+Im a'.

For |θ| ≤ π/2 let γ_θ be the ascending curve that leaves a' at the time t = 0 in the direction e^{iθ}. As long as X ≥ 0, X' ≥ 0.96g; so X > 0 for t > 0. If |Y| = 0.8, then Y'sgn Y ≤ −1.598+1.25+0.04 < 0; so |Y| ≤ 0.8. Hence γ_θ stays in 𝒮 until X = 20R. It reaches X = 1.05R at a time t_1(θ) ≤ 1.05R/(0.96g) ≤ 0.11T, and, since X' ≤ 1.04g+1/X, it reaches X = 20R at a time

t_2(θ) ≥ ∫_1^{20R}dX/(1.04g+1/X) ≥ (20R−1)/(1.04g)−log(20R)/(1.04g)² ≥ 1.9T−0.02T ≥ 1.8T,

because T²/R² ≤ T/log R, R ≥ R_0.

*The area.* We have J := det(∂_tγ_θ(t),∂_θγ_θ(t)) = e^{−2t}: ∂_tJ = div(∇U_f)J = −2J, and J → 1 for t → 0, because in polar coordinates around the simple zero the curves are given by an equation dα/dρ = (smooth function of ρ, α), so α = θ+O(ρ), ∂_θα = 1+O(ρ), ρ²/2 = t(1+O(ρ)), ∂_θρ = O(ρ²). So the set 𝒢 = {γ_θ(t): |θ| < π/2, t_1(θ) < t < t_2(θ)} has the area

|𝒢| = ∫_{−π/2}^{π/2}½(e^{−2t_1}−e^{−2t_2})dθ ≥ (π/2)(e^{−0.22T}−e^{−3.6T}) ≥ 1.5e^{−0.22T} ≥ e^{−T}.

𝒢 ⊂ B(a'), and |w−a'| ≥ X ≥ 1.05R on 𝒢. So |B(a')∖D(a',R)| ≥ e^{−T}.

*A point of B(a').* Let ρ_0 = min(1,1/g)/8. Then ρ_0 ∈ B(a'). Follow the descending curve from the point ζ = ρ_0. As κ ≤ 0.008ρ_0, it starts at |α| ≤ 0.009, ρ ≤ 1.01ρ_0. In polar coordinates (5.3) reads ρ' = 1/ρ+g cos α−2y sin α+e, ρα' = −g sin α−2y cos α+e', |e|, |e'| ≤ 0.06min(g,1/g). As long as |α| ≤ 1/2 and ρ ≤ 1.01ρ_0, ρ' > 0 along ascending curves and

|dα/dρ| ≤ 1.1(g|α|+2ρ|α|+0.07).

Since gρ_0, ρ_0 ≤ 1/8, integration from 1.01ρ_0 down to 0 gives |α| ≤ (0.009+0.01)e^{0.2} < 0.03. So the descending curve ends at a'.

*Probability.* Let F(z) = F_1(z+ρ_0)e^{−zρ_0−ρ_0²/2}. If |f−F|_♭ ≤ ε on 𝒮^+−ρ_0, then by the above, applied to the translated function, 0 ∈ B(a'), and |B_0∖D(a_0,R)| ≥ e^{−T}. We have ‖F‖ = ‖F_1‖ and

log(1/ε) ≤ gℓ+g²+g/2+C log R ≤ C(R²/T+R²/T²+R/T+log R) ≤ CR²/T.

Let ϱ = C(R²/T)^{1/2} ≥ 1 with ϱ² ≥ log(1/ε). 𝒮^+ is covered by C(R/ϱ+1) discs of radius ϱ. By Facts 3 and 4 the probability is ≥ exp(−CR−C(Rϱ³+ϱ⁴)) ≥ exp(−CR⁴T^{−3/2}), because R⁴T^{−2} ≤ R⁴T^{−3/2} and R ≤ R(log R)^{3/2} ≤ R⁴T^{−3/2}. ∎

## 6. Proof of Theorem 2

Let z = 0 (a translation changes ℤ² into a shifted lattice; the arguments below do not depend on the position of the lattice).

*Upper bound.* Let N ≥ N_0, R = N^{1/2}/4, T = N^{2/5}. Then 1 ≤ T ≤ R²/log R, and R⁴T^{−3/2} = N^{7/5}/256. By Theorem 1, |B_0∖D(a_0,R)| < e^{−T} outside an event of probability ≤ Ce^{−cN^{7/5}}. The number of m with Q_m∩D(a_0,R) ≠ ∅ is ≤ π(R+√2)² ≤ N/2. So if X_0 ≥ N, then u_m ∈ B_0 for at least k = ⌈N/2⌉ indices m with Q_m∩D(a_0,R) = ∅. Let p_m = |B_0∩Q_m| for these m; Σp_m < e^{−T}. Given f, the probability of this is at most

Σ_{|M|=k}Π_{m∈M}p_m ≤ (Σ_mp_m)^k/k! ≤ e^{−kT} ≤ e^{−N^{7/5}/2}. ∎

*Lower bound.* As P{X_0 ≥ N} decreases in N, it is enough to consider N = 2^n−1. Let F, S_j, ε_j be as in Fact 5, and suppose that |f−F|_♭ ≤ ε_j on S_j for all j; by Facts 3, 4 the probability is ≥ e^{−CN^{7/5}}. Then B_0 = B(a), and there are points P_1,…,P_N with mutual distances ≥ 8 and |B_0∩D(P_k,2)| ≥ e^{−CN^{2/5}}. D(P_k,2) is covered by 36 squares Q_m; so for some m = m(k) with Q_m∩D(P_k,2) ≠ ∅ we have |B_0∩Q_{m(k)}| ≥ e^{−CN^{2/5}}/36. The indices m(k) are different, since the discs have distances ≥ 4 > √2. So, given f, P{X_0 ≥ N} ≥ Π_k|B_0∩Q_{m(k)}| ≥ (e^{−CN^{2/5}}/36)^N ≥ e^{−C'N^{7/5}}. ∎

*Proof of Fact 5 from the target* `neighbour-tail-lower`. We use the notation of its §9; f satisfies (9.1), E ≤ C2^{2n/5} ≤ CN^{2/5}. Let v be a fork, e the edge with v = v(e), j its scale. By Step 3 of the proof of Proposition 9.1 the ascending curves γ_θ^f, |θ−θ_v| ≤ 3·2^{−n−3}, arrive at the side Re ω = −X_1 of the box 𝔅_e at times t_v^f(θ) ≤ 2E. Before that they go through the corridor of e, which takes a time ≥ 1/(2g_j), and near its end their speed is ≤ 2g_j. So the pieces {γ_θ^f(t): t_v^f(θ)−1/(2g_j) ≤ t ≤ t_v^f(θ)} are in the disc of radius 1 around the points of arrival, i.e. in the disc of radius 2 around the point P_v with ζ_e = p_j. Together they cover a subset of B(a') of the area ∫∫e^{−2t}dtdθ ≥ 2^{−n−1}(2g_j)^{−1}e^{−4E} ≥ e^{−5E}. The points P_v have mutual distances ≥ min(μ/2,p_0) ≥ 8 if the constant μ there is large. The other properties in Fact 5 are Theorem 2(i),(ii) there. ∎

## 7. Relation to N_z and to the theorems of [NSV]

1. *The exponents of [NSV].* Put φ_R(T) = R⁴T^{−3/2}. (a) T = 1, or any fixed T: Theorem 1.6 of [NSV] (|B_z∖D(a_z,R)| ≥ ε has probability e^{−Θ(R⁴)}), now with the dependence on ε = e^{−T}. (b) By the invariance under translations P{|z−a_z| > R} = π^{−1}E|B_z∖D(a_z,R)| (all basins have the area π, so B_z−a_z has the law of a typical basin). By Theorem 1 this is e^{−Θ(R^{8/5})}: the sum T+φ_R(T) is minimal, up to constants, for T = R^{8/5}. This is Theorem 1.5. (c) For T = R²/log R, φ_R(T) = R(log R)^{3/2}: the lower bound of Theorem 1.3; its upper bound was used in the proof. So the three "characteristic exponents" 4, 8/5, 1 belong to one function.

2. *X_z and N_z.* N_z ≥ N means (almost surely) that there are N saddles s_k, joined to a_z, with different second end points. Then B_z has N thin branches that reach the saddles s_k. X_z ≥ N means that B_z has parts of positive area in N different unit squares and that the sample points in these squares lie there. In both cases about N/2 of the places have the distance ≥ cN^{1/2} from a_z. If U ≥ −cN^{3/5} on a sufficiently large part of the curves, the travel times are ≥ cN^{2/5}, so that the branches have the width e^{−cN^{2/5}}; if not, the probability is ≤ e^{−cN^{7/5}} by Lemma 3. This part of the proof works for N_z too. The difference is the last step: for sample points the N coincidences are independent given f; a saddle is itself determined by f.

3. *What is missing for N_z.* One would need: the probability that N/2 saddles in different places are the ends of branches of B_z with travel time ≥ T is ≤ e^{−cNT} (or at least e^{−N^{1+δ}}). A natural attempt is to vary f by independent local perturbations near the saddles; to first order this moves the N saddles independently across the branches. The obstacle that I could not overcome: f is analytic, a local perturbation of size 1 near one saddle still has the size e^{−R²/2} at the distance R, and this is not small compared with the width e^{−2T} of the branches unless R² > 4T; saddles that are so far from each other are too few (N/T of them, which gives only e^{−cN}). So a proof has to control the influence of the perturbations on the other branches on all scales between e^{−2T} and 1.

## 8. Checks

*Consistency.* (a) In Theorem 1 the probability increases with T, as it must. (b) Lemma 3 with L = √D gives e^{−cD²}, the order of the probability that |f|_♭ ≤ e^{−D} on a disc of radius √D. (c) Lemma 4 for T → 0: |B(a)| = π. (d) E X_z = E|B_z| = π, and Theorem 2 is not in conflict with this. (e) For the sampling with one Poisson process of intensity 1 in place of one point per square the result would be different: many points in a bounded part of B_z are then possible, with the probability e^{−N log N(1+o(1))}; one point per square is essential.

*No computation was made for this target.* (For the tree used in the lower bound of Theorem 2 see the checks in `neighbour-tail-lower`.)

## 9. Match with the sheets; what stays open

N066 (Question 12.4 of [NSV]: "Find the order of decay of P{N_z > N} as N → ∞"): not answered. Theorem 2 shows that the lower bound exp(−CN^{7/5}) of `neighbour-tail-lower` has the exact order for the sampled variable X_z; this supports the exponent 7/5 for N_z, but proves nothing about N_z. N063 (sheet on transport to the zeros): Theorem 1 is an addition to the known tail estimates quoted there. Open: a superlinear lower bound for −log P{N_z ≥ N}.

## 10. Literature and novelty verdict

[NSV] contains Theorems 1.3–1.6 quoted above. The argument "short time forces a deep curve, long time forces a small area" is the one of [NSV], §8 (proofs of their Theorems 1.5 and 1.6), and the estimate e^{−cLD^{3/2}} for deep curves is implicit there in the special cases that they need. New as far as I can tell: the statement of Theorem 1 with the free parameter T, in particular its lower bound for all T, and Theorem 2. (Web searches of December 22, 2026, for the tails of basins of the gradient flow of the Gaussian entire function found nothing beyond [NSV], the survey of F. Nazarov and M. Sodin, *Random complex zeroes and random nodal lines*, 2010, and the project's own results.) These results are modest; I would present them as a complement to N066.

## 11. Steps an auditor should attack hardest

1. Lemma 3: the covariance estimate (separation Kb with b² proportional to D), and the count of the choices of (y_i) against e^{−Mc_1D/8}.
2. §4: the use of [NSV], Theorem 1.3, for the localization in D(0,R'), and the range T ≤ c_0R²/log R.
3. §5: for small g (large T) the errors have to be small compared with g, and for large g compared with 1/g; the choice of κ and ℓ_1.
4. Theorem 2, lower bound: Fact 5, i.e. the passage from Proposition 9.1 of `neighbour-tail-lower` to areas.

## 12. Proposed sheet text (LaTeX), for N066, section "Our progress", as a remark

```latex
\emph{A sampled version of $N_z$ with the exact exponent.} For $m\in\Z^2$ let $u_m$ be uniformly distributed in $m+[0,1)^2$, all
$u_m$ and $f$ independent, and let $X_z$ be the number of $m$ with $u_m\in B_z$. Then
$ce^{-CN^{7/5}}\le\P\{X_z\ge N\}\le Ce^{-cN^{7/5}}$ for $N\ge1$. Moreover, for $R\ge2$ and $1\le T\le R^2/\log R$,
\[
ce^{-CR^4T^{-3/2}}\le\P\bigl\{|B_z\setminus D(a_z,R)|\ge e^{-T}\bigr\}\le Ce^{-cR^4T^{-3/2}},
\]
which contains the exponents $4$, $8/5$ and $1$ of \cite[Theorems~1.3, 1.5, 1.6]{NSV07} as the cases $T=1$, $T=R^{8/5}$ and
$T=R^2/\log R$. The upper bounds use that the flow of $-\nabla U$ expands areas by the factor $e^{2t}$: the points of $B_z$ whose
travel time to $a_z$ is at least $T$ have total area at most $\pi e^{-2T}$, and, given $f$, the events $u_m\in B_z$ are independent.
For $N_z$ itself, where the sample points are replaced by the saddles joined to $a_z$, this independence is not available.
```

## Errata after the audit (22 December 2026, 06:02 PT)

The text above is unchanged (md5 without this section: 7f8f379f4f0c817bf736f7080bab99cd). Hostile audit A and the blind reconstruction A found no mathematical error. The corrections concern credits and status (fixes K1–K3 of `audit_hostile_A.md`; the blind reader gives the same credits; he found K2 independently, and K1 after he had been told that credit to [NSV] was required). They are on the sheet N066.

1. *K1, source (Sections 1, 4, 10).* The estimate for deep curves is not only implicit in [NSV]. Theorem 4.3 there: for log²ρ ≤ M ≤ ρ² there is a curve in D(0,ρ⁴) of diameter ≥ βρ with U < −M only with probability ≤ e^{−cρM^{3/2}}. New in Lemma 3 are only the range C_0 log R ≤ D ≤ log²R and the free ratio of L and R. Section 8.2 there has a free exponent δ ∈ (0,2]; with T = R^{2−δ} it gives in substance the upper bound of Theorem 1 for 1 ≤ T ≤ R²/log²R. Section 9.2 (Lemmas 9.5 and 9.7) gives for 0 < δ < 1, with probability ≥ e^{−CR^{1+3δ/2}}, an area ≥ e^{−CR^{2−δ}} of points at distance ≥ R/100 from their zeros; this is in substance the lower bound for T = R^{2−δ} between R and R². T = const. is Theorem 1.6 there.
2. *K2, precedent (Sections 1, 10).* S. Chatterjee, R. Peled, Y. Peres, D. Romik, *Phase transitions in gravitational allocation*, Geom. Funct. Anal. 20 (2010), no. 4, 870–917 (arXiv:0903.4647), Theorem 1.2: for the gravitational allocation to Poisson points in dimension d ≥ 3 the volume Z_R of the part of a cell at distance ≥ R from its star satisfies P{Z_R > exp(−R^γ)} = exp(−R^{f_d(γ)+o(1)}) with explicit f_d. Theorem 1 is the analogue for Gaussian zeros, with f(γ) = 4−3γ/2 for 0 ≤ γ < 2. The sentence in Section 10 that the web searches found nothing beyond [NSV], the survey and the project's own results is therefore wrong.
3. *Novelty.* Theorem 1 is new as far as we can tell in this uniform form with sharp order. New in substance are the lower bound for 1 < T ≤ R and the range of T close to R²/log R. Theorem 2 is new as far as we can tell.
4. *K3, claim ledger.* Theorem 2, lower bound: [proved]. The target `neighbour-tail-lower` is verified (22 December 2026, 05:01 PT), and the auditor and the recorder checked the passage from its Section 9 to Fact 5 at the end of Section 6.
5. *Complement (both checkers).* For T ≥ R²/log R, −log P{|B_z∖D(a_z,R)| ≥ e^{−T}} is of the order R(log R)^{3/2}: the event contains the one for R²/log R and implies diam B_z ≥ R; use Theorem 1 and [NSV], Theorem 1.3. So for all R ≥ 2, T ≥ 1 the order is R⁴T^{−3/2} + R(log R)^{3/2}.
