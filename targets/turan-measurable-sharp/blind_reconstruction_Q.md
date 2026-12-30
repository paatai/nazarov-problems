Curated by Paata Ivanisvili

# N129: blind reconstruction of Theorem U and Theorem Q (products of two-term factors)

Started 29 December 2026, 21:27; finished 29 December 2026, 22:06 (Pacific time). Level 1. Input read: only `blind_inputs/n129Q_blind_statements.md` (md5 8b8f1d77979fbc9598fd021a8069d9ab) and the two rule files.

| claim | verdict | level |
|---|---|---|
| Theorem U, both inequalities | PROVED (Section 1, by hand) | 1 |
| Theorem U, 2e is best possible for every N | PROVED (Section 1.3) | 1 |
| Theorem Q | PROVED (Section 2, by hand; no computer step) | 1 |

Main idea of Q: move to a side of the maximum point t_* where E is at least as dense as in I, and integrate log|p| against ONE probability measure ν on E for all factors: the arcsine law transplanted by t↦|E∩(-∞,t]|. For one factor the inequality log|f(t_*)|≤log(4|I|/|E|)+∫log|f|dν is elementary if at most one zero of the sine is relevant; for two or more zeros it follows from an entropy argument with a sharp lemma on the arcsine density (Lemma 2.2).

## 1. Theorem U

**1.0. Reductions.** If some factor vanishes identically, p≡0 and nothing is to prove. Since sup_I|p|≤Π_k sup_I|p_k| for p=Πp_k, and exp((1/|E|)∫_E log|p|)=Π_k exp((1/|E|)∫_E log|p_k|) (log|p_k| is integrable: it has at most logarithmic singularities), it is enough to prove the first inequality for N=1. The second inequality is trivial: the mean of log|p| over E is ≤log sup_E|p|.

Let f(t)=a+be^{iht}. If ab=0 or h=0, |f| is constant and the inequality holds because 2e|I|/|E|>1. Otherwise |f(t)|²=(|a|-|b|)²+4|ab|cos²((ht+α)/2), α=arg(b/a). With the affine change s=(ht+α+π)/2 (which changes neither |I|/|E| nor means over E):
(1.1) |f|=(A²+B²sin²s)^{1/2}, A=||a|-|b||≥0, B>0.
From now on I is an interval of the variable s, L=|I|, E⊂I, ε=|E|, m=sup_I|sin s|>0. For 0≤x≤y, y>0: (A²+x)/(A²+y)≥x/y. So |f(s)|/sup_I|f|≥|sin s|/m on I, and it is enough to prove
(1.2) log m≤log(2eL/ε)+(1/ε)∫_E log|sin s|ds.

*Notation.* ρ(v)=log(v/sin v) for 0<v<π, ρ(0)=0. ρ(v)=Σ_{k≥1}c_kv^{2k} with c_k>0 (from v cot v=1-Σ positive·v^{2k} and vρ'(v)=1-v cot v), so ρ and ρ(v)/v² increase. Put R(x)=(1/x)∫_0^xρ. Then R increases and R(x)≤ρ(x)/3; since ∫_0^{π/2}log sin v dv=-(π/2)log2,
(1.3) (1/x)∫_0^x log sin v dv=log x-1-R(x), R(π/2)=log(π/2)-1+log2=log(π/e)=0.1447….

**1.1. A lower bound.** Let J_j=[jπ/2,(j+1)π/2] and let 𝒦 be the number of j with |I∩J_j|>0; e_j=|E∩J_j|≤π/2. On J_j |sin s| is the sine of the distance to the end point of J_j in πℤ, so ∫_{E∩J_j}log|sin s|ds≥G(e_j), G(e)=∫_0^e log sin v dv. G is convex on [0,π/2] (G''=cot), so by Jensen ∫_E log|sin|≥𝒦G(ε/𝒦), and by (1.3), with x=ε/𝒦≤L/𝒦≤π/2, (1.2) follows from log m≤log(2L/𝒦)-R(ε/𝒦), hence from
(1.4) m·e^{R(y)}≤2y, y=L/𝒦.

**1.2. Proof of (1.2).**
(a) L≥π. An interval of length L meets at most 2L/π+2 of the J_j in positive measure, so y≥L/(2L/π+2)≥π/4 and 2y≥π/2>π/e≥e^{R(y)}. As m≤1, (1.4) holds.
(b) π/2≤L<π. Now 𝒦≤3, y≥π/6. If y≥0.578, then 2y≥1.156>π/e. If π/6≤y≤0.578, then R(y)≤ρ(0.578)/3<0.0188 and e^{R(y)}<1.02<π/3≤2y.
(c) L<π/2 and the closure of I contains a point of πℤ. Then m≤sin L and 𝒦≤2. If 𝒦=2: R(L/2)≤ρ(L)=log(L/sin L), so m e^{R(L/2)}≤L=2y. If 𝒦=1: m e^{R(L)}≤(π/e)sin L<2L.
(d) L<π/2 and the closure of I contains no point of πℤ. We may assume I⊂(0,π).
(d1) I=[u,u+L]⊂[0,π/2] (the case I⊂[π/2,π] is symmetric). For 0<v≤L: sin(u+v)/sin(u+L)≥sin v/sin L, since ∂_u log(sin(u+v)/sin(u+L))=cot(u+v)-cot(u+L)≥0. Here m=sin(u+L); so (1/ε)∫_E log(|sin s|/m)ds≥(1/ε)∫_{E-u}log(sin v/sin L)dv≥log ε-1-R(ε)-log sin L≥log(ε/L)-1-0.145>-log(2eL/ε).
(d2) I=[π/2-u,π/2+v], u,v>0, u+v=L; m=1. Let e₁,e₂ be the measures of the parts of E left and right of π/2. As log cos decreases on [0,π/2), ∫_E log sin s ds≥∫_{u-e₁}^{u}log cos+∫_{v-e₂}^{v}log cos≥∫_{L-e₁}^{L}log cos+∫_{L-e₁-e₂}^{L-e₁}log cos (because u≤L and v=L-u≤L-e₁) =∫_{L-ε}^{L}log cos. This is the integral of log sin over [π/2-L,π/2-L+ε]⊂[π/2-L,π/2], where again the supremum of the sine is 1; (d1) applies. ∎

**1.3. Sharpness for every N.** Let p(t)=(1-e^{it})^N, |p(t)|=(2|sin(t/2)|)^N, 0<η<ℓ<π, I=[-η,ℓ], E=[-η,η]. Then
[sup_I|p|/exp((1/|E|)∫_E log|p|)]^{1/N}=sin(ℓ/2)/exp((1/η)∫_0^η log sin(t/2)dt)≥sin(ℓ/2)·2e/η (as sin(t/2)≤t/2),
while |I|/|E|=(ℓ+η)/(2η). The quotient of the two numbers is ≥4e sin(ℓ/2)/(ℓ+η), which tends to 2e if η/ℓ→0 and then ℓ→0. So in the first inequality 2e cannot be replaced by a smaller constant, for any N. ∎

## 2. Theorem Q

**2.1. The maximum may be taken at an end point.** Let |p| attain its maximum over the closed interval Ī at t_*, and let I_-,I_+ be the parts of I left and right of t_*. As |E∩I_-|+|E∩I_+|=(|E|/|I|)(|I_-|+|I_+|), one of them has |I_±|>0 and |E∩I_±|/|I_±|≥|E|/|I|. Replace I,E by I_±,E∩I_±: sup_I|p| does not change, sup_E|p| and |I|/|E| do not increase. After t↦-t, if necessary, t_* is the right end point of I.

**2.2. One measure for all factors.** Let ε=|E|, T(t)=|E∩(-∞,t]|, ω(x)=1/(π√(x(ε-x))) for 0<x<ε (probability density), and
dν=1_E(t)ω(T(t))dt, S(x)=min{t: T(t)=x}, 0<x<ε.
T is nondecreasing and 1-Lipschitz, |{t∈E: T(t)≤x}|=x, T(S(x))=x, and S(T(t))=t for almost every t∈E (the exceptional t lie in countably many intervals where T is constant; these meet E in null sets). Hence ν is a probability measure on E, S is strictly increasing, and
(2.1) ∫F dν=∫_0^ε F(S(x))ω(x)dx (F≥0), |S(x)-c|≥|x-T(c)| for all c.
With x=(ε/2)(1-cosφ), ω dx=dφ/π, the classical formula (1/π)∫_0^π log|cosφ-cosψ|dφ=-log2 gives ∫log|x-c|ω dx=log(ε/4) for c∈[0,ε]. Consequently, for r>0, c∈[0,ε], (as |x-c|≤ε≤max(r,ε))
(2.2) ∫_0^ε log⁺(r/|x-c|)ω dx≤∫_0^ε log(max(r,ε)/|x-c|)ω dx=log(4max(r,ε)/ε).

**Proposition 2.1.** Let t_* be the right end point of I (no maximality is used), E⊂I, |E|>0, ν as above. For every f(t)=a+be^{iht}≢0: log|f(t_*)|≤log(4|I|/|E|)+∫log|f|dν.

*It implies Theorem Q.* ν does not depend on the factor, and ∫log|f|dν is finite, because by (2.1) |f(S(x))| vanishes at most to first order at finitely many points x=T(z). Summing over the N factors, log|p(t_*)|≤N log(4|I|/|E|)+∫log|p|dν≤N log(4|I|/|E|)+log sup_E|p|. (So one even has sup_I|p|≤(4|I|/|E|)^N exp∫log|p|dν.) ∎

**2.3. Proof of Proposition 2.1: reduction to (2.3).** If |f| is constant, the claim is trivial. Otherwise use the increasing variable s=±(ht+α+π)/2, in which |f|=g=(A²+B²sin²s)^{1/2}, B>0, as in (1.1); ν is transformed into the measure with the same definition. Let I=[s₀,τ], τ↔t_*, L=τ-s₀≥ε, δ=dist(τ,πℤ)∈[0,π/2], σ=|sinτ|=sinδ. If σ=0, then g(τ)=A≤g(s) for all s and the claim is trivial. If σ>0, then g(s)/g(τ)≥min(1,|sin s|/σ), and it suffices to prove
(2.3) U:=∫_0^ε log⁺(σ/|sin S(x)|)ω(x)dx≤log(4L/ε).
We have |sin s|<σ exactly on the disjoint intervals Ω_z=(z-δ,z+δ), z∈πℤ. By the definition of δ, τ lies in none of them; so Ω_z∩I=∅ if z>τ, and z+δ≤τ if z<τ. Let Z={z∈πℤ: z<τ, z+δ>s₀}; only z∈Z contribute to U.
We shall use, for 0<v<r, a≥0, a+r<π:
(2.4) sin(a+v)/sin(a+r)≥sin v/sin r≥v/r
(the logarithmic derivative of the left side in a is cot(a+v)-cot(a+r)≥0).

*Z empty:* U=0.
*Z={z}, z≥s₀:* c=T(z). If v=|S(x)-z|<δ, then |sin S(x)|/σ=sin v/sinδ≥v/δ≥|x-c|/δ by (2.1). So U≤∫log⁺(δ/|x-c|)ω≤log(4max(δ,ε)/ε)≤log(4L/ε), because δ≤τ-z≤L.
*Z={z}, z=s₀-a, 0<a<δ:* S(x)-s₀≥x, so if S(x)∈Ω_z, (2.4) with v=S(x)-s₀, r=δ-a gives |sin S(x)|/σ≥v/(δ-a)≥x/(δ-a), and U≤log(4max(δ-a,ε)/ε)≤log(4L/ε), because L≥z+δ-s₀=δ-a.

There remains the case Z={z₀<z₁<…<z_n}, n≥1, z_j=z₀+jπ.

**2.4. At least two zeros: cells.** z₁-s₀>π-δ>0, so z₁,…,z_n∈I; z₀ may lie outside I. Put δ_j=δ, c_j=T(z_j), except in the case z₀=s₀-a<s₀ (0<a<δ), where δ₀=δ-a, c₀=0. As z_n+δ≤τ,
(2.5) L≥nπ+δ₀.
Let X_j={x∈(0,ε): S(x)∈Ω_{z_j}}. These are pairwise disjoint intervals (S increases). If |X_j|>0, then c_j belongs to the closure of X_j, because S(x)<z_j for x<T(z_j) and S(x)>z_j for x>T(z_j), so all points between T(z_j) and a point of X_j belong to X_j (T(z₀)=0=c₀ if z₀<s₀). For x∈X_j: |x-c_j|<δ_j and
(2.6) σ/|sin S(x)|≤sinδ_j/sin|x-c_j|.
Indeed, if δ_j=δ, |x-c_j|≤|S(x)-z_j|<δ≤π/2; in the exceptional case x≤v:=S(x)-s₀<δ-a and (2.4) gives |sin S(x)|/sinδ≥sin v/sin(δ-a)≥sin x/sinδ₀.
Hence U≤Σ_j∫_{X_j}log(sinδ_j/sin|x-c_j|)ω dx, the sum over the j with |X_j|>0.

**Lemma 2.2.** Let X⊂[0,ε] be an interval, |X|>0, c∈X̄, w=∫_Xω. Then
J:=(1/w)∫_X log(w/(ω(x)|x-c|))ω(x)dx≤1+log2.

*Proof.* Let x=(ε/2)(1-cosφ), X↔[φ_α,φ_β], c↔t, 2D=φ_β-φ_α, so w=2D/π, ω=2/(πε sinφ), and J is the mean of log(2D sinφ/|cosφ-cos t|) over [φ_α,φ_β]. By the symmetry φ→π-φ let t≤π/2. Put Δ₁=t-φ_α∈[0,t], Δ₂=φ_β-t∈[0,π-t], p=Δ₁/(2D), H(p)=-p log p-(1-p)log(1-p). For φ=t+v and φ=t-v (v>0) the quotient sinφ/|cosφ-cos t| equals
R(v)=½[cot(v/2)+cot(t+v/2)] and Λ(v)=½[cot(v/2)-cot(t-v/2)]
respectively. Since ∫_0^Δ log(2D/v)dv=Δlog(2D/Δ)+Δ,
(2.7) J=1+H(p)+(1/2D)[∫_0^{Δ₂}log(vR(v))dv+∫_0^{Δ₁}log(vΛ(v))dv].
We have
(i) vR(v)≤2(t+v)/(2t+v), 0<v<π-t (from cot y≤1/y on (0,π));
(ii) vΛ(v)≤1, 0<v<t (cot(v/2)≤2/v and cot(t-v/2)≥0);
(iii) v²R(v)Λ(v)≤(t²-v²)/(t²-v²/4), 0<v<t.
For (iii): RΛ=sin(t+v)sin(t-v)/(4sin²(v/2)sin(t+v/2)sin(t-v/2)). Let s(y)=log(sin y/y)=-ρ(y), even; s''(y)=y^{-2}-csc²y=-Σ_{k≠0}(y-kπ)^{-2}≤-1/3 on (-π,π) (the sum is even and convex, with value 1/3 at 0). The logarithm of the quotient of the two sides of (iii) is M(v)-M(v/2)-2s(v/2), M(r)=s(t+r)+s(t-r). Since M'(r)=∫_{t-r}^{t+r}s''≤-2r/3, M(v)-M(v/2)≤-v²/4, while v/2≤π/4 and -2s(v/2)=2ρ(v/2)≤2ρ(π/4)(v/2)²/(π/4)²<0.0852v². The sum is negative.

*Case p≥½.* Then Δ₂≤Δ₁ and the bracket in (2.7) is ∫_0^{Δ₂}log(v²RΛ)+∫_{Δ₂}^{Δ₁}log(vΛ)≤0. So J≤1+H(p)≤1+log2.

*Case p<½.* Then Δ₁<Δ₂ and the bracket is ∫_0^{Δ₁}log(v²RΛ)+∫_{Δ₁}^{Δ₂}log(vR). Use (iii), (i) and rescale by 2D; writing t for t/(2D) we have t≥p and
J-1≤Q(p,t):=H(p)+∫_0^p log((t²-v²)/(t²-v²/4))dv+∫_p^{1-p}log(2(t+v)/(2t+v))dv.
Elementary integration (the terms with log2 add up to 2p log2+(1-2p)log2=log2, and the linear terms cancel) gives
(2.8) Q=log2+H(p)+(2t-p)log(2t-p)-(t-p)log(t-p)+(t+1-p)log(t+1-p)-(2t+1-p)log(2t+1-p).
∂Q/∂t=log[(2t-p)²(t+1-p)/((t-p)(2t+1-p)²)]. With q=2t-p, a=t-p one has q²(a+1)-a(q+1)²=q(q-2a)-a=pq-a=p(1-p)-(1-2p)t, so Q increases in t up to t*=p(1-p)/(1-2p)≥p and then decreases. If 0<p<½, put μ=1/(1-2p); then
2t*-p=pμ, t*-p=p²μ, t*+1-p=(1-p)²μ, 2t*+1-p=(1-p)μ.
In (2.8) the coefficient of log μ is μ[p-p²+(1-p)²-(1-p)]=0, and the rest is μ[(p-2p²)log p+(2(1-p)²-(1-p))log(1-p)]=p log p+(1-p)log(1-p)=-H(p). So Q(p,t)≤Q(p,t*)=log2. If p=0, Q decreases for t>0 and tends to log2 as t→0; for p=t=0 (i) gives vR≤2 directly. In all cases J≤1+log2. ∎

(The constant is sharp: X=[0,ε'], c=0, ε'/ε→0. For p>0 the bound Q=log2 is also reached in the limit of small cells.)

**Lemma 2.3.** Let X, c, w be as in Lemma 2.2 and |x-c|≤r on X. Then ∫_X(|x-c|/r)²ω dx≤(8/15)w.

*Proof.* It suffices to treat the part [c,β] of X right of c, with r=β-c (the left part is symmetric). Let c↔φ_c, β↔φ_β, D'=(φ_β-φ_c)/2, φ=φ_β-2D'u, 0≤u≤1; u is uniformly distributed. By cos A-cos B=2sin((A+B)/2)sin((B-A)/2),
1-(x-c)/(β-c)=(cosφ-cosφ_β)/(cosφ_c-cosφ_β)=[sin(D'u)/sin D']·[sin(φ_β-D'u)/sin(φ_β-D')]≥u²,
because sin is concave and nonnegative on [0,π]: sin(D'u)≥u sin D', and φ_β-D'u=(1-u)φ_β+u(φ_β-D'). So the mean of ((x-c)/(β-c))² is ≤∫_0^1(1-u²)²du=8/15. ∎

**2.5. Entropy argument.** Let x∈X_j, d=|x-c_j|<δ_j. As ρ(y)/y² increases, ρ(d)≤ρ(δ_j)(d/δ_j)², so
log(sinδ_j/sin d)=log sinδ_j+log(1/d)+ρ(d)≤log sinδ_j+log(1/d)+(log δ_j-log sinδ_j)(d/δ_j)².
Let w_j=∫_{X_j}ω, w=Σw_j≤1, f(y)=y^{8/15}(sin y)^{7/15}. By Lemma 2.3, then by the definition of J_j and Lemma 2.2,
∫_{X_j}log(sinδ_j/sin|x-c_j|)ω≤w_j log f(δ_j)+∫_{X_j}log(1/|x-c_j|)ω
=w_j log f(δ_j)+w_jJ_j+w_j log(1/w_j)+∫_{X_j}ω log ω≤w_j log(2e f(δ_j)/w_j)+∫_{X_j}ω log ω.
Now ∫_0^ε ω log ω dx=-logπ-log(ε/4)=log(4/(πε)), and ω≥2/(πε) everywhere. Hence, with X=∪X_j,
∫_Xω log ω≤log(4/(πε))-(1-w)log(2/(πε))=log2+w log(2/(πε)).
Adding over j and using the concavity of log (Σw_j log(b_j/w_j)≤w log(Σb_j/w)) we get
(2.9) U≤log2+w log(B/w), B=4eF/(πε), F=n f(δ)+f(δ₀).
(If w=0, then U=0.) The maximum of w log(B/w) over 0<w≤1 is log B if B≥e, and B/e if B<e.

**2.6. The explicit inequality.** *Claim:* κ:=4F/(πL)≤log2.

*Proof.* On (0,π/2]: f'/f=(8/15)/y+(7/15)cot y>0, and f''/f=(f'/f)'+(f'/f)²≤-(8/15)y^{-2}-(7/15)csc²y+(8/15)y^{-2}+(7/15)cot²y=-7/15<0 (convexity of the square). So f is increasing and concave, f(δ)≤f(π/2)=(π/2)^{8/15}<1.2724, and the tangent at 1.4 (f(1.4)=1.18840…, f'(1.4)=0.54838…) gives f(y)≤0.4207+0.5484y. Further π²log2/4>1.7102 and πlog2/4>0.5443. Therefore, for 0<δ₀≤π/2, n≥1,
(πlog2/4)(nπ+δ₀)-n f(δ)-f(δ₀)≥n(1.7102-1.2724)-0.4207-(0.5484-0.5443)δ₀≥0.4378-0.4207-0.0065>0.
With (2.5) this is F≤(πlog2/4)L. ∎

*End of the proof of (2.3).* Let B≥e. By (2.9) U≤log(2B)=log(8eF/(πε)), and 8eF/(πε)=(e/2)κ·4L/ε≤4L/ε, since (e/2)log2<0.943<1.
Let B<e. By (2.9) U≤log2+B/e=log2+4F/(πε)=log2+κ/θ, θ=ε/L≤1, and B<e means κ<θ. The function θlog(2/θ) is concave, so on [κ,1] it is ≥min(κlog(2/κ),log2)≥κ; here κ≤log2 was used twice: 2/κ≥2/log2>e, and log2≥κ. Hence κ/θ≤log(2/θ), i.e. U≤log(4/θ)=log(4L/ε). This proves (2.3), Proposition 2.1 and Theorem Q. ∎

**2.7. Remarks.** (1) A stronger statement is proved: sup_I|p|≤(4|I|/|E|)^N exp∫_E log|p|dν with a probability measure ν on E which depends only on E and on the point t_*. (2) The step 2.1 is needed: for a maximum point inside I the one-factor inequality with the arcsine law of the whole set E is false: for |f|=|sin s|, I=[0,π], E=[0,ε/2]∪[π-ε/2,π], ε→0, the difference of the two sides tends to 2log2+4G/π-log(4π)=0.0215…, G=0.9159… (Catalan). (3) The constant 4 cannot be replaced by a smaller one independent of N: the products Π_k(e^{iηt}-e^{iηx_k})/(iη) tend, as η→0, uniformly on I to Π_k(t-x_k); with the Chebyshev nodes x_k of E=[0,ε], I=[0,L], the quotient of the suprema is T_N(2L/ε-1), whose N-th root tends to (√(L/ε)+√(L/ε-1))², i.e. to 4L/ε·(1+o(1)) for L/ε→∞. (For a fixed N I do not claim that 4 is sharp.)

## 3. Numerical tests (not used in the proofs)

Programs in `n129Q_blind_code/`; everything below was done in floating point arithmetic.

| program | test | result |
|---|---|---|
| `product_test.py` | Theorems U and Q directly, 60000 random products, N=1,…,5, E a union of at most 4 intervals, often close to zeros | no violation; smallest margin/N: 0.041 (U, N=1), 0.82 (Q) |
| `onefactor.py` | (2.3), 60000 random configurations | no violation; smallest margin log(4L/ε)-U: 0.0175 |
| `num1.py` | (2.3), minimisation over sets E, n=number of zeros in Z | smallest margin found: 0.001 for n=1 (it tends to 0 as δ→0, E at the zero), 0.26 for n=2, 0.32 for n=3, 0.37 for n=4 |
| `celltest.py` | Lemma 2.2, Lemma 2.3, Claim 2.6 | max J=1.6931471 (bound 1.6931472); max second moment 0.53299 (bound 0.53333); minimum of (πlog2/4)(π+δ)-f(π/2)-f(δ): 0.01169 at δ=1.406 |

So (2.3) is sharp only in the case of one zero; the estimates for two or more zeros have room. The hand constants in Section 2.6 were recomputed with 30 digits.
