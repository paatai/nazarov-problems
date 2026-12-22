Curated by Paata Ivanisvili

# N052(a) for 4/3 <= s < 3/2: reduction to a positivity statement for a kernel with a scale-dependent exponent

Constructor A, fourth part. Started Tuesday 22 December 2026, 05:55 PT; this version 08:45 PT. Supplement to `constructor_A.md` (= [A]; "[A, 4.5]" means Section 4.5 there; its audited text has md5 5b7bfee3ee863cacacdef634796fd4ee). Notation of [A].

**Status: CONDITIONAL.** Theorem A4.1 (Section 1) is proved: if there is a "running system" (W,Ψ) with the positivity property (RF) for (s,d), then every nice reflectionless measure for the s-Riesz transform in R^d is zero, for 1<s<3/2. (RF) is a statement about explicit quadratic forms, without measures. It is NOT proved, and we do not know whether it is true. Section 3 shows that the choice of Ψ which gives [A, Theorem 4] for homogeneous W never satisfies (P1) for a running W; for homogeneous kernels in R^d, 3<=d<=6, the numerics suggest that other corrections with the needed properties exist (4.3); for a running kernel the numerical search was inconclusive (4.4). So N052(a) for s in [4/3+η_d,3/2) is NOT claimed.
This replaces the conditional Proposition 10.1 of [A], whose hypothesis (RP) is harder to test.

---

# 1. Statement

Let d>=3, 1<s<3/2, κ_c=2(2-s), so 1<κ_c<2 and s<3-s.

**Running systems.** Choose 0<κ_1<κ_c and s<κ_2<3-s, and a smooth W:(0,∞)->(-∞,0) with W'>0, W(∞)=0 and, for every j>=0,

    |(r d/dr)^j W'(r)| <= C_j r^{-s-κ_1} for 0<r<=1,      |(r d/dr)^j W'(r)| <= C_j r^{-s-κ_2} for r>=1.

For example W'(r)=r^{-s}exp(-∫_0^{log r}κ(t)dt) with a smooth κ that increases from κ_1 to κ_2, all derivatives of κ bounded and κ(t)-κ_1, κ(t)-κ_2 integrable at -∞, +∞ respectively. Put K_W(z)=W'(|z|)z/|z|=∇(W(|.|))(z). (At small scales K_W is comparable to K_{s+κ_1}, at large scales to K_{s+κ_2}: the exponent "runs" from s+κ_1 to s+κ_2.)
Let Ψ:(0,∞)^2->R be Borel with |Ψ(p,q)|<=C(1+p^{-s-1})(1+q^{1-s-κ_1}). For y,z in R^d\{0}, y != z, put

    𝒦(y,z) = ½[ |y|^{-s-1}y.K_W(y-z) + |z|^{-s-1}z.K_W(z-y) ]
             + ½[ Ψ(|y|,|y-z|) - Ψ(|y|,|z|) + Ψ(|z|,|y-z|) - Ψ(|z|,|y|) ],

and for ρ bounded with compact support 𝒬_x(ρ)=∬𝒦(y-x,z-x)ρ(y)ρ(z)dydz. The integral converges absolutely, also after a further integration of ρ(x)𝒬_x(ρ) in x: 𝒦 is bounded by a sum of products of two factors among |y|^{-s-1}, |z|^{-s-1}, |y-z|^{-s-κ_1}, |y|^{1-s-κ_1}, |z|^{1-s-κ_1} and 1, in which no factor occurs twice for the same difference, and s+1<d, s+κ_1<3<=d.

**(RF) for (s,d).** There are κ_1, κ_2, W, Ψ as above and 0<a_0<b_0 with

(P1) 𝒬_0(ρ)>=0 for all real ρ in C_c^∞(R^d);
(P2) for every φ in C_c^∞((a_0,b_0)) with ∫_0^∞φ(t)t dt=0 and every spherical harmonic Y there is c(φ,Y)>0 such that for all real ρ in C_c^∞(R^d)

    𝒬_0(ρ) >= c(φ,Y) ∫_1^2 | ∫φ(|y|/r)Y(y/|y|)ρ(y)dy |^2 dr/r.

By translation 𝒬_x satisfies the same with y-x in place of y.

**Theorem A4.1.** Let d>=3, 1<s<3/2, and suppose (RF) for (s,d). Then every nice reflectionless measure for the s-Riesz transform in R^d is zero.

*Remarks.* 1. For s<4/3 this is [A, Theorem 1]. New range: 4/3<=s<3/2 (for s<4/3+η_d the conclusion is known by [A, Theorem 5]).
2. The moment condition in (P2) cannot be dropped for even degrees: 2-planes through 0 must be null for 𝒬_0, because for a 2-plane L the field K_W*H^2|_L vanishes on L (symmetry), and the null part of 𝒦 integrates to 0 against (H^2|_L)^3; for even l the function φ(|y|)Y has the integral ∫φ t dt∫_{L∩S}Y over L. For odd l planes do not require it, but the weaker (P2) stated here is enough for the theorem (see 2.4). It allows that all measures |y|^{2-d}g(y/|y|)dy are null; the solutions of 4.3 with zeros for all l have this property.
3. It is enough to have (P1), (P2) for ρ>=0.
4. If (RF) holds for (s,d'), it holds for (s,d), 3<=d<d', with the same W and Ψ: for ρ in C_c^∞(R^d) apply it to the functions ρ(y')ζ_h(y'') on R^{d'}, ζ_h an approximate identity in the additional variables, and let h->0 (𝒦 is locally integrable with respect to the 3-dimensional products because s+κ_1<3 and s+1<3). So one system in a large dimension serves all smaller dimensions.

---

# 2. Proof of Theorem A4.1

Let μ be 1-nice and reflectionless, R>=1, ν=χ_Rμ, m=ν(R^d)<=(2R)^s, 0<ε<=1/4, ν_ε=ν*φ_ε. Constants C depend on d, s and the system (W,Ψ), not on μ, R, ε.

**2.0. The null part.** *For ρ bounded with compact support, ∫𝒬_x(ρ)ρ(x)dx=∫R^sρ.(K_W*ρ)ρdx.*
The first bracket of 𝒦 gives ∫(K_W*ρ)(y).∫|y-x|^{-s-1}(y-x)ρ(x)dx ρ(y)dy=∫(K_W*ρ).R^sρ ρ. For the second put p=|x-y|, q=|x-z|, r=|y-z| and T(p,q,r)=½[Ψ(p,r)-Ψ(p,q)+Ψ(q,r)-Ψ(q,p)]. Its integral against ρ(x)ρ(y)ρ(z) is, by Fubini (absolute convergence) and permutation of the names of the three points,
∭½[Ψ(p,r)+Ψ(q,r)-Ψ(p,q)-Ψ(q,p)]ρρρ = ∭½[Ψ(p,q)+Ψ(q,p)-Ψ(p,q)-Ψ(q,p)]ρρρ = 0, since (p,r) and (q,r) become (p,q) or (q,p) after exchanging y with x or z with x. (Equivalently: the sum of T over the three choices of the centre is 0 pointwise.)

**2.1. From ν_ε to ν.** Let F=K_W*φ_ε*φ_ε*ν and J_W^0=½∬K_s(a-b).[F(a)-F(b)]dν(a)dν(b). The proof of [A, 4.2] uses only the oddness of the second kernel and the bounds (4.1) for it. By the bounds for W' and κ_2>κ_1, |K_W(z)|<=C|z|^{-s-κ_1} and |∇K_W(z)|<=C|z|^{-s-κ_1-1} for all z != 0. So these bounds hold with s'=s+κ_1, and

    (2.1)   | ∫R^sν_ε.(K_W*ν_ε)dν_ε - J_W^0 | <= C ε^{-κ_1}∫_0^∞Φ(r)ω_{κ_1}(r/ε)dr/r,     Φ(r)=∫θ_ν(x,r)^2dν(x).

By [A, Lemma 6.2] H_{κ_1}(0+)<∞ (its hypotheses: s<=3; s+κ_1/2<2, so (NI) on [0,κ_1]; s+κ_1<d), and as in the proof of [A, Lemma 6.1] the right side of (2.1) tends to 0 along some sequence ε_j->0.

**2.2. The boundary term.** *Let κ' in (max(κ_1,2(s-1)),κ_c); this interval is not empty since κ_1<κ_c and 2(s-1)<2(2-s) for s<3/2. Then for all 0<ε<=1/4*

    (2.2)   |J_W^0| <= C m { R^{-1-κ'/2}(1+log R)^{3/2} + R^{-κ_2} }.

Proof. As in [A, (4.4)], by the reflectionless property (F3), J_W^0=lim_{δ->0}½∬(K_W*φ_ε*φ_ε)(x-z).[V_δ(x)-V_δ(z)]dνdν, and by (4.5), θ_μ<=1 and (F1), |V_δ(x)-V_δ(z)|<=C(ϱ/R)L(ϱ), ϱ=|x-z|>=δ, L(ϱ)=1+log^+(R/ϱ) (as in [A, 4.4]).
|K_W*φ_ε*φ_ε(u)|<=C(ε+|u|)^{-s}ω(ε+|u|) with ω(r)=r^{-κ_1} for r<=1, ω(r)=r^{-κ_2} for r>=1. As in [A, 4.4] this gives

    |J_W^0| <= (C/R)∫dν(x)∫_ε^{16R} θ_ν(x,r) r ω(r) L(r) dr/r.

By the Cauchy–Schwarz inequality with the weight r^{-κ'} and [A, Proposition 6.3(a)] for κ' (allowed since κ'<κ_c)

    |J_W^0| <= (C/R)( ∫∫_0^∞θ_ν^2r^{-κ'}(dr/r)dν )^{1/2}( m∫_0^{16R}r^{2+κ'}ω(r)^2L(r)^2dr/r )^{1/2} <= (C/R)(mR^{-κ'})^{1/2}(mI)^{1/2}.

In I the part r<=1 is at most C(1+log R)^2, because 2+κ'-2κ_1>0. In the part r>=1 the exponent is e=2+κ'-2κ_2: it is at most C(1+log R)^3 if e<=0, and at most CR^e if e>0. So R^{-1}(mR^{-κ'}mI)^{1/2} is at most Cm{R^{-1-κ'/2}(1+log R)^{3/2}+R^{-1-κ'/2+e/2}}, and -1-κ'/2+e/2=-κ_2. QED

**2.3. Vanishing square functions.** Let φ, Y be as in (P2) and g_r(u)=φ(|u|/r)Y(u/|u|), a function in C_c^∞(R^d\{0}). By 2.0, (P1), (P2), (2.1) and (2.2), along the sequence ε_j

    c(φ,Y)∫∫_1^2|g_r*ν_{ε_j}(x)|^2(dr/r)dν_{ε_j}(x) <= ∫𝒬_x(ν_{ε_j})dν_{ε_j}(x) <= |J_W^0|+o(1) <= Cm{...}+o(1)   (j->∞),

where g_r*ν(x)=∫g_r(y-x)dν(y) up to the sign of Y, which does not matter. The left side converges to c(φ,Y)∫∫_1^2|g_r*ν(x)|^2(dr/r)dν(x), because g_r*ν_ε->g_r*ν uniformly for r in [1,2] and ν_ε->ν weakly. Since m<=(2R)^s, the right side of (2.2) is at most C{R^{s-1-κ'/2}(1+log R)^{3/2}+R^{s-κ_2}}, which tends to 0 as R->∞ because κ'>2(s-1) and κ_2>s. For fixed x, g_r*χ_Rμ(x)=g_r*μ(x) for large R. So by Fatou's lemma ∫∫_1^2|g_r*μ(x)|^2(dr/r)dμ(x)=0, and by continuity in (x,r), taking r=1,

    ∫φ(|y-x|)Y((y-x)/|y-x|)dμ(y)=0     for every x in supp μ.      (2.3)

Apply this to the measures μ_λ(F)=λ^{-s}μ(λF), which are 1-nice and reflectionless: (2.3) holds for φ(./λ), λ>0. Every φ_1 in C_c^∞(0,∞) with ∫φ_1t dt=0 is a finite sum of functions φ(./λ), λ>0, with φ as in (P2): take a smooth partition of unity on the logarithmic scale into pieces so short that two adjacent ones fit into (a_0,b_0) after dilation, and correct the moments of adjacent pieces. So (2.3) holds for all φ in C_c^∞(0,∞) with ∫φt dt=0 and all Y.

**2.4. Conclusion.** Let x in supp μ. For every Y the functional φ->∫φ(|y-x|)Y((y-x)/|y-x|)dμ(y) on C_c^∞(0,∞) vanishes on the kernel of φ->∫φt dt, so it is a multiple of this functional, and is multiplied by λ^2 when φ is replaced by φ(./λ), λ>0. By the Stone–Weierstrass argument of [A, 5.1] μ(x+λF)=λ^2μ(x+F) for all x in supp μ, λ>0 and Borel sets F in R^d\{0}. As in [A, 5.1] with σ=2, either μ=aδ_{x_0} or μ=cH^2|_L with a 2-plane L, or μ=0. A nice measure has no atoms, and cH^2|_L is nice only for c=0, because s<2. So μ=0. QED

---

# 3. The correction of [A] never works for a running kernel

For homogeneous W (W'(r)=r^{-s-κ}) the form of [A, Theorem 4] is the form 𝒦 of Section 1 with Ψ(p,u)=-p^{-s-1}V(u), where V(u)=½[(1+s)W(u)+uW'(u)]; for this W one has V=(1-κ/2)W. This choice of Ψ is allowed for every running system. It never works:

**Proposition A4.2.** Let d>=3, 1<s<3/2, let W be any running system as in Section 1, and let Ψ(p,u)=-p^{-s-1}V(u). Then (P1) fails. More precisely, for every l>=0 and every real spherical harmonic Y of degree l (normalized in L^2(S^{d-1})) there is a real g in C_c^∞(0,∞) with 𝒬_0(g(|y|)Y(y/|y|))<0.

*Proof.* Suppose that 𝒬_0(gY)>=0 for all real g in C_c^∞(0,∞).
(a) *Mellin transforms.* For ρ=gY with a complex g in C_c^∞(0,∞) put ρ^(w)=∫|y|^{-w}Y(y/|y|)ρ(y)dy=∫_0^∞g(r)r^{d-1-w}dr. This is an entire function that decreases rapidly on vertical lines, uniformly for Re w in compact sets.
For complex κ in Σ={0<Re κ<3-s} let W_κ(r)=-r^{1-s-κ}/(s+κ-1), V_κ=(1-κ/2)W_κ, let 𝒦_κ be the kernel of Section 1 with W_κ and Ψ_κ(p,u)=-p^{-s-1}V_κ(u), and let B^κ(ρ,ρ')=∬𝒦_κ(y,z)ρ(y)ρ'(z)dydz, a symmetric bilinear form. (Since s+Re κ<3<=d, 𝒦_κ is integrable against ρ⊗ρ', uniformly for κ in compact subsets of Σ.)
For real κ in Σ and real ρ, [A, Theorem 4(b)] says B^κ(ρ,ρ)=∫_Rβ_l(ξ;κ)|ρ^(s+κ/2+iξ)|^2dξ, because κ<3-s<2 and the components of ρ in the other harmonics vanish. As ρ^(w̄) is the conjugate of ρ^(w) for real ρ, and β_l is even in ξ, polarization gives

    (3.1)   B^κ(ρ,ρ') = ∫_R β_l(ξ;κ) ρ^(s+κ/2+iξ) ρ'^(s+κ/2-iξ) dξ

for all real κ in Σ and all ρ,ρ' of the form gY. Here β_l(ξ;κ)=c(d,s,κ)ξ(k_l(ξ;κ)-k_l(-ξ;κ))/(2i) with k_l(ξ;κ) as in [A, Theorem 4(b)], σ=s+κ/2. This is analytic in κ in Σ: the Γ-factors in the numerator of k_l have no poles for 0<Re κ<3-s and real ξ (Γ((l-1+κ/2-iξ)/2) has poles only for Re κ=2-2l-4n, n>=0). By Stirling's formula, with Re κ fixed the exponential factors of the Γ-functions in k_l and in c(d,s,κ) cancel, so |β_l(ξ;κ)|<=C(1+|ξ|+|Im κ|)^N, uniformly for Re κ in compact subsets of (0,3-s). So both sides of (3.1) are analytic in κ, and (3.1) holds for all κ in Σ.
(b) *Superposition.* Let c(κ)=∫_0^∞W'(r)r^{s+κ-1}dr. By the bounds for W' the integral converges for κ_1<Re κ<κ_2, and c is analytic there, c(κ̄)=conj c(κ), and c(κ)>0 for real κ, because W'>0. Fix κ_0 in (κ_1,κ_2). As a function of log r, W'(r)r^{s+κ_0} is smooth and decays exponentially at ±∞ together with all its derivatives; so λ->c(κ_0+iλ) is a Schwartz function, and by Mellin inversion W'(r)=(1/2π)∫_Rc(κ_0+iλ)r^{-s-κ_0-iλ}dλ. Integrating from r to ∞ we get W=(1/2π)∫c(κ_0+iλ)W_{κ_0+iλ}dλ, and hence V=(1/2π)∫c(κ_0+iλ)V_{κ_0+iλ}dλ. As 𝒦 depends linearly on W, the form 𝒬_0 (extended to complex ρ as a bilinear form) is (1/2π)∫c(κ_0+iλ)B^{κ_0+iλ}dλ, with absolute convergence. By (3.1), with γ_0=s+κ_0/2,

    𝒬_0(ρ,ρ') = (1/2π)∬ c(κ_0+iλ) β_l(ξ;κ_0+iλ) ρ^(γ_0+iλ/2+iξ) ρ'^(γ_0+iλ/2-iξ) dξdλ.

Substitute λ=α-β, ξ=(α+β)/2 (Jacobian 1), and take ρ'=ρ̄; since ρ̄^(w̄)=conj ρ^(w), we have ρ̄^(γ_0-iβ)=conj ρ^(γ_0+iβ), and

    (3.2)   𝒬_0(ρ,ρ̄) = (1/2π)∬ 𝓗(α,β) f(α) conj f(β) dαdβ,   f(α)=ρ^(γ_0+iα),   𝓗(α,β)=c(κ_0+i(α-β)) β_l((α+β)/2; κ_0+i(α-β)).

𝓗 is continuous with polynomial growth, and 𝓗(β,α)=conj 𝓗(α,β), because β_l(ξ;κ̄)=conj β_l(ξ;κ) for real ξ (β_l is real for real κ).
(c) *Positivity.* For ρ=ρ_1+iρ_2 with real ρ_j=g_jY, 𝒬_0(ρ,ρ̄)=𝒬_0(ρ_1)+𝒬_0(ρ_2)>=0, as 𝒬_0 is symmetric and real. With G(t)=g(e^t)e^{(d-γ_0)t} we have f=Ĝ, and g runs through C_c^∞(0,∞) if G runs through C_c^∞(R). So the right side of (3.2) is >=0 for all f in a dense subspace of the Schwartz space, hence for all Schwartz functions f (𝓗 has polynomial growth). Letting f tend to Σζ_jδ_{α_j} we see that the matrices (𝓗(α_j,α_k)) are positive semidefinite, for all finite sets of real α_j.
(d) *Contradiction.* 𝓗(0,0)=c(κ_0)β_l(0;κ_0)=0. So |𝓗(0,α)|^2<=𝓗(0,0)𝓗(α,α)=0, that is c(κ_0-iα)β_l(α/2;κ_0-iα)=0 for all real α. As c is continuous and c(κ_0)>0, β_l(α/2;κ_0-iα)=0 for small |α|. Near ξ=0, k_l(ξ;κ) is analytic in (ξ,κ) for κ near κ_0 (the argument (l-1+κ/2)/2 of the second Γ-factor is not a non-positive integer), and β_l is even in ξ and vanishes at ξ=0; so β_l(ξ;κ)=b_l(κ)ξ^2+O(ξ^4) uniformly for κ near κ_0. Hence β_l(α/2;κ_0-iα)=b_l(κ_0)α^2/4+O(|α|^3), and b_l(κ_0)=0. But κ_0<3-s<2, s+κ_0<3<=d and s<3, so [A, (3.6)] (with κ_1 replaced by κ_0) gives β_l(ξ;κ_0)>=c_lξ^2 for |ξ|<=1 with c_l>0; so b_l(κ_0)>=c_l>0, a contradiction. QED

*Remark.* The proof uses only that 𝒬_0 depends linearly on W and that for a pure power it is the form of [A], which vanishes at ξ=0 on the line Re w=s+κ/2 but not identically. So a correction Ψ that satisfies (RF) cannot be obtained by superposition from the corrections of [A] for pure powers. In (P2) the null exponent has to be 2 at all scales, whereas for the pure power r^{-s-κ} it is s+κ/2.

---

# 4. Null measures, necessary conditions and numerical experiments (not proofs)

**4.1. Null planes and null cones [computation, formal].** Suppose (P1). If P is a 2-plane, then 𝒬_x(P,P)=0 for x in P (Remark 2 in Section 1), so 𝒬_x(P,ρ)=0 for all ρ by the Cauchy–Schwarz inequality for the form 𝒬_x>=0. Write T(ρ_1,ρ_2,ρ_3) for the symmetric trilinear form with T(ρ,ρ,ρ)=∫R^sρ.(K_W*ρ)ρdx. In T(P,P,ρ) only the terms with the centre in supp ρ remain, and R^sP=K_W*P=0 on P; so ∫𝒬_x(P,P)ρ(x)dx=∫R^sP.(K_W*P)ρdx for all ρ. Hence for a plane P at distance t>0 from x

    𝒬_x(P,P) = R^sP(x).(K_W*P)(x) = 4π^2 t^{3-s}|W(t)|/(s-1)     (d>=3),

for every Ψ with (P1): the values of 𝒬_x on planes do not depend on Ψ. For a running W they behave like t^{κ_c-κ_1} for small t (they increase) and like t^{κ_c-κ_2} for large t (they decrease), κ_c=2(2-s).
If all 2-homogeneous measures |y|^{2-d}g(y/|y|)dy are null for 𝒬_0 (this contains the planes through 0), then, as such measures are superpositions of rays with the density r dr, this means

    (4.1)   ∫_0^∞ 𝒦(rω,z) r dr = 0     for all unit vectors ω and all z != 0,

one equation for one function of two variables (Ψ), for every W. For W'(r)=r^{-s-κ} and Ψ(p,u)=p^{-2σ}h(u/p), σ=s+κ/2=2+τ, it becomes, with u=(r^2-2rc+1)^{1/2} and W(u)=-u^{1-s-κ}/(s+κ-1), an equation for one function of one variable:

    (4.2)   ∫_0^∞ (r+r^{1+2τ}) [h(u)-h(r)] dr = -∫_0^∞ { (s-1)r^{-s}(W(u)-W(1)) + (1-rc) r W'(u)/u } dr,     -1<=c<=1.

For κ=κ_c the correction of [A] (h(x)=(1-κ_c/2)(s+κ_c-1)^{-1}x^{1-s-κ_c}) solves it, because then all 2-homogeneous measures are null for [A, Theorem 4]; we checked this numerically (relative error below 10^{-6}).

**4.2. Stacks of parallel planes [numerical, `code_A4/stacks_sdp.py`].** For densities that are invariant under translations by a 2-plane L, that is ρ=∫f(t)H^2|_{L+te}dt with a unit vector e in L^⊥, the form 𝒬_0 becomes a quadratic form ∬q(t_1,t_2)f(t_1)f(t_2)dt_1dt_2 on R. (P1) with null planes through 0 requires, formally, that q is positive semidefinite, q(-t_1,-t_2)=q(t_1,t_2), q(0,t)=0, q(t,t)=4π^2|t|^{3-s}|W(|t|)|/(s-1), and
q(t_1,t_2)+q(-t_1,t_2-t_1)+q(-t_2,t_1-t_2)=S(t_1,t_2) for all t_1,t_2, where S(t_1,t_2) is the sum of ½[a(u)b(v)+a(v)b(u)] over the three choices (u,v)=(t_1,t_2), (-t_1,t_2-t_1), (-t_2,t_1-t_2) of the centre, a(t)=2πt|t|^{1-s}/(s-1) and b(t)=2πt|W(|t|)| (the normal components of R^sP and K_W*P). This is a necessary condition for (RF) that does not depend on d.
We solved the corresponding semidefinite program for s=1.4 with an exponent running from κ_1=0.4 to κ_2=1.55 and for s=1.45 with 0.3 to 1.5 (tanh profile), for heights in [e^{-6},e^8] to [e^{-9},e^{14}] with step 0.4–0.5 in log t (q(0,t)=0 is imposed only through q(t,t)->0 as t->0). It is feasible: the largest λ such that (q(t_i,t_j)/(q(t_i,t_i)q(t_j,t_j))^{1/2})-λI is positive semidefinite on a finer test grid was between 0.42 and 0.49 (it decreases slowly when the test grid is refined). So stacks of planes give no obstruction to (RF).

**4.3. Homogeneous kernels with null planes [numerical, `code_A4/homogeneous_lp.py`, `ray_equation_check.py`, output in `results.txt`].** For W'(r)=r^{-s-κ} and Ψ(p,u)=p^{-2σ}h(u/p) the form is diagonal in the Mellin variable, 𝒬_0(ρ)=Σ_{l,m}∫M_l(ξ)|ρ^_{lm}(σ+iξ)|^2dξ. The planes through 0 are null if and only if M_l(i(σ-2))=0 for all even l, and all 2-homogeneous measures are null if and only if this holds for all l. We looked by linear programming for h (a piecewise linear correction on a logarithmic grid of |y-z|/|y|, equal to the correction of [A] near the diagonal) such that for l<=L

    M_l(i(σ-2))=0 for even l (or for all l),   M_l(ξ) >= c(1+l^2+ξ^2)^{(s+κ-d-3)/2}(ξ^2+(σ-2)^2+0.01·(l mod 2)) for all real ξ

(the term 0.01 only in the version with zeros for even l), with c as large as possible; the zeros are required up to 1% of the size of the right side at ξ=0 (with (σ-2)^2 replaced by max((σ-2)^2,10^{-3})). For small ξ the right side has the size of the multiplier of [A] with its double zero at 0 moved to ±i(σ-2). The multipliers were checked against the closed form of [A] and, for a solution in d=3, against (4.2) in a second, independent discretization (the coefficients of the defect of (4.2) were below 2·10^{-4} for l<=16; for the correction of [A] with κ=1.55 they are up to 1.6).
*Zeros for all l, d=3:* there were solutions with c>0 for all the pairs tried with κ between κ_c-0.3 and 3-s, if the range of |y-z|/|y| in the program is wide enough (e^{±14} for κ close to 3-s or well below κ_c): s=1.35, κ=1, 1.45; s=1.4, κ=0.9, 1.3, 1.5, 1.55; s=1.45, κ=0.8, 1.48, 1.52; s=1.48, κ=1.49; s=1.49, κ=1.5 (L=16 or 24; s=1.4, κ=1.5 also with L=40). For s=1.4, |y-z|/|y| in [1/e,1], these h differ from the correction of [A] by at most about 1% for κ=1.3 and 5% for κ=1.5. For s=1.4 there were solutions of this kind also for d=4 (κ=1.3, 1.5), but none was found for d=5, 6 with κ=1.5.
*Zeros for even l, L=16, s=1.4, κ=1.1, 1.2=κ_c, 1.5:* solutions with c>0 for d=3, 4, 5, 6. For d=8 only for κ=κ_c (with these bounds for h).
So for 3<=d<=6 the numerics suggest that homogeneous corrections with null planes and positive multipliers exist for κ on both sides of κ_c, up to some κ>s. This is in contrast to the remark in [A, 10.4] that linear programs gave no positive form with null planes (see `errata_A.md`).
*What it would give.* Suppose that such corrections h_κ exist for all κ in a vertical strip that contains [κ_1,κ_2] in its interior, analytic in κ and real for real κ, with M_l(ξ;κ)=(ξ^2+(κ-κ_c)^2/4)N_l(ξ;κ) for even l; put N_l=M_l for odd l. For a running W take Ψ=(1/2π)∫c(κ_0+iλ)Ψ_{κ_0+iλ}dλ, as in Section 3 (b), with κ_0=κ_c. Since ((α+β)/2)^2+(i(α-β)/2)^2=αβ, the kernel (3.2) is αβ·c(κ_c+i(α-β))N_l((α+β)/2;κ_c+i(α-β)) for even l. So for ρ=|y|^{2-d}G(log|y|)Y the form is exactly

    𝒬_0(ρ,ρ̄) = (1/2π)∬ c(κ_c+i(α-β)) N_l((α+β)/2; κ_c+i(α-β)) ĝ(α) conj ĝ(β) dαdβ,     g=G' for even l,  g=G for odd l,

that is, the form of the operator with the Weyl symbol 2π[N_l(ξ;κ_c-∂_t)w](t), w(t)=W'(e^t)e^{(s+κ_c)t}. In particular planes through 0 are null for every running W. If the exponent κ(t) of W varies slowly (on the scale 1/ε), this symbol is, up to a factor that varies slowly with t and relative errors O(ε), N_l(ξ;κ(t-log(1+l^2+ξ^2)^{1/2}))>0; so one expects the operator to be positive, uniformly in l, if N_l satisfies symbol estimates that are uniform in l, and (P1), (P2) would follow. [route, not proved]

**4.4. The full problem [numerical, inconclusive].** We also looked for Ψ directly for a running W, by semidefinite programming in the variables log|y|, log|y-z| for degrees l<=L on a window [e^{-T},e^{T}]; for even l the mode |y|^{2-d}Y was projected out. With L=16, T=10 the program was feasible with clear margins for (d,s)=(3,1.35), (3,1.4), (3,1.45), (4,1.4), (4,1.5), (4,1.8), (6,1.45), but not for d=12. The solutions did not survive a finer test: for (d,s)=(3,1.4), checked on T=14 with a finer grid, the form was positive for l<=16 but strongly negative for l>=20. Runs with other parametrizations gave forms that were positive for 2<=l<=64 but negative for l=0,1 (d=3, s=1.4), or no feasible point (d=4, s=1.45). A part of these failures comes from the discretization (near the diagonal y=z the coefficient of -|y|^{-s-1}W(|y-z|) in Ψ has to be 1-κ_loc/2, κ_loc the local exponent of W at the scale |y-z|). So we cannot say whether (RF) holds for some (s,d).

---

# 5. What is missing

(RF) for a single pair (s,d) with 4/3<=s<3/2. It would give N052(a) and N047 for this s in dimension d (and in all dimensions 3<=d'<=d by Remark 4 in Section 1) and, since the set of admissible s is open [A, B.5], also for s in a neighbourhood.
A concrete route: (i) prove that corrections h_κ as in 4.3 exist for all κ in a strip around [κ_1,κ_2], κ_1<κ_c<s<κ_2, with multipliers that are positive (after the division by ξ^2+(κ-κ_c)^2/4 for even l) and satisfy symbol estimates that are uniform in l and κ; for 3<=d<=6 the numerics in 4.3 support this; (ii) prove the positivity of the operator in 4.3 for a slowly varying exponent. By Proposition A4.2 the correction of [A] cannot be used if κ != κ_c. Both steps concern explicit kernels only, not measures.
