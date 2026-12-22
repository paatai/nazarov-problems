Curated by Paata Ivanisvili

# An explicit correction of the cubic identity for which all 2-homogeneous measures of mean zero are null (N052(a), 4/3 <= s < 3/2)

Constructor A, fifth part. Tuesday 22 December 2026, started 09:05 PT; this version TIMESTAMP PT. Supplement to `constructor_A.md` (= [A]) and `constructor_A4.md` (= [A4]); notation of [A4, Section 1].

**Status.** Theorem A5.1 is PROVED (elementary, about one page, self-contained except for the notation of [A4]). It gives, for every exponent κ between 2-s and 3-s, a closed formula for a correction Ψ_κ of the first bracket of the cubic identity such that, in every dimension d>=3, all 2-homogeneous measures |y|^{2-d}g(y/|y|)dy with ∫g=0 are null; the pairing with |y|^{2-d}dy has an explicit negative value Δ(κ) if κ != κ_c=2(2-s). The positivity of the Mellin multipliers in degrees l>=1 is a numerical observation (Section 3). Nothing about N052(a) itself is claimed; Section 4 says what is missing.

---

# 1. Statement

Let 1<s<3/2, κ_c=2(2-s), 2-s<κ<3-s, and put

    σ=s+κ/2,   τ=σ-2=(κ-κ_c)/2,   e=1-s-κ in (-2,-1),   ζ=|e|/2 in (1/2,1),   ψ_0=(1-κ/2)/|e|,   B=B(σ-ζ,ζ) (Beta function).

(So 0<ζ<σ and |τ|<1.) Let W'(r)=r^{-s-κ}, W(r)=r^e/e, and

    h_κ(x) = ψ_0x^e + (τ/(|e|B)) ∫_0^∞ y^{σ-ζ-1} tanh(½τ log(1+y)) (y+x^2)^{-σ} dy,     Ψ_κ(p,u)=p^{-2σ}h_κ(u/p),

and let 𝒦_κ be the kernel of [A4, Section 1] for (W,Ψ_κ),

    𝒦_κ(y,z) = ½[|y|^{-s-1}y.K_W(y-z)+|z|^{-s-1}z.K_W(z-y)] + ½[Ψ_κ(|y|,|y-z|)-Ψ_κ(|y|,|z|)+Ψ_κ(|z|,|y-z|)-Ψ_κ(|z|,|y|)].

The first term ψ_0x^e of h_κ is the correction of [A, Theorem 4]; for κ=κ_c (τ=0) the second term is 0. The bracket with Ψ_κ is a null part: its integral against ρ(x)ρ(y)ρ(z) with centre x is 0 [A4, 2.0].

**Theorem A5.1.** For all unit vectors ω != ω' in R^d (d>=2)

    (1.1)   ∫_0^∞ 𝒦_κ(rω,ω') r dr = ½Δ(κ),      Δ(κ) = -(τ/((σ-1)|e|B)) ∫_0^∞ y^{-ζ} [(1+y)^τ-y^τ]/(1+(1+y)^τ) dy.

Δ(κ_c)=0 and Δ(κ)<0 for κ != κ_c. By homogeneity ∫_0^∞𝒦_κ(rω,z)r dr=½Δ(κ)|z|^{2-2σ} for z not a positive multiple of ω.

**Corollary A5.2.** Let d>=3 and g in C(S^{d-1}). Then ∫𝒦_κ(y,z)|y|^{2-d}g(y/|y|)dy = ½Δ(κ)|z|^{2-2σ}∫_{S^{d-1}}g for all z != 0. So for ∫g=0 the 2-homogeneous measure |y|^{2-d}g(y/|y|)dy is null for the form 𝒬_0 with kernel 𝒦_κ. In terms of the Mellin multipliers M_l(ξ) of [A4, 4.3]: M_l(i(σ-2))=0 for all l>=1, in every dimension d>=3, and M_0(i(σ-2))=Δ(κ)|S^{d-1}|/(4π).

*Proof of the corollary.* The measure |y|^{2-d}g(y/|y|)dy is ∫_{S^{d-1}}g(ω)(r dr on the ray R_+ω)dω; as s+κ<3<=d, 𝒦_κ(.,z) is locally integrable and the integral converges absolutely, so (1.1) can be integrated in ω. The multiplier statement is the definition of M_l evaluated at the exponent of |y|^{2-d}Y_l. QED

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
Moreover x^e=x^{-2ζ}=B^{-1}∫_0^∞y^{σ-ζ-1}(y+x^2)^{-σ}dy (0<ζ<σ). Since J(c,Y)-j_1 is O(y^{1-σ}) as y->0 and O(y^{1/2-σ}) as y->∞, and Y^{σ-2}J(c,Y)-j_2 is O(y^{-1}) as y->0 and O(y^{-3/2}) as y->∞ (for fixed c<1), and 1/2<ζ<1, ζ-τ=(3-s)/2 in (3/4,1), the integrals below converge absolutely and Fubini's theorem gives

    F_1 = B^{-1}∫_0^∞ y^{σ-ζ-1}[J(c,Y)-j_1(y)]dy,      F_2 = B^{-1}∫_0^∞ y^{σ-ζ-1}[Y^τJ(c,Y)-j_2(y)]dy.

With V(y)=(τ/(|e|B))y^{σ-ζ-1}tanh(½τ log(1+y)) we have h_1(x)=∫_0^∞V(y)(y+x^2)^{-σ}dy, |V(y)|<=C min(y^{σ-ζ},y^{σ-ζ-1}), and in the same way T[h_1]=∫_0^∞V(y)[(1+Y^τ)J(c,Y)-j_1(y)-j_2(y)]dy.

**2.4. Conclusion.** By (2.1) and 2.3 the coefficient of J(c,Y) in I(c) is (τ/(|e|B))y^{σ-ζ-1}(1-Y^τ)+V(y)(1+Y^τ), and this is 0, because (1-Y^τ)/(1+Y^τ)=-tanh(½τ log Y). So I(c) does not depend on c, and

    I(c) = -∫_0^∞ { (τ/(|e|B)) y^{σ-ζ-1}(j_1-j_2) + V(y)(j_1+j_2) } dy
         = -(τ/(2(σ-1)|e|B)) ∫_0^∞ y^{σ-ζ-1} { (1+t)y^{1-σ} - (1-t)y^{-1} } dy,      t=tanh(½τ log(1+y)).

Since 1+t=2(1+y)^τ/(1+(1+y)^τ), 1-t=2/(1+(1+y)^τ) and y^{σ-2}=y^τ, this is Δ(κ). For τ>0, (1+y)^τ>y^τ, and for τ<0, (1+y)^τ<y^τ; so τ[(1+y)^τ-y^τ]>0 and Δ(κ)<0 for τ != 0. QED

*Remark (check).* For κ=κ_c the theorem says that the form of [A, Theorem 4] at κ_c vanishes on all 2-homogeneous measures; this was known. For the correction of [A] alone and κ != κ_c, I(c) is not constant in c.

---

# 3. Numerical checks and the multipliers (not proofs; scripts in `code_A5/`)

**3.1.** `check_explicit.py` evaluates I(c) directly from the kernel. For (s,κ)=(1.4,1.5), (1.4,1.1), (1.45,1.52), (1.2,1.7), (1.4,0.9) and c=-0.99,...,0.99 it is constant in c up to a relative error of at most 10^{-3} (tails of the r-integral) and agrees with Δ(κ); for the correction of [A] it varies by 11% to more than 100% of its size.

**3.2. The multipliers.** By a Mellin–Barnes representation of (y+x^2)^{-σ} and the closed formulas of [A4, 4.3] for powers, M_l(ξ) for the form with kernel 𝒦_κ can be computed in every dimension with high accuracy (checked against the direct quadrature of [A4, 4.3], relative difference 10^{-6}). In all cases computed MULTTABLE
the multipliers M_l(ξ), l>=1, were positive for all real ξ in the range |ξ|<=300, and their ratio to the size (1+l^2+ξ^2)^{(s+κ-d-3)/2}(ξ^2+(σ-2)^2) was bounded below. M_0(ξ) is negative for small ξ (for example d=4, s=1.4, κ=1.5: M_0(0)=-0.0098, M_0(1)=1.25), in accordance with M_0(i(σ-2))<0; it is positive for |ξ| not small.

---

# 4. What it means for N052(a), and what is missing

1. In the notation of [A4], the correction Ψ_κ makes all components of degree l>=1 of the planes through 0 null for every κ between 2-s and 3-s, on both sides of κ_c, with closed formulas and with multipliers that are positive in the tested range. This is what hypothesis (HF) of [A4, Section 5] requires, except in degree 0: the radial component of a plane is not null, and M_0 is negative near ξ=0.
2. Within corrections of the form Ψ(p,u)=p^{-2σ}h(u/p) this cannot be repaired by adding a second correction, as far as we can see: the condition that all M_l(i(σ-2)), l>=1, vanish seems to determine h up to an additive constant (for τ=0 this follows from the injectivity of a generalized Stieltjes transform and of an Abel transform; for τ != 0 we did not prove it). So the degree-0 defect Δ(κ) has to be removed with another null part, for example with null kernels N(p,q,r) that depend on all three distances, N(p,q,r)=N(q,p,r), N(p,q,r)+N(p,r,q)+N(q,r,p)=0. Any effect of such a kernel on the degrees l>=1 at i(σ-2) can again be compensated by a correction of the form Ψ, by the method of 2.3–2.4: if its ray integral as in (1.1) has the form ∫_0^∞E(y)J(c,1+y)dy+const, add h_E(x)=-∫_0^∞E(y)(1+(1+y)^τ)^{-1}(y+x^2)^{-σ}dy.
3. If this can be done with multipliers that stay positive and with the uniform bounds of (HF) (with N in place of Ψ), [A4, Proposition A4.3] would give N052(a) for this s. We did not try to carry this out.
4. As a function of κ, h_κ(x) is analytic for Re κ<κ_c and for Re κ>κ_c, but not across the line Re κ=κ_c: for τ=iτ_2, τ_2 != 0, the denominator 1+(1+y)^τ vanishes at y=e^{π(2k+1)/|τ_2|}-1, k=0,1,..., so the integral for h_κ has poles on its path. So the family cannot be superposed over a vertical line on both sides of κ_c as in [A4, Section 5]. For a running kernel ([A4, Section 1]) the condition that all 2-homogeneous measures of mean zero are null leads, by the method of 2.3 with y+x^2 replaced by μ|y|^2+λ|y-z|^2 and an integration over the scale λ, to a functional equation of the form V(λ(1+y),y)+V(λ,y)=S(λ,y) (up to weights) for each y>0. It can be solved for a kernel whose exponent runs from κ_1<κ_c to κ_2>κ_c, by splitting S into parts that decay at small and at large scales and summing alternating series; the resulting null kernel and its form were not studied. [heuristic]
