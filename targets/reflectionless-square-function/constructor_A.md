Curated by Paata Ivanisvili

# Reflectionless measures for the s-Riesz transform: N052(a), N055, N047 by a cubic identity with two exponents

Constructor A. Started Monday 21 December 2026, 21:04 PT.

**Status: PARTIAL (complete proofs for the ranges stated).**
Proved: for 1<s<4/3 and every d>=3 the only nice reflectionless measure for the s-Riesz transform in R^d is 0. This answers Question 1.2(a) of Jaye–Nazarov 2019 (N052(a)) for these s, answers Question 10.4 (N055) for them, and gives the
maximum principle of Eiderman–Nazarov (N047) for these s. For other non-integer s a power lower bound for the growth of non-zero reflectionless measures is proved; it answers Question 10.4 also for s in [4/3,8/5), (2,12/5) and (3,16/5) (with a condition on d in the last case).
**Not claimed:** N052(a) for non-integer s in [4/3,d-1); anything for integer s. The precise obstruction is described in Section 10.
**Dependence:** the proofs do not use the results of `targets/riesz-square-function`. The technique is the same (a quadratic form about each point, diagonalized by the Mellin transform and spherical harmonics), but the identity is new.
From the literature we use only the general theory of reflectionless measures in Jaye–Nazarov 2018 (Lemma 7.1, formulas (3.16), (3.18), (4.1), Lemma 5.2, Lemma 8.4), and for N047 two lemmas of Eiderman–Nazarov 2018.

---

# 1. Claims

**Conventions.** d>=2, 0<s<d, K_s(v)=v|v|^{-s-1} for v in R^d\{0}. "Measure" = non-negative Borel measure on R^d, finite on bounded sets. B(x,r) is the open ball. For a measure ν put θ_ν(x,r)=ν(B(x,r))/r^s.
μ is *Λ-nice* if θ_μ(x,r)<=Λ for all x in R^d, r>0; *nice* if it is Λ-nice for some Λ. Lip_0 = Lipschitz functions with compact support.
A nice measure μ is *reflectionless* for the s-Riesz transform if <R(fμ),1>_μ=0 for every f in Lip_0 with ∫f dμ=0, where <R(fμ),φ>_μ=∬K_s(x-y)(1/2)[f(y)φ(x)-φ(y)f(x)]dμ(x)dμ(y) for φ in Lip_0, and
<R(fμ),1>_μ=<R(fμ),ψ>_μ+∫[∫K_s(x-y)f(y)dμ(y)](1-ψ(x))dμ(x) with any ψ in Lip_0 equal to 1 near supp f (this is the definition of [JN19, Section 2.3] and [JN18, Section 4]).

**Theorem 1 (N052(a) for 1<s<4/3).** Let d>=3 and 1<s<4/3. Every nice measure on R^d that is reflectionless for the s-Riesz transform is the zero measure.

**Theorem 2 (growth, N055).** Let d>=3 and let s in (1,d-1) be not an integer. Suppose that s<=3 or s>=d-3. Let ⌈s⌉ be the smallest integer >= s and κ*=min{2, 2(⌈s⌉-s)}. If μ is a non-zero nice reflectionless measure for the s-Riesz transform, then for every κ in (0,κ*)

    liminf_{R->∞} R^{-κ} μ(B(0,R)) > 0.

In particular Question 10.4 of [JN19] (is μ(B(0,R))>=R^{s/2+ε} for large R, with some ε>0?) has a positive answer for s in (1,8/5), for s in (2,12/5), and for s in (3,16/5) if d<=6 (for s in (1,4/3) because there is no such μ).

**Theorem 3 (maximum principle, N047, for 1<s<4/3).** Let d>=3 and 1<s<4/3. There is C=C(d,s) such that for every ρ>=0, continuous with compact support, and μ=ρdx: sup_{R^d}|R^sμ| <= C sup_{supp μ}|R^sμ|.

**Theorem 4 (the cubic identity).** Let 1<s<d, 0<κ<2, s'=s+κ<d, σ=s+κ/2, and let ρ be bounded, real, with compact support, dρ=ρdx. Put w(y)=(1-s')^{-1}∫|y-z|^{1-s'}dρ(z), so ∇w=R^{s'}ρ:=K_{s'}*ρ, and

    Q_x(ρ) = ∫ [ (y-x).∇w(y) - (1-κ/2)(w(y)-w(x)) ] |y-x|^{-s-1} dρ(y).

(a) ∫ R^sρ . R^{s'}ρ dρ = ∫ Q_x(ρ) dρ(x).
(b) Q_x(ρ) = Σ_{l,m} ∫_R β_l(ξ) | ∫|y-x|^{-σ-iξ}Y_{lm}((y-x)/|y-x|)dρ(y) |^2 dξ, where (Y_{lm})_m is an orthonormal basis of the real spherical harmonics of degree l, β_l(ξ)=c(d,s,κ) ξ Im k_l(ξ), c(d,s,κ)=π^{d/2-1}Γ((d+1-s')/2)/(2(s'-1)Γ((s'-1)/2))>0 and
    k_l(ξ)=Γ((l+σ+iξ)/2)Γ((l-1+κ/2-iξ)/2) / [Γ((l+d-σ-iξ)/2)Γ((l+d+1-κ/2+iξ)/2)].
(c) If s<=3 or s+κ>=d-3, then β_l(ξ)>0 for all l>=0 and ξ != 0; so Q_x(ρ)>=0 for every x.

For κ=0 this is the identity of `targets/riesz-square-function`. There the positivity needs a condition on (s,d) for 3<s<d-3; the case κ>0 is easier.

---

# 2. Claim ledger

| Claim | Tag | Uses from the literature |
|---|---|---|
| Theorem 4 | [proved] | Funk–Hecke formula, one classical integral |
| Proposition 4.1 (upper bound for reflectionless measures) | [proved] | [JN18, (3.16), (3.18), (4.1), Lemmas 5.2, 7.1] |
| Proposition 5.1 (comparison) | [proved] | nothing |
| Theorem 1, Theorem 2 | [proved] | the above |
| Theorem 3 | [proved] | Theorem 1, [EN18, Lemma 2.2], a Cotlar type inequality, [JN18, Lemma 8.4] |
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
So f and f_τ=α_t*H are in L^2(R×S) and the form is bounded on L^2. Expand H=Σh_{lm}(τ)Y_{lm}(ω), use the Funk–Hecke formula ∫α(t,ω.ω')Y_{lm}(ω')dω'=α_l(t)Y_{lm}(ω) and Plancherel in τ, with g^(ξ)=∫g(τ)e^{-iξτ}dτ:

    Q_0(ρ) = Σ_{l,m} (1/2π)∫ Re(iξ α^_l(ξ)) |h^_{lm}(ξ)|^2 dξ,     h^_{lm}(ξ)=∫|y|^{-σ-iξ}Y_{lm}(y/|y|)dρ(y).

(The real part may be taken because Q_0 is real.) It remains to prove

    (3.1)   α^_l(ξ) = -(C_1/(s'-1)) k_l(ξ),      C_1=π^{d/2}Γ((d+1-s')/2)/Γ((s'-1)/2).

*The classical integral.* For 0<Re θ<s'-1

    (3.2)   ∫|y-z|^{1-s'}|z|^{θ-d}Y_l(z/|z|)dz = C_1 G_l(θ)|y|^{1-s'+θ}Y_l(y/|y|),
            G_l(θ)=Γ((l+θ)/2)Γ((l+s'-1-θ)/2)/[Γ((l+d-θ)/2)Γ((l+d+1-s'+θ)/2)].

(Composition formula for Riesz potentials acting on |z|^{θ-d}Y_l; see [SW71, Chapter IV, Theorem 4.1] and [Stein70, Chapter III, 3.3]; a short proof is in `targets/riesz-square-function/constructor_A.md`, 4.5: use the Fourier transforms of |x|^{a-d}Y_l three times.)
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

T(a)+T(a+1) is the argument of (a+iη)(a+1+iη), whose imaginary part is η(2a+1)>=0 for a>=-1/2; so the bracket is >=0. If M<=2, then E_l>=A_η(a_l+M+N)-A_η(a_l+N)>0 because A_η is increasing; the case N<=2 is symmetric.
So 0<θ_l<π, and Im k_l(ξ)>0 for ξ>0. M<=2 means s<=3, and N<=2 means s+κ>=d-3. As k_l(-ξ) is the conjugate of k_l(ξ), β_l is even. This proves (c). QED

**3.4. Uniform lower bounds.** Let 0<κ_1<2, s+κ_1<d, and suppose s<=3 or s>=d-3. For every l there is c_l>0, depending only on d,s,κ_1,l, such that

    (3.6)   β_l(ξ) >= c_l min(ξ^2, |ξ|^{-d})     for all ξ in R, κ in (0,κ_1].

Proof. The factor c(d,s,κ) is bounded below. Let b(κ,ξ)=ξIm k_l(ξ)=ξ|k_l(ξ)|sin θ_l for ξ>0, κ in [0,κ_1]; it is continuous and positive there by 3.3 (for κ=0 the arguments of 3.3 also apply). So it is enough to look at ξ->∞ and ξ->0, uniformly in κ.
*ξ->∞.* By Stirling's formula, uniformly in κ in [0,κ_1], |k_l(ξ)|η^{d+1-s'}->1 and θ_l=MN/η+O(η^{-2}). So b(κ,ξ)>=c|ξ|^{s'-d-1}>=c|ξ|^{-d}, as s'>1.
*ξ->0.* Let 0<η<=1. The numbers a_l+M, a_l+N=(l+d-σ)/2, a_l+M+N stay in a compact subset of (0,∞) for κ in [0,κ_1] (σ<=s+κ_1/2<d). So the corresponding Γ-factors and their inverses are bounded; and |Γ(a_l-iη)|>=c because 1/Γ is entire. So |k_l(ξ)|>=c, and it is enough to show sin θ_l>=cη for small η, uniformly in κ.
- l>=1: a_l>=0. Every term of the series for A_η'(u)-A_η'(u+M) is non-negative on [a_l,a_l+N]; the term n=0 gives θ_l>=∫_{a_l}^{a_l+N}η[(u+M)^2-u^2]/[(u^2+η^2)((u+M)^2+η^2)]du>=cη.
- all l: by (3.5) π-θ_l>=E_l, and E_l/η -> Ψ(a_l+2)+Ψ(a_l+M+N)-Ψ(a_l+M)-Ψ(a_l+N) uniformly in κ as η->0 (Ψ=Γ'/Γ; all arguments stay in a compact subset of (0,∞)). As Ψ is strictly increasing on (0,∞), this limit is >=c>0: if M<=2 it is at least Ψ(a_l+M+N)-Ψ(a_l+N), and if N<=2 at least Ψ(a_l+M+N)-Ψ(a_l+M). So π-θ_l>=cη for small η.
- l=0: a_0=-1/2+κ/4 lies in [-1/2,-(2-κ_1)/4], a compact subset of (-1,0), so A_η(a_0)=A_η(a_0+1)-T(a_0)->-π and θ_0->π uniformly in κ. In particular θ_0>=1 for small η.
So sin θ_l>=cη for small η in all cases. This proves (3.6). QED

**3.5. Square functions.** For φ in C_c^∞(0,∞), a spherical harmonic Y of degree l, ψ(u)=φ(|u|)Y(u/|u|), and a measure ν let V^ψ_rν(x)=r^{-s}∫ψ((y-x)/r)dν(y).
*Under the hypotheses of 3.4, if ∫_0^∞φ(t)t^{σ-1}dt=0, then for every x and every bounded ρ with compact support*

    (3.7)   ∫_0^∞ |V^ψ_rρ(x)|^2 r^{-κ} dr/r <= C(ψ) Q_x(ρ),

where C(ψ) depends only on d,s,κ_1,l, the support of φ and sup|φ^{(j)}|, j<=d+2.
Proof. Let x=0. r^{-κ/2}V^ψ_rρ(0)=r^{-σ}∫φ(|y|/r)Y dρ(y) is, as a function of v=log r, the convolution of q(v)=e^{-σv}φ(e^{-v}) with the image N of |y|^{-σ}Y(y/|y|)dρ(y) under y->log|y|. q^(ξ)=∫_0^∞φ(t)t^{σ+iξ}dt/t=:φ~(ξ) satisfies φ~(0)=0 and |φ~(ξ)|^2<=C(ψ)min(ξ^2,|ξ|^{-d}).
By Plancherel the left side is (1/2π)∫|φ~(ξ)|^2|∫|y|^{-σ-iξ}Y dρ|^2dξ, and (3.7) follows from (3.6) and (b). QED

With Theorem 4(a), for ρ>=0: ∬_0^∞|V^ψ_rρ(x)|^2r^{-κ}(dr/r)dρ(x) <= C(ψ)∫R^sρ.R^{s'}ρ dρ.   (3.8)

---

# 4. The upper bound for reflectionless measures

**4.0. Setting.** 1<s<d-1 or, more generally, 1<s<d. 0<κ_1<2 with s+κ_1<d. λ:=(2-κ_1)/8 in (0,1/4), and for 0<κ<=κ_1: a_κ:=1+κ/2-2λ. Then a_κ-κ=1-κ/2-2λ>=(2-κ_1)/2-(2-κ_1)/4=2λ. Let

    ω_κ(t)=t for 0<t<=1,    ω_κ(t)=t^{-a_κ} for t>=1.

C denotes constants that depend only on d,s,κ_1 (and on the fixed cut-offs χ, φ below); they do not depend on κ in (0,κ_1].
Since K_s and the reflectionless property are linear in μ, we may assume in all proofs that μ is 1-nice.
Fix χ in C_c^∞(B(0,2)), 0<=χ<=1, χ=1 on B(0,1), χ_R=χ(./R), and a radial φ>=0 in C_c^∞(B(0,1)), ∫φ=1, φ_ε=ε^{-d}φ(./ε). For a measure μ and R>0 let

    ν=χ_Rμ,   m=ν(R^d)<=μ(B(0,2R)),   ν_ε=ν*φ_ε,   Φ(r)=∫θ_ν(x,r)^2dν(x),   H_κ(ε)=∫_ε^∞Φ(r)r^{-κ}dr/r.

If μ is 1-nice, then θ_ν<=min(1,m r^{-s}), Φ<=m, H_κ(ε)<∞, m<=(2R)^s. J_κ(ρ):=∫R^sρ.R^{s'}ρ dρ, s'=s+κ.

**Proposition 4.1.** Let μ be a 1-nice reflectionless measure, 0<κ<=κ_1, 0<ε<=R. Then

    J_κ(ν_ε) <= C { ε^{-κ}∫_0^∞Φ(r)ω_κ(r/ε)dr/r + ( H_κ(ε) m R^{-κ} )^{1/2} }.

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

**4.3. The second step: the reflectionless property.** *Claim:*

    (4.4)   |J^0| <= C ( H_κ(ε) m R^{-κ} )^{1/2}.

*Proof.* By dominated convergence (|K_δ|<=|K_s|) and the oddness of K_δ, J^0=lim_{δ->0}∫F(x).R^s_δν(x)dν(x) with R^s_δν(x)=∫K_δ(x-y)χ_R(y)dμ(y). Let V_δ(x)=R^s_δν(x)-χ_R(x)S_δ(x). By (F3) for the components of χ_R^2F in Lip_0, ∫F.χ_RS_δdν=∫χ_R^2F.S_δdμ->0. So

    J^0=lim_{δ->0}∫F.V_δdν=lim_{δ->0}(1/2)∬K^{εε}(x-z).[V_δ(x)-V_δ(z)]dν(x)dν(z),    K^{εε}=K_{s'}*φ_ε*φ_ε (odd).

*Let x,z in B(0,2R), ϱ=|x-z|>=δ. Then*

    (4.5)   |V_δ(x)-V_δ(z)| <= C(ϱ/R)L(ϱ),    L(ϱ)=1+log^+(R/ϱ).

Indeed, by (F2), V_δ(x)-V_δ(z)=∫[K_δ(x-y)-K_δ(z-y)](χ_R(y)-χ_R(x))dμ(y)-(χ_R(x)-χ_R(z))S_δ(z). The last term is <=Cϱ/R by (F1). In the integral:
- over |y-x|>=2ϱ it is at most C∫_{|y-x|>=2ϱ}ϱ|x-y|^{-s-1}min(1,|x-y|/R)dμ(y)<=C(ϱ/R)L(ϱ);
- over |y-x|<2ϱ the part with K_δ(x-y) is at most (C/R)∫_{|y-x|<2ϱ}|x-y|^{1-s}dμ(y)<=Cϱ/R;
- over |y-x|<2ϱ, K_δ(z-y)(χ_R(y)-χ_R(x))=K_δ(z-y)(χ_R(y)-χ_R(z))+K_δ(z-y)(χ_R(z)-χ_R(x)). The first part is treated as before (|y-z|<3ϱ). In the second part |χ_R(z)-χ_R(x)|<=Cϱ/R, and
  ∫_{|y-x|<2ϱ}K_δ(z-y)dμ(y)=∫[K_δ-K_ϱ](z-y)dμ(y)+∫_{|y-x|<2ϱ}K_ϱ(z-y)dμ(y), because K_δ-K_ϱ vanishes outside B(0,ϱ) and B(z,ϱ) is contained in {|y-x|<2ϱ}. The first integral is S_δ(z)-S_ϱ(z)=O(1) by (F2), (F1); the second is at most ϱ^{-s}μ(B(x,2ϱ))<=C.
This proves (4.5). The pairs with |x-z|<δ contribute nothing in the limit: |V_δ|<=C(1+log^+(R/δ)) on B(0,2R), |K^{εε}|<=Cε^{-s'}, and (ν×ν){|x-z|<δ}<=mδ^s. By (4.1) and (4.5), and since |x-z|<4R on supp ν×supp ν,

    |J^0| <= (C/R)∬(ε+|x-z|)^{-s'}|x-z|L(|x-z|)dν(x)dν(z) <= (C/R)∫dν(x)∫_ε^{16R}θ_ν(x,r)r^{1-κ}L(r)dr/r.

By the Cauchy–Schwarz inequality this is at most (C/R)H_κ(ε)^{1/2}(m∫_0^{16R}r^{2-κ}L(r)^2dr/r)^{1/2}<=CH_κ(ε)^{1/2}(mR^{-κ})^{1/2}, because 2-κ>=2-κ_1>0. QED (4.4)

(4.3) and (4.4) prove Proposition 4.1.

---

<!-- END-MARKER -->
