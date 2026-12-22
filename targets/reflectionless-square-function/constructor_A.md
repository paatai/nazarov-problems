Curated by Paata Ivanisvili

# Reflectionless measures for the s-Riesz transform: N052(a), N055, N047 by a cubic identity with two exponents

Constructor A. Started Monday 21 December 2026, 21:04 PT.

**Status: PARTIAL (complete proofs for the ranges stated).**
Proved: for 1<s<4/3 and every d>=3 the only nice reflectionless measure for the s-Riesz transform in R^d is 0. This answers Question 1.2(a) of Jaye–Nazarov 2019 (N052(a)) for these s, answers Question 10.4 (N055) for them, and gives the
maximum principle of Eiderman–Nazarov (N047) for these s. For other non-integer s in (1,d-1) with s<=3, or s>=d-3, or d<=11, a power lower bound for the growth of non-zero reflectionless measures is proved; it answers Question 10.4 also for s in [4/3,8/5), (2,12/5) and (3,16/5) (d<=11 in the last case).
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

**Theorem 2 (growth, N055).** Let d>=3 and let s in (1,d-1) be not an integer. Suppose that (P): s<=3, or s>=d-3, or d<=11 (so there is no restriction on s if d<=11). Let ⌈s⌉ be the smallest integer >= s and κ*=min{2, 2(⌈s⌉-s)}. If μ is a non-zero nice reflectionless measure for the s-Riesz transform, then for every κ in (0,κ*)

    liminf_{R->∞} R^{-κ} μ(B(0,R)) > 0.

In particular Question 10.4 of [JN19] (is μ(B(0,R))>=R^{s/2+ε} for large R, with some ε>0?) has a positive answer for s in (1,8/5), for s in (2,12/5), and for s in (3,16/5) if d<=11 (for s in (1,4/3) because there is no such μ).

**Theorem 3 (maximum principle, N047, for 1<s<4/3).** Let d>=3 and 1<s<4/3. There is C=C(d,s) such that for every ρ>=0, continuous with compact support, and μ=ρdx: sup_{R^d}|R^sμ| <= C sup_{supp μ}|R^sμ|.

**Theorem 4 (the cubic identity).** Let 1<s<d, 0<κ<2, s'=s+κ<d, σ=s+κ/2, and let ρ be bounded, real, with compact support, dρ=ρdx. Put w(y)=(1-s')^{-1}∫|y-z|^{1-s'}dρ(z), so ∇w=R^{s'}ρ:=K_{s'}*ρ, and

    Q_x(ρ) = ∫ [ (y-x).∇w(y) - (1-κ/2)(w(y)-w(x)) ] |y-x|^{-s-1} dρ(y).

(a) ∫ R^sρ . R^{s'}ρ dρ = ∫ Q_x(ρ) dρ(x).
(b) Q_x(ρ) = Σ_{l,m} ∫_R β_l(ξ) | ∫|y-x|^{-σ-iξ}Y_{lm}((y-x)/|y-x|)dρ(y) |^2 dξ, where (Y_{lm})_m is an orthonormal basis of the real spherical harmonics of degree l, β_l(ξ)=c(d,s,κ) ξ Im k_l(ξ), c(d,s,κ)=π^{d/2-1}Γ((d+1-s')/2)/(2(s'-1)Γ((s'-1)/2))>0 and
    k_l(ξ)=Γ((l+σ+iξ)/2)Γ((l-1+κ/2-iξ)/2) / [Γ((l+d-σ-iξ)/2)Γ((l+d+1-κ/2+iξ)/2)].
(c) If s<=3, or s+κ>=d-3, or d<=11, then β_l(ξ)>0 for all l>=0 and ξ != 0; so Q_x(ρ)>=0 for every x.

For κ=0 this is the identity of `targets/riesz-square-function`. There the positivity for 3<s<d-3 needs a condition on (s,d), which holds for all s if d<=11.

---

# 2. Claim ledger

| Claim | Tag | Uses from the literature |
|---|---|---|
| Theorem 4 | [proved] | Funk–Hecke formula, one classical integral |
| Proposition 4.1 (upper bound for reflectionless measures) | [proved] | [JN18, (3.16), (3.18), (4.1), Lemmas 5.2, 7.1] |
| Proposition 5.4 (lower bound by compactness) | [proved] | nothing |
| Proposition 6.1 (main estimate) | [proved] | the above |
| Theorem 1, Theorem 2 | [proved] | Proposition 6.1 |
| Theorem 3 | [proved] | Theorem 1, [EN18, Lemma 2.2], a Cotlar type inequality, [JN18, Lemma 8.4] |
| Proposition 5.4 fails at κ_c=2(k-s) for an integer k in (s,s+1) (10.1); k-planes are reflectionless in the sense of [JN18] (10.2) | [proved] | [JN18, Section 4] (definition) |
| The plane lemma (10.2), hence N052(a) for s in [4/3,2) | [conditional on the plane lemma, which is open] | – |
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

**3.5. Square functions.** For φ in C_c^∞(0,∞), a spherical harmonic Y of degree l, ψ(u)=φ(|u|)Y(u/|u|), and a measure ν let V^ψ_rν(x)=r^{-s}∫ψ((y-x)/r)dν(y).
*Under the hypotheses of 3.4, if ∫_0^∞φ(t)t^{σ-1}dt=0, then for every x and every bounded ρ with compact support*

    (3.7)   ∫_0^∞ |V^ψ_rρ(x)|^2 r^{-κ} dr/r <= C(ψ) Q_x(ρ),

where C(ψ) depends only on d,s,κ_1,l, the support of φ and sup|φ^{(j)}|, j<=d+2.
Proof. Let x=0. r^{-κ/2}V^ψ_rρ(0)=r^{-σ}∫φ(|y|/r)Y dρ(y) is, as a function of v=log r, the convolution of q(v)=e^{-σv}φ(e^{-v}) with the image N of |y|^{-σ}Y(y/|y|)dρ(y) under y->log|y|. q^(ξ)=∫_0^∞φ(t)t^{σ+iξ}dt/t=:φ~(ξ) satisfies φ~(0)=0 and |φ~(ξ)|^2<=C(ψ)min(ξ^2,|ξ|^{-d}).
By Plancherel the left side is (1/2π)∫|φ~(ξ)|^2|∫|y|^{-σ-iξ}Y dρ|^2dξ, and (3.7) follows from (3.6) and (b). QED

With Theorem 4(a), for ρ>=0: ∬_0^∞|V^ψ_rρ(x)|^2r^{-κ}(dr/r)dρ(x) <= C(ψ)∫R^sρ.R^{s'}ρ dρ.   (3.8)

---

# 4. The upper bound for reflectionless measures

**4.0. Setting.** Let 1<s<d and 0<κ_1<2 with s+κ_1<d. λ:=(2-κ_1)/8 in (0,1/4), and for 0<κ<=κ_1: a_κ:=1+κ/2-2λ. Then a_κ-κ=1-κ/2-2λ>=(2-κ_1)/2-(2-κ_1)/4=2λ. Let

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

**Proposition 6.1.** Let 1<s<d, 0<κ_1<2, s+κ_1<d, and assume (P) and (NI). There is C, depending only on d,s,κ_1, such that for every 1-nice reflectionless measure μ and every R>0, with ν=χ_Rμ,

    ∫∫_0^∞ θ_ν(x,r)^2 r^{-κ_1}(dr/r)dν(x) <= C R^{-κ_1}ν(R^d) <= C R^{-κ_1}μ(B(0,2R)).

*Step 1: a two-ended inequality.* Let 0<κ<=κ_1, 0<ε<=R. By 5.4, (3.8) for ρ=ν_ε>=0 and ψ_1^κ,...,ψ_N^κ (the constants C(ψ_i^κ) are bounded for κ in [0,κ_1]), and 4.1,
H_κ(ε)<=C{J_κ(ν_ε)+ε^{-κ}∫Φω_κ(r/ε)dr/r}<=C{ε^{-κ}∫_0^∞Φ(r)ω_κ(r/ε)dr/r+(H_κ(ε)mR^{-κ})^{1/2}}. Since H_κ(ε)<∞, the last term is absorbed: there is C_0=C_0(d,s,κ_1)>=1 with

    (6.1)   H_κ(ε) <= C_0{ ε^{-κ}∫_0^∞Φ(r)ω_κ(r/ε)dr/r + mR^{-κ} }     for all κ in (0,κ_1], 0<ε<=R.

*Step 2: the induction step.* Put γ_0=[4C_0(2+1/(2λ))]^{-1}<=1/8. *If κ in (0,κ_1], 0<γ<=γ_0 and ∫_0^RΦ(r)r^{γ-κ}dr/r<∞, then H_κ(0+)=∫_0^∞Φ(r)r^{-κ}dr/r<=2C_0mR^{-κ}.*
Proof. Suppose H_κ(0+)>2C_0mR^{-κ}. H_κ is non-increasing and continuous, so there is ε_2 in (0,R] with H_κ(ε)>2C_0mR^{-κ} for 0<ε<=ε_2. For these ε, (6.1) gives H_κ(ε)<=2C_0ε^{-κ}∫_0^∞Φ(r)ω_κ(r/ε)dr/r. Multiply by ε^γ and integrate over (0,ε_2) with respect to dε/ε. With X=∫_0^{ε_2}Φ(r)r^{γ-κ}dr/r<∞ the left side is

    γ^{-1}∫_0^∞Φ(r)r^{-κ}min(r,ε_2)^γdr/r = γ^{-1}[X+ε_2^γH_κ(ε_2)].

On the right side, for r<ε_2: ∫_0^∞ε^{γ-κ}ω_κ(r/ε)dε/ε=r^{γ-κ}[1/(a_κ-κ+γ)+1/(1+κ-γ)]<=r^{γ-κ}[1/(2λ)+2]. For r>=ε_2: ∫_0^{ε_2}ε^{γ-κ}(ε/r)^{a_κ}dε/ε=ε_2^{γ-κ}(ε_2/r)^{a_κ}/(a_κ-κ+γ)<=(1/(2λ))ε_2^γr^{-κ}, because a_κ>κ.
So the right side is at most 2C_0(2+1/(2λ))[X+ε_2^γH_κ(ε_2)]. As γ^{-1}>=4C_0(2+1/(2λ)) and 0<X+ε_2^γH_κ(ε_2)<∞ (note H_κ(ε_2)>0), this is a contradiction. QED
*Step 3: the induction.* Φ<=m. So the hypothesis of Step 2 holds for κ=γ_0/2 (or κ=κ_1, if κ_1<γ_0/2) and γ=γ_0, and H_κ(0+)<∞ for this κ. If H_κ(0+)<∞ for some κ<κ_1, then for κ'=min(κ+γ_0,κ_1) the hypothesis of Step 2 holds with γ=κ'-κ<=γ_0, hence H_{κ'}(0+)<∞. After finitely many steps κ_1 is reached, and Step 2 gives H_{κ_1}(0+)<=2C_0mR^{-κ_1}. QED

*Remark.* No a priori information at small scales is used: the induction starts with the trivial bound Φ<=m. The constants are uniform as κ->0 because (3.6), 4.1 and 5.4 are.

---

# 7. Proof of Theorems 1 and 2

Let μ be a non-zero nice reflectionless measure; after multiplication by a constant it is 1-nice. Choose R_0>0 with μ(B(0,R_0))>0. For R>=R_0 and ν=χ_Rμ: if x in B(0,R_0) and 2R_0<=r<=4R_0, then B(x,r) contains B(0,R_0), where χ_R=1; so θ_ν(x,r)>=(4R_0)^{-s}μ(B(0,R_0)). Therefore

    (7.1)   ∫∫_0^∞θ_ν(x,r)^2r^{-κ_1}(dr/r)dν(x) >= c(μ,R_0,s,κ_1) > 0     for all R>=R_0.

**7.1. Theorem 2.** Let s in (1,d-1) be not an integer with (P), and 0<κ<κ*=min{2,2(⌈s⌉-s)}. Take κ_1=κ. Then κ_1<2; s<=s+t/2<⌈s⌉ for 0<=t<=κ_1, so (NI) holds; and ⌈s⌉<=d-1 (as s<d-1), so s+κ_1<2⌈s⌉-s<⌈s⌉+1<=d.
By (7.1) and Proposition 6.1, c<=CR^{-κ}μ(B(0,2R)) for R>=R_0. This is Theorem 2.
Question 10.4 asks for an exponent larger than s/2. κ*>s/2 means s<4 and ⌈s⌉-s>s/4, that is s<(4/5)⌈s⌉: s in (1,8/5), (2,12/5), (3,16/5). In the last case s<=3 fails and s>=d-3 means d<=6, so (P) means d<=11 (and d>s+1 gives d>=5).

**7.2. Theorem 1.** Let d>=3, 1<s<4/3. Then s<2(2-s), and we can choose κ_1 with s<κ_1<2(2-s)<2. As in 7.1 (⌈s⌉=2<=d-1), the hypotheses of Proposition 6.1 hold. Since μ is 1-nice, (7.1) and Proposition 6.1 give 0<c<=CR^{-κ_1}(2R)^s for all R>=R_0. For R->∞ the right side tends to 0, a contradiction. So μ=0. QED

**7.3. Remark (what was used).** In 7.2 only the upper bound μ(B(0,R))=O(R^s) at infinity enters at the end: a nice reflectionless measure with μ(B(0,R_j))=o(R_j^κ) for some R_j->∞ and some κ<κ* is zero. For 1<s<4/3 this contains the case κ=s.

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
| N052(a) | s non-integer, μ reflectionless with μ(B(x,r))<=r^s; is μ=0? | yes for 1<s<4/3 and every d>=3 (Theorem 1) | non-integer s in [4/3,d-1) |
| N052(b), N051 | integer s, AD-regular reflectionless measures flat? | nothing (see 10.3) | everything recorded on the sheets |
| N055 | μ != 0 reflectionless for 1<s<d-1; is μ(B(0,R))>=R^{s/2+ε} for large R? | yes for s in (1,4/3) (there is no such μ), and yes for s in [4/3,8/5), (2,12/5), and (3,16/5) with 5<=d<=11 (Theorem 2). For all non-integer s with (P), so for all non-integer s if d<=11: μ(B(0,R))>=cR^κ for every κ<κ*=min{2,2(⌈s⌉-s)} | the other s; the strong form ε=s/2 |
| N047 | sup_{R^d}|R^sμ|<=C sup_{supp μ}|R^sμ| for ρ>=0 continuous, 1<=s<d-1 | yes for 1<s<4/3, every d>=3 (Theorem 3) | s=1 and s in [4/3,d-1) |

*Remarks.*
1. Theorem 1 holds for every nice reflectionless measure in the sense of [JN19]. In [JN13] and [PT15] reflectionless measures are also assumed to have a bounded operator R^s_μ; such measures are nice if they have no atoms (David), so they are included.
2. For the first open case d=3, 1<s<2 of N052(a) and of N047 the part 1<s<4/3 is settled.
3. By [JN19, Proposition 3.2], Theorem 1 gives a power Wolff-energy bound (N041) for 1<s<4/3 with some exponent p. This is weaker than the bound with p=2 of `targets/riesz-square-function`.
4. For integer s the argument cannot start: Step 3 of Section 6 begins at arbitrarily small κ>0, and at κ=0 the condition (NI) fails, because the flat measure H^s|_L is reflectionless and s-homogeneous about each of its points.

---

# 10. The obstruction for 4/3<=s

**10.1. Where the method stops.** Proposition 6.1 holds for κ_1<κ*=min{2,2(⌈s⌉-s)}, and Theorem 1 needs κ_1>s.
- *κ<2.* For κ>=2 the subtraction of w(x) in Q_x no longer makes the Mellin integral converge: the strip s'-1<σ<s' of 3.2 requires κ<2. For κ->2 the argument a_0=(κ/2-1)/2 of the l=0 multiplier tends to a pole of Γ.
- *σ=s+κ/2 an integer k.* Let s<k<s+1 and κ_c=2(k-s), so σ=k at κ=κ_c. On a k-plane L all square functions with the moment condition of 5.2 for κ_c vanish: V^ψ_r(H^k|_L)(x)=r^{k-s}∫_0^∞φ(t)t^{k-1}dt∫_{L∩S}Y=0 for x in L.
  *Proposition 5.4 is false at κ_c, for every choice of N.* Take s in (1,2), k=2, ν=π^{-1}H^2|_{L∩B(0,1)}; then θ_ν<=1. For x in B(0,1/2), r<=1/2: θ_ν(x,r)=r^{2-s}, so θ_ν^2r^{-κ_c}=1 and H_{κ_c}(ε)>=(1/4)log(1/(2ε))->∞. The right side of 5.4 stays bounded: V^ψ_rν vanishes at distance >=Cr from the edge of the disc,
  the edge contributes C∫_0^1r^{4-2s-κ_c}r dr/r<=C, the mollification and the scales r<=Cε contribute at most C (as in Step 1 of 5.4, and since 2d-4>0), and ε^{-κ_c}∫Φω_{κ_c}(r/ε)dr/r<=C, because Φ(r)<=Cr^{4-2s} for r<=1 and a_{κ_c}>κ_c.
  The same example shows that for every fixed N the constant C in 5.4 is at least c_N/|κ-κ_c| for κ close to κ_c (the integral ∫_εr^{κ_c-κ}dr/r gives the factor 1/|κ-κ_c| on the left; on the right V^ψ_rν=O(|κ-κ_c|r^{2-s}) away from the edge).
- For 1<s<2 the only integer in (s,s+1) is 2, and κ_c=2(2-s) is larger than s exactly when s<4/3. This is the range of Theorem 1.

**10.2. The smallest missing step.** Suppose that Proposition 6.1 were true for some κ>κ_c=2(k-s). Then a nice reflectionless μ could not dominate c'H^k|_{L∩B(x_0,ϱ)} with c'>0, because then θ_{χ_Rμ}(x,r)>=c''r^{k-s} for x in L∩B(x_0,ϱ/2), r<=ϱ/2, and ∫_0r^{2(k-s)-κ}dr/r=∞.
So an extension of Theorem 1 to s>=4/3 by this route must use the reflectionless property in the lower bound (Section 5, where it is not used), to control the scales at which μ looks like a k-plane with small density. The smallest missing lemma is:
*(plane lemma, 4/3<=s<2)* there are κ_1>s, ε_0>0 and C such that for every κ in (0,κ_1], every nice reflectionless μ and 0<ε<=R, the pairs (x,r), r>=ε, for which μ(x+r.)/μ(B(x,r)) is ε_0-close to a multiple of H^2 on a 2-plane contribute to H_κ(ε) at most (1/2)H_κ(ε)+C(ε^{-κ}∫_0^∞Φω_κ(r/ε)dr/r+mR^{-κ}).
For the other good pairs the compactness argument of 5.3 works for every κ in (0,2), uniformly for κ in compact subsets of (0,2) (a limit that is σ-homogeneous about each of its points, σ in (1,3), is an atom or a multiple of H^2 on a 2-plane). With the plane lemma, Sections 6 and 7 give N052(a) for s in [4/3,2). (If d=3 and s>=3/2, then s+κ_1>d is needed, and Theorem 4 has to be used for s'<d+1. For smooth densities this is possible: w is C^1, the multiplier β_l(ξ) grows at most like |ξ|^{s'-d}, and the bounds (4.1) hold for K_{s'}*φ_ε=∇(|.|^{1-s'}*φ_ε)/(1-s').)
*Evidence for it:* a nice measure can look like a 2-plane only over a range of scales that is bounded in terms of its density there. *Evidence against a cheap proof:* the k-planes with s-1<k<s+1 are reflectionless for the s-Riesz transform in the sense of [JN18, Section 4] (diffuse, with restricted growth), although they are not nice; so the lemma must also use niceness.
*Proof.* Let λ=cH^k|_L, s-1<k<s+1; λ is diffuse and has restricted growth. Let f in Lip_0 with ∫f dλ=0, and let h in C_c^∞([0,∞)) be a cut-off with h=1 on [0,1]. For y in L, ψ_{N,y}(x)=h(|x-y|/N) is even about y and K_δ is odd, so ∫K_δ(x-y)ψ_{N,y}(x)dλ(x)=0.
Fix y_0 in L. For y in supp f, |ψ_{N,y}(x)-ψ_{N,y_0}(x)|<=C/N, and this difference vanishes unless N/2<=|x-y_0|<=3N (N large). So |∫K_δ(x-y)ψ_{N,y_0}(x)dλ(x)|<=CN^{-1}N^{-s}N^k->0, and <R_δ(fλ),1>_λ=lim_N<R_δ(fλ),ψ_{N,y_0}>_λ=0 for every δ>0. As λ is diffuse, δ->0 gives <R(fλ),1>_λ=0. QED

**10.3. Integer s.** For integer s=n, N052(b)/N051 asks for the flatness of AD-regular reflectionless measures. By 9, Remark 4, the present argument does not start; the flat measures H^n|_L are exactly the measures for which the leading form vanishes. A positive answer needs a rigidity statement at σ=n (compare the lead of `catalog/recheck/sweep2_B.md`: constancy of the potential on the support).

**10.4. Ideas that were tried and failed.**
- *Mixtures of exponents* J=Σc_jJ_{κ_j}: each form has its own Mellin centre σ_j=s+κ_j/2, and the corresponding weights r^{-κ_j} differ, so the null measures of one form are not controlled by the other at small scales.
- *Negative κ* (exponents s-κ' and s, 0<κ'<2): then (NI) asks for no integer in [s-κ'/2,s], but the scheme only gives ∫∫θ_ν^2r^{κ'}(dr/r)dν<=CmR^{κ'}, which already follows from θ_ν<=1.
- *Adding other zero-sum terms* (v_b(y)-v_b(x))|x-y|^{-(2σ-b)} to Q_x so that 2-planes become null and the form stays positive: a linear program over the multipliers (scripts not kept) gave no solution for most κ>κ_c, only near κ_c or with very large coefficients. [numerical, inconclusive]

---

# 11. Literature

**Read at the source (arXiv versions):** [JN18] arXiv:1409.8556 (Sections 3–5, 7, 8, in particular (3.16), (3.18), (4.1), Lemmas 5.2, 7.1, 8.4); [JN19] arXiv:1507.08329 (Sections 1–3, 5, 8–10, Question 1.2, Question 10.4, Propositions 3.1–3.3, 10.2, Appendix A); [JN13] arXiv:1309.6661 (introduction, Question 1.2); [EN18] arXiv:1701.04500 (complete); [PT15] arXiv:1502.01483 (introduction); the notes `targets/riesz-square-function/SKETCH.md` and `constructor_A.md`.
**Searched (21 December 2026):** arXiv API: abstracts with "reflectionless" and "Riesz" (4 hits, only the known papers), "reflectionless measures" (8 hits), "Riesz transform" with "maximum principle" (2 hits, unrelated), "Riesz transform" with "cubic" (0 hits); two web searches (reflectionless measures for non-integer s; maximum principle for vector Riesz potentials). All sources, among them V. Ya. Eiderman's abstract of 7 December 2026 (mathnet.ru, present53008) and the survey of Tolsa (2026) quoted on the sheets, describe the cases 1<s<d-1 of N052(a) and of N047 as open.

**Verdicts.**
- Theorem 1 (N052(a), 1<s<4/3): NEW AS FAR AS WE CAN TELL. Known: s in (0,1) [PT15]; s in (d-1,d) [JN19, Proposition 3.3]; AD-regular measures for all non-integer s (Vihtilä 1996, recorded on the sheet).
- Theorem 2 (growth): NEW AS FAR AS WE CAN TELL. The best previous lower bound known to us is the one of the project (sheet N055), exponent b<(s-1)/(s+3) for all large R; for 1<s<8/5 the new exponent is larger.
- Theorem 3 (N047, 1<s<4/3): NEW AS FAR AS WE CAN TELL. The argument is Eiderman–Nazarov's; only Theorem 1 is new.
- Theorem 4 (cubic identity): NEW AS FAR AS WE CAN TELL. The case κ=0 is the identity of `targets/riesz-square-function`; for s=d-1, κ=0 it is an integrated form of the Weiss monotonicity formula.

*Credit.* The mechanism "a trilinear identity whose pointwise form is a positive quadratic form about each centre" is the one of the riesz-square-function target, which in turn has the symmetrization of Melnikov–Verdera as its model for s=1. Choosing balls of almost maximal density goes back to Jaye–Nazarov and Jaye–Nazarov–Reguera–Tolsa. The use of a second exponent, the removal of the small scales by an induction on κ and the choice κ>s are new here.

---

# 12. The steps an auditor should attack hardest

1. **4.3, (4.5) and the use of [JN18]**: the regularity of V_δ=R^s_δ(χ_Rμ)-χ_RS_δ uniformly in δ, in particular the second bullet over |y-x|<2ϱ, where the bounded functions S_δ of [JN18, Lemma 7.1] replace a missing cancellation. If (4.5) failed, everything would fail.
2. **4.2 (i)**: the Schur test with the exponent a_κ=1+κ/2-2λ>κ. It is essential that the error at the small-scale end decays with an exponent larger than κ; otherwise the induction in Section 6 fails.
3. **6, Step 2**: the contradiction from integrating (6.1) against ε^{γ-1}dε; and that C_0 is uniform as κ->0 (so that the first step κ=γ_0/2 is possible).
4. **5.3**: the exclusion of an atom by (iii), and that (NI) is used on the closed interval [0,κ_1].
5. **3.2**: the continuation of (3.3) across Re θ=s'-1 for l=0 (the subtraction of w(x)), and the formula (3.2).
6. **3.3**: positivity of θ_l for l=0, κ near 0 (a_0 near -1/2).
7. **7.2**: κ_1 must satisfy both s<κ_1 and κ_1<2(2-s); (NI) must hold on [0,κ_1].

---

# 13. Numerical checks (evidence only; scripts in `code_A/`)

- `check_multiplier_kappa.py`: for d=3, (s,κ)=(1.2,0.3),(1.2,1.3),(1.5,0.8),(1.5,1.4) and l=0,1,2,3, the form Q_0 of a density h(τ)Y_l, computed directly by one-dimensional integrals, agrees with the spectral formula of Theorem 4(b) with a relative difference about 10^{-4} (discretization error). On a grid 1.02<=s<=3, 0<=κ<2, s+κ<d+1, d in {2,...,40}, l<=7, 10^{-4}<=ξ<=60, arg k_l lies in (0,π).
- `check_radial_positivity.py`: minimization of J_κ(ρ) over non-negative radial densities in R^3, for (s,κ)=(1.2,0.5),(1.2,1.2),(1.5,1.0),(1.5,1.45),(1.8,1.15): all minima are positive, as Theorem 4 predicts.

---

# 14. Proposed sheet text (LaTeX)

The label must be "claimed, audit pending" until the audit and the blind reconstruction are done.

**14.1. For N052, section "Our progress" (new item) and "What remains".**

```latex
\begin{quote}
\textbf{Claimed, audit pending: part (a) for $1<s<\frac43$ in every dimension $d\ge3$.}
\begin{itemize}
\item[(5)] \emph{Theorem.} Let $d\ge3$ and $1<s<\frac43$. If $\mu$ is a measure on $\R^d$ with $\mu(B(x,r))\le Cr^s$ for all
$x\in\R^d$, $r>0$, that is reflectionless for the $s$-Riesz transform, then $\mu=0$. So the answer to Question~1.2(a) is yes for these $s$.
\item[(6)] \emph{Growth.} Let $s\in(1,d-1)$ be not an integer, with $s\le3$, or $s\ge d-3$, or $d\le11$, and let
$\kappa^*=\min\{2,2(\lceil s\rceil-s)\}$. If $\mu\ne0$ is reflectionless for the $s$-Riesz transform and
$\mu(B(x,r))\le Cr^s$, then $\liminf_{R\to\infty}R^{-\kappa}\mu(B(0,R))>0$ for every $\kappa<\kappa^*$ (see problem N055).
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
$\omega(t)=\min(t,t^{-a})$, $a>\kappa$) plus $C\bigl(\nu(\R^d)R^{-\kappa}\int_\varepsilon^\infty\Phi(r)r^{-\kappa}\frac{dr}r\bigr)^{1/2}$.
\item \emph{A lower bound by compactness.} If $s+t/2$ is not an integer for $0\le t\le\kappa$, the positive forms $Q_x$ control
$\int_\varepsilon^\infty\Phi(r)r^{-\kappa}\frac{dr}r$, up to the first error term. The reason is that a measure for which
the corresponding square functions vanish is $\sigma$-homogeneous about each point of its support, hence a point mass or a multiple of
$\mathcal H^\sigma$ on a $\sigma$-plane.
\item \emph{Induction on $\kappa$.} The two bounds give a two-ended inequality for $\Phi$. By an induction on $\kappa$ in small steps,
starting near $\kappa=0$ with the trivial bound $\Phi\le\nu(\R^d)$, one obtains
\[
\iint_0^\infty\Bigl(\frac{\nu(B(x,r))}{r^s}\Bigr)^2\frac{dr}{r^{1+\kappa}}\,d\nu(x)\le CR^{-\kappa}\mu(B(0,2R))
\]
for all $\kappa<\min\{2,2(\lceil s\rceil-s)\}$. If $\mu\ne0$, the left side is bounded below as $R\to\infty$; this gives~(6). For
$1<s<\frac43$ one may take $\kappa>s$, and then the right side is $O(R^{s-\kappa})\to0$, a contradiction; this gives~(5).
\end{itemize}

\noindent\emph{Novelty and credit.} As far as we can tell (5) and (6) are new. The trilinear identity for $\kappa=0$ is the
identity of our target \texttt{riesz-square-function}; the second exponent, the induction on $\kappa$ and the choice
$\kappa>s$ are new. The general theory of reflectionless measures is due to Jaye and Nazarov \cite{JN18,JN19}.

\noindent\emph{What remains for (a).} Non-integer $s\in[\frac43,d-1)$. The method stops at $\kappa_c=2(k-s)$ for an integer
$k\in(s,s+1)$, because multiples of $\mathcal H^k$ on $k$-planes are null for the square functions at $\kappa_c$; for
$1<s<2$ this is $\kappa_c=2(2-s)$, and $\kappa_c>s$ exactly when $s<\frac43$. A sufficient missing lemma controls the
scales at which a reflectionless measure looks like a $2$-plane with small density.
\end{quote}
```

**14.2. For N055 (Question 10.4), section "Our progress".**

```latex
\begin{quote}
\textbf{Claimed, audit pending: a positive answer to Question~10.4 for $1<s<\frac85$, for $2<s<\frac{12}5$, and for
$3<s<\frac{16}5$ if $d\le11$.} For $1<s<\frac43$ there is no non-zero nice reflectionless measure (problem N052, item~(5)). For
the other $s$, item~(6) of problem N052 gives $\mu(B(0,R))\ge cR^\kappa$ for all large $R$ and every
$\kappa<\kappa^*=\min\{2,2(\lceil s\rceil-s)\}$, and $\kappa^*>\frac s2$ exactly for the ranges above. If $d\le11$, this lower bound
holds for every non-integer $s\in(1,d-1)$.
The strong form $\varepsilon=\frac s2$ remains open.
\end{quote}
```

**14.3. For N047 (maximum principle), section "Our progress".**

```latex
\begin{quote}
\textbf{Claimed, audit pending: the maximum principle for $1<s<\frac43$ in every dimension $d\ge3$.} There is $C=C(d,s)$
with $\sup_{\R^d}|R^s\mu|\le C\sup_{\operatorname{supp}\mu}|R^s\mu|$ for all $\mu=\rho\,dm_d$, $\rho\ge0$ continuous with compact
support. This follows from the compactness argument of Eiderman and Nazarov \cite[Theorem~2.3]{EN18} with item~(5) of problem
N052 in place of the theorem of Prat and Tolsa; the compactness step is verified for these $s$. The cases $s=1$ and
$s\in[\frac43,d-1)$ remain open.
\end{quote}
```

Bibliography entries needed (data checked on arXiv and on the sheets): \cite{JN18} B. Jaye, F. Nazarov, *Reflectionless measures for Calderón–Zygmund operators I: general theory*, J. Anal. Math. 135 (2018), no. 2, 599–638, arXiv:1409.8556; \cite{JN19} (as on the sheet); \cite{EN18} V. Eiderman, F. Nazarov, *On the maximum principle for the Riesz transform*, Oper. Theory Adv. Appl. 261, Birkhäuser, 2018, 257–266, arXiv:1701.04500.

---

# 15. References

[EN18] V. Eiderman, F. Nazarov, arXiv:1701.04500. [JN13] B. Jaye, F. Nazarov, arXiv:1309.6661. [JN18] B. Jaye, F. Nazarov, *Reflectionless measures for Calderón–Zygmund operators I: general theory*, J. Anal. Math. 135 (2018), 599–638, arXiv:1409.8556 (numbering of the arXiv version). [JN19] B. Jaye, F. Nazarov, *Reflectionless measures for Calderón–Zygmund operators II: Wolff potentials and rectifiability*, J. Eur. Math. Soc. 21 (2019), 549–583, arXiv:1507.08329.
[PT15] L. Prat, X. Tolsa, *Non-existence of reflectionless measures for the s-Riesz transform when 0<s<1*, Ann. Acad. Sci. Fenn. Math. 40 (2015), 957–968, arXiv:1502.01483. [SW71] E. M. Stein, G. Weiss, *Introduction to Fourier analysis on Euclidean spaces*, Princeton, 1971. [Stein70] E. M. Stein, *Singular integrals and differentiability properties of functions*, Princeton, 1970.

<!-- END-MARKER -->
