Curated by Paata Ivanisvili

# N052(a) for 4/3 <= s < 3/2: reduction to a statement about homogeneous kernels, with numerical evidence

Constructor A, fourth part. Started Tuesday 22 December 2026, 05:55 PT; this version 09:30 PT. Supplement to `constructor_A.md` (= [A]; "[A, 4.5]" means Section 4.5 there; its audited text has md5 5b7bfee3ee863cacacdef634796fd4ee). Notation of [A].

**Status: CONDITIONAL.** Proved: (1) Theorem A4.1: if there is a "running system" (W,N), a kernel whose exponent depends on the scale together with a null kernel, with the positivity property (RF) for (s,d), then every nice reflectionless measure for the s-Riesz transform in R^d is zero, for 1<s<3/2. (2) Proposition A4.2: the choice of Ψ which gives [A, Theorem 4] for homogeneous kernels never works for a running kernel. (3) Proposition A4.3: (RF) follows from a hypothesis (HF) which concerns only homogeneous kernels: a family of corrections, analytic in the exponent κ, for which all 2-homogeneous measures (in particular 2-planes) are null and the Mellin multipliers are otherwise positive, with bounds that are uniform in the degree. NOT proved: (HF) or (RF) for any pair (s,d) with s>=4/3; so N052(a) for s in [4/3+η_d,3/2) is NOT claimed. Numerical evidence (Section 4): for d=3 (several s in (4/3,3/2)) and d=4 (s=1.4, 1.45) such corrections exist for the first degrees (l<=16 to 40), with multipliers of uniform size in the tested range; the analyticity in κ and the bounds for all l were not checked.
This replaces the conditional Proposition 10.1 of [A]; its hypothesis (RP) is about measures.

---

# 1. Statement

Let d>=3, 1<s<3/2, κ_c=2(2-s), so 1<κ_c<2 and s<3-s.

**Running systems.** Choose 0<κ_1<κ_c and s<κ_2<3-s, and a smooth W:(0,∞)->(-∞,0) with W'>0, W(∞)=0 and, for every j>=0,

    |(r d/dr)^j W'(r)| <= C_j r^{-s-κ_1} for 0<r<=1,      |(r d/dr)^j W'(r)| <= C_j r^{-s-κ_2} for r>=1.

For example W'(r)=r^{-s}exp(-∫_0^{log r}κ(t)dt) with a smooth κ that increases from κ_1 to κ_2, all derivatives of κ bounded and κ(t)-κ_1, κ(t)-κ_2 integrable at -∞, +∞ respectively. Put K_W(z)=W'(|z|)z/|z|=∇(W(|.|))(z). (At small scales K_W is comparable to K_{s+κ_1}, at large scales to K_{s+κ_2}: the exponent "runs" from s+κ_1 to s+κ_2.)
A *null kernel* is a Borel function N(p,q,r) of p,q,r>0 with N(p,q,r)=N(q,p,r) and N(p,q,r)+N(p,r,q)+N(q,r,p)=0. Example: N(p,q,r)=½[Ψ(p,r)-Ψ(p,q)+Ψ(q,r)-Ψ(q,p)] for a Borel function Ψ on (0,∞)^2 (the only kind used in Section 3). Suppose that for every T>0 and 0<p,q,r<=T, |N(p,q,r)|<=C_TΣ_jp^{-α_j}q^{-β_j}r^{-γ_j}, a finite sum with α_j,β_j,γ_j in [0,3) and α_j+β_j+γ_j<6. For y,z in R^d\{0}, y != z, put

    𝒦(y,z) = ½[ |y|^{-s-1}y.K_W(y-z) + |z|^{-s-1}z.K_W(z-y) ] + N(|y|,|z|,|y-z|),

and for ρ bounded with compact support 𝒬_x(ρ)=∬𝒦(y-x,z-x)ρ(y)ρ(z)dydz. The integral converges absolutely, also after a further integration of ρ(x)𝒬_x(ρ) in x: on bounded sets 𝒦(y-x,z-x) is bounded by a finite sum of products of powers of the three distances |y-x|, |z-x|, |y-z| with exponents in (-3,0] and total exponent larger than -6 (for the first bracket |y|^{-s}|y-z|^{-s-κ_1} and s+κ_1<3); as 3<=d, such products are integrable over bounded sets of (x,y,z), also near double and triple points.

**(RF) for (s,d).** There are κ_1, κ_2, W, N as above and 0<a_0<b_0 with

(P1) 𝒬_0(ρ)>=0 for all real ρ in C_c^∞(R^d);
(P2) for every φ in C_c^∞((a_0,b_0)) with ∫_0^∞φ(t)t dt=0 and every spherical harmonic Y there is c(φ,Y)>0 such that for all real ρ in C_c^∞(R^d)

    𝒬_0(ρ) >= c(φ,Y) ∫_1^2 | ∫φ(|y|/r)Y(y/|y|)ρ(y)dy |^2 dr/r.

By translation 𝒬_x satisfies the same with y-x in place of y.

**Theorem A4.1.** Let d>=3, 1<s<3/2, and suppose (RF) for (s,d). Then every nice reflectionless measure for the s-Riesz transform in R^d is zero.

*Remarks.* 1. For s<4/3 this is [A, Theorem 1]. New range: 4/3<=s<3/2 (for s<4/3+η_d the conclusion is known by [A, Theorem 5]).
2. The moment condition in (P2) cannot be dropped for even degrees: 2-planes through 0 must be null for 𝒬_0, because for a 2-plane L the field K_W*H^2|_L vanishes on L (symmetry), and the null part of 𝒦 integrates to 0 against (H^2|_L)^3; for even l the function φ(|y|)Y has the integral ∫φ t dt∫_{L∩S}Y over L. For odd l planes do not require it, but the weaker (P2) stated here is enough for the theorem (see 2.4). It allows that all measures |y|^{2-d}g(y/|y|)dy are null; the solutions of 4.3 with zeros for all l have this property.
3. It is enough to have (P1), (P2) for ρ>=0.
4. If (RF) holds for (s,d'), it holds for (s,d), 3<=d<d', with the same W and N: for ρ in C_c^∞(R^d) apply it to the functions ρ(y')ζ_h(y'') on R^{d'}, ζ_h an approximate identity in the additional variables, and let h->0 (𝒦 is locally integrable with respect to products of d-dimensional measures, because all exponents are larger than -3). So one system in a large dimension serves all smaller dimensions.

---

# 2. Proof of Theorem A4.1

Let μ be 1-nice and reflectionless, R>=1, ν=χ_Rμ, m=ν(R^d)<=(2R)^s, 0<ε<=1/4, ν_ε=ν*φ_ε. Constants C depend on d, s and the system (W,N), not on μ, R, ε.

**2.0. The null part.** *For ρ bounded with compact support, ∫𝒬_x(ρ)ρ(x)dx=∫R^sρ.(K_W*ρ)ρdx.*
The first bracket of 𝒦 gives ∫(K_W*ρ)(y).∫|y-x|^{-s-1}(y-x)ρ(x)dx ρ(y)dy=∫(K_W*ρ).R^sρ ρ. For the second put p=|x-y|, q=|x-z|, r=|y-z|. Its integral ∭N(p,q,r)ρ(x)ρ(y)ρ(z) is absolutely convergent, and by permutation of the names of the three points it is equal to ∭N(p,r,q)ρρρ and to ∭N(q,r,p)ρρρ (exchange x with y, or x with z, and use N(p,q,r)=N(q,p,r)). The sum of these three integrals is 0.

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

For homogeneous W (W'(r)=r^{-s-κ}) the form of [A, Theorem 4] is the form with kernel 𝒦 of Section 1 and the null kernel given by Ψ(p,u)=-p^{-s-1}V(u), where V(u)=½[(1+s)W(u)+uW'(u)]; for this W one has V=(1-κ/2)W. This choice of Ψ is allowed for every running system. It never works:

**Proposition A4.2.** Let d>=3, 1<s<3/2, let W be any running system as in Section 1, and let N be the null kernel of Section 1 with Ψ(p,u)=-p^{-s-1}V(u). Then (P1) fails. More precisely, for every l>=0 and every real spherical harmonic Y of degree l (normalized in L^2(S^{d-1})) there is a real g in C_c^∞(0,∞) with 𝒬_0(g(|y|)Y(y/|y|))<0.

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

*Numerical check* (`code_A4/check_prop_A42.py`, d=3, s=1.4, exponent from 0.9 to 1.5): (3.2) agrees with a direct evaluation of 𝒬_0 for l=1, 2, 3 (relative difference about 10^{-4}, the quadrature error), and on wide Gauss–Hermite functions G (ρ=|y|^{-1}G(log|y|)Y) the form has exactly one negative eigenvalue for l=0, 1, 2, 5.
*Remark.* The proof uses only that 𝒬_0 depends linearly on W and that for a pure power it is the form of [A], which vanishes at ξ=0 on the line Re w=s+κ/2 but not identically. So a correction Ψ that satisfies (RF) cannot be obtained by superposition from the corrections of [A] for pure powers. In (P2) the null exponent has to be 2 at all scales, whereas for the pure power r^{-s-κ} it is s+κ/2.

---

# 4. Null measures, necessary conditions and numerical experiments (not proofs)

**4.1. Null planes and null cones [computation, formal].** Suppose (P1). If P is a 2-plane, then 𝒬_x(P,P)=0 for x in P (Remark 2 in Section 1), so 𝒬_x(P,ρ)=0 for all ρ by the Cauchy–Schwarz inequality for the form 𝒬_x>=0. Write T(ρ_1,ρ_2,ρ_3) for the symmetric trilinear form with T(ρ,ρ,ρ)=∫R^sρ.(K_W*ρ)ρdx. In T(P,P,ρ) only the terms with the centre in supp ρ remain, and R^sP=K_W*P=0 on P; so ∫𝒬_x(P,P)ρ(x)dx=∫R^sP.(K_W*P)ρdx for all ρ. Hence for a plane P at distance t>0 from x

    𝒬_x(P,P) = R^sP(x).(K_W*P)(x) = 4π^2 t^{3-s}|W(t)|/(s-1)     (d>=3),

for every null kernel N with (P1): the values of 𝒬_x on planes do not depend on N. For a running W they behave like t^{κ_c-κ_1} for small t (they increase) and like t^{κ_c-κ_2} for large t (they decrease), κ_c=2(2-s).
If all 2-homogeneous measures |y|^{2-d}g(y/|y|)dy are null for 𝒬_0 (this contains the planes through 0), then, as such measures are superpositions of rays with the density r dr, this means

    (4.1)   ∫_0^∞ 𝒦(rω,z) r dr = 0     for all unit vectors ω and all z != 0,

one equation for one function of two variables (Ψ), for every W. For W'(r)=r^{-s-κ} and Ψ(p,u)=p^{-2σ}h(u/p), σ=s+κ/2=2+τ, it becomes, with u=(r^2-2rc+1)^{1/2} and W(u)=-u^{1-s-κ}/(s+κ-1), an equation for one function of one variable:

    (4.2)   ∫_0^∞ (r+r^{1+2τ}) [h(u)-h(r)] dr = -∫_0^∞ { (s-1)r^{-s}(W(u)-W(1)) + (1-rc) r W'(u)/u } dr,     -1<=c<=1.

For κ=κ_c the correction of [A] (h(x)=(1-κ_c/2)(s+κ_c-1)^{-1}x^{1-s-κ_c}) solves it, because then all 2-homogeneous measures are null for [A, Theorem 4]; we checked this numerically (relative error below 10^{-6}).

**4.2. Stacks of parallel planes [numerical, `code_A4/stacks_sdp.py`].** For densities that are invariant under translations by a 2-plane L, that is ρ=∫f(t)H^2|_{L+te}dt with a unit vector e in L^⊥, the form 𝒬_0 becomes a quadratic form ∬q(t_1,t_2)f(t_1)f(t_2)dt_1dt_2 on R. (P1) with null planes through 0 requires, formally, that q is positive semidefinite, q(-t_1,-t_2)=q(t_1,t_2), q(0,t)=0, q(t,t)=4π^2|t|^{3-s}|W(|t|)|/(s-1), and
q(t_1,t_2)+q(-t_1,t_2-t_1)+q(-t_2,t_1-t_2)=S(t_1,t_2) for all t_1,t_2, where S(t_1,t_2) is the sum of ½[a(u)b(v)+a(v)b(u)] over the three choices (u,v)=(t_1,t_2), (-t_1,t_2-t_1), (-t_2,t_1-t_2) of the centre, a(t)=2πt|t|^{1-s}/(s-1) and b(t)=2πt|W(|t|)| (the normal components of R^sP and K_W*P). This is a necessary condition for (RF) that does not depend on d.
We solved the corresponding semidefinite program for s=1.4 with an exponent running from κ_1=0.4 to κ_2=1.55 and for s=1.45 with 0.3 to 1.5 (tanh profile), for heights in [e^{-6},e^8] to [e^{-9},e^{14}] with step 0.4–0.5 in log t (q(0,t)=0 is imposed only through q(t,t)->0 as t->0). It is feasible: the largest λ such that (q(t_i,t_j)/(q(t_i,t_i)q(t_j,t_j))^{1/2})-λI is positive semidefinite on a finer test grid was between 0.42 and 0.49 (it decreases slowly when the test grid is refined). So stacks of planes give no obstruction to (RF).

**4.3. Homogeneous kernels with null planes or null cones [numerical, `code_A4/homogeneous_lp.py`, `ray_equation_check.py`, output in `results.txt`].** For W'(r)=r^{-s-κ} and Ψ(p,u)=p^{-2σ}h(u/p) the form is diagonal in the Mellin variable, 𝒬_0(ρ)=Σ_{l,m}∫M_l(ξ)|ρ^_{lm}(σ+iξ)|^2dξ. The planes through 0 are null if and only if M_l(i(σ-2))=0 for all even l, and all 2-homogeneous measures are null if and only if this holds for all l. We looked by linear programming for h (a piecewise linear correction on a logarithmic grid of |y-z|/|y|, equal to the correction of [A] near the diagonal) such that for l<=L

    M_l(i(σ-2))=0 for even l (or for all l),   M_l(ξ) >= c(1+l^2+ξ^2)^{(s+κ-d-3)/2}(ξ^2+(σ-2)^2+0.01·(l mod 2)) for all real ξ

(the term 0.01 only in the version with zeros for even l), with c as large as possible; the zeros are required up to 1% of the size of the right side at ξ=0 (with (σ-2)^2 replaced by max((σ-2)^2,10^{-3})). For small ξ the right side has the size of the multiplier of [A] with its double zero at 0 moved to ±i(σ-2). The multipliers were checked against the closed form of [A] and, for a solution in d=3, against (4.2) in a second, independent discretization (the coefficients of the defect of (4.2) were below 2·10^{-4} for l<=16; for the correction of [A] with κ=1.55 they are up to 1.6).
*Zeros for all l, d=3:* there were solutions with c>0 for all the pairs tried with κ between κ_c-0.3 and 3-s, if the range of |y-z|/|y| in the program is wide enough (e^{±14} for κ close to 3-s or well below κ_c): s=1.35, κ=1, 1.45; s=1.4, κ=0.9, 1.3, 1.5, 1.55; s=1.45, κ=0.8, 1.48, 1.52; s=1.48, κ=1.49; s=1.49, κ=1.5 (L=16 or 24; s=1.4, κ=1.5 also with L=40). For s=1.4, |y-z|/|y| in [1/e,1], these h differ from the correction of [A] by at most about 1% for κ=1.3 and 5% for κ=1.5. For the solution with κ=1.5 and L=40, M_l(ξ) divided by the right side (without c) lies between 1.4 and 2.2 for 2<=l<=41 and |ξ|<=100; so there is no loss as l grows. For d=4 there were solutions of this kind for s=1.4, κ=1.1, 1.3, 1.5, 1.55 and s=1.45, κ=1.48 (L=16); for d=5 only for s=1.4, κ=1.3, and not for κ=1.1, 1.4, 1.5 (with the bounds used for h).
*Zeros for even l only, L=16, s=1.4, κ=1.1, 1.2=κ_c, 1.5:* solutions with c>0 for d=3, 4, 5, 6; for d=8 only for κ=κ_c (with these bounds for h). Such solutions are not enough for Section 5: for large l the multipliers of both parities have the same asymptotic expansion in powers of 1/l, because it depends only on the behaviour of h near 0; so at κ=κ_c the multipliers of odd degree at ξ=0 are O(l^{-N}) for every N if h is smooth, and a uniform floor 0.01 is impossible for large odd l.
So for d=3 and d=4 there are corrections of the form Ψ with these properties for the first degrees, for κ on both sides of κ_c, up to some κ>s. This is in contrast to the remark in [A, 10.4] that linear programs gave no positive form with null planes (see `errata_A.md`).
*Interpretation.* These solutions satisfy the zero conditions only for l<=L, and they use large values of h for |y-z| much larger than |y|. `constructor_A5.md` gives an explicit h for which M_l(i(σ-2))=0 for ALL l>=1 and all d, with multipliers M_l, l>=1, that are positive in all computed cases; but for it M_0(i(σ-2))<0 when κ != κ_c. For corrections of the form Ψ the conditions for all l>=1 seem to determine h up to a constant; so with corrections of this form the condition for l=0 (that is, null planes) can presumably be satisfied together with them only for finitely many degrees at a time, and null kernels of a more general form are needed for (HF).
*What it gives.* Section 5 shows that a family of such corrections, analytic in κ and with bounds that are uniform in l, would imply (RF), and so N052(a) for these s and d.

**4.4. The full problem [numerical, inconclusive].** We also looked for Ψ directly for a running W, by semidefinite programming in the variables log|y|, log|y-z| for degrees l<=L on a window [e^{-T},e^{T}]; for even l the mode |y|^{2-d}Y was projected out. With L=16, T=10 the program was feasible with clear margins for (d,s)=(3,1.35), (3,1.4), (3,1.45), (4,1.4), (4,1.5), (4,1.8), (6,1.45), but not for d=12. The solutions did not survive a finer test: for (d,s)=(3,1.4), checked on T=14 with a finer grid, the form was positive for l<=16 but strongly negative for l>=20. Runs with other parametrizations gave forms that were positive for 2<=l<=64 but negative for l=0,1 (d=3, s=1.4), or no feasible point (d=4, s=1.45). A part of these failures comes from the discretization (near the diagonal y=z the coefficient of -|y|^{-s-1}W(|y-z|) in Ψ has to be 1-κ_loc/2, κ_loc the local exponent of W at the scale |y-z|). So we cannot say whether (RF) holds for some (s,d).

---

# 5. From homogeneous corrections to a running kernel (proved under a hypothesis on homogeneous kernels)

**Hypothesis (HF) for (s,d)** (d>=3, 1<s<3/2). There are 0<κ_-<κ_c and s<κ_+<3-s, numbers b in [0,κ_-/2), N_0 and δ in (0,1/2] with δ>(κ_+-κ_-)/4, and for κ in the strip S={κ_-<Re κ<κ_+} null kernels N_κ(p,q,r), homogeneous of degree -2s-κ, defined for p,q,r>0 with |p-q|<=r<=p+q, such that:
(a) κ->N_κ(p,q,r) is analytic in S and real for real κ, and |N_κ(p,q,r)|<=C(1+|Im κ|)^{N_0}Σ_jp^{-α_j}q^{-β_j}r^{-γ_j}, a finite sum with exponents α_j,β_j,γ_j in [0,3) (that may depend on κ, but stay in a compact subset of [0,3)). For real κ the homogeneous form with W_κ(r)=-r^{1-s-κ}/(s+κ-1) and N_κ is diagonal, 𝒬_0(ρ)=Σ_{l,m}∫_RM_l(ξ;κ)|ρ^_{lm}(s+κ/2+iξ)|^2dξ for ρ in C_c^∞(R^d\{0}).
(b) The multipliers M_l(ξ;κ) extend analytically to |Im ξ|<δ, κ in S, and M_l(i(κ-κ_c)/2;κ)=0 for all l if |κ-κ_c|/2<δ (that is, all 2-homogeneous measures are null).
(c) Put N_l(ξ;κ)=M_l(ξ;κ)/(ξ^2+(κ-κ_c)^2/4), ⟨ξ⟩=(1+l^2+ξ^2)^{1/2} and μ_l(ξ)=⟨ξ⟩^{s-d-3}. Then N_l(ξ;κ)=⟨ξ⟩^κν_l(ξ;κ) with

    |∂_ξ^jν_l(ξ;κ)| <= C_j(1+|Im κ|)^{N_j} μ_l(Re ξ)(1+|ξ|)^{-j}   (|Im ξ|<δ, κ in S, j>=0),      ν_l(ξ;κ) >= c_0 μ_l(ξ)   (ξ in R, κ in S real),

and the constants C_j, N_j, c_0>0 do not depend on l. (These are the sizes of the multiplier of [A], see 4.3.)

**Proposition A4.3.** If (HF) holds for (s,d), then (RF) holds for (s,d). Hence every nice reflectionless measure for the s-Riesz transform in R^d is zero.

So N052(a) for one s in [4/3,3/2) follows from a statement about homogeneous null kernels only. (For kernels N_κ of the special form with Ψ_κ(p,u)=p^{-2s-κ}h_κ(u/p) condition (b) is the linear equation (4.2) for one function h_κ of one variable, compare `constructor_A5.md`; condition (a) for them follows from |h_κ(x)|<=C(1+|Im κ|)^{N_0}x^{1-s-Re κ}(1+x)^b, b<2-s, with a corresponding bound for h_κ'.) For s>=4/3 one has κ_c<=s<κ_+, so κ on both sides of κ_c are needed.

*Proof.* C denotes constants that do not depend on l and ε.
**Step 1: the running system.** Fix κ_1 in (κ_-,κ_c) and κ_2 in (s,κ_+); then (κ_2-κ_1)/4<δ. For 0<ε<=1 let κ_ε(t)=κ_1+½(κ_2-κ_1)(1+tanh(εt)), w(t)=exp(-∫_0^t(κ_ε-κ_c)), W'(r)=r^{-s-κ_c}w(log r), W(∞)=0. As t->∓∞, w(t) is comparable to e^{-(κ_1-κ_c)t}, e^{-(κ_2-κ_c)t}, and all derivatives of log w are bounded; so W satisfies the bounds of Section 1. Let c(κ)=∫w(t)e^{(κ-κ_c)t}dt, κ_1<Re κ<κ_2, as in Section 3 (b). As w is analytic for |Im t|<π/(2ε), |c(κ_c+iλ)|<=C_εe^{-c_ε|λ|}. Put

    N(p,q,r) = (1/2π)∫_R c(κ_c+iλ) N_{κ_c+iλ}(p,q,r) dλ.

By (a) this is a null kernel, bounded for p,q,r<=T by a finite sum of products p^{-α}q^{-β}r^{-γ} with exponents in [0,3) and, by homogeneity, α+β+γ=2s+κ_c=4<6; so it is allowed in Section 1.
**Step 2: the form.** Let Y be a real spherical harmonic of degree l with norm 1 and ρ=|y|^{2-d}G(log|y|)Y, G in C_c^∞(R). As in Section 3, 𝒬_0(ρ,ρ̄)=(1/2π)∫c(κ_c+iλ)B^{κ_c+iλ}(ρ,ρ̄)dλ, where B^κ is the bilinear form for (W_κ,N_κ). By (a) B^κ is analytic in κ in S, and by (b) and polarization B^κ(ρ,ρ')=∫M_l(ξ;κ)ρ^(s+κ/2+iξ)ρ'^(s+κ/2-iξ)dξ for real κ in S, hence for all κ in S. Here ρ^(2+iα)=Ĝ(α)=∫G(t)e^{-iαt}dt. The substitution of Section 3 (b) with κ_0=κ_c gives the kernel c(κ_c+i(α-β))M_l((α+β)/2;κ_c+i(α-β)). Now ((α+β)/2)^2+(i(α-β))^2/4=αβ, and αβĜ(α)conj Ĝ(β)=Ĝ'(α)conj Ĝ'(β), where Ĝ' is the Fourier transform of g:=G'. So

    𝒬_0(ρ,ρ̄) = (1/2π)∬ c(κ_c+i(α-β)) N_l((α+β)/2;κ_c+i(α-β)) ĝ(α) conj ĝ(β) dαdβ = ⟨A_l g,g⟩,

where A_l=Op^W(a_l) is the Weyl quantization, ⟨Op^W(a)g,g⟩=(1/2π)∭a((t+t')/2,ξ)e^{iξ(t-t')}g(t')ḡ(t)dtdt'dξ, of a_l(t,ξ)=∫c(κ_c+iλ)N_l(ξ;κ_c+iλ)e^{-iλt}dλ. With L(ξ)=log⟨ξ⟩ and N_l=⟨ξ⟩^κν_l this is

    (5.1)   a_l(t,ξ) = 2π⟨ξ⟩^{κ_c} (P_ξw)(t-L(ξ)),      (P_ξw)(t)=(1/2π)∫c(κ_c+iλ)ν_l(ξ;κ_c+iλ)e^{-iλt}dλ.

**Step 3: the symbol.** *For |Im t|<=1 and |Im ξ|<δ, P_ξw(t)=w(t)[ν_l(ξ;κ_ε(t))+εr_l(t,ξ)] with |∂_t^i∂_ξ^jr_l|<=C_{ij}ε^iμ_l(Re ξ)(1+|ξ|)^{-j}.*
Let e_κ(t)=e^{-(κ-κ_c)t}, let M be large, κ_-<κ_-'<κ_1, κ_2<κ_+'<κ_+, and

    K(v)=(1/2πi)∫_{Re κ=κ'} ν_l(ξ;κ)(9-(κ-κ_c)^2)^{-M}e^{-(κ-κ_c)v}dκ,     κ_-'<=κ'<=κ_+'.

Since |κ_c|, |3-s-κ_c|<=2, |9-(κ-κ_c)^2|>=c(1+|κ|^2) in S, so K does not depend on κ' and |∂_ξ^jK(v)|<=C_jμ_l(Re ξ)(1+|ξ|)^{-j}min(e^{-(κ_+'-κ_c)v},e^{-(κ_-'-κ_c)v}). The operator Pf=K*(9-∂^2)^Mf is defined for functions f whose derivatives are O(e^{-(κ_1-κ_c)t}+e^{-(κ_2-κ_c)t}); it satisfies Pe_κ=ν_l(ξ;κ)e_κ for κ_-'<Re κ<κ_+', and by Fubini Pw=P_ξw.
Fix t, and let w_t(t_1)=w(t)e^{-(κ_ε(t)-κ_c)(t_1-t)}. Then (Pw_t)(t)=w(t)ν_l(ξ;κ_ε(t)). Moreover w(t_1)/w_t(t_1)=exp(-∫_t^{t_1}(κ_ε-κ_ε(t))), |κ_ε^{(j)}|<=C_jε^j for j>=1, and w(t_1)/w(t), w_t(t_1)/w(t) lie between e^{-(κ_1-κ_c)(t_1-t)} and e^{-(κ_2-κ_c)(t_1-t)}. So |(9-∂^2)^M(w-w_t)(t_1)|<=Cε(1+|t_1-t|)^{C}w(t)max(e^{-(κ_1-κ_c)(t_1-t)},e^{-(κ_2-κ_c)(t_1-t)}), and with the bound for K the case i=j=0 follows. As a function of t, w(t)^{-1}(9-∂^2)^M(w-w_t)(t-v) depends only on the values of κ_ε on t+[-|v|,|v|]; so each ∂_t gives a factor ε (and powers of 1+|v|), and ∂_ξ falls on ν_l. The same estimates hold for |Im t|<=1, because Re κ_ε(t) stays in (κ_1,κ_2) there for ε<=1/2 and |Im κ_ε(t)|<=Cε.
**Step 4: normalization.** Let l_*=(1+l^2)^{1/2}, b_l(t)=(2πl_*^{κ_c}w(t-log l_*))^{1/2} and φ=b_lg. Then ⟨A_lg,g⟩=⟨Ã_lφ,φ⟩ with Ã_l=b_l^{-1}A_lb_l^{-1}. The conjugation multiplies the kernel of A_l at (t,t') by b_l(t)^{-1}b_l(t')^{-1}=b_l(T)^{-2}(1+εQ(T,u)), T=(t+t')/2, u=t-t', where |∂_T^i∂_u^jQ|<=C_{ij}ε^i(1+|u|)^2e^{(κ_2-κ_1)|u|/4}, because (log b_l)''=-½κ_ε'(·-log l_*).
By (5.1), Step 3 and δ<=1/2, a_l(T,ξ) is analytic for |Im ξ|<δ, with the same bounds as for real ξ (for |Im ξ|<=1/2 the real part of L(ξ) differs from log⟨Re ξ⟩ by O(1), and |w(t+iy)|<=Cw(t) for |y|<=1). As (κ_2-κ_1)/4<δ, one can multiply the kernel by εQ (split smoothly into a part supported in u>-1 and one in u<1) and shift the ξ-contour by ±iδ', (κ_2-κ_1)/4<δ'<δ; this changes the symbol by ε times a symbol with the same bounds as b_l(T)^{-2}a_l. So Ã_l=Op^W(ã_l) with

    ã_l(t,ξ)=E(t,ξ)[ν_l(ξ;κ_ε(t-L(ξ)))+O(ε)μ_l(ξ)],      E(t,ξ)=(⟨ξ⟩/l_*)^{κ_c}w(t-L(ξ))/w(t-log l_*)=exp(∫_{t-L(ξ)}^{t-log l_*}κ_ε(r)dr).

With m_l=Eμ_l and θ(ξ)=min(1,ε(1+log(⟨ξ⟩/l_*))) we get for ε<=ε_1

    (5.2)   ã_l >= (c_0/2)m_l,     |∂_t^i∂_ξ^jã_l| <= C_{ij}θ(ξ)^i(1+|ξ|)^{-j}m_l,

because ∂_tE=(κ_ε(t-log l_*)-κ_ε(t-L(ξ)))E and ∂_ξE=κ_ε(t-L(ξ))L'(ξ)E.
**Step 5: positivity.** Let g=θ(ξ)^2dt^2+(1+|ξ|)^{-2}dξ^2. These metrics are slowly varying and temperate, and m_l is an admissible weight for them, with constants that do not depend on l and ε: |ξ-ξ'|<=g^σ_X(X-X')^{1/2} (as θ<=1), (1+|ξ|)/(1+|ξ'|) and θ(ξ)/θ(ξ') are bounded by C(1+|ξ-ξ'|), and E(t,ξ)/E(t',ξ) is at most C if |t-t'|<=1 and at most (⟨ξ⟩/l_*)^{κ_2-κ_1}<=C(1+(1+|ξ|)|t-t'|)^{2} otherwise. The uncertainty parameter h=θ(ξ)/(1+|ξ|) is at most Cε (for |ξ|<=l_* one has θ<=2ε, for |ξ|>=l_* θ/|ξ|<=Cε(1+log(|ξ|/l_*))/|ξ|). By (5.2) β_l=ã_l^{1/2} is in S(m_l^{1/2};g), uniformly in l and ε<=ε_1. By the calculus of Weyl operators [Hö85, Theorems 18.5.4, 18.6.3] Ã_l=Op^W(β_l)^*Op^W(β_l)+Op^W(ρ_l) with ρ_l in S(εm_l;g). For small ε, Op^W(β_l)Op^W(β_l^{-1}) and Op^W(β_l^{-1})Op^W(β_l) differ from the identity by operators in Op^W(S(ε;g)) of small norm, so by the Wiener property of Op^W(S(1;g)) [BC94] Op^W(β_l) has an inverse in Op^W(S(m_l^{-1/2};g)), with uniform seminorms, and |⟨Op^W(ρ_l)φ,φ⟩|<=Cε||Op^W(β_l)φ||^2. All constants are uniform in l. Hence there is ε_0>0 such that for ε=ε_0 and all l

    (5.3)   𝒬_0(ρ,ρ̄) = ⟨Ã_lφ,φ⟩ >= ½||Op^W(β_l)φ||^2,     φ=b_lg,   ρ=|y|^{2-d}G(log|y|)Y.

**Step 6: (P1) and (P2).** Let ρ in C_c^∞(R^d\{0}) be real, ρ=Σρ_{lm}Y_{lm} with an orthonormal basis of real spherical harmonics. 𝒦 is rotation invariant, so for the partial sums ρ_N of this series 𝒬_0(ρ_N)=Σ_{l<=N}𝒬_0(ρ_{lm}Y_{lm})>=0; since ρ_N->ρ uniformly with supports in a fixed compact set of R^d\{0}, 𝒬_0(ρ)>=0 by dominated convergence. For ρ in C_c^∞(R^d) use ρ(1-χ(·/η)), η->0, and dominated convergence. This is (P1).
Let φ_1 in C_c^∞(0,∞), ∫φ_1(t)t dt=0, and Y as above; we may assume that Y belongs to the basis, and by the previous argument it is enough to treat ρ in C_c^∞(R^d\{0}). Only the component ρ_YY of ρ contributes to ∫φ_1(|y|/r)Yρdy, and 𝒬_0(ρ)>=𝒬_0(ρ_YY). Write ρ_YY=|y|^{2-d}G(log|y|)Y. Then ∫φ_1(|y|/r)Yρdy=r^2∫Φ_0(t-log r)G(t)dt with Φ_0(v)=φ_1(e^v)e^{2v} in C_c^∞(R), ∫Φ_0dv=∫φ_1t dt=0. So Φ_0=-Φ_1' with Φ_1 in C_c^∞(R), and the integral is r^2∫Φ_1(t-log r)g(t)dt. For ζ in C_c^∞(R) and 1<=r<=2, |∫ζ(t-log r)g(t)dt|=|⟨φ,b_l^{-1}ζ(·-log r)⟩|<=C(l,ζ)||Op^W(β_l)φ||, since Op^W(β_l) has an inverse in Op^W(S(m_l^{-1/2};g)) and b_l^{-1}ζ(·-log r) is in the Schwartz space, with bounded seminorms. By (5.3) this gives (P2), for any interval (a_0,b_0). QED

---

# 6. What is missing

(HF) for a single pair (s,d) with 4/3<=s<3/2. It would give N052(a) and N047 for this s in dimension d and, since the set of admissible s is open [A, B.5], also for s in a neighbourhood. (HF) concerns only homogeneous kernels. What is known about it:
- For null kernels of the form with Ψ_κ(p,u)=p^{-2s-κ}h_κ(u/p), `constructor_A5.md` gives closed formulas with M_l(i(κ-κ_c)/2;κ)=0 for all l>=1 and all d>=3, for real κ in (2-s,3-s); in all computed cases the multipliers M_l, l>=1, are positive. But M_0(i(κ-κ_c)/2;κ)<0 for κ != κ_c, so the degree-0 part of the planes is not null. Removing this defect with a more general null kernel, and keeping the multipliers positive, is the main open step.
- This family is analytic in κ for Re κ<κ_c and for Re κ>κ_c, but it has singularities on the line Re κ=κ_c, κ != κ_c. So Proposition A4.3 cannot be applied to it directly; to build a running kernel from it one needs another gluing, for example the functional equation in `constructor_A5.md`, Section 4.
- The uniform bounds in (c) were checked numerically only for the first degrees (4.3).
By Proposition A4.2 the correction of [A] cannot be used if κ != κ_c.

*References.* [Hö85] L. Hörmander, *The analysis of linear partial differential operators III*, Springer, 1985. [BC94] J.-M. Bony, J.-Y. Chemin, *Espaces fonctionnels associés au calcul de Weyl–Hörmander*, Bull. Soc. Math. France 122 (1994), 77–118.
