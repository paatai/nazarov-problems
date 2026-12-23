Curated by Paata Ivanisvili

# Blind reconstruction A — target `barker-larman-planar-2` (problem N116)

## 0. Verdict

| Claim | Verdict | Level used |
|---|---|---|
| Theorem 1 | **VALID**, own complete proof | level 1 for everything (`blind_statements_A.md` only; the level-2 file was not opened) |
| Consequence (the answer to the question is yes, also for centrally symmetric C^∞ bodies of positive curvature arbitrarily C^k-close to the disc of radius √2) | **VALID** | level 1 |

By-product: K can be chosen so that ∂K coincides with the circle of radius √2 outside four short arcs. No correction of the statements is needed. No theorem beyond textbook calculus is used (inverse function theorem, Fourier series, the discrete Gronwall inequality, the interpolation inequalities between C^m norms).

**Idea.** The chord condition is equivalent to an equation for two maps g, h of an interval J of tangent directions which both move points to the right: 𝓔_e[g] = 𝓔_{e\*}[h] (Section 3). Here g belongs to K and h to Rot K; 𝓔_e[g] is the common "kick function" w, and one has to find one w for which two different families of orbits, the upper one (g) and the lower one (h), both start and end at the end points of J. The upper family is prescribed. The defect of the lower family is a 1-periodic function with mean value exactly zero. It is removed step by step while the orbits approach the end point: at the stage where the displacement is a_r = 2^{−r}a₀ all Fourier modes up to order c/a_r can be removed, and the higher ones are superpolynomially small and wait for a later stage. So the loss of derivatives is harmless (this is a smoothing scheme performed along the orbits), every step is an explicit formula, and no nonlinear equation has to be solved.

## 1. Conventions; calculus lemma

‖f‖_m = max_{i≤m} sup|f^{(i)}|, for functions on ℝ, on an interval, or 1-periodic; ‖F‖_{C^m} is used in the same way for functions of several variables. C_m, C_{m,l},… are constants depending only on the indices (and on the cut-off functions Δ, χ₁, η fixed once for all below); they may change from line to line. "Smooth" means C^∞. For a 1-periodic function f, f̂(j) denotes the j-th Fourier coefficient; exp_j(y) = e^{2πijy}.

**Lemma 1.** Let m ≥ 1, all functions smooth on ℝ, 1-periodic, or on an interval of length ≥ 1. (In (c) the box [−1,1]^q may be replaced by another fixed box; the constants then depend on it.)

(a) ‖f‖_j ≤ C_m ‖f‖_i^{(m−j)/(m−i)} ‖f‖_m^{(j−i)/(m−i)} for 0 ≤ i ≤ j ≤ m, i < m.

(b) ‖fg‖_m ≤ C_m(‖f‖_0‖g‖_m + ‖f‖_m‖g‖_0).

(c) Let F(x,v), v ∈ [−1,1]^q, be smooth and ‖f_i‖_0 ≤ 1 (i ≤ q). Then ‖F(·,f_1,…,f_q)‖_m ≤ C_{m,q}‖F‖_{C^m}(1+Σ‖f_i‖_m). If F(·,0) = 0, then ‖F(·,f_1,…,f_q)‖_m ≤ C_{m,q}‖F‖_{C^{m+1}} Σ‖f_i‖_m.

(d) Let Y = id+ψ, ‖ψ‖_1 ≤ ½. Then ‖f∘Y‖_m ≤ (1+C_m‖ψ‖_1)‖f‖_m + C_m‖f‖_1‖ψ‖_m and ‖f∘Y − f‖_m ≤ C_m(‖f‖_{m+1}‖ψ‖_0 + ‖f‖_1‖ψ‖_m).

(e) In (d), Y^{−1} = id+ψ̃ with ‖ψ̃‖_0 ≤ ‖ψ‖_0, ‖ψ̃‖_1 ≤ 2‖ψ‖_1, ‖ψ̃‖_m ≤ C_m‖ψ‖_m.

(f) If f is 1-periodic, then sup|f'| ≤ sup|f''| ≤ sup|f'''| ≤ …, and max f − min f ≤ sup|f'|.

*Proof.* (a) is the classical inequality of Hadamard, Landau and Kolmogorov. (b): Leibniz' rule, (a) for both factors with i = 0, and Young's inequality. (c): by the chain rule the derivative of order m is a sum of terms bounded by ‖F‖_{C^m}∏‖f_{i_s}‖_{l_s} with Σl_s ≤ m; by (a) with i = 0 and ‖f_i‖_0 ≤ 1 such a product is at most C(1+max‖f_i‖_m). For the second part write F(x,v) = Σv_iF_i(x,v), F_i = ∫_0^1∂_{v_i}F(x,tv)dt, and use (b). (d): (f∘Y)^{(m)} = f^{(m)}(Y)Y'^m + Σ_{1≤j<m} f^{(j)}(Y)·S_j, where S_j is a sum of products of j derivatives of Y of total order m, at least one of order ≥ 2. If the orders ≥ 2 are l_1,…,l_q, then Σ(l_s−1) = m−j, and by (a) with i = 1

 ‖f‖_j∏‖ψ‖_{l_s} ≤ C‖ψ‖_1^{q−1}(‖f‖_m‖ψ‖_1)^α(‖f‖_1‖ψ‖_m)^{1−α}, α = (j−1)/(m−1),

which is ≤ C(‖f‖_m‖ψ‖_1+‖f‖_1‖ψ‖_m). The first term is ≤ (1+‖ψ‖_1)^m‖f‖_m. For the second inequality in (d) replace the first term by f^{(m)}(Y)−f^{(m)} + f^{(m)}(Y)(Y'^m−1), which is ≤ ‖f‖_{m+1}‖ψ‖_0 + C‖f‖_m‖ψ‖_1, and note ‖f‖_m‖ψ‖_1 ≤ C(‖f‖_{m+1}‖ψ‖_0)^{(m−1)/m}(‖f‖_1‖ψ‖_m)^{1/m} by (a); the same for lower orders. (e): ψ̃ = −ψ∘Y^{−1} gives the first two bounds; differentiating Y∘Y^{−1} = id m times (m ≥ 2) one gets |ψ̃^{(m)}| ≤ C‖ψ‖_m + C Σ‖ψ‖_j∏‖ψ̃‖_{l_s} with 2 ≤ j ≤ m−1, and as in (d) these products are ≤ C(‖ψ‖_m‖ψ̃‖_1)^α(‖ψ‖_1‖ψ̃‖_m)^{1−α} with 0 < α < 1, hence ≤ η‖ψ̃‖_m + C_{m,η}‖ψ‖_m for every η > 0; choose η small and absorb. (f): derivatives of periodic functions have zeros. ∎

**The functions e and e\*.** For |x| < π/2 let

 e(x) = tan(π/4 + x/2), e\*(x) = −e(−x) = tan(x/2 − π/4), e'(x) = 1/(1−sin x), e\*'(x) = 1/(1+sin x),

 Q(x) = ∫_0^x ξe'(ξ)dξ, Q\*(x) = ∫_0^x ξe\*'(ξ)dξ.

Q and Q\* are increasing on [0,1], Q(x) = x²/2 + x³/3 + O(x⁴), Q\*(x) = x²/2 − x³/3 + O(x⁴). For small a > 0 put B(a) = (Q\*)^{−1}(Q(a)) = a + ⅔a² + O(a³). For a diffeomorphism g of an interval or of ℝ with |g−id| < π/2 let

 𝓔_e[g](s) = e(g(s)−s) − e(s−g^{−1}(s)), 𝓔_{e\*}[g](s) = e\*(g(s)−s) − e\*(s−g^{−1}(s)).

From e\*(x) = −e(−x) one gets, with ρ(s) = −s,

(1.1) 𝓔_e[g^{−1}] = 𝓔_{e\*}[g], 𝓔_e[ρg^{−1}ρ](s) = −𝓔_e[g](−s), 𝓔_{e\*}[ρg^{−1}ρ](s) = −𝓔_{e\*}[g](−s).

(First: e(g^{−1}(s)−s) − e(s−g(s)) = −e\*(s−g^{−1}(s)) + e\*(g(s)−s). Second: ĝ = ρg^{−1}ρ has ĝ(s)−s = (−s)−g^{−1}(−s) and s−ĝ^{−1}(s) = g(−s)−(−s).)

## 2. Reduction to a map of the line

**Lemma 2.** Let σ be a smooth diffeomorphism of ℝ with σ' > 0, σ(θ+π) = σ(θ)+π and |σ−id| < π/4. For every k ≥ 2 and ε > 0 there is δ > 0 such that ‖σ−id‖_{C^k} < δ implies: there is a convex body K = −K with smooth boundary of positive curvature, ‖ρ_K−√2‖_{C^k} < ε, B ⊂ int K, and

(2.1) ℓ_K(θ+π/2) − ℓ_K(θ) = 𝓔_e[σ](θ+π/2) − 𝓔_e[σ](θ) for all θ.

If moreover σ(θ₀+π/2) ≠ σ(θ₀)+π/2 for some θ₀, then Rot K ≠ K.

*Proof.* Let d(θ) = σ(θ)−θ. The tangents L_θ and L_{θ+2α}, 0 < α < π/2, meet at the point with polar angle θ+α at distance 1/cos α from 0, and this point lies on L_θ at distance tan α from e_θ, on the side of increasing angles, and on L_{θ+2α} at distance tan α from e_{θ+2α} on the other side. Let x(θ) be the intersection point of L_θ and L_{τ(θ)}, τ(θ) = σ(θ)+π/2; here 2α = π/2+d(θ). Its polar coordinates are

 φ(θ) = π/4 + (θ+σ(θ))/2, 1/cos(π/4+d(θ)/2).

φ is a smooth diffeomorphism of ℝ commuting with the shift by π. So x(θ) runs through the curve with the polar equation ρ(φ) = R(d(φ^{−1}(φ))), i.e. ρ = R∘d∘φ^{−1}, R(t) = 1/cos(π/4+t/2), ρ smooth and π-periodic. If ‖d‖_{C^k} → 0, then ‖ρ−√2‖_{C^k} → 0. The curvature of the curve is (ρ²+2ρ'²−ρρ'')(ρ²+ρ'²)^{−3/2}, which is positive if ρ is C²-close to √2; so the curve bounds a strictly convex body K, K = −K, ρ_K = ρ > 1.

The points x(θ) and x(θ₋), where τ(θ₋) = θ, i.e. θ₋ = σ^{−1}(θ−π/2), lie on L_θ∩∂K, on different sides of e_θ ∈ int K. By convexity K∩L_θ is the segment between them, and

(2.2) ℓ_K(θ) = tan(π/4+d(θ)/2) + tan((θ−θ₋)/2) = e(σ(θ)−θ) + e((θ−π/2)−σ^{−1}(θ−π/2)),

because θ−θ₋ = π/2 + (θ−π/2) − σ^{−1}(θ−π/2). As σ commutes with the shift by π, (θ−π/2)−σ^{−1}(θ−π/2) = (θ+π/2)−σ^{−1}(θ+π/2). Subtracting (2.2) from the same formula at θ+π/2 gives (2.1).

If Rot K = K, then ρ is π/2-periodic, hence so is G = arccos(1/ρ) = π/4 + (d∘φ^{−1})/2; since θ = φ−G(φ) and σ(θ) = φ+G(φ)−π/2 for φ = φ(θ), σ = (id+G−π/2)∘(id−G)^{−1} commutes with the shift by π/2. ∎

## 3. Reduction to two maps of an interval, and to a one-sided problem

**Lemma 3.** Let J = [−X₁,X₁], 0 < X₁ < π/4, and let g, h be smooth diffeomorphisms of J, g(s) > s, h(s) > s in the interior, such that g−id and h−id vanish at ±X₁ together with all derivatives, and

(3.1) 𝓔_e[g] = 𝓔_{e\*}[h] on J.

Define σ(s) = g(s) for s ∈ J, σ(s+π/2) = h^{−1}(s)+π/2 for s ∈ J, σ = id on the rest of [−X₁, π−X₁), and σ(θ+π) = σ(θ)+π. Then σ is a smooth diffeomorphism of ℝ, 𝓔_e[σ] is π/2-periodic, σ does not commute with the shift by π/2, and ‖σ−id‖_{C^k} = max(‖g−id‖_{C^k(J)}, ‖h^{−1}−id‖_{C^k(J)}).

*Proof.* Smoothness follows from the flatness at ±X₁. 𝓔_e[σ] = 0 where σ = id; on J it is 𝓔_e[g], and at s+π/2, s ∈ J, it is 𝓔_e[h^{−1}](s) = 𝓔_{e\*}[h](s) by (1.1). By (3.1) these agree. Finally σ(0) = g(0) > 0 and σ(π/2)−π/2 = h^{−1}(0) < 0. ∎

This is the point where one function closes both loops: the kick function w = 𝓔_e[g] = 𝓔_{e\*}[h] is the same for the orbits of g (upper family) and of h (lower family), and both families go from one end point of J to the other.

**Proposition 4 (landing).** Let k ≥ 2, δ > 0. There are X ∈ (0, ¼), numbers 0 < a₀ < b₀ < δ and smooth maps g, h : ℝ → ℝ with g', h' > 0 such that

(i) g(s) = s+a₀, h(s) = s+b₀ for s ≤ 0; g(s) = h(s) = s for s ≥ X; g(s) > s, h(s) > s for s < X;

(ii) 𝓔_e[g] = 𝓔_{e\*}[h] on ℝ;

(iii) ‖g−id‖_{C^k}, ‖h−id‖_{C^k} < δ.

**Proof of Theorem 1 from Proposition 4.** Let c = a₀+b₀ (we may assume δ < 1/10), X₁ = X+c < π/4. On J = [−X₁,X₁] let g^J(s) = c+g(s−c) for s ≥ −c and g^J(s) = −c−g^{−1}(−s−c) for s ≤ c. For |s| ≤ c both formulas give s+a₀. So g^J is a smooth diffeomorphism of J, flat at ±X₁, and g^J = ρ(g^J)^{−1}ρ on J. Define h^J in the same way from h (both formulas give s+b₀ for |s| ≤ c). For s ≥ 0 we have (g^J)^{−1}(s) ≥ (g^J)^{−1}(0) = −a₀ ≥ −c and (h^J)^{−1}(s) ≥ −b₀ ≥ −c, so only the first formulas are used and 𝓔_e[g^J](s) = 𝓔_e[g](s−c) = 𝓔_{e\*}[h](s−c) = 𝓔_{e\*}[h^J](s) by (ii). For s ≤ 0 the same follows from (1.1). So (3.1) holds. The C^k norms of g^J−id, h^J−id and of (h^J)^{−1}−id tend to 0 with δ (Lemma 1(e), after extension by the identity to ℝ). Lemma 3 gives σ, and Lemma 2 gives K with properties 1, 2, 4 and, by (2.1), ℓ_K(θ+π/2) = ℓ_K(θ). Finally ℓ_{Rot K}(θ) = ℓ_K(θ−π/2), so this says ℓ_{Rot K} = ℓ_K. ∎

Sections 4–8 prove Proposition 4.

## 4. Upper displacement, lower orbits, states, flux identity

**Upper family.** Let D be a smooth function with values in (0, 1/10), |D'| ≤ ½ (the *upper displacement*), g = id+D and

(4.1) w = 𝓔_e[g] = e∘D − (e∘D)∘g^{−1}.

If D is constant on [g^{−1}(s), s], then w(s) = 0. An interval where w = 0 is called *free*.

**Lower orbits** are sequences (u_n, d_n) with

(4.2) e\*(d_n) = e\*(d_{n−1}) + w(u_n), u_{n+1} = u_n + d_n.

So d_{n−1} = u_n−u_{n−1}. If h is an increasing diffeomorphism such that all sequences u_{n+1} = h(u_n) are lower orbits, then 𝓔_{e\*}[h] = w, and conversely. On a free interval lower orbits have constant displacement.

**States.** Let I be a free interval on which D ≡ a, a > 0 small, b = B(a), and let z ∈ ℝ be a reference point, in I or not. A *state* is a smooth 1-periodic function 𝔢 with |𝔢| ≤ a²/4. Put

(4.3) d_𝔢(y) = (Q\*)^{−1}(Q(a)+𝔢(y)).

We say that *the lower family has on I the state 𝔢 with the reference point z (with respect to a)* if in I the orbits of the family are given by the labels y ∈ ℝ through

(4.4) u = z + y d_𝔢(y), y ↦ y+1 is one step of the orbit,

and the right side is increasing in y on the range of labels that belong to I. If z ∈ I we speak of the state *at z*.

(The orbit with label y has displacement d_𝔢(y), a 1-periodic function, so its positions are z+(y+n)d_𝔢(y).) 𝔢 = 0 means that h is the translation by b. Since |d_𝔢'| ≤ 2|𝔢'|/a and d_𝔢 ≥ a/2, (4.4) is increasing for |y| ≤ 20 if ‖𝔢'‖_0 ≤ a²/100. (For the longer ranges of labels in Section 5 this is part of Lemma 6.) If in a free interval a family is given as u_n(y) = v(y)+n d̃(y), y ∈ ℝ, with v(y+1) = v(y)+d̃(y), d̃ 1-periodic, then

(4.5) Y(y) = (v(y)−z)/d̃(y) satisfies Y(y+1) = Y(y)+1, and if Y' > 0, the state with the reference point z is given by 𝔢∘Y = Q\*(d̃) − Q(a).

**Lemma 5 (flux identity).** Suppose the lower family has the state 𝔢₋ at z₋ with respect to a₋ (on a free interval I₋ ∋ z₋) and later, on a free interval I₊, the state 𝔢₊ with some reference point z₊ with respect to a₊; I₋ is assumed to contain the positions with labels −1 ≤ y ≤ 1, I₊ at least three steps of each orbit. The positions are assumed to be increasing in the label. Then ∫_0^1 𝔢₊(y)dy = ∫_0^1 𝔢₋(y)dy.

*Proof.* Let H(y), y ≥ −1, be the position of the family as a function of the label at z₋, H(y+1) being the next point after H(y); H is smooth and increasing. Let d(y) = H(y+1)−H(y) and let M be an integer such that H(y) ∈ I₊ for M−1 ≤ y ≤ M+1. By (4.2), with a primitive E\* of e\*, E\*(0) = 0,

 ∫ w(s)ds = ∫_{H(0)}^{H(M)} w(s)ds = ∫_0^M w(H)H'dy = ∫_0^M [e\*(d(y)) − e\*(d(y−1))]H'(y)dy = ∫_{M−1}^M e\*(d)H'dy − ∫_{−1}^0 e\*(d(y))H'(y+1)dy − ∫_0^{M−1} e\*(d)d' dy,

because H'(y+1) = H'(y)+d'(y). The middle integral is ∫_{−1}^0 e\*(d)H'dy + E\*(d(0)) − E\*(d(−1)). Hence

 ∫ w ds = Θ(M−1) − Θ(−1), Θ(y₀) = ∫_{y₀}^{y₀+1} e\*(d)H'dy − E\*(d(y₀)).

In a free interval with reference point z use the label Y of (4.5): H = z+Yd, dH = d dY + Y dd, so

 Θ(y₀) = ∫ (e\*(d)d − E\*(d)) dY + [Y E\*(d)]_{y₀}^{y₀+1} − E\*(d(y₀)) = ∫_0^1 Q\*(d) dY,

since x e\*(x) − E\*(x) = Q\*(x), d is periodic and Y increases by 1. So ∫w ds = ∫_0^1 Q\*(d_{𝔢₊}) dY − ∫_0^1 Q\*(d_{𝔢₋}) dY = Q(a₊) − Q(a₋) + ∫𝔢₊ − ∫𝔢₋. The same computation for the upper family (e, E, Q instead of e\*, E\*, Q\*; constant displacements a₋, a₊ at the two ends) gives ∫w ds = Q(a₊) − Q(a₋). Subtract. ∎

## 5. Transition from displacement a to a/2

Fix a smooth non-increasing Δ : ℝ → [½,1], Δ = 1 on (−∞,¼], Δ = ½ on [¾,∞).

**Lemma 6.** There are absolute constants a_*, ϵ_*, c_* > 0 such that the following holds for 0 < a ≤ a_*, 0 < W ≤ 1, ϵ := a/W ≤ ϵ_* and D(s) = aΔ((s−z)/W). Let the lower family have the state 𝔢 at z with respect to a, ‖𝔢‖_0 ≤ c_*a², ‖𝔢'‖_0 ≤ c_*ϵa². Then all orbits reach z+W, the family has a state 𝔢₊ at z+W with respect to a/2, the position is an increasing function of the label all the time, and

(5.1) 𝔢₊∘Y = 𝔢 + a²T(·, 𝔢/a²), Y(y) = y + Φ(𝔢(y)/a²) + T₁(y, 𝔢(y)/a²), Y' > 0,

where T, T₁ are smooth on ℝ×[−c_*,c_*] and 1-periodic in the first variable, Φ is smooth on [−c_*,c_*], T, T₁, Φ depend only on a and W (not on 𝔢), and for all m, l

(5.2) ‖T‖_{C^m} + ‖T₁‖_{C^m} ≤ C_{m,l}ϵ^l, ‖Φ‖_{C^m} ≤ C_m/ϵ.

If moreover ‖𝔢‖_m ≤ a²ϵ^m, then the lower map satisfies |(h−id)^{(i)}(s)| ≤ C_m aW^{−i} for z ≤ s ≤ z+W, 0 ≤ i ≤ m.

*Proof.* Let z = 0. *Scaling.* Write u = Wζ, d = aδ. We have g^{−1}(Wζ) = Wγ with γ+ϵΔ(γ) = ζ, so γ = γ(ζ,ϵ) is smooth for small ϵ, and by (4.1) and the mean value formula

 w(Wζ) = e(aΔ(ζ)) − e(aΔ(γ)) = aϵ ω(ζ;a,ϵ), ω smooth, ω = ΔΔ'(ζ) + O(a+ϵ), ω = 0 for ζ ∉ [¼, ¾+ϵ].

The function f(δ,κ;a) = [(e\*)^{−1}(e\*(aδ)+aκ) − aδ]/(aκ) is smooth, also at a = 0 and at κ = 0, and f(δ,κ;a) = 1+O(a) for bounded δ, κ. Hence one step (u_n,d_{n−1}) → (u_{n+1},d_n) becomes

(5.3) Ψ(ζ,δ) = (ζ+ϵδ', δ'), δ' = δ + ϵω f(δ,ϵω;a); Ψ = id + ϵV, V = V(ζ,δ;a,ϵ) smooth,

and for each m the C^m norm of V on ℝ×[¼,3] is bounded uniformly in a ≤ a_*, ϵ ≤ ϵ_*.

*A priori bounds.* Along an orbit with ¼ ≤ δ ≤ 3 the quantity δ²−Δ(ζ)² changes in one step by 2ϵδω − 2ϵΔΔ'(ζ)δ + O(ϵ(a+ϵ)) = O(ϵ(a+ϵ)). At the beginning (ζ < ¼) δ² − 1 = O(a+c_*). So if a_*, ϵ_*, c_* are small, |δ²−Δ(ζ)²| ≤ 1/8 for all n ≤ 10/ϵ, hence δ ∈ [⅓,2]. We start with ζ = yδϵ, |y| ≤ 3; after M = ⌈6/ϵ⌉ steps ζ > 1, and w = 0 from then on; also ζ ≤ 14.

*Iterates.* For all j: |∂^jΨ^n| ≤ C_j for n ≤ M+2 on the set of these initial data (∂ = derivatives with respect to the initial (ζ,δ)). Indeed ∂^jΨ^{n+1} = (I+ϵV'(Ψ^n))∂^jΨ^n + ϵ·(polynomial in the lower derivatives of Ψ^n with bounded coefficients); use induction on j and the discrete Gronwall inequality over at most 7/ϵ steps.

*Constant states.* For (p,x) ∈ [−2,3]×[−c_*,c_*] start with label p in the constant state 𝔢 ≡ a²x, i.e. with ζ₀ = pϵδ₀(x), δ₀(x) = a^{−1}(Q\*)^{−1}(Q(a)+a²x). Since Q\*(aδ) = a²∫_0^δ ξ/(1+sin aξ)dξ and similarly for Q, δ₀ is smooth with bounds uniform in a. Let (ζ_n,δ_n)(p,x) be the orbit. As p enters only through ζ₀,

(5.4) |∂_p^i∂_x^j(ζ_n,δ_n)| ≤ C_{ij}ϵ^i, n ≤ M+2.

Moreover (ζ_n,δ_n)(p+1,x) = (ζ_{n+1},δ_{n+1})(p,x). So δ_M is 1-periodic in p, and by Lemma 1(f), for i ≥ 1 and all l ≥ i, sup|∂_p^i∂_x^jδ_M| ≤ sup|∂_p^l∂_x^jδ_M| ≤ C_{l,j}ϵ^l. The energy after the passage, a²E(p,x) := Q\*(aδ_M) − Q(a/2), is a² times a smooth function of δ_M and a, so also

(5.5) |∂_p^i∂_x^jE| ≤ C_{i,j,l}ϵ^l for i ≥ 1 and all l, |∂_x^jE| ≤ C_j.

The label with respect to the reference point W is P(p,x) = (ζ_M−1)/(ϵδ_M); P(p+1,x) = P(p,x)+1, and |∂_p^i∂_x^jP| ≤ C_{ij}ϵ^{i−1}. Put Φ(x) = P(0,x), T₁(p,x) = P(p,x)−p−Φ(x). For fixed j the function ∂_p∂_x^jT₁ is 1-periodic in p with mean value 0, so by Lemma 1(f) it is bounded by sup|∂_p^l∂_x^jP| ≤ C_{l,j}ϵ^{l−1} for all l ≥ 2; the same holds for the higher p-derivatives, and T₁(0,x) = 0. This gives (5.2) for T₁ and Φ. In particular ∂_pP > ½. The positions are increasing in p (see *Monotonicity* below, which does not use the following). By the flux identity (Lemma 5) the mean value of a²E(·,x) with respect to the label P is a²x. So x lies between min_pE and max_pE, |E(p,x)−x| ≤ sup|∂_pE| ≤ C_lϵ^l. The function T(p,x) := E(p,x)−x has bounded C^{2m} norm and is O(ϵ^{2l}) in C⁰, so (interpolation as in Lemma 1(a), in two variables) ‖T‖_{C^m} ≤ C_{m,l}ϵ^l.

*Monotonicity.* For fixed x, ∫_p^{p+1}∂_pζ_n dp = ζ_{n+1}(p,x)−ζ_n(p,x) = ϵδ_{n+1} ≥ ϵ/3 (δ_{n+1} the displacement in (5.3)), and |∂_p²ζ_n| ≤ Cϵ²; so ∂_pζ_n ≥ ϵ/4.

*General states.* An orbit does not depend on the other orbits of the family. The orbit with label y is the orbit (p,x) = (y, 𝔢(y)/a²) from above. So its energy after the passage is a²E(y,𝔢(y)/a²) = 𝔢(y)+a²T(y,𝔢(y)/a²), and its label with respect to W is Y(y) = P(y,𝔢(y)/a²). Y' ≥ ½ − (C/ϵ)‖𝔢'‖_0/a² > 0, and the derivative of the position W ζ_n(y,𝔢(y)/a²) with respect to y is ≥ W(ϵ/4 − C‖𝔢'‖_0/a²) ≥ Wϵ/8, if c_* is small. This proves (5.1); note |𝔢₊| ≤ ‖𝔢‖_0 + C_1ϵa² ≤ (a/2)²/4 for small c_*, ϵ_*, so 𝔢₊ is a state.

*The lower map.* On [0,W] the points are s = Wζ_n(y,x(y)), x = 𝔢/a², y ∈ [0,1], and h(s)−s = aδ_{n+1}(y,x(y)). If ‖x‖_m ≤ ϵ^m, then by (5.4) the functions ζ̃(η) = ζ_n(η/ϵ,x(η/ϵ)), δ̃(η) = δ_{n+1}(η/ϵ,x(η/ϵ)) have bounded derivatives up to order m and ζ̃' ≥ 1/8. So δ̃∘ζ̃^{−1} has bounded derivatives up to order m, and h−id = a(δ̃∘ζ̃^{−1})(·/W). ∎

## 6. The correction on a plateau

Fix smooth functions: χ₁ ≥ 0 on ℝ with support in (2,4) and Σ_{i∈ℤ}χ₁(v+i) = 1 for all v (for instance χ₁ = 1_{[0,1]}∗k, k ≥ 0 smooth, supp k ⊂ (2,3), ∫k = 1); η : ℝ → [0,1] even, supported in (−1,1), η = 1 on [−½,½].

Let 0 < a ≤ a_*, b = B(a), κ = (b−a)/b. Since b = a+⅔a²+O(a³), we may assume a ≤ b ≤ 2a, a/2 ≤ κ ≤ a. Let n_a = ⌊1/(2κ)⌋, so 1/(4a) ≤ n_a ≤ 1/a. For a 1-periodic f put

 S_af = Σ_j η(j/n_a) f̂(j) exp_j.

S_a is the convolution with a kernel whose L¹ norm is at most Λ₀, the L¹(ℝ) norm of the Fourier transform of η (Poisson summation). So with the absolute constant Λ := 1+Λ₀

(6.1) ‖f−S_af‖_m ≤ Λ‖f‖_m for all m; ‖f−S_af‖_k ≤ Σ_{|j|≥n_a/2}(2π|j|)^k|f̂(j)| ≤ C_m a^{m−k−1}‖f‖_m for m ≥ k+2.

**Lemma 7.** There is an absolute constant a_* > 0 such that the following holds for 0 < a ≤ a_*. Let 𝔢 be a state at z with respect to a, ∫_0^1𝔢 = 0, ‖𝔢‖_1 ≤ a⁹. Put

(6.2) ν = Σ_{0<|j|<n_a} ν̂(j) exp_j, ν̂(j) = −η(j/n_a)𝔢̂(j) / (b(1−e^{2πijκ})), N(s) = χ₁((s−z)/b)ν((s−z)/b),

(6.3) D(s) = e^{−1}(e(a)+N(s)).

Then w is supported in (z+2b, z+5b), the lower family with the state 𝔢 at z passes this interval and has on the free interval behind it a state 𝔢⁺ with the same reference point z and with respect to a (labels continued by (4.4)), and there is an increasing Y, Y(y+1) = Y(y)+1, such that for all m ≥ 1

(6.4) 𝔢⁺∘Y = 𝔢 − S_a𝔢 + R, ‖R‖_m ≤ C_m a^{−8}‖𝔢‖_0‖𝔢‖_m, ‖Y−id‖_m ≤ C_m a^{−4}‖𝔢‖_m.

Moreover sup|N^{(m)}| ≤ C_m a^{−2m−3}‖𝔢‖_0 for all m, and the lower map satisfies |(h−id−b)^{(i)}(s)| ≤ C_m a^{−m−3}‖𝔢‖_m for z ≤ s ≤ z+6b, i ≤ m.

*Proof.* Let z = 0. *Size of ν.* For 0 < |j| < n_a we have |jκ| ≤ ½, |1−e^{2πijκ}| = 2|sin πjκ| ≥ 4|j|κ, so |ν̂(j)| ≤ |𝔢̂(j)|/(2a²|j|). As |𝔢̂(j)|(2π|j|)^i ≤ ‖𝔢‖_i and Σ_{j≤1/a}1/j ≤ 1/a,

(6.5) ‖ν‖_m ≤ a^{−3}‖𝔢‖_m, ‖ν‖_{m+i} ≤ (7/a)^i a^{−3}‖𝔢‖_m (m, i ≥ 0).

So f := χ₁ν satisfies ‖f‖_m ≤ C_ma^{−3}‖𝔢‖_m, ‖f‖_{m+1} ≤ C_ma^{−4}‖𝔢‖_m (m ≥ 0), and N^{(m)} is bounded by b^{−m}‖f‖_m ≤ C_ma^{−2m−3}‖𝔢‖_0. Note ‖f‖_1 ≤ Ca^{−4}‖𝔢‖_0 ≤ Ca⁵.

*Equations.* By (4.1) w = N − N∘g^{−1}. Write positions as u = bv and displacements as d = b(1+β). With λ(N) := e^{−1}(e(a)+N)−a, λ(0) = 0, the map g is v ↦ v+(1−κ)+b^{−1}λ(f(v)) in the variable v (a/b = 1−κ). By Lemma 1(c),(e) its inverse is

 G(v) = v−1+κ+ψ̃(v−1+κ), ‖ψ̃‖_m ≤ C_ma^{−1}‖f‖_m ≤ C_ma^{−4}‖𝔢‖_m.

The orbit with label y ∈ [−¼,5/4] starts at v_0 = y(1+β_{−1}), with 1+β_{−1} = d_𝔢(y)/b; β_{−1} is a smooth function of 𝔢/a² vanishing for 𝔢 = 0, so ‖β_{−1}‖_m ≤ C_ma^{−2}‖𝔢‖_m. For i = 0,1,…,8

(6.6) e\*(b(1+β_i)) = e\*(b(1+β_{i−1})) + f(v_i) − f(G(v_i)), v_{i+1} = v_i+1+β_i.

Put ϖ_i = v_i−(y+i), ς_i = b^{−1}(f(v_i)−f(G(v_i))). Then ϖ_{i+1} = ϖ_i+β_i, and β_i = β_{i−1}+ς_i·(smooth function of β_{i−1}, ς_i, b). By Lemma 1(d), ‖f∘v_i‖_m ≤ C_m(‖f‖_m+‖f‖_1‖ϖ_i‖_m), and the same for f∘G∘v_i with an additional term C_m‖f‖_1(‖ψ̃‖_m+‖ψ̃‖_1‖ϖ_i‖_m). As b^{−1}‖f‖_1 ≤ C, induction over i ≤ 9 gives

(6.7) ‖ϖ_i‖_m, ‖β_i‖_m, ‖ς_i‖_m ≤ C_ma^{−4}‖𝔢‖_m, and the same with m = 0.

In particular these functions are ≤ Ca⁵ in C¹ (this justifies the use of Lemma 1(d)), v_i = y+i+O(a⁵), the positions are increasing in y, w = 0 outside (2b,5b) because G(v) < 4 forces v < 5, and there are no kicks for i ≥ 6.

*Energy.* Let d_in = b(1+β_{−1}), d_out = b(1+β_8), ΔE = e\*(d_out)−e\*(d_in) = Σ_{i=0}^8[f(v_i)−f(G(v_i))]. If all ϖ_i, ψ̃ were 0, this would be Σ_i(χ₁ν)(y+i) − Σ_i(χ₁ν)(y+i−1+κ) = ν(y)−ν(y+κ), by the property of χ₁ and periodicity of ν. Hence by Lemma 1(d), (6.5), (6.7)

 ΔE = ν(y)−ν(y+κ)+R₁, ‖R₁‖_m ≤ C_m(‖f‖_{m+1}a^{−4}‖𝔢‖_0+‖f‖_1a^{−4}‖𝔢‖_m) ≤ C_ma^{−8}‖𝔢‖_0‖𝔢‖_m.

Since dQ\* = d·de\*, Q\*(d_out)−Q\*(d_in) = ΔE∫_0^1d^{(t)}dt with d^{(t)} = (e\*)^{−1}(e\*(d_in)+tΔE), and ‖d^{(t)}−b‖_m ≤ C_m(b‖β_{−1}‖_m+‖ΔE‖_m) ≤ C_ma^{−3}‖𝔢‖_m, ‖ΔE‖_m ≤ Cb max‖ς_i‖_m ≤ C_ma^{−3}‖𝔢‖_m. So by Lemma 1(b)

 Q\*(d_out)−Q(a) = 𝔢 + b(ν−ν(·+κ)) + R, ‖R‖_m ≤ C_ma^{−8}‖𝔢‖_0‖𝔢‖_m.

By (6.2), b(ν−ν(·+κ)) has the Fourier coefficients −η(j/n_a)𝔢̂(j), 0 < |j| < n_a; as 𝔢̂(0) = 0 it is −S_a𝔢. The new label is Y(y) = v_9/(1+β_8)−9 = (y+9+ϖ_9)/(1+β_8)−9, whence the bound for Y−id. The relations Y(y+1) = Y(y)+1 and d_out(y+1) = d_out(y) hold near y = 0, because the label y+1 gives the same orbit one step ahead; so everything extends periodically. Also |𝔢⁺| ≤ C a⁹ ≤ a²/4. This proves (6.4).

*The lower map* is s = bv_i(y) ↦ s+b(1+β_i(y)), so h−id−b = bβ_i∘v_i^{−1}(·/b), and the last claim follows from (6.7) and Lemma 1(d),(e). ∎

## 7. The construction

Fix k ≥ 2 and W₀ = 1/10. Put

 a_r = 2^{−r}a₀, b_r = B(a_r), W_r = W₀(r+1)^{−2}, ϵ_r = a_r/W_r, z_0 = 0, z_{r+1} = z_r+W_r, X = Σ_rW_r = π²/60 < ¼, q = 2k+10.

a₀ is small and will be chosen depending on k. We always assume that ϵ_r ≤ min(ϵ_*, 1/100, a_r^{1/2}) for all r; this holds for small a₀, because ϵ_ra_r^{−1/2} = a₀^{1/2}2^{−r/2}(r+1)²/W₀. Note that a_r ≤ ϵ_r and a_r^{−1} ≤ ϵ_r^{−2}. Put D = a₀ on (−∞,0]. Let 𝔢_0 = 0. Suppose the state 𝔢_r of the lower family at z_r with respect to a_r is known, with D = a_r near z_r. *Stage r:*

1. On [z_r, z_r+W_r/8] let D be given by (6.2), (6.3) with a = a_r, z = z_r, 𝔢 = 𝔢_r. (There W_r/8 > 6b_r.) By Lemma 7 the state becomes 𝔢_r⁺, with the reference point z_r.
2. On [z_r+W_r/8, z_{r+1}] let D(s) = a_rΔ((s−z_r)/W_r). Near z_r+W_r/8 both definitions give a_r. By Lemma 6 the state at z_{r+1} with respect to a_{r+1} = a_r/2 is 𝔢_{r+1} = (𝔢_r⁺)₊.

(In Lemma 6 the orbits start with free motion from z_r with the state 𝔢_r⁺; as w = 0 between z_r+6b_r and z_r+W_r/4, it does not matter that the real orbits have this state only from z_r+6b_r on.) By Lemma 5 and 𝔢_0 = 0,

(7.1) ∫_0^1𝔢_r = ∫_0^1𝔢_r⁺ = 0 for all r, exactly.

So Lemma 7 can be applied at every stage, as long as 𝔢_r is small enough.

**Lemma 8.** If a₀ is small enough (depending on k), then for all r

(7.2) ‖𝔢_r‖_k ≤ a_r^q, and (7.3) sup_r a_r^{−L}‖𝔢_r‖_m < ∞ for all m and L.

*Proof.* Suppose (7.2) holds for a certain r; write a, ϵ, 𝔢 for a_r, ϵ_r, 𝔢_r. Then Lemmas 7 and 6 apply (‖𝔢_r⁺‖_1 ≤ C a^q by (7.4) below). Let m ≥ 1. By (6.4) and Lemma 1(d),(e), with 𝔣 = 𝔢−S_a𝔢+R,

 ‖𝔢⁺‖_m ≤ (1+C_ma^{−4}‖𝔢‖_1)‖𝔣‖_m + C_m‖𝔣‖_1a^{−4}‖𝔢‖_m, ‖𝔣‖_m ≤ (Λ+C_ma^{−8}‖𝔢‖_0)‖𝔢‖_m.

As ‖𝔢‖_1 ≤ a^q, q ≥ 14, this gives

(7.4) ‖𝔢⁺‖_m ≤ (Λ+C_ma)‖𝔢‖_m, m ≥ 1.

By (5.1) 𝔢_{r+1} = [𝔢⁺+a²T(·,𝔢⁺/a²)]∘Y^{−1}, where Y = id+Φ(0)+ψ, ψ = Φ(𝔢⁺/a²)−Φ(0)+T₁(·,𝔢⁺/a²). By (5.2) and Lemma 1(c), and since a ≤ ϵ,

 ‖a²T(·,𝔢⁺/a²)‖_m ≤ C_{m,l}ϵ^l(1+‖𝔢⁺‖_m), ‖ψ‖_m ≤ C_ma^{−3}‖𝔢⁺‖_m + C_{m,l}ϵ^l, ‖ψ‖_1 ≤ C_lϵ^l + Ca^{q−3} ≤ Cϵ.

The shift by Φ(0) does not change norms, and ϵ^la^{−3} ≤ ϵ^{l−6}. So Lemma 1(d),(e) gives for all m ≥ 1, l ≥ 1

(7.5) ‖𝔢_{r+1}‖_m ≤ (1+C_mϵ)‖𝔢⁺‖_m + C_ma^{−3}‖𝔢⁺‖_1‖𝔢⁺‖_m + C_{m,l}ϵ^l(1+‖𝔢⁺‖_m) ≤ (Λ+C_mϵ_r)‖𝔢_r‖_m + C_{m,l}ϵ_r^l.

(In the terms that multiply ‖𝔢⁺‖_m use (5.2) with a fixed exponent, say 7; l is arbitrary in the additive term.) This is the estimate without loss of derivatives: the main factor Λ does not depend on m. On the other hand, for m ≥ k+2, (6.1) gives ‖𝔣‖_k ≤ C_ma^{m−k−1}‖𝔢‖_m+C_ka^{−8}‖𝔢‖_k², and with C^k instead of C^m in the estimates above

(7.6) ‖𝔢_{r+1}‖_k ≤ C_ma_r^{m−k−1}‖𝔢_r‖_m + C_ka_r^{−8}‖𝔢_r‖_k² + C_{k,l}ϵ_r^l.

(We used ‖𝔢⁺‖_k ≤ C_k‖𝔣‖_k(1+a^{−4}‖𝔢‖_k) ≤ 2C_k‖𝔣‖_k and the same for the second step.) Recall that ϵ_r^{2l} ≤ a_r^l.

*(7.2).* Let m₀ = k+q+2+⌈log₂(2Λ)⌉. For a₀ small, C_{m₀}ϵ_r ≤ Λ for all r, so (7.5) with m = m₀, l = 2 (ϵ_r² ≤ a_r) and 𝔢_0 = 0 gives, as long as (7.2) holds, ‖𝔢_{r+1}‖_{m₀} ≤ 2Λ‖𝔢_r‖_{m₀}+Ca_r and so ‖𝔢_r‖_{m₀} ≤ Ca₀(2Λ)^r ≤ (2Λ)^r. By (7.6) with m = m₀ and l = 2(q+1), (7.2) for r implies

 ‖𝔢_{r+1}‖_k ≤ C[a_r^{q+1+⌈log₂2Λ⌉}(2Λ)^r + a_r^{2q−8} + a_r^{q+1}] ≤ C'a_r^{q+1} ≤ a_{r+1}^q,

if C'2^qa₀ ≤ 1; here a_r^{⌈log₂2Λ⌉}(2Λ)^r ≤ 1. Since 𝔢_0 = 0, (7.2) follows by induction on r.

*(7.3).* Fix m. By (7.5), ‖𝔢_{r+1}‖_m ≤ 2Λ‖𝔢_r‖_m+C_m for r ≥ r(m), and each 𝔢_r is smooth; so ‖𝔢_r‖_m ≤ K_m(2Λ)^r for all r. Given L, use (7.6) with m so large that a_r^{m−k−1}(2Λ)^r ≤ a_r^{L+1}, l = 2L+2, and (7.2) in the quadratic term: ‖𝔢_{r+1}‖_k ≤ K'a_r^{L+1}+C_ka_r²‖𝔢_r‖_k. Hence t_r = a_r^{−L}‖𝔢_r‖_k satisfies t_{r+1} ≤ 2^L(K'a_r+C_ka_r²t_r) and is bounded. This is (7.3) for m ≤ k. For m > k use ‖𝔢_r‖_m ≤ C_m‖𝔢_r‖_0^{1/2}‖𝔢_r‖_{2m}^{1/2} ≤ C(a_r^{2L'}(2Λ)^r)^{1/2} with L' large. ∎

*Order of the choices.* k is given; q = 2k+10; Λ is absolute; m₀ depends on k; a₀ is chosen last, so small that finitely many conditions hold which involve only the constants C_1, C_k, C_{m₀} (with fixed l) and ϵ_r ≤ min(ϵ_*, 1/100, a_r^{1/2}), Cϵ_r ≤ ¼. For (7.3) a₀ is not changed.

## 8. Proof of Proposition 4

The construction defines a smooth D > 0 on (−∞,X), hence g = id+D and w = 𝓔_e[g] on (−∞,X). Let H(y), y ∈ ℝ, be the position of the lower family as a function of the label at z_0: H(y) = yb₀ for y ≤ 1, H(y+1) is the next point after H(y). H is smooth, H' > 0 (Lemmas 6 and 7; the new labels are increasing functions of the old ones), and H(y) → X as y → ∞, because every orbit passes all z_r. So h = H∘(id+1)∘H^{−1} is an increasing smooth bijection of (−∞,X) with 𝓔_{e\*}[h] = w. For s ≤ 0, g(s) = s+a₀ and h(s) = s+b₀ (𝔢_0 = 0). Put g = h = id on [X,∞).

*The upper map.* On [z_r,z_{r+1}], by (6.3), (7.2) and Lemma 7,

(8.1) |D^{(i)}| ≤ C_i a_rW_r^{−i} + C_i a_r^{−2i−3}‖𝔢_r‖_0, i ≥ 0.

(Products of derivatives of N are absorbed, since a_r^{−3}‖𝔢_r‖_0 ≤ 1.) By (7.3) and a_rW_r^{−i} = a₀W₀^{−i}2^{−r}(r+1)^{2i} → 0, every derivative of D tends to 0 as s → X. So D, extended by 0, is smooth on ℝ. For i ≤ k, (7.2) and q = 2k+10 show that the second term is ≤ C_ka_r, so ‖g−id‖_{C^k} ≤ C(k)a₀.

*The lower map.* On [z_r,z_r+6b_r], Lemma 7 gives |(h−id)^{(i)}| ≤ C_ia_r^{−i−3}‖𝔢_r‖_i for i ≥ 1 and 0 < h−id ≤ 3a_r. On [z_r+6b_r,z_{r+1}] Lemma 6 (for the state 𝔢_r⁺) gives |(h−id)^{(i)}| ≤ C_ia_rW_r^{−i} as soon as ‖𝔢_r⁺‖_i ≤ a_r²ϵ_r^i; since ϵ_r ≥ a_r and ‖𝔢_r⁺‖_i ≤ C_i‖𝔢_r‖_i, this holds for all r if i ≤ k (by (7.2), for small a₀), and for given i > k it holds for r ≥ r(i), by (7.3). So again all derivatives of h−id tend to 0 as s → X, h is smooth on ℝ, and ‖h−id‖_{C^k} ≤ C(k)a₀.

For small a₀ we get |D'|, |h'−1| < ½ and (iii). Since g, h are increasing and fix X, g(s), h(s) ∈ (s,X) for s < X. (ii) holds on (−∞,X) by construction, and both sides vanish on [X,∞). This proves Proposition 4 and Theorem 1. ∎

## 9. The delicate points in one place

* *Exactness.* No constant is lost: 𝓔_e[g] = 𝓔_{e\*}[h] holds by definition of the lower orbits (4.2), and (2.1) is an identity. The only thing that has to be proved is that the lower orbits land smoothly at X. The mean value of the defect cannot be corrected by the operation of Lemma 7 (it corresponds to j = 0), but it is exactly 0 at every stage by the flux identity (7.1). This also fixes the relation b₀ = B(a₀).
* *Uniformity in the small parameters.* In Lemma 6 everything is expressed in scaled variables; the constants depend only on Δ, m, l. The small parameter is ϵ_r = a_r/W_r, and all losses are fixed powers of 1/a_r ≤ ϵ_r^{−2}. In Lemma 7 the exponents 8, 4 do not depend on m.
* *Loss of derivatives.* The correction of Lemma 7 is composed with the unknown diffeomorphism Y, which would cost a derivative in a fixed point argument. Here each correction is used once, the untouched high modes are only transported, and (7.5) has a main factor Λ which does not depend on m, while the gain (7.6) is an arbitrary power of a_r = 2^{−r}a₀. This is why ‖𝔢_r‖_m grows at most like (2Λ)^r and ‖𝔢_r‖_0 decays faster than every power of a_r.
* *Smoothness at the fixed points.* The fixed points of g and h are the end points of J (and all points outside J). There g−id and h−id are flat, because every derivative of order i on stage r is O(a_rW_r^{−i}) + O(a_r^L), a_r = 2^{−r}a₀, W_r = W₀(r+1)^{−2}. At these directions ∂K is an arc of the circle of radius √2.
* *One function closes both loops.* w = 𝓔_e[g] is computed from g alone. The upper loop is closed by the choice of g; the lower loop (the orbits of h with the same w) is closed by the corrections, which are chosen so that g returns exactly to the translation by a_r after each of them.

## 10. Special cases, sanity of the statement

* *The linearized problem is empty.* Write the angle of the tangent from the boundary point at φ as arccos(1/ρ(φ)) = π/4+u(φ), u(φ+π) = u(φ). To first order ℓ_K(θ) = 2+2u(θ+π/4)+2u(θ−π/4), which is automatically π/2-periodic for K = −K. To second order

 ℓ_K(θ+π/2) − ℓ_K(θ) = 2 d/dθ [u(θ+3π/4)² − u(θ+π/4)²] + O(u³).

 With u = p+q, p(φ+π/2) = p(φ), q(φ+π/2) = −q(φ), the bracket is −4pq at θ+π/4, so pq = 0 to leading order at every point: q = 0 are the trivial solutions Rot K = K, and where q is not small p must be of higher order. (This is only a heuristic remark.) The solutions constructed here are of the second kind: on the central plateau σ−id = a₀ on J and −b₀ on J+π/2, i.e. q = (a₀+b₀)/4, p = (a₀−b₀)/4 = −a₀²/6+O(a₀³) = −⅔q²+O(q³).
* *Role of the radius √2.* For the disc of radius √2 the orbits of tangents are squares, so the map θ → next tangent is the rotation by π/2, which is also the symmetry in the claim. This gives the near-identity maps g, h. Nothing is said about other radii.
* *Rot K ≠ K* is visible at the centre of J: σ(0) = a₀ while σ(π/2)−π/2 = −b₀. So ρ_K differs from ρ_{Rot K} by (a₀+b₀)/√2+O(a₀²) ≈ √2a₀ there, and this tends to 0 with ε, as it must.
* K is not real-analytic, because ∂K contains arcs of the circle of radius √2.
* *Not trivially true:* for u antiperiodic (p = 0) one checks that ℓ_K is π/2-periodic only if u = 0, and in the run `run_recursion.py` with the corrections switched off the lower orbits fail to land after six stages.

## 11. Numerical sanity checks (folder `code_blind_A/`; nothing in the proof depends on them)

* `check_reduction.py`: chord lengths computed directly from ρ_K by root finding agree with (2.2) up to 10^{−15} for two test maps σ.
* `check_landing.py`: for the transition a → a/2 (Lemma 6) the defect divided by a² is 1.1·10^{−3}, 9.6·10^{−5}, 2.9·10^{−6}, 3.4·10^{−8} for a/W = 0.2, 0.1, 0.05, 0.025, and its mean value with respect to the new label is 0 up to rounding (Lemma 5). For the correction (Lemma 7) defects of size 1.2·10^{−3}a², 1.2·10^{−4}a², 1.2·10^{−5}a² are reduced to 3.8·10^{−5}a², 3.6·10^{−7}a², 3.5·10^{−9}a²: the remainder is quadratic.
* `run_recursion.py`: eight stages of Section 7 with a₀ = 0.02 and, for this test, W_r = 0.6(r+1)^{−2} and transitions starting at z_r+8b_r (the proof uses much smaller a₀). With the corrections max|𝔢_r|/a_r² stays below 2.5·10^{−5} and then falls to the level of the rounding errors (below 10^{−7}); without the corrections it grows by the factor 4 per stage and at stage 6 the lower orbits are no longer ordered.

## 12. Consistency with the known results; literature

The literature was searched only after Sections 1–11 had been written (first web search at 02:00 PT, 22 December 2026). No result came from a copy of this repository.

* *Source of the question.* J. A. Barker, D. G. Larman, Determination of convex bodies by certain sets of sectional volumes, Discrete Math. 241 (2001), 79–96: their Conjecture 2 says that K is determined by the volumes of the sections by the hyperplanes supporting a convex body L ⊂ int K; the paper treats the planar case with a disc by means of the chord-map. The question of the statements file is Problem 5 in M. A. Alfonseca, F. Nazarov, D. Ryabogin, V. Yaskin, Analysis and geometry near the unit ball: proofs, counterexamples, and open questions (2023); the authors add that they do not know the answer to any of their questions "even in a small neighborhood of the unit ball".
* *No contradiction with the partial results.* (a) If ℓ_K is constant, then K is a disc (Santaló 1951; Barker–Larman, Theorem 1); here ℓ_K is not constant, since K is not a disc. (b) Barker–Larman, Lemma 2: if K ≠ M have the same tangent chords, then the common number N(K) = N(M) of steps after which the chord-map has periodic points on the boundary is even. Here it is 4: through every point of the circular arcs of ∂K passes a square inscribed in K and circumscribed about B. (c) V. Yaskin, N. Zhang (arXiv:1509.08174), Corollary 3.5: for origin-symmetric K, L a disc D ⊂ int(K∩L) that is not centred at the origin suffices for uniqueness; here the disc is centred at the origin.
* *Status in print.* I found no planar counterexample. arXiv:1509.08174 (2015) and arXiv:2610.10229 (October 2026) say that the problem is open even in the plane. In higher dimensions counterexamples were announced recently: a preprint of S. Chen for dimension 3 (November 2026; number 2611.00442v1 on a preprint server other than arXiv) and arXiv:2612.32525 for dimension 4 (December 2026); I did not check these proofs; there one of the two bodies is a ball, which is impossible in the plane by (a), and the methods are different. So Theorem 1 answers Problem 5 with yes, in every C^k neighbourhood of the disc of radius √2, and disproves the planar case (with L a disc) of Conjecture 2 of Barker and Larman.

## 13. What was used

Textbook facts only: the inverse function theorem, Fourier series and the L¹ bound of a convolution kernel, the discrete Gronwall inequality, the interpolation inequalities of Hadamard, Landau and Kolmogorov (Lemma 1(a)), and the fact that a closed curve with positive curvature and total curvature 2π bounds a strictly convex body. No fixed point theorem, no analytic functions and no published hard theorem is needed.
