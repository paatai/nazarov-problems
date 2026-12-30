Curated by Paata Ivanisvili

# N121: |b−o| ≤ (d/(d+1))·R, and the sharp second order term for d → ∞ (constructor A, second text)

30 December 2026. **Status: complete proofs, own results, not audited.** This text is independent of the first one (`constructor_A.md`, md5 b837fbd3…); it replaces the upper bound in Theorem 2 there. Notation as there: K ⊂ ℝ^d a convex body, b the centroid of ∂K, o and R circumcentre and circumradius, B_d = sup |b−o|/R, c_n the sharp constant in |g−o| ≤ c_nR in ℝⁿ.

## 0. Claims

**Theorem 5.** For every d ≥ 2 and every convex body K ⊂ ℝ^d: |b−o| < (d/(d+1))·R.

**Corollary.** For every d ≥ 2: |b−o| < (1/√2)(d/(d+1))^{3/2}·diam K (Theorem 5 and Jung's inequality R ≤ (d/(2(d+1)))^{1/2}diam K).

**Theorem 6.** Let d ≥ 3. B_d = 1−1/d−((9/8)^{1/3}+o(1))·d^{−4/3} as d → ∞. The value c_{d−1} of thin cylinders has the same expansion. So thin cylinders, which are never optimal (Theorem 1 of the first text), are optimal up to o(d^{−4/3}).

Both follow from one inequality, (1.2) below. (Before: B_d ≤ 1−1/(2d) on the sheet; for the pair g, o the analogous bound |g−o| < (d/(d+1))R is the inequality of Minkowski and Radon.)

## 1. The basic inequality

Let o = 0, R = 1. ν is the outer unit normal, E the mean with respect to the normalized surface measure of ∂K, b = E x. Let p_1,…,p_m ∈ K, |p_j| = 1, λ_j > 0, Σλ_j = 1, Σλ_jp_j = 0 (contact points), P = conv{p_j}; so 0 ∈ P ⊂ K. Put
u(x) = ½(1−|x|²) ≥ 0 on K, σ² = E|x−b|².
(1.1) E⟨x,ν⟩ ≤ σ, and 0 ≤ ⟨x,ν⟩ ≤ 1 on ∂K.
Indeed 0 ∈ K, |x| ≤ 1, and E⟨x,ν⟩ = E⟨x−b,ν⟩ ≤ E|x−b|, because ∫_{∂K}ν dS = 0.

**Lemma 1.** For every Lipschitz map Y: ℝ^d → P of class C¹
(1.2) (d+1)E u ≥ 1−E⟨x,ν⟩²+E[u div_νY]−E⟨x,Y⟩+E[⟨x,ν⟩⟨Y,ν⟩], div_νY := div Y−⟨DY ν,ν⟩.
Moreover for every Lipschitz function 0 ≤ φ ≤ 1 with constant ℓ
(1.3) (d+1)E[φu] ≥ E φ−σ−2ℓE u.
*Proof.* Let K be smooth. For a C¹ field X the tangential divergence div_νX satisfies ∫_{∂K}div_νX dS = ∫_{∂K}H⟨X,ν⟩dS, H ≥ 0 the sum of the principal curvatures. Take X = u(x)(x−Y(x)). As Y(x) ∈ P ⊂ K, ⟨x−Y,ν⟩ ≥ 0, so E div_νX ≥ 0. Since ∇u = −x and |x|² = 1−2u,
div_ν(ux) = (d−1)u−|x|²+⟨x,ν⟩² = (d+1)u−1+⟨x,ν⟩², div_ν(uY) = u div_νY−⟨x,Y⟩+⟨x,ν⟩⟨Y,ν⟩.
This is (1.2). For (1.3) take X = φux, ⟨X,ν⟩ ≥ 0: div_νX = φ[(d+1)u−1+⟨x,ν⟩²]+u⟨∇φ,x⟩−u⟨∇φ,ν⟩⟨x,ν⟩, and use (1.1), |x| ≤ 1, |∇φ| ≤ ℓ. (Smooth φ first, then approximate.) General K: approximate K by smooth convex bodies K_i ⊃ K, K_i → K, in B(0,1+1/i) (for u take ½((1+1/i)²−|x|²)); the measures that dS induces on the pairs (x,ν) converge weakly. ∎

We also use, for every K,
(1.4) ½(1−|b|²) = E u+½σ², because E|x|² = |b|²+σ².

## 2. Proof of Theorem 5

(1.2) with Y = 0 ∈ P and (1.1) give (d+1)E u ≥ 1−E⟨x,ν⟩² ≥ 1−σ. By (1.4)
½(1−|b|²) ≥ (1−σ)/(d+1)+½σ² ≥ 1/(d+1)−1/(2(d+1)²) = (2d+1)/(2(d+1)²),
so |b|² ≤ 1−(2d+1)/(d+1)² = d²/(d+1)². Equality would imply E|x−b| = σ = 1/(d+1), so |x−b| = 1/(d+1) on ∂K; then K is a ball of radius 1/(d+1), a contradiction to R = 1. ∎

(Only 0 ∈ K ⊂ B(0,1) was used.)

## 3. A lemma on random vectors

Let p_1,…,p_m be unit vectors in ℝ^d and D_c = {y ∈ ℝ^d: ⟨y,p_j⟩ ≥ −c for all j}, c > 0. D_c is closed, convex and contains the ball B(0,c). Let π_c be the nearest point projection onto D_c and
ψ_c(y) = ½|y|²−½dist(y,D_c)².
ψ_c is convex, ∇ψ_c = π_c, 0 ≤ ψ_c(y) ≤ ½|y|², ψ_c is nondecreasing in c, and
(3.1) ψ_c(y) ≥ ½c|y| if |y| ≥ c; (3.2) |π_{(1+κ)c}(y)−π_c(y)| ≤ 2κ|y| for κ > 0.
(For (3.1): dist(y,D_c) ≤ |y|−c. For (3.2): π_{sc}(y) = sπ_c(y/s), s = 1+κ, and |π_c(y)| ≤ |y|, |π_c(y)−π_c(y/s)| ≤ (1−1/s)|y|.)

**Lemma 2.** *Let z be a random vector with E z = 0, E|z|² ≤ σ_1², σ_1 > 0, let 0 < ε ≤ ¼ and a = √3σ_1(1−4ε²)^{−1/2}. Then there are c ∈ [εa,a] and x_0 ∈ ℝ^d such that*
E π_c(z−x_0) = 0, *P(z−x_0 ∈ D_c) ≥ c/a, and E|z−x_0| ≤ c+σ_1²/c.*
*Proof.* Let N(x,c) = E ψ_c(z−x). By (3.1) this convex function of x is coercive; let x_0(c) be a minimum point and M(c) = N(x_0(c),c). Then E π_c(z−x_0(c)) = 0. As N(0,c) ≤ ½σ_1², M(c) ≤ ½σ_1², and (3.1) gives E[|z−x_0|; |z−x_0| ≥ c] ≤ (2/c)M(c) ≤ σ_1²/c, which is the last statement.
*Second differences in c.* Let y ∈ ℝ^d, 0 < h < c, q(c) = ½dist(y,D_c)², π_± = π_{c±h}(y). The point ½(π_++π_-) belongs to D_c; by the parallelogram identity q(c) ≤ ½q(c+h)+½q(c−h)−⅛|π_+−π_-|². If y ∉ D_{c+h}, then ⟨π_+,p_j⟩ = −c−h for some j, while ⟨π_-,p_j⟩ ≥ −c+h; so |π_+−π_-| ≥ 2h. Hence q(c+h)+q(c−h)−2q(c) ≥ h²·1{y ∉ D_{c+h}} (and ≥ 0 always). Therefore c ↦ N(x,c) is concave, M = min_xN(x,·) is concave, and with x = x_0(c)
(3.3) M(c+h)+M(c−h)−2M(c) ≤ N(x,c+h)+N(x,c−h)−2N(x,c) ≤ −h²P(z−x_0(c) ∉ D_{c+h}),
where P(z−x_0(c) ∉ D_{c+h}) → P(z−x_0(c) ∉ D_c) for h ↓ 0.
Suppose now that P(z−x_0(c) ∈ D_c) < c/a for all c ∈ [εa,a]. By (3.3) the continuous function M(c)+c²/2−c³/(6a) has a negative upper symmetric second derivative at every point of (εa,a); so it is concave on [εa,a]. Since M is nondecreasing, its derivative at c is at least the one at a, which is ≥ a/2; so M′(c) ≥ a/2−c+c²/(2a) = (a−c)²/(2a) on [εa,a). As M is concave and M ≥ 0, M(εa) ≥ εa·M′(εa+) ≥ ½εa²(1−ε)². Altogether
½σ_1² ≥ M(a) ≥ ½εa²(1−ε)²+(1/6)a²(1−ε)³ = (a²/6)(1−3ε²+2ε³) > (a²/6)(1−4ε²) = ½σ_1²,
a contradiction. ∎

*Remark.* For z uniformly distributed on a segment [−p,p], P = {p,−p}, all inequalities are equalities in the limit ε → 0. So the constant √3 is best possible.

## 4. Proof of Theorem 6

**4.1. The thin cylinders.** *c_n = 1−1/n−((9/8)^{1/3}+o(1))n^{−4/3}.* c_n is the unique γ ∈ (0,n/(n+1)) with ∫_h^1(t−γ)t^{n−2}(1−t²)^{1/2}dt = hⁿ/((n−1)n(n+1)), h = (n+1)γ/n, and the left side is larger than the right side for smaller γ and smaller for larger γ. Let ω > 0 be fixed and h = 1−ωn^{−4/3}, i.e. γ = (n/(n+1))h. With t = 1−τ/n, 0 ≤ τ ≤ ωn^{−1/3}, we have t−γ = (1+o(1))/n, t^{n−2} = 1+o(1), (1−t²)^{1/2} = (1+o(1))(2τ/n)^{1/2}. So the left side is (1+o(1))(2√2/3)ω^{3/2}n^{−3}, the right side (1+o(1))n^{−3}. They cross at ω = (9/8)^{1/3}, and γ = 1−1/n−ωn^{−4/3}+o(n^{−4/3}). As thin cylinders give B_d ≥ c_{d−1} for d ≥ 3, and (d−1)^{−1} = d^{−1}+O(d^{−2}),
(4.1) 1−B_d ≤ 1/d+((9/8)^{1/3}+o(1))d^{−4/3}.

**4.2. The task.** For each large d let K_d ⊂ ℝ^d have o = 0, R = 1, |b| ≥ B_d−d^{−2}. We use the notation of Section 1. C is an absolute constant that may change; o(1) is for d → ∞. By (4.1) and (1.4) ½(1−|b|²) ≤ 1−|b| ≤ 1/d+Cd^{−4/3}, so E u ≤ 2/d. We have to show
(4.2) liminf_{d→∞} d^{4/3}(½(1−|b|²)−1/(d+1)) ≥ (9/8)^{1/3};
this gives the theorem, because 1−|b| ≥ ½(1−|b|²).
*σ is small.* As in Section 2, ½(1−|b|²) ≥ (1−σ)/(d+1)+½σ²; so ½σ² ≤ σ/(d+1)+Cd^{−4/3} and σ ≤ Cd^{−2/3}.
*E u² ≤ Cd^{−2}.* For t ≥ 0 let K_t = {x ∈ K: u ≥ t}, A(t) = |∂K_t|/|∂K|. u is concave; so (1−s)K_t+sK_{t′} ⊂ K_{(1−s)t+st′}, and A is log-concave by the Brunn–Minkowski inequality for the surface area; A(0) = 1, and the normalized surface measure of {x ∈ ∂K: u > t} is at most A(t). As ∂K_t ⊂ (∂K∩{u ≥ t})∪(K∩{u = t}), the co-area formula gives m := ∫_0^∞A dt ≤ E u+|∂K|^{−1}∫_K|∇u|dx ≤ E u+|K|/|∂K| = E u+E⟨x,ν⟩/d ≤ C/d. log A(t)+t/m is concave, vanishes at 0, and ∫A = ∫e^{−t/m}dt; so A−e^{−t/m} changes its sign at most once, from + to −, and E u² ≤ ∫2tA dt ≤ ∫2te^{−t/m}dt = 2m².
*b is almost orthogonal to the contact points.* (1.2) for the constant map Y = p_j and (1.1) give (d+1)E u ≥ 1−2σ−⟨b,p_j⟩, so by (1.4) 1/d+Cd^{−4/3} ≥ ½(1−|b|²) ≥ (1−2σ−⟨b,p_j⟩)/(d+1), hence −⟨b,p_j⟩ ≤ Cd^{−1/3} for all j. As Σλ_j⟨b,p_j⟩ = 0, the symmetric matrix T := Σλ_jp_j⊗p_j, which has trace 1, satisfies
(4.3) |T b| ≤ Σλ_j|⟨b,p_j⟩| = 2Σλ_j⟨b,p_j⟩⁻ ≤ Cd^{−1/3}.
For the normals ν on ∂K, ⟨p_j,ν⟩ ≤ ⟨x,ν⟩ since p_j ∈ K; as Σλ_j⟨p_j,ν⟩ = 0, in the same way
(4.4) |Tν| ≤ Σλ_j|⟨p_j,ν⟩| ≤ 2⟨x,ν⟩.

**4.3. The vector field.** Fix η, ε, κ ∈ (0,¼]; C may from now on not depend on them, and o(1) is for d → ∞ with fixed η, ε, κ. Let σ_1 = max(σ,ηd^{−2/3}) and apply Lemma 2 to z = x−b (x distributed according to the normalized surface measure). We get a = √3σ_1(1−4ε²)^{−1/2}, c ∈ [εa,a] and x_0; put r(x) = x−b−x_0, c⁺ = (1+κ)c and
Y(x) = (1/c⁺)·T π_{c⁺}(r(x)).
*Y has values in P:* for y ∈ D_{c⁺} we have Ty/c⁺ = Σλ_j(1+⟨y,p_j⟩/c⁺)p_j, and these coefficients are ≥ 0 and have the sum 1.
*Its divergence.* π_{c⁺} = ∇ψ_{c⁺} is Lipschitz with constant 1; so Dπ_{c⁺} is a symmetric matrix with 0 ≤ Dπ_{c⁺} ≤ Id almost everywhere, and = Id in the interior of D_{c⁺}. Hence div Y = tr(T Dπ)/c⁺ ≥ 0, and = 1/c⁺ where r(x) ∈ int D_{c⁺}; by (4.4) |⟨DY ν,ν⟩| = |⟨Dπ ν,Tν⟩|/c⁺ ≤ 2⟨x,ν⟩/c⁺. To have a C¹ map we replace Y by its convolution with a smooth probability density supported in a very small ball; the values stay in the convex set P, the bounds for div Y and for ⟨DYν,ν⟩ are averages of the above, and all other terms change arbitrarily little. So we may use (1.2) with
(4.5) div_νY ≥ (1/c⁺)(1{r(x) ∈ D°}−2⟨x,ν⟩),
where D° ⊂ int D_{c⁺} is a set that contains D_{(1+κ/2)c}.
*The first term.* Let φ(x) = min{1,max{0,(2/(κc))(min_j⟨r(x),p_j⟩+(1+κ/2)c)}}; it is Lipschitz with the constant 2/(κc), vanishes for r(x) ∉ D_{(1+κ/2)c}, and is 1 for r(x) ∈ D_c. By (1.3) and Lemma 2
(d+1)E[u; r ∈ D°] ≥ (d+1)E[φu] ≥ P(r ∈ D_c)−σ−(4/(κc))E u ≥ c/a−σ−8/(κcd) = c/a−o(1),
since c ≥ εa ≥ εηd^{−2/3}. Moreover E[u⟨x,ν⟩] ≤ (E u²)^{1/2}(E⟨x,ν⟩)^{1/2} ≤ Cd^{−1}σ^{1/2} = o(1/d). So, as c ≥ εa,
(4.6) (d+1)E[u div_νY] ≥ (1/c⁺)(c/a−o(1)) ≥ (1−o(1))/((1+κ)a).
*The other terms.* E⟨x,ν⟩² ≤ σ and |E⟨x,ν⟩⟨Y,ν⟩| ≤ σ. E⟨x,Y⟩ = E⟨x−b,Y⟩+⟨b,E Y⟩, where |E⟨x−b,Y⟩| ≤ σ, and by E π_c(r) = 0, (3.2), (4.3) and the last statement of Lemma 2
|⟨b,E Y⟩| = (1/c⁺)|⟨Tb,E(π_{c⁺}(r)−π_c(r))⟩| ≤ (1/c)·Cd^{−1/3}·2κE|r| ≤ Cκε^{−2}d^{−1/3},
because E|r| ≤ c+σ_1²/c ≤ c(1+ε^{−2}). (The mollification changes E Y by o(d^{−1}).)

**4.4. Conclusion.** (1.2), (4.6) and (1.4) give, with (1−4ε²)^{1/2}/(1+κ) =: θ < 1,
½(1−|b|²) = E u+½σ² ≥ 1/(d+1)+½σ²+(θ−o(1))/(√3σ_1d²)−Cκε^{−2}d^{−4/3}−Cσ/d−o(d^{−2}),
and σ/d = O(d^{−5/3}). If σ ≥ ηd^{−2/3}, then σ_1 = σ, and the minimum of ½s²+θ/(√3s) over s = σd^{2/3} > 0 is attained for s³ = θ/√3 and equals (3/2)(θ/√3)^{2/3} = (9/8)^{1/3}θ^{2/3}. If σ < ηd^{−2/3}, the third term is (θ−o(1))d^{−4/3}/(√3η), which is larger than 2d^{−4/3} if η is small. So the left side of (4.2) is at least (9/8)^{1/3}θ^{2/3}−Cκε^{−2}. Let κ → 0 and then ε → 0. ∎

## 5. Remarks

1. *The centroid.* For the uniform distribution on K the same field X = u(x−Y) and ∫_K div X dx = ∫_{∂K}⟨X,ν⟩dS ≥ 0 give (d+2)E u ≥ 1+E[u div Y]−E⟨x,Y⟩, and Sections 3 and 4 (with simplifications: there is no normal) prove sup|g−o|/R = 1−1/d−((9/8)^{1/3}+o(1))d^{−4/3} without a computer. On the sheet this expansion follows from the value c_d, whose proof contains a computation.
2. *Several contact points.* No hypothesis on the number or on the position of the contact points is needed. The proof shows more: for nearly extremal bodies σ = (3^{−1/6}+o(1))d^{−2/3}, i.e. E|x−b|² = (3^{−1/3}+o(1))d^{−4/3}.
3. *Fixed d.* For d = 3, 4, 5, 10 Theorem 5 gives 0.75, 0.8, 0.8334, 0.9091; the best bodies known have 0.5275, 0.6430, 0.7163, 0.8634.
