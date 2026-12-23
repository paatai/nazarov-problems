Curated by Paata Ivanisvili

# An explicit correction of the cubic identity for which all 2-homogeneous measures of mean zero are null (N052(a), 4/3 <= s < 3/2)

Constructor A, fifth part. Tuesday 22 December 2026, started 09:05 PT; this version 11:29 PT. Supplement to `constructor_A.md` (= [A]) and `constructor_A4.md` (= [A4]); notation of [A4, Section 1].

**Status.** Theorem A5.1 is PROVED (elementary, about one page, self-contained except for the notation of [A4]). It gives, for every exponent κ between 2-s and 3-s, a closed formula for a correction Ψ_κ of the first bracket of the cubic identity such that, in every dimension d>=3, all 2-homogeneous measures |y|^{2-d}g(y/|y|)dy with continuous g and ∫g=0 are null; for g=1 the result is an explicit negative multiple ½Δ(κ)|S^{d-1}| of |z|^{2-2σ} if κ != κ_c=2(2-s). The positivity of the Mellin multipliers in degrees l>=1 is a numerical observation (Section 3). Nothing about N052(a) itself is claimed; Section 4 explains, with the results of [A4], why this does not lead to a proof.

---

# 1. Statement

Let 1<s<3/2, κ_c=2(2-s), 2-s<κ<3-s, and put

    σ=s+κ/2,   τ=σ-2=(κ-κ_c)/2,   e=1-s-κ in (-2,-1),   ζ=|e|/2 in (1/2,1),   ψ_0=(1-κ/2)/|e|,   B=B(σ-ζ,ζ) (Beta function).

(So 0<ζ<σ and |τ|<1.) Let W'(r)=r^{-s-κ}, W(r)=r^e/e, and

    h_κ(x) = ψ_0x^e + (τ/(|e|B)) ∫_0^∞ y^{σ-ζ-1} tanh(½τ log(1+y)) (y+x^2)^{-σ} dy,     Ψ_κ(p,u)=p^{-2σ}h_κ(u/p),

and let 𝒦_κ be the kernel of [A4, Section 1] for (W,Ψ_κ),

    𝒦_κ(y,z) = ½[|y|^{-s-1}y.K_W(y-z)+|z|^{-s-1}z.K_W(z-y)] + ½[Ψ_κ(|y|,|y-z|)-Ψ_κ(|y|,|z|)+Ψ_κ(|z|,|y-z|)-Ψ_κ(|z|,|y|)].

The first term ψ_0x^e of h_κ is the correction of [A, Theorem 4]; for κ=κ_c (τ=0) the second term is 0. The bracket with Ψ_κ is a null part: its integral against ρ(x)ρ(y)ρ(z) with centre x is 0 [A4, Section 1].

**Theorem A5.1.** For all unit vectors ω != ω' in R^d (d>=2)

    (1.1)   ∫_0^∞ 𝒦_κ(rω,ω') r dr = ½Δ(κ),      Δ(κ) = -(τ/((σ-1)|e|B)) ∫_0^∞ y^{-ζ} [(1+y)^τ-y^τ]/(1+(1+y)^τ) dy.

Δ(κ_c)=0 and Δ(κ)<0 for κ != κ_c. By homogeneity ∫_0^∞𝒦_κ(rω,z)r dr=½Δ(κ)|z|^{2-2σ} for z != 0 that is not a positive multiple of ω.

**Corollary A5.2.** Let d>=3 and g in C(S^{d-1}). Then ∫𝒦_κ(y,z)|y|^{2-d}g(y/|y|)dy = ½Δ(κ)|z|^{2-2σ}∫_{S^{d-1}}g for all z != 0. So for ∫g=0 the 2-homogeneous measure |y|^{2-d}g(y/|y|)dy is null for the form 𝒬_0 with kernel 𝒦_κ. In terms of the Mellin multipliers M_l(ξ) of 𝒬_0, defined as in [A4, Proposition A4.3]: M_l(i(σ-2))=0 for all l>=1, in every dimension d>=3, and M_0(i(σ-2))=Δ(κ)|S^{d-1}|/(4π).

*Proof of the corollary.* The measure |y|^{2-d}g(y/|y|)dy is ∫_{S^{d-1}}g(ω)(r dr on the ray R_+ω)dω. For fixed z != 0, 𝒦_κ(.,z) is O(|y-z|^e) near z, O(|y|^{-s}+|y|^e) near 0 and O(|y|^{-s-κ}+|y|^{-s-1}) at ∞; since 1<|e|<2<s+κ<3<=d and 1<s<2, the integral converges absolutely, and (1.1) can be integrated in ω. For the multipliers let P_l be the Gegenbauer polynomial of degree l for R^d with P_l(1)=1. By the Funk–Hecke formula, M_l(ξ)=(1/2π)∫_0^∞r^{σ-1-iξ}∫_{S^{d-1}}𝒦_κ(rω,ω')P_l(ω.ω')dωdr; this is even in ξ, and by the bounds above it is holomorphic for |Im ξ|<min(κ/2,1-κ/2). This strip contains ±i(σ-2), because 2-s<κ<3-s. At ξ=-i(σ-2) the power of r is r^1, and the statement follows from (1.1). QED

*Remark.* (1.1) does not depend on d, because only the plane spanned by ω and ω' enters. So one formula for h_κ serves all dimensions.

---

# 2. Proof of Theorem A5.1

Let c=ω.ω'<1 and u=|rω-ω'|=(r^2-2rc+1)^{1/2}. Put I(c)=2∫_0^∞𝒦_κ(rω,ω')r dr.

**2.1. The first bracket.** r·r^{-s-1}rω.K_W(rω-ω')=r^{1-s}(r-c)W'(u)/u=r^{1-s}∂_r[W(u)], and r·ω'.K_W(ω'-rω)=r(1-rc)W'(u)/u=r(1-rc)u^{e-2}. As W(u)-W(1)=O(r) at 0 and W(u)->0 at ∞, and 1<s<2, integration by parts gives ∫_0^∞r^{1-s}∂_rW(u)dr=(s-1)∫_0^∞r^{-s}(W(u)-W(1))dr. In the last integral substitute r=1/r'; then u=u'/r' with u'=(r'^2-2r'c+1)^{1/2}, and it becomes (1/e)∫_0^∞r'^{s-2-e}(u'^e-r'^e)dr', where s-2-e=2σ-3. So

    ∫_0^∞ r^{1-s}∂_rW(u)dr = ((s-1)/e) F_2,      F_2 := ∫_0^∞ r^{2σ-3}(u^e-r^e)dr.

For the second part, u^2=r^2-2rc+1 gives r(r-c)=½(r^2-1+u^2), so ∂_r(r^2u^e)=2ru^e+er^2(r-c)u^{e-2}=(2+e/2)ru^e+(e/2)(r^3-r)u^{e-2}, and therefore

    r(1-rc)u^{e-2} = ½ru^e+½(r-r^3)u^{e-2} = ((e+2)/e) r u^e - (1/e)∂_r(r^2u^e).

Integrate over (0,R). As ∫_0^Rr·r^edr=R^{e+2}/(e+2) and R^2(R^e-u(R)^e)=O(R^{e+1})->0 (e<-1),

    ∫_0^∞ r(1-rc)u^{e-2}dr = ((e+2)/e) F_1,      F_1 := ∫_0^∞ r(u^e-r^e)dr.

F_1 and F_2 converge absolutely: at 0 because e>-2 and 2σ-3+e=s-2>-1; at ∞ the integrands are O(r^e) and O(r^{2σ-4+e})=O(r^{s-3}).

**2.2. The null part.** With h=h_κ, ∫_0^∞r[Ψ_κ(1,u)-Ψ_κ(1,r)]dr=∫_0^∞r[h(u)-h(r)]dr. In the other two terms Ψ_κ(r,u)-Ψ_κ(r,1)=r^{-2σ}[h(u/r)-h(1/r)], and r=1/r' gives ∫_0^∞r'^{2σ-3}[h(u')-h(r')]dr'. So the null part contributes

    T[h] := ∫_0^∞ (r+r^{2σ-3}) [h(u)-h(r)] dr,

and altogether I(c)=((s-1)/e)F_2+((e+2)/e)F_1+T[h]. Write h=ψ_0x^e+h_1. Since ψ_0+(e+2)/e=(2-s-κ/2)/e=-τ/e=τ/|e| and ψ_0+(s-1)/e=(s+κ/2-2)/e=-τ/|e|,

    (2.1)   I(c) = (τ/|e|)(F_1-F_2) + T[h_1].

**2.3. The basis functions (y+x^2)^{-σ}.** For y>0 put Y=1+y and J(c,Y)=∫_0^∞r(r^2-2rc+Y)^{-σ}dr. As y+u^2=r^2-2rc+Y,

    ∫_0^∞ r[(y+u^2)^{-σ}-(y+r^2)^{-σ}]dr = J(c,Y)-j_1(y),      j_1(y)=∫_0^∞r(y+r^2)^{-σ}dr=y^{1-σ}/(2(σ-1)),

    ∫_0^∞ r^{2σ-3}[(y+u^2)^{-σ}-(y+r^2)^{-σ}]dr = Y^{σ-2}J(c,Y)-j_2(y),      j_2(y)=∫_0^∞r^{2σ-3}(y+r^2)^{-σ}dr=1/(2(σ-1)y).

For the second line substitute r=Y/r': r^2-2rc+Y=Y(r'^2-2r'c+Y)/r'^2, and the powers of r' add up to r'. *This is the point of the choice of the exponent σ: the inversion r->Y/r maps the weight r^{2σ-3} to the weight r.*
Moreover x^e=x^{-2ζ}=B^{-1}∫_0^∞y^{σ-ζ-1}(y+x^2)^{-σ}dy (0<ζ<σ). Since J(c,Y)-j_1 is O(y^{1-σ}) as y->0 and O(y^{1/2-σ}) as y->∞, and Y^{σ-2}J(c,Y)-j_2 is O(y^{-1}) as y->0 and O(y^{-3/2}) as y->∞ (for fixed c<1), and 1/2<ζ<1, ζ-τ=(3-s)/2 in (3/4,1), the integrals below converge absolutely. The order of integration may be exchanged: (y+u^2)^{-σ}-(y+r^2)^{-σ} has the sign of r^2-u^2=2rc-1 for every y>0, so ∫∫y^{σ-ζ-1}(r+r^{2σ-3})|(y+u^2)^{-σ}-(y+r^2)^{-σ}|dydr=B∫_0^∞(r+r^{2σ-3})|u^e-r^e|dr<∞. Fubini's theorem gives

    F_1 = B^{-1}∫_0^∞ y^{σ-ζ-1}[J(c,Y)-j_1(y)]dy,      F_2 = B^{-1}∫_0^∞ y^{σ-ζ-1}[Y^τJ(c,Y)-j_2(y)]dy.

With V(y)=(τ/(|e|B))y^{σ-ζ-1}tanh(½τ log(1+y)) we have h_1(x)=∫_0^∞V(y)(y+x^2)^{-σ}dy, |V(y)|<=C min(y^{σ-ζ},y^{σ-ζ-1}), and in the same way T[h_1]=∫_0^∞V(y)[(1+Y^τ)J(c,Y)-j_1(y)-j_2(y)]dy.

**2.4. Conclusion.** By (2.1) and 2.3 the coefficient of J(c,Y) in I(c) is (τ/(|e|B))y^{σ-ζ-1}(1-Y^τ)+V(y)(1+Y^τ), and this is 0, because (1-Y^τ)/(1+Y^τ)=-tanh(½τ log Y). So I(c) does not depend on c, and

    I(c) = -∫_0^∞ { (τ/(|e|B)) y^{σ-ζ-1}(j_1-j_2) + V(y)(j_1+j_2) } dy
         = -(τ/(2(σ-1)|e|B)) ∫_0^∞ y^{σ-ζ-1} { (1+t)y^{1-σ} - (1-t)y^{-1} } dy,      t=tanh(½τ log(1+y)).

Since 1+t=2(1+y)^τ/(1+(1+y)^τ), 1-t=2/(1+(1+y)^τ) and y^{σ-2}=y^τ, this is Δ(κ). For τ>0, (1+y)^τ>y^τ, and for τ<0, (1+y)^τ<y^τ; so τ[(1+y)^τ-y^τ]>0 and Δ(κ)<0 for τ != 0. QED

*Remark (check).* For κ=κ_c the theorem says that the form of [A, Theorem 4] at κ_c vanishes on all 2-homogeneous measures; this was known. For the correction of [A] alone and κ != κ_c, I(c) is not constant: its coefficient of J(c,Y) is a positive multiple of τ(1-Y^τ)<0 and ∂_cJ>0, so I(c) is strictly decreasing.

---

# 3. Numerical checks and the multipliers (not proofs; scripts in `code_A5/`)

**3.1.** `check_explicit.py` evaluates I(c) directly from the kernel. For (s,κ)=(1.4,1.5), (1.4,1.1), (1.45,1.52), (1.2,1.7), (1.4,0.9) and c=-0.99,...,0.99 it is constant in c and agrees with Δ(κ), up to a relative error of at most 3·10^{-3} (tails of the r-integral); for the correction of [A] it varies by 11% to more than 100% of its size.

**3.2. The multipliers.** By a Mellin–Barnes representation of (y+x^2)^{-σ} and the closed formulas for powers in the header of `multipliers.py`, M_l(ξ) for the form with kernel 𝒦_κ can be computed in every dimension with high accuracy. In all cases computed (d=3, 4, 5, 6, 8, 12; s=1.05 with five and s=1.2, 1.35, 1.4, 1.45, 1.49 with six values of κ in (2-s,3-s) each; l=1, 2, 3, 4, 5, 8, 15, 40; 0<=ξ<=300; table in `code_A5/results.txt`)
the multipliers M_l(ξ), l>=1, were positive, and their ratio to the size (1+l^2+ξ^2)^{(s+κ-d-3)/2}(ξ^2+(σ-2)^2) was at least 1.2. M_0(ξ) is negative for small ξ (for example d=4, s=1.4, κ=1.5: M_0(0)=-0.0098, M_0(1)=1.25), in accordance with M_0(i(σ-2))<0; it is positive for |ξ| not small.

---

# 4. What it means for N052(a)

1. The correction Ψ_κ makes all components of degree l>=1 of the 2-planes through 0 null, for every κ between 2-s and 3-s, on both sides of κ_c, and in the computed cases the multipliers of these degrees are positive. If M_0 had the same properties, this would be the kind of kernel that one would like to have for s>=4/3 (null planes, positive multipliers).
2. *Null planes and positivity exclude each other.* By [A4, Proposition A4.3] a homogeneous form of this type (with a null part of the size required there) that is non-negative has M_l(0)=0 for all even l. More precisely, the argument there gives, as long as the sums converge absolutely, the identity Σ_{l even}dim(l)b_lM_l(0)=0 with explicit numbers b_l>0, for every such null part. For the kernels of this note M_l(0)>0 for the even l>=2 in all computed cases, and the negative value M_0(0) compensates exactly the sum of all these terms (checked in `code_A4/check_sum_rule.py` with a relative error of at most 2·10^{-9} for d=3, 4, 5, 8). So M_0(0)<0 is the price of M_l(0)>0 in the other even degrees. The defect Δ(κ) alone can be removed by a more general null part, so that all 2-homogeneous measures become null; but then again some even degree has M_l(0)<0, or M_l(0)=0 for all even l.
3. By [A4, Theorem A4.2] the situation is worse for kernels W whose exponent increases with the scale: no null part of natural size gives a non-negative form. So the formula of Theorem A5.1 is of interest as an explicit example, not as a step of a proof of N052(a).
