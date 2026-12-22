Curated by Paata Ivanisvili

# Reflectionless measures for the s-Riesz transform: N052(a), N055, N047 by a cubic identity with two exponents

Constructor A. Started Monday 21 December 2026, 21:04 PT. This version: Tuesday 22 December 2026, 02:30 PT.

**Status: PARTIAL (complete proofs for the ranges stated).** Proved for the s-Riesz transform in R^d, d>=3 ("nice" means μ(B(x,r))<=Λr^s for all balls):
1. *N052(a).* For 1<s<4/3 the only nice reflectionless measure is 0 (Theorem 1). By a separate argument the same holds for s=4/3 and for 4/3<s<4/3+η_d with some η_d>0 that is not explicit (Theorem 5, Section 7B). This answers Question 1.2(a) of Jaye–Nazarov 2019 for these s.
2. *N047.* The maximum principle of Eiderman–Nazarov holds for the same s (Theorems 3 and 5).
3. *N055 (Question 10.4 of Jaye–Nazarov 2019).* For non-integer s in (1,d-1) with s<=3, or s>=d-3, or d<=11: every non-zero nice reflectionless μ satisfies μ(B(0,R))>=R^g for all large R and every g<2k/(3s+3-2k), k=⌈s⌉, and along a sequence of radii for every g<2k/3. The first exponent is larger than s/2 for s<1.808, 2<s<2.561 and 3<s<3.288, the second one always. So Question 10.4 has a positive answer for these s, and a positive answer along a sequence of radii for all non-integer s as above (Theorem 2).

**Not claimed:** N052(a) for non-integer s in [4/3+η_d,d-1); anything for integer s. The obstruction is described in Section 10.
**Dependence:** the proofs do not use the results of `targets/riesz-square-function`. The technique is the same (a quadratic form about each point, diagonalized by the Mellin transform and spherical harmonics), but the identity is new.
From the literature we use only the general theory of reflectionless measures in Jaye–Nazarov 2018 (Lemma 7.1, formulas (3.16), (3.18), (4.1), Lemmas 5.2, 8.2, 8.4), and for N047 two lemmas of Eiderman–Nazarov 2018.
**Structure:** Theorem 1 needs Sections 3–6 and 7.1. Theorem 2 adds 4.5 and 7.2. Theorem 5 adds Section 7B. Each addition can be checked, or dropped, independently.

---

# 1. Claims

**Conventions.** d>=2, 0<s<d, K_s(v)=v|v|^{-s-1} for v in R^d\{0}. "Measure" = non-negative Borel measure on R^d, finite on bounded sets. B(x,r) is the open ball. For a measure ν put θ_ν(x,r)=ν(B(x,r))/r^s.
μ is *Λ-nice* if θ_μ(x,r)<=Λ for all x in R^d, r>0; *nice* if it is Λ-nice for some Λ. Lip_0 = Lipschitz functions with compact support.
A nice measure μ is *reflectionless* for the s-Riesz transform if <R(fμ),1>_μ=0 for every f in Lip_0 with ∫f dμ=0, where <R(fμ),φ>_μ=∬K_s(x-y)(1/2)[f(y)φ(x)-φ(y)f(x)]dμ(x)dμ(y) for φ in Lip_0, and
<R(fμ),1>_μ=<R(fμ),ψ>_μ+∫[∫K_s(x-y)f(y)dμ(y)](1-ψ(x))dμ(x) with any ψ in Lip_0 equal to 1 near supp f (this is the definition of [JN19, Section 2.3] and [JN18, Section 4]).

Some letters have different, local meanings in different sections (for example Ψ is the digamma function in 3.3–3.4 and R^{s'}ν_ε in 4.2; N, λ, η, C_1 are redefined where they are used).

**Theorem 1 (N052(a) for 1<s<4/3).** Let d>=3 and 1<s<4/3. Every nice measure on R^d that is reflectionless for the s-Riesz transform is the zero measure.

**Theorem 2 (growth and dimension, N055).** Let d>=3 and let s in (1,d-1) be not an integer, k=⌈s⌉. Suppose that (P): s<=3, or s>=d-3, or d<=11 (so there is no restriction on s if d<=11). Let μ be a non-zero nice reflectionless measure for the s-Riesz transform (so s>=4/3 by Theorem 1).

(a) For every g<2k/(3s+3-2k): liminf_{R->∞} R^{-g}μ(B(0,R)) = ∞.
(b) For every g<2k/3: limsup_{R->∞} R^{-g}μ(B(0,R)) = ∞.
(c) For μ-almost every x and every t<k: μ(B(x,r))=o(r^t) as r->0. In particular μ(E)=0 if H^t(E)<∞ for some t<k.

By (a), Question 10.4 of [JN19] (is μ(B(0,R))>=R^{s/2+ε} for all large R, with some ε>0?) has a positive answer for 1<s<(1+√97)/6=1.808..., for 2<s<(1+√17)/2=2.561..., and for 3<s<(5+√217)/6=3.288... if d<=11 (for s in (1,4/3) because there is no such μ).
By (b), for every non-integer s with (P) the lower bound holds with an exponent larger than s/2 along a sequence of radii. (For example, if d=3 and 4/3<=s<2, the exponents are 4/(3s-1) for all large R and 4/3 along a sequence.)

**Theorem 3 (maximum principle, N047, for 1<s<4/3).** Let d>=3 and 1<s<4/3. There is C=C(d,s) such that for every ρ>=0, continuous with compact support, and μ=ρdx: sup_{R^d}|R^sμ| <= C sup_{supp μ}|R^sμ|.

**Theorem 4 (the cubic identity).** Let 1<s<d, 0<κ<2, s'=s+κ<d, σ=s+κ/2, and let ρ be bounded, real, with compact support, dρ=ρdx. Put w(y)=(1-s')^{-1}∫|y-z|^{1-s'}dρ(z), so ∇w=R^{s'}ρ:=K_{s'}*ρ, and

    Q_x(ρ) = ∫ [ (y-x).∇w(y) - (1-κ/2)(w(y)-w(x)) ] |y-x|^{-s-1} dρ(y).

(a) ∫ R^sρ . R^{s'}ρ dρ = ∫ Q_x(ρ) dρ(x).
(b) Q_x(ρ) = Σ_{l,m} ∫_R β_l(ξ) | ∫|y-x|^{-σ-iξ}Y_{lm}((y-x)/|y-x|)dρ(y) |^2 dξ, where (Y_{lm})_m is an orthonormal basis of the real spherical harmonics of degree l, β_l(ξ)=c(d,s,κ) ξ Im k_l(ξ), c(d,s,κ)=π^{d/2-1}Γ((d+1-s')/2)/(2(s'-1)Γ((s'-1)/2))>0 and
    k_l(ξ)=Γ((l+σ+iξ)/2)Γ((l-1+κ/2-iξ)/2) / [Γ((l+d-σ-iξ)/2)Γ((l+d+1-κ/2+iξ)/2)].
(c) If s<=3, or s+κ>=d-3, or d<=11, then β_l(ξ)>0 for all l>=0 and ξ != 0; so Q_x(ρ)>=0 for every x.

For κ=0 this is the identity of `targets/riesz-square-function`. There the positivity for 3<s<d-3 needs a condition on (s,d), which holds for all s if d<=11.

**Theorem 5 (the endpoint s=4/3 and values beyond it).** Let d>=3. (a) There is η_d>0 such that the conclusion of Theorem 1, and therefore the maximum principle of Theorem 3, holds for 1<s<4/3+η_d. In particular it holds for s=4/3. (η_d comes from a compactness argument and is not explicit.)
(b) Let 1<s<2, let μ be a 1-nice reflectionless measure for the s-Riesz transform and ν=χ_Rμ (χ_R is a cut-off, 1 on B(0,R), 0 off B(0,2R)). Then ∫∫_0^∞δ_ν(x,r)^2(dr/r)dν(x)<=C(d,s)R^{-2(2-s)}μ(B(0,2R)), where δ_ν(x,r) (Section 7B) measures the distance between r^{-2}ν(x+r.) and the multiples of H^2 on 2-planes through 0. In particular δ_μ(x,r)->0 as r->0 for μ-almost every x.

---

# 2. Claim ledger

| Claim | Tag | Uses from the literature |
|---|---|---|
| Theorem 4 | [proved] | Funk–Hecke formula, one classical integral |
| Proposition 4.1 (upper bounds for reflectionless measures) | [proved] | [JN18, (3.16), (3.18), (4.1), Lemmas 5.2, 7.1] |
| Proposition 5.4 (lower bound by compactness) | [proved] | nothing |
| Lemmas 6.1, 6.2, Proposition 6.3 (main estimate) | [proved] | the above |
| Theorem 1, Theorem 2 | [proved] | Proposition 6.3 |
| Theorem 3 | [proved] | Theorem 1, [EN18, Lemma 2.2], a Cotlar type inequality, [JN18, Lemma 8.4] |
| Lemmas A, B (coercivity with respect to 2-planes) | [proved] | nothing |
| Lemma C | [proved] | Lemmas A, B, Sections 3–6 |
| Theorem 5 | [proved] | Lemmas A–C, Theorem 1, [JN18, proofs of Lemmas 8.2 and 8.4] |
| Proposition 5.4 fails at κ_c=2(k-s) for an integer k in (s,s+1) (10.1); k-planes are reflectionless in the sense of [JN18] (10.2) | [proved] | [JN18, Section 4] (definition) |
| N052(a) for all s in [4/3,2) (10.2) | [conditional on the plane lemma, which is open] | – |
| Proposition 10.1: N052(a) for s in [4/3,3/2) | [conditional on the positivity statement (RP), which is open] | – |
| multiplier formula and its sign, numerical check | [numerical] | `code_A/check_multiplier_kappa.py` |

---

# 3. The cubic identity: proof of Theorem 4 and its consequences

Fix 1<s<d, 0<κ<2 with s'=s+κ<d, σ=s+κ/2. Note s'-1<σ<s', because κ-1<κ/2<κ. S=S^{d-1}, |S| its area.

**3.1. Proof of (a).** K_{s'} is locally integrable (s'<d), ρ is bounded with compact support; so ∇w=K_{s'}*ρ is bounded and continuous, w is C^1, and |w(y)-w(x)|<=||∇w||_∞|y-x|. As ∬|x-y|^{-s}|ρ(x)ρ(y)|dxdy<∞, everything below converges absolutely.
The function (w(y)-w(x))|y-x|^{-s-1} is antisymmetric in (x,y), so its integral against dρ(x)dρ(y) is 0. By Fubini,
∬(y-x).∇w(y)|y-x|^{-s-1}dρ(y)dρ(x)=∫∇w(y).[∫K_s(y-x)dρ(x)]dρ(y)=∫R^{s'}ρ.R^sρ dρ. QED

**3.2. Proof of (b).** Let x=0 (translation), y=e^τω, ω in S, and H(τ,ω)=e^{(d-σ)τ}ρ(e^τω). As σ<d, H is in L^1∩L^2(R×S), and dρ=e^{στ}H dτdω. For |z|=1, |y|=e^t, c=cos∠(y,z) let A(t,c)=|y-z|^{1-s'}=(e^{2t}-2ce^t+1)^{(1-s')/2}. By homogeneity (z=e^{τ'}ω')

    w(y)-w(0) = e^{(1-κ/2)τ} f(τ,ω),    f=α*H,    α(t,c)=(1-s')^{-1}e^{-(1-κ/2)t}[A(t,c)-1],
    f(τ,ω)=∬α(τ-τ',ω.ω')H(τ',ω')dτ'dω',

since 1-s'+σ=1-κ/2. So y.∇w(y)-(1-κ/2)(w(y)-w(0))=e^{(1-κ/2)τ}f_τ, and |y|^{-s-1}dρ(y)=e^{(-1+κ/2)τ}H dτdω. Hence Q_0(ρ)=∬f_τ H dτdω.
*Bounds.* For t>=1: |α|+|α_t|<=Ce^{-(1-κ/2)t}. For t<=-1: A-1=O(e^t), so |α|+|α_t|<=Ce^{κt/2}. For |t|<=1: |α|<=C(1+|y-z|^{1-s'}), |α_t|<=C(1+|y-z|^{-s'}), integrable on [-1,1]×S since s'<d.
So f and f_τ=α_t*H are in L^2(R×S) and the form is bounded on L^2 (the pointwise derivative α_t is also the distributional one, because the boundary term on a sphere of radius ϱ about the singular point is O(ϱ^{d-s'})). Expand H=Σh_{lm}(τ)Y_{lm}(ω), use the Funk–Hecke formula ∫α(t,ω.ω')Y_{lm}(ω')dω'=α_l(t)Y_{lm}(ω) and Plancherel in τ, with g^(ξ)=∫g(τ)e^{-iξτ}dτ:

    Q_0(ρ) = Σ_{l,m} (1/2π)∫ Re(iξ α^_l(ξ)) |h^_{lm}(ξ)|^2 dξ,     h^_{lm}(ξ)=∫|y|^{-σ-iξ}Y_{lm}(y/|y|)dρ(y).

(The real part may be taken because Q_0 is real.) It remains to prove

    (3.1)   α^_l(ξ) = -(C_1/(s'-1)) k_l(ξ),      C_1=π^{d/2}Γ((d+1-s')/2)/Γ((s'-1)/2).

*The classical integral.* For 0<Re θ<s'-1

    (3.2)   ∫|y-z|^{1-s'}|z|^{θ-d}Y_l(z/|z|)dz = C_1 G_l(θ)|y|^{1-s'+θ}Y_l(y/|y|),
            G_l(θ)=Γ((l+θ)/2)Γ((l+s'-1-θ)/2)/[Γ((l+d-θ)/2)Γ((l+d+1-s'+θ)/2)].

*Proof.* Let F f(ξ)=∫f(x)e^{-2πix.ξ}dx. By Hecke's identity, ∫e^{-πu|x|^2}P(x)F G(x)dx=(-i)^lu^{-d/2-l}∫e^{-π|ξ|^2/u}P(ξ)G(ξ)dξ for P(x)=|x|^lY_l(x/|x|), u>0 and Schwartz functions G ([SW71, Chapter IV, Theorem 3.4]). Multiply by u^{(l+d-a)/2-1} and integrate over u in (0,∞): for 0<Re a<d

    ∫|x|^{a-d}Y_l(x/|x|)F G(x)dx=γ_l(a)∫|ξ|^{-a}Y_l(ξ/|ξ|)G(ξ)dξ,    γ_l(a)=(-i)^lπ^{d/2-a}Γ((l+a)/2)/Γ((l+d-a)/2).

Let a_1=d+1-s', a_2=θ; then Re a_1, Re a_2, Re(a_1+a_2) are in (0,d). By homogeneity and rotation invariance (Funk–Hecke) the left side of (3.2) is κ|y|^{a_1+a_2-d}Y_l(y/|y|) with a constant κ. Let G in C_c^∞(R^d\{0}) and G_1=γ_0(a_1)|ξ|^{-a_1}G; by the formula for l=0, |.|^{a_1-d}*F G=F G_1.
Using the formula three times, κγ_l(a_1+a_2)∫|ξ|^{-a_1-a_2}Y_lG=∫(left side of (3.2))F G dy=∫|z|^{a_2-d}Y_l F G_1 dz=γ_l(a_2)γ_0(a_1)∫|ξ|^{-a_1-a_2}Y_lG. So κ=γ_0(a_1)γ_l(a_2)/γ_l(a_1+a_2), which is C_1G_l(θ). QED (3.2)
Let a_l(t) be the Funk–Hecke coefficient of A(t,.). In polar coordinates (3.2) says

    (3.3)   ∫_R a_l(t)e^{-(1-s'+θ)t}dt = C_1G_l(θ),     0<Re θ<s'-1.

*Continuation to Re θ=σ in (s'-1,s').* Expanding A in powers of e^t for t->-∞, a_l(t)=O(e^t) if l>=1 and a_0(t)=|S|+O(e^{2t}) (the term linear in y has degree 1); for t->+∞, a_l(t)=O(e^{(1-s')t}).
If l>=1, the left side of (3.3) is analytic in 0<Re θ<s', and so is G_l (the poles of Γ((l+s'-1-θ)/2) are at θ=s'-1+l+2j>=s'). So (3.3) holds for 0<Re θ<s'.
If l=0, split off the constant: for 0<Re θ<s'-1 the left side of (3.3) is ∫_{-∞}^0(a_0-|S|)e^{-(1-s'+θ)t}dt+|S|/(s'-1-θ)+∫_0^∞a_0e^{-(1-s'+θ)t}dt. This is meromorphic in 0<Re θ<s'+1 with the only pole at s'-1, and so it equals C_1G_0(θ) there.
For s'-1<Re θ<s'+1 one has |S|/(s'-1-θ)=-|S|∫_0^∞e^{-(1-s'+θ)t}dt. So C_1G_0(θ)=∫_R(a_0(t)-|S|)e^{-(1-s'+θ)t}dt.
With θ=σ+iξ, 1-s'+θ=1-κ/2+iξ, we get in all cases (1-s')α^_l(ξ)=C_1G_l(σ+iξ)=C_1k_l(ξ). This is (3.1). As -Re(iξk_l)=ξIm k_l, (b) follows. QED

**3.3. The phase of k_l.** Let ξ>0, η=ξ/2. For real a put A_η(a)=Im log Γ(a+iη) (continuous in a, real log Γ on (0,∞), analytic in C\(-∞,0]), T(a)=arg(a+iη) in (0,π). Then A_η(a+1)=A_η(a)+T(a), and A_η'(a)=Σ_{n>=0}η/((a+n)^2+η^2)>0. Put

    a_l=(l-1+κ/2)/2 >= -1/2,    M=(s+1)/2 > 1,    N=(d+1-s')/2 > 1/2.

The arguments in k_l have the real parts a_l+M, a_l, a_l+N, a_l+M+N, and Γ has conjugate values at conjugate points. So a continuous argument of k_l(ξ) is

    (3.4)   θ_l = A_η(a_l+M)+A_η(a_l+N)-A_η(a_l)-A_η(a_l+M+N).

*θ_l>0:* θ_l=∫_{a_l}^{a_l+N}[A_η'(u)-A_η'(u+M)]du, and for u>-1/2, n>=0 one has |u+n|<u+n+M (if u+n<0, then |u+n|<1/2<M-1/2<u+n+M). So the integrand is positive.
*θ_l<π if min(M,N)<=2:* by A_η(a)=A_η(a+2)-T(a)-T(a+1),

    (3.5)   π-θ_l = [π-T(a_l)-T(a_l+1)] + E_l,     E_l=A_η(a_l+2)+A_η(a_l+M+N)-A_η(a_l+M)-A_η(a_l+N).

T(a)+T(a+1) is the argument of (a+iη)(a+1+iη), whose imaginary part is η(2a+1)>=0 for a>=-1/2; so the bracket is >=0. If M<=2, then E_l>=A_η(a_l+M+N)-A_η(a_l+N)>0 because A_η is increasing; the case N<=2 is symmetric. (M<=2 means s<=3, and N<=2 means s+κ>=d-3.)
*θ_l<π if M>2, N>2 and d<=11.* Put p=3/2+κ/4, q=(d+1)/2-κ/4, σ_1=min(σ,d-σ)/2, σ_2=d/2-σ_1. Then a_l+2=p+l/2, a_l+M+N=q+l/2 and {a_l+M,a_l+N}={σ_1+l/2,σ_2+l/2}. M>2 and N>2 mean σ_1>p, and q-σ_2=σ_1+1/2-κ/4>0; so p<σ_1<=σ_2<q (and d>6, hence p<=q).
Ψ=Γ'/Γ is strictly concave on (0,∞), σ_1+σ_2=d/2 and p+q=3/2+(d+1)/2 with 3/2<=p<=q<=(d+1)/2. Hence

    (3.5a)   Ψ(p)+Ψ(q)-Ψ(σ_1)-Ψ(σ_2) >= Ψ(3/2)+Ψ((d+1)/2)-2Ψ(d/4) =: g(d) >= g(11) = 4log2-π+199/420 > 0.

(g is decreasing in d, since g'(d)=[Ψ'((d+1)/2)-Ψ'(d/4)]/2<0; for d=11 use Ψ(3/2)=2-γ-2log2, Ψ(6)=137/60-γ, Ψ(11/4)=-γ+π/2-3log2+4/3+4/7. This is the computation of `targets/riesz-square-function/constructor_A.md`, 3.7.)
*Lemma.* For c'>=0 the function h_η(u)=A_η'(u+c')/Ψ'(u) is strictly increasing on (0,∞); so is Ψ'(u+c')/Ψ'(u) if c'>0. *Proof.* Ψ'(u)=Σ_nw_n(u), w_n(u)=(u+n)^{-2}, and A_η'(u+c')=ηΣ_nw_n(u)b(u+n) with b(v)=v^2/((v+c')^2+η^2), which is strictly increasing because 1/b(v)=(1+c'/v)^2+η^2/v^2 decreases.
For 0<u<u', w_n(u')=w_n(u)L_n with L_n=((u+n)/(u'+n))^2 increasing in n, and by Chebyshev's inequality h_η(u')/η=Σw_nL_nb(u'+n)/Σw_nL_n>Σw_nL_nb(u+n)/Σw_nL_n>=Σw_nb(u+n)/Σw_n=h_η(u)/η. The second statement is the same with b(v)=v^2/(v+c')^2. QED
With c'=l/2 and (3.5a), ∫_p^{σ_1}A_η'(u+l/2)du<=h_η(σ_1)∫_p^{σ_1}Ψ'<=h_η(σ_2)∫_{σ_2}^qΨ'<∫_{σ_2}^qA_η'(u+l/2)du, that is, A_η(σ_1+l/2)-A_η(p+l/2)<A_η(q+l/2)-A_η(σ_2+l/2), and E_l>0.
So in all cases of (c) 0<θ_l<π, and Im k_l(ξ)>0 for ξ>0. As k_l(-ξ) is the conjugate of k_l(ξ), β_l is even. This proves (c). QED

**3.4. Uniform lower bounds.** Let 0<κ_1<2, s+κ_1<d, and suppose (P): s<=3, or s>=d-3, or d<=11. For every l there is c_l>0, depending only on d,s,κ_1,l, such that

    (3.6)   β_l(ξ) >= c_l min(ξ^2, |ξ|^{-d})     for all ξ in R, κ in (0,κ_1].

Proof. The factor c(d,s,κ) is bounded below. Let b(κ,ξ)=ξIm k_l(ξ)=ξ|k_l(ξ)|sin θ_l for ξ>0, κ in [0,κ_1]; it is continuous and positive there by 3.3 (for κ=0 the arguments of 3.3 also apply). So it is enough to look at ξ->∞ and ξ->0, uniformly in κ.
*ξ->∞.* By Stirling's formula, uniformly in κ in [0,κ_1], |k_l(ξ)|η^{d+1-s'}->1 and θ_l=MN/η+O(η^{-2}). So b(κ,ξ)>=c|ξ|^{s'-d-1}>=c|ξ|^{-d}, as s'>1.
*ξ->0.* Let 0<η<=1. The numbers a_l+M, a_l+N=(l+d-σ)/2, a_l+M+N stay in a compact subset of (0,∞) for κ in [0,κ_1] (σ<=s+κ_1/2<d). So the corresponding Γ-factors and their inverses are bounded; and |Γ(a_l-iη)|>=c because 1/Γ is entire. So |k_l(ξ)|>=c, and it is enough to show sin θ_l>=cη for small η, uniformly in κ.
- l>=1: a_l>=0. Every term of the series for A_η'(u)-A_η'(u+M) is non-negative on [a_l,a_l+N]; the term n=0 gives θ_l>=∫_{a_l}^{a_l+N}η[(u+M)^2-u^2]/[(u^2+η^2)((u+M)^2+η^2)]du>=cη.
- all l: by (3.5) π-θ_l>=E_l, and E_l/η -> Ψ(a_l+2)+Ψ(a_l+M+N)-Ψ(a_l+M)-Ψ(a_l+N) uniformly in κ as η->0 (Ψ=Γ'/Γ; all arguments stay in a compact subset of (0,∞)). This limit L_l(κ) is continuous in κ on [0,κ_1], and positive for each κ: if M<=2 it is at least Ψ(a_l+M+N)-Ψ(a_l+N)>0, if N<=2 at least Ψ(a_l+M+N)-Ψ(a_l+M)>0 (Ψ is strictly increasing), and in the remaining case (M,N>2, d<=11) it is positive by (3.5a) and the Lemma, applied to Ψ'(u+l/2)/Ψ'(u) as in 3.3 (for l=0 it is >=g(11)). So L_l>=c>0 on [0,κ_1], and π-θ_l>=cη for small η.
- l=0: a_0=-1/2+κ/4 lies in [-1/2,-(2-κ_1)/4], a compact subset of (-1,0), so A_η(a_0)=A_η(a_0+1)-T(a_0)->-π and θ_0->π uniformly in κ. In particular θ_0>=1 for small η.
So sin θ_l>=cη for small η in all cases. This proves (3.6). QED

*Remark.* (P) is used only through the following property: for every κ in [0,κ_1], M<=2, or N<=2, or Ψ(p)+Ψ(q)>Ψ(σ_1)+Ψ(σ_2). So Theorem 2 holds, with the same proof, for all (s,d) with this property for κ_1<2(⌈s⌉-s). For 3<s<3.288 this seems to be the case for all d<=35 [numerical].

**3.5. Square functions.** For φ in C_c^∞(0,∞), a spherical harmonic Y of degree l, ψ(u)=φ(|u|)Y(u/|u|), and a measure ν let V^ψ_rν(x)=r^{-s}∫ψ((y-x)/r)dν(y).
*Under the hypotheses of 3.4, if ∫_0^∞φ(t)t^{σ-1}dt=0, then for every x and every bounded ρ with compact support*

    (3.7)   ∫_0^∞ |V^ψ_rρ(x)|^2 r^{-κ} dr/r <= C(ψ) Q_x(ρ),

where C(ψ) depends only on d,s,κ_1,l, the support of φ, sup|φ^{(j)}|, j<=d+2, and the normalization of Y.
Proof. Let x=0. r^{-κ/2}V^ψ_rρ(0)=r^{-σ}∫φ(|y|/r)Y dρ(y) is, as a function of v=log r, the convolution of q(v)=e^{-σv}φ(e^{-v}) with the image N of |y|^{-σ}Y(y/|y|)dρ(y) under y->log|y|. q^(ξ)=∫_0^∞φ(t)t^{σ+iξ}dt/t=:φ~(ξ) satisfies φ~(0)=0 and |φ~(ξ)|^2<=C(ψ)min(ξ^2,|ξ|^{-d}).
By Plancherel the left side is (1/2π)∫|φ~(ξ)|^2|∫|y|^{-σ-iξ}Y dρ|^2dξ, and (3.7) follows from (3.6) and (b). QED

With Theorem 4(a), for ρ>=0: ∬_0^∞|V^ψ_rρ(x)|^2r^{-κ}(dr/r)dρ(x) <= C(ψ)∫R^sρ.R^{s'}ρ dρ.   (3.8)

---

# 4. The upper bound for reflectionless measures

**4.0. Setting.** Let 1<s<d and 0<κ_1<2 with s+κ_1<d. λ:=(2-κ_1)/8 in (0,1/4), and for 0<κ<=κ_1: a_κ:=1+κ/2-2λ. Then a_κ-κ=1-κ/2-2λ>=(2-κ_1)/2-(2-κ_1)/4=2λ. Let

    ω_κ(t)=t for 0<t<=1,    ω_κ(t)=t^{-a_κ} for t>=1.

C denotes constants that depend only on d,s,κ_1 (and on the fixed cut-offs χ, φ below); they do not depend on κ in (0,κ_1].
Since the reflectionless property is invariant under μ->cμ, c>0, we may assume in all proofs that μ is 1-nice.
Fix χ in C_c^∞(B(0,2)), 0<=χ<=1, χ=1 on B(0,1), χ_R=χ(./R), and a radial φ>=0 in C_c^∞(B(0,1)), ∫φ=1, φ_ε=ε^{-d}φ(./ε). For a measure μ and R>0 let

    ν=χ_Rμ,   m=ν(R^d)<=μ(B(0,2R)),   ν_ε=ν*φ_ε,   Φ(r)=∫θ_ν(x,r)^2dν(x),   H_κ(ε)=∫_ε^∞Φ(r)r^{-κ}dr/r.

If μ is 1-nice, then θ_ν<=min(1,m r^{-s}), Φ<=m, H_κ(ε)<∞, m<=(2R)^s. J_κ(ρ):=∫R^sρ.R^{s'}ρ dρ, s'=s+κ.

**Proposition 4.1.** Let μ be a 1-nice reflectionless measure, 0<κ<=κ_1, 0<ε<=R, and let J^0=J^0(κ,ε,R) be the number defined in 4.2. Then

(a) |J_κ(ν_ε)-J^0| <= Cε^{-κ}∫_0^∞Φ(r)ω_κ(r/ε)dr/r;
(b) for every η in (0,1], with ℓ=1+log(1/η): |J^0| <= C{ (H_κ(ε)·mR^{-κ}η^{2-κ}ℓ^2)^{1/2} + mR^{-κ}·(mR^{-s})η^{-(s+κ-1)}ℓ };
(c) if 0<g<s, C_1>=1, μ(B(0,t))<=C_1t^g for all t>=1, and R>=1, then for every η in (0,1]

    |J^0| <= C_κ{ H_κ(ε)·[η^2h_κ(4R)+C_1^3η^{-2s}R^{3g-2s-κ}] }^{1/2},    h_κ(R'):=∫∫_0^∞θ_{ν'}(x,r)^2r^{-κ}(dr/r)dν'(x), ν'=χ_{R'}μ,

where C_κ depends on d,s,κ_1 and also on κ and g.

For η=1, (b) says |J^0| <= C{(H_κ(ε)mR^{-κ})^{1/2}+mR^{-κ}}, because mR^{-s}<=2^s. Theorem 1 uses only this case; the parameter η and (c) are needed for the exponents of Theorem 2.

**4.1. Facts from [JN18].** Let μ be a non-trivial 1-nice reflectionless measure (if μ=0 there is nothing to prove). Here K=K_s, α=1. For δ>0 let K_δ(v)=K_s(v)(|v|/max(|v|,δ))^{s+1}; so |K_δ(v)|<=min(|v|^{-s},δ^{-s}), K_δ is odd, and
|K_δ(u)-K_δ(v)|<=C|u-v||u|^{-s-1} if |u-v|<=|u|/2. Let S_δ=-T̄_{μ,δ}(1) with the function T̄_{μ,δ}(1) of [JN18, Definition 3.4]. Then S_δ is a continuous R^d-valued function on R^d and
- (F1) |S_δ(x)|<=C for all x in R^d, δ>0 [JN18, Lemma 7.1];
- (F2) S_δ(x)-S_{δ'}(x)=∫[K_δ(x-y)-K_{δ'}(x-y)]dμ(y) for 0<δ<=δ' [JN18, (3.18)], and S_δ(x)-S_δ(x')=∫[K_δ(x-y)-K_δ(x'-y)]dμ(y) [JN18, (3.16)] (signs: T̄ is built with K_δ(y-x)=-K_δ(x-y));
- (F3) for f in Lip_0: |∫S_δf dμ|<=Cδ||f||_{Lip}μ(supp f), so it tends to 0 as δ->0 [JN18, (4.1) and Lemma 5.2 with φ=1].

**4.2. The first step: from ν_ε to ν.** Let K_s^ε=K_s*φ_ε, K_{s'}^ε=K_{s'}*φ_ε, Ψ=R^{s'}ν_ε=K_{s'}^ε*ν, F=Ψ*φ_ε=(K_{s'}^ε*φ_ε)*ν. All kernels are odd, and

    (4.1)   |K_{s'}^ε(u)|<=C(ε+|u|)^{-s'},   |∇K_{s'}^ε(u)|<=C(ε+|u|)^{-s'-1},   |K_s^ε(u)|<=Cε^{-s},   and the first two also for K_{s'}^ε*φ_ε.

F is smooth and, since its kernel is odd, ∫F dν=0. Since ν_ε(x)dx=∫φ_ε(x-a)dν(a)dx and R^sν_ε(x)=∫K_s^ε(x-b)dν(b),

    J_κ(ν_ε)=∬dν(a)dν(b)∫φ_ε(v)K_s^ε(a-b+v).Ψ(a+v)dv.

Symmetrize in (a,b): K_s^ε(b-a+v)=-K_s^ε(a-b-v) and φ_ε is even, so

    J_κ(ν_ε)=(1/2)∬dν(a)dν(b)∫φ_ε(v)K_s^ε(a-b+v).[Ψ(a+v)-Ψ(b-v)]dv.

Let J^0=(1/2)∬K_s(a-b).[F(a)-F(b)]dν(a)dν(b); this converges absolutely, since F is Lipschitz and ∬|a-b|^{1-s}dνdν<∞. As F(a)-F(b)=∫φ_ε(v)[Ψ(a+v)-Ψ(b-v)]dv,

    (4.2)   J_κ(ν_ε)-J^0=(1/2)∬dν(a)dν(b)∫φ_ε(v)[K_s^ε(a-b+v)-K_s(a-b)].[Ψ(a+v)-Ψ(b-v)]dv.

(The two parts K_s^ε and K_s are treated separately where |a-b| is small.) *Claim:*

    (4.3)   |J_κ(ν_ε)-J^0| <= Cε^{-κ}∫_0^∞Φ(r)ω_κ(r/ε)dr/r.

*Proof.* Write θ_r=θ_ν(a,r), ϱ=|a-b|. We use repeatedly that sums over dyadic shells are bounded by integrals over r, because θ_ν(a,r)<=2^sθ_ν(a,r') for r<=r'<=2r.
(i) *The region ϱ>=4ε.* For |v|<=ε the first factor in (4.2) is at most Cεϱ^{-s-1}. In the second factor write Ψ(a+v)-Ψ(b-v)=∫[K_{s'}^ε(a+v-z)-K_{s'}^ε(b-v-z)]dν(z). For |z-a|>=4ϱ the integrand is at most Cϱ|z-a|^{-s'-1};
for |z-a|<4ϱ it is at most C(ε+|a-z|)^{-s'}+C(ε+|b-z|)^{-s'}, by (4.1) and |v|<=ε. Hence

    |Ψ(a+v)-Ψ(b-v)| <= C∫_ε^{10ϱ}[θ_ν(a,r)+θ_ν(b,r)]r^{-κ}dr/r + C∫_ϱ^∞θ_ν(a,r)(ϱ/r)r^{-κ}dr/r.

The terms with θ_ν(b,r) give the same contribution as those with θ_ν(a,r), by the symmetry between a and b. Integrating over b in dyadic shells ϱ~t, the contribution of (i) is at most

    Cε^{-κ}∫dν(a)∫_ε^∞∫_ε^∞ k(t,r)θ_tθ_r (dr/r)(dt/t),     k(t,r)=(ε/t)(ε/r)^κ min(1,t/r).

Write k(t,r)=(ε/t)^{a/2}(ε/r)^{a/2}k~(t,r), a=a_κ. With X=log(t/ε)>=0, Y=log(r/ε)>=0, k~=exp(-p_1X-p_2Y-(Y-X)_+), p_1=1-a/2=1/2-κ/4+λ>0, p_2=κ-a/2=3κ/4-1/2+λ, p_1+p_2=κ/2+2λ>=2λ. Schur's test applies with constants depending only on λ:
for Y<=X: ∫_0^Xe^{-p_1X-p_2Y}dY<=X e^{-min(p_1,p_1+p_2)X}<=C, ∫_Y^∞e^{-p_1X-p_2Y}dX=p_1^{-1}e^{-(p_1+p_2)Y}<=C (p_1>=λ); for Y>=X the exponent is (1-p_1)X-(1+p_2)Y with 1-p_1=1/2+κ/4-λ>=1/4, 1+p_2>=1/2, and
∫_X^∞dY gives (1+p_2)^{-1}e^{-(p_1+p_2)X}<=C, ∫_0^YdX gives at most (1-p_1)^{-1}e^{-(p_1+p_2)Y}<=C. So the double integral is <=C∫_ε^∞θ_r^2(ε/r)^{a_κ}dr/r. Integrate over a.
(ii) *The region ϱ<4ε, the part with K_s^ε.* |K_s^ε|<=Cε^{-s}, and |Ψ(a+v)-Ψ(b-v)|<=6ε sup_{B(a,6ε)}|∇Ψ|<=Cε^{-κ}∫_ε^∞θ_r(ε/r)^{1+κ}dr/r. After integration over b in B(a,4ε) we get at most
Cε^{-κ}θ_{4ε}∫_ε^∞θ_r(ε/r)^{1+κ}dr/r<=Cε^{-κ}∫_ε^∞θ_r^2(ε/r)^{1+κ}dr/r by the Cauchy–Schwarz inequality and θ_{4ε}^2<=C∫_{4ε}^{8ε}θ_r^2dr/r. Note 1+κ>=a_κ.
(iii) *The region ϱ<4ε, the part with K_s.* This is (1/2)K_s(a-b).[F(a)-F(b)], at most ϱ^{1-s}sup_{B(a,4ε)}|∇F|<=Cϱ^{1-s}ε^{-κ-1}∫_ε^∞θ_r(ε/r)^{1+κ}dr/r. Since s>1, ∫_{ϱ<4ε}ϱ^{1-s}dν(b)<=C∫_0^{8ε}θ_r r dr/r. So the contribution is at most
Cε^{-κ}[∫_0^{8ε}θ_r(r/ε)dr/r][∫_ε^∞θ_r(ε/r)^{1+κ}dr/r]<=Cε^{-κ}∫_0^∞θ_r^2ω_κ(r/ε)dr/r. Integrate over a. QED (4.3)

This is 4.1(a).

**4.3. The second step: the reflectionless property.** By dominated convergence (|K_δ|<=|K_s|) and the oddness of K_δ, J^0=lim_{δ->0}∫F(x).R^s_δν(x)dν(x) with R^s_δν(x)=∫K_δ(x-y)χ_R(y)dμ(y). Let V_δ(x)=R^s_δν(x)-χ_R(x)S_δ(x). By (F3) for the components of χ_R^2F in Lip_0, ∫F.χ_RS_δdν=∫χ_R^2F.S_δdμ->0. So

    (4.4)   J^0=lim_{δ->0}∫F.V_δdν=lim_{δ->0}(1/2)∬K^{εε}(x-z).[V_δ(x)-V_δ(z)]dν(x)dν(z),    K^{εε}=K_{s'}*φ_ε*φ_ε (odd).

For x in R^d and ϱ>0 put N(x,ϱ)=∫_ϱ^∞θ_μ(x,t)min(1,R/t)dt/t+ϱ^{-1}∫_0^{6ϱ}θ_μ(x,t)dt. *Let x,z in B(0,2R), ϱ=|x-z|>=δ. Then*

    (4.5)   |V_δ(x)-V_δ(z)| <= C(ϱ/R)[ N(x,ϱ)+N(z,ϱ)+|S_ϱ(z)| ].

Indeed, by (F2), V_δ(x)-V_δ(z)=∫[K_δ(x-y)-K_δ(z-y)](χ_R(y)-χ_R(x))dμ(y)-(χ_R(x)-χ_R(z))S_δ(z). In the integral:
- over |y-x|>=2ϱ it is at most C∫_{|y-x|>=2ϱ}ϱ|x-y|^{-s-1}min(1,|x-y|/R)dμ(y)<=C(ϱ/R)∫_ϱ^∞θ_μ(x,t)min(1,R/t)dt/t;
- over |y-x|<2ϱ the part with K_δ(x-y) is at most (C/R)∫_{|y-x|<2ϱ}|x-y|^{1-s}dμ(y)<=(C/R)∫_0^{4ϱ}θ_μ(x,t)dt;
- over |y-x|<2ϱ, K_δ(z-y)(χ_R(y)-χ_R(x))=K_δ(z-y)(χ_R(y)-χ_R(z))+K_δ(z-y)(χ_R(z)-χ_R(x)). The first part is treated as before, with z in place of x (|y-z|<3ϱ). For the second part,
  ∫_{|y-x|<2ϱ}K_δ(z-y)dμ(y)=∫[K_δ-K_ϱ](z-y)dμ(y)+∫_{|y-x|<2ϱ}K_ϱ(z-y)dμ(y), because K_δ-K_ϱ vanishes outside B(0,ϱ) and B(z,ϱ) is contained in {|y-x|<2ϱ}. The first integral is S_δ(z)-S_ϱ(z) by (F2); the second is at most ϱ^{-s}μ(B(z,3ϱ))<=CN(z,ϱ).

So the second part contributes -(χ_R(z)-χ_R(x))[S_δ(z)-S_ϱ(z)+O(N(z,ϱ))]. The two terms with S_δ(z) cancel, and |χ_R(z)-χ_R(x)|<=Cϱ/R. This proves (4.5).
The pairs with |x-z|<δ contribute nothing in the limit in (4.4): |V_δ|<=C(1+log^+(R/δ)) on B(0,2R), |K^{εε}|<=Cε^{-s'}, and (ν×ν){|x-z|<δ}<=mδ^s. Recall |K^{εε}(u)|<=C(ε+|u|)^{-s'} and |x-z|<4R on supp ν×supp ν.

**4.4. Proof of (b).** By θ_μ<=1 and (F1), N(x,ϱ)+|S_ϱ(z)|<=CL(ϱ) with L(ϱ)=1+log^+(R/ϱ). As ϱL(ϱ)<=CεL(ε) for ϱ<=ε<=R, (4.4) and (4.5) give

    |J^0| <= (C/R)∬(ε+|x-z|)^{-s'}|x-z|L(|x-z|)dν(x)dν(z) <= (C/R)∫dν(x)∫_ε^{16R}θ_ν(x,r)r^{1-κ}L(r)dr/r.

The part r<ηR is, by the Cauchy–Schwarz inequality, at most (C/R)H_κ(ε)^{1/2}(m∫_0^{ηR}r^{2-κ}L(r)^2dr/r)^{1/2}<=CH_κ(ε)^{1/2}(mR^{-κ}η^{2-κ}ℓ^2)^{1/2}, because 2-κ>=2-κ_1>0.
In the part r>=ηR use θ_ν(x,r)<=mr^{-s} and L(r)<=ℓ: it is at most (C/R)m^2ℓ∫_{ηR}^∞r^{1-κ-s}dr/r<=Cm^2R^{-κ-s}η^{-(s+κ-1)}ℓ, because s+κ-1>=s-1>0. QED (b)

**4.5. Proof of (c).** (i) *S_T(z)->0 as T->∞ for every z, and |S_ϱ(z)|<=2s∫_ϱ^∞θ_μ(z,t)dt/t for all z and ϱ>0.*
For T>=1 and |z|<=3T, (F2) gives |S_T(z)-S_T(0)|<=C|z|∫max(|y|,T)^{-s-1}dμ(y)<=CC_1T^{g-s}. There are arbitrarily large T with μ(B(0,3T))<=3^{s+1}μ(B(0,T)) and μ(B(0,T))>0; otherwise μ(B(0,3^jT_0))>=3^{(s+1)j}μ(B(0,T_0)) for some T_0 and all j, and μ is not nice.
For such T let ψ in Lip_0 with 1_{B(0,T)}<=ψ<=1_{B(0,2T)}, ||ψ||_{Lip}<=1/T. By (F3), (F2) and the oddness of the kernels ∫S_Tψdμ=lim_{δ->0}(1/2)∬[K_T-K_δ](x-y)(ψ(x)-ψ(y))dμ(x)dμ(y). As |K_T-K_δ|<=2|.|^{-s} and K_T-K_δ=0 outside B(0,T),
|∫S_Tψdμ|<=T^{-1}∫_{B(0,3T)}∫_{|x-y|<T}|x-y|^{1-s}dμ(y)dμ(x)<=CT^{-1}∫_{B(0,3T)}∫_0^{2T}θ_μ(x,t)dtdμ(x). Let 0<η<1. For t<=ηT use θ_μ<=1, for ηT<=t<=2T use θ_μ(x,t)<=(ηT)^{-s}μ(B(0,5T))<=CC_1η^{-s}T^{g-s}. So |∫S_Tψdμ|<=C(η+C_1η^{-s}T^{g-s})μ(B(0,3T)), and with the first estimate |S_T(0)|<=C(η+C_1η^{-s}T^{g-s}) for these T. Letting T->∞ along a sequence T_j of such radii and then η->0 we get S_{T_j}(0)->0, hence S_{T_j}(z)->0 for every z.
For all z and ϱ<T, |S_ϱ(z)-S_T(z)|<=2∫min(|z-y|^{-s},ϱ^{-s})dμ(y)=2s∫_ϱ^∞θ_μ(z,t)dt/t by (F2); this is finite and tends to 0 as ϱ->∞ since g<s. With T=T_j->∞ both statements follow.
(ii) For x in B(0,2R) and t>=R the ball B(x,t) is contained in B(0,3t), so θ_μ(x,t)<=CC_1t^{g-s} and ∫_R^∞θ_μ(x,t)dt/t<=CC_1R^{g-s} (here and below C may depend on g). By (4.5) and (i), |V_δ(x)-V_δ(z)|<=C(ϱ/R)[N_0(x,ϱ)+N_0(z,ϱ)] with N_0(x,ϱ)=∫_ϱ^∞θ_μ(x,t)dt/t+ϱ^{-1}∫_0^{6ϱ}θ_μ(x,t)dt.
Let N_1(x,r)=∫_{r/4}^∞θ_μ(x,t)dt/t+r^{-1}∫_0^{6r}θ_μ(x,t)dt. Then N_0(x,ϱ)<=4N_1(x,r) for r/4<=ϱ<=r, and (ϱ/ε)N_0(x,ϱ)<=CN_1(x,r) for ϱ<=ε<=r<=2ε (note ϱ∫_ϱ^εθ_μdt/t<=∫_0^εθ_μdt). Summing over dyadic shells in (4.4), and using the symmetry between x and z,

    |J^0| <= (C/R)∫dν(x)∫_ε^{16R}θ_ν(x,r)r^{1-κ}N_1(x,r)dr/r <= (C/R)H_κ(ε)^{1/2}( ∫dν(x)∫_0^{16R}r^{2-κ}N_1(x,r)^2dr/r )^{1/2}.

By Hardy's inequalities (with the weights r^{2-κ} for the first part and r^{-κ} for the second part of N_1, and constants depending on κ>0 and on 2-κ>=2-κ_1) and the bound for the tail, ∫_0^{16R}r^{2-κ}N_1(x,r)^2dr/r<=C_κ{∫_0^{100R}θ_μ(x,t)^2t^{2-κ}dt/t+C_1^2R^{2-κ+2(g-s)}}.
Divide by R^2. For t<=ηR we have R^{-2}t^{2-κ}<=η^2t^{-κ}, and θ_μ(x,t)=θ_{ν'}(x,t), ν'=χ_{4R}μ>=ν, because x in B(0,2R), t<=R; this part gives at most η^2h_κ(4R) after integration against ν. For ηR<=t<=100R we have θ_μ(x,t)<=(ηR)^{-s}μ(B(0,102R))<=CC_1η^{-s}R^{g-s}. Since m<=μ(B(0,2R))<=CC_1R^g, the remaining terms give at most CC_1^3η^{-2s}R^{g-κ+2(g-s)}. QED (c)

---

# 5. The lower bound: comparison of square functions with densities

In this section 1<s<d, 0<κ_1<2, s+κ_1<d, (P) holds, and

    (NI)   s+κ/2 is not an integer for any κ in [0,κ_1].

**5.1. Rigidity.** *Let σ>0 and let λ != 0 be a measure such that ∫φ(|z-y|)Y((z-y)/|z-y|)dλ(z)=0 for every y in supp λ, every spherical harmonic Y and every φ in C_c^∞(0,∞) with ∫_0^∞φ(t)t^{σ-1}dt=0. Then either λ=aδ_{y_0} with a>0, or σ is an integer and λ=cH^σ|_L with an affine σ-plane L and c>0.*
Proof. Fix y in supp λ. For each Y the functional φ->∫φ(|z-y|)Y dλ(z) vanishes on the kernel of φ->∫φt^{σ-1}dt, so it is a multiple of the latter; hence it is multiplied by λ_0^σ if φ is replaced by φ(./λ_0), λ_0>0. The finite sums of functions φ(|u|)Y(u/|u|) with φ in C_c^∞(a,b) form an algebra which is dense in C_0({a<|u|<b}) (Stone–Weierstrass). So

    (5.1)   λ(y+λ_0F)=λ_0^σλ(y+F)   for y in supp λ, λ_0>0 and Borel sets F in R^d\{0}.

If supp λ={y_0}, then λ=aδ_{y_0}. Otherwise λ has no atoms: if λ({y_1})>0, take y in supp λ, y != y_1; by (5.1) all points y+λ_0(y_1-y), 1<=λ_0<=2, are atoms with mass >=λ({y_1}), which is impossible for a locally finite measure. So (5.1) holds for all Borel F.
Let y,y' in supp λ, D(z)=y+λ_0(z-y), D'(z)=y'+λ_0^{-1}(z-y'). By (5.1) D'D preserves λ, and D'D(z)=z+(1-1/λ_0)(y'-y). So λ is invariant under the translations by t(y'-y), t<1, hence for all real t (group). Let V be the span of the differences y'-y. λ is invariant under translations by V and supp λ is contained in y+V; so λ=cH^{dim V}|_{y+V}, and (5.1) gives dim V=σ. QED

**5.2. A countable family.** For each j let D_j be a countable subset of C_c^∞((1/j,j)) that is dense in C_c^∞((1/j,j)) for the sup norm (it exists because C_0((1/j,j)) is a separable metric space). Let (φ_i,Y_i)_{i>=1} be an enumeration of all pairs (φ,Y), φ in the union of the D_j, Y in a fixed orthonormal basis of real spherical harmonics (all degrees). Fix φ_0 in C_c^∞((1/2,2)), φ_0>=0, φ_0 != 0, and for κ in [0,κ_1], σ=s+κ/2,

    φ_i^κ=φ_i-[∫φ_it^{σ-1}dt/∫φ_0t^{σ-1}dt]φ_0,    ψ_i^κ(u)=φ_i^κ(|u|)Y_i(u/|u|).

So ∫φ_i^κt^{σ-1}dt=0, and ψ_i^κ depends continuously on κ (in C^k for all k), with support in a fixed compact subset of R^d\{0}. If φ in C_c^∞((1/j,j)) has ∫φt^{σ-1}dt=0 and φ_i (in D_j) converges to φ uniformly, then φ_i^κ->φ uniformly, with supports in a fixed compact subset of (0,∞).

**5.3. Lemma (compactness).** *Let A>=1. There are N>=1 and η_0>0, depending only on d,s,κ_1,A, such that for every κ in [0,κ_1] and every measure λ with (i) λ(B(0,1))=1, (ii) λ(B(0,R'))<=AR'^{s+2} for R'>=1, (iii) there is a Borel set G in B(0,1) with λ(G)>=1/2 and λ(B(y,t))<=At^{s-1/4} for y in G, 1/N<=t<=1:*

    Σ_{i<=N}∫_{B(0,N)}∫_{1/N}^N |V^{ψ_i^κ}_tλ(y)|^2(dt/t)dλ(y) >= η_0.

Proof. Otherwise for every k there are κ_k and λ_k satisfying (i)–(iii) with N=k and with the sum (N=k) at most 1/k. Pass to a subsequence: κ_k->κ, λ_k->λ weakly (against C_c(R^d)), by (ii). λ(closed B(0,1))>=1, so λ != 0. For fixed i the functions V^{ψ_i^{κ_k}}_tλ_k(y) converge to V^{ψ_i^κ}_tλ(y) uniformly for (y,t) in compact subsets of R^d×(0,∞)
(the functions ψ_i^{κ}((.-y)/t), κ in [0,κ_1], (y,t) in a compact set, form a compact subset of C_c(B(0,R')) for some R'). Hence ∫∫g(y)1_{1/R'<=t<=R'}|V^{ψ_i^κ}_tλ(y)|^2(dt/t)dλ(y)=0 for 0<=g in C_c, R'>0. By continuity V^{ψ_i^κ}_tλ(y)=0 for all y in supp λ, t>0, i.
By 5.2 the hypothesis of 5.1 holds with σ=s+κ/2. By (NI), λ=aδ_{y_0}; |y_0|<=1 and a>=1. Let 0<ϱ<1/4. For large k, λ_k(B(0,1)\B(y_0,ϱ))<1/2, because λ(closed B(0,1)\B(y_0,ϱ))=0. So the set G_k contains a point y_k in B(y_0,ϱ), and λ_k(B(y_0,ϱ))<=λ_k(B(y_k,2ϱ))<=A(2ϱ)^{s-1/4} if k>=1/(2ϱ).
So a=λ(B(y_0,ϱ))<=liminf λ_k(B(y_0,ϱ))<=A(2ϱ)^{s-1/4}; ϱ->0 gives a=0, a contradiction. QED

**5.4. Proposition.** *There are N and C, depending only on d,s,κ_1, such that for every finite measure ν with θ_ν<=1, every ε>0 and κ in (0,κ_1], with ν_ε, Φ, H_κ, ω_κ as in 4.0,*

    H_κ(ε) <= C{ Σ_{i<=N}∫∫_0^∞|V^{ψ_i^κ}_rν_ε(x)|^2r^{-κ}(dr/r)ν_ε(x)dx + ε^{-κ}∫_0^∞Φ(r)ω_κ(r/ε)dr/r }.

Proof. *Step 1: from ν_ε to ν.* For ψ=ψ_i^κ, r>=ε, |v|<=ε: V^ψ_rν_ε(a+v)=∫φ_ε(u)V^ψ_rν(a+v-u)du and |∇V^ψ_rν|<=Cr^{-1}θ_ν(.,Cr). So |V^ψ_rν(a)|^2<=2∫φ_ε(v)|V^ψ_rν_ε(a+v)|^2dv+C(ε/r)^2θ_ν(a,Cr)^2 with C=C(i). Integrate over a (dν) and over r>=ε with the weight r^{-κ}dr/r:

    ∫∫_ε^∞|V^ψ_rν(a)|^2r^{-κ}(dr/r)dν(a) <= 2∫∫_ε^∞|V^ψ_rν_ε(x)|^2r^{-κ}(dr/r)ν_ε(x)dx + Cε^{-κ}∫_ε^∞Φ(r)(ε/r)^{2+κ}dr/r,

and 2+κ>=a_κ. So it is enough to prove the claim with ν instead of ν_ε and with the integrals over r>=ε.
*Step 2: good and bad pairs.* Let θ=θ_ν, W=H_κ(ε)=∫∫_ε^∞θ(x,r)^2r^{-κ}(dr/r)dν(x)<∞. Let A_0>=1. A pair (x,r), x in supp ν, r>=ε, is
- *upper bad* if θ(x,t)>A_0(t/r)^{κ/2+1/4}θ(x,r) for some t>=r;
- *lower bad* if ν(G')>ν(B(x,r))/2 for G'={y in B(x,r): θ(y,t)>A_0(t/r)^{κ/2-1/4}θ(x,r) for some t in [ε,r]};
- *good* otherwise. (These sets are Borel, since (x,r)->ν(B(x,r)) is lower semicontinuous and left continuous in r, so that rational t and t=ε, r suffice.)

*Upper bad pairs.* For t'∈[t,2t], θ(x,t)<=2^sθ(x,t'). So θ(x,r)^2r^{-κ}<=A_0^{-2}(r/t)^{1/2}θ(x,t)^2t^{-κ}<=CA_0^{-2}∫_r^∞(r/t')^{1/2}θ(x,t')^2t'^{-κ}dt'/t'. Integrating in r we see that the contribution of these pairs to W is at most C_1A_0^{-2}W.
*Lower bad pairs.* For y in G', θ(x,r)^2r^{-κ}<=A_0^{-2}(t/r)^{1/2}θ(y,t)^2t^{-κ}<=CA_0^{-2}∫_ε^{2r}(t'/r)^{1/2}θ(y,t')^2t'^{-κ}dt'/t'. Integrate over y in G' and divide by ν(B(x,r))/2. We use

    (5.2)   ∫_{B(y,M'r)}dν(x)/ν(B(x,r)) <= C(d)M'^d   (integral over supp ν, M'>=1)

(cover B(y,M'r) by C(d)M'^d balls B_i of radius r/2; for x in B_i, B_i is contained in B(x,r), so ∫_{B_i}dν(x)/ν(B(x,r))<=1). By Fubini the contribution of these pairs is at most CA_0^{-2}∫∫_ε^∞θ(y,t')^2t'^{-κ}[∫_{t'/2}^∞(t'/r)^{1/2}dr/r](dt'/t')dν(y)<=C_2A_0^{-2}W.
Fix A_0, depending only on d,s, with (C_1+C_2)A_0^{-2}<=1/2.
*Good pairs.* Let N, η_0 be given by 5.3 with A=A_0. Let (x,r) be good, r>=Nε, and λ(F)=ν(x+rF)/ν(B(x,r)). Then (i) holds; λ(B(0,R'))=θ(x,R'r)R'^s/θ(x,r)<=A_0R'^{s+κ/2+1/4}<=A_0R'^{s+2} for R'>=1; and for y in G={y in B(0,1): x+ry not in G'}, λ(G)>=1/2, and
λ(B(y,t))=θ(x+ry,rt)t^s/θ(x,r)<=A_0t^{s+κ/2-1/4}<=A_0t^{s-1/4} for 1/N<=t<=1, because then rt is in [ε,r]. Since V^ψ_tλ(y)=V^ψ_{rt}ν(x+ry)/θ(x,r), Lemma 5.3 gives

    η_0θ(x,r)^2 <= ν(B(x,r))^{-1}Σ_{i<=N}∫_{B(x,Nr)}∫_{r/N}^{Nr}|V^{ψ_i^κ}_tν(y)|^2(dt/t)dν(y).

Multiply by r^{-κ}<=N^2t^{-κ}, integrate over the good pairs with r>=Nε, and use (5.2) with M'=N and t>=r/N>=ε: the contribution of these pairs to W is at most C(N)η_0^{-1}Σ_{i<=N}∫∫_ε^∞|V^{ψ_i^κ}_tν|^2t^{-κ}(dt/t)dν.
Finally the pairs with ε<=r<=Nε contribute at most ε^{-κ}∫_ε^{Nε}Φ(r)dr/r<=C(N)ε^{-κ}∫_0^∞Φω_κ(r/ε)dr/r. Since W<∞, the term W/2 from the bad pairs can be absorbed. QED

---

# 6. The main estimate: removal of the small scales by induction on κ

In this section 1<s<d, 0<κ_1<2, s+κ_1<d, and (P) and (NI) hold; μ is a 1-nice reflectionless measure, R>0, ν=χ_Rμ, m=ν(R^d), and 0<κ<=κ_1. We may assume m>0. H_κ(0+)=∫_0^∞Φ(r)r^{-κ}dr/r=∫∫_0^∞θ_ν(x,r)^2r^{-κ}(dr/r)dν(x)=h_κ(R).

**Lemma 6.1.** *Let 𝔅>0 and A_1>=1 be such that |J^0(κ,ε,R)|<=A_1{(H_κ(ε)𝔅)^{1/2}+𝔅} for all 0<ε<=R. Then, with a constant C_0>=1 depending only on d,s,κ_1,A_1,*

    (6.1)   H_κ(ε) <= C_0{ ε^{-κ}∫_0^∞Φ(r)ω_κ(r/ε)dr/r + 𝔅 }     for 0<ε<=R;

*and if H_κ(0+)<∞, then H_κ(0+)<=C_0𝔅.*
Proof. By 5.4, (3.8) for ρ=ν_ε>=0 and ψ_1^κ,...,ψ_N^κ (the constants C(ψ_i^κ) are bounded for κ in [0,κ_1]), and 4.1(a),
H_κ(ε)<=C{J_κ(ν_ε)+ε^{-κ}∫Φω_κ(r/ε)dr/r}<=C{|J^0|+ε^{-κ}∫Φω_κ(r/ε)dr/r}. Since H_κ(ε)<∞, the term (H_κ(ε)𝔅)^{1/2} is absorbed. This is (6.1).
Let H_κ(0+)<∞. With t=r/ε, ∫_0^∞ε^{-κ}ω_κ(r/ε)dε/ε=r^{-κ}∫_0^∞t^κω_κ(t)dt/t<=(1+1/(2λ))r^{-κ}, because a_κ-κ>=2λ. So the function ε->ε^{-κ}∫Φω_κ(r/ε)dr/r is integrable on (0,∞) with respect to dε/ε, and it tends to 0 along some sequence ε_j->0. Use (6.1) for ε=ε_j. QED

**Lemma 6.2 (finiteness).** *H_κ(0+)<∞ for all κ in (0,κ_1].*
Proof. By 4.1(b) with η=1 the hypothesis of Lemma 6.1 holds for every κ in (0,κ_1] with 𝔅=mR^{-κ} and one constant A_1=A_1(d,s,κ_1). So (6.1) holds for all κ in (0,κ_1] with one constant C_0=C_0(d,s,κ_1) and 𝔅=mR^{-κ}.
*Step 1.* Put γ_0=[4C_0(2+1/(2λ))]^{-1}<=1/8. *If κ in (0,κ_1], 0<γ<=γ_0 and ∫_0^RΦ(r)r^{γ-κ}dr/r<∞, then H_κ(0+)<∞.*
Suppose H_κ(0+)=∞. H_κ is non-increasing and continuous, so there is ε_2 in (0,R] with H_κ(ε)>2C_0mR^{-κ} for 0<ε<=ε_2. For these ε, (6.1) gives H_κ(ε)<=2C_0ε^{-κ}∫_0^∞Φ(r)ω_κ(r/ε)dr/r. Multiply by ε^γ and integrate over (0,ε_2) with respect to dε/ε. With X=∫_0^{ε_2}Φ(r)r^{γ-κ}dr/r<∞ the left side is

    γ^{-1}∫_0^∞Φ(r)r^{-κ}min(r,ε_2)^γdr/r = γ^{-1}[X+ε_2^γH_κ(ε_2)].

On the right side, for r<ε_2: ∫_0^∞ε^{γ-κ}ω_κ(r/ε)dε/ε=r^{γ-κ}[1/(a_κ-κ+γ)+1/(1+κ-γ)]<=r^{γ-κ}[1/(2λ)+2]. For r>=ε_2: ∫_0^{ε_2}ε^{γ-κ}(ε/r)^{a_κ}dε/ε=ε_2^{γ-κ}(ε_2/r)^{a_κ}/(a_κ-κ+γ)<=(1/(2λ))ε_2^γr^{-κ}, because a_κ>κ.
So the right side is at most 2C_0(2+1/(2λ))[X+ε_2^γH_κ(ε_2)]. As γ^{-1}>=4C_0(2+1/(2λ)) and 0<X+ε_2^γH_κ(ε_2)<∞ (note H_κ(ε_2)>0), this is a contradiction.
*Step 2: the induction.* Φ<=m. So the hypothesis of Step 1 holds for κ=min(γ_0/2,κ_1) and γ=γ_0, and H_κ(0+)<∞ for this κ. If H_κ(0+)<∞ for some κ<κ_1, then for κ'=min(κ+γ_0,κ_1) the hypothesis of Step 1 holds with γ=κ'-κ<=γ_0, hence H_{κ'}(0+)<∞. After finitely many steps κ_1 is reached. For κ<κ_1, H_κ(0+)<=H_κ(R)+R^{κ_1-κ}H_{κ_1}(0+)<∞. QED

*Remark.* No a priori information at small scales is used: the induction starts with the trivial bound Φ<=m. The constant C_0 of Lemma 6.2 is uniform as κ->0 because (3.6), 4.1(a), 4.1(b) and 5.4 are.

**Proposition 6.3.** (a) *Let a_*=min(1,mR^{-s}) and p=(2-κ)/(s+1). Then, with C depending only on d,s,κ_1,*

    ∫∫_0^∞θ_ν(x,r)^2r^{-κ}(dr/r)dν(x) <= CmR^{-κ}a_*^p(1+log(1/a_*))^2 <= C'mR^{-κ},     m<=μ(B(0,2R)).

(b) *Suppose that 0<g<s, C_1>=1 and μ(B(0,t))<=C_1t^g for all t>=1. Then for all R>=1 and η in (0,1], with C_κ' depending on d,s,κ_1,κ,g,*

    h_κ(R) <= C_κ'{ η^2h_κ(4R)+C_1^3η^{-2s}R^{3g-2s-κ} }.

Proof. By Lemma 6.2 all the quantities are finite. (a) By 4.1(b) the hypothesis of Lemma 6.1 holds with 𝔅=mR^{-κ}[η^{2-κ}ℓ^2+(mR^{-s})η^{-(s+κ-1)}ℓ]. Take η=a_*^{1/(s+1)}. If mR^{-s}<=1, then η^{2-κ}=a_*^p and (mR^{-s})η^{-(s+κ-1)}=a_*^{1-(s+κ-1)/(s+1)}=a_*^p. If mR^{-s}>1, then η=1 and mR^{-s}<=2^s.
(b) By 4.1(c) the hypothesis of Lemma 6.1 holds with 𝔅 equal to the bracket and A_1=C_κ. QED

---

# 7. Proof of Theorems 1 and 2

Let μ be a non-zero nice reflectionless measure; after multiplication by a constant it is 1-nice. Choose R_0>0 with μ(B(0,R_0))>0. For R>=R_0 and ν=χ_Rμ: if x in B(0,R_0) and 2R_0<=r<=4R_0, then B(x,r) contains B(0,R_0), where χ_R=1; so θ_ν(x,r)>=(4R_0)^{-s}μ(B(0,R_0)). Therefore

    (7.1)   h_κ(R)=∫∫_0^∞θ_ν(x,r)^2r^{-κ}(dr/r)dν(x) >= c(μ,R_0,s,κ) > 0     for all R>=R_0.

**7.1. Theorem 1.** Let d>=3, 1<s<4/3. Then s<2(2-s), and we can choose κ_1 with s<κ_1<2(2-s)<2. As ⌈s⌉=2<=d-1, we have s+κ_1<4-s<3<=d; (P) holds since s<=3; and s<=s+t/2<2 for 0<=t<=κ_1, so (NI) holds. Since μ is 1-nice, (7.1) and Proposition 6.3(a) with κ=κ_1 give 0<c<=CR^{-κ_1}(2R)^s for all R>=R_0. For R->∞ the right side tends to 0, a contradiction. So μ=0. QED

**7.2. Theorem 2.** Let s in (1,d-1) be not an integer with (P), k=⌈s⌉, and 0<κ<2(k-s). Take κ_1=κ. Then κ_1<2; s<=s+t/2<k for 0<=t<=κ_1, so (NI) holds; and k<=d-1 (as s<d-1), so s+κ_1<2k-s<k+1<=d. So Section 6 applies for every κ<2(k-s).
*(a)* Let s>=4/3. Then 2(k-s)<=s (for k=2 because s>=4/3, for k>=3 because 2(k-s)<2<s). Put g(κ)=(κ+2s)/(s+3-κ). It is increasing in κ, g(κ)<g(2(k-s))=2k/(3s+3-2k), and g(κ)<s for κ<s. Let g<2k/(3s+3-2k) and choose κ<2(k-s) with g<g(κ).
Suppose that μ(B(0,2R_j))<=C_2R_j^g for a sequence R_j->∞. The function m->ma_*^p(1+log(1/a_*))^2, a_*=min(1,mR^{-s}), is increasing up to a constant factor. So by (7.1) and Proposition 6.3(a), 0<c<=CR_j^{-κ}·R_j^g·R_j^{(g-s)p}(1+log R_j)^2 with p=(2-κ)/(s+1) and C independent of j.
The exponent g(1+p)-κ-sp is negative, because (κ+sp)/(1+p)=(κ+2s)/(s+3-κ)=g(κ)>g. This is a contradiction. So liminf_{R->∞}R^{-g}μ(B(0,R))=∞.
*(b)* Let s>=4/3 and 0<g<2k/3. Then g<s (for k=2 because s>=4/3, for k>=3 because 2k/3<=k-1<s). Suppose that R^{-g}μ(B(0,R)) is bounded for R>=1, say by C_1>=1. Choose κ<2(k-s) with 3g<2s+κ, and η in (0,1] with C_κ'η^2<=4^{-s-1}. Iterating Proposition 6.3(b), with e=3g-2s-κ<0,

    h_κ(R) <= 4^{-(s+1)J}h_κ(4^JR)+C_κ'C_1^3η^{-2s}Σ_{0<=j<J}4^{-(s+1)j}(4^jR)^e     for all J>=1, R>=1.

By Proposition 6.3(a), h_κ(4^JR)<=C(4^JR)^{s-κ}, so the first term tends to 0 as J->∞, and h_κ(R)<=C''R^e. For R->∞ this contradicts (7.1). So limsup_{R->∞}R^{-g}μ(B(0,R))=∞.
*(c)* By Proposition 6.3(a), for each κ<2(k-s) and R>0, ∫_0^∞θ_ν(x,r)^2r^{-κ}dr/r<∞ for ν-almost every x. As θ_ν(x,r)<=2^sθ_ν(x,r') for r<=r'<=2r, it follows that θ_ν(x,r)^2r^{-κ}->0, that is ν(B(x,r))=o(r^{s+κ/2}), as r->0. Since ν=μ on B(0,R) and R is arbitrary, and s+κ/2->k as κ->2(k-s), (c) follows. If H^t(E)<∞ for some t<k, then μ(E)=0 by the usual comparison of μ with H^t on sets where the upper t-density of μ vanishes. QED

**7.3. Question 10.4.** For 1<s<4/3 there is no non-zero μ. For s>=4/3, (a) gives an exponent larger than s/2 if and only if 4k>s(3s+3-2k), that is 3s^2+(3-2k)s-4k<0. For k=2 this is s<(1+√97)/6; for k=3, s<(1+√17)/2; for k=4, s<(5+√217)/6; for k>=5 there is no such s in (k-1,k), because at s=k-1 the left side is k^2-5k>=0 and it is increasing in s there. (b) gives an exponent larger than s/2 along a sequence of radii for every s, because 2k/3>s/2.

**7.4. Remark (what was used).** In 7.1 only the upper bound μ(B(0,R))=O(R^s) at infinity enters at the end. In the same way, for every non-integer s with (P), a nice reflectionless measure with μ(B(0,R_j))=o(R_j^κ) for some R_j->∞ and some κ<2(⌈s⌉-s) is zero.

---

# 7B. The endpoint s=4/3 and values beyond it

This section proves Theorem 5. Nothing in the other sections depends on it. B.0–B.3 prove an estimate with respect to 2-planes, uniform up to the critical exponent κ_c=2(2-s), for all 1<s<2; B.4 treats s=4/3, where κ_c=s; B.5 shows that the set of admissible s is open.

**B.0. Notation.** Let d>=3, 1<s<2, κ_c=2(2-s) in (0,2), 0<τ<=1/8 with 2τ<κ_c, κ=κ_c-2τ, σ=s+κ/2=2-τ. For a measure ν let D_ν(x,r)=r^{-2}ν(B(x,r)). As 4-2s=κ_c,

    (B.1)   θ_ν(x,r)^2r^{-κ}=D_ν(x,r)^2r^{2τ}.

Let ν^{x,r}(F)=r^{-2}ν(x+rF). Let 𝓕 be the set of all f in C^2(R^d) with |∂^αf(y)|<=(1+|y|)^{-8} for |α|<=2, and ||T||_*=sup{|∫f dT|: f in 𝓕} for differences T of two measures for which (1+|y|)^{-8} is integrable. N_ν(x,r)=∫(1+|y|)^{-8}dν^{x,r}(y).
L always denotes a 2-dimensional linear subspace, y=(y',y'') in L×L^⊥, H_L=H^2|_L, and H_{L+w} is the measure on the parallel plane L+w. ∂''f is the gradient of f in the variable y''. Put

    δ_ν(x,r)^2 = inf_{L, c>=0} { ||ν^{x,r}-cH_L||_*^2 + N_ν(x,r)∫|y''|^2(1+|y|)^{-10}dν^{x,r}(y) },     W_τ(ν)=∫∫_0^∞δ_ν(x,r)^2r^{2τ}(dr/r)dν(x).

In B.0–B.2 constants C depend only on d (and on the fixed family of test functions below); s enters only through (B.1). A pair (c,L) is called *nearly optimal* for (x,r) if the value of the bracket is at most 2δ_ν(x,r)^2. Elementary facts:
(e1) δ_ν<=CN_ν and N_ν(x,r)<=CΣ_{j>=0}2^{-6j}D_ν(x,2^jr). In particular W_τ(ν)<=C∫∫_0^∞D_ν^2r^{2τ}(dr/r)dν.
(e2) δ_ν(x,λr)<=Cδ_ν(x,r) for 1/2<=λ<=2, because (H_L)^{0,λ}=H_L.
(e3) If (c_i,L_i) is nearly optimal for (x,2^ir), then ||c_iH_{L_i}-c_{i+1}H_{L_{i+1}}||_*<=C[δ_ν(x,2^ir)+δ_ν(x,2^{i+1}r)], by (e2). So ||ν^{x,2^ir}-c_{i'}H_{L_{i'}}||_*<=CΣ_lδ_ν(x,2^lr), the sum over l between i and i'.
(e4) C^{-1}c<=||cH_L||_*<=Cc. So N_ν(x,r)<=C(c+||ν^{x,r}-cH_L||_*) for all c,L, and c<=CN_ν(x,r) if (c,L) is nearly optimal. If c_1,c_2>=c_0>0, then the angle between L_1 and L_2 is at most C(c_0)||c_1H_{L_1}-c_2H_{L_2}||_*: if the norm is small, testing with |y''|^2 times a cut-off (coordinates with respect to L_1) excludes large angles, and y'_jy''_i times a cut-off gives the linear bound.
(e5) The infimum in the definition of δ_ν(x,r) is attained, because only c<=CN_ν(x,r) matters and the set of all L is compact. δ_ν is continuous in (x,r). If 1-nice measures λ_j converge weakly to λ, then δ_{λ_j}->δ_λ locally uniformly in (x,r). (𝓕 is equicontinuous, and for a 1-nice ν, ∫_{|y|>T}(1+|y|)^{-8}dν^{x,r}<=Cr^{s-2}T^{s-8}.)

**B.1. Lemma A.** *Let ν be a finite measure with compact support and ∫∫_0^∞D_ν^2r^{2τ}(dr/r)dν<∞. Then ∫∫_0^∞D_ν(x,r)^2r^{2τ}(dr/r)dν(x)<=(C/τ)W_τ(ν).*
Proof. Let χ_t(v)=(4πt)^{-1}e^{-|v|^2/(4t)}, v in R^d; on a 2-plane this is the heat kernel, so ∫_Lχ_tdH^2=1 and ∫_Lχ_t(y)χ_t(z-y)dH^2(y)=χ_{2t}(z) for z in L. Let X_t(x)=∫χ_t(x-y)dν(y), P(t)=∫X_t^2dν. Then

    P(t)-P(2t)=∫(X_t-X_{2t})(X_t+X_{2t})dν=2∫X_t(X_t-X_{2t})dν-∫(X_t-X_{2t})^2dν <= 2∫X_t(X_t-X_{2t})dν.

In ∫X_t^2dν=∭χ_t(y-x)χ_t(y-z)dν(x)dν(y)dν(z) we take x (not y) as the centre. So ∫X_t(X_t-X_{2t})dν=∫q_t(x)dν(x) with

    q_t(x)=∬k_t(y-x,z-x)dν(y)dν(z),    k_t(y,z)=χ_t(y)[χ_t(y-z)-χ_{2t}(z)].

Let x=0, and let L, c>=0 be arbitrary. For all y,z in R^d
∫_Lk_t(y,z)dH^2(z)=χ_t(y)(e^{-|y''|^2/(4t)}-1)<=0 and ∫_Lk_t(y,z)dH^2(y)=(8πt)^{-1}e^{-|z'|^2/(8t)}(e^{-|z''|^2/(4t)}-e^{-|z''|^2/(8t)})<=0, and both vanish on L.
Hence, with T=ν-cH_L, ν⊗ν=T⊗T+ν⊗cH_L+cH_L⊗ν-cH_L⊗cH_L and ν>=0, we get q_t(0)<=∬k_tdT dT. Since k_t(y,z)=t^{-2}k_1(y/√t,z/√t) and |∂_y^α∂_z^βk_1(y,z)|<=C(1+|y|)^{-8}(1+|z|)^{-8} for |α|,|β|<=2, the right side is at most C||T^{0,√t}||_*^2. Taking the infimum over L and c, q_t(x)<=Cδ_ν(x,√t)^2.
So P(t)-P(2t)<=C∫δ_ν(x,√t)^2dν(x). Multiply by t^τ and integrate with respect to dt/t; ∫_0^∞P(t)t^τdt/t is finite, because X_{r^2}(x)<=CN_ν(x,r) and (e1). The left side becomes (1-2^{-τ})∫_0^∞P(t)t^τdt/t, and D_ν(x,r)<=CX_{r^2}(x). QED

**B.2. Lemma B.** Let ψ_i=ψ_i^{κ_c}=φ_i^{κ_c}Y_i be the functions of 5.2 for κ=κ_c, so that ∫_0^∞φ_i^{κ_c}(t)t dt=0; we take the sets D_j in 5.2 dense in the C^2-norm. Let U_i(x,r)=r^{-2}∫ψ_i((y-x)/r)dν(y).
*There are N and C, depending only on d and the family, such that for 0<τ<=1/8 and every ν as in Lemma A*

    W_τ(ν) <= CΣ_{i<=N}∫∫_0^∞|U_i(x,r)|^2r^{2τ}(dr/r)dν(x).

*Step 1: good pairs.* Write δ=δ_ν and let ⨍ be the mean value with respect to ν. For A_0>=1 call (x,r), x in supp ν, *good* if for all i,j>=0

    (g1) δ(x,2^jr)<=A_02^{j/4}δ(x,r),        (g2) ⨍_{B(x,2^jr)}δ(y,2^{-i}r)^2dν(y)<=A_0^2 2^{j+i/2}δ(x,r)^2.

If (g1) fails, then δ(x,r)^2r^{2τ}<=A_0^{-2}Σ_j2^{-j/2}δ(x,2^jr)^2(2^jr)^{2τ}. If (g2) fails, then δ(x,r)^2r^{2τ}<=A_0^{-2}Σ_{i,j}2^{-j-i/2+2τi}⨍_{B(x,2^jr)}δ(y,2^{-i}r)^2(2^{-i}r)^{2τ}dν(y).
Integrate in r and x, using (5.2) with M'=1 and 2τ<=1/4: the pairs that are not good contribute at most CA_0^{-2}W_τ to W_τ<∞. Fix A_0, depending only on d, so that this is at most W_τ/2. *Claim: there are N>=1, η_0>0 such that for every measure ν with N_ν<∞ and every good pair (x,r)*

    (B.2)   η_0δ(x,r)^2 <= Σ_{i<=N}∫_{1/N}^N{ |U_i(x,tr)|^2+⨍_{B(x,Nr)}|U_i(y,tr)|^2dν(y) }dt/t.

Integrating (B.2) over the good pairs, and using (5.2) again, we get Lemma B.

*Step 2: a sequence of counterexamples.* If the claim is false, then for each k there are a measure and a good pair for which (B.2) fails with N=k, η_0=k^{-4}. By translation, dilation (ν->ν^{x,r}) and multiplication by a constant we get measures ν_k such that (0,1) is good and N_{ν_k}(0,1)=1. Let δ_k=δ_{ν_k}(0,1)>0 and let (c_k,L_k) be nearly optimal for (0,1).
For given φ and given degree the sum of |U|^2 over an orthonormal basis of spherical harmonics is invariant under rotations; so we may rotate and assume that L_k=L does not depend on k. (A rotated U_i is an orthogonal combination of the U_{i'} with the same φ and the same degree; their indices are at most k if k>=k(i). Only this is used below: for each fixed i, for k>=k(i).) By (g1), (e3), (e4), for T=2^j>=1

    (B.3)   ||(ν_k)^{0,T}-c_kH_L||_*<=CT^{1/4}δ_k,    N_{ν_k}(0,T)<=CT^{1/4},    ν_k(B(0,T))<=CT^{9/4}.

Therefore for each fixed i and R'>=1, as k->∞,

    (B.4)   ∫_{1/k}^k|U_i(0,t)|^2dt/t=o(δ_k^2),    ∫_{B(0,R')}∫_{1/k}^k|U_i(y,t)|^2(dt/t)dν_k(y)<=Ck^{9/4-4}δ_k^2=o(δ_k^2),

and by (g2), for all i>=0: (B.5)  ∫_{B(0,R')}δ_{ν_k}(y,2^{-i})^2dν_k(y)<=C_{R'}2^{i/2}δ_k^2.

*Step 3: δ_k->0.* Suppose that δ_k>=c_0>0 for a subsequence. By (B.3) we may assume that ν_k converges weakly to a measure λ, and ∫(1+|y|)^{-8}dλ=1.
λ has no atoms: let λ({p})=a>0, |p|<R'. By (e3), (e4), N_{ν_k}(y,2^{-i})<=C[N_{ν_k}(y,1)+Σ_{l<=i}δ_{ν_k}(y,2^{-l})], so by (B.5) ∫_{B(0,R')}N_{ν_k}(y,2^{-i})dν_k(y)<=C_{R'}2^{i/4}. But for y in B(p,2^{-i}) and large k, N_{ν_k}(y,2^{-i})>=c4^i·a/2, so the integral is at least ca^24^i for large k. This is impossible for large i.
By (B.4), U_i=0 for λ on (supp λ∪{0})×(0,∞), for all i. By 5.1 with σ=2, λ=cH^2|_{L'} with an affine plane L'; and (5.1) for y=0 says that L' is invariant under dilations, so 0 is in L'. Since ν_k->λ weakly with uniformly small tails and 𝓕 is equicontinuous, δ_{ν_k}(0,1)^2<=||ν_k-cH_{L'}||_*^2+∫dist(y,L')^2(1+|y|)^{-10}dν_k->0, a contradiction.

*Step 4: linearization.* So δ_k->0. By (e4) c_k>=c>0. Passing to a subsequence, c_k->c_∞>0 and ν_k->c_∞H_L weakly. Let τ_k=δ_k^{-1}(ν_k-c_kH_L). Then ||τ_k||_*<=2, and we may assume that <τ_k,f>->:<τ_∞,f> for all f in C_c^∞(R^d), hence uniformly on bounded subsets of C^3 with supports in a fixed ball. Moreover

    (B.6)   ∫_{B(0,R')}|y''|^2dν_k<=C_{R'}δ_k^2.

For w in L^⊥ let Ψ_i(w)=∫_Lψ_i(v-w)dH^2(v). By the moment condition Ψ_i(0)=0, so Ψ_i(w)=-m_i.w+O(|w|^2), m_i=∫_L∂''ψ_idH^2, and

    (B.7)   U_i(y,t)=δ_kw_{i,k}(y,t)+c_kΨ_i(y''/t),    w_{i,k}(y,t)=t^{-2}<τ_k,ψ_i((.-y)/t)>.

The functions w_{i,k} and their y-derivatives converge locally uniformly on R^d×(0,∞); let w_i be the limit.
(a) *ν_k{y in B(0,R'): |y''|>=η}=o(δ_k^2) for all η>0.* If w != 0, then Ψ_i(w/t) != 0 for some i,t; otherwise H_{L-w} would satisfy (5.1) for y=0 and would be invariant under dilations. By compactness there is I with Σ_{i<=I}∫_{1/I}^I|Ψ_i(w/t)|^2dt/t>=c(η)>0 for η<=|w|<=R'. By (B.7), Σ_{i<=I}∫_{1/I}^I|U_i(y,t)|^2dt/t>=c' for y in B(0,R'), |y''|>=η and large k. Use (B.4).
(b) *There is a smooth h: L->L^⊥ with ∫_{B(0,R')}|y''/δ_k-h(y')|^2dν_k->0 for all R'.* (Here and in (d) we also use finite linear combinations of functions ψ_i with the same φ_i^{κ_c} and the same degree; (B.4) and (B.7) hold for them.) For a unit vector e in L^⊥ take ψ_i=φ(|u|)u.e/|u|, φ=φ_i^{κ_c}, with ∫_0^∞φdt != 0; such an i exists, since otherwise, by density, ∫φdt=0 whenever ∫φt dt=0. Then ∂''ψ_i(v)=φ(|v|)|v|^{-1}e on L and m_i=2π(∫φdt)e. By (B.7) U_i/δ_k=w_{i,k}-c_km_i.y''/(tδ_k)+O(|y''|^2/δ_k) for 1<=t<=2.
The error has L^2(ν_k)-norm at most Cη on {|y''|<η}, by (B.6), and the set {|y''|>=η} is negligible by (a), since |y''|/δ_k is bounded by R'/δ_k there. By (B.4), and since w_{i,k}(y,t)-w_{i,k}((y',0),t)=O(|y''|), we get ∫_{B(0,R')}∫_1^2|w_i(y',t)-c_∞m_i.y''/(tδ_k)|^2(dt/t)dν_k->0. So ∫_1^2∫_1^2∫_{B(0,R')}|tw_i(y',t)-t'w_i(y',t')|^2dν_k(y)dtdt'->0. The integrand is continuous and does not depend on k, and ν_k->c_∞H_L weakly; so tw_i(y',t)=t'w_i(y',t') for y' in L, t,t' in [1,2]. Put h.e:=tw_i(y',t)/(2πc_∞∫φdt), which is smooth in y'.
(c) *Structure of τ_∞.* Let ζ_0 be a cut-off in y'', ζ_0=1 near 0, and <ϱ,g>=<τ_∞,g(y')ζ_0(y'')> for g in C_c^∞(L). For f in C_c^∞(R^d) the function f-f(y',0)ζ_0-∂''f(y',0).y''ζ_0 vanishes on L and is O(|y''|^2), so by (B.6) its pairing with τ_k is O(δ_k). With (b),

    (B.8)   <τ_∞,f>=<ϱ,f|_L>+c_∞∫_L∂''f.h dH^2.

(d) *ϱ is a constant and h is linear.* Let ψ_i have m_i=0. By (B.4), (B.7), (B.6) and (a), as in (b), ∫_{B(0,R')}∫_{1/R'}^{R'}|w_{i,k}|^2(dt/t)dν_k->0, so w_i=0 on L×(0,∞). In general w_i(y',t)=c_∞m_i.h(y')/t on L×(0,∞). By density this holds for ψ=φ(|u|)Y(u/|u|) with every spherical harmonic Y and every φ in C_c^∞(0,∞) with ∫φt dt=0. In (B.8) use f=ψ((.-y')/t).
- Y=1: ∂''ψ=0 on L, m=0, so <ϱ,φ(|.-y'|/t)>=0. So ϱ*Φ is the same for all radial Φ in C_c^∞(L\{0}) with integral 1; approximating the identity by such Φ we see that ϱ=ϱ*Φ is smooth and equal to its means over circles, hence harmonic. Y=u.e'/|u|, e' in L: again ∂''ψ=0 on L and m=0; so the first Fourier coefficients of ϱ on circles about y' do not depend on the radius, and they tend to 0 with the radius. So ∇ϱ=0 and ϱ=ϱ_0 is a constant.
- Y=u.e/|u|, e in L^⊥: ψ=0 on L. The equation is ∫_0^∞φ(ρ)[M(y',tρ)-h(y').e]dρ=0, where M(y',r) is the mean of h.e over the circle |z'-y'|=r. As this holds whenever ∫φρdρ=0, M(y',r)-h(y').e=C(y')r; h is smooth, so C(y')=0, and h is harmonic.
- Y=(u.e)[(u.e_1)^2-(u.e_2)^2]/|u|^3 and Y=(u.e)(u.e_1)(u.e_2)/|u|^3 with an orthonormal basis e_1,e_2 of L (spherical harmonics of degree 3): ψ=0 on L and m=0. So the second Fourier coefficients of h.e on the circles about y' are of the form C(y')r; for smooth h they are O(r^2), so they vanish. With Δh=0 all second derivatives of h vanish, and h is affine.
- At y=0 (B.4) and (B.7) give w_i(0,t)=0. With Y=u.e/|u| and ∫φ != 0 this is h(0).e=0. So h(y')=Sy' with a linear map S: L->L^⊥.

*Step 5: contradiction.* Let c_k'=c_k+δ_kϱ_0 (>=0 for large k) and L_k'={y'+δ_kSy': y' in L}. We show

    (B.9)   ||ν_k-c_k'H_{L_k'}||_*=o(δ_k),    ∫dist(y,L_k')^2(1+|y|)^{-10}dν_k=o(δ_k^2).

This gives δ_k^2=o(δ_k^2), a contradiction, which proves the claim and Lemma B.
(a) *Tails.* Let T=2^j>=R'. On {T<=|y|<=2T} a function of 𝓕 is, in the variable y/T, at most CT^{-6} in C^2; so by (B.3) sup_{f in 𝓕}|<ν_k-c_kH_L,(1-ζ(./R'))f>|<=CΣ_{T>=R'}T^2·T^{-6}·T^{1/4}δ_k<=CR'^{-3}δ_k, where ζ is a cut-off, ζ=1 on B(0,1).
If T^{1/4}δ_k is smaller than a small constant and (c_T,L_T) is nearly optimal for (0,T), then c_T>=c, N_{ν_k}(0,T)>=c and the angle between L_T and L is at most CT^{1/4}δ_k, by (B.3), (e4). So ∫_{|y|<=2T}dist(y,L_T)^2dν_k<=CT^4δ_{ν_k}(0,T)^2<=CT^{9/2}δ_k^2, and ∫_{T<=|y|<=2T}|y''|^2dν_k<=C(T^{9/2}+T^{1/2+2+9/4})δ_k^2.
The larger T contribute at most C∫_{|y|>=cδ_k^{-4}}(1+|y|)^{-6}dν_k<=Cδ_k^{15} to ∫|y''|^2(1+|y|)^{-8}dν_k. So limsup_kδ_k^{-2}∫_{|y|>R'}|y''|^2(1+|y|)^{-8}dν_k<=CR'^{-3}. With Step 4 (b),(d) this proves the second part of (B.9), since dist(y,L_k')<=|y''-δ_kSy'|.
(b) *First part of (B.9).* By Taylor's formula and (B.8), ||c_k'H_{L_k'}-c_kH_L-δ_kτ_∞||_*=o(δ_k), where for f in 𝓕 (and for the C^2-functions g below) <τ_∞,f> is defined by the formula <τ_∞,f>=ϱ_0∫_Lf dH^2+c_∞∫_L∂''f.Sy'dH^2, which agrees with the limit of <τ_k,f> for f in C_c^∞. So we have to show sup_{f in 𝓕}|<τ_k-τ_∞,f>|->0. By (a) it is enough to consider ζ(./R')f with a fixed R'. Let t=2^{-n} and let f^t be the convolution of ζ(./R')f with an even mollifier at scale t.
For fixed t the functions f^t, f in 𝓕, are bounded in C^3, so <τ_k-τ_∞,f^t>->0 uniformly. g=ζ(./R')f-f^t satisfies |∂^αg|<=C_{R'}t^{2-|α|} for |α|<=2; so |<τ_∞,g>|<=C_{R'}t. It remains to show

    (B.10)   limsup_k sup_{f in 𝓕}|<τ_k,g>| <= C_{R'}t.

(c) *Proof of (B.10).* First, for y in supp ν_k∩B(0,5R') and dyadic ρ in [t,1],

    (B.11)   ||(ν_k-c_kH_L)^{y,ρ}||_* <= C_{R'}{ Σ_{ρ<=2^{-i}<=1}δ_{ν_k}(y,2^{-i})+δ_k+|y''|/ρ }.

Indeed, let (c,L^y) be nearly optimal for (y,1). By (e3) ||(ν_k)^{y,ρ}-cH_{L^y}||_* is at most C times the sum; ||cH_{L^y}-c_kH_L||_*<=2δ_{ν_k}(y,1)+||(ν_k-c_kH_L)^{y,1}||_*+c_k||H_{L-y''}-H_L||_*<=2δ_{ν_k}(y,1)+C_{R'}δ_k+C|y''|; and (H_L)^{y,ρ}=H_{L-y''/ρ}, ||H_{L-y''/ρ}-H_L||_*<=C|y''|/ρ.
Let g=Σ_pχ_pg with a partition of unity, χ_p supported in B(p,t), p in a lattice of mesh ct, |∂^αχ_p|<=Ct^{-|α|}; let g_p=χ_pg, so |∂^αg_p|<=C_{R'}t^{2-|α|}, and let p' be the projection of p to L.
- If |p-p'|>=2t, then |y''|>=t on supp g_p and g_p=0 on L. By Step 4 (a) all these p together contribute at most C_{R'}t^2ν_k{y in B(0,5R'):|y''|>=t}=o(δ_k^2) to <ν_k-c_kH_L,g>.
- Let |p-p'|<2t, so supp g_p is contained in B(p',3t). For y in B(p',8t), |<ν_k-c_kH_L,g_p>|<=C_{R'}t^4||(ν_k-c_kH_L)^{y,t}||_*. There are only finitely many such p with supp g_p != ∅ (t and R' are fixed), and ν_k(B(p',8t))->64πc_∞t^2; so for large k we have ν_k(B(p',8t))>=c_∞t^2 for all of them.
  Take the mean over y in B(p',8t) with respect to ν_k and use (B.11). The sum over all these p is at most C_{R'}c_∞^{-1}t^2∫_{B(0,5R')}{Σ_{i<=n}δ_{ν_k}(y,2^{-i})+δ_k+|y''|/t}dν_k<=C_{R'}t^2(Σ_{i<=n}2^{i/4}+1+t^{-1})δ_k<=C_{R'}tδ_k, by (B.5) and (B.6).

So limsup_ksup_f|<τ_k,g>|<=C_{R'}t. This is (B.10), and Lemma B is proved. QED

**B.3. Lemma C.** *Let 1<s<2. There are τ_0 in (0,1/8] and C, depending only on d and s, such that for every 1-nice reflectionless measure μ, every R>0 and 0<τ<=τ_0: W_τ(χ_Rμ)<=CR^{-κ_c+2τ}μ(B(0,2R)).*
Proof. Let ν=χ_Rμ, m=ν(R^d). For κ=κ_c-2τ condition (NI) holds on [0,κ], since s+κ/2=2-τ; (P) holds, and s+κ_c=4-s<3<=d. So H_κ(0+)<∞ by Lemma 6.2; by (B.1) this is the hypothesis of Lemmas A and B.
The functions φ_i^κ-φ_i^{κ_c} are multiples of φ_0 with coefficients O(τ) for i<=N. So |U_i(x,r)|<=r^{s-2}|V^{ψ_i^κ}_rν(x)|+CτD_ν(x,2r) for i<=N. By Lemma B, (B.1) and Lemma A

    W_τ(ν)<=C𝒬+Cτ^2∫∫_0^∞D_ν^2r^{2τ}(dr/r)dν<=C𝒬+C'τW_τ(ν),    𝒬=Σ_{i<=N}∫∫_0^∞|V^{ψ_i^κ}_rν(x)|^2r^{-κ}(dr/r)dν(x).

Let C'τ_0<=1/2 and τ_0<=κ_c/4; then W_τ(ν)<=2C𝒬 for τ<=τ_0, since W_τ(ν)<∞. We bound 𝒬 with constants that do not depend on τ, applying Sections 3 and 4 with κ_1=κ_c (there (NI) is not used; so λ, a_κ, ω_κ are those for κ_1=κ_c. Lemma 6.2 was used with κ_1=κ, and below Proposition 6.3(a) is used with κ_1=κ'. The number J^0(κ,ε,R) does not depend on the choice of κ_1). By (3.8) and 4.1(a),
Σ_{i<=N}∫∫_0^∞|V^{ψ_i^κ}_rν_ε|^2r^{-κ}(dr/r)ν_εdx<=C{|J^0(κ,ε,R)|+ε^{-κ}∫_0^∞Φ(r)ω_κ(r/ε)dr/r}. As in the proof of Lemma 6.1, H_κ(0+)<∞ implies that the last term tends to 0 along a sequence ε_j->0. By Fatou's lemma (V^ψ_rν_ε->V^ψ_rν locally uniformly, ν_ε->ν weakly) 𝒬<=C liminf_j|J^0(κ,ε_j,R)|.
Fix κ' in (0,κ_c) with κ'>2κ_c-2 (possible since κ_c<2). By the first display in 4.4, the Cauchy–Schwarz inequality and Proposition 6.3(a) with the exponent κ', for all κ<κ_c

    |J^0(κ,ε,R)| <= (C/R)( ∫∫_0^∞θ_ν^2r^{-κ'}(dr/r)dν )^{1/2}( m∫_0^{16R}r^{2-2κ+κ'}L(r)^2dr/r )^{1/2} <= (C/R)(mR^{-κ'})^{1/2}(mR^{2-2κ+κ'})^{1/2}=CmR^{-κ},

because 2-2κ+κ'>=2-2κ_c+κ'>0. QED

Let τ->0. By Fatou's lemma, for every 1<s<2, every 1-nice reflectionless μ and R>0

    (B.12)   ∫∫_0^∞δ_ν(x,r)^2(dr/r)dν(x) <= C(d,s)R^{-2(2-s)}μ(B(0,2R)),    ν=χ_Rμ.

In particular δ_μ(x,r)->0 as r->0 for μ-almost every x: for ν=χ_Rμ this follows from (B.12) and (e2), and for |x|<R the difference of μ^{x,r} and ν^{x,r} is at most C(R-|x|)^{s-8}r^6 in the norm ||.||_* and N_ν(x,r)<=Cr^{s-2}. So at small scales μ is close to multiples of H^2 on 2-planes, in the normalization r^{-2}. This is Theorem 5(b).

**B.4. The case s=4/3.** Let μ be a 1-nice reflectionless measure for s=4/3. Now 2(2-s)=4/3=s, so the right side of (B.12) is at most C. For fixed (x,r), δ_{χ_Rμ}(x,r)->δ_μ(x,r) as R->∞. So ∫∫_0^∞δ_μ(x,r)^2(dr/r)dμ(x)<=C<∞.
*R^{-4/3}μ(B(0,2R))->0 as R->∞.* Otherwise there are c_0>0 and R_j->∞ such that λ_j(F)=R_j^{-4/3}μ(R_jF) satisfies λ_j(B(0,2))>=c_0. The measures λ_j are 1-nice, and a subsequence converges weakly to a nice measure λ != 0. We have δ_{λ_j}(x,r)=R_j^{2/3}δ_μ(R_jx,R_jr), and therefore, for every R'>1,
∫_{B(0,R')}∫_{1/R'}^{R'}δ_{λ_j}(x,r)^2(dr/r)dλ_j(x)=R_j^{4/3-4/3}∫_{B(0,R'R_j)}∫_{R_j/R'}^{R'R_j}δ_μ(x,r)^2(dr/r)dμ(x)->0, as a tail of a convergent integral. Since δ_{λ_j}->δ_λ locally uniformly in (x,r) and δ_λ is continuous, δ_λ(x,r)=0 for all x in supp λ and r>0. The infimum in the definition of δ_λ is attained; so λ^{x,r}=cH_L for some c and L, for all r. So λ is a multiple of H^2 on a plane. It is nice only if it is 0, a contradiction.
So the right side of (B.12) tends to 0 as R->∞, and by Fatou's lemma ∫∫_0^∞δ_μ^2(dr/r)dμ=0. As before, μ is a multiple of H^2 on a plane, and so μ=0. QED

**B.5. The set of admissible s is open.** *Let 𝒮_d be the set of all s in (0,d) such that every nice reflectionless measure for the s-Riesz transform in R^d is zero. Then 𝒮_d is open.*
Proof. Let s_n->s in (0,d) and suppose that s_n is not in 𝒮_d. After multiplication by a constant, translation and dilation there are measures ν_n, reflectionless for the s_n-Riesz transform, with ν_n(B(x,r))<=r^{s_n} for all balls and ν_n(B(0,1))>=1/2. Let ν be a weak limit of a subsequence. Then ν(B(x,r))<=r^s and ν(closed B(0,1))>=1/2.
The proofs of [JN18, Lemmas 8.2 and 8.4], with K_{s_n} in place of K, show that ν is reflectionless for the s-Riesz transform. The following uniform facts are used: K_{s_n,δ}->K_{s,δ} locally uniformly for each δ>0; ∬_{|x-y|<δ, x in B(0,T)}|x-y|^{1-s_n}dν_ndν_n<=C_Tδ; ∫_{|x|>T}|x|^{-s_n-1}dν_n<=C/T; |K_{s_n}(x-y)-K_{s_n}(x)|<=C|y||x|^{-s_n-1} for |x|>=2|y|; and sup_nν_n(B(0,T))<∞. The first two give the convergence of the truncated and the untruncated forms (Lemma 8.2), the others the control at infinity (Lemma 8.4). So s is not in 𝒮_d. QED

**B.6. Proof of Theorem 5(a).** (1,4/3) is contained in 𝒮_d by Theorem 1, 4/3 is in 𝒮_d by B.4, and 𝒮_d is open by B.5. So (1,4/3+η_d) is contained in 𝒮_d for some η_d in (0,2/3). The proof of Theorem 3 in Section 8 uses Theorem 1 only for the given s, and s<2<=d-1; so it applies to these s. QED

*Remarks.* 1. The proofs of Lemmas A–C work for k-planes with k=⌈s⌉ instead of 2-planes, for all non-integer s in (1,d-1) with (P): one uses r^{-k}ν(x+r.), the heat kernel (4πt)^{-k/2}e^{-|v|^2/(4t)}, and larger powers of 1+|y|. This is not needed here and not written out. Since 2(k-s)>=s only for s<=2k/3, the argument of B.4 applies only to k=2, s=4/3.
2. Let s_0(d)>4/3 be the supremum of all s_1 with (1,s_1) contained in 𝒮_d. If s_0(d)<2, then, as 𝒮_d is open, there is a non-zero nice reflectionless measure for s=s_0(d).

---

# 8. Proof of Theorem 3 (maximum principle)

This is the compactness argument of Eiderman and Nazarov [EN18, proof of Theorem 2.3], with Theorem 1 in place of the theorem of Prat and Tolsa. We check each step for 1<s<4/3, d>=3 (so s<2<=d-1). For a finite measure μ let Θ_μ=sup_{x,r}θ_μ(x,r).

**8.1. A Cotlar type inequality.** *Let 0<s<d, s>1, and let μ=ρdx, ρ>=0 continuous with compact support, ρ != 0. Then sup_{R^d}|R^sμ|<=sup_{supp μ}|R^sμ|+CΘ_μ, C=C(d,s).*
Proof (as in [JN18, Lemma 7.1]). By continuity it suffices to take x outside supp μ. Let δ=dist(x,supp μ)>0 and B_j=B(x,4^jδ), j>=0; then μ(B_0)=0<μ(B_1). Since μ(B_j)<=Θ_μ(4^jδ)^s, there is a least j>=1 with μ(B_{j+1})<4^{s+1}μ(B_j). Let r=4^jδ.
For 1<=i<j, μ(B_i)<=4^{-(s+1)(j-i)}μ(B_j). With K_r as in 4.1 (K_r(v)=v/max(|v|,r)^{s+1}) and R^s_rμ(z)=∫K_r(z-y)dμ(y) (the sign convention does not matter here):
|R^sμ(x)-R^s_rμ(x)|<=2∫_{δ<=|x-y|<r}|x-y|^{-s}dμ(y)<=2Σ_{1<=i<=j}μ(B_i)(4^{i-1}δ)^{-s}<=CΣ_{i<=j}4^{-(j-i)}μ(B_j)r^{-s}<=CΘ_μ.
Let ψ be a cut-off, ψ=1 on B(x,r), ψ=0 off B(x,2r), 0<=ψ<=1, ||ψ||_{Lip}<=1/r. For z in B(x,2r), |R^s_rμ(z)-R^s_rμ(x)|<=CΘ_μ, since |∇K_r(u)|<=C max(|u|,r)^{-s-1}. And, as K_s-K_r is odd, bounded by 2|u|^{-s} and vanishes for |u|>=r,
|∫ψ(R^sμ-R^s_rμ)dμ|=(1/2)|∬(K_s-K_r)(z-y)(ψ(z)-ψ(y))dμ(z)dμ(y)|<=(C/r)∫_{B(x,3r)}∫_{|z-y|<r}|z-y|^{1-s}dμ(y)dμ(z)<=CΘ_μμ(B(x,3r)),
and μ(B(x,3r))<=μ(B_{j+1})<4^{s+1}μ(B(x,r))<=4^{s+1}∫ψdμ.
So |R^s_rμ(x)|∫ψdμ<=|∫ψR^sμdμ|+CΘ_μ∫ψdμ<=(sup_{supp μ}|R^sμ|+CΘ_μ)∫ψdμ, and ∫ψdμ>=μ(B_j)>0. QED

**8.2. The contradiction.** Suppose that Theorem 3 fails for some d>=3, s in (1,4/3). By scaling there are μ_n=ρ_ndx, ρ_n>=0 continuous with compact support, sup_{R^d}|R^sμ_n|=1, sup_{supp μ_n}|R^sμ_n|<=1/n.
(i) Θ_{μ_n}<=C. By [EN18, Lemma 2.2] (valid for 0<s<d-1), r^{d-s-1}μ_n(B)<=C|∫_{∂B}R^sμ_n.n dσ|<=Cr^{d-1} for every ball B of radius r.
(ii) Θ_{μ_n}>=c>0 for n>=2, by 8.1.
(iii) Choose balls with θ_{μ_n}(x_n,r_n)>=c/2 and put ν_n(F)=r_n^{-s}μ_n(x_n+r_nF). Then ν_n is C-nice, ν_n(B(0,1))>=c/2, and R^sν_n(y)=R^sμ_n(x_n+r_ny), so |R^sν_n|<=1/n on supp ν_n. A subsequence converges weakly to a C-nice measure ν with ν(closed B(0,1))>=c/2, so ν != 0.
(iv) ν is reflectionless. We use [JN18, Lemma 8.4]: *if ν_n is a uniformly diffuse sequence with uniformly restricted growth at infinity that converges weakly to ν, γ_n->0, R_n->∞, and |<R(fν_n),1>_{ν_n}|<=γ_n for all f in Lip_0(B(0,R_n)) with ||f||_{Lip}<1 and ∫f dν_n=0, then <R(fν),1>_ν=0 for all f in Lip_0(R^d) with ||f||_{Lip}<1 and ∫f dν=0.*
Sequences of C-nice measures are uniformly diffuse with uniformly restricted growth [JN18, Section 8]. As ν_n has a bounded density with compact support, all integrals converge absolutely and <R(fν_n),1>_{ν_n}=-∫f R^sν_n dν_n, which is at most (1/n)||f||_∞ν_n(B(0,R_n))<=CR_n^{s+1}/n. With R_n=n^{1/(2s+2)} the hypothesis holds. By homogeneity in f, ν is reflectionless.
So ν is a non-zero nice reflectionless measure, in contradiction to Theorem 1. QED

*Remark.* The step that was recorded as "not verified for s>=1" on sheet N047 is (iv). It only uses that the measures ν_n are uniformly nice. Neither the boundedness of R^s_ν on L^2(ν) nor any other property of s<1 is needed.

---

# 9. How the results bear on the sheets

| Sheet | Question as asked | What is proved here | What stays open |
|---|---|---|---|
| N052(a) | s non-integer, μ reflectionless with μ(B(x,r))<=r^s; is μ=0? | yes for 1<s<4/3 and every d>=3 (Theorem 1); yes for 1<s<4/3+η_d with some η_d>0 (Theorem 5) | the other non-integer s in (4/3,d-1) |
| N052(b), N051 | integer s, AD-regular reflectionless measures flat? | nothing (see 10.3) | everything recorded on the sheets |
| N055 | μ != 0 reflectionless for 1<s<d-1; is μ(B(0,R))>=R^{s/2+ε} for all large R? | yes for 1<s<1.808 (for s<4/3 there is no such μ), 2<s<2.561, and 3<s<3.288 if d<=11 (Theorem 2(a)). Along a sequence of radii: yes for every non-integer s with (P), so for every non-integer s if d<=11, with every exponent below 2⌈s⌉/3 (Theorem 2(b)). Also μ(B(x,r))=o(r^t) for μ-a.e. x and all t<⌈s⌉ (Theorem 2(c)) | all large R for the other non-integer s; integer s; the strong form ε=s/2 |
| N047 | sup_{R^d}|R^sμ|<=C sup_{supp μ}|R^sμ| for ρ>=0 continuous, 1<=s<d-1 | yes for 1<s<4/3, every d>=3 (Theorem 3), and for 1<s<4/3+η_d (Theorem 5) | s=1 and the other s in (4/3,d-1) |

*Remarks.*
1. Theorem 1 holds for every nice reflectionless measure in the sense of [JN19]. In [JN13] and [PT15] reflectionless measures are also assumed to have a bounded operator R^s_μ; such measures are nice if they have no atoms (David), so they are included.
2. For the first open case d=3, 1<s<2 of N052(a) and of N047 the part 1<s<4/3+η_3 is settled.
3. By [JN19, Proposition 3.2], Theorem 1 gives a power Wolff-energy bound (N041) for 1<s<4/3 with some exponent p. This is weaker than the bound with p=2 of `targets/riesz-square-function`.
4. For integer s the argument cannot start: the induction in Lemma 6.2 begins at arbitrarily small κ>0, and at κ=0 the condition (NI) fails, because the flat measure H^s|_L is reflectionless and s-homogeneous about each of its points.

---

# 10. The obstruction for s>4/3

**10.1. Where the method stops.** Proposition 6.3 holds for κ<2(⌈s⌉-s), and Theorem 1 needs κ>s.
- *κ<2.* For κ>=2 the subtraction of w(x) in Q_x no longer makes the Mellin integral converge: the strip s'-1<σ<s' of 3.2 requires κ<2. For κ->2 the argument a_0=(κ/2-1)/2 of the l=0 multiplier tends to a pole of Γ.
- *σ=s+κ/2 an integer k.* Let s<k<s+1 and κ_c=2(k-s), so σ=k at κ=κ_c. On a k-plane L all square functions with the moment condition of 5.2 for κ_c vanish: V^ψ_r(H^k|_L)(x)=r^{k-s}∫_0^∞φ(t)t^{k-1}dt∫_{L∩S}Y=0 for x in L.
  *Proposition 5.4 is false at κ_c, for every choice of N.* Take s in (1,2), k=2, ν=π^{-1}H^2|_{L∩B(0,1)}; then θ_ν<=1. For x in B(0,1/2), r<=1/2: θ_ν(x,r)=r^{2-s}, so θ_ν^2r^{-κ_c}=1 and H_{κ_c}(ε)>=(1/4)log(1/(2ε))->∞. The right side of 5.4 stays bounded: V^ψ_rν vanishes at distance >=Cr from the edge of the disc,
  the edge contributes C∫_0^1r^{4-2s-κ_c}r dr/r<=C, the mollification and the scales r<=Cε contribute at most C (as in Step 1 of 5.4, and since 2d-4>0), and ε^{-κ_c}∫Φω_{κ_c}(r/ε)dr/r<=C, because Φ(r)<=Cr^{4-2s} for r<=1 and a_{κ_c}>κ_c.
  The same example shows that for every fixed N the constant C in 5.4 is at least c_N/|κ-κ_c| for κ close to κ_c (the integral ∫_εr^{κ_c-κ}dr/r gives the factor 1/|κ-κ_c| on the left; on the right V^ψ_rν=O(|κ-κ_c|r^{2-s}) away from the edge).
- For 1<s<2 the only integer in (s,s+1) is 2, and κ_c=2(2-s) is larger than s exactly when s<4/3. This is the range of Theorem 1. At s=4/3 we have κ_c=s; this critical case is treated in Section 7B by estimates that are uniform as κ->κ_c.

**10.2. The smallest missing step.** Suppose that Proposition 6.3(a) were true for some κ>κ_c=2(k-s). Then a nice reflectionless μ could not dominate c'H^k|_{L∩B(x_0,ϱ)} with c'>0, because then θ_{χ_Rμ}(x,r)>=c''r^{k-s} for x in L∩B(x_0,ϱ/2), r<=ϱ/2, and ∫_0r^{2(k-s)-κ}dr/r=∞.
So an extension of Theorem 1 to all s>4/3 by this route must use the reflectionless property in the lower bound (Section 5, where it is not used), to control the scales at which μ looks like a k-plane with small density. The smallest missing lemma is:
*(plane lemma, 4/3<=s<2)* there are κ_1>s, ε_0>0 and C such that for every κ in (0,κ_1], every nice reflectionless μ and 0<ε<=R, the pairs (x,r), r>=ε, for which μ(x+r.)/μ(B(x,r)) is ε_0-close to a multiple of H^2 on a 2-plane contribute to H_κ(ε) at most (1/2)H_κ(ε)+C(ε^{-κ}∫_0^∞Φω_κ(r/ε)dr/r+mR^{-κ}).
For the other good pairs the compactness argument of 5.3 works for every κ in (0,2), uniformly for κ in compact subsets of (0,2) (a limit that is σ-homogeneous about each of its points, σ in (1,3), is an atom or a multiple of H^2 on a 2-plane). With the plane lemma, Sections 6 and 7 give N052(a) for s in [4/3,2). (If d=3 and s>=3/2, then s+κ_1>d is needed, and Theorem 4 has to be used for s'<d+1. For smooth densities this is possible: w is C^1, the multiplier β_l(ξ) grows at most like |ξ|^{s'-d}, and the bounds (4.1) hold for K_{s'}*φ_ε=∇(|.|^{1-s'}*φ_ε)/(1-s').)
*Evidence for it:* a nice measure can look like a 2-plane only over a range of scales that is bounded in terms of its density there. *Evidence against a cheap proof:* the k-planes with s-1<k<s+1 are reflectionless for the s-Riesz transform in the sense of [JN18, Section 4] (diffuse, with restricted growth), although they are not nice; so the lemma must also use niceness.
*Proof.* Let λ=cH^k|_L, s-1<k<s+1; λ is diffuse and has restricted growth. Let f in Lip_0 with ∫f dλ=0, and let h in C_c^∞([0,∞)) be a cut-off with h=1 on [0,1]. For y in L, ψ_{N,y}(x)=h(|x-y|/N) is even about y and K_δ is odd, so ∫K_δ(x-y)ψ_{N,y}(x)dλ(x)=0.
Fix y_0 in L. For y in supp f, |ψ_{N,y}(x)-ψ_{N,y_0}(x)|<=C/N, and this difference vanishes unless N/2<=|x-y_0|<=3N (N large). So |∫K_δ(x-y)ψ_{N,y_0}(x)dλ(x)|<=CN^{-1}N^{-s}N^k->0, and <R_δ(fλ),1>_λ=lim_N<R_δ(fλ),ψ_{N,y_0}>_λ=0 for every δ>0. As λ is diffuse, δ->0 gives <R(fλ),1>_λ=0. QED

**10.3. Integer s.** For integer s=n, N052(b)/N051 asks for the flatness of AD-regular reflectionless measures. By 9, Remark 4, the present argument does not start; the flat measures H^n|_L are exactly the measures for which the leading form vanishes. A positive answer needs a rigidity statement at σ=n (compare the lead of `catalog/recheck/sweep2_B.md`: constancy of the potential on the support).

**10.4. Ideas that were tried and failed.**
- *Mixtures of exponents* J=Σc_jJ_{κ_j}: each form has its own Mellin centre σ_j=s+κ_j/2, and the corresponding weights r^{-κ_j} differ, so the null measures of one form are not controlled by the other at small scales.
- *Negative κ* (exponents s-κ' and s, 0<κ'<2): then (NI) asks for no integer in [s-κ'/2,s], but the scheme only gives ∫∫θ_ν^2r^{κ'}(dr/r)dν<=CmR^{κ'}, which already follows from θ_ν<=1.
- *Adding other zero-sum terms* (v_b(y)-v_b(x))|x-y|^{-(2σ-b)} to Q_x so that 2-planes become null and the form stays positive: a linear program over the multipliers (`lp_flat_null.py`) gave no solution for most κ>κ_c, only near κ_c or with very large coefficients. [numerical, inconclusive]
- *Positive forms that vanish on all 2-planes.* More generally one can look for forms Q'_x>=0 with ∫Q'_xdν=∫Q_xdν which vanish for every 2-plane through x; for the multipliers M_l of Q'_x this means M_l>=0 on the real line and M_l(i(σ-2))=0 for all even l. For d=3 linear programs with general three-point kernels gave no such form (the scripts are not kept); forms that seemed to work violated the second condition for large l. The weaker requirement that Q'_x vanishes only on pairs of points of the plane and is >=0 on pairs (point off the plane, plane) did not help either: the forms found by the program became negative for very large l. [numerical, inconclusive]

**10.5. A sufficient condition (conditional).** Let d>=3, 4/3<=s<3/2, κ_c=2(2-s) and κ in (s,3-s); so κ_c<=s<κ and s'=s+κ<3. For a finite measure ν, x in supp ν and r>0 let D_ν(x,r) be the infimum over c>=0 and affine 2-planes L of sup_f|∫f dλ-c∫_Lf dH^2|, where λ(F)=r^{-s}ν(x+rF) and f runs over the 1-Lipschitz functions supported in B(0,1). Let J^0(κ,ε;ν)=(1/2)∬K_s(a-b).[F(a)-F(b)]dν(a)dν(b), F=K_{s'}*φ_ε*φ_ε*ν, as in 4.2.

(RP) *there is c_0>0 with liminf_{ε->0}J^0(κ,ε;ν) >= c_0∫∫_0^∞D_ν(x,r)^2r^{-κ}(dr/r)dν(x) for all finite ν with compact support, θ_ν<=1 and ∫∫_0^∞θ_ν^2r^{-κ'}(dr/r)dν<∞ for every κ'<κ_c.*

*Proposition 10.1 (conditional).* If (RP) holds for s and some κ in (s,3-s), then every nice reflectionless measure for the s-Riesz transform in R^d is zero.
Proof. Let μ be 1-nice and reflectionless, ν=χ_Rμ. (4.4), (4.5), θ_μ<=1 and (F1) hold for this κ, and as in 4.4 |J^0|<=(C/R)∫dν(x)∫_ε^{16R}θ_ν(x,r)r^{1-κ}L(r)dr/r. Choose κ'<κ_c with κ<1+κ'/2; this is possible because κ<3-s=1+κ_c/2. By the Cauchy–Schwarz inequality and Proposition 6.3(a) for κ',
|J^0|<=(C/R)(CmR^{-κ'})^{1/2}(m∫_0^{16R}r^{2-2κ+κ'}L(r)^2dr/r)^{1/2}<=CmR^{-κ}, uniformly in ε. So (RP) gives ∫∫_0^∞D_ν^2r^{-κ}(dr/r)dν<=CmR^{-κ}<=CR^{s-κ}->0 as R->∞. For fixed (x,r), D_ν(x,r)=D_μ(x,r) if R is large. Hence D_μ(x,r)=0 for μ-almost every x and almost every r>0, and μ=cH^2|_L for some plane L; μ is nice only if c=0. QED

*On (RP).* For a plane, ν=H^2|_L, the integrand of J^0 vanishes identically, because F=0 on L. In R^3 the form J^0 was minimized numerically over non-negative densities, starting from discs, wavy discs, discs of varying density, random densities and crossing discs (`check_regularized_positivity.py`, (s,κ)=(1.4,1.5) and (1.6,1.7)); all values were positive. [numerical]
Lemmas A, B and C of Section 7B give an estimate of this kind for κ<κ_c, uniformly as κ->κ_c. For κ>κ_c the self-energies of planes at scale ε have to cancel exactly, and (RP) is open. By B.5 it would already be useful to prove it for one value of s at a time.

---

# 11. Literature

**Read at the source (arXiv versions):** [JN18] arXiv:1409.8556 (Sections 3–5, 7, 8, in particular (3.16), (3.18), (4.1), Lemmas 5.2, 7.1, 8.4); [JN19] arXiv:1507.08329 (Sections 1–3, 5, 8–10, Question 1.2, Question 10.4, Propositions 3.1–3.3, 10.2, Appendix A); [JN13] arXiv:1309.6661 (introduction, Question 1.2); [EN18] arXiv:1701.04500 (complete); [PT15] arXiv:1502.01483 (introduction); the notes `targets/riesz-square-function/SKETCH.md` and `constructor_A.md`.
**Searched (21 December 2026):** arXiv API: abstracts with "reflectionless" and "Riesz" (4 hits, only the known papers), "reflectionless measures" (8 hits), "Riesz transform" with "maximum principle" (2 hits, unrelated), "Riesz transform" with "cubic" (0 hits); two web searches (reflectionless measures for non-integer s; maximum principle for vector Riesz potentials). All sources, among them V. Ya. Eiderman's abstract of 7 December 2026 (mathnet.ru, present53008) and the survey of Tolsa (2026) quoted on the sheets, describe the cases 1<s<d-1 of N052(a) and of N047 as open.

**Verdicts.**
- Theorem 1 (N052(a), 1<s<4/3): NEW AS FAR AS WE CAN TELL. Known: s in (0,1) [PT15]; s in (d-1,d) [JN19, Proposition 3.3]; AD-regular measures for all non-integer s (Vihtilä 1996, recorded on the sheet).
- Theorem 2 (growth and dimension): NEW AS FAR AS WE CAN TELL. The best previous lower bounds known to us are those of the project. Sheet N055 (`targets/reflectionless-growth`): exponents below min{(s-1)/2,1/s} along a sequence of radii, and below (s-1)/(s+3) (s<=2) for all large R. Worker report `catalog/recheck/sweep2_B.md`, Section 0.3 (Proposition C; not audited), for non-integer s in the range of `targets/riesz-square-function`: exponents below 2s/(s+2) along a sequence of radii, which exceeds s/2 for s<2, and below s/(s+1) for all large R.
  The new exponents 2k/3 (sequence) and 2k/(3s+3-2k) (all large R) are larger in all cases, because k>s. What is new for Question 10.4 itself: the answer for all large R in the three ranges of s, and the answer along a sequence for non-integer s>2.
- Theorem 5 (1<s<4/3+η_d): NEW AS FAR AS WE CAN TELL. That non-existence is an open condition on s follows from the compactness lemmas of [JN18]; the new part is the endpoint s=4/3.
- Theorem 3 (N047, 1<s<4/3): NEW AS FAR AS WE CAN TELL. The argument is Eiderman–Nazarov's; only Theorem 1 is new.
- Theorem 4 (cubic identity): NEW AS FAR AS WE CAN TELL. The case κ=0 is the identity of `targets/riesz-square-function`; for s=d-1, κ=0 it is an integrated form of the Weiss monotonicity formula.

*Credit.* The mechanism "a trilinear identity whose pointwise form is a positive quadratic form about each centre" is the one of the riesz-square-function target, which in turn has the symmetrization of Melnikov–Verdera as its model for s=1. Choosing balls of almost maximal density goes back to Jaye–Nazarov and Jaye–Nazarov–Reguera–Tolsa. The use of a second exponent, the removal of the small scales by an induction on κ and the choice κ>s are new here.

---

# 12. The steps an auditor should attack hardest

1. **4.3, (4.5) and the use of [JN18]**: the regularity of V_δ=R^s_δ(χ_Rμ)-χ_RS_δ uniformly in δ, in particular the part over |y-x|<2ϱ, where the functions S_δ and S_ϱ of [JN18] replace a missing cancellation and the two terms with S_δ(z) cancel. If (4.5) failed, everything would fail.
2. **4.2 (i)**: the Schur test with the exponent a_κ=1+κ/2-2λ>κ. It is essential that the error at the small-scale end decays with an exponent larger than κ; otherwise the induction in Section 6 fails.
3. **Lemma 6.2**: the contradiction from integrating (6.1) against ε^{γ-1}dε; and that C_0 is uniform as κ->0 (so that the first step κ=γ_0/2 is possible).
4. **5.3**: the exclusion of an atom by (iii), and that (NI) is used on the closed interval [0,κ_1].
5. **3.2**: the continuation of (3.3) across Re θ=s'-1 for l=0 (the subtraction of w(x)), and the formula (3.2).
6. **3.3**: positivity of θ_l for l=0, κ near 0 (a_0 near -1/2).
7. **7.1**: κ_1 must satisfy both s<κ_1 and κ_1<2(2-s); (NI) must hold on [0,κ_1].
8. For Theorem 2(b) only: **4.5 (i)** (S_T->0 as T->∞ under slow growth), the use of Hardy's inequalities in 4.5 (ii), and the iteration in 7.2(b).
9. For Theorem 5 only: **Lemma A** (the choice of the centre x in the triple integral and the signs of the two linear terms), and **Lemma B**, Step 5 (c): the uniform convergence of τ_k on 𝓕, where the averages (B.5) over small scales are used. Lemma C needs constants that do not depend on τ.

---

# 13. Numerical checks (evidence only; scripts in `code_A/`)

- `check_multiplier_kappa.py`: for d=3, (s,κ)=(1.2,0.3),(1.2,1.3),(1.5,0.8),(1.5,1.4) and l=0,1,2,3, the form Q_0 of a density h(τ)Y_l, computed directly by one-dimensional integrals, agrees with the spectral formula of Theorem 4(b) with a relative difference about 10^{-4} (discretization error). On a grid 1.02<=s<=3, 0<=κ<2, s+κ<d+1, d in {2,...,40}, l<=7, 10^{-4}<=ξ<=60, arg k_l lies in (0,π).
- `check_radial_positivity.py`: minimization of J_κ(ρ) over non-negative radial densities in R^3, for (s,κ)=(1.2,0.5),(1.2,1.2),(1.5,1.0),(1.5,1.45),(1.8,1.15): all minima are positive, as Theorem 4 predicts.
- `check_positivity_d11.py`: g(11)=0.10480559... in (3.5a); min(θ_l,π-θ_l)>0 on a grid for M,N>2, d<=11; the inequality used for case M,N>2 in 3.4.
- `check_identity_endtoend.py`: for d=3 and ρ=(1-|y|^2)_+, ∫R^sρ.R^{s'}ρ dρ computed from explicit radial potentials agrees with ∫ρ(x)Q_x dx from Theorem 4(b) (sum over l<=40, |ξ|<=128) with a relative difference below 10^{-6}, for (s,κ)=(1.2,1.3),(1.3,0.5),(1.5,1.2),(1.25,1.4).
- `check_linearization.py`: the first-order formula (B.7) (with (B.8)) for a perturbed plane in R^4: (U_i)/δ converges to the predicted value as δ=10^{-2},10^{-3},10^{-4}, for nine test functions.
- `check_lemmaA.py`: the inequality P(t)-P(2t)<=2∫q_tdν for random discrete measures in R^3, the signs of the linear terms, and the identity q_t(0)=∬k_tdTdT+(linear terms), to 8 digits in one example.
- `check_regularized_positivity.py`, `lp_flat_null.py`: experiments for Section 10 (not used in any proof).

---

# 14. Proposed sheet text (LaTeX)

The label must be "claimed, audit pending" until the audit and the blind reconstruction are done.

**14.1. For N052, section "Our progress" (new item) and "What remains".**

```latex
\begin{quote}
\textbf{Claimed, audit pending: part (a) for $1<s<\frac43$ in every dimension $d\ge3$, and for $\frac43\le s<\frac43+\eta_d$ with some
$\eta_d>0$.}
\begin{itemize}
\item[(5)] \emph{Theorem.} Let $d\ge3$ and $1<s<\frac43$. If $\mu$ is a measure on $\R^d$ with $\mu(B(x,r))\le Cr^s$ for all
$x\in\R^d$, $r>0$, that is reflectionless for the $s$-Riesz transform, then $\mu=0$. So the answer to Question~1.2(a) is yes for these $s$. Moreover, for
every $d\ge3$ there is $\eta_d>0$ (from a compactness argument, not explicit) such that this holds for $1<s<\frac43+\eta_d$.
\item[(6)] \emph{Growth and dimension.} Let $s\in[\frac43,d-1)$ be not an integer, with $s\le3$, or $s\ge d-3$, or $d\le11$, and let
$k=\lceil s\rceil$. If $\mu\ne0$ is reflectionless for the $s$-Riesz transform and $\mu(B(x,r))\le Cr^s$, then
$\liminf_{R\to\infty}R^{-g}\mu(B(0,R))=\infty$ for every $g<\frac{2k}{3s+3-2k}$ and
$\limsup_{R\to\infty}R^{-g}\mu(B(0,R))=\infty$ for every $g<\frac{2k}3$ (see problem N055). Moreover $\mu(B(x,r))=o(r^t)$ as $r\to0$ for
$\mu$-almost every $x$ and every $t<k$.
\end{itemize}

\noindent\emph{Proof in brief.}
\begin{itemize}
\item \emph{A cubic identity with two exponents.} Let $K_s(x)=x|x|^{-s-1}$, $0<\kappa<2$, $s'=s+\kappa<d$ and
$\sigma=s+\kappa/2$. For a bounded density $\rho\ge0$ with compact support put $w=(1-s')^{-1}|\cdot|^{1-s'}*\rho$, so that
$\nabla w=K_{s'}*\rho$. Since $(w(y)-w(x))|y-x|^{-s-1}$ is antisymmetric,
\[
\int(K_s*\rho)\cdot(K_{s'}*\rho)\,\rho\,dx=\int Q_x(\rho)\,\rho(x)\,dx,
\]
\[
Q_x(\rho)=\int\bigl[(y-x)\cdot\nabla w(y)-(1-\tfrac\kappa2)(w(y)-w(x))\bigr]\frac{\rho(y)\,dy}{|y-x|^{s+1}} .
\]
For each $x$ the form $Q_x$ is diagonal in the Mellin--spherical coefficients
$\int|y-x|^{-\sigma-i\xi}Y_{lm}\,\rho\,dy$, with multiplier a positive constant times $\xi\operatorname{Im}k_l(\xi)$,
\[
k_l(\xi)=\frac{\Gamma\bigl(\frac{l+\sigma+i\xi}2\bigr)\Gamma\bigl(\frac{l-1+\kappa/2-i\xi}2\bigr)}
{\Gamma\bigl(\frac{l+d-\sigma-i\xi}2\bigr)\Gamma\bigl(\frac{l+d+1-\kappa/2+i\xi}2\bigr)} .
\]
It is positive for all $l$ and $\xi\ne0$ if $s\le3$, or $s+\kappa\ge d-3$, or $d\le11$.
\item \emph{Reflectionless measures.} Let $\mu$ be reflectionless with $\mu(B(x,r))\le r^s$, $\nu=\chi_R\mu$, and
$\Phi(r)=\int(\nu(B(x,r))/r^s)^2d\nu(x)$. By the bounds of Jaye and Nazarov for the regularized transforms of
reflectionless measures \cite[Lemma~7.1]{JN18}, the left side of the identity for $\nu*\varphi_\varepsilon$ is only a
boundary term, bounded by $C\varepsilon^{-\kappa}\int_0^\infty\Phi(r)\omega(r/\varepsilon)\frac{dr}r$ (with
$\omega(t)=\min(t,t^{-a})$, $a>\kappa$) plus $C\bigl(\nu(\R^d)R^{-\kappa}\int_\varepsilon^\infty\Phi(r)r^{-\kappa}\frac{dr}r\bigr)^{1/2}$
plus $C\nu(\R^d)R^{-\kappa}$; sharper forms of the last two terms hold if $\nu(\R^d)$ is much smaller than $R^s$.
\item \emph{A lower bound by compactness.} If $s+t/2$ is not an integer for $0\le t\le\kappa$, the positive forms $Q_x$ control
$\int_\varepsilon^\infty\Phi(r)r^{-\kappa}\frac{dr}r$, up to the first error term. The reason is that a measure for which
the corresponding square functions vanish is $\sigma$-homogeneous about each point of its support, hence a point mass or a multiple of
$\mathcal H^\sigma$ on a $\sigma$-plane.
\item \emph{Induction on $\kappa$.} The two bounds give a two-ended inequality for $\Phi$. By an induction on $\kappa$ in small steps,
starting near $\kappa=0$ with the trivial bound $\Phi\le\nu(\R^d)$, one obtains
\[
\iint_0^\infty\Bigl(\frac{\nu(B(x,r))}{r^s}\Bigr)^2\frac{dr}{r^{1+\kappa}}\,d\nu(x)\le CR^{-\kappa}\mu(B(0,2R))
\]
for all $\kappa<2(\lceil s\rceil-s)$. If $\mu\ne0$, the left side is bounded below as $R\to\infty$. For $1<s<\frac43$ one may take
$\kappa>s$, and then the right side is $O(R^{s-\kappa})\to0$, a contradiction; this gives~(5). With the sharper boundary terms one gets
the exponents of~(6), and the finiteness of the left side gives the last statement of~(6).
\item \emph{The value $s=\frac43$ and beyond.} For $1<s<2$ the constants above can be controlled as $\kappa\to\kappa_c=2(2-s)$, if
$\nu(B(x,r))/r^2$ is replaced by a distance $\delta_\nu(x,r)$ between $r^{-2}\nu(x+r\,\cdot)$ and the multiples of $\mathcal H^2$ on
$2$-planes. The two ingredients are an inequality of the type
$\iint(\nu(B(x,r))/r^2)^2r^{2\tau}\frac{dr}rd\nu\le\frac C\tau\iint\delta_\nu(x,r)^2r^{2\tau}\frac{dr}rd\nu$, proved with the heat
kernel of a plane, and a linearization at planes. This gives $\iint\delta_\nu^2\frac{dr}rd\nu\le CR^{-\kappa_c}\mu(B(0,2R))$. For
$s=\frac43$ we have $\kappa_c=s$, the right side is bounded, and blow-downs show that it tends to $0$; so $\mu$ is a multiple of
$\mathcal H^2$ on a plane, hence $0$. By the compactness lemmas of \cite{JN18} the set of all $s$ for which only the zero measure is
reflectionless is open; so one can go a little beyond $\frac43$.
\end{itemize}

\noindent\emph{Novelty and credit.} As far as we can tell (5) and (6) are new. The trilinear identity for $\kappa=0$ is the
identity of our target \texttt{riesz-square-function}; the second exponent, the induction on $\kappa$ and the choice
$\kappa>s$ are new. The general theory of reflectionless measures is due to Jaye and Nazarov \cite{JN18,JN19}.

\noindent\emph{What remains for (a).} Non-integer $s\in[\frac43+\eta_d,d-1)$. The explicit method stops at $\kappa_c=2(k-s)$ for an integer
$k\in(s,s+1)$, because multiples of $\mathcal H^k$ on $k$-planes are null for the square functions at $\kappa_c$; for
$1<s<2$ this is $\kappa_c=2(2-s)$, and $\kappa_c>s$ exactly when $s<\frac43$. A sufficient missing lemma controls the
scales at which a reflectionless measure looks like a $2$-plane with small density.
\end{quote}
```

**14.2. For N055 (Question 10.4), section "Our progress".**

```latex
\begin{quote}
\textbf{Claimed, audit pending: a positive answer to Question~10.4 for $1<s<\frac{1+\sqrt{97}}6\approx1.808$, for
$2<s<\frac{1+\sqrt{17}}2\approx2.561$, and for $3<s<\frac{5+\sqrt{217}}6\approx3.288$ if $d\le11$; and, along a sequence of radii, for
every non-integer $s$ if $s\le3$, or $s\ge d-3$, or $d\le11$.} For $1<s<\frac43$ there is no non-zero nice reflectionless measure
(problem N052, item~(5)). For the other non-integer $s$ with this restriction and $k=\lceil s\rceil$, item~(6) of problem N052 gives
$\mu(B(0,R))\ge R^g$ for all large $R$ and every $g<\frac{2k}{3s+3-2k}$, which exceeds $\frac s2$ in the ranges above, and
$\limsup_{R\to\infty}R^{-g}\mu(B(0,R))=\infty$ for every $g<\frac{2k}3$, where always $\frac{2k}3>\frac s2$. For $d=3$ and
$\frac43\le s<2$ the two exponents are $\frac4{3s-1}$ and $\frac43$.
(An unaudited project note had the exponents $\frac{2s}{s+2}$ along a sequence and $\frac s{s+1}$ for all large $R$.)
Open: all large $R$ for the other non-integer $s$, integer $s$, and the strong form $\varepsilon=\frac s2$.
\end{quote}
```

**14.3. For N047 (maximum principle), section "Our progress".**

```latex
\begin{quote}
\textbf{Claimed, audit pending: the maximum principle for $1<s<\frac43+\eta_d$ in every dimension $d\ge3$, with some $\eta_d>0$.} There is $C=C(d,s)$
with $\sup_{\R^d}|R^s\mu|\le C\sup_{\operatorname{supp}\mu}|R^s\mu|$ for all $\mu=\rho\,dm_d$, $\rho\ge0$ continuous with compact
support. This follows from the compactness argument of Eiderman and Nazarov \cite[Theorem~2.3]{EN18} with item~(5) of problem
N052 in place of the theorem of Prat and Tolsa; the compactness step is verified for these $s$. The cases $s=1$ and
$s\in[\frac43+\eta_d,d-1)$ remain open.
\end{quote}
```

Bibliography entries needed (data checked on arXiv and on the sheets): \cite{JN18} B. Jaye, F. Nazarov, *Reflectionless measures for Calderón–Zygmund operators I: general theory*, J. Anal. Math. 135 (2018), no. 2, 599–638, arXiv:1409.8556; \cite{JN19} (as on the sheet); \cite{EN18} V. Eiderman, F. Nazarov, *On the maximum principle for the Riesz transform*, Oper. Theory Adv. Appl. 261, Birkhäuser, 2018, 257–266, arXiv:1701.04500.

---

# 15. References

[EN18] V. Eiderman, F. Nazarov, arXiv:1701.04500. [JN13] B. Jaye, F. Nazarov, arXiv:1309.6661. [JN18] B. Jaye, F. Nazarov, *Reflectionless measures for Calderón–Zygmund operators I: general theory*, J. Anal. Math. 135 (2018), 599–638, arXiv:1409.8556 (numbering of the arXiv version). [JN19] B. Jaye, F. Nazarov, *Reflectionless measures for Calderón–Zygmund operators II: Wolff potentials and rectifiability*, J. Eur. Math. Soc. 21 (2019), 549–583, arXiv:1507.08329.
[PT15] L. Prat, X. Tolsa, *Non-existence of reflectionless measures for the s-Riesz transform when 0<s<1*, Ann. Acad. Sci. Fenn. Math. 40 (2015), 957–968, arXiv:1502.01483. [SW71] E. M. Stein, G. Weiss, *Introduction to Fourier analysis on Euclidean spaces*, Princeton, 1971. [Stein70] E. M. Stein, *Singular integrals and differentiability properties of functions*, Princeton, 1970.

---

# Errata after the audit (22 December 2026)

Added by the recorder after two hostile audits and the blind reconstruction. No argument, constant or hypothesis changes. The audited text is everything above this section (md5 5b7bfee3ee863cacacdef634796fd4ee).

1. *Credit, Section 5 and Section 11.* The scheme of 5.3 and 5.4 (scales that are dominated from above or from below are absorbed; the others are treated by a blow-up whose limits are classified) is known for κ=0: B. Jaye, F. Nazarov, *On the boundedness of non-integer dimension Calderón–Zygmund operators with antisymmetric kernels*, arXiv:1604.02014, Sections 4–10; B. Jaye, F. Nazarov, X. Tolsa, *The measures with an associated square function operator bounded in L^2*, Adv. Math. 339 (2018), 60–112, arXiv:1612.04754; compare V. Chousionis, L. Prat, X. Tolsa, *Square functions of fractional homogeneity and Wolff potentials*, Int. Math. Res. Not. IMRN 2016, no. 8, 2295–2319, arXiv:1410.5272. New here are the weight r^{-κ}, the moment condition at the exponent σ=s+κ/2, the uniformity as κ->0, and that only the s-Riesz transform is used.
2. *Sheet texts, Section 14.* The label "claimed, audit pending" is replaced after the checks. The sentence on an unaudited note in 14.2 is deleted, and target names are not used on the sheets. In 14.2 it has to be said that for s<4/3+η_d the statement is empty, because there is no non-zero measure.
3. *Known ranges of N052(a).* s in (0,1) (Prat–Tolsa; there the Riesz transform is assumed to be bounded on L^2(μ)), s in (1,4/3+η_d) (this file), s in (d-1,d) (Jaye–Nazarov).
4. *A shorter proof for s=4/3* is in `blind_reconstruction_A.md`, 10.1–10.2: the bound for the square functions with σ=2 is enough; the distance δ_ν to 2-planes is needed only for Theorem 5(b). The sheet N052 follows it.
5. *A second proof of 3.3 for d<=11, 3<s<d-3* (positivity of the multiplier) is written out in `AUDIT.md`.
