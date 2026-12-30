Curated by Paata Ivanisvili

# The s-Riesz transform in all dimensions: structural approach (N041, N045, N050, N058; consequences for N052, N055)

Constructor C. Started Tuesday 29 December 2026, 16:58 PT. This version: Tuesday 29 December 2026, 19:24 PT.

**Status: PARTIAL.** The four problems N041, N045, N050, N058 are NOT settled here for the open pairs, and the non-existence of reflectionless measures for all non-integer s is not proved. Proved, for all real 1<s<d (integer or not) and in every dimension:
a coercive inequality for the Riesz energy of *positive* measures (Theorem 1), which is false for signed measures in high dimensions; from it, no nonzero reflectionless measure has finite Wolff energy (Theorem 2), and every nonzero nice reflectionless measure grows faster than R^{s/2+ε}
along a sequence of radii when s>2 (Theorem 3; this settles, for all s>2, the version of Question 10.4 of Jaye–Nazarov II for a sequence of radii, problem N055, which was open for 8≤s<d-7, d≥20). Moreover the exact class of random reflectionless measures that has to be excluded
for N041 is identified by a compactness theorem (Theorem 4); by Theorem 2 it contains no "bubbles". What remains for N041 is stated in Section 6.

Notation. K(z)=z|z|^{-s-1}. λ=(s-1)/2. |B| etc. as usual; B(x,r) closed balls; C, c>0 constants that depend only on what is indicated. Measures are positive Radon measures unless the word "signed" is used.

## 1. Claims

**Definition (reflectionless).** Let 1<s<d. A measure ν on R^d is *admissible* if ∬_{B×B}|x-y|^{1-s}dν(x)dν(y)<∞ for every ball B and ∫(1+|x|)^{-s-1}dν(x)<∞. For a Lipschitz field X: R^d→R^d with compact support in B(0,R) and A=B(0,2R) put
 𝓑_ν(X)=½∬_{A×A}K(x-y)·(X(x)-X(y))dν(x)dν(y) + ∫X(x)·∫_{A^c}[K(x-y)-K(-y)]dν(y)dν(x).
Both integrals converge absolutely. If ∫X dν=0 (a vector equation), 𝓑_ν(X) does not depend on R. The admissible measure ν is *reflectionless* (for the s-Riesz transform) if 𝓑_ν(X)=0 for all such X with ∫X dν=0. (For measures with ν(B(x,r))≤Λr^s this is the definition of
Jaye–Nazarov, J. Eur. Math. Soc. 21 (2019), §2.3, applied to the components of X.) The measure is *Λ-nice* if ν(B(x,r))≤Λr^s for all x and r. The *Wolff energy* of ν is W(ν)=∫∫_0^∞(ν(B(x,r))/r^s)²(dr/r)dν(x).

**Theorem 1 (coercivity on positive measures).** Let d≥2, 1<s<d, p∈R^d, X_p(x)=(x-p)|x-p|^{-κ}. For a finite measure μ on R^d with compact support, p∉supp μ, ∬|x-y|^{1-s}dμdμ<∞, put
 Q_p(μ)=∬K(x-y)·(X_p(x)-X_p(y))dμ(x)dμ(y),  𝓔_p(μ)=∬(|x-p||y-p|)^{-κ/2}|x-y|^{1-s}dμ(x)dμ(y).
(i) If 0<κ<min(4,s-1), then Q_p(μ)≥η𝓔_p(μ) with some η=η(s,κ)>0; if s>5 this holds also for κ=4, with η=1-4/(s-1). (Here μ may even be signed, if its total variation has finite energy.)
(ii) If s≥7 and κ=(s+1)/2, then Q_p(μ)≥η_s𝓔_p(μ) for all *positive* μ, with η_s=½-1/(s-1)-0.305≥0.028.
The constants do not depend on d. In words: the flow of the field X_p decreases the Riesz energy of every positive measure, at a rate comparable with a weighted energy. For κ>4 the statement is false for signed measures if s and d are large.

**Theorem 2 (no finite Wolff energy).** Let 1<s<d and let ν be reflectionless with W(ν)<∞; if s≤3 assume also that ν is Λ-nice for some Λ. Then ν=0.

**Theorem 3 (growth along a sequence).** Let 2<s<d and let ν≠0 be Λ-nice and reflectionless. Then limsup_{R→∞}R^{-g}ν(B(0,R))=∞ for every g<g_s, where g_s>s/2: one can take g_s=(s+1)/2 for s≥7 and g_s=min{4, s+½-(s+¼)^{1/2}} for 2<s≤7.
In particular there are ε>0, depending only on s, and R_j→∞ with ν(B(0,R_j))≥R_j^{s/2+ε}.

**Theorem 4 (which random measures decide N041).** Let 1<s<d. Let η: [0,∞)→[0,1] be continuous and non-increasing, η=1 on [0,1], η=0 on [2,∞), and θ_ν(x,r)=r^{-s}∫η(|y-x|/r)dν(y). Suppose that inequality (a) of the Theorem on the sheet of N041 fails for (s,d), that is, there is no C with
∫∫_0^∞(μ(B(x,r))/r^s)²(dr/r)dμ(x) ≤ C(liminf_{ε→0}∫|R^s_εμ|²dμ+Λ²μ(R^d)) for all finite measures μ with μ(B(x,r))≤Λr^s. Then there is a probability measure P on the space of measures on R^d such that P-almost surely ν is admissible and reflectionless, θ_ν(0,1)=1, 0∈supp ν, and
 (I1) E_P[G(S_ρν)θ_ν(0,ρ)²]=E_P[G(ν)] for all ρ>0 and measurable G≥0, S_ρν(A)=ν(ρA)/(ρ^sθ_ν(0,ρ)) (in particular E_Pθ_ν(0,ρ)²=1 for all ρ>0);
 (I2) E_P∫G(ν,y)dν(y)=E_P∫G(τ_yν,-y)θ_ν(y,1)dν(y) for measurable G≥0, τ_yν(A)=ν(y+A)/θ_ν(y,1);
 (I3) P-almost surely W(ν)=∞ (if s>3).
Hence, if no such P exists for (s,d), then N041 and N045 hold for (s,d) (s∉Z).

## 2. Ledger

| Claim | Tag |
|---|---|
| Theorem 1(i) | [proved], Section 4.2 |
| Theorem 1(ii) | [proved]; one inequality between explicit elementary functions of two variables on a bounded region is verified in ball arithmetic (`code_C/check_weight.py`, about one second), Section 4.3 |
| Theorem 2 | [proved] for s>3, Section 4.5; for 1<s≤3 [proved, using the identity and the positivity for s≤3 on the sheet of N041] |
| Theorem 3 | [proved], Section 4.6 |
| Theorem 4 | [proved], Section 4.7 |
| Lemma 7 (energy tensor), Lemma 8 (identity at regular points) | [proved], Section 4.8 |
| "A nonzero reflectionless measure with finite Wolff energy would give counterexamples to N041 and N045" | [heuristic], Section 5.2; it only explains why Theorem 2 is a necessary condition for N041 |
| Non-existence of all measures P in Theorem 4, hence N041, N045 for the open pairs | [open] |
| Statements in the log (Section 8) | tagged there |

## 3. Idea in a few lines

Take a point p off the support and move a measure by the field X_p(x)=(x-p)|x-p|^{-κ}. In the coordinates t=log|x-p|, ω=(x-p)/|x-p| the change of the Riesz energy is a quadratic form with a kernel q(t-t',ω·ω'). For signed measures this form is indefinite if κ>4 and s, d-s are large (Eilertsen 2001 for κ=s-1;
sheet N055). For a positive measure one may throw away every part of the kernel that is non-negative *pointwise*. We split q=(a positive definite kernel that is at least (1-ϑ)P)+(rest), P the kernel of the Riesz energy, ϑ=κ/(s-1). The rest is negative only for pairs of points that are almost on one ray from p, and there
it is dominated by a superposition of translates of P in the variable t-t' with total mass Ω<1-ϑ; a translate of P is never larger than P as a quadratic form (its Fourier multiplier is multiplied by a cosine). So the form is at least (1-ϑ-Ω)𝓔_p. For κ=(s+1)/2 one gets Ω≤0.305.
A reflectionless measure has zero first variation. Testing with X_p cut off at distance R leaves only the cut-off error, which tends to 0 if the measure has finite Wolff energy or grows too slowly. This gives Theorems 2 and 3.

*Remark (why this does not touch the sharp inequalities).* Pointwise positivity can help only where there is room. In an inequality that is an equality for s-planes (as in N041, or for the maximal density, item I1 of constructor A) a pointwise non-negative remainder has to vanish, because the pair and triple functions of
"s-planes with real s" are strictly positive (sheet N041, *What remains*). For κ<s-1 there is room, because X_p does not see planes as critical points of the truncated energy.

## 4. Proofs

### 4.1 Coordinates and positive definite kernels

Let p=0. Put λ=(s-1)/2>0, h=κ/2>0, ϑ=h/λ=κ/(s-1). For x=e^tω, y=e^{t'}ω' (ω,ω'∈S^{d-1}), u=t-t', c=ω·ω' we have |x-y|²=e^{t+t'}D², D²=D²(u,c)=2cosh u-2c. Let
 P(u,c)=(2cosh u-2c)^{-λ},  q(u,c)=(2cosh u-2c)^{-λ-1}[2cosh((h-1)u)-2c cosh(hu)].
Let μ be as in Theorem 1 and let m be the image of |x|^{-h-λ}dμ(x) under x↦(t,ω); it is a finite measure on [-L,L]×S^{d-1} for some L. Since (|x||y|)^{-h}|x-y|^{-2λ}=(|x||y|)^{-h-λ}P and
(X(x)-X(y))·(x-y)=|x|^{2-κ}+|y|^{2-κ}-x·y(|x|^{-κ}+|y|^{-κ})=(|x||y|)^{1-h}[2cosh((h-1)u)-2c cosh(hu)], |x-y|^{-s-1}=(|x||y|)^{-λ-1}D^{-2λ-2}, we get
 (4.1) 𝓔_0(μ)=∬P dm dm, Q_0(μ)=∬q dm dm.
Here and below the arguments are (t-t',ω·ω'). (μ has no atoms, so the diagonal is a null set.) From cosh((h-1)u)=cosh(hu)cosh u-sinh(hu)sinh u and P_u=∂_uP=-2λ sinh u·D^{-2λ-2} it follows that
 (4.2) q=cosh(hu)P+λ^{-1}sinh(hu)P_u.

**Lemma 1.** (a) P(u,c)=Σ_{l≥0}P_l(u)c^l for |c|<cosh u, with P_l(u)=((λ)_l/l!)2^l(2cosh u)^{-λ-l}>0 and for τ∈R
 P̂_l(τ)=∫P_l(u)e^{iτu}du=(2^{l-1}/(l!Γ(λ)))·|Γ((λ+l+iτ)/2)|²; it is positive, even, and decreasing in |τ|.
(b) Let k(u,c)=Σ_lk_l(u)c^l, where k_l is even, continuous and integrable, k̂_l is integrable, and suppose that for each ρ∈(0,1) the series Σ|k_l(u)|ρ^l converges uniformly for |u|≤2L, that k(u,ρc)→k(u,c) as ρ↑1 for (u,c)≠(0,1), and |k(u,ρc)|≤C P(u,c) for |u|≤2L, |c|≤1, ρ∈(½,1).
If k̂_l(τ)≥0 for all l and τ, then ∬k dm dm≥0 for every finite signed measure m on [-L,L]×S^{d-1} with ∬P d|m|d|m|<∞.
*Proof.* (a) Binomial series, and ∫(2cosh u)^{-N}e^{wu}du=Γ((N+w)/2)Γ((N-w)/2)/(2Γ(N)) for |Re w|<N. |Γ(a+iy)|²=Γ(a)²∏_{n≥0}(1+y²/(a+n)²)^{-1} decreases in |y|.
(b) By the multinomial formula (ω·ω')^l=Σ_αw_αω^αω'^α with w_α>0, so ∬k_l(t-t')(ω·ω')^ldm dm=(1/2π)∫k̂_l(τ)Σ_αw_α|∬e^{-iτt}ω^αdm(t,ω)|²dτ≥0. Multiply by ρ^l, sum over l, and let ρ↑1 by dominated convergence. ∎

*Domination.* P(u,ρc)≤2^λP(u,c) for ρ∈(0,1) (if c≥0 then P(u,ρc)≤P(u,c); if c<0 then 2cosh u-2ρc≥2cosh u≥½(2cosh u-2c)). For |u|≤2L one has |sinh u·sinh(hu)|+|u sinh u|≤C(2cosh u-2)≤C(2cosh u-2ρc). So |uP_u(u,ρc)| and |sinh(hu)P_u(u,ρc)| are at most C P(u,ρc), and the kernels P, uP_u and q, with
c replaced by ρc, satisfy the bound in (b); in particular all integrals in (4.1) converge absolutely.

**Lemma 2 (translates).** For v∈R and a finite *positive* m with ∬P dm dm<∞: ∬½[P(u-v,c)+P(u+v,c)]dm dm≤∬P dm dm. Hence ∬F dm dm≤Ω∬P dm dm for F(u,c)=∫_0^∞w(v)½[P(u-v,c)+P(u+v,c)]dv, w≥0, Ω=∫_0^∞w.
*Proof.* The transform in u of ½[P_l(u-v)+P_l(u+v)] is cos(τv)P̂_l(τ)≤P̂_l(τ). For ρ<1 the argument of Lemma 1(b) applies to P(u,ρc)-½[P(u-v,ρc)+P(u+v,ρc)] (a bounded kernel) and gives ∬½[P(u-v,ρc)+P(u+v,ρc)]dm dm≤∬P(u,ρc)dm dm≤2^λ∬P dm dm; as ρ↑1 use Fatou's lemma on the left
and dominated convergence on the right. Then integrate in v (Tonelli). ∎

**Lemma 3 (main part).** If 0≤ϑ≤1, then ∬(P+ϑuP_u)dm dm≥(1-ϑ)∬P dm dm for every finite signed m with ∬P d|m|d|m|<∞.
*Proof.* The transform of uP_l'(u) is -P̂_l(τ)-τP̂_l'(τ) (integrate by parts). So the kernel P+ϑuP_u-(1-ϑ)P has the transforms -ϑτP̂_l'(τ)≥0, by Lemma 1(a). Use Lemma 1(b). ∎

### 4.2 Proof of Theorem 1(i): 0<κ≤4

Let 0<h≤2, h<λ, and w=h+iτ. By (4.2) and Lemma 1(a), with N=λ+l and Φ_l(w)=∫P_l(u)e^{wu}du=(2^{l-1}/(l!Γ(λ)))Γ((N+w)/2)Γ((N-w)/2), and since ∫P_l'(u)e^{wu}du=-wΦ_l(w), the coefficient q_l(u)=cosh(hu)P_l+λ^{-1}sinh(hu)P_l' has the transform
 q̂_l(τ)=Re[(1-w/λ)Φ_l(w)]. Hence, with γ=λ-h>0,
 (4.3) q̂_l(τ)=r_l(τ)P̂_l(τ), r_l(τ)=Re[(γ-iτ)Γ((N+h+iτ)/2)Γ((N-h-iτ)/2)]/(λ|Γ((N+iτ)/2)|²).
It suffices to show r_l(τ)≥η>0 for all l≥0, τ∈R: then q-ηP satisfies the assumptions of Lemma 1(b), and Theorem 1(i) follows from (4.1). Let τ≥0 (r_l is even) and A=N-h=γ+l≥γ.

*h=2 (κ=4).* Γ((A+4+iτ)/2)=¼(A+2+iτ)(A+iτ)Γ((A+iτ)/2) and |Γ((A+2+iτ)/2)|²=¼(A²+τ²)|Γ((A+iτ)/2)|². So r_l(τ)=Re[(γ-iτ)(A+iτ)(A+2+iτ)]/(λ(A²+τ²))=[γA(A+2)+τ²(2A+2-γ)]/(λ(A²+τ²))≥γ/λ=1-4/(s-1), because A≥γ.

*0<h<2.* Positivity: r_l(τ) has the sign of cos θ, θ=-arctan(τ/γ)+arg[Γ(a+h+iy)/Γ(a+iy)], a=A/2, y=τ/2. For y>0 the function h↦argΓ(a+h+iy) has the derivative Im ψ(a+h+iy)>0; so the second term lies between 0 and its value for h=2, which is arctan(y/a)+arctan(y/(a+1)). As a≥γ/2, we have arctan(y/a)≤arctan(τ/γ). Hence -π/2<θ<π/2 and
r_l(τ)>0; for τ=0 this is clear. Lower bound at infinity: let z=(N+iτ)/2, φ=arg z∈[0,π/2). By Stirling's formula, uniformly for Re z≥(γ+h)/2, Γ(z+h/2)Γ(z̄-h/2)/|Γ(z)|²=e^{ihφ}(1+O(1/|z|)) as |z|→∞. So
 λr_l(τ)≥γcos(hφ)+τ sin(hφ)-C(γ+τ)/|z|, and sin(hφ)≥c_h sin φ=c_hτ/(2|z|) with c_h>0, since 0≤hφ<hπ/2<π.
If τ stays bounded and |z|→∞, then φ→0 and the right side tends to at least γ. If τ→∞ and hφ≤π/4, the right side is at least γ/√2+(τ/|z|)(c_hτ/2-C)-Cγ/|z|≥γ/2 for large τ. If τ→∞ and hφ>π/4, then sin(hφ)≥c'>0 and the right side tends to ∞. So liminf r_l(τ)≥γ/(2λ)>0 as l+τ→∞. Since r_l is continuous and positive, inf r_l(τ)>0. ∎

*The case κ>4, signed measures.* For large d the coefficients of the expansion of q in Gegenbauer polynomials change sign for κ>4 when s and d-s are large; for κ=s-1 this is due to Eilertsen (see Section 7), and in the limit d=∞ it is seen from (4.3): for 2<h<4 and fixed l the phase θ tends to (h-1)π/2∈(π/2,3π/2) as τ→∞, so q̂_l(τ)<0 for large τ. This is used nowhere below.

### 4.3 Proof of Theorem 1(ii): κ=(s+1)/2, s≥7, positive measures

Now λ≥3, h=(λ+1)/2, ϑ=½+1/(2λ), 1-ϑ=½-1/(s-1). By (4.2), q=(P+ϑuP_u)+Z with Z=(cosh(hu)-1)P+λ^{-1}(sinh(hu)-hu)P_u, an even function of u. For u>0 write z=hu and T(z)=(sinh z-z)/(cosh z-1). Then
 (4.4) Z=D^{-2λ-2}(cosh z-1)[D²-2T(z)sinh u], and N(u,c):=max(-Z,0)=D^{-2λ-2}(cosh z-1)(2T(z)sinh u-D²)^+.
T is increasing (T'(cosh z-1)²=z sinh z-2(cosh z-1)≥0), T(z)≤z/3 (compare Taylor coefficients) and T(z)<1.
Let g(z)=c_0z^{-3/2} for z≥8 and g(z)=c_08^{-3/2}(5/2-3z/16) for 0≤z≤8, c_0=0.23. This function is positive, decreasing, convex and C¹, and ∫_0^∞g=(15/4)c_0/√8=0.30493…. Put w(v)=h g(hv), Ω=∫_0^∞w=∫_0^∞g<0.305.

**Lemma 4.** For λ≥3, u>0, |c|≤1: N(u,c)≤∫_0^∞w(v)½[P(u-v,c)+P(u+v,c)]dv.

*Conclusion of the proof.* Since m≥0 and Z≥-N, Lemmas 2, 3 and 4 give ∬q dm dm≥∬(P+ϑuP_u)dm dm-∬N dm dm≥(1-ϑ-Ω)∬P dm dm. With (4.1) this is Theorem 1(ii). (Positivity of m was used twice: Z≥-N, and N≤F.)

*Proof of Lemma 4.* Step 1. P(r,c) is even in r, and w is convex on (0,∞). So ∫_0^{2u}w(v)P(u-v,c)dv=∫_0^u[w(u+r)+w(u-r)]P(r,c)dr≥w(u)J, J=∫_{-u}^uP(r,c)dr. Hence it suffices to show N(u,c)≤½w(u)J. If c=1 then J=∞. Let c<1.
Step 2. Put y=2-2c>0, σ=4sinh²(u/2), ς=σ/y, so D²=y+σ. For 0≤r≤u we have 4sinh²(r/2)≤σr²/u², so P(r,c)≥y^{-λ}(1+ςr²/u²)^{-λ}≥y^{-λ}exp(-λςr²/u²) and J≥y^{-λ}u(π/(λς))^{1/2}erf((λς)^{1/2}).
Step 3. Put Q=y/D²=1/(1+ς), M=T(z)/tanh(u/2), τ=1/M. Since 2sinh u/σ=1/tanh(u/2), we have 2T sinh u/D²=M(1-Q), so N=y^{-λ}Q^λ(cosh z-1)(M(1-Q)-1)^+. Suppose N>0 and put v=M(1-Q)-1>0. Then 1-Q=(1+v)τ<1, λς=λ(1-Q)/Q≥λτ, and
 N/(½J)≤(2/u)(cosh z-1)(λ/π)^{1/2}·vQ^{λ-1/2}(1-Q)^{1/2}/erf((λτ)^{1/2}).
Here Q^{λ-1/2}=(1-τ-τv)^{λ-1/2}≤(1-τ)^{λ-1/2}e^{-av} with a=(λ-½)τ/(1-τ), and (1-Q)^{1/2}≤τ^{1/2}(1+v/2), and sup_{v>0}(v+v²/2)e^{-av}≤1/(ea)+2/(e²a²). Using a^{-1}=(1-τ)/((λ-½)τ) for the first term and a≥(λ-½)τ in 1+2/(ea) we get N/(½J)≤hB,
 B=(2/(e√π z))(cosh z-1)·λ^{1/2}/((λ-½)τ^{1/2})·(1-τ)^{λ+1/2}·(1+2/(e(λ-½)τ))/erf((λτ)^{1/2}).
Step 4. Put x=1/(λ+1)∈(0,¼] and t=u/2=zx; τ=tanh t/T. We have cosh z-1=½e^z(1-e^{-z})², 1-tanh t=e^{-t}/cosh t, tanh t/(1-tanh t)=(e^{2t}-1)/2, hence 1-τ=(1-tanh t)(1-½(e^{2t}-1)(1/T-1))≤exp(-t-log cosh t-½(e^{2t}-1)(1/T-1)), and (λ+½)t=z-t/2. Inserting this,
 B≤ĝ(z,x):=(1/(e√π))(1-e^{-z})²T^{1/2}z^{-3/2}·c(x)(t/tanh t)^{1/2}·exp(t/2-z(1-x/2)(log cosh t)/t-z(1-x/2)((e^{2t}-1)/(2t))(1/T-1))·[1+(2/e)T/(z(1-3x/2)(tanh t)/t)]/erf([z(1-x)((tanh t)/t)/T]^{1/2}), c(x)=(1-x)^{1/2}/(1-3x/2).
So Lemma 4 follows from
 (4.5) ĝ(z,x)≤g(z) for all z>0 and 0<x≤¼.

Step 5: proof of (4.5). We use: (tanh t)/t decreases, (log cosh t)/t and (e^{2t}-1)/(2t) increase; log cosh t≥t²/2-t⁴/12≥5t²/12 for 0≤t≤1; t/tanh t≤1+t²/3; c is increasing and convex on [0,¼], c(¼)<1.386, hence c(x)≤1+1.55x.

(a) *½≤z≤40, 0≤x≤¼.* Here ĝ<g is verified by the program `code_C/check_weight.py` in ball arithmetic (subdivision into 14766 boxes; ĝ is extended continuously to x=0; on each box the monotone functions T, tanh t/t, log cosh t/t, (e^{2t}-1)/(2t) are evaluated at the ends, everything else with balls; g is replaced by its value at the
right end). The largest value of ĝ/g is about 0.96 (z≈10, x→0). The program also evaluates Ω.

(b) *0<z≤½.* Then t≤⅛. As T≤z/3, 1/T-1≥3/z-1, and z(1-x/2)(e^{2t}-1)/(2t)≥7z/8; so the last exponential is at most exp(-⅞(3-z))≤e^{-2.18}<0.1131. Further (1-e^{-z})²T^{1/2}z^{-3/2}≤z/√3≤0.2887, c≤1.386, (t/tanh t)^{1/2}e^{t/2}≤1.07, the square bracket is at most 1+0.736/(3·0.625·0.994)<1.396, and the argument of erf² is at least 3·¾·0.994>2.23, erf>0.965.
With 1/(e√π)<0.2076 we get ĝ<0.2076·0.2887·0.1131·1.386·1.07·1.396/0.965<0.0146, while g(z)≥g(½)>0.0244.

(c) *z≥40, t≤1.* Then x≤t/40≤1/40, and the exponent is at most t/2-z(1-x/2)·5t/12≤t/2-16.4t. With (t/tanh t)^{1/2}≤e^{t²/6}≤e^{t/6} and c(x)≤e^{1.55t/40} the product c(x)(t/tanh t)^{1/2}exp(…) is at most 1. The bracket is at most 1+0.736/(40·0.9625·0.7615)<1.026, and erf>0.9999. So ĝ<0.2076·1.027·z^{-3/2}<0.214z^{-3/2}<g(z).

(d) *z≥40, t≥1.* The exponent is at most t/2-(7/8)·0.4337z with t≤z/4, that is, at most -0.254z; (t/tanh t)^{1/2}≤(z/3)^{1/2}; since z(tanh t)/t≥4tanh(z/4)>3.99, the bracket is at most 1+0.736/(0.625·3.99)<1.3 and the argument of erf is at least (¾·3.99)^{1/2}>1.72, erf>0.98. So ĝ<0.2076z^{-3/2}·1.386·(z/3)^{1/2}e^{-0.254z}·1.3/0.98<g(z). ∎

*Remarks.* 1. The estimate has room; for κ≤(s-1)/2 and s large the needed Ω is about 0.25 by the same formulas, for κ=1+s/3 it is below 0.02 [numerical]. 2. Test of Theorem 1(ii) [numerical]: `code_C/sanity_positive_measures.py` minimizes Q/𝓔 over N≤8 clusters with arbitrary radii, directions (Gram matrices) and positive masses for s=7,…,81; the minimum found is always above 1-ϑ,
while for signed masses it is negative (down to -100).

### 4.4 Cut-off

Fix φ: [0,∞)→[0,1], φ=1 on [0,1], φ=0 on [2,∞), |φ'|≤1. For a measure ν and x∈R^d, R>0 put a_R(x)=∫|x-y|^{-s}min(1,|x-y|/R)dν(y).

**Lemma 5.** Let ν≠0 be admissible and reflectionless, ∫(1+|x|)^{-s}dν<∞ and liminf_{R→∞}ν(B(0,R))^{-1}∫_{B(0,2R)}a_Rdν=0. Then 𝓑°_ν(X):=½∬K(x-y)·(X(x)-X(y))dν(x)dν(y)=0 for *every* Lipschitz field X with compact support.
*Proof.* The integral converges absolutely (near the diagonal by the local energy, at infinity by ∫|y|^{-s}dν). It differs from 𝓑_ν(X) by V·∫X dν with V=∫_{A^c}K(-y)dν(y). So 𝓑°_ν vanishes on all X with ∫X dν=0, hence 𝓑°_ν(X)=V_0·∫X dν with a constant vector V_0. For X=V_0φ(|x|/R) we have |X(x)-X(y)|≤|V_0|min(1,|x-y|/R), and this is 0 if x,y∉B(0,2R).
So |V_0|²ν(B(0,R))≤|V_0|∫_{B(0,2R)}a_Rdν, and V_0=0. ∎

**Lemma 6 (cut-off inequality).** Let ν be as in Lemma 5, and let κ and η>0 be such that Q_p(μ)≥η𝓔_p(μ) for all positive μ as in Theorem 1. Then for almost every p∈R^d (Lebesgue measure) and all R>0
 η𝓔_p(φ_{p,R}ν) ≤ C(E_1+E_2), φ_{p,R}(x)=φ(|x-p|/R), C=C(s,κ),
 E_1=R^{1-κ}∫_{R/2≤|x-p|≤2R}a_R(x)dν(x), E_2=∫_{|x-p|<R/2}|x-p|^{1-κ}dν(x)·∫_{|y-p|>R}|y-p|^{-s}dν(y).
*Proof.* Let U_1(x)=∫|x-y|^{1-s}min(1,1/|x-y|)dν(y); U_1ν is a Radon measure. For almost every p there is C_p with ν(B(p,ε))+∫_{B(p,ε)}U_1dν≤C_pε^d for 0<ε≤1 (differentiation of measures). Fix such p, let 0<ε<min(1,R/8), ψ(x)=φ_{p,R}(x)(1-φ(|x-p|/ε)). The field ψ²X_p is Lipschitz with compact support. By Lemma 5 and the identity
 ψ(x)²X(x)-ψ(y)²X(y)=ψ(x)ψ(y)(X(x)-X(y))+(ψ(x)-ψ(y))(ψ(x)X(x)+ψ(y)X(y)) (X=X_p)
we get 0=2𝓑°_ν(ψ²X_p)=Q_p(ψν)+E with |E|≤2∬|ψ(x)-ψ(y)||x-y|^{-s}ψ(x)|X_p(x)|dν(x)dν(y). Since |ψ(x)-ψ(y)|≤|φ_{p,R}(x)-φ_{p,R}(y)|+|φ_{p,ε}(x)-φ_{p,ε}(y)|, there are two contributions.
Scale R: if |x-p|≥R/2, then |X_p(x)|≤CR^{1-κ} on supp ψ and the difference is at most min(1,|x-y|/R); this gives CE_1. If |x-p|<R/2, the difference vanishes unless |y-p|>R, and then |x-y|≥|y-p|/2; this gives CE_2.
Scale ε: if ε≤|x-p|≤4ε, the contribution is at most Cε^{1-κ}·ε^{-1}∫_{B(p,4ε)}U_1dν≤C_pε^{d-κ}. If |x-p|>4ε, then |y-p|≤2ε and |x-y|≥|x-p|/2, so it is at most C∫_{|x-p|>4ε}|x-p|^{1-κ-s}dν(x)·ν(B(p,2ε))≤C_p(1+ε^{d+1-κ-s})ε^d. As κ<s-1<d-1 (or κ=(s+1)/2≤s-1), both tend to 0 as ε→0.
Theorem 1 applies to ψν (after the translation by p), so η𝓔_p(ψν)≤|E|; let ε→0. ∎

### 4.5 Proof of Theorem 2

Write θ(x,r)=ν(B(x,r))/r^s, W=W(ν)<∞, ν≠0. ν is admissible: ∫_{|x-y|<1}|x-y|^{1-s}dν(y)≤C∫_0^2θ(x,r)dr and ∫_B∫_0^2θ dr dν≤(2ν(B)W)^{1/2}·√2; the decay at infinity follows from (W1). ν has no atoms.
(W1) *ν(B(p,r))=o(r^{2s/3}) as r→∞, for every p.* For x∈B(p,r), ϱ≥2r we have B(x,ϱ)⊃B(p,r); so ν(B(p,r))³(4r)^{-2s}log 2≤∫∫_{2r}^∞θ²(dϱ/ϱ)dν→0. Put ε(r)=sup_{r'≥r}ν(B(p,r'))r'^{-2s/3}; ε(r)→0. In particular ∫(1+|x|)^{-s}dν<∞ and ∫_{|y-p|>R}|y-p|^{-s}dν≤Cε(R)R^{-s/3}.
(W2) *a_R(x)≤C∫_0^∞θ(x,r)min(1,r/R)dr/r*, because |x-y|^{-s}min(1,|x-y|/R)≤C∫_{|x-y|}^{2|x-y|}r^{-s}min(1,r/R)dr/r.
(W3) *For every p: ∫_{B(p,2R)}a_Rdν≤Cω(R)^{1/2}ν(B(p,2R))^{1/2}+Cε(R)R^{-s/3}ν(B(p,2R)), ω(R)=∫∫_0^Rθ²(r/R)(dr/r)dν→0.* The part r≤R of (W2) is at most (∫_0^Rθ²(r/R)dr/r)^{1/2} by Cauchy–Schwarz; integrate and use Cauchy–Schwarz again. For r>R and x∈B(p,2R), θ(x,r)≤ν(B(p,3r))r^{-s}≤Cε(R)r^{-s/3}. ω(R)→0 by dominated convergence.
The assumptions of Lemma 5 hold: by (W1) there are arbitrarily large R with ν(B(0,2R))≤2^sν(B(0,R)), and for these R the quotient in Lemma 5 is at most C(ω(R)/ν(B(0,R)))^{1/2}+Cε(R)R^{-s/3}→0.

*s>3.* Take κ=1+s/3 if 3<s<9 (then κ<4 and κ<s-1) and κ=(s+1)/2 if s≥9; so Theorem 1 applies and κ≥1+s/3. Fix p as in Lemma 6. By (W1) and (W3), E_1≤CR^{1-κ}[ω(R)^{1/2}ε(R)^{1/2}R^{s/3}+ε(R)²R^{s/3}]→0. Since p is typical and 1-κ+2s/3>0,
∫_{|x-p|<R/2}|x-p|^{1-κ}dν≤C_p(1+R^{1-κ+2s/3}) for R≥1, so E_2≤C_pε(R)(R^{-s/3}+R^{1-κ+s/3})→0. As 𝓔_p(φ_{p,R}ν) does not decrease in R, Lemma 6 gives 𝓔_p(ν)=0, that is, ν=0: a contradiction. ∎

*1<s≤3, ν Λ-nice.* For these s the quadratic form of the three-point identity on the sheet of N041 is non-negative in every dimension (step 3(α) there), and for finite measures μ with μ(B(x,r))≤Λr^s and W(μ)<∞ the identity (I) holds without error term (Remark after step 6 there). Hence for μ=ν_R=φ_{0,R}ν the square functions of step 4 there satisfy
∬_0^∞|S_rν_R|²(dr/r)dν_R≤C lim_{ε→0}∫|R_εν_R|²dν_R, and R_εν_R converges in L²(ν_R). For a Lipschitz field X with compact support, Lemma 5 for φ_{0,R}²X gives lim_ε∫X·R_εν_Rdν_R=∫X·f_Rdν_R, f_R(x)=∫K(x-y)(φ_{0,R}(y)-φ_{0,R}(x))dν(y). So the limit is f_R, |f_R|≤a_R, and ∫_{B(0,2R)}a_R²dν≤Cω(R)+Cε(R)³→0
by (W2) as in (W3). Therefore S_rν(x)=0 for ν-almost every x and all r>0, and by step 5 there ν is a point mass or c𝓗^s on an s-plane; both have infinite Wolff energy. ∎

### 4.6 Proof of Theorem 3

Let 2<s<d, and let ν≠0 be Λ-nice and reflectionless. Let s/2<g<g_s and suppose that ν(B(0,R))≤C_0R^g for all R≥1. Choose κ with g<κ<g_s if s≤7, and κ=(s+1)/2 if s>7. Then κ<s-1, Theorem 1 applies, and
 (4.6) κ≤s+½-(s+¼)^{1/2}, equivalently (κ/s)(s+1-κ)≤s-κ
(for s≥7 because s²-4s-1≥0). Put β=(s-1+κ)/2 and δ=s-β=(s+1-κ)/2>1. For ϱ≥1 let A(ϱ)=sup{r^{-β}ν(B(x,r)): |x|≤ϱ, 0<r≤ϱ}; A is non-decreasing, A(ϱ)≤Λϱ^δ, and A(ϱ)≥a_0>0 for ϱ≥ϱ_0. Below C depends on everything except ϱ.

*Lemma 5 applies.* ∫(1+|x|)^{-s}dν<∞ because g<s. For |x|≤2R, a_R(x)≤CR^{-1}∫_0^{2R}min(Λ,CR^gr^{-s})dr+C∑_{i≥0}(2^iR)^{-s}ν(B(0,2^{i+2}R))≤C(R^{g/s-1}+R^{g-s})→0 (here s>1 is used), and ν(B(0,2R))≤2^sν(B(0,R)) for arbitrarily large R.

*A recursion.* Let ϱ≥1, and choose |x_0|≤ϱ, r_0≤ϱ with r_0^{-β}ν(B(x_0,r_0))≥½A(ϱ), and p as in Lemma 6 with |p-x_0|<r_0. Put R=2ϱ. Then B(x_0,r_0)⊂B(p,2r_0) and φ_{p,R}=1 there, so
 𝓔_p(φ_{p,R}ν)≥(2r_0)^{-κ}(4r_0)^{1-s}ν(B(x_0,r_0))²≥cA(ϱ)².
E_1: let |x-p|≤2R; then |x|≤6ϱ and ν(B(x,r))≤min(Λr^s,A(6ϱ)r^β) for r≤2R. So a_R(x)≤CR^{-1}∫_0^{2R}min(Λ,A(6ϱ)r^{-δ})dr+CR^{g-s}≤Cϱ^{-1}(1+A(6ϱ)^{1/δ}), because δ>1 and g<κ<s-1. Hence E_1≤Cϱ^{1-κ}ϱ^g·ϱ^{-1}(1+A(6ϱ)^{1/δ}).
E_2: for r≤R/2 we have ν(B(p,r))≤min(Λr^s,Cϱ^g), so the first factor of E_2 is at most C∑_{r=2^{-i}R}min(Λr^{s+1-κ},Cϱ^gr^{1-κ})≤Cϱ^{(g/s)(s+1-κ)} (1<κ<s+1), and the second one is at most Cϱ^{g-s}. By (4.6) and g<κ, E_2≤Cϱ^{(s-κ)+g-s}=Cϱ^{g-κ}.
With Lemma 6: A(ϱ)²≤Cϱ^{-(κ-g)}(1+A(6ϱ)^{1/δ}) for all ϱ≥1.

*Contradiction.* Since A(ϱ)≥a_0 for ϱ≥ϱ_0, the recursion shows first that A(6ϱ)→∞, and then A(6ϱ)≥cϱ^{δ(κ-g)}A(ϱ)^{2δ}≥A(ϱ)^{2δ} for all large ϱ. As 2δ>2, log A(6^jϱ_1) grows at least like 2^j. But log A(6^jϱ_1)≤δj log 6+C. So ν(B(0,R))≤C_0R^g for all R≥1 is impossible. As g<g_s was arbitrary (above s/2), Theorem 3 follows; g_s>s/2 because
(s+1)/2>(s+¼)^{1/2} for s>2. ∎

### 4.7 Proof of Theorem 4

*Set-up.* The inequality is homogeneous of degree 3 in μ, so we may take Λ=1. If it fails, there are finite measures μ_j with μ_j(B(x,r))≤r^s and numbers δ_j>0 with
 W_j:=∫∫_{δ_j}^∞θ_{μ_j}(x,r)²(dr/r)dμ_j(x) ≥ (j/2)(∫|R_{δ_j}μ_j|²dμ_j+μ_j(R^d)).
(Take ε_k→0 along which the lower limit is attained; for large k the integral ∫|R_{ε_k}μ_j|² is at most the lower limit plus μ_j(R^d), and the truncated Wolff energy is large by monotone convergence.) θ_{μ_j}≤2^s, and W_j<∞. Write μ, δ, θ, W for μ_j, δ_j, θ_{μ_j}, W_j, and m(x,r)=r^sθ(x,r)≥μ(B(x,r)).
Choose (x,r) with the probability law W^{-1}θ(x,r)²1_{r>δ}(dr/r)dμ(x), and let P_j be the law of ν=ν_{x,r}, ν_{x,r}(A)=μ(x+rA)/m(x,r). Then θ_ν(y,ρ)=θ(x+ry,ρr)/θ(x,r) and θ_ν(0,1)=1. E_j is the expectation. For N>1, the probability of {r≤Nδ} is at most C(log N)μ(R^d)/W→0 as j→∞. (4.7)

*Moments.* Substituting ρr for r one gets E_j[θ_ν(0,ρ)²1_{ρr>δ}]≤1 for every ρ>0. In particular for R≥1
 (4.8) E_jν(B(0,R))²≤R^{2s}, E_j∫_{|y|>R}|y|^{-s-1}dν≤∑_{i≥0}(2^iR)^{-s-1}(2^{i+1}R)^s≤C/R.
For R≥1, ρ≤R, Fubini and the Cauchy–Schwarz inequality give
 E_j∫_{B(0,R)}θ_ν(y,ρ)1_{ρr>δ}dν(y)=W^{-1}∫∫1_{r>δ,ρr>δ}θ(y',ρr)r^{-s}μ(B(y',Rr))dμ(y')dr/r≤R^s, and since |z|^{1-s}≤C∫_{|z|}^{2|z|}ρ^{-s}dρ,
 (4.9) E_j∬_{B(0,R)²}1{δ/r<|y-z|<a}|y-z|^{1-s}dν(y)dν(z)≤CR^sa (0<a≤1).
By (4.8) the laws P_j are tight on the Polish space 𝓜 of Radon measures with the vague topology; pass to a subsequence with P_j→P. By (4.7), (4.8), (4.9) and lower semicontinuity the bounds (4.8), (4.9) hold for P with δ=0. So P-almost surely ν is admissible, and θ_ν(0,1)=1.

**Lemma 9 (Bessel inequality).** Let μ be a finite measure, R,L≥1, G⊂{(x,r): μ(B(x,8Rr))≤Lm(x,r)}, and for (x,r)∈G let ψ_{x,r} be functions (measurable in all variables) with support in B(x,Rr), |ψ_{x,r}|≤1/m(x,r), Lipschitz constant at most 1/(r m(x,r)) and ∫ψ_{x,r}dμ=0. Then
∫∫_G|∫gψ_{x,r}dμ|²dμ(x)dr/r≤C(d,R,L)∫|g|²dμ for g∈L²(μ).
*Proof.* Let H be the modulus of ∫ψ_{x,r}ψ_{x',r'}dμ. If r'≤r, then H=0 unless |x-x'|≤2Rr, and because of ∫ψ_{x',r'}dμ=0, H≤(Rr'/(r m(x,r)))·μ(B(x',Rr'))/m(x',r')≤RL(r'/r)/m(x,r). So ∫∫_{r'≤r}H dμ(x')dr'/r'≤RLμ(B(x,2Rr))/m(x,r)≤RL². If r'>r, then H≤RL(r/r')/m(x',r') and |x-x'|≤2Rr'; cover B(x,2Rr') by C(d,R) balls B_i of
radius r'/2; ∫_{B_i}dμ(x')/μ(B(x',r'))≤1; so this part is at most C(d,R)L. By Schur's test and duality the claim follows. ∎

*P-almost every ν is reflectionless.* Let X be a Lipschitz field with support in B(0,R), R≥3, and χ: R^d→[0,1] a Lipschitz function with χ(y)≥η(|y|) and support in B(0,3). Then ∫χdν≥θ_ν(0,1)=1. Put X^ν=X-χ·∫X dν/∫χdν; so ∫X^νdν=0, and X^ν=X if ∫X dν=0. On the event G={ν(B(0,8R))≤L} the functions X^ν((·-x)/r)/m(x,r) are, up to a factor C(X,L), as in Lemma 9.
With R^{(ε)}ν(y)=∫_{|y-z|>ε}K(y-z)dν(z) we have R^{(δ/r)}ν(y)=R_δμ(x+ry)/θ(x,r). Hence
 E_j[1_G|∫X^ν·R^{(δ/r)}ν dν|²]=W^{-1}∫∫_G|∫X^ν((y'-x)/r)·R_δμ(y')dμ(y')|²m(x,r)^{-2}dμ(x)dr/r≤C(X,L)W^{-1}∫|R_δμ|²dμ→0.
Here ∫X^ν·R^{(ε)}νdν=½∬_{|y-z|>ε}K(y-z)·(X^ν(y)-X^ν(z))dνdν. For 0<a<1, b>4R let k be a continuous function with k=1 on [2a,b], k=0 on [0,a]∪[2b,∞), and 𝓑'_ν=½∬k(|y-z|)K(y-z)·(X^ν(y)-X^ν(z))dνdν, a continuous function of ν on {∫χdν≥1}. By (4.9), and by (4.8) together with ∫X^νdν=0 (subtract the value at y=0), 𝓑'_ν differs from
the truncated integral, and under P from 𝓑_ν(X^ν), by at most C(X,L)(a+1/b) in L¹ on G (for the first statement use (4.7)). With a continuous function 0≤ζ(ν)≤1_G it follows, letting j→∞ and then a→0, b→∞, that E_P[ζ min(1,|𝓑_ν(X^ν)|)]=0. Let L→∞ and let X run through a countable family that is dense in the following sense: every
Lipschitz field with compact support is a uniform limit of members with supports in a common ball and bounded Lipschitz constants. By dominated convergence P-almost surely 𝓑_ν(X^ν)=0 for all X, that is, ν is reflectionless.

*0∈supp ν.* Let 0<ρ<1. We show P_j{θ_ν(0,ρ)<ε, ρr>δ}≤C_ρε. For fixed r let S={x: m(x,ρr)<ερ^sm(x,r)}. Cover R^d by balls B_i of radius ρr/2 with bounded overlap. If x∈S∩B_i, then μ(B_i)≤m(x,ρr)≤εm(x,r)≤Cr^s·εΘ_i with Θ_i=r^{-s}μ(B_i*), B_i* the ball of radius 3r with the same centre, and θ(x,r)≤Θ_i. So ∫_Sθ(x,r)²dμ≤∑_iμ(B_i)Θ_i²1{S∩B_i≠∅}≤Cεr^s∑_iΘ_i³
≤C_ρεr^s∑_kΘ'_k³, where the last sum is over a cover by balls of radius r with bounded overlap and Θ'_k=r^{-s}μ(ball of radius 4r), and r^s∑_kΘ'_k³≤C∫θ(x,8r)²dμ(x). Integrate over dr/r and divide by W. The set {θ_ν(0,ρ)<ε} is open, so P{θ_ν(0,ρ)<ε}≤C_ρε by (4.7), and P{θ_ν(0,ρ)=0}=0. For ρ≥1, θ_ν(0,ρ)≥ρ^{-s}θ_ν(0,1)>0, since η is non-increasing.

*(I1).* For bounded continuous G≥0, substitution of ρr for r gives E_j[G(S_ρν)θ_ν(0,ρ)²]=W^{-1}∫∫_{r>ρδ}G(ν_{x,r})θ(x,r)²(dr/r)dμ, which differs from E_j[G(ν)] by at most C|log ρ|·sup G·μ(R^d)/W→0. The function G(S_ρν)θ_ν(0,ρ)² (:=0 if θ_ν(0,ρ)=0) is continuous and non-negative; by Fatou's lemma for weak convergence
E_P[G(S_ρν)θ_ν(0,ρ)²]≤E_P[G(ν)], first for bounded continuous and then for all measurable G≥0. Apply this to G_1(ν)=G(S_{1/ρ}ν)θ_ν(0,1/ρ)². Since θ_{S_ρν}(0,1/ρ)=1/θ_ν(0,ρ) and S_{1/ρ}S_ρν=ν, we have G_1(S_ρν)θ_ν(0,ρ)²=G(ν) almost surely, and so E_P[G(ν)]≤E_P[G(S_{1/ρ}ν)θ_ν(0,1/ρ)²]≤E_P[G(ν)]. This is (I1), as ρ>0 is arbitrary.

*(I2).* Let G(ν,y)≥0 be bounded and continuous, G=0 for |y|>R. Writing y'=x+ry and exchanging the roles of x and y',
 E_j∫G(ν,y)dν(y)=W^{-1}∫∫∫G(ν_{x,r},(y'-x)/r)θ(x,r)r^{-s}dμ(x)dμ(y')dr/r=E_j∫G(τ_yν,-y)θ_ν(y,1)dν(y),
because for x=y'+rz we have ν_{x,r}=τ_zν_{y',r}, θ(x,r)=θ(y',r)θ_{ν_{y',r}}(z,1). The left integrand is continuous in ν and at most Cν(B(0,R)), so by (4.8) the left side converges to E_P∫G dν; the right integrand is continuous in ν and non-negative; so E_P∫G(τ_yν,-y)θ_ν(y,1)dν(y)≤E_P∫G(ν,y)dν(y), first for such G and then for all measurable G≥0.
Apply this to G_1(ν,y)=G(τ_yν,-y)θ_ν(y,1): since τ_{-y}τ_yν=ν and θ_{τ_yν}(-y,1)θ_ν(y,1)=θ_ν(0,1)=1 if θ_ν(y,1)>0, which holds for ν-almost every y, we get the opposite inequality.

*(I3)* follows from Theorem 2: an admissible reflectionless ν with W(ν)<∞ is 0 if s>3, but θ_ν(0,1)=1.

*Consequences.* On the sheet of N041 the parts (b), (c) and N045 are derived from inequality (a) for the pair (s,d) alone, for s∉Z. ∎

### 4.8 Two elementary facts used in the discussion

**Lemma 7 (energy tensor) [proved].** Let 1<s<d and let ν be a finite signed measure with ∬|x-y|^{1-s}d|ν|d|ν|<∞. For every bounded Borel field a: R^d→R^d
 ∬(a(x)·(x-y))(a(y)·(x-y))|x-y|^{-s-1}dνdν ≤ (1/(s-1))∬a(x)·a(y)|x-y|^{1-s}dνdν.
In particular 𝖳=∬(x-y)⊗(x-y)|x-y|^{-s-1}dνdν satisfies 𝖳≤(tr 𝖳/(s-1))I.
*Proof.* The matrix kernel |z|^{1-s}(I/(s-1)-ẑ⊗ẑ) is ((s-1)(3-s))^{-1}D²|z|^{3-s} (for s=3: ½D²log|z|), and its Fourier transform is c_s(d-s+1)(s-1)^{-1}|ξ|^{s-1-d}ξ̂⊗ξ̂, where c_s|ξ|^{s-1-d}, c_s>0, is the transform of |z|^{1-s}. It is positive semidefinite. (Regularize ν by convolution with a Gaussian.) ∎

**Lemma 8 (identity at regular points) [proved].** Let k be an integer, k-1<s<k+1, and let ν be reflectionless with ∫(1+|x|)^{-s-1}dν<∞. Suppose that near x_0∈supp ν we have ν=f𝓗^k|_M with a k-dimensional C^3 surface M and f∈C^2, f>0. Let T be the tangent space at x_0, D_r=ν(B(x_0,r))/(ω_kr^k), ω_k the volume of the unit ball of R^k, and
Q=∫|P_{T^⊥}(y-x_0)|²|y-x_0|^{-s-3}dν(y)∈[0,∞). Then ∫_0^∞(D_r-f(x_0))r^{k-s-2}dr=Q/(ω_k(s+1-k))≥0, with equality only if supp ν⊂x_0+T.
*Proof.* The renormalized field R(x)=∫[K(x-y)-K(x_0-y)]dν(y) (principal value) is constant on M near x_0, because ν is reflectionless and f>0. Differentiate along v∈T at x_0: f.p.∫[v-(s+1)ẑ(ẑ·v)]|z|^{-s-1}dν(y)=0, z=y-x_0, where f.p. means: integrate over |z|>ε, subtract the term proportional to f(x_0)ε^{k-s-1}, let ε→0. Sum over an orthonormal basis of T:
f.p.∫[k-(s+1)|P_Tẑ|²]|z|^{-s-1}dν=0, that is, (s+1-k)f.p.∫|z|^{-s-1}dν=(s+1)Q. Finally f.p.∫|z|^{-s-1}dν=(s+1)ω_k∫_0^∞(D_r-f(x_0))r^{k-s-2}dr. ∎ (So at every regular point the k-dimensional density at larger scales is on average at least the infinitesimal density. It has not been used further.)

## 5. Bearing on the problems

### 5.1 What is new for the sheets
* N055 (growth): the version of Question 10.4 for a sequence of radii now has the answer yes for all s>2, s integer or not, in every dimension; before, 8≤s<d-7 (d≥20) and s=2 were open. Only s=2 (d≥4) is left. The version for all large R is not touched. (Theorem 3 gives g<(s+1)/2 for s≥7 in all dimensions; the previous result (iii) on the sheet needed s≥d-7.)
* N052(a), N041, N045: Theorem 2 excludes, in all dimensions, the simplest possible obstruction to the Mateu–Prat–Verdera conjecture. Proposition 10.2 of Jaye–Nazarov II excludes reflectionless measures of finite Riesz energy ∬|x-y|^{1-s}; for a nice measure with ν(B(0,R))≈R^g finite Riesz energy means g<(s-1)/2, finite Wolff energy means g<2s/3.
* For the pairs for which N041 is proved on the sheet, Theorem 2 for s∉Z also follows from the estimate there; for the other pairs it is new.
* For the entropy line (constructor B) Theorem 4 says which random measures have to be excluded, see 5.3.

### 5.2 Why finite Wolff energy is the critical case [heuristic]
Suppose ν≠0 were Λ-nice, reflectionless with W(ν)<∞, ν(B(0,R))≈R^g, so g<2s/3. Cut ν off at a large radius R. The mean square of the Riesz transform of the truncated measure, per unit mass, is about R^{2(g-s)} (it comes from the edge), its Wolff energy per unit mass is about R^{-g}. Replace small pieces of a smooth measure of low density by small copies of
truncated ν, smooth them at a much smaller scale, and repeat J times. The errors of different generations are almost orthogonal, so one expects ∫|Rμ|²dμ≲(1+JR^{2(g-s)})μ(R^d), while the Wolff energy is about JR^{-g}μ(R^d). As 2(s-g)>g, J=R^{2(s-g)} makes the quotient unbounded, contradicting N041; with radii R_j such that ∑R_j^{-g}=∞ and ∑R_j^{2(g-s)}<∞
almost every point would see density ≈1 at infinitely many scales, contradicting N045. So Theorem 2 is a necessary condition for both conjectures; it holds.

### 5.3 What the reduction says about functionals like the entropy
In Theorem 4 the pairs (x,r) are weighted with θ(x,r)²dμ dr/r. This weight is forced: the error of being reflectionless at (x,r) is osc_r(R_δμ)(x)/θ(x,r), and only ∫∫osc²(dr/r)dμ≤C∫|R_δμ|²dμ is available, so a weight θ^q gives an error that tends to 0 only for q≥2 (for q>2 one needs ∫∫θ^q=∞, which is available for N045 but not for N041).
Consequently a functional whose first variation is quadratic in ν and has weight θ^1, like the Shannon entropy ∫F_tlog F_t, or E R(X_0)·(X_0-m_t) for the un-normalized law, excludes only measures that are stationary in the scale without weight. To get N041 from a strict inequality for random measures one needs it for the laws P above: E_P of a functional that is
homogeneous of degree 0 in ν after the normalization θ_ν(0,1)=1; written with un-normalized measures this is a cubic quantity such as the first variation of ∫F_t³ (Rényi order 3), or ∫θ·R·(x-m_r)/r. For N045 every order q+1≥3 is admissible, including the limit q=∞ (points of maximal density).

## 6. What remains for N041, N045 (and N050, N058)

Let (s,d) be a pair that is open on the sheet, s∉Z, and suppose N041(a) fails. By Theorems 2 and 4 there is a law P as in Theorem 4 with W(ν)=∞ almost surely. The zoom S_ρ acts on (𝓜,P) as a non-singular flow with density θ_ν(0,ρ)². Two kinds of behaviour are left:
(A) *recurrent*: ∫_0^∞θ_ν(0,r)²dr/r=∞; the measure returns to the same normalized density at infinitely many scales;
(B) *transient at typical points, but not a bubble*: ∫_0^∞θ_ν(0,r)²dr/r<∞ for typical points, W(ν)=∞; at a typical point the density has a peak and decays both when one zooms in and when one zooms out, and the high densities are produced again and again at rare places (a cascade).
Theorem 1 gives in case (B) only the bound that the density cannot increase faster than like r^{-(s+1-κ)/2} when one zooms in (κ=(s+1)/2).
*The smallest missing statement for (A):* every reflectionless ν with W(ν)=∞ of type (A) has some normalized blow-up that is a multiple of 𝓗^k on a k-plane, k=⌈s⌉ (then the flatness improvement of the N046 preprint, applied with k-planes, should force density →0 at typical points, against recurrence; for AD-regular ν this is Vihtilä's argument).
The obstacle is that at the special points used there (points where a hole touches the support) the measure can be arbitrarily light; see the log, item L2.
*A warning for (A):* every inequality for pairs or triples of points that is sharp for planes is also sharp for the "s-planes with real s", so it cannot see that s is not an integer, and positivity of ν does not help there (Section 3, Remark). Theorem 1 works because it is not sharp for planes.

## 7. Literature

Read: the sheets N041, N045, N046, N050, N051, N052, N055, N058 and the check of the N046 preprint in `catalog/recheck/deep_check_N046_A.md`; abstracts and relevant parts of B. Jaye, F. Nazarov, *Reflectionless measures for Calderón–Zygmund operators II* (arXiv:1507.08329; §2.3, §9.2, §10 with Lemma 10.1, Proposition 10.2, Question 10.4);
S. Eilertsen, *On weighted fractional integral inequalities*, J. Funct. Anal. 185 (2001), 342–366 (weighted positivity of (-Δ)^λ and of the form with ∇u·x for signed functions; failure in high dimensions); L. Chen, H. Liu, H. Liu, arXiv:2609.32179 (rigidity for integer dimension under finite *orthogonal* energy or flatness at infinity; no overlap).
Searches (29 December 2026): Riesz energy and radial expansion, weighted positivity for positive measures, reflectionless measures and Wolff energy, growth at infinity. Verdicts:
Theorem 1(i): the positivity for κ≤4 in every dimension is known in the project (sheet N055, second theorem); the short proof with the explicit constant for κ=4 is new as far as we can tell. Theorem 1(ii) (positive measures, κ=(s+1)/2, all dimensions): NEW AS FAR AS WE CAN TELL. Theorem 2: NEW AS FAR AS WE CAN TELL (for s in (d-1,d) contained in
Jaye–Nazarov II; for the pairs settled on the sheet of N041 it follows from the estimate there). Theorem 3: new for 8≤s<d-7 as far as we can tell; the localization follows the pattern of the proof of the second theorem on the sheet of N055. Theorem 4: the use of random tangent measures with a density cocycle for this problem is new as far as we can tell; compactness arguments with one
limit measure are in Jaye–Nazarov I, II. Credit: definition and basic theory of reflectionless measures: Jaye–Nazarov; weighted positivity by the Mellin transform and spherical harmonics: Eilertsen, Maz'ya; scenery flows and invariance under change of the base point: Furstenberg, Hochman.

## 8. Steps an auditor should attack

1. Section 4.3, Lemma 4, Steps 1–4: the convexity argument for w, the lower bound for J, the bookkeeping from N/(½J) to ĝ. The program checks only (4.5).
2. Lemma 2 and the passage ρ↑1 in Lemma 1(b); positivity of μ enters only through N≤F and Z≥-N.
3. Lemma 6: the choice of p (almost every point), the two cut-offs, the estimate |E|≤C(E_1+E_2)+o(1).
4. Section 4.5: (W3) and the exponents; κ≥1+s/3 is used exactly there. For s≤3 the proof relies on the sheet of N041.
5. Section 4.6: condition (4.6) and the recursion for A.
6. Section 4.7: the Bessel inequality on G, the limit of the pairings, equality in (I1), (I2) by the involution argument.

## 9. Proposed sheet text (LaTeX, for N055; one sentence for N041, N045, N052)

```latex
\begin{theorem*}[all dimensions]
Let $d\ge3$, $2<s<d$, and let $\mu\neq0$ be a $\Lambda$-nice reflectionless measure for the $s$-Riesz transform in $\R^d$. Then
$\limsup_{R\to\infty}R^{-g}\mu(B(0,R))=\infty$ for every $g<\frac{s+1}2$ if $s\ge7$, and for every
$g<\min\{4,\,s+\frac12-\sqrt{s+\frac14}\}$ if $2<s\le7$. In particular there are $\varepsilon=\varepsilon(s)>0$ and $R_j\to\infty$ with
$\mu(B(0,R_j))\ge R_j^{s/2+\varepsilon}$, for every $s>2$, integer or not.
\end{theorem*}
\begin{theorem*}[infinite Wolff energy]
Let $1<s<d$ and let $\mu\ne0$ be a $\Lambda$-nice reflectionless measure. Then $\int\int_0^\infty\bigl(\frac{\mu(B(x,r))}{r^s}\bigr)^2\frac{dr}r\,d\mu(x)=\infty$.
\end{theorem*}
\noindent\emph{Main idea.} Let $\lambda=\frac{s-1}2$, $0<\kappa<s-1$ and $X_p(x)=|x-p|^{-\kappa}(x-p)$. For signed measures the form
$Q_p(\nu)=\iint(X_p(x)-X_p(y))\cdot K(x-y)\,d\nu\,d\nu$ is indefinite in high dimensions if $\kappa>4$. For \emph{positive} measures and $\kappa=\frac{s+1}2$, $s\ge7$,
\[ Q_p(\nu)\ge\eta_s\iint(|x-p||y-p|)^{-\kappa/2}|x-y|^{1-s}\,d\nu\,d\nu,\qquad \eta_s\ge0.028,\quad\text{in every dimension.}\]
With $u=\log\frac{|x-p|}{|y-p|}$, $c=\cos\angle(x-p,y-p)$ and $P=(2\cosh u-2c)^{-\lambda}$ the kernel of $Q_p$ is $\cosh(\frac{\kappa u}2)P+\frac1\lambda\sinh(\frac{\kappa u}2)\partial_uP$. It is the sum of
$P+\frac{\kappa u}{s-1}\partial_uP\ge(1-\frac\kappa{s-1})P$ (as quadratic forms), of a pointwise non-negative kernel, and of a kernel that is dominated by a superposition of translates of $P$ in $u$ with total mass less than $0.305$; translates of $P$ are at most $P$ as quadratic forms.
```
For N041/N045: "No nonzero reflectionless measure has finite Wolff energy, in all dimensions (Theorem 2 of `riesz-all-dimensions-3`); such a measure would be the simplest obstruction to the conjecture. If the conjecture fails for (s,d), there is a random reflectionless measure, stationary under dilations and change of the base point with the weight (density)², with infinite Wolff energy."

## 10. Lines tried, and where they stop

**L1. Intrinsic jump process (line 1 of the task) [fails: no information for totally disconnected supports].** The jumps shorter than ρ see a diffusion only if clusters of scale ρ percolate; for a set with gaps at all scales the effective diffusivity of the truncated process is 0, so nothing splits off, and "martingale + reversible + scaling" is satisfied by every
reflectionless measure. For AD-regular ν the contradiction (Vihtilä) comes from special points, not from typical points of the process.

**L2. Dimension reduction without a lower density bound (lines 2 and 5) [fails: light special points].** Normalized blow-ups at a point where a hole touches the support exist only with growth control; if the density decays there like r^β, β>0, the renormalized constant at infinity enters and "supported in a half-space ⇒ contained in a hyperplane" is false:
on a k-plane W, k=⌈s⌉, the measure (v_+)^{(s+1-k)/2}𝓗^k|_W (v a coordinate of W) has constant potential on {v>0}, it is reflectionless in the renormalized sense, and its growth exponent (k+s+1)/2 lies between s and s+1. So soft edges are possible, and the dimension does not drop. The preprint on N046 uses the lower bound exactly at this place and in the compactness of
the normalized heights; its flatness step itself has an analogue near k-planes (operators (-Δ)^{(s+1-k)/2} for heights and ∇(-Δ)^{-(k+1-s)/2} for densities) [heuristic].

**L3. Extremal points (line 3) [fails for the maximal density, see Section 3, Remark].** At a point where F(x,r)=r^{-s}∫e^{-|y-x|²/2r²}dν is maximal, (0,1) say, F(0,1)=1, one has M=∫yy^Te^{-|y|²/2}dν≤I, tr M=s, and the first variation of F(0,1) along the repulsive flow is -c∫_0^∞J_ρdρ. For ρ≫1, J_ρ≈ρ^{-2}F(0,ρ)tr(M(I-M_ρ))≥-ρ^{-1}∂_ρF(0,ρ), and
∫_1^∞ρ^{-1}(-∂_ρF)dρ=1-∫_1^∞F(0,ρ)ρ^{-2}dρ≥0. So far scales have the right sign; the scales ρ≈1 decide, and there two-point arguments are not enough (constructor A, I1), with or without positivity of ν.

**L4. Growth from local energy [sketch, not used].** With Lemma 7 and a stratification argument one can show for s∉Z that the energy of a reflectionless measure in a ball is carried by distances comparable with the radius, if the energy grows polynomially. With Theorem 1 this would raise the exponent in Theorem 3 to (3s-1)/4.

**L5. N050 [heuristic].** On an n-dimensional Lipschitz graph the densities of a measure cannot tend to 0 at almost every point of the measure (the reciprocal of the dyadic density is a supermartingale). So for N050 the slow decrease of the density along the scales is no obstacle once a flat ball with small oscillation of the Riesz transform is reached; the missing step is again the
existence of a flat ball in the tangent measures when the lower density vanishes almost everywhere.

**L6. Three-point forms (line 6).** For pairs with s, d-s large no three-point certificate exists, even if the positivity of ν is used (sheet N041; Section 3, Remark). Forms with a fixed centre that are not sharp for planes do exist in all dimensions (Theorem 1). This is why Theorem 1 excludes bubbles but not recurrent measures.

## 11. Working log (first notes, 29 December, 17:00–19:15 PT; superseded by the text above where they overlap)

**C0. What is already known, and what is really open [read on the sheets].** For AD-regular ν and s∉Z the statement "no nonzero reflectionless measure" is KNOWN in every dimension (Vihtilä 1996 + boundedness of the
truncations of reflectionless measures, Jaye–Nazarov I, Lemma 7.1; sheet N052, "Previous results"). So "first AD-regular" is no step for s∉Z: the whole difficulty is the absence of a lower density bound. The mechanism of the
2026 preprint on N046 (nearest point of a hole → tangent in a half-space → second tangent in the boundary hyperplane → dimension drop; then propagation of flatness by the energy ∬|u(x)-u(y)|²|x-y|^{-s-1}) uses the lower density bound
in both steps (tangent measures at the touching point must be nonzero; compactness of the normalized heights). For s∉Z and AD-regular ν its step 2 alone is Vihtilä's theorem.

(plan) C1 intrinsic jump process, C2 dimension reduction, C3 extremal points of another scale-invariant quantity, C4 unique continuation, C5 mechanism of the 2026 preprint on N046, C6 asymptotics of the three-point method.

## 4. Proofs

## 5. Bearing on the questions of the sheets

## 6. Literature

## 7. Steps to attack

### Working notes (log, 29 December, 18:10 PT)
**C1. Picture of regimes [heuristic, guide for the work].** Let ν be R^s-reflectionless. Along a long range of scales a normalized measure can behave like H^p on a p-plane with p∈(s-1,s+1) only: p=m=⌊s⌋ (density grows when we zoom in)
or p=k=⌈s⌉ (density decays when we zoom in). Both are linearly rigid: heights solve (-Δ)^{(s+1-p)/2}h=0, densities ∇(-Δ)^{-(p+1-s)/2}f=0, so only affine h and constant f; hence flatness should improve when we zoom in ("ε-regularity").
Near an m-plane this contradicts the growth bound ν(B)≤r^s; near a k-plane it forces ν to be absolutely continuous w.r.t. H^k on a C^{1,η} graph. For problem N045 (H^s(supp μ)<∞) the second possibility contradicts the positive upper density.
**C2. Two-parameter class [definition].** 𝓡_σ(s) = {ν: ν(B(x,r))≤r^σ for all x,r; R^sν = const on supp ν, renormalized}, s-1<σ<s+1. α=s+1-σ∈(0,2) is the order of the jump process with kernel |x-y|^{-σ-α}. Integers σ=p∈(s-1,s+1): p-planes.
Goal: no nonzero element for σ∉Z. Near α=0 and near α=2 many scales contribute equally and an averaging argument gives integer dimension [heuristic]; the middle α=1 is the problem.

**C3. Exact formulas at regular points [proved for smooth k-dimensional ν=fH^k|_M, k-1<s<k+? ; elementary].** If R^sν=0 on a k-dimensional C^{1,η} surface M with ν=fH^k|_M, then DR(x)v=0 for v∈T_xM. With the finite part
n(x)=f.p.∫|x-y|^{-s-1}dν(y) and Q(x)=∫|P_{T^⊥}(x-y)|²|x-y|^{-s-3}dν(y)≥0 one gets the matrix identity f.p.∫ ŷŷ^T|x-y|^{-s-1}dν = (n/(s+1))P_T ⊕ N_⊥ and (s+1-k)n(x)=(s+1)Q(x)≥0. Since n(x)=(s+1)ω_k∫_0^∞(D_r(x)-f(x))r^{k-s-2}dr,
D_r=ν(B(x,r))/(ω_k r^k): at every regular point the k-density at larger scales exceeds the infinitesimal density f(x) on average, with equality only if supp ν ⊂ x+T_xM. (No restriction on (s,d).) Use still open.
**C4. Stress tensor, local regime [idea].** T=½∬(x-y)⊗(x-y)|x-y|^{-s-1}(...)dνdν is a positive semidefinite matrix measure; reflectionless ⇒ "div T = nonlocal remainder". When the self-energy ∬|x-y|^{1-s}dνdν is carried by distances much smaller than the scale of observation
the remainder disappears and div T=0, T≥0. At |T|-a.e. point the polar matrix τ_0 is constant after blow-up (De Philippis–Rindler type argument), the tangent measure is invariant under V=range τ_0, and V contains the directions of almost all interacting pairs. This forces integer dimension;
so growth exponents near s-1 are impossible at typical points for s∉Z. To be worked out.
**C5. Concentration–compactness reduction [heuristic, important].** Weight pairs (x,r) with θ(x,r)²dr/r dμ(x). If N041 fails, normalized zooms have a limit law P on exact reflectionless measures, and the zoom is a nonsingular flow with Radon–Nikodym cocycle θ(0,e^{-t})². Hopf decomposition: either the flow is
conservative (recurrent in scale) or dissipative ("bubbles": reflectionless ν with ∫_0^∞θ(y,r)²dr/r<∞ at typical points). A theorem "ν-a.e. point of a reflectionless measure is a regular k-dimensional point" would exclude the recurrent case for s∉Z.

**C6. Energy tensor inequality [proved, elementary].** For every finite measure λ (also signed) with finite energy and 1<s<d, the tensor 𝖳=∬(x-y)⊗(x-y)|x-y|^{-s-1}dλdλ satisfies 0 ≤ 𝖳 ≤ (tr 𝖳/(s-1))·I; localized form: for every bounded vector field a,
∬(a(x)·(x-y))(a(y)·(x-y))|x-y|^{-s-1}dλdλ ≤ (1/(s-1))∬a(x)·a(y)|x-y|^{1-s}dλdλ. Proof: |z|^{1-s}(I/(s-1)-ẑẑ^T) has the Fourier transform c|ξ|^{s-1-d}ξ̂ξ̂^T≥0 (c>0). Consequence: where the self-energy of a reflectionless measure sits at distances much smaller than the
scale of observation, T is divergence free, T≥0, T≤tr T/(s-1), hence r^{1-s}|T|(B(x,r)) is non-decreasing (growth exponent at least s-1). With a stratification argument this excludes the "local regime" for s∉Z (compactness of normalized blow-ups without any density bound) [sketch].
**C7. What a counterexample to N041/N045 would be [heuristic].** A "bubble": reflectionless ν with finite Wolff energy; growth exponent g<2s/3 at infinity. (A truncated bubble of radius R has mean square error R^{2(g-s)} per unit mass and returns to density 1 on a fraction R^{-g} of its mass; both series can be arranged iff 3g<2s.)
For s>3 a bubble has a Lipschitz potential tending to 0 at infinity, and all its regular components are bounded. Exactly homogeneous measures of degree g<s-1 are never reflectionless (the potential is c|x|^{g+1-s}, c>0).
**C8. Conical candidates against N052(a) [idea, to be tested numerically].** Cones over (k-1)-dimensional links with a homogeneous density of degree g, k=⌈s⌉: N sheets with rotational symmetry have 2N unknowns (angles, weights, g) and 2N equations (potential zero, normal force zero). If g(s)=s for some s, N052(a) fails for this s.

**C9. Conical candidates in R^3 [numerical].** Double cones, planes plus cones, up to 8 circular sheets, s=1.2..1.95: at every configuration with zero normal force the potential is strictly negative (force outward), also for the growth degree g=s. No conical counterexample to N052(a) found; the flat plane always has the largest value.

**C10. MAIN NEW IDEA: coercivity on POSITIVE measures in all dimensions [proof being written].** Fixed centre p, field X_p(x)=(x-p)|x-p|^{-κ}, 0<κ≤ϑ_0(s-1). For signed measures the form Q_p(ν)=∬(X_p(x)-X_p(y))·K(x-y)dνdν is indefinite in high dimensions (Eilertsen; sheet N055). Claim: for POSITIVE ν it is coercive in every dimension,
   Q_p(ν) ≥ η ∬(|x-p||y-p|)^{-κ/2}|x-y|^{1-s}dνdν,  η>0, for all 1<s<d with κ≤ϑ_0(s-1), ϑ_0 close to 1/2.
Proof idea: with x=e^tω, u=t-t', c=ω·ω', λ=(s-1)/2, h=κ/2, ϑ=h/λ, P=(2cosh u-2c)^{-λ}: the kernel is q=cosh(hu)P+λ^{-1}sinh(hu)P_u. (1) P+ϑuP_u ≥ (1-ϑ)P in the sense of positive definite kernels (the Fourier transforms in u of the coefficients of c^l are decreasing in |τ|).
(2) The rest q-(P+ϑuP_u) has a negative part N^-(u,c) only for near-collinear pairs; it is dominated pointwise by a superposition ∫w(v)½[P(u-v,c)+P(u+v,c)]dv of shifts of P with total weight Ω<1-ϑ, and each shift is ≤P as a quadratic form. Positivity of ν is used only to drop the positive part of the rest.
Consequence (needs κ≥1+s/3): no nonzero reflectionless measure has finite Wolff energy, in all dimensions ("bubbles" of C7 do not exist).
**C11. Numerical check of C10 [numerical, exploratory].** The weight Ω needed in step (2) was computed for λ=3..10^5: Ω<1-ϑ with room for all κ≤(s-1)/2, and even for κ=(s+1)/2 (s≥7): e.g. s=7: 0.018<0.333, s=41: 0.15<0.475, s=401: 0.30<0.4975 (with a lossy factor 2).
So coercivity on positive measures should hold for κ=(s+1)/2>s/2 for all s≥7 and all d. For κ≤4 the form is even positive for signed measures in every dimension (elementary phase estimate). Consequences: (i) no nonzero reflectionless measure with finite Wolff energy, for every 1<s<d;
(ii) limsup R^{-g}ν(B(0,R))=∞ for every g<(s+1)/2, s≥3, every d (problem N055, version for a sequence of radii, open before for 8≤s<d-7, d≥20).
**C12. Status [proof nearly complete; write-up follows].** C10 holds with κ=(s+1)/2: explicit bound for the weight: scaled weight function g(z)=(0.23) z^{-3/2} (z≥8), linear for z≤8, total weight 0.305 < 1/3 ≤ 1-ϑ for all s≥7. Sanity test with random clusters (Gram matrix model of dimension infinity): min Q/𝓔 over positive measures ≥1-ϑ-small for s=7..81, whereas for signed measures the ratio is as low as -100.
Applications (short, by cut-off, 0 = ∬K·(φ²X_p-φ²X_p)dνdν ≥ Q_p(φν)-Err(R)): Theorem 2 (no nonzero reflectionless measure with finite Wolff energy, all 1<s<d) and Theorem 3 (growth along a sequence, g<(s+1)/2, all s>3, all d).
