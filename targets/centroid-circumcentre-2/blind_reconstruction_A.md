Curated by Paata Ivanisvili

# N121, second target: blind reconstruction A (level 1)

All times are Pacific time, 22 December 2026. Statements read 05:31; complete proofs 05:44; numerical checks 05:45–06:01; first version of this file 05:55. The hint file was not opened. No literature was consulted before the proofs below were on file (see §§9, 10).

## Verdicts

| Statement | Verdict | Proof | Remark |
|---|---|---|---|
| Theorem 1, inequality (d ≥ 3) | VALID | §3 | follows from Theorem 1'; strictness uses d ≥ 3 |
| Theorem 1, optimality for every d ≥ 3 | VALID | §3 | explicit family |
| Theorem 1', bound for s(K) | VALID | §1 | pairing of support function values |
| Theorem 1', bound for c(∂K) | VALID | §2 | layer-cake functions; shears |
| Theorem 1', last sentence | VALID | §2 | the same Proposition 2.1 with τ = 1 |
| Theorem 2 (d ≥ 2) | VALID | §§4, 5 | one-dimensional inequality (Lemma 4.4) and bisection |
| Theorem 3, both inequalities (d ≥ 2) | VALID | §6 | from Theorem 2 |
| Theorem 3, optimality for every d ≥ 2 | VALID | §6 | thin wedges |

No correction of the statements is needed. The proofs are self-contained up to the following standard facts: Fubini's theorem; the area and coarea formulas for Lipschitz maps on the boundary of a convex body; Chebyshev's inequality (∫FH dν ≤ ∫F dν∫H dν for a probability measure ν on an interval, F bounded and nonincreasing, H bounded and nondecreasing); the Brunn–Minkowski inequality |(1−λ)X+λY|^{1/k} ≥ (1−λ)|X|^{1/k}+λ|Y|^{1/k} for nonempty bounded convex sets X, Y ⊂ R^k and 0 ≤ λ ≤ 1.

## 0. Conventions and reductions

N = d−1. Points of R^d are x = (t,x') with t ∈ R, x' ∈ R^N; e_1 is the first coordinate vector. |·| is Lebesgue measure of the proper dimension; a point has measure 1 in dimension 0. The index 1 denotes the first coordinate: s_1 = ⟨s(K),e_1⟩, c_1(K) = ⟨c(K),e_1⟩, c_1(∂K) = ⟨c(∂K),e_1⟩.

**0.1. Normalization.** The points s(K), c(K), c(∂K) are equivariant under similarities x ↦ λRx+p (λ > 0, R orthogonal). For s this follows from h_{λRK+p}(θ) = λh_K(R^{−1}θ)+⟨p,θ⟩ and d∫θ_iθ_j dσ = δ_{ij}. So for given K and u we may assume u = e_1 and that the projection of K to the first axis is [0,1]; then w_K(u) = 1. The reflection (t,x') ↦ (1−t,x') maps first coordinates c to 1−c. So for Theorems 1 and 2 it suffices to bound the difference with one sign, for all bodies.

**0.2. Chords parallel to e_1.** Let K have the projection [0,1] to the first axis, let D ⊂ R^N be the projection of K along e_1. Then

 K = {(t,x'): x' ∈ D, b(x') ≤ t ≤ a(x')}, 0 ≤ b ≤ a ≤ 1,

with a concave and b convex on D; a and b are continuous in int D, and a > b there (a−b is concave, nonnegative and not identically zero). Put

 M(K) = (1/(2|D|))∫_D(a+b)dx'.

**Lemma 0.** For v ∈ R^N let A_v(t,x') = (t,x'−tv). Then c_1(∂K) is a weighted mean (positive weights, total weight 1) of the numbers M(A_vK), v ∈ R^N.

*Proof.* Let θ = (θ_1,θ') be a unit vector with θ_1 ≠ 0 and D_θ = K|θ^⊥ the orthogonal projection. Every line y+Rθ with y in the relative interior of D_θ meets ∂K in exactly two points x_±(y). At a boundary point with a unique normal ν whose projection lies in the relative boundary of D_θ we have ν ⊥ θ, because a supporting hyperplane of D_θ, extended parallel to θ, supports K. The area formula for the projection ∂K → θ^⊥, whose Jacobian is |⟨ν,θ⟩|, gives for bounded Borel functions F on ∂K

 ∫_{∂K}F|⟨ν,θ⟩|dH^{d−1} = ∫_{D_θ}(F(x_+)+F(x_−))dy.

Integrate over θ. The number ∫|⟨ν,θ⟩|dσ(θ) is positive and does not depend on ν. With F = 1 and F = t we get

 c_1(∂K) = ∫|D_θ|M_θ dσ(θ)/∫|D_θ|dσ(θ), M_θ = (1/(2|D_θ|))∫_{D_θ}(t(x_+(y))+t(x_−(y)))dy.

The set θ_1 = 0 is a null set. For θ_1 ≠ 0 let v = θ'/θ_1. The linear map A_v keeps the first coordinate and maps θ to θ_1e_1. So it maps the lines parallel to θ which meet K to the lines parallel to e_1 which meet A_vK, and the induced linear isomorphism θ^⊥ ≅ R^d/Rθ → R^d/Re_1 ≅ R^N multiplies Lebesgue measure by a constant. Hence M_θ = M(A_vK). ∎

The maps A_v change neither the projection to the first axis nor |K|, c_1(K). They translate the slices, (A_vK)_t = K_t−tv, so

 (0.1) w_{(A_vK)_t}(ω) = w_{K_t}(ω) for all t and ω.

Therefore: a lower bound for M(K) in terms of the functions t ↦ w_{K_t}(ω) is also a lower bound for c_1(∂K), and a bound |M(K)−c_1(K)| ≤ C for all bodies with projection [0,1] implies |c_1(∂K)−c_1(K)| ≤ C for these bodies.

**0.3. The number T.** For a unit vector ω ∈ R^N put φ_ω(t) = w_{K_t}(ω) = h_{K_t}(ω)+h_{K_t}(−ω). Since (1−λ)K_t+λK_r ⊂ K_{(1−λ)t+λr}, both terms are concave in t ∈ [0,1]; they are upper semicontinuous since K is compact. A concave function on a compact interval is lower semicontinuous, so both terms are continuous on [0,1]. Let T_ω be the smallest maximum point of φ_ω. By concavity φ_ω is strictly increasing on [0,T_ω] and nonincreasing on [T_ω,1]. So φ_ω is nonincreasing on [T',1] if and only if T' ≥ T_ω. Hence the smallest number T of Theorem 1' exists, and T = sup_ω T_ω.

## 1. Theorem 1': the bound for the Steiner point

Let θ = (α,θ') be a unit vector, α > 0, θ' ≠ 0, and

 Δ(θ) = h_K(α,θ')+h_K(α,−θ')−h_K(−α,θ')−h_K(−α,−θ').

By the symmetries of σ, s_1 = d∫h_K(θ)θ_1dσ = (d/2)∫_{θ_1>0}θ_1Δ(θ)dσ. As ∫_{θ_1>0}θ_1²dσ = 1/(2d), the bound s_1 ≤ (1+T)/2 follows from

 (1.1) Δ(θ) ≤ 2(1+T)α.

*Proof of (1.1).* Let ρ = |θ'|, ω = θ'/ρ, f(t) = h_{K_t}(ω), g(t) = h_{K_t}(−ω); f, g are concave, and φ_ω = f+g is nonincreasing on [T,1]. We have h_K(±α,θ') = max_t[±αt+ρf(t)] and h_K(±α,−θ') = max_t[±αt+ρg(t)]. Let s and t be maximum points for h_K(α,θ') and h_K(α,−θ'). For all s',t' ∈ [0,1], the values at s' and t' are lower bounds for h_K(−α,θ') and h_K(−α,−θ'), so

 (1.2) Δ(θ) ≤ α(s+t+s'+t')+ρ[f(s)+g(t)−f(s')−g(t')].

*Case s+t ≤ 1+T.* Take s' = s, t' = t. Then (1.2) gives Δ(θ) ≤ 2α(s+t) ≤ 2(1+T)α.

*Case s+t > 1+T.* Take s' = 1+T−t and t' = 1+T−s. As s,t ≤ 1, we have s',t' ≥ T; also s' < s and t' < t, and t'−s' = t−s. So s,t,s',t' ∈ [T,1] and s+t+s'+t' = 2(1+T). It remains to see that the bracket in (1.2) is ≤ 0. If δ = t−s ≥ 0, then

 f(s')+g(t')−f(s)−g(t) = [φ_ω(s')−φ_ω(s)]+[(g(s'+δ)−g(s'))−(g(s+δ)−g(s))] ≥ 0,

the first bracket because φ_ω is nonincreasing on [T,1], the second because increments of a concave function over intervals of equal length decrease. If δ = s−t ≥ 0, then in the same way it is [φ_ω(t')−φ_ω(t)]+[(f(t'+δ)−f(t'))−(f(t+δ)−f(t))] ≥ 0. ∎

This proves ⟨s(K),e_1⟩ ≤ (1+T)/2 for all d ≥ 2.

## 2. Theorem 1': the bounds for the boundary centroid

**Proposition 2.1.** Let the projection of K to the first axis be [0,1], let τ ∈ (0,1], and suppose that for some unit vector ω ∈ R^N the function φ(t) = w_{K_t}(ω) is nondecreasing on [0,τ]. Then M(K) ≥ τ/(2N).

*Proof.* For t ∈ [0,1] let D^t = {x' ∈ D: a(x') ≥ t} = ∪_{r≥t}K_r, the projection of the convex set K ∩ {x_1 ≥ t}, and

 A(t) = |D^t|, B(t) = |{x' ∈ D: b(x') > t}|.

Both functions are nonincreasing, B ≤ A ≤ |D|, A(0) = |D|, |K_t| = A(t)−B(t), and ∫_D(a+b)dx' = ∫_0^1(A+B)dt. We have to show

 (2.1) ∫_0^1(A+B)dt ≥ (τ/N)|D|.

*A segment.* φ(τ) > 0: for τ < 1 the slice K_τ has interior points, and for τ = 1 we have φ(1) ≥ φ(1/2) > 0. Take p,q ∈ K_τ with ⟨p−q,ω⟩ = φ(τ), I = [q,p], i = (p−q)/|p−q|; so ⟨i,ω⟩ > 0 and |I| = φ(τ)/⟨i,ω⟩. If s ≤ τ, a chord of K_s parallel to i of length L satisfies L⟨i,ω⟩ ≤ φ(s) ≤ φ(τ), so L ≤ |I|. By Fubini's theorem and K_s ⊂ D^s,

 (2.2) A(s)−B(s) = |K_s| ≤ |I|·|D^s|i^⊥|, 0 ≤ s ≤ τ,

where D^s|i^⊥ is the projection along i (a point with measure 1 if N = 1).

*Growth.* Let 0 ≤ s < r < τ and λ = (r−s)/(τ−s) ∈ (0,1). Then D^r ⊃ (1−λ)D^s+λI: if (s',x) ∈ K with s' ≥ s and z ∈ I, then ((1−λ)s'+λτ,(1−λ)x+λz) ∈ K and (1−λ)s'+λτ ≥ r. For a compact convex set C ⊂ R^N and a segment J parallel to i, |C+J| = |C|+|J||C|i^⊥| (every chord parallel to i becomes longer by |J|). With (2.2),

 (2.3) A(r) ≥ (1−λ)^N A(s)+λ(1−λ)^{N−1}|I||D^s|i^⊥| ≥ (1−λ)^{N−1}[(1−λ)A(s)+λ(A(s)−B(s))] = (1−λ)^{N−1}(A(s)−λB(s)).

*An almost monotone quantity.* For s ∈ [0,τ) let E(s) = ∫_s^1(A+B)dt−((τ−s)/N)A(s). As τ−r = (1−λ)(τ−s), (2.3) and (1−λ)^N ≥ 1−Nλ give

 (τ−r)A(r)/N−(τ−s)A(s)/N ≥ ((τ−s)/N)[(1−Nλ)(A(s)−λB(s))−A(s)] ≥ −(τ−s)λ[A(s)+B(s)/N] = −(r−s)[A(s)+B(s)/N].

Since A+B is nonincreasing, ∫_s^r(A+B)dt ≥ (r−s)(A(r)+B(r)). Adding both,

 (2.4) E(s)−E(r) ≥ (r−s)[(A+B)(r)−(A+B)(s)].

Let k ≥ 1, ε = τ/(k+1), s_j = jε. The sum of (2.4) over the pairs (s_j,s_{j+1}), 0 ≤ j < k, telescopes: E(0) ≥ E(s_k)−ε(A+B)(0) ≥ E(s_k)−2ε|D|. Also E(s_k) ≥ −((τ−s_k)/N)A(s_k) ≥ −ε|D|. So E(0) ≥ −3ε|D| for every k, that is E(0) ≥ 0. This is (2.1). ∎

**Theorem 1', second inequality.** Let ω be a unit vector with T_ω > 0. By 0.3 the function φ_ω is nondecreasing on [0,T_ω]. By (0.1) the same holds for all bodies A_vK. Proposition 2.1 with τ = T_ω gives M(A_vK) ≥ T_ω/(2(d−1)) for all v ∈ R^N, and Lemma 0 gives c_1(∂K) ≥ T_ω/(2(d−1)). Take the supremum over ω. ∎

**Theorem 1', last sentence.** If φ_ω is nondecreasing on [0,1], apply Proposition 2.1 with τ = 1 to the bodies A_vK, and Lemma 0. ∎

More precisely, the argument gives c_1(∂K) ≥ T^+/(2(d−1)), where T^+ is the supremum over ω of the *largest* maximum points of φ_ω.

## 3. Theorem 1

**The inequality.** Let d ≥ 3 and let K be normalized as in 0.1. By Theorem 1'

 (3.1) s_1−c_1(∂K) ≤ (1+T)/2−T/(2(d−1)) = 1/2+((d−2)/(2(d−1)))T ≤ (2d−3)/(2d−2).

The last inequality is strict if T < 1, because d ≥ 3. If T = 1, use s_1 < 1: for θ_1 = α > 0, h_K(α,θ')−h_K(−α,θ') ≤ 2αt ≤ 2α, where t is a maximum point for the first term; so s_1 = d∫_{θ_1>0}θ_1[h_K(θ_1,θ')−h_K(−θ_1,θ')]dσ ≤ 1; for θ = e_1 the left side is 1 < 2, so by continuity the inequality is strict on an open set, and s_1 < 1. Hence s_1−c_1(∂K) < 1−1/(2(d−1)) = (2d−3)/(2d−2). The reflected body gives the other sign. ∎

**Optimality for every d ≥ 3.** Let r > 0, R ≥ 1, ε = R^{−1/2} and

 K = K_{r,R} = {(t,y,z) ∈ R×R^{d−2}×R: 0 ≤ t ≤ 1, |y| ≤ (1−t)r, |z| ≤ (R/2)(1+εt)}.

This is a convex body with projection [0,1] to the first axis.

*Steiner point.* For θ = (θ_1,η,ζ), h_K(θ) is the maximum over t ∈ [0,1] of a function that is affine in t, so h_K(θ) = max{r|η|+(R/2)|ζ|, H(θ)}, H(θ) = θ_1+(R/2)(1+ε)|ζ|. Hence 0 ≤ h_K−H ≤ r+1, and h_K = H if ε(R/2)|ζ| ≥ r+1, that is if |ζ| ≥ 2(r+1)R^{−1/2}. By symmetry d∫H(θ)θ_1dσ = 1. So |s_1−1| ≤ d(r+1)σ{|ζ| < 2(r+1)R^{−1/2}} → 0 as R → ∞.

*Boundary centroid.* Let C_r = {(t,y): 0 ≤ t ≤ 1, |y| ≤ (1−t)r} ⊂ R^{d−1}. The part |z| < R/2 of ∂K is ∂C_r×(−R/2,R/2), of area R|∂C_r|. The rest of ∂K consists of a part of the lateral surface with area ≤ Rε|∂C_r| and of two faces of area |C_r|(1+(Rε/2)²)^{1/2} each; together O(R^{1/2}). So c_1(∂K) → c_1(∂C_r) as R → ∞. With κ the volume of the unit ball of R^{d−2}, the base t = 0 of C_r has measure κr^{d−2}; the lateral surface has the density (d−2)κ((1−t)r)^{d−3}(1+r²)^{1/2} in t, so its measure is κr^{d−2}(1+r^{−2})^{1/2} and the mean of t on it is (d−2)∫_0^1t(1−t)^{d−3}dt = 1/(d−1). Hence

 c_1(∂C_r) = [(1+r^{−2})^{1/2}/(1+(1+r^{−2})^{1/2})]·1/(d−1) → 1/(2(d−1)) as r → ∞.

So s_1−c_1(∂K) comes arbitrarily close to 1−1/(2(d−1)) = (2d−3)/(2d−2), while w_K(e_1) = 1. ∎

## 4. One-dimensional inequalities

Let 𝓜_d be the set of all probability measures μ on [0,1] with a density proportional to ρ^{d−2}, where ρ ≥ 0 is a concave function on [0,1], ρ ≢ 0; for d = 2 the set consists of Lebesgue measure only. If μ ∈ 𝓜_d and J ⊂ [0,1] is an interval of positive length, then μ(J) > 0, and the conditional measure μ(·|J), transported to [0,1] by an increasing or decreasing affine bijection J → [0,1], is again in 𝓜_d. E, Var, Cov refer to μ; s denotes the coordinate function on [0,1].

If ρ = ℓ is affine, then I_2(ℓ)/I_1(ℓ)−I_1(ℓ)/I_0(ℓ) = E(s²)/E(s)−E(s) = Var(s)/E(s). So D_d is the maximum of Var(s)/E(s) over the measures in 𝓜_d with affine ρ. (It exists: up to a factor, ℓ = (1−λ)(1−s)+λs with λ ∈ [0,1], and the quotient is continuous in λ.) For ℓ ≡ 1 we get

 (4.1) D_d ≥ (1/12)/(1/2) = 1/6.

**Lemma 4.1.** For μ ∈ 𝓜_d: Var(s) ≤ D_dE(s) and Var(s) ≤ D_dE(1−s).

*Proof.* The second inequality is the first one for the reflected measure. Let n = d−2; for n = 0 there is nothing to prove. Let n ≥ 1, m = E(s), and for λ ∈ [0,1] let ν_λ be the probability measure with density p_λ proportional to ℓ_λ^n, ℓ_λ = (1−λ)(1−s)+λs.

*There is λ with E_{ν_λ}(s) = m.* The mean of ν_λ is continuous in λ and equals 1/(n+2) for λ = 0 and (n+1)/(n+2) for λ = 1. So we need 1/(n+2) ≤ m ≤ (n+1)/(n+2). Let p = (cρ)^n be the density of μ and p_0 = (c_0(1−s))^n. The function cρ−c_0(1−s) is concave and ≥ 0 at s = 1, so it is negative at most on an interval with left end point 0, and nonnegative on the rest. Thus p−p_0 has the sign pattern −,+ and integral 0, so m ≥ E_{ν_0}(s). By reflection m ≤ E_{ν_1}(s).

*Comparison.* For this λ let p_λ = (c_λℓ_λ)^n. The function cρ−c_λℓ_λ is concave, and it is ≥ 0 somewhere in [0,1], since p and p_λ have the same integral. So up to end points {p ≥ p_λ} is an interval with end points α ≤ β, and (p−p_λ)(s−α)(s−β) ≤ 0 almost everywhere. Since p and p_λ have the same integral and the same mean, ∫(p−p_λ)s²ds ≤ 0. So Var_μ(s) ≤ Var_{ν_λ}(s) ≤ D_dE_{ν_λ}(s) = D_dE_μ(s). ∎

**Lemma 4.2.** Let L ≥ 0 be concave on [0,1], g affine on [0,1] with |g(1)−g(0)| ≤ 1, μ ∈ 𝓜_d. Then |Cov(g,L)| ≤ D_dE(L).

*Proof.* As g = g(0)+(g(1)−g(0))s, we need |Cov(s,L)| ≤ D_dE(L). Since L is concave and L(0) ≥ 0, L(s)/s is nonincreasing on (0,1]. Chebyshev's inequality for the probability measure s dμ/E(s), the nonincreasing function L(s)/s and the increasing function s (L(s)/s may be unbounded at 0, but it is integrable with respect to s dμ; truncate it) gives

 E(sL)/E(s) ≤ (E(L)/E(s))·(E(s²)/E(s)),

so Cov(s,L) = E(sL)−E(s)E(L) ≤ E(L)[E(s²)/E(s)−E(s)] = E(L)Var(s)/E(s) ≤ D_dE(L) by Lemma 4.1. The reflection s ↦ 1−s gives −Cov(s,L) = Cov(1−s,L) ≤ D_dE(L). ∎

**Lemma 4.3.** Let S: [0,1] → [0,1] be concave and μ ∈ 𝓜_d. Then Var(S) ≤ (1/3)E(S) ≤ 2D_dE(S).

*Proof.* The second inequality is (4.1). Let G(x) = μ(S ≥ x), 0 ≤ x ≤ 1; so G(0) = 1, E(S) = ∫_0^1G dx and E(S²) = 2∫_0^1xG dx.

*log G is concave on [0,1] (values in [−∞,0]).* Let Q be the cube [0,1]^{d−2} (a point if d = 2). The sets Q_x = {(s,y): S(s) ≥ x, y ∈ ρ(s)Q} ⊂ R^{d−1} satisfy (1−λ)Q_x+λQ_{x'} ⊂ Q_{(1−λ)x+λx'}, since S and ρ are concave and Q is convex with 0 ∈ Q. By the Brunn–Minkowski inequality |Q_x|^{1/(d−1)} is concave where Q_x ≠ ∅, and |Q_x| is a constant multiple of G(x).

*Comparison with an exponential.* Let e = E(S). If e = 0 or e = 1, then S is constant almost everywhere and Var(S) = 0. If 0 < e < 1, there is κ > 0 with ∫_0^1e^{−κx}dx = (1−e^{−κ})/κ = e. The function log G(x)+κx is concave and vanishes at x = 0; so if it is positive at a point, it is positive on the whole interval from 0 to this point. Hence there is x_0 ∈ [0,1] with G ≥ e^{−κx} on (0,x_0) and G ≤ e^{−κx} on (x_0,1). As the integrals agree, ∫x(G−e^{−κx})dx = ∫(x−x_0)(G−e^{−κx})dx ≤ 0. Therefore

 Var(S) ≤ 2∫_0^1xe^{−κx}dx−e² = 2(1−(1+κ)e^{−κ})/κ²−(1−e^{−κ})²/κ² = 2e^{−κ}(sinh κ−κ)/κ²,

and Var(S)/E(S) ≤ 2(sinh κ−κ)/(κ(e^κ−1)). This is ≤ 1/3 because, by power series,

 κ(e^κ−1)−6(sinh κ−κ) = κ²−κ³/2+κ⁴/6−κ⁵/120+κ⁶/120+Σ_{k≥3}((2k−5)/(2k+1)!)κ^{2k+1}+Σ_{k≥4}κ^{2k}/(2k−1)!
 ≥ κ²[1−κ/2+κ²/6−κ³/120+κ⁴/120] > 0.

(For the last step: if κ ≥ 1, then κ⁴ ≥ κ³, and 1−κ/2+κ²/6 > 0 since its discriminant 1/4−2/3 is negative; if κ < 1, then 1−κ/2 > 0 and κ²/6 ≥ κ³/120.) ∎

**Lemma 4.4 (main one-dimensional inequality).** Let a, b be continuous on [0,1], a concave, b convex, 0 ≤ b ≤ a ≤ 1, and μ ∈ 𝓜_d. Then

 Var(a)−Var(b) ≤ 2D_dE(a−b).

*Proof.* Let g be the chord of a: g(s) = (1−s)a(0)+sa(1). Then g ≤ a, and b(s) ≤ (1−s)b(0)+sb(1) ≤ g(s). So b ≤ g ≤ a, and it suffices to show

 (i) Var(g)−Var(b) ≤ 2D_dE(g−b), (ii) Var(a)−Var(g) ≤ 2D_dE(a−g).

*(i).* L = g−b is concave and ≥ 0, and g takes its values in [0,1]. As b = g−L, Var(g)−Var(b) = 2Cov(g,L)−Var(L) ≤ 2D_dE(L) by Lemma 4.2.

*(ii).* Let D > D_d and J(f) = Var(f)−2D·E(f). We show J(a) ≤ J(g); then let D ↓ D_d.

*(ii.1) A family of functions.* For 0 ≤ q ≤ p ≤ 1 let a_{q,p} be the function that is equal to a on [q,p]∪{0,1} and affine on [0,q] and on [p,1]. It is concave and continuous, a_{0,1} = a, and it depends continuously on (q,p) in the supremum norm. So Φ(q,p) = J(a_{q,p}) is continuous on the triangle 0 ≤ q ≤ p ≤ 1. *Claim: there is q with J(a) ≤ J(a_{q,q}).*

Let q < p, f = a_{q,p}, let A_0 be the mean of f over [0,q] with respect to μ (A_0 = a(0) if q = 0), and A_1 the mean of f over [p,1] (A_1 = a(1) if p = 1). Then E(f) ≥ min(A_0,A_1) =: m. Indeed f takes the value A_0 at a point of [0,q] and the value A_1 at a point of [p,1]; by concavity f ≥ m between these points, in particular on [q,p]; now take the mean over [0,q], [q,p], [p,1].

Suppose E(f) ≥ A_0. For q' ∈ (q,p) let f' = a_{q',p} and η = f−f'. Then η ≥ 0, η = 0 on [q',1], and

 (4.2) J(f)−J(f') = E(η(f+f'))−E(η)E(f+f')−2D·E(η).

If E(η) = 0, then J(f) = J(f'). Otherwise J(f)−J(f') = E(η)·[E(η(f+f'))/E(η)−E(f+f')−2D]. We claim that the bracket is negative if q' is close to q.

* If q > 0: on [0,q'] the function η is concave (f is concave and f' affine there), it vanishes at 0, and it is affine on [0,q]. So η(s) = κs on [0,q] and 0 ≤ η(s) ≤ κs on [q,q'], where κ = κ(q') > 0. Since f' → f uniformly as q' ↓ q, E(η(f+f'))/E(η) → 2E_q(sf)/E_q(s), where E_q is the mean with respect to the conditional measure on [0,q]. On [0,q] we have f = f(0)+(f(q)−f(0))s/q, so

  E_q(sf)/E_q(s) = E_q(f)+Cov_q(s,f)/E_q(s) = A_0+(f(q)−f(0))·Var_q(s/q)/E_q(s/q) ≤ A_0+D_d,

  by Lemma 4.1 for the conditional measure and |f(q)−f(0)| ≤ 1.
* If q = 0: η = 0 outside [0,q'], so E(η(f+f'))/E(η) → 2a(0) = 2A_0.

In both cases the upper limit of the bracket is ≤ 2(A_0+D_d)−2E(f)−2D ≤ 2(D_d−D) < 0.

So if E(f) ≥ A_0, then Φ(q',p) ≥ Φ(q,p) for all q' > q close to q. By symmetry, if E(f) ≥ A_1, then Φ(q,p') ≥ Φ(q,p) for all p' < p close to p. Now choose among the maximum points of Φ one with minimal p−q (the set of maximum points is compact). If q < p, we have just found another maximum point with a smaller difference, a contradiction. So q = p, and J(a) = Φ(0,1) ≤ Φ(q,q) = J(a_{q,q}).

*(ii.2) Triangles.* If q ∈ {0,1}, then a_{q,q} = g and we are done. Let 0 < q < 1 and let S_q be the function which is affine on [0,q] and on [q,1] with S_q(0) = S_q(1) = 0, S_q(q) = 1. Then a_{q,q} = g+hS_q with h = a(q)−g(q) ≥ 0. If h = 0, we are done. By the reflection s ↦ 1−s we may assume β = a(1)−a(0) ≥ 0; so β ∈ [0,1], and h ≤ 1−g(q) = 1−a(0)−βq ≤ 1−βq. Therefore

 J(g+hS_q)−J(g) = h[hVar(S_q)+2βCov(s,S_q)−2D·E(S_q)] ≤ hΨ(β), Ψ(β) = (1−βq)Var(S_q)+2βCov(s,S_q)−2D·E(S_q).

Ψ is affine in β, so it suffices that Ψ(0) ≤ 0 and Ψ(1) ≤ 0.

* Ψ(0) = Var(S_q)−2D·E(S_q) ≤ 0 by Lemma 4.3.
* Let m_q(s) = min(1,s/q), 0 < q ≤ 1; m_1 = s. Since s+(1−q)S_q = m_q, (1−q)Ψ(1) = J(m_q)−J(m_1). For 0 < q < q' < 1 the function m_{q'} arises from f = m_q by the operation of (ii.1): it is affine on [0,q'] and equal to 1 = m_q on [q',1]. Moreover E(m_q) ≥ A_0 = E_q(m_q), because m_q = 1 on [q,1]. So (ii.1) shows: for every q ∈ (0,1), J(m_{q'}) ≥ J(m_q) for all q' > q close to q. As q ↦ J(m_q) is continuous on (0,1], its maximum over [q,1] is attained at 1 (consider the largest maximum point). Hence J(m_q) ≤ J(m_1) and Ψ(1) ≤ 0. ∎

## 5. Theorem 2

By 0.1 and the consequence of Lemma 0 it suffices to prove:

**Proposition 5.1.** If the projection of K to the first axis is [0,1], then |M(K)−c_1(K)| ≤ D_d.

*Proof.* Let E_D, Var_D be mean and variance with respect to the uniform probability measure on D ⊂ R^N. Then

 (5.1) c_1(K)−M(K) = E_D(a²−b²)/(2E_D(a−b))−E_D(a+b)/2 = [Var_D(a)−Var_D(b)]/(2E_D(a−b)).

The reflected body has a* = 1−b, b* = 1−a, and the sign of (5.1) changes. So it suffices to show c_1(K)−M(K) ≤ D_d for all K.

*d = 2.* D is a compact interval, a and b are continuous on D (concave and upper semicontinuous, respectively convex and lower semicontinuous, on a compact interval). After an affine change of variable, (5.1) and Lemma 4.4 for Lebesgue measure give the claim.

*d ≥ 3.* Suppose c_1(K)−M(K) > D_d. Choose c < c_1(K) and C > M(K) with c−C > D_d. The functions

 f_1 = (a²−b²)/2−c(a−b), f_2 = C−(a+b)/2

are bounded on D and continuous in int D, and ∫_Df_1 > 0, ∫_Df_2 > 0. Hence there is a convex body P ⊂ int D (a homothetic copy of D) with ∫_Pf_i > 0, i = 1,2, and then δ > 0 with ∫_P(f_i−δ) > 0. Lemma 5.2 below, applied to F_i = f_i−δ, gives a probability measure m on P with ∫f_i dm ≥ δ > 0, i = 1,2. As a > b on P,

 ∫(a²−b²)dm/(2∫(a−b)dm) > c, ∫(a+b)dm/2 < C, so [Var_m(a)−Var_m(b)]/(2E_m(a−b)) > c−C > D_d.

If m is a point mass, the left side is 0, a contradiction. Otherwise m lives on a segment and, after an affine map of this segment to [0,1], belongs to 𝓜_d; the restrictions of a and b to the segment are continuous, concave respectively convex, and 0 ≤ b ≤ a ≤ 1. This contradicts Lemma 4.4. ∎

**Lemma 5.2 (bisection).** Let N ≥ 2, P ⊂ R^N a convex body, F_1, F_2 continuous on P with ∫_PF_i > 0. Then there is a probability measure m on P with ∫F_1dm ≥ 0 and ∫F_2dm ≥ 0 which is a point mass or lives on a segment [p,q] ⊂ P, p ≠ q, where it has a density proportional to ρ^{N−1} with respect to length, ρ ≥ 0 concave on [p,q].

*Proof.* (This is the method of Lovász and Simonovits; I give the proof because only this simple form is needed.)

*One bisection.* Let P' be a convex body with ∫_{P'}F_i > 0 and Λ an (N−2)-dimensional affine subspace that meets int P'. Turn a half-space whose boundary contains Λ by the angle π about Λ. The integral of F_1 over the intersection with P', minus ½∫_{P'}F_1, is continuous in the angle and changes its sign. So there is a hyperplane H ⊃ Λ with ∫F_1 = ½∫_{P'}F_1 > 0 over both halves of P'. For at least one half ∫F_2 > 0. This half is again a convex body.

*Iteration.* Let Λ_1, Λ_2, … be an enumeration of all subspaces {x_j = r, x_k = r'}, j < k, r,r' ∈ Q. Put P_0 = P. If Λ_i meets int P_{i−1}, let P_i be the half of P_{i−1} given by the bisection with Λ_i; otherwise P_i = P_{i−1}. Let P_∞ = ∩P_i, a nonempty compact convex set. *dim P_∞ ≤ 1:* if dim P_∞ ≥ 2, then for some pair j < k the projection π_{jk}P_∞ to the (x_j,x_k)-plane has interior points; let (r,r') be a rational one and Λ_i = {x_j = r, x_k = r'}. As (r,r') ∈ int π_{jk}P_{i−1} = π_{jk}(int P_{i−1}), Λ_i meets int P_{i−1}. So P_i, and with it P_∞, lies on one side of a hyperplane H ⊃ Λ_i. Such an H is the preimage under π_{jk} of a line through (r,r'). So π_{jk}P_∞ lies on one side of a line through its interior point (r,r'), a contradiction.

*Limit.* By construction ∫_{P_i}F_1 > 0 and ∫_{P_i}F_2 > 0 for all i. Let m be a weak limit point of the uniform probability measures m_i on P_i. Then m lives on P_∞, ∫F_1dm ≥ 0 and ∫F_2dm ≥ 0. If P_∞ is a point, we are done. Let P_∞ = [p,q], L = |q−p| > 0, and let π be the orthogonal projection to the line through p and q, identified with R such that π(p) = 0, π(q) = L. The interval π(P_i) = [α_i,β_i] contains [0,L] and converges to it. By the Brunn–Minkowski inequality π_*m_i has a density ρ_i^{N−1} with ρ_i concave on [α_i,β_i]; ρ_i is upper semicontinuous, since P_i is compact. If ρ_i attains its maximum at t_i, comparison with the two affine functions on [α_i,t_i] and [t_i,β_i] that vanish at α_i, β_i and equal sup ρ_i at t_i gives 1 = ∫ρ_i^{N−1} ≥ (sup ρ_i)^{N−1}(β_i−α_i)/N. So the ρ_i are uniformly bounded. Bounded concave functions are locally uniformly Lipschitz in (0,L), so a subsequence converges locally uniformly in (0,L) to a concave function ρ ≥ 0. By the uniform bound no mass is lost at the ends, and m = π_*m (on the segment) has the density ρ^{N−1}. ∎

*Remark.* With the localization lemma in the form of Lovász–Simonovits one gets needles with affine ρ at once, and then Lemma 4.1 is not needed. The version above needs no imported theorem except the Brunn–Minkowski inequality.

**Theorem 2** follows: |c_1(∂K)−c_1(K)| ≤ D_d for normalized bodies, by Proposition 5.1 for all bodies A_vK (c_1(A_vK) = c_1(K)) and Lemma 0. ∎

## 6. Theorem 3

**The inequalities.** Both right sides are positive, so let c(∂K) ≠ c(K) and let u be the direction of c(∂K)−c(K). By Theorem 2, |c(∂K)−c(K)| = ⟨c(∂K)−c(K),u⟩ ≤ D_dw_K(u) ≤ D_d diam K. There are p,q ∈ K with ⟨p−q,u⟩ = w_K(u) > 0. Let I = [p,q] ⊂ K. Then w̄(I) = γ_d|p−q| ≥ γ_dw_K(u), and w_K ≥ w_I with strict inequality for θ ⊥ p−q (there w_I = 0 < w_K), hence on an open set. So w_K(u) ≤ w̄(I)/γ_d < w̄(K)/γ_d. ∎

**Optimality for every d ≥ 2.** *d = 2.* For the triangle K = {0 ≤ t ≤ 1, 0 ≤ z ≤ εt}, c_1(K) = 2/3, and c_1(∂K) → 1/2 as ε → 0 (two long sides with centroids at t = 1/2, and a side of length ε). So the lower limit of |c(∂K)−c(K)| is at least 1/6 = D_2.

*d ≥ 3.* Let ℓ be a maximizer in the definition of D_d, Q ⊂ R^{d−2} a cube with 0 ∈ Q, ε,δ > 0 small, and

 K = {(t,y,z) ∈ R×R^{d−2}×R: 0 ≤ t ≤ 1, y ∈ εℓ(t)Q, 0 ≤ z ≤ εδt}.

K is a convex body. |K_t| is proportional to tℓ(t)^{d−2}, so c_1(K) = I_2(ℓ)/I_1(ℓ). The face in {t = 1} has area O(ε^{d−1}). On the other faces the normal has first component ν_1 = O(ε), and by the coarea formula their area measure, projected to the t-axis, has the density ∫_{∂K_t}(1−ν_1²)^{−1/2}dH^{d−2} = ε^{d−2}(1+O(ε²))·[2|Q|ℓ(t)^{d−2}+δt|∂Q|ℓ(t)^{d−3}]. So as ε → 0, c_1(∂K) tends to the mean of t with respect to the density in brackets, and as δ → 0 this tends to I_1(ℓ)/I_0(ℓ). Now |c(∂K)−c(K)| ≥ |c_1(∂K)−c_1(K)|, and the right side tends to D_d if first ε → 0 and then δ → 0.

In both cases K converges to the segment [0,e_1] in the Hausdorff metric, so diam K → 1 and w̄(K) → γ_d. Therefore neither D_d in the first inequality nor D_d/γ_d in the second can be replaced by a smaller number. As w_K(e_1) = 1, the constant in Theorem 2 is optimal too. ∎

## 7. Special cases, and why the statements are not trivial

* **The constants.** For d = 3 normalize I_0 = 1, m = I_1; for affine ℓ then I_2 = m−1/6, with 1/3 ≤ m ≤ 2/3. So I_2/I_1−I_1/I_0 = 1−1/(6m)−m, with maximum 1−√(2/3) at m = 1/√6. This agrees with the statement, as does D_2 = 1/6. The trivial constant in Theorems 1 and 2 is 1 (both points lie in K).
* **Cylinders** [0,1]×Q: all width functions are constant, T = 0, s_1 = c_1(∂K) = 1/2. The first inequality of Theorem 1' is an equality, the second is trivial, and the last sentence applies (1/2 ≥ 1/(2(d−1)), equality for d = 2).
* **Cones with vertex at t = 0:** T = 1. **Cones with vertex at t = 1:** T = 0.
* **The last sentence of Theorem 1'** is not contained in the second inequality: for K = C_r×[−R/2,R/2] (C_r as in §3) all width functions are nonincreasing, so T = 0 and the second inequality is trivial; but the width in the direction z is constant, and the last sentence gives c_1(∂K) ≥ 1/(2(d−1)). Here c_1(∂K) → 1/(2(d−1)) as first R → ∞ and then r → ∞. So the constant in the last sentence is optimal for d ≥ 3; for d = 2 cylinders show it.
* **d = 2 in §2:** N = 1, the projection along i is a point with measure 1, (2.2) says |K_s| ≤ |K_τ|, and the proof goes through without change.
* **Where d ≥ 3 is used in Theorem 1:** only for the strict inequality in (3.1) for T < 1, and for the example. For d = 2 the same argument gives the bound 1/2·w_K(u); this is not claimed.
* **Slices of dimension < N** at t = 0 or t = 1 (φ_ω(0) = 0 or φ_ω(1) = 0) cause no problem: only φ(τ) > 0 is used in §2.
* **Thin bodies.** By (5.1), M(K)−c_1(K) for K close to the graph of an affine function g over D is −Cov(g,L)/E(L), L the length of the chords; so in the limit of thin bodies Theorem 2 is the inequality |Cov_D(g,L)| ≤ D_dE_D(L), the analogue of Lemma 4.2 on D. The extremal case is L proportional to g. This is the example of §6.

## 8. Numerical checks (evidence only)

Code in `code_blind_A/`; outputs in the `.txt` files with the same names.

* `check_1d.py`: D_2, …, D_8 = 0.166667, 0.183503, 0.189346, 0.192332, 0.194148, 0.195370, 0.196248. For random and for locally optimized piecewise linear a, b and affine ℓ, |Var a−Var b|/(2E(a−b)) stays below D_d for d = 2, 3, 4, 7.
* `check_1d_concave.py`: Lemmas 4.1–4.4 and the step (ii.1) for 20000 random concave weights and functions in each of the dimensions 2, 3, 4, 6, 10. No violation. The bounds of Lemmas 4.1 and 4.2 are nearly attained; the largest value of Var(S)/E(S) in Lemma 4.3 is 0.245, so the constant 1/3 there leaves room, which is all that is needed.
* `check_bodies.py`: 3100 random polytopes in dimensions 2, 3, 4 (sheared, tapered, flattened). No violation of Theorems 1, 1', 2 and of Propositions 2.1 and 5.1. The extremal families of §3 and §6 give 0.7462 for d = 3 (bound 0.75) and 0.8273 for d = 4 (bound 0.8333) in Theorem 1, and 0.16666, 0.18151, 0.18662 for d = 2, 3, 4 (bounds 0.16667, 0.18350, 0.18935) in Theorem 3. The first version of this script printed 0.1644 < 1/6 for one prism of aspect ratio 10^8 in dimension 4 (last sentence of Theorem 1'). This was a rounding error in Gram determinants. With determinants in scaled coordinates the value is 0.1667132 and agrees with the exact formula, which is coded next to it.

## 9. Literature (05:57–06:02, after the first version of this file was saved at 05:55)

* **Theorem 2 and the first half of Theorem 3, d = 2:** F. Nazarov, D. Ryabogin, V. Yaskin, *On the maximal distance between the centers of mass of a planar convex body and its boundary*, Discrete Comput. Geom. 73 (2025), 1016–1036 (arXiv:2305.15646). I read the introduction and the concluding remarks. The theorem is |⟨c(∂Ω)−c(Ω),θ⟩| ≤ w_Ω(θ)/6, as in the statement. The authors suspect the constant D_n in all dimensions and write that they do not see how to prove it.
* **The constants D_n** come from S. Myroshnychenko, K. Tatarko, V. Yaskin, arXiv:2212.14456: for a convex body K ⊂ R^n and a hyperplane H, |P_Hc(K)−c(P_HK)| ≤ D_nw_K(u), u the direction of this vector. In the notation of §5 this is |Cov_D(t,L)| ≤ D_dE_D(L) for the length L = a−b of the chords, where t is a linear function on the shadow; it is the analogue of Lemma 4.2 on D and the case of thin bodies in Theorem 2. Their formula for D_n and D_3 = 1−√(2/3) agree with the statements file.
* **Theorem 2 and the first half of Theorem 3, all d:** the 2026 preprint named in the statements file. Its text is forbidden for me, and I did not open it. For the disclosure see below. The one-paragraph public abstract of a talk on it says that the proof compares averages of midpoints of parallel chords and uses the localization lemma to reduce to a one-dimensional inequality. So §§0.2, 5 here follow the same outline, found independently; Theorem 2 must be credited to that preprint. I cannot say whether its one-dimensional argument is the one of Lemma 4.4.
* **The mean width inequality in Theorem 3** is a direct consequence of Theorem 2; I did not see it stated.
* **Theorems 1 and 1':** I found no source. The search was short (four queries). s(K) and c(∂K) are two of the curvature centroids of K. The classical papers on these, R. Schneider, *Krümmungsschwerpunkte konvexer Körper I, II*, Abh. Math. Sem. Univ. Hamburg 37 (1972), 112–132 and 204–217, and the older ones quoted there (Kubota 1918, Blaschke 1932, Bose and Roy 1935), were not accessible in full text. They should be checked before a claim of novelty.

No theorem from the literature is used in §§0–6 except the Brunn–Minkowski inequality for convex sets, Chebyshev's inequality for monotone functions, and the area and coarea formulas for Lipschitz maps.

## 10. Disclosure

* Level 1: only `blind_statements_A.md` and the rules were read. The hint file and all other files of the target folder, and the files forbidden in the task, were not opened. No git command was used for this task.
* The proofs of all statements were complete at 05:44 and on file at 05:55, before the first search at 05:57. Later changes of §§0–7 are clarifications of wording and one change of notation (the parameter v of the shears).
* The search tool showed excerpts of the forbidden preprint arXiv:2611.11635 at 05:57 (two searches) and at 05:58: its abstract, its introduction with the main theorem, and the first lines of its section on sharpness, where the family of thin bodies is the same as in §6. The tool also saved the full text to local files; I deleted these files without opening them and stopped searching. No excerpt contained a proof of the inequality. No text from a copy of this repository was shown.
