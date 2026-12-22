Curated by Paata Ivanisvili

# An obstruction to the approach by positive quadratic forms for N052(a), 4/3 <= s < 3/2, and what remains possible

Constructor A, fourth part. Tuesday 22 December 2026, started 05:55 PT; this version TIMESTAMP PT. Supplement to `constructor_A.md` (= [A]; "[A, 4.5]" means Section 4.5 there; its audited text has md5 5b7bfee3ee863cacacdef634796fd4ee). Notation of [A].

**Status.** Proved here: Theorem A4.1 (a negative result), Corollary A4.2, Proposition A4.3 (the homogeneous case) and the conditional Theorem A4.4. Nothing new about N052(a) itself is claimed: for 4/3+η_d<=s<3/2 it stays open.
*In words.* [A, Theorem 1] (s<4/3) rests on the identity ∫R^sρ.(K_W*ρ)ρ=∫𝒬_x(ρ)ρ(x)dx with a form 𝒬_x>=0 and a pure power W'(r)=r^{-s-κ}, s<κ<κ_c=2(2-s). For s>=4/3 there is no such κ, and one would like to use a kernel W whose exponent changes with the scale, together with a better choice of the free (null) part of 𝒬_x. Theorem A4.1 says that this is impossible in the expected form: as soon as the exponents of W at small and at large scales are different, a form 𝒬_0>=0 of this kind cannot control any square function of even degree, whatever the null part is. The reason is a trace identity: 𝒬_0 is orthogonal to the kernel |y∧z|^{-θ} (a power of the area of the triangle 0,y,z), which is positive definite and contains all even degrees. What is left is a form that vanishes on even functions and is positive on odd ones; by Theorem A4.4 this would suffice, and Section 5 reformulates its existence.

---

    # 1. Setting and results

Let d>=3, 1<s<3/2, κ_c=2(2-s).

**Kernels.** Let 0<κ_1<κ_2<3-s, σ_i=s+κ_i/2, and let W be a C^1 function on (0,∞) with |W'(r)|<=Cr^{-s-κ_1} for r<=1 and |W'(r)|<=Cr^{-s-κ_2} for r>=1. Put K_W(z)=W'(|z|)z/|z|, K_s(z)=z|z|^{-s-1} and

    𝒮(y,z) = ½[ K_s(y).K_W(y-z) + K_s(z).K_W(z-y) ]      (y,z in R^d\{0}, y != z).

A *null kernel* is a Borel function N(p,q,r) of p,q,r>0 with N(p,q,r)=N(q,p,r) and N(p,q,r)+N(p,r,q)+N(q,r,p)=0. Put 𝒦(y,z)=𝒮(y,z)+N(|y|,|z|,|y-z|). We write |y∧z|=(|y|^2|z|^2-(y.z)^2)^{1/2}, twice the area of the triangle 0,y,z. We always assume the size condition

(S) there is a non-empty open interval I in (d-σ_2,d-σ_1) such that ∬_{|y|,|z|<=T}|𝒦(y,z)||y∧z|^{-θ}dydz<∞ for all θ in I and T>0.

In particular 𝒦 is locally integrable, and 𝒬_x(ρ)=∬𝒦(y-x,z-x)ρ(y)ρ(z)dydz is defined for bounded ρ with compact support.

*Why these forms.* If N=N(|x-y|,|x-z|,|y-z|) is integrated against ρ(x)ρ(y)ρ(z), the result is 0 (permute the names of the points). So ∫𝒬_x(ρ)ρ(x)dx=∫R^sρ.(K_W*ρ)ρdx for every null kernel N, and N is free. [A, Theorem 4] is the case W'(r)=r^{-s-κ} with one special N.
*About (S).* 𝒮 satisfies (S) for all θ in (d-σ_2,d-σ_1), see 2.2. A null kernel satisfies it if |N(p,q,r)|<=C_TΣ_jp^{-α_j}q^{-β_j}r^{-γ_j} for p,q,r<=T with a finite sum, α_j,β_j,γ_j<σ' and α_j+β_j+γ_j<2σ' for some σ'>σ_1: for θ<d-1 with d-θ in (σ_1,σ_2) close to min(σ',σ_2) the integral over small scales converges since 2(d-θ)>α_j+β_j+γ_j, and near the degenerate triangles of a given size since α_j,β_j,γ_j<d-θ and θ<d-1. This is the natural size: at small scales 𝒮 has the homogeneity -2σ_1. All null kernels used in [A] and in `constructor_A5.md` are of this size. There is no condition at large scales.

**Theorem A4.1.** Let 𝒦 be as above, with κ_1<κ_2 and (S), and suppose

(P1) 𝒬_0(ρ)>=0 for all real ρ in C_c^∞(R^d).

Then for every real spherical harmonic Y != 0 of even degree (Y=1 included), every φ in C_c^∞(0,∞), φ != 0, and every c>0 the inequality

    (P2)   𝒬_0(ρ) >= c ∫_1^2 | ∫φ(|y|/r)Y(y/|y|)ρ(y)dy |^2 dr/r     (ρ in C_c^∞(R^d) real)

fails.

**Corollary A4.2.** If moreover ∬_{R^d×R^d}|𝒦(y,z)||y∧z|^{-θ}dydz<∞ for θ in I, then (P1) implies 𝒦(y,-z)=-𝒦(y,z) for almost all y,z. So 𝒬_0(ρ)=0 for all even ρ.

**Proposition A4.3 (pure powers).** Let W'(r)=r^{-s-κ}, 0<κ<3-s, σ=s+κ/2, let N be a null kernel that is homogeneous of degree -2σ, and suppose that ∬_{|y|,|z|<=T}|𝒦||y∧z|^{-θ}dydz<∞ for all T and all θ<d-σ close to d-σ. Suppose that 𝒬_0(ρ)=Σ_{l,m}∫_RM_l(ξ)|ρ^_{lm}(σ+iξ)|^2dξ for ρ in C_c^∞(R^d\{0}), with continuous M_l and ρ^_{lm}(w)=∫|y|^{-w}Y_{lm}(y/|y|)ρ(y)dy. If (P1) holds, then M_l(0)=0 for every even l.

*Comments.* 1. For the forms of [A, Theorem 4] M_l has a double zero at ξ=0 for every l. A4.3 says that for even l this zero is forced; it cannot be moved by another choice of N. In particular it cannot be moved to the point ξ=i(σ-2), which corresponds to 2-planes: a homogeneous form with M_l(ξ)>=c_l(ξ^2+(σ-2)^2)(1+|ξ|)^{-C}, c_l>0, for all l does not exist for κ != κ_c. This explains the remark in [A, 10.4] that linear programs gave no positive form with null planes (see `errata_A.md`).
2. For κ_1<κ_c<κ_2 the value θ=d-2 lies in (d-σ_2,d-σ_1), and |y∧z|^{-(d-2)}dydz is, up to a constant, the average of H^2|_P×H^2|_P over the 2-planes P through 0. So the trace identity contains the fact that the 2-planes through 0 must be null.
3. Theorem A4.1 is about quadratic forms, that is about all real ρ. We did not examine the case where (P1) and (P2) are required only for ρ>=0.

---

# 2. Proof of Theorem A4.1

**2.1. The test kernels.** Let 0<θ<d-1. For linearly independent y,z and t=y.z/(|y||z|),

    |y∧z|^{-θ} = (|y||z|)^{-θ}(1-t^2)^{-θ/2} = Σ_{k>=0} a_k (|y||z|)^{-θ}t^{2k},      a_k=(θ/2)(θ/2+1)...(θ/2+k-1)/k!>0,

and t^{2k}=Σ_{l even, l<=2k}c_{k,l}Σ_mY_{lm}(y/|y|)Y_{lm}(z/|z|) with c_{k,l}>0 (the expansion of t^{2k} in Gegenbauer polynomials has positive coefficients; {Y_{lm}}_m is an orthonormal basis of the real spherical harmonics of degree l in L^2(S^{d-1})).
Let χ in C_c^∞(R^d) be radial, χ>=0, ∫χ^3=1, and for R>=1

    Ξ_R(y,z) = R^{-d}∫χ(w/R)χ((w+y)/R)χ((w+z)/R)dw.

Then 0<=Ξ_R<=1 (Hölder), Ξ_R(y,z)->1 as R->∞, Ξ_R(y,z)=0 if |y| or |z| is larger than C_χR, and Ξ_R(y,z) is the value at (0,y,z) of a function of three points that is invariant under permutations and isometries. Put G_R(y,z)=|y∧z|^{-θ}Ξ_R(y,z)>=0.

*The null part.* For θ in I, ∬N(|y|,|z|,|y-z|)G_R(y,z)dydz=0. Indeed the integral converges absolutely by (S) and 2.2. The linear maps (y,z)->(-y,z-y) and (y,z)->(y-z,-z) preserve dydz and G_R (they only change the base point of the triangle; (-y)∧(z-y)=-y∧z, (y-z)∧(-z)=-y∧z) and transform N(p,q,r) into N(p,r,q) and into N(r,q,p)=N(q,r,p), where p=|y|, q=|z|, r=|y-z|. The sum of the three integrands is 0.

**2.2. The source part.** *Let d-σ_2<θ<d-σ_1. Then ∬_{R^d×R^d}|𝒮(y,z)||y∧z|^{-θ}dydz<∞ and ∬𝒮(y,z)|y∧z|^{-θ}dydz=0.*
Substitute z=y-u. Then |y∧z|=|y∧u| and, with F=K_s, 𝒮(y,y-u)=½[F(y)-F(y-u)].K_W(u)=½W'(|u|)[F(y)-F(y-u)].u/|u|.
(a) *Absolute convergence.* With y=|u|η, e=u/|u| the integral of the absolute value is

    ½∫|W'(|u|)||u|^{-s-2θ+d}C_θdu,      C_θ=∫|[F(η)-F(η-e)].e||η∧e|^{-θ}dη.

C_θ<∞: near the line Re the factor |η∧e|^{-θ} is integrable because θ<d-σ_1<d-1; near η=0 and η=e the integrand is at most C|η|^{-s}|η∧e|^{-θ}, respectively with η-e in place of η in the first factor, and s+θ<d since θ<d-σ_1<d-s; at infinity it is at most C|η|^{-s-1}|η∧e|^{-θ}, and s+1+θ>d since θ>d-σ_2>d-s-1 (κ_2<2). The integral in u converges at 0 because -s-κ_1-s-2θ+2d>0, that is θ<d-σ_1, and at ∞ because θ>d-σ_2.
(b) *Value.* By Fubini it is enough to show that for fixed u the integral ∫[F(y)-F(y-u)].u|y∧u|^{-θ}dy is 0. Write y=ae+y' with y' orthogonal to e. The factor |y∧u|=|u||y'| does not depend on a. For fixed y' != 0 the function g(a)=F(ae+y').u is continuous and tends to 0 as a->±∞, and g(a)-g(a-|u|) is integrable; so ∫_R[g(a)-g(a-|u|)]da=lim_{A->∞}(∫_{A-|u|}^Ag-∫_{-A-|u|}^{-A}g)=0. QED

*This is the point where the area enters:* translating the point 0 parallel to the segment [y,z] does not change |y∧z|.

**2.3. Conclusion.** Let θ in I and S_R=∬𝒦G_Rdydz. By 2.1, 2.2 and dominated convergence (Ξ_R<=1)

    (2.1)   S_R = ∬𝒮(y,z)|y∧z|^{-θ}Ξ_R(y,z)dydz -> 0     (R->∞).

On the other hand let χ_w(y)=χ((w+y)/R), m_R(dw)=R^{-d}χ(w/R)dw and f_{w,Y}(y)=χ_w(y)|y|^{-θ}Y(y/|y|). By 2.1, Ξ_R(y,z)=∫χ_w(y)χ_w(z)m_R(dw) and dominated convergence (all partial sums of Σa_kt^{2k} lie between 0 and (1-t^2)^{-θ/2}, and |𝒦|G_R is integrable)

    S_R = Σ_ka_kΣ_{l even, l<=2k}c_{k,l}Σ_m∫𝒬_0(f_{w,Y_{lm}})m_R(dw).

Here 𝒬_0(f)=∬𝒦f(y)f(z) converges absolutely by (S), since |f_{w,Y}(y)f_{w,Y}(z)|<=C(|y||z|)^{-θ}<=C|y∧z|^{-θ} with bounded support. With a smooth cut-off at 0, f_{w,Y}(y)(1-χ_0(y/ε)) is in C_c^∞(R^d); so (P1) and dominated convergence (ε->0) give 𝒬_0(f_{w,Y})>=0, and (P2), if it holds for φ,Y,c, holds also for ρ=f_{w,Y}.
Suppose that (P2) holds for some φ != 0, c>0 and some Y of even degree l; we may assume that Y belongs to the basis. All terms of the last sum are >=0. Keeping only the term with this Y and k=l/2 we get, with w=Rv,

    S_R >= a_kc_{k,l}c ∫χ(v) ∫_1^2 | ∫φ(|y|/r)Y(y/|y|)^2χ(v+y/R)|y|^{-θ}dy |^2 (dr/r) dv.

As R->∞ the right side tends to a_kc_{k,l}c ∫χ(v)^3dv ∫_1^2r^{2(d-θ)}dr/r |∫_0^∞φ(t)t^{d-1-θ}dt|^2. The function θ->∫φ(t)t^{d-1-θ}dt is analytic and not identically 0, so it is not 0 for some θ in I. For this θ the limit is positive, which contradicts (2.1). QED

**2.4. Proof of Corollary A4.2.** Let Y=Y_{lm}, l even, θ in I. By 2.3 and (2.1), ∫𝒬_0(f_{w,Y})m_R(dw)->0, so for a sequence R_j->∞ 𝒬_0(f_{R_jv,Y})->0 for almost every v with χ(v)>0; fix such a v. Let ρ in C_c^∞(R^d). By the Cauchy–Schwarz inequality for the form 𝒬_0>=0, |𝒬_0(f_{R_jv,Y},ρ)|^2<=𝒬_0(f_{R_jv,Y})𝒬_0(ρ)->0. As |y|^{-θ}<=|y∧z|^{-θ}|z|^θ, the additional hypothesis and dominated convergence give 𝒬_0(f_{R_jv,Y},ρ)->χ(v)∬𝒦(y,z)|y|^{-θ}Y(y/|y|)ρ(z)dydz. So this integral is 0 for all ρ and all θ in I. Hence for almost every z the function h(p)=p^{d-1}∫_{S^{d-1}}𝒦(pω,z)Y(ω)dω satisfies ∫_0^∞|h(p)|p^{-θ}dp<∞ and ∫_0^∞h(p)p^{-θ}dp=0 for all θ in a dense subset of I, hence for all θ in I, and h=0 almost everywhere by the uniqueness theorem for Laplace transforms. Since this holds for all even l, the even part of 𝒦(.,z) is 0. QED

---

# 3. Proof of Proposition A4.3

By (P1) M_l>=0. Let θ=d-σ-δ with small δ>0, and use 2.1 with R=1, G=|y∧z|^{-θ}Ξ_1(y,z). As in 2.1 ∬NG=0.
*Claim: |∬𝒮G|<=C with C independent of δ.* By 2.2(b) (which needs only θ<d-1, s+θ<d, s+1+θ>d) and Fubini on {|y-z|<1}, where the absolute convergence is seen as in 2.2(a) (the integral in |u|<1 is C∫_0^1r^{2δ-1}dr), ∬𝒮|y∧z|^{-θ}1_{|y-z|<1}dydz=0. So ∬𝒮G=∬𝒮|y∧z|^{-θ}(Ξ_1-1_{|y-z|<1}). The part |y-z|>=1 is bounded uniformly in δ, as Ξ_1 has compact support. For |u|=|y-z|<1 we have |Ξ_1(y,z)-1|<=Cmin(1,|y|+|u|), because Ξ_1(0,0)=1. With y=|u|η, r=|u|, this part is at most

    C∫_0^1r^{2δ-1}∫|[F(η)-F(η-e)].e||η∧e|^{-θ}min(1,r(1+|η|))dηdr <= C∫_0^1r^{2δ-1}r^{ν}dr <= C',     ν=1-κ/2-δ>0,

since the inner integrand is O(|η|^{-s-1}|η∧e|^{-θ}) at infinity and -s-1-θ+d=-ν with 0<ν<1. This proves the claim.
Hence ∬𝒦G is bounded as δ->0. Let l be even, Y=Y_{lm}, f_w(y)=χ(w+y)|y|^{-θ}Y(y/|y|), and suppose M_l(0)>0, say M_l>=b>0 on [-ξ_0,ξ_0], ξ_0<=1. As in 2.3, ∬𝒦G>=a_kc_{k,l}∫χ(w)𝒬_0(f_w)dw, k=l/2, and by approximation with functions in C_c^∞(R^d\{0}), dominated convergence for 𝒬_0 and for ρ^ (note σ+θ<d), and Fatou's lemma, 𝒬_0(f_w)>=∫M_l(ξ)|(f_w)^_{lm}(σ+iξ)|^2dξ. Now

    (f_w)^_{lm}(σ+iξ) = ∫_0^∞r^{δ-1-iξ}X_w(r)dr,     X_w(r)=∫_{S^{d-1}}Y(ω)^2χ(w+rω)dω=χ(w)+O(r),

with X_w(r)=0 for large r, so it is χ(w)/(δ-iξ)+O(1) for |ξ|<=1, uniformly in w and δ. So 𝒬_0(f_w)>=b∫_{|ξ|<ξ_0}(½χ(w)^2/(δ^2+ξ^2)-C)dξ>=c_1χ(w)^2/δ-C, and ∬𝒦G->∞ as δ->0, a contradiction. QED

---

# 4. What would still be sufficient

In the last step of [A] only odd degrees are really needed. This leaves room for forms that vanish on even functions, as in Corollary A4.2.

**Theorem A4.4 (conditional).** Let d>=3, 1<s<3/2. Suppose there are κ_1<κ_c, κ_2>s (0<κ_1<κ_2<3-s), a function W as in Section 1 which is C^2 with |rW''(r)|<=Cr^{-s-κ_1} (r<=1), <=Cr^{-s-κ_2} (r>=1), and a null kernel N, such that 𝒦 is locally integrable, (P1) holds, and for every spherical harmonic Y of odd degree and every φ in C_c^∞(0,∞) with ∫_0^∞φ(t)t dt=0 inequality (P2) holds with some c=c(φ,Y)>0. Then every nice reflectionless measure for the s-Riesz transform in R^d is zero.

We do not know whether such W, N exist, for any s>=4/3.

*Proof.* Let μ be 1-nice and reflectionless, R>=1, ν=χ_Rμ, m=ν(R^d)<=(2R)^s, 0<ε<=1/4, ν_ε=ν*φ_ε. Constants C do not depend on μ, R, ε.

**4.1. From ν_ε to ν.** By Section 1 ("Why these forms") ∫𝒬_x(ν_ε)dν_ε(x)=∫R^sν_ε.(K_W*ν_ε)dν_ε. Let F=K_W*φ_ε*φ_ε*ν and J_W^0=½∬K_s(a-b).[F(a)-F(b)]dν(a)dν(b). The proof of [A, 4.2] uses only the oddness of the second kernel and the bounds (4.1) for it. By the bounds for W', W'' and κ_2>κ_1, |K_W(z)|<=C|z|^{-s-κ_1} and |∇K_W(z)|<=C|z|^{-s-κ_1-1} for all z != 0. So these bounds hold with s'=s+κ_1, and

    (4.1)   | ∫R^sν_ε.(K_W*ν_ε)dν_ε - J_W^0 | <= C ε^{-κ_1}∫_0^∞Φ(r)ω_{κ_1}(r/ε)dr/r,     Φ(r)=∫θ_ν(x,r)^2dν(x).

By [A, Lemma 6.2] H_{κ_1}(0+)<∞ (its hypotheses: s<=3; s+κ_1/2<2, so (NI) on [0,κ_1]; s+κ_1<d), and as in the proof of [A, Lemma 6.1] the right side of (4.1) tends to 0 along some sequence ε_j->0.

**4.2. The boundary term.** *Let κ' in (max(κ_1,2(s-1)),κ_c); this interval is not empty since κ_1<κ_c and 2(s-1)<2(2-s) for s<3/2. Then for all 0<ε<=1/4*

    (4.2)   |J_W^0| <= C m { R^{-1-κ'/2}(1+log R)^{3/2} + R^{-κ_2} }.

Proof. As in [A, (4.4)], by the reflectionless property (F3), J_W^0=lim_{δ->0}½∬(K_W*φ_ε*φ_ε)(x-z).[V_δ(x)-V_δ(z)]dνdν, and by (4.5), θ_μ<=1 and (F1) in [A], |V_δ(x)-V_δ(z)|<=C(ϱ/R)L(ϱ), ϱ=|x-z|>=δ, L(ϱ)=1+log^+(R/ϱ) (as in [A, 4.4]).
|K_W*φ_ε*φ_ε(u)|<=C(ε+|u|)^{-s}ω(ε+|u|) with ω(r)=r^{-κ_1} for r<=1, ω(r)=r^{-κ_2} for r>=1. As in [A, 4.4] this gives

    |J_W^0| <= (C/R)∫dν(x)∫_ε^{16R} θ_ν(x,r) r ω(r) L(r) dr/r.

By the Cauchy–Schwarz inequality with the weight r^{-κ'} and [A, Proposition 6.3(a)] for κ' (allowed since κ'<κ_c)

    |J_W^0| <= (C/R)( ∫∫_0^∞θ_ν^2r^{-κ'}(dr/r)dν )^{1/2}( m∫_0^{16R}r^{2+κ'}ω(r)^2L(r)^2dr/r )^{1/2} <= (C/R)(mR^{-κ'})^{1/2}(m𝓘)^{1/2}.

In 𝓘 the part r<=1 is at most C(1+log R)^2, because 2+κ'-2κ_1>0. In the part r>=1 the exponent is e=2+κ'-2κ_2: it is at most C(1+log R)^3 if e<=0, and at most CR^e if e>0. So R^{-1}(mR^{-κ'}m𝓘)^{1/2} is at most Cm{R^{-1-κ'/2}(1+log R)^{3/2}+R^{-1-κ'/2+e/2}}, and -1-κ'/2+e/2=-κ_2.

**4.3. Vanishing square functions.** Let φ, Y be as in the theorem and g_r(u)=φ(|u|/r)Y(u/|u|), a function in C_c^∞(R^d\{0}). By (P1), (P2), (4.1) and (4.2), along the sequence ε_j

    c(φ,Y)∫∫_1^2|g_r*ν_{ε_j}(x)|^2(dr/r)dν_{ε_j}(x) <= ∫𝒬_x(ν_{ε_j})dν_{ε_j}(x) <= |J_W^0|+o(1) <= Cm{...}+o(1)   (j->∞),

where g_r*ν(x)=∫g_r(y-x)dν(y) up to the sign of Y, which does not matter. The left side converges to c(φ,Y)∫∫_1^2|g_r*ν(x)|^2(dr/r)dν(x), because g_r*ν_ε->g_r*ν uniformly for r in [1,2] and ν_ε->ν weakly. Since m<=(2R)^s, the right side of (4.2) is at most C{R^{s-1-κ'/2}(1+log R)^{3/2}+R^{s-κ_2}}, which tends to 0 as R->∞ because κ'>2(s-1) and κ_2>s. For fixed x, g_r*χ_Rμ(x)=g_r*μ(x) for large R. So by Fatou's lemma ∫∫_1^2|g_r*μ(x)|^2(dr/r)dμ(x)=0, and by continuity in (x,r), taking r=1,

    (4.3)   ∫φ(|y-x|)Y((y-x)/|y-x|)dμ(y)=0     for every x in supp μ, Y of odd degree, φ in C_c^∞(0,∞) with ∫φt dt=0.

**4.4. μ is symmetric about each point of its support.** Let x in supp μ and Y of odd degree. By (4.3) the functional φ->∫φ(|y-x|)Y((y-x)/|y-x|)dμ(y) on C_c^∞(0,∞) is a multiple of φ->∫φ(t)t dt, with a factor c_Y. Take φ=φ_0(./R), φ_0>=0, φ_0 != 0: the first functional is at most CR^s in absolute value (θ_μ<=1), the second one is cR^2 with c>0. As s<2, R->∞ gives c_Y=0. So (4.3) holds for all φ in C_c^∞(0,∞) and all odd Y, and by the Stone–Weierstrass theorem the odd part of μ about x is 0: μ(2x-F)=μ(F) for all Borel sets F and all x in supp μ.
**4.5. Conclusion.** Suppose μ != 0, S=supp μ. For x,y in S the composition of the reflections in x and y is a translation by 2(x-y) or 2(y-x), and it preserves μ. So μ is invariant under the closed subgroup Γ of R^d generated by {2(x-y): x,y in S}, and S is contained in x_0+½Γ for x_0 in S. Γ is the direct sum of a linear subspace V, k=dim V, and a discrete group; so x_0+V is open in x_0+½Γ. Hence μ has an atom at x_0 if k=0, and in a neighbourhood of x_0+V it is cH^k|_{x_0+V} with c>0 if k>=1. The first is impossible for a nice measure, and in the second case cr^k<=Cr^s for all r>0 implies k=s, which is impossible because s is not an integer. So μ=0. QED

---

# 5. Remarks

**5.1. A reformulation of what is left.** Let H be a real Hilbert space and Ψ: R^d\{0}->H a measurable odd map with

    (i) |Ψ(a)|^2 = K_s(a).K_W(a);
    (ii) |Ψ(a)+Ψ(b)+Ψ(c)|^2 = (K_s(a)+K_s(b)+K_s(c)).(K_W(a)+K_W(b)+K_W(c))   whenever a+b+c=0,

such that ⟨Ψ(y),Ψ(z)⟩ depends only on |y|, |z|, |y-z| (this can be achieved by averaging over rotations). *Then 𝒦(y,z)=⟨Ψ(y),Ψ(z)⟩ is 𝒮 plus a null kernel, and (P1) holds.* Indeed, let Σ𝒜 denote the sum 𝒜(y,z)+𝒜(-y,z-y)+𝒜(-z,y-z) over the three base points. With a=y, b=-z, c=z-y, Σ𝒦=-⟨Ψ(a),Ψ(b)⟩-⟨Ψ(b),Ψ(c)⟩-⟨Ψ(c),Ψ(a)⟩=½[|Ψ(a)|^2+|Ψ(b)|^2+|Ψ(c)|^2-|Ψ(a)+Ψ(b)+Ψ(c)|^2]. The same algebra with the pair (K_s,K_W) and the bilinear form ½(u.v'+v.u') in place of Ψ shows that this is Σ𝒮^0 with 𝒮^0(y,z)=½[K_s(y).K_W(z)+K_W(y).K_s(z)]. And Σ𝒮^0=Σ𝒮, because both are the sum of ½K_s(v-u).K_W(v-w) over the six orders (v,u,w) of the points 0,y,z. Conversely, by Corollary A4.2 every form with (P1) and of natural size comes from an odd map Ψ (defined almost everywhere) for which the sum of the three scalar products has this value.
For a single triangle (ii) makes sense if W'>0 and W'(r)/r, like r^{-s-1}, is decreasing: *the right side of (ii) is >=0.* Let |a|<=|b|<=|c|. With c=-a-b the two factors are αa+βb and α'a+β'b with α>=β>=0, α'>=β'>=0, and a.b=½(|c|^2-|a|^2-|b|^2)>=-½|a|^2; so the product is at least αα'|a|^2+ββ'|b|^2-½(αβ'+α'β)|a|^2>=ββ'|b|^2>=0. We do not know whether (i), (ii) have a solution for W with κ_1<κ_c, κ_2>s.

**5.2. Numerical check of the trace identity** (`code_A4/check_sum_rule.py`). For pure powers and absolutely convergent sums, the argument of Section 3 gives the identity Σ_{l even}w_lM_l(0)=0 with w_l=dim(l)·b_l>0, b_l the coefficient of degree l of (1-t^2)^{-(d-σ)/2}. For the kernels of `constructor_A5.md`, for which M_l has been computed independently, it holds with the accuracy of the computation: CHECKTABLE

**5.3. Earlier experiments.** Before Theorem A4.1 was found we looked for forms with null planes by linear programming with finitely many degrees (`code_A4/homogeneous_lp.py`, results in `code_A4/results.txt`). For l<=L, L between 16 and 40, there are homogeneous forms with M_l>=0 and M_l(i(σ-2))=0, for d=3, 4 and κ on both sides of κ_c. By Proposition A4.3 none of them can stay non-negative for all l; the identity in 5.2 shows where the negative part goes, to large even degrees. A semidefinite program for a kernel W with a variable exponent behaved in the same way: solutions for l<=16 were strongly negative for l>=20. For stacks of parallel 2-planes, which see only a part of the problem, there is no contradiction (`code_A4/stacks_sdp.py`).
