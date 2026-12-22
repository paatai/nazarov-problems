Curated by Paata Ivanisvili

# N052(a) for 4/3 <= s < 3/2: reduction to a positivity statement for a kernel with a scale-dependent exponent, with numerical evidence

Constructor A, fourth part. Started Tuesday 22 December 2026, 06:05 PT. Supplement to `constructor_A.md` (= [A]; "[A, 4.5]" means Section 4.5 there; its audited text has md5 5b7bfee3ee863cacacdef634796fd4ee). Notation of [A].

**Status: CONDITIONAL.** Theorem A4.1 (Section 1) is proved: if there is a "running system" (W,Ψ) with the positivity property (RF) for (s,d), then every nice reflectionless measure for the s-Riesz transform in R^d is zero, for 1<s<3/2. (RF) is a statement about explicit quadratic forms, without measures. It is NOT proved, and we do not know whether it is true. Section 3 shows that the choice of Ψ which gives [A, Theorem 4] for homogeneous W never satisfies (P1) for a running W; the numerical search over other Ψ (Section 4) is inconclusive. So N052(a) for s in [4/3+η_d,3/2) is NOT claimed.
This replaces the conditional Proposition 10.1 of [A], whose hypothesis (RP) is harder to test.

---

# 1. Statement

Let d>=3, 1<s<3/2, κ_c=2(2-s), so 1<κ_c<2 and s<3-s.

**Running systems.** Choose 0<κ_1<κ_c and s<κ_2<3-s, and a smooth W:(0,∞)->(-∞,0) with W'>0, W(∞)=0,

    W'(r)=r^{-s-κ_1} for 0<r<=1,      W'(r)=A r^{-s-κ_2} for r>=r_*,

some A>0, r_*>=1. Put K_W(z)=W'(|z|)z/|z|=∇(W(|.|))(z). (At small scales K_W is the kernel K_{s+κ_1}, at large scales a multiple of K_{s+κ_2}: the exponent "runs" from s+κ_1 to s+κ_2.)
Let Ψ:(0,∞)^2->R be Borel with |Ψ(p,q)|<=C(1+p^{-s-1})(1+q^{1-s-κ_1}). For y,z in R^d\{0}, y != z, put

    𝒦(y,z) = ½[ |y|^{-s-1}y.K_W(y-z) + |z|^{-s-1}z.K_W(z-y) ]
             + ½[ Ψ(|y|,|y-z|) - Ψ(|y|,|z|) + Ψ(|z|,|y-z|) - Ψ(|z|,|y|) ],

and for ρ bounded with compact support 𝒬_x(ρ)=∬𝒦(y-x,z-x)ρ(y)ρ(z)dydz. The integral converges absolutely, also after a further integration of ρ(x)𝒬_x(ρ) in x: 𝒦 is bounded by a sum of products of two factors among |y|^{-s-1}, |z|^{-s-1}, |y-z|^{-s-κ_1}, |y|^{1-s-κ_1}, |z|^{1-s-κ_1} and 1, in which no factor occurs twice for the same difference, and s+1<d, s+κ_1<3<=d.

**(RF) for (s,d).** There are κ_1, κ_2, W, Ψ as above and 0<a_0<b_0 with

(P1) 𝒬_0(ρ)>=0 for all real ρ in C_c^∞(R^d);
(P2) for every φ in C_c^∞((a_0,b_0)) and every spherical harmonic Y, of degree l, with ∫_0^∞φ(t)t dt=0 if l is even, there is c(φ,Y)>0 such that for all real ρ in C_c^∞(R^d)

    𝒬_0(ρ) >= c(φ,Y) ∫_1^2 | ∫φ(|y|/r)Y(y/|y|)ρ(y)dy |^2 dr/r.

By translation 𝒬_x satisfies the same with y-x in place of y.

**Theorem A4.1.** Let d>=3, 1<s<3/2, and suppose (RF) for (s,d). Then every nice reflectionless measure for the s-Riesz transform in R^d is zero.

*Remarks.* 1. For s<4/3 this is [A, Theorem 1]. New range: 4/3<=s<3/2 (for s<4/3+η_d the conclusion is known by [A, Theorem 5]).
2. The conditions on φ in (P2) are necessary: 2-planes through 0 must be null for 𝒬_0, because for a 2-plane L the field K_W*H^2|_L vanishes on L (symmetry), and the null part of 𝒦 integrates to 0 against (H^2|_L)^3. For even l the function φ(|y|)Y has integral ∫φ t dt∫_{L∩S}Y over L, for odd l it is 0.
3. It is enough to have (P1), (P2) for ρ>=0.
4. If (RF) holds for (s,d'), it holds for (s,d), 3<=d<d', with the same W and Ψ: for ρ in C_c^∞(R^d) apply it to the functions ρ(y')ζ_h(y'') on R^{d'}, ζ_h an approximate identity in the additional variables, and let h->0 (𝒦 is locally integrable with respect to the 3-dimensional products because s+κ_1<3 and s+1<3). So one system in a large dimension serves all smaller dimensions.

---

# 2. Proof of Theorem A4.1

Let μ be 1-nice and reflectionless, R>=1, ν=χ_Rμ, m=ν(R^d)<=(2R)^s, 0<ε<=1/4, ν_ε=ν*φ_ε. Constants C depend on d, s and the system (W,Ψ), not on μ, R, ε.

**2.0. The null part.** *For ρ bounded with compact support, ∫𝒬_x(ρ)ρ(x)dx=∫R^sρ.(K_W*ρ)ρdx.*
The first bracket of 𝒦 gives ∫(K_W*ρ)(y).∫|y-x|^{-s-1}(y-x)ρ(x)dx ρ(y)dy=∫(K_W*ρ).R^sρ ρ. For the second put p=|x-y|, q=|x-z|, r=|y-z| and T(p,q,r)=½[Ψ(p,r)-Ψ(p,q)+Ψ(q,r)-Ψ(q,p)]. Its integral against ρ(x)ρ(y)ρ(z) is, by Fubini (absolute convergence) and permutation of the names of the three points,
∭½[Ψ(p,r)+Ψ(q,r)-Ψ(p,q)-Ψ(q,p)]ρρρ = ∭½[Ψ(p,q)+Ψ(q,p)-Ψ(p,q)-Ψ(q,p)]ρρρ = 0, since (p,r) and (q,r) become (p,q) or (q,p) after exchanging y with x or z with x. (Equivalently: the sum of T over the three choices of the centre is 0 pointwise.)

**2.1. From ν_ε to ν.** Let F=K_W*φ_ε*φ_ε*ν and J_W^0=½∬K_s(a-b).[F(a)-F(b)]dν(a)dν(b). The proof of [A, 4.2] uses only the oddness of the second kernel and the bounds (4.1) for it. As |K_W(z)|<=C|z|^{-s-κ_1}, |∇K_W(z)|<=C|z|^{-s-κ_1-1} for all z != 0 (note κ_2>κ_1), these bounds hold with s'=s+κ_1, and so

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

Apply this to the measures μ_λ(F)=λ^{-s}μ(λF), which are 1-nice and reflectionless: (2.3) holds for φ(./λ), λ>0. Every function φ_1 in C_c^∞(0,∞) (with ∫φ_1t dt=0 if l is even) is a finite sum of such functions: use a partition of unity on the logarithmic scale and correct the moments of adjacent pieces. So (2.3) holds for all φ in C_c^∞(0,∞), and for even l with ∫φt dt=0.

**2.4. Conclusion.** Let x in supp μ. For odd l the functional φ->∫φ(|y-x|)Y dμ is 0; hence μ is symmetric about x (outside x). For even l it vanishes on the kernel of φ->∫φt dt, so it is a multiple of this functional, and is multiplied by λ^2 when φ is replaced by φ(./λ). By the Stone–Weierstrass argument of [A, 5.1] μ(x+λF)=λ^2μ(x+F) for all x in supp μ, λ>0 and Borel sets F in R^d\{0}. As in [A, 5.1] with σ=2, either μ=aδ_{x_0} or μ=cH^2|_L with a 2-plane L, or μ=0. A nice measure has no atoms, and cH^2|_L is nice only for c=0, because s<2. So μ=0. QED
