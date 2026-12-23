Curated by Paata Ivanisvili

# The cubic identity with a kernel whose exponent increases with the scale never gives a non-negative quadratic form (a limit of the method for N052(a), s >= 4/3)

Constructor A, fourth part. Tuesday 22 December 2026, started 05:55 PT; this version 11:40 PT. Supplement to `constructor_A.md` (= [A]; "[A, 4.5]" means Section 4.5 there; its audited text has md5 5b7bfee3ee863cacacdef634796fd4ee).

**Status.** PROVED: negative results, Theorems A4.1, A4.2 and A4.5, Proposition A4.3 and Corollary A4.4. They are self-contained; [A] is needed only for the motivation. N052(a) itself stays open for s>=4/3+η_d.
*In words.* [A, Theorem 1] (N052(a) for s<4/3) rests on the identity ∫R^sρ.(K_W*ρ)ρ=∫𝒬_x(ρ)ρ(x)dx with a quadratic form 𝒬_x>=0 and a pure power W'(r)=r^{-s-κ}, s<κ<κ_c=2(2-s). For s>=4/3 there is no such κ. (For 4/3<=s<4/3+η_d [A, Theorem 5] uses the limit κ->κ_c.) For larger s one would like to use a kernel W whose exponent is s+κ_1, κ_1<κ_c, at small scales and s+κ_2, κ_2>s, at large scales, together with a better choice of the free ("null") part of 𝒬_x. We show that this is impossible: if κ_1<κ_2, then no choice of the null part (of natural size) makes 𝒬_x(ρ)>=0 for all real ρ, and not even for all ρ>=0.
The reason is an invariance. Powers of the area of the triangle x,y,z are positive definite kernels in (y,z), and the area does not change if x is translated parallel to y-z. This makes the trace of 𝒬_x against such kernels equal to 0 and forces 𝒬_x to vanish on even functions; then some values of the form on odd functions are determined as well, and they violate the Cauchy–Schwarz inequality.

---

# 1. Setting and results

Let d>=3, s>1, 0<κ_1<κ_2<=2, σ_i=s+κ_i/2, σ_2<d. (For N052(a) 1<s<3/2, κ_1<κ_c, s<κ_2<3-s.)

**Kernels.** Let W' be a continuous real function on (0,∞) with |W'(r)|<=Cr^{-s-κ_1} for r<=1 and |W'(r)|<=Cr^{-s-κ_2} for r>=1. Put K_W(z)=W'(|z|)z/|z| (the gradient of W(|z|) if W is a primitive of W'), K_s(z)=z|z|^{-s-1} and

    𝒮(y,z) = ½[ K_s(y).K_W(y-z) + K_s(z).K_W(z-y) ]      (y,z in R^d\{0}, y != z).

A *null kernel* is a Borel function N(p,q,r) of p,q,r>0 with N(p,q,r)=N(q,p,r) and N(p,q,r)+N(p,r,q)+N(q,r,p)=0. Put 𝒦(y,z)=𝒮(y,z)+N(|y|,|z|,|y-z|). We write |y∧z|=(|y|^2|z|^2-(y.z)^2)^{1/2}, twice the area of the triangle 0,y,z. Size conditions, for some non-empty open interval I in (d-σ_2,d-σ_1):

(S) ∬_{|y|,|z|<=T}|𝒦(y,z)||y∧z|^{-θ}dydz<∞ for all θ in I and T>0;
(S') ∬_{R^d×R^d}|𝒦(y,z)||y∧z|^{-θ}dydz<∞ for all θ in I.

If (S) holds for one θ_0 in (d-σ_2,d-σ_1), then it holds for all θ<=θ_0, because |y∧z| is bounded for |y|,|z|<=T; so one θ_0 is enough. Under (S) 𝒦 is locally integrable, and 𝒬_x(ρ)=∬𝒦(y-x,z-x)ρ(y)ρ(z)dydz is defined for bounded ρ with compact support.

*Why these forms.* If N(|x-y|,|x-z|,|y-z|) is integrated against ρ(x)ρ(y)ρ(z), the result is 0 (permute the names of the points). So ∫𝒬_x(ρ)ρ(x)dx=∫R^sρ.(K_W*ρ)ρdx for every null kernel N, and N is free. [A, Theorem 4] is the case W'(r)=r^{-s-κ} with one special N.
The proof of Theorem A4.2 is given first under the stronger condition (S') (3.1–3.6), where it is shorter, and then under (S) (3.7).
*About the size conditions.* 𝒮 satisfies (S') for all θ in (d-σ_2,d-σ_1), see 2.2. A null kernel satisfies (S) if |N(p,q,r)|<=C_TΣ_jp^{-α_j}q^{-β_j}r^{-γ_j} for p,q,r<=T, with a finite sum, α_j,β_j,γ_j<σ' and α_j+β_j+γ_j<2σ' for some σ' in (σ_1,σ_2]: if d-θ<σ' is close to σ', then the integral over small scales converges since 2(d-θ)>α_j+β_j+γ_j, and near degenerate triangles of a given size since α_j,β_j,γ_j<d-θ and θ<d-1. This is the natural size: at small scales 𝒮 has the homogeneity -2σ_1. For example N=½[Ψ(p,r)-Ψ(p,q)+Ψ(q,r)-Ψ(q,p)] with Ψ(p,u)=cp^{-s-1}W(u), W a primitive of W' (this is the form of the null kernel of [A, Theorem 4]), satisfies |N|<=C_T(p^{-σ_1}q^{-σ_1}+p^{-σ_1}r^{-σ_1}+q^{-σ_1}r^{-σ_1}); here one uses |W(r)-W(q)|<=Cpq^{-s-κ_1} for p<=q/2. Condition (S) says nothing about N at large scales.

(P1) means: 𝒬_0(ρ)>=0 for all real ρ in C_c^∞(R^d). By mollification and dominated convergence (𝒦 is locally integrable) this extends to all bounded real Borel functions ρ with compact support, and, as 𝒦 is real and symmetric, ∬𝒦(y,z)f(y)conj(f(z))dydz>=0 for bounded complex f with compact support.

**Theorem A4.1.** Suppose (S). Let Y != 0 be a real spherical harmonic of even degree (Y=1 included), φ in C_c^∞(0,∞), φ != 0, and c>0. Then the inequality

    (P2)   𝒬_0(ρ) >= c ∫_1^2 | ∫φ(|y|/r)Y(y/|y|)ρ(y)dy |^2 dr/r     for all real ρ in C_c^∞(R^d)

is false.

**Theorem A4.2.** Suppose (S) and (P1). Then W'=0, and 𝒦=0 almost everywhere.
So no W' != 0 has a non-negative form of this type. (Theorem A4.1 follows from this; it is stated separately because it has a short proof, which is the first step.)

**Proposition A4.3 (pure powers).** Let W'(r)=r^{-s-κ}, 0<κ<2, σ=s+κ/2<d, let N be a null kernel that is homogeneous of degree -2σ, and suppose that ∬_{|y|,|z|<=T}|𝒦||y∧z|^{-θ}dydz<∞ for all T and all θ<d-σ close to d-σ. Suppose that 𝒬_0(ρ)=Σ_{l,m}∫_RM_l(ξ)|ρ^_{lm}(σ+iξ)|^2dξ for ρ in C_c^∞(R^d\{0}), with continuous M_l and ρ^_{lm}(w)=∫|y|^{-w}Y_{lm}(y/|y|)ρ(y)dy, {Y_{lm}}_m an orthonormal basis of the real spherical harmonics of degree l. If (P1) holds, then M_l(0)=0 for every even l.

**Corollary A4.4 (non-negative remainders do not help).** Suppose that 𝒦=𝒦_1+𝒦_2, where 𝒦_1 is a symmetric Borel function that satisfies (S) and ∬𝒦_1(y,z)ρ(y)ρ(z)dydz>=0 for all real ρ in C_c^∞(R^d), and 𝒦_2>=0. Then 𝒦_1=𝒦_2=0 almost everywhere, and W'=0. ((S) is not assumed for 𝒦_2.)

**Theorem A4.5 (non-negative densities).** Suppose that (S') holds and that I contains some θ>d-2 (in particular σ_1<2). If 𝒬_0(ρ)>=0 for all ρ in C_c^∞(R^d) with ρ>=0, then W'=0, and 𝒦=0 almost everywhere.

(For N052(a) one has κ_1<κ_c, that is σ_1<2.)

*Comments.* 1. For pure powers forms with (P1) exist, for example if s<3, 0<κ<2 and s+κ<d [A, Theorem 4]; there κ_1=κ_2, and Theorem A4.2 does not apply. It also does not apply if the exponent decreases with the scale: superpositions of pure powers with positive coefficients have (P1). Only the direction κ_1<κ_2 is excluded, and it is the one that is needed for s>=4/3. On the other hand only upper bounds for |W'| are assumed; so W' may have compact support in (0,∞) (there are no localized positive building blocks), and kernels that are less singular at 0 are covered as well, for example K_W=K_{s+κ}*φ_ε*φ_ε with a radial mollifier φ_ε, 0<κ<=2 and s+κ<d (with any κ_1 in (0,κ) and κ_2=κ). These are the kernels in the hypothesis (RP) of [A, 10.5] before the limit ε->0. The decay of W' at infinity is essential: for W'(r)=r^{-s} (κ=0) and N=𝒮^0-𝒮 (notation of 3.3) we have 𝒬_0(ρ)=|R^sρ(0)|^2>=0.
2. For the forms of [A, Theorem 4] M_l has a double zero at ξ=0 for every l. By A4.3 this zero is forced for even l; it cannot be moved by another choice of N, in particular not to the point ξ=i(σ-2) that corresponds to 2-planes. This confirms the remark in [A, 10.4] that there seem to be no positive forms with null planes and M_l>0 on the real line (see `errata_A.md`).
3. If κ_1<κ_c<κ_2, then θ=d-2 is in (d-σ_2,d-σ_1). If it is in I (which is the case if the size condition above holds with some σ'<=2, for example for the null kernel given there, since σ_1<2), then the trace identity in 2.3 may be used for this θ, and |y∧z|^{-(d-2)}dydz is, up to a constant, the average of H^2|_P×H^2|_P over the 2-planes P through 0. In this case the identity expresses that (P1) forces the 2-planes through 0 to be null for 𝒬_0.
4. The measures in the application are non-negative, so it would be enough to have 𝒬_x(ρ)>=0 for ρ>=0. The usual reason for this is a decomposition as in Corollary A4.4; Theorem A4.5 excludes it in general if σ_1<2, for kernels with (S') for some θ>d-2, for example for 𝒮+N with the null kernel N given in the remark on the size conditions (W(∞)=0).
5. For κ=0, that is for the three-point kernel of |R^sμ|^2, the kernels |y∧z|^{-(d-s)} are used in `targets/riesz-forms-higher-degree/constructor_A.md` (= [HD]) as three-point correlation functions of an "s-plane continued to real s", with zero Riesz transform (Theorem 2 there), and Corollary A4.4 is the analogue of Theorem 3(i) there. What is new here is that for a kernel W with κ_1<κ_2 the pairing with |y∧z|^{-θ} converges for an interval of θ, and that this excludes every non-negative form.

---

# 2. Proof of Theorem A4.1

**2.1. The test kernels.** Let 0<θ<d-1. For linearly independent y,z and t=y.z/(|y||z|),

    |y∧z|^{-θ} = (|y||z|)^{-θ}(1-t^2)^{-θ/2} = Σ_{k>=0} a_k (|y||z|)^{-θ}t^{2k},      a_k=(θ/2)(θ/2+1)...(θ/2+k-1)/k!>0,

and t^{2k}=Σ_{l even, l<=2k}c_{k,l}Σ_mY_{lm}(y/|y|)Y_{lm}(z/|z|) with c_{k,l}>0 (the expansion of t^{2k} in Gegenbauer polynomials has positive coefficients).
Let χ in C_c^∞(R^d) be radial, χ>=0, ∫χ^3=1, and for R>=1

    Ξ_R(y,z) = R^{-d}∫χ(w/R)χ((w+y)/R)χ((w+z)/R)dw.

Then 0<=Ξ_R<=1 (Hölder), Ξ_R(y,z)->1 as R->∞, Ξ_R(y,z)=0 if |y| or |z| is larger than C_χR, and Ξ_R(y,z) is the value at (0,y,z) of a function of three points that is invariant under permutations and isometries. Put G_R(y,z)=|y∧z|^{-θ}Ξ_R(y,z)>=0.

*The null part.* For θ in I, ∬N(|y|,|z|,|y-z|)G_R(y,z)dydz=0. Indeed the integral converges absolutely by (S) and 2.2. The linear maps (y,z)->(-y,z-y) and (y,z)->(y-z,-z) preserve dydz and G_R (they only change the base point of the triangle; (-y)∧(z-y)=-y∧z, (y-z)∧(-z)=-y∧z) and transform N(p,q,r) into N(p,r,q) and into N(r,q,p)=N(q,r,p), where p=|y|, q=|z|, r=|y-z|. So 3∬NG_R=∬[N(p,q,r)+N(p,r,q)+N(q,r,p)]G_R=0.

**2.2. The source part.** *Let d-σ_2<θ<d-σ_1. Then ∬_{R^d×R^d}|𝒮(y,z)||y∧z|^{-θ}dydz<∞ and ∬𝒮(y,z)|y∧z|^{-θ}dydz=0.*
Substitute z=y-u. Then |y∧z|=|y∧u| and, with F=K_s, 𝒮(y,y-u)=½[F(y)-F(y-u)].K_W(u)=½W'(|u|)[F(y)-F(y-u)].u/|u|.
(a) *Absolute convergence.* With y=|u|η, e=u/|u| the integral of the absolute value is

    ½∫|W'(|u|)||u|^{-s-2θ+d}C_θdu,      C_θ=∫|[F(η)-F(η-e)].e||η∧e|^{-θ}dη.

C_θ<∞: near the line Re the factor |η∧e|^{-θ} is integrable because θ<d-σ_1<d-1; near η=0 the integrand is at most C|η|^{-s}|η∧e|^{-θ}, near η=e at most C|η-e|^{-s}|η∧e|^{-θ}, and s+θ<d since θ<d-σ_1<d-s; at infinity it is at most C|η|^{-s-1}|η∧e|^{-θ}, and s+1+θ>d since θ>d-σ_2>=d-s-1. The integral in u converges at 0 because 2d-2θ-2s-κ_1>0, that is θ<d-σ_1, and at ∞ because θ>d-σ_2.
(b) *Value.* By Fubini it is enough to show that for fixed u the integral ∫[F(y)-F(y-u)].u|y∧u|^{-θ}dy is 0. Write y=ae+y' with y' orthogonal to e. The factor |y∧u|=|u||y'| does not depend on a. For fixed y' != 0 the function g(a)=F(ae+y').u is continuous and tends to 0 as a->±∞, and g(a)-g(a-|u|) is integrable; so ∫_R[g(a)-g(a-|u|)]da=lim_{B->∞}(∫_{B-|u|}^Bg-∫_{-B-|u|}^{-B}g)=0. QED

**2.3. Conclusion.** Let θ in I and S_R=∬𝒦G_Rdydz. By 2.1, 2.2 and dominated convergence (Ξ_R<=1)

    (2.1)   S_R = ∬𝒮(y,z)|y∧z|^{-θ}Ξ_R(y,z)dydz -> 0     (R->∞).

On the other hand let χ_w(y)=χ((w+y)/R), m_R(dw)=R^{-d}χ(w/R)dw and f_{w,Y}(y)=χ_w(y)|y|^{-θ}Y(y/|y|). By 2.1, Ξ_R(y,z)=∫χ_w(y)χ_w(z)m_R(dw) and dominated convergence (all partial sums of Σa_kt^{2k} lie between 0 and (1-t^2)^{-θ/2}, and |𝒦|G_R is integrable)

    S_R = Σ_ka_kΣ_{l even, l<=2k}c_{k,l}Σ_m∫𝒬_0(f_{w,Y_{lm}})m_R(dw).

Here 𝒬_0(f)=∬𝒦f(y)f(z)dydz converges absolutely by (S), since |f_{w,Y}(y)f_{w,Y}(z)|<=C(|y||z|)^{-θ}<=C|y∧z|^{-θ} with bounded support. With a smooth cut-off at 0, f_{w,Y}(y)(1-χ_0(y/ε)) is in C_c^∞(R^d); so if (P1) holds, dominated convergence (ε->0) gives 𝒬_0(f_{w,Y})>=0, and if (P2) holds for φ,Y,c, it holds also for ρ=f_{w,Y}.
Now suppose that (P2) holds for some φ != 0, c>0 and some Y != 0 of even degree l. Then (P1) holds as well, and we may assume that Y belongs to the orthonormal basis. All terms of the last sum are >=0. Keeping only the term with this Y and k=l/2 we get, with w=Rv,

    S_R >= a_kc_{k,l}c ∫χ(v) ∫_1^2 | ∫φ(|y|/r)Y(y/|y|)^2χ(v+y/R)|y|^{-θ}dy |^2 (dr/r) dv.

As R->∞ the right side tends to a_kc_{k,l}c ∫χ(v)^3dv ∫_1^2r^{2(d-θ)}dr/r |∫_0^∞φ(t)t^{d-1-θ}dt|^2. The function θ->∫φ(t)t^{d-1-θ}dt is analytic and not identically 0, so it is not 0 for some θ in I. For this θ the limit is positive, which contradicts (2.1). QED

---

# 3. Proof of Theorem A4.2

In 3.1–3.6 we assume (S') instead of (S).

**3.1. 𝒬_0 vanishes on even functions.** *(S') and (P1) imply 𝒦(-y,z)=-𝒦(y,z) for almost all y,z.*
Let Y=Y_{lm}, l even, θ in I. By 2.3 and (2.1), ∫χ(v)𝒬_0(f_{Rv,Y})dv->0 as R->∞, so for a sequence R_j->∞ 𝒬_0(f_{R_jv,Y})->0 for almost every v; fix such a v with χ(v)>0. Let ρ in C_c^∞(R^d). By the Cauchy–Schwarz inequality for the form 𝒬_0>=0, |𝒬_0(f_{R_jv,Y},ρ)|^2<=𝒬_0(f_{R_jv,Y})𝒬_0(ρ)->0. As |y|^{-θ}<=|y∧z|^{-θ}|z|^θ, (S') and dominated convergence give 𝒬_0(f_{R_jv,Y},ρ)->χ(v)∬𝒦(y,z)|y|^{-θ}Y(y/|y|)ρ(z)dydz. So this integral is 0 for all ρ and all θ in I. Hence for almost every z the function h(p)=p^{d-1}∫_{S^{d-1}}𝒦(pω,z)Y(ω)dω satisfies ∫_0^∞|h(p)|p^{-θ}dp<∞ and ∫_0^∞h(p)p^{-θ}dp=0 for all θ in a countable dense subset of I, hence for all θ in I, and h=0 almost everywhere by the uniqueness theorem for Laplace transforms. This holds for all even l; so the even part of 𝒦(.,z) is 0.

**3.2. The Fourier transform.** From now on θ in I is fixed, X(y,z)=𝒦(y,z)|y∧z|^{-θ}, a function in L^1(R^{2d}), and

    x(ω_1,ω_2) = ∬X(y,z)e^{i(ω_1.y-ω_2.z)}dydz      (ω_1,ω_2 in R^d),

a continuous function. X is symmetric and invariant under isometries applied to y and z simultaneously, and by 3.1 it is odd in y and in z. So x is real, symmetric, and odd in each variable; in particular x(0,ω)=0.
(a) *x is a positive semidefinite kernel:* for real c_j and ω_j, Σc_jc_kx(ω_j,ω_k)=∬X(f_1(y)f_1(z)+f_2(y)f_2(z))dydz with the bounded smooth real functions f_1+if_2=Σc_je^{iω_j.y}, and ∬Xf(y)f(z)dydz=lim_{R->∞}∬𝒦G_Rf(y)f(z)dydz>=0 for f=f_1,f_2 by the expansion of 2.3 with ff_{w,Y} in place of f_{w,Y}.
(b) *Three-term relation.* Let 𝒯(y,z)=𝒮(y,z)+𝒮(-y,z-y)+𝒮(-z,y-z), the sum over the three base points of the triangle. As in 2.1 the null part drops out of this sum: 𝒦(y,z)+𝒦(-y,z-y)+𝒦(-z,y-z)=𝒯(y,z). Multiply by |y∧z|^{-θ}, which is the same for the three pairs, and take Fourier transforms (all functions are in L^1(R^{2d}), and the maps preserve dydz). With t(ω_1,ω_2)=∬𝒯(y,z)|y∧z|^{-θ}e^{i(ω_1.y-ω_2.z)}dydz and the substitutions (y,z)->(-y,z-y), (y,z)->(-z,y-z)

    x(ω_1,ω_2)+x(ω_2-ω_1,ω_2)-x(ω_2-ω_1,ω_1) = t(ω_1,ω_2).

For ω_1=ω_2=ω and for ω_1=ω, ω_2=2ω this gives, since x(0,.)=0,

    (3.1)   x(ω,ω)=t(ω,ω),      2x(ω,2ω)=t(ω,2ω)+t(ω,ω).

*So these values of x do not depend on N.* It remains to compute t for collinear frequencies.

**3.3. Reduction to one dimension.** Fix a unit vector e and write y=ae+y', z=be+z' with y',z' in e^⊥=R^{d-1}. Let 𝒮^0(y,z)=½[K_s(y).K_W(z)+K_W(y).K_s(z)]. Then 𝒯 is also the sum of 𝒮^0 over the three base points: both are the sum of ½K_s(v-u).K_W(v-w) over the six orders (v,u,w) of the points 0,y,z. Put

    A=d-s-θ,   ψ(a)=sgn(a)|a|^{A-1},   φ(b)=∬K_s(e+y').K_W(be+z')|(e+y')∧(be+z')|^{-θ}dy'dz'   (b != 0).

Since d-σ_2<θ<d-σ_1, κ_1/2<A<κ_2/2, so 0<A<1.
*Lemma 3.1. The integral for φ converges absolutely, φ is odd, |φ(b)|<=C|b|^{A-κ_1-1} for |b|<=1, |φ(b)|<=C|b|^{A-κ_2-1} for |b|>=1, and for a,b != 0*

    (3.2)   ∬𝒮^0(ae+y',be+z')|(ae+y')∧(be+z')|^{-θ}dy'dz' = S_1(a,b) := ½[ψ(a)φ(b)+φ(a)ψ(b)].

Proof. For a unit vector z let g(z)=∫_{R^{d-1}}|e+y'|^{-s}|(e+y')∧z|^{-θ}dy'. With ω=(e+y')/|e+y'|, ω_1=ω.e=1/|e+y'|, dy'=ω_1^{-d}dω we get g(z)=∫_{ω in S^{d-1}, ω_1>0}ω_1^{-A}|ω∧z|^{-θ}dω. This is bounded in z: on {ω_1>=|ω∧z|} the integrand is at most |ω∧z|^{-A-θ}, and A+θ=d-s<d-1; on {ω_1<|ω∧z|} it is at most ω_1^{-A'}|ω∧z|^{-(A+θ-A')} for A<A'<1, and if A' is so close to 1 that A+θ-A'=d-s-A'<d-2 (possible as s>1; if this number is negative, the second factor is at most 1), this is integrable with a bound independent of z, because the (d-2)-dimensional measure of {ω: ω_1=const, |ω∧z|<r} is at most Cr^{d-2}. Hence the integral of the absolute value for φ(b) is at most C∫_{R^{d-1}}|W'(|be+z'|)||be+z'|^{-θ}dz', and the bounds follow from those for W', because d-1-s-κ_i-θ=A-κ_i-1<0. Oddness: replace z' by -z'. For (3.2) substitute y'=ay'' in the first half: K_s(a(e+y''))=sgn(a)|a|^{-s}K_s(e+y''), the area gives |a|^{-θ} and dy'=|a|^{d-1}dy'', in total sgn(a)|a|^{d-1-s-θ}=ψ(a). The second half is symmetric. QED

As (y,z)->(-y,z-y) maps (a,b) to (-a,b-a) and preserves dy'dz', and similarly for (-z,y-z), Fubini's theorem gives for all real λ_1,λ_2

    (3.3)   t(λ_1e,λ_2e)=∬_{R^2}T_1(a,b)e^{i(λ_1a-λ_2b)}dadb,     T_1(a,b)=S_1(a,b)+S_1(-a,b-a)+S_1(-b,a-b) in L^1(R^2).

**3.4. The Fourier transform of T_1.** The function S_1 itself need not be locally integrable. Let Φ be the odd distribution ⟨Φ,g⟩=∫_0^∞φ(b)[g(b)-g(-b)]db on R; it is well defined and tempered, since A-κ_1>-1. Let S=½(ψ⊗Φ+Φ⊗ψ), a tempered distribution on R^2.
*Lemma 3.2. T_1=S+S∘M_1+S∘M_2 in the sense of distributions, M_1(a,b)=(-a,b-a), M_2(a,b)=(-b,a-b).*
Proof. Let φ_ε=φ1_{|b|<ε} and let S^ε be S with φ-φ_ε in place of Φ, a locally integrable function; S^ε->S as ε->0. By (3.3) and since ψ, φ are odd, the locally integrable function T_1-(S^ε+S^ε∘M_1+S^ε∘M_2) is

    ½{ φ_ε(a)[ψ(b)-ψ(b-a)] + φ_ε(b)[ψ(a)-ψ(a-b)] + φ_ε(b-a)[ψ(b)-ψ(a)] }.

As 0<A<1, ∫_{|b|<B}|ψ(b)-ψ(b-a)|db<=C_B|a|^A. So its L^1-norm on bounded sets is at most C∫_0^εa^{A-κ_1-1}a^Ada=Cε^{2A-κ_1}->0, because A>κ_1/2. QED

*Fourier transforms.* For λ>0: ∫ψ(a)e^{iλa}da=2ic_Aλ^{-A} with c_A=Γ(A)sin(πA/2)>0 (as a tempered distribution, a locally integrable function), and Φ^(λ)=2is(λ), s(λ)=∫_0^∞φ(b)sin(λb)db, absolutely convergent by Lemma 3.1. Both are odd in λ. Hence the Fourier transform of S, at (λ_1,-λ_2), is for λ_1,λ_2>0

    x^0(λ_1,λ_2) = 2c_A[λ_1^{-A}s(λ_2)+λ_2^{-A}s(λ_1)],

extended to an odd function of each variable. By Lemma 3.2 and the substitutions of 3.2(b), and since t is continuous and x^0 is continuous off the axes,

    (3.4)   t(λ_1e,λ_2e) = x^0(λ_1,λ_2)+x^0(λ_2-λ_1,λ_2)-x^0(λ_2-λ_1,λ_1)      if λ_1, λ_2, λ_2-λ_1 != 0.

By Lemma 3.1, |s(λ)-s(λ')|<=C∫_0^1b^{A-κ_1-1}|λ-λ'|b db+C∫_1^∞b^{A-κ_2-1}min(2,|λ-λ'|b)db, so for |λ-λ'|<=1

    (3.5)   |s(λ)-s(λ')| <= C|λ-λ'|^ν   with some ν in (A,1),    and   s(λ)->0 as λ->0;

here we used 1>A and κ_2-A>A. Let λ_1=λ>0 and λ_2->λ in (3.4). The difference of the last two terms is, up to sign, 2c_A{|λ_2-λ|^{-A}[s(λ_2)-s(λ)]+s(|λ_2-λ|)[λ_2^{-A}-λ^{-A}]}->0. So

    t(λe,λe)=x^0(λ,λ)=4c_Aλ^{-A}s(λ),     t(λe,2λe)=2x^0(λ,2λ)-x^0(λ,λ),

and by (3.1)

    (3.6)   x(λe,λe)=4c_Aλ^{-A}s(λ),    x(λe,2λe)=x^0(λ,2λ)=2c_A[λ^{-A}s(2λ)+(2λ)^{-A}s(λ)].

**3.5. Contradiction with the Cauchy–Schwarz inequality.** Let U=λ^{-A}s(2λ), V=(2λ)^{-A}s(λ). By 3.2(a), x(λe,2λe)^2<=x(λe,λe)x(2λe,2λe), that is 4c_A^2(U+V)^2<=16c_A^2UV, so U=V: s(2λ)=2^{-A}s(λ) for all λ>0. Hence s(2^{-j}λ)=2^{jA}s(λ) for j>=1; as j->∞ the left side tends to 0 by (3.5), so s=0. Then Φ^=0, Φ=0 and φ=0 almost everywhere.

**3.6. φ=0 implies W'=0.** For b>0 and z=be+z' the y'-integral in the definition of φ is |z|^{-θ}W'(|z|)G_0(b/|z|), where G_0(c)=∫K_s(e+y').v|(e+y')∧v|^{-θ}dy' for a unit vector v with v.e=c; |G_0|<=sup g. In polar coordinates in R^{d-1}, with ρ=|z|,

    φ(b)=∫_0^∞W'(ρ)ρ^{d-1-θ}L(b/ρ)dρ/ρ,     L(c)=|S^{d-2}|G_0(c)(1-c^2)^{(d-3)/2} for 0<c<1, L(c)=0 for c>=1.

L is bounded. For κ_1<Re κ<κ_2 we multiply by b^{-A+κ} and integrate over b in (0,∞); all integrals converge absolutely, and since d-θ-A=s

    0 = L~(1-A+κ)∫_0^∞W'(ρ)ρ^{s+κ-1}dρ,      L~(z)=∫_0^1L(c)c^{z-1}dc,

where L~ is analytic for Re z>0. The same computation with W'(ρ)=ρ^{-s} (where the integrals converge because A<1) and b=1 gives

    L~(1-A)=∬K_s(e+y').K_s(e+z')|(e+y')∧(e+z')|^{-θ}dy'dz'.

This is positive: insert the expansion of 2.1; the k-th term is a_k times the square of the norm of the tensor ∫|y|^{-s-θ}(y/|y|)^{⊗(2k+1)}dy', y=e+y', and for k=0 the e-component is ∫|y|^{-s-θ-1}dy'>0. So L~ is not identically 0, the Mellin transform of W' vanishes in the strip κ_1<Re κ<κ_2 except perhaps at isolated points, hence everywhere, and W'=0. Then 𝒮=0, so t=0 and x(ω,ω)=t(ω,ω)=0 for all ω by (3.1), x=0, X=0 and 𝒦=0 almost everywhere. This proves Theorem A4.2 under (S').

**3.7. The general case.** Now we assume only (S) and (P1). (S') was used in 3.1 and 3.2 only; 3.3–3.6 concern the function t and use only one more fact, the inequality x(ω,2ω)^2<=x(ω,ω)x(2ω,2ω) for a function x that satisfies (3.1). So it is enough to construct a positive semidefinite kernel x(ω_1,ω_2) with (3.1). It will be a limit of the kernels that are cut off by Ξ_R.
Fix θ and δ_0>0 with [θ,θ+δ_0] in I. For θ' in [θ,θ+δ_0] and complex functions f,g let q_R^{θ'}(f,g)=∬𝒦(y,z)|y∧z|^{-θ'}Ξ_R(y,z)f(y)conj(g(z))dydz. By (S) this converges absolutely for bounded f,g, and for f=|y|^{-δ}f_1, g=|y|^{-δ}g_1 with bounded f_1,g_1 if θ'+δ<=θ+δ_0, since (|y||z|)^{-δ}<=|y∧z|^{-δ}. As in 2.3, (P1) gives q_R^{θ'}(f,f)>=0, and more precisely ∬𝒦(|y||z|)^{-θ'}t^{2k}Ξ_Rf(y)conj(f(z))dydz>=0 for each k. Since the numbers a_k=a_k(θ) increase with θ,

    (3.7)   q_R^θ(|y|^{-δ}f,|y|^{-δ}f) <= q_R^{θ+δ}(f,f)      (0<=δ<=δ_0, f bounded).

Let e_ω(y)=e^{iω.y}, and for a finite complex measure ν on R^d let f_ν=∫e_ωdν(ω), ||ν||=∫d|ν|.

*Step 1: uniform bounds and the limit.* Let x_R(ω_1,ω_2)=q_R^{θ'}(e_{ω_1},e_{ω_2}). As Ξ_R is a symmetric function of the triangle, 3.2(b) gives, without using that 𝒦 is odd,

    (3.8)   x_R(ω_1,ω_2)+x_R(ω_2-ω_1,ω_2)+x_R(ω_2-ω_1,-ω_1)=t_R(ω_1,ω_2),

where t_R is the function t with the additional factor Ξ_R in the integrand (and θ' in place of θ). |t_R|<=C and t_R->t uniformly as R->∞, by 2.2. For ω_1=ω_2=0 we get 3x_R(0,0)=t_R(0,0)->t(0,0)=0 (2.2). For ω_1=ω_2=ω, x_R(ω,ω)<=C+2(x_R(0,0)x_R(ω,ω))^{1/2}, so x_R(ω,ω)<=C for all ω and R>=1. Hence q_R^{θ'}(f_ν,f_ν)<=C||ν||^2, and by (3.7) q_R^θ(|y|^{-δ}f_ν,|y|^{-δ}f_ν)<=C_δ||ν||^2 for 0<=δ<=δ_0.
Let 𝔙 be the linear space of all functions f=Σ_j|y|^{-δ_j}f_{ν_j} (finite sums, 0<=δ_j<=δ_0). Let LIM be the limit along a fixed ultrafilter that converges to R=∞. Then q(f,g)=LIM q_R^θ(f,g) is a non-negative hermitian form on 𝔙; write ||f||=q(f,f)^{1/2}. In this seminorm the norm of |y|^{-δ}f_ν is at most C_δ||ν||. Put x(ω_1,ω_2)=q(e_{ω_1},e_{ω_2}). This is a positive semidefinite kernel; it is real, because x_R(-ω_1,-ω_2)=x_R(ω_1,ω_2). It satisfies (3.8) with x,t in place of x_R,t_R, and x(0,0)=0; so x(0,ω)=0 and x(ω,ω)=t(ω,ω).

*Step 2: ω->e_ω is uniformly continuous, uniformly for large R.* Let ||f||_R=q_R^θ(f,f)^{1/2}, and take x_R, t_R for θ'=θ. *There is a function m with m(r)->0 as r->0 and limsup_{R->∞}sup_{|ω-ω'|<=r}||e_ω-e_{ω'}||_R<=m(r).* By (3.8) |x_R(ω,ω)-t_R(ω,ω)|<=2(Cx_R(0,0))^{1/2}->0 uniformly in ω, and |x_R(ω,ω')-t_R(ω,ω')|<=2(Cx_R(ω'-ω,ω'-ω))^{1/2}. So

    ||e_ω-e_{ω'}||_R^2 = x_R(ω,ω)+x_R(ω',ω')-2x_R(ω,ω') <= |t_R(ω,ω)+t_R(ω',ω')-2t_R(ω,ω')| + 4(C|t_R(ω'-ω,ω'-ω)|)^{1/2} + o(1),

where o(1)->0 as R->∞, uniformly in ω, ω'. The claim follows, since t_R->t uniformly, t is uniformly continuous and t(0,0)=0.

*Step 3: ||h(|y|)Y(y/|y|)||=0 for h in C_c^∞(0,∞) and Y=Y_{lm} with even l.* For w=δ+iη, 0<δ<δ_0, let V_w(y)=|y|^{-w}Y(y/|y|). Let ζ in C_c^∞(R^d) be radial, ζ=1 near 0, and let δ<δ'<δ_0. Then V_w=|y|^{-δ'}u_1+u_2 with u_1=ζ|y|^{δ'-w}Y, u_2=(1-ζ)|y|^{-w}Y. The Fourier transform of u_1 is bounded and O(|ω|^{-d-(δ'-δ)}) at infinity, that of u_2 is O(|ω|^{δ-d}) near 0 and decreases rapidly at infinity; so both are in L^1(R^d), with norms O((1+|η|)^M), and they depend analytically on w as elements of L^1. Hence V_w is in 𝔙, and for g in 𝔙 the function w->q(V_w,g) is analytic in 0<Re w<δ' for each δ'<δ_0. For real w=δ it is 0: with k=l/2 and the coefficients a_k(δ) of (1-t^2)^{-δ/2}, a_k(δ)c_{k,l}q_R^θ(V_δ,V_δ)<=∬𝒦|y∧z|^{-θ-δ}Ξ_Rdydz->0 by (2.1), because all other terms of the expansion of (1-t^2)^{-δ/2} give non-negative contributions; so ||V_δ||=0. Therefore q(V_w,g)=0 for all w in the strip. By Mellin inversion hY=(1/2π)∫_Rh^(δ+iη)V_{δ+iη}dη with a rapidly decreasing h^; the corresponding integrals of the Fourier transforms of u_1, u_2 converge in L^1, so q(hY,g)=0 for all g in 𝔙, and ||hY||=0.

*Step 4: ||e_ω+e_{-ω}||=0.* Let f=e_ω+e_{-ω} and let n be so large that ζ(ny)=0 where ζ(y/n) != 1. Write f=ζ(ny)f+[ζ(y/n)-ζ(ny)]f+[1-ζ(y/n)]f.
The first term is |y|^{-δ'}(|y|^{δ'}ζ(ny)f), and the Fourier transform of |y|^{δ'}ζ(ny) has the L^1-norm Cn^{-δ'}; so its seminorm tends to 0 as n->∞. The second term is an even function in C_c^∞(R^d\{0}); its expansion in spherical harmonics contains only even degrees and converges in C^j for every j, with supports in a fixed compact set, so the Fourier transforms converge in L^1; by Step 3 its seminorm is 0. For the third term write ζ(y)=∫ζ^(ξ)e^{iξ.y}dξ, ∫ζ^=1; then [1-ζ(y/n)]e_ω=∫(e_ω-e_{ω+ξ/n})ζ^(ξ)dξ, and for finite R and K>0 Minkowski's inequality gives

    ||[1-ζ(y/n)]e_ω||_R <= ∫||e_ω-e_{ω+ξ/n}||_R|ζ^(ξ)|dξ <= sup_{|ω'-ω|<=K/n}||e_ω-e_{ω'}||_R ∫|ζ^|dξ + 2C^{1/2}∫_{|ξ|>K}|ζ^|dξ.

By Step 2 the seminorm of the third term is at most 2m(K/n)∫|ζ^|dξ+4C^{1/2}∫_{|ξ|>K}|ζ^|dξ, which is small if first K and then n is large. So ||f||=0.

*Step 5.* By Step 4 x(ω_1,-ω_2)=-x(ω_1,ω_2). So (3.8) in the limit is the three-term relation of 3.2(b), and (3.1) follows. By 3.3–3.6, W'=0. Then 𝒮=0 and t_R=0 for all R; so x_R(0,0)=0 and x_R(ω,ω)<=2(x_R(0,0)x_R(ω,ω))^{1/2}=0 by (3.8), hence x_R=0. As x_R is the Fourier transform of the integrable function 𝒦|y∧z|^{-θ}Ξ_R, this function is 0 almost everywhere, for all R, and 𝒦=0 almost everywhere. QED

**3.8. Proof of Corollary A4.4.** Let θ in I. As N=𝒦-𝒮>=𝒦_1-𝒮, the negative part N^- is integrable with respect to G_Rdydz, by (S) for 𝒦_1 and 2.2. Let N_1, N_2 be the images of N under the two maps of 2.1. Their negative parts have the same integral as N^-, and N+N_1+N_2=0; so N^+<=N_1^-+N_2^-, and N is integrable with respect to G_Rdydz. Hence ∬NG_Rdydz=0 as in 2.1, 𝒦_2=𝒮+N-𝒦_1 is integrable with respect to G_Rdydz, and ∬𝒦_1G_Rdydz+∬𝒦_2G_Rdydz=∬𝒮G_Rdydz->0 by 2.2. The first term is >=0 as in 2.3, because only (S), the non-negativity of the form and the expansion of G_R are used there; the second term is >=0. So ∬𝒦_2G_Rdydz->0, and by Fatou's lemma ∬𝒦_2(y,z)|y∧z|^{-θ}dydz=0, that is 𝒦_2=0 almost everywhere. Now Theorem A4.2 applies to 𝒦=𝒦_1. QED

**3.9. Proof of Theorem A4.5.** We show that 𝒦(-y,z)=-𝒦(y,z) almost everywhere. Then the theorem follows: for real ρ in C_c^∞(R^d) let ρ_o(y)=½(ρ(y)-ρ(-y)) and ρ_+=2max(ρ_o,0)>=0; the odd part of ρ_+ is also ρ_o, so 𝒬_0(ρ)=𝒬_0(ρ_o)=𝒬_0(ρ_+)>=0 (𝒦 is locally integrable, so the hypothesis extends to bounded Borel functions ρ>=0 with compact support). This is (P1), and Theorem A4.2 applies.

*Step 1: restriction to a plane.* 𝒦(y,z) depends only on |y|, |z|, y.z. Let k(y,z), y,z in R^2, be the same function of these three numbers. By the Blaschke–Petkantschin formula ∬_{R^d×R^d}F(y,z)dydz=c_d∫_{O(d)}∬_{R^2×R^2}F(gy,gz)|y∧z|^{d-2}dydzdg (F>=0 Borel, R^2 a plane in R^d, dg the invariant probability measure). So for m=d-2-θ, θ in I, ∬_{R^2×R^2}|k(y,z)||y∧z|^mdydz<∞, and by 2.1, 2.2, (S') and dominated convergence

    (3.9)   ∬_{R^2×R^2}k(y,z)|y∧z|^mdydz = c_d^{-1}∬𝒦|y∧z|^{-θ}dydz = c_d^{-1}lim_{R->∞}∬𝒦G_Rdydz = 0.

Let I' be the set of these m with θ>d-2, a non-empty open set in (σ_1-2,0), which is contained in (-1,0). In particular k is integrable on bounded sets. For real f let q(f)=∬k(y,z)f(y)f(z)dydz whenever the integral converges absolutely. *Claim: q(f)>=0 for all bounded Borel functions f>=0 on R^2 with compact support.* We may assume that f is continuous. Write y=(y',y'') in R^2×R^{d-2}, let ψ>=0 be in C_c^∞(R^{d-2}), ∫ψ=1, ρ_h(y)=h^{-(d-2)}f(y')ψ(y''/h) for 0<h<1, and B_h(y,z)=∫_{O(d)}ρ_h(gy)ρ_h(gz)dg. Since 𝒦 is invariant under O(d), 0<=𝒬_0(ρ_h)=∬𝒦B_hdydz. Moreover

    (3.10)   B_h(y,z) <= C|y∧z|^{-(d-2)}   with C independent of h.

To see this let, by symmetry, |z|<=|y|, ω=y/|y|, z=z_1ω+z_2ω_2 with ω_2 orthogonal to ω, |ω_2|=1, so that |y∧z|=|y||z_2|. If ρ_h(gy)ρ_h(gz) != 0, then |(gy)''|, |(gz)''|<=Ch, hence |(gω)''|<=Ch/|y| and |(gω_2)''|<=2Ch/|z_2|, because |z_1|<=|y|. For an orthonormal pair (gω,gω_2) with the invariant distribution, the pair ((gω)'',(gω_2)'') has a bounded density near (0,0), and (gω)'' has a bounded density near 0; so the probability that |(gω)''|<=a and |(gω_2)''|<=b is at most C(ab)^{d-2} for all a,b>0. This gives B_h<=Ch^{-2(d-2)}(h/|y|)^{d-2}(h/|z_2|)^{d-2}, that is (3.10).
As h->0, B_hdydz converges weakly to the image of f(y)f(z)dydzdg under (y,z,g)->(g^{-1}y,g^{-1}z), y,z in R^2. By the Blaschke–Petkantschin formula this measure is B_0dydz with B_0(y,z)=c_d^{-1}|y∧z|^{-(d-2)}∫_{O(2)}f(uy_1)f(uz_1)du, where (y_1,z_1) in R^2×R^2 is an isometric copy of (y,z). All B_h have their supports in a fixed bounded set, 𝒦|y∧z|^{-(d-2)} is integrable there (I contains some θ>d-2), and B_h|y∧z|^{d-2} is bounded and converges weakly-* in L^∞ with respect to the measure |y∧z|^{-(d-2)}dydz; so ∬𝒦B_hdydz->∬𝒦B_0dydz=q(f), again by the same formula and the invariance of k under O(2). This proves the claim.

*Step 2: sectors.* Let m be in I'. For y != 0 in R^2 let φ(y) in R/πZ be the polar angle modulo π. For 0<a<π/2 let J_a=(-a/2,a/2) and ρ_a(y)=|y|^m1_{J_a}(φ(y)), a function that lives on a double sector. The function γ(φ)=(sin φ)^m on (0,π/2] is convex, since m<0, and γ(π/2)=1, γ'(π/2)=0. So γ(φ)=1+∫_0^{π/2}(a-φ)_+γ''(a)da with γ''>0. As (a-|φ-φ'|)_+=∫_{R/πZ}1_{J_a}(φ-β)1_{J_a}(φ'-β)dβ, where |φ-φ'| is the distance in R/πZ, we get, with the rotation u_β by the angle -β,

    |y∧z|^m = |y|^m|z|^m γ(|φ(y)-φ(z)|) = |y|^m|z|^m + ∫_0^{π/2}γ''(a)∫_{R/πZ}ρ_a(u_βy)ρ_a(u_βz)dβda.

We multiply by k and integrate; by (3.9) and Fubini's theorem 0=q(|y|^m)+π∫_0^{π/2}γ''(a)q(ρ_a)da. Here q(|y|^m), q(ρ_a) converge absolutely for almost every a because |y|^m|z|^m<=|y∧z|^m, and they are >=0 by Step 1 (restrict the functions to 1/n<|y|<n and let n->∞). So q(ρ_a)=0 for almost every a in (0,π/2).

*Step 3: 𝒦 is odd.* Let M be a countable set that is dense in an interval contained in I'. For almost every a, q(ρ_a)=0 for all m in M. If η is a real Borel function with |η|<=ρ_a, then ρ_a+εη>=0 for |ε|<=1, so q(ρ_a+εη)>=0 (by Step 1, with the same truncation as in Step 2), and therefore the bilinear form satisfies q(ρ_a,η)=0. With η=ρ_a·sgn(∫k(y,.)ρ_a(y)dy) we get ∫k(y,z)ρ_a(y)dy=0 for almost every z with φ(z) in J_a. Put k^e(y,z)=k(y,z)+k(-y,z). In polar coordinates k^e depends only on r=|y|, |z| and φ=φ(y)-φ(z), k^e=K(r,|z|,φ), and K is even and π-periodic in φ. We get ∫_0^∞r^{m+1}[∫_{J_a}K(r,|z|,φ-φ(z))dφ]dr=0 for all m in M, with absolute convergence, and by the uniqueness theorem for Laplace transforms the inner integral is 0 for almost every r. So for almost all r, |z| and almost all (A_1,A_2) with A_1<0<A_2, A_2-A_1<π/2 (A_1=-a/2-φ(z), A_2=a/2-φ(z)) we have ∫_{A_1}^{A_2}K(r,|z|,φ)dφ=0. Differentiation with respect to A_2 gives K=0 for almost every φ in (0,π/2), hence for almost every φ. So k(-y,z)=-k(y,z) and 𝒦(-y,z)=-𝒦(y,z) almost everywhere. QED

---

# 4. Proof of Proposition A4.3

For real ρ the function |ρ^_{lm}(σ+iξ)| is even in ξ; so we may assume that M_l is even (this does not change M_l(0)), and then (P1) gives M_l>=0. Let θ=d-σ-δ with small δ>0, and use 2.1 with R=1, G=|y∧z|^{-θ}Ξ_1(y,z). As in 2.1 ∬NG=0.
*Claim: |∬𝒮G|<=C with C independent of δ.* By 2.2(b) (which needs only θ<d-1, s+θ<d, s+1+θ>d) and Fubini on {|y-z|<1}, where the absolute convergence is seen as in 2.2(a) (the integral over |u|<1 is C∫_0^1r^{2δ-1}dr), ∬𝒮|y∧z|^{-θ}1_{|y-z|<1}dydz=0. So ∬𝒮G=∬𝒮|y∧z|^{-θ}(Ξ_1-1_{|y-z|<1})dydz. The part |y-z|>=1 is bounded uniformly in δ, as Ξ_1 has compact support. For |u|=|y-z|<1 we have |Ξ_1(y,z)-1|<=Cmin(1,|y|+|u|), because Ξ_1(0,0)=1. With y=|u|η, r=|u|, this part is at most

    C∫_0^1r^{2δ-1}∫|[F(η)-F(η-e)].e||η∧e|^{-θ}min(1,r(1+|η|))dηdr <= C∫_0^1r^{2δ-1}r^{ν}dr <= C',     ν=1-κ/2-δ>0,

since the inner integrand without the minimum is O(|η|^{-s-1}|η∧e|^{-θ}) at infinity and -s-1-θ+d=-ν with 0<ν<1. This proves the claim.
Hence ∬𝒦G is bounded as δ->0. Let l be even, Y=Y_{lm}, f_w(y)=χ(w+y)|y|^{-θ}Y(y/|y|), and suppose M_l(0)>0, say M_l>=b>0 on [-ξ_0,ξ_0], ξ_0<=1. As in 2.3, ∬𝒦G>=a_kc_{k,l}∫χ(w)𝒬_0(f_w)dw, k=l/2, where a_k=a_k(θ) stays away from 0 because θ->d-σ>0; and by approximation with functions in C_c^∞(R^d\{0}), dominated convergence for 𝒬_0 and for ρ^ (note σ+θ<d), and Fatou's lemma, 𝒬_0(f_w)>=∫M_l(ξ)|(f_w)^_{lm}(σ+iξ)|^2dξ. Now

    (f_w)^_{lm}(σ+iξ) = ∫_0^∞r^{δ-1-iξ}X_w(r)dr,     X_w(r)=∫_{S^{d-1}}Y(ω)^2χ(w+rω)dω=χ(w)+O(r),

with X_w(r)=0 for large r, so it is χ(w)/(δ-iξ)+O(1) for |ξ|<=1, uniformly in w and δ. So 𝒬_0(f_w)>=b∫_{|ξ|<ξ_0}(½χ(w)^2/(δ^2+ξ^2)-C)dξ>=c_1χ(w)^2/δ-C, and ∬𝒦G->∞ as δ->0, a contradiction. QED

---

# 5. Remarks

**5.1. What it means for the problem.** Let 4/3<=s<2. The argument of [A] would need W with κ_1<κ_c<=s<κ_2. By Theorem A4.2 no null kernel with (S) gives a form 𝒬_x>=0 for such W. (If κ_2>2, the bound for W' at infinity holds with κ_2=2 as well; so the theorem applies if s+1<d. The same remark covers s>=2, where κ_2>s would be needed and κ_1<2(⌈s⌉-s).) So for s>=4/3+η_d, N052(a) cannot be obtained from an identity of this type whose right side is non-negative for each x separately. For s<2, by Theorem A4.5, this remains true if only densities ρ>=0 are considered (for null kernels with (S') on an interval I that contains some θ>d-2). Positivity can only come from the integration in x with respect to the same measure, as in the hypothesis (RP) of [A, 10.5], which is not touched by the results above. The same holds for the maximum principle N047, which is derived in [A] from such an identity.

**5.2. Numerical checks** (`code_A4/check_sum_rule.py`, `code_A4/check_one_dim.py`, `code_A4/check_reduction.py`, output in `code_A4/results_obstruction.txt`).
(a) For pure powers and absolutely convergent sums the argument of Section 4 gives the identity Σ_{l even}dim(l)b_lM_l(0)=0, where b_l>0 is the coefficient of degree l of (1-t^2)^{-(d-σ)/2}. For the kernels of `constructor_A5.md`, whose multipliers are computed there by a different method, the sum over l>=2 and the term l=0 cancel with a relative error of at most 2·10^{-9} in seven cases (d=3, 4, 5, 8); all b_l and all M_l(0), l>=2 even, are positive, and M_0(0)<0.
(b) (3.4) was checked by direct integration of T_1 for a model φ with κ_1=0.9, κ_2=1.5, A=0.55; the determinant x^0(1,1)x^0(2,2)-x^0(1,2)^2 is negative there.
(c) For d=3, s=1.4 and a kernel W with κ_1=0.9, κ_2=1.5, the function T_1 of 3.3, computed by Monte Carlo integration of the four-dimensional integral, agrees with the formulas of 3.3 and 3.6 within about two standard errors (the standard errors are between 3 and 9 per cent; two independent values of (a,b)); G_0>0 there.

**5.3. Earlier experiments.** Before these theorems were found we looked for forms with null planes by linear programming with finitely many degrees (`code_A4/homogeneous_lp.py`, `ray_equation_check.py`, output in `code_A4/results.txt`). For l<=L, L between 16 and 40, there are homogeneous forms with M_l>=0, M_l(i(σ-2))=0 and M_l(0)>0, for d=3, 4 and κ on both sides of κ_c. By Proposition A4.3 none of them stays non-negative for all l. A semidefinite program for a kernel W with a variable exponent behaved in the same way: forms that were non-negative for l<=16 were strongly negative for l>=20. For densities that are constant along parallel 2-planes, which see only a part of the problem, there is no contradiction (`code_A4/stacks_sdp.py`).
