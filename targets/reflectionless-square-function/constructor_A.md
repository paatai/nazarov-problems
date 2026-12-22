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
*ξ->0.* All Γ-factors of k_l, except possibly Γ(a_l-iη), have arguments in a compact subset of (0,∞) as η->0 (a_l+N>=(d-s-κ/2)/2>0), so they and their inverses are bounded and |Γ(a_l-iη)|>=c. By (3.4),(3.5):
- l>=2: a_l>=1/2 and θ_l/η->Ψ(a_l+M)+Ψ(a_l+N)-Ψ(a_l)-Ψ(a_l+M+N)=∫_{a_l}^{a_l+N}[Ψ'(u)-Ψ'(u+M)]du>=c>0 uniformly in κ (Ψ=Γ'/Γ, Ψ'>0 is decreasing). So b>=cη^2.
- l=1: a_1=κ/4 in [0,κ_1/4]; the integral formula for θ_1 gives θ_1>=c∫_{κ/4}^{κ/4+c'}η/(u^2+η^2)du-Cη>=c''η for small η, uniformly (the first integral is >=c'η/((κ_1/4+c')^2+1), and the terms with n>=1 are controlled as for l>=2; more simply, θ_1>=∫_{a_1}^{a_1+N}[η/(u^2+η^2)-η/((u+M)^2+η^2)]du>=c''η because every term n of the series is non-negative). Also π-θ_1>=E_1>=c''η, since E_1/η tends to Ψ(a_1+2)+Ψ(a_1+M+N)-Ψ(a_1+M)-Ψ(a_1+N)>=c>0 uniformly. So sin θ_1>=cη and b>=cη^2.
- l=0: a_0=-1/2+κ/4 in [-1/2,-(2-κ_1)/4]; here θ_0->π, π-θ_0>=E_0>=cη as before, and θ_0>=1 for small η. So b>=cη^2.
This proves (3.6). QED

**3.5. Square functions.** For φ in C_c^∞(0,∞), a spherical harmonic Y of degree l, ψ(u)=φ(|u|)Y(u/|u|), and a measure ν let V^ψ_rν(x)=r^{-s}∫ψ((y-x)/r)dν(y).
*Under the hypotheses of 3.4, if ∫_0^∞φ(t)t^{σ-1}dt=0, then for every x and every bounded ρ with compact support*

    (3.7)   ∫_0^∞ |V^ψ_rρ(x)|^2 r^{-κ} dr/r <= C(ψ) Q_x(ρ),

where C(ψ) depends only on d,s,κ_1,l, the support of φ and sup|φ^{(j)}|, j<=d+2.
Proof. Let x=0. r^{-κ/2}V^ψ_rρ(0)=r^{-σ}∫φ(|y|/r)Y dρ(y) is, as a function of v=log r, the convolution of q(v)=e^{-σv}φ(e^{-v}) with the image N of |y|^{-σ}Y(y/|y|)dρ(y) under y->log|y|. q^(ξ)=∫_0^∞φ(t)t^{σ+iξ}dt/t=:φ~(ξ) satisfies φ~(0)=0 and |φ~(ξ)|^2<=C(ψ)min(ξ^2,|ξ|^{-d}).
By Plancherel the left side is (1/2π)∫|φ~(ξ)|^2|∫|y|^{-σ-iξ}Y dρ|^2dξ, and (3.7) follows from (3.6) and (b). QED

With Theorem 4(a), for ρ>=0: ∬_0^∞|V^ψ_rρ(x)|^2r^{-κ}(dr/r)dρ(x) <= C(ψ)∫R^sρ.R^{s'}ρ dρ.   (3.8)

---

<!-- END-MARKER -->
