Curated by Paata Ivanisvili

# Reflectionless measures for the s-Riesz transform: planarity at small scales and the endpoint of the growth theorem, for all non-integer s

Constructor A, second part. Started Tuesday 22 December 2026, 04:35 PT; this version 22 December 2026, 05:30 PT. This file supplements `constructor_A.md` (md5 5b7bfee3ee863cacacdef634796fd4ee), which is not changed. "[A, 4.5]" means Section 4.5 of that file, "[A, (B.3)]" formula (B.3) of its Section 7B. The notation of [A] is used: nice, θ_μ, χ_R, ν=χ_Rμ, h_κ, H_κ, S_δ, J^0(κ,ε,R), (P), (NI).

**Status: PARTIAL (complete proofs of Theorems A2.1 and A2.2).** Section 4 contains notes that are not proofs; they are tagged.

---

# 1. Claims

Let k be an integer, 2<=k<=d-1. For a measure ν on R^d put ν^{x,r}(F)=r^{-k}ν(x+rF), M:=2k+6,

    𝓕_k={f in C^2(R^d): |∂^αf(y)|<=(1+|y|)^{-M} for |α|<=2},  ||T||_*=sup{|∫f dT| : f in 𝓕_k},  N_ν(x,r)=∫(1+|y|)^{-M}dν^{x,r}(y),

    δ_ν(x,r)^2=inf_{L,c>=0}{ ||ν^{x,r}-cH^k|_L||_*^2 + N_ν(x,r)∫|y''|^2(1+|y|)^{-M-2}dν^{x,r}(y) },

the infimum over c>=0 and k-dimensional linear subspaces L, y'' the component of y orthogonal to L. For k=2 this is the δ_ν of [A, B.0] with the decay exponent 10 in place of 8 (this does not matter; see 2.0). (P) is the condition of [A]: s<=3, or s>=d-3, or d<=11.

**Theorem A2.1 (small scales are k-planar).** Let d>=3, let s in (1,d-1) be not an integer, k=⌈s⌉, and suppose (P). Let μ be a 1-nice reflectionless measure for the s-Riesz transform, R>0, ν=χ_Rμ. Then

    (1.1)   ∫∫_0^∞ δ_ν(x,r)^2 (dr/r) dν(x) <= C(d,s) R^{-2(k-s)} μ(B(0,2R)).

In particular δ_μ(x,r)->0 as r->0 for μ-almost every x: at small scales μ is close to multiples of H^k on k-planes, in the normalization r^{-k}.
For k=2 this is Theorem 5(b) of [A].

**Theorem A2.2 (growth at the endpoint).** Let d>=3, let s in (1,d-1) be not an integer, k=⌈s⌉, and suppose (P). If μ is a nice reflectionless measure for the s-Riesz transform with

    limsup_{R->∞} R^{-2k/3} μ(B(0,R)) < ∞,

then μ=0. So limsup_{R->∞}R^{-2k/3}μ(B(0,R))=∞ for every μ != 0.
For s<4/3 there is no such μ != 0 by [A, Theorem 1], for s=4/3 by [A, Theorem 5(a)]. For all other s, [A, Theorem 2(b)] gives this with R^{-g}, g<2k/3, in place of R^{-2k/3}; the new point is the exponent 2k/3 itself.

**Claim ledger.**

| Claim | Tag | Uses |
|---|---|---|
| Lemmas A, B, C of [A, 7B] for k-planes (Section 2) | [proved], as a list of the changes in [A, 7B] | [A, Sections 3–7B] |
| Theorem A2.1 | [proved] | Section 2 |
| Theorem A2.2 | [proved] | Section 2, [A, 4.5, 6.3, 7.2(b), B.4] |
| Section 4 | notes: [computation], [numerical], [failed] | – |

---

# 2. The lemmas of [A, 7B] for k-planes

The structure of [A, B.0–B.3] is kept. Every place where the dimension 2 or a numerical exponent of [A] enters is listed here with its new form. All other steps are literally the same (with "circle" read as "sphere of dimension k-1").

**2.0. Notation ([A, B.0]).** Let k-1<s<k, κ_c=2(k-s) in (0,2), 0<τ<=1/8 with 2τ<κ_c, κ=κ_c-2τ, σ=s+κ/2=k-τ, D_ν(x,r)=r^{-k}ν(B(x,r)). As 2k-2s=κ_c,

    (2.1)   θ_ν(x,r)^2r^{-κ}=D_ν(x,r)^2r^{2τ},      W_τ(ν):=∫∫_0^∞δ_ν(x,r)^2r^{2τ}(dr/r)dν(x).

L always denotes a k-dimensional linear subspace, H_L=H^k|_L. The facts (e1)–(e5) of [A] hold with these changes: in (e1) N_ν(x,r)<=CΣ_{j>=0}2^{-(k+6)j}D_ν(x,2^jr), because the annulus |y|~2^j has (1+|y|)^{-M}~2^{-Mj} and ν^{x,r}-mass at most 2^{k(j+1)}D_ν(x,2^{j+1}r); (e2) holds because (H_L)^{0,λ}=H_L in the normalization r^{-k}; in (e5), for a 1-nice ν, ∫_{|y|>T}(1+|y|)^{-M}dν^{x,r}<=Cr^{s-k}T^{s-M}. (For k=2, 8 may be replaced by M=10 in [A, B.0]: only the weight enters, and all estimates there use only that it is at least 8.)

**2.1. Lemma A for k-planes.** *Let ν be a finite measure with compact support and ∫∫_0^∞D_ν^2r^{2τ}(dr/r)dν<∞. Then ∫∫_0^∞D_ν(x,r)^2r^{2τ}(dr/r)dν(x)<=(C/τ)W_τ(ν), C=C(d).*
Proof. As in [A, B.1], with χ_t(v)=(4πt)^{-k/2}e^{-|v|^2/(4t)}, the heat kernel of a k-plane, extended to R^d. For z in L, ∫_Lχ_t(y)χ_t(z-y)dH^k(y)=χ_{2t}(z). For k_t(y,z)=χ_t(y)[χ_t(y-z)-χ_{2t}(z)] we get for all y,z in R^d

    ∫_Lk_t(y,z)dH^k(z)=χ_t(y)(e^{-|y''|^2/(4t)}-1)<=0,
    ∫_Lk_t(y,z)dH^k(y)=(8πt)^{-k/2}e^{-|z'|^2/(8t)}(e^{-|z''|^2/(4t)}-e^{-|z''|^2/(8t)})<=0,

and both vanish on L. (For the second formula: χ_t(y-z)=e^{-|z''|^2/(4t)}χ_t(y-z') for y in L, and χ_{2t}(z)=e^{-|z''|^2/(8t)}χ_{2t}(z').) Moreover k_t(y,z)=t^{-k}k_1(y/√t,z/√t), and |∂_y^α∂_z^βk_1(y,z)|<=C(1+|y|)^{-M}(1+|z|)^{-M} for |α|,|β|<=2 (Gaussian decay; for |z|>=2|y| use χ_1(y-z)<=Ce^{-|z|^2/16}, otherwise χ_1(y)<=Ce^{-|y|^2/8-|z|^2/32}). So as in [A], q_t(x)<=Cδ_ν(x,√t)^2 with the normalization r^{-k}, r=√t. The rest of the proof is unchanged. QED

**2.2. Lemma B for k-planes.** Let ψ_i=ψ_i^{κ_c}=φ_i^{κ_c}Y_i be the functions of [A, 5.2] for σ=k, so ∫_0^∞φ_i^{κ_c}(t)t^{k-1}dt=0 (these functions depend on k, not on s), and U_i(x,r)=r^{-k}∫ψ_i((y-x)/r)dν(y).
*There are N and C, depending only on d and k (and the family), such that for 0<τ<=1/8 and every ν as in Lemma A*

    W_τ(ν) <= C Σ_{i<=N} ∫∫_0^∞ |U_i(x,r)|^2 r^{2τ} (dr/r) dν(x).

Changes in the proof [A, B.2] (k in [A] is a sequence index there; it is called n here):

- *Step 1.* No change: the constant in [A, (5.2)] depends only on d.
- *Step 2.* The claim (B.2) is negated with N=n, η_0=n^{-k-3}. In (B.3): ν_n(B(0,T))<=CT^{k+1/4}, because N_{ν_n}(0,T)>=cT^{-k}ν_n(B(0,T)). Then the second part of (B.4) is at most ν_n(B(0,n))n^{-k-3}δ_n^2<=Cn^{-11/4}δ_n^2=o(δ_n^2).
- *Step 3.* If λ({p})=a>0, then for y in B(p,2^{-i}) and large n N_{ν_n}(y,2^{-i})>=c2^{ki}a/2, so ∫_{B(0,R')}N_{ν_n}(y,2^{-i})dν_n(y)>=ca^22^{ki}, against the bound C_{R'}2^{i/4}. [A, 5.1] is used with σ=k.
- *Step 4.* w_{i,n}(y,t)=t^{-k}<τ_n,ψ_i((.-y)/t)>, Ψ_i(w)=∫_Lψ_i(v-w)dH^k(v); Ψ_i(0)=0 by the moment condition ∫φt^{k-1}dt=0.
  (b) For ψ_i=φ(|u|)u.e/|u|, e in L^⊥, one has ∂''ψ_i(v)=φ(|v|)|v|^{-1}e on L, so m_i=|S^{k-1}|(∫_0^∞φ(t)t^{k-2}dt)e; choose φ with ∫φt^{k-1}dt=0 and ∫φt^{k-2}dt != 0 (possible, since these are two linearly independent functionals). So h.e:=tw_i(y',t)/(|S^{k-1}|c_∞∫φt^{k-2}dt).
  (d) The tests are with φ such that ∫φt^{k-1}dt=0.
  Y=1 and Y=u.e'/|u| (e' in L): with the radial weight t^{k-1} one gets as before that ϱ is harmonic on L and equal to its spherical means, and that the first-degree spherical coefficients of ϱ on spheres about y' do not depend on the radius; so ϱ is constant.
  Y=u.e/|u|, e in L^⊥: the equation is ∫_0^∞φ(ρ)ρ^{k-2}[M(y',tρ)-h(y').e]dρ=0 for all φ with ∫φρ^{k-1}dρ=0, M(y',r) the mean of h.e over the sphere |z'-y'|=r in L. So M(y',r)-h(y').e=C(y')r, and as h is smooth, C(y')=0; so h is harmonic on L.
  Y=(u.e)H_2(u')/|u|^3, H_2 a harmonic quadratic form on L (such forms exist because k>=2). The polynomial (u.e)H_2(u') is harmonic on R^d, because e is orthogonal to L; so Y is a spherical harmonic of degree 3. On L: ψ=0, ∂''ψ=φ(|v|)|v|^{-3}H_2(v)e and m=0, since H_2 has mean 0 on spheres. The equation says that the second-degree coefficients c_2(r) of h.e on the spheres about y' satisfy ∫φ(ρ)ρ^{k-2}c_2(tρ)dρ=0 for all φ with ∫φρ^{k-1}dρ=0; so c_2(r)=C(y')r, and as h is smooth, c_2=0. With Δh=0 all second derivatives of h vanish, and h is affine.
  At y=0 the test with Y=u.e/|u| and ∫φt^{k-2}dt != 0 gives h(0)=0.
- *Step 5.* (a) On {T<=|y|<=2T} a function of 𝓕_k is, in the variable y/T, at most CT^{2-M} in C^2. So sup_f|<ν_n-c_nH_L,(1-ζ(./R'))f>|<=CΣ_{T>=R'}T^k·T^{2-M}·T^{1/4}δ_n<=CR'^{-k-15/4}δ_n.
  For the second part: ∫_{|y|<=2T}dist(y,L_T)^2dν_n<=CT^{k+2}δ_{ν_n}(0,T)^2<=CT^{k+5/2}δ_n^2, and ∫_{T<=|y|<=2T}|y''|^2dν_n<=C(T^{k+5/2}+T^{5/2}T^{k+1/4})δ_n^2<=CT^{k+11/4}δ_n^2. The larger T contribute at most C∫_{|y|>=cδ_n^{-4}}(1+|y|)^{2-M}dν_n<=Cδ_n^{4(k+15/4)}=o(δ_n^2) to ∫|y''|^2(1+|y|)^{-M}dν_n. So limsup_nδ_n^{-2}∫_{|y|>R'}|y''|^2(1+|y|)^{-M}dν_n<=CR'^{-k-13/4}.
  (c) For y in B(p',8t), |<ν_n-c_nH_L,g_p>|<=C_{R'}t^{k+2}||(ν_n-c_nH_L)^{y,t}||_*, and for fixed t and large n, ν_n(B(p',8t))>=cc_∞t^k for the finitely many p with |p-p'|<2t and supp g_p != ∅. After averaging over y the sum over these p is at most C_{R'}c_∞^{-1}t^2∫_{B(0,5R')}{...}dν_n, as in [A].

All other steps are unchanged. QED

**2.3. Lemma C for k-planes.** *Let k-1<s<k<=d-1 and suppose (P). There are τ_0 in (0,1/8] and C, depending only on d and s, such that for every 1-nice reflectionless measure μ for the s-Riesz transform, every R>0 and 0<τ<=τ_0: W_τ(χ_Rμ)<=CR^{-κ_c+2τ}μ(B(0,2R)).*
Proof. As in [A, B.3]. The hypotheses of [A, Sections 3–6] hold for κ=κ_c-2τ and for κ_1=κ_c: (P) is assumed; s+κ/2=k-τ lies in (s,k), so (NI) holds on [0,κ]; and s+κ_c=2k-s<k+1<=d. The change of the moment condition gives |U_i(x,r)|<=r^{s-k}|V^{ψ_i^κ}_rν(x)|+CτD_ν(x,2r) for i<=N, and r^{2(s-k)}r^{2τ}=r^{-κ}. By Lemmas A and B (2.1, 2.2), W_τ(ν)<=C𝒬+C'τW_τ(ν). The bound for 𝒬 and for J^0 is the one of [A] (with κ' in (0,κ_c), κ'>2κ_c-2, which is possible because κ_c<2). QED

*Proof of Theorem A2.1.* Let τ->0 in 2.3 and use Fatou's lemma. For the last statement: by (1.1) and (e2), δ_ν(x,r)->0 as r->0 for ν-almost every x; and for |x|<R the difference between μ^{x,r} and ν^{x,r} is at most r^{-k}∫_{|z|>=R}(1+|z-x|/r)^{-M}dμ(z)<=C(R-|x|)^{s-M}r^{M-k} in the norm ||.||_*, while N_ν(x,r)<=Cr^{s-k}. QED

---

# 3. Proof of Theorem A2.2

For 1<s<=4/3 the theorem is contained in [A, Theorems 1 and 5(a)]. So let s>4/3 if k=2; if k>=3, then s>k-1>=2k/3. Put

    g:=2k/3 < s,      κ_c=2(k-s) in (0,2),      so that 3g-2s=κ_c.

After multiplication by a constant μ is 1-nice. C denotes constants that depend only on d and s.

**3.0. Homogeneity.** [A, 4.1(c)] and [A, Proposition 6.3(b)] are stated for C_1>=1, but they hold for every C_1>0. In [A, 4.5(ii)] every term is either η^2h_κ(4R) or of the form C_1^2R^{2(g-s)-κ}m with m<=CC_1R^g, that is at most CC_1^3η^{-2s}R^{3g-2s-κ}; [A, 4.5(i)] is a qualitative statement; and [A, Lemma 6.1] only needs 𝔅>0.

**3.1. Lemma.** *There are numbers κ' in (max(0,2κ_c-2),κ_c), τ_1 in (0,τ_0] and C, depending only on d and s, such that the following holds. Let μ be a 1-nice reflectionless measure with μ(B(0,t))<=C_1t^g for all t>=1, C_1>0. Then for all R>=1 and 0<τ<=τ_1*

    W_τ(χ_Rμ) <= C C_1^3 R^{2τ}.

*Proof.* Choose κ' in the given interval (non-empty since κ_c<2) and τ_1<=τ_0 (τ_0 from 2.3) with κ_c-2τ_1>=(κ'+κ_c)/2. Let κ=κ_c-2τ, 0<τ<=τ_1. Then b:=2-2κ+κ' satisfies 2-2κ_c+κ'<=b<=2-κ_c, so b lies in a compact subinterval of (0,2) which depends only on s and κ'.

*Step 1: h_{κ'}(R)<=CC_1^3R^{κ_c-κ'} for R>=1.* The hypotheses of [A, Section 6] hold for κ' (note s+κ'<s+κ_c=2k-s<k+1<=d and (NI) on [0,κ']). By [A, Proposition 6.3(b)] for κ' and 3.0, h_{κ'}(R)<=C'{η^2h_{κ'}(4R)+C_1^3η^{-2s}R^{κ_c-κ'}} for η in (0,1]. Choose η with C'η^2=4^{-s-1}. As 0<κ_c-κ'<s, iteration gives

    h_{κ'}(R) <= 4^{-(s+1)J}h_{κ'}(4^JR) + C'C_1^3η^{-2s}Σ_{0<=j<J}4^{-(s+1)j}(4^jR)^{κ_c-κ'} <= 4^{-(s+1)J}h_{κ'}(4^JR) + CC_1^3R^{κ_c-κ'}     for all J>=1,

and by [A, Proposition 6.3(a)] h_{κ'}(4^JR)<=C(4^JR)^{s-κ'}, so the first term tends to 0 as J->∞.

*Step 2: |J^0(κ,ε,R)|<=CC_1^3R^{2τ} for 0<ε<=R, R>=1.* By the first display in [A, 4.5(ii)] (with κ_1=κ_c; its constant does not depend on κ in (0,κ_c])

    |J^0(κ,ε,R)| <= (C/R)∫dν(x)∫_ε^{16R}θ_ν(x,r)r^{1-κ}N_1(x,r)dr/r,    N_1(x,r)=∫_{r/4}^∞θ_μ(x,t)dt/t+r^{-1}∫_0^{6r}θ_μ(x,t)dt.

By the Cauchy–Schwarz inequality |J^0|<=(C/R)h_{κ'}(R)^{1/2}S^{1/2}, S=∫dν(x)∫_0^{16R}r^bN_1(x,r)^2dr/r. By Hardy's inequalities (the first part of N_1 needs b>0, the second b<2)

    ∫_0^{16R}r^bN_1^2dr/r <= C{∫_0^{100R}θ_μ(x,t)^2t^bdt/t + R^b(∫_{100R}^∞θ_μ(x,t)dt/t)^2}.

Let x in supp ν, so |x|<=2R; put m=ν(R^d)<=μ(B(0,2R))<=CC_1R^g.
- t<=R: B(x,t) lies in B(0,3R), so θ_μ(x,t)=θ_{χ_{4R}μ}(x,t), and ν<=χ_{4R}μ. So this part contributes at most R^{b+κ'}h_{κ'}(4R)<=CC_1^3R^{b+κ_c}, by Step 1.
- R<=t<=100R: θ_μ(x,t)<=R^{-s}μ(B(0,102R))<=CC_1R^{g-s}; contribution <=CC_1^2R^{2(g-s)+b}m<=CC_1^3R^{3g-2s+b}=CC_1^3R^{κ_c+b}.
- t>=100R: θ_μ(x,t)<=CC_1t^{g-s}, so (∫_{100R}^∞θ_μdt/t)^2<=CC_1^2R^{2(g-s)}; contribution <=CC_1^3R^{κ_c+b}.
So S<=CC_1^3R^{κ_c+b}, and |J^0|<=(C/R)(C_1^3R^{κ_c-κ'}C_1^3R^{κ_c+2-2κ+κ'})^{1/2}=CC_1^3R^{κ_c-κ}=CC_1^3R^{2τ}.

*Step 3.* By the proof of 2.3 (the part before the bound for J^0; it uses only that μ is nice and reflectionless), W_τ(χ_Rμ)<=C liminf_j|J^0(κ,ε_j,R)| for some sequence ε_j->0. QED

**3.2. Proof of Theorem A2.2.** Suppose M_*:=limsup_{R->∞}R^{-g}μ(B(0,R))<∞. For R_0>=1 put M(R_0)=sup_{T>=R_0}T^{-g}μ(B(0,T))<∞; then M(R_0) decreases to M_* as R_0->∞.
(a) *If μ is as in 3.1, then ∫∫_0^∞δ_μ^2(dr/r)dμ<=CC_1^3.* Let τ->0 in 3.1 and use Fatou's lemma: ∫∫_0^∞δ_{χ_Rμ}^2(dr/r)d(χ_Rμ)<=CC_1^3 for all R>=1. Let R->∞. For fixed (x,r), ||(χ_Rμ)^{x,r}-μ^{x,r}||_*<=r^{-k}∫_{|z|>=R}(1+|z-x|/r)^{-M}dμ(z)->0, and the quadratic terms in the definition of δ change by at most C times the same quantity; so δ_{χ_Rμ}(x,r)->δ_μ(x,r). As χ_Rμ=μ on B(0,R), Fatou's lemma gives the claim.
(b) *∫∫_0^∞δ_μ^2(dr/r)dμ<=CM_*^3.* Let R_0>=1 and μ_0(F)=R_0^{-s}μ(R_0F). Then μ_0 is 1-nice and reflectionless, and μ_0(B(0,t))<=R_0^{g-s}M(R_0)t^g for t>=1. Since μ_0^{x,r}=R_0^{k-s}μ^{R_0x,R_0r}, δ_{μ_0}(x,r)=R_0^{k-s}δ_μ(R_0x,R_0r). By (a) for μ_0,

    R_0^{2(k-s)-s}∫∫_0^∞δ_μ^2(dr/r)dμ = ∫∫_0^∞δ_{μ_0}^2(dr/r)dμ_0 <= C R_0^{3(g-s)}M(R_0)^3 = C R_0^{2k-3s}M(R_0)^3.

Both exponents are 2k-3s. Let R_0->∞.
(c) *M_*=0.* Suppose M_*>0, and choose R_j->∞ with R_j^{-g}μ(B(0,R_j))->M_*. Put λ_j(F)=R_j^{-g}μ(R_jF). For fixed t>0 and large j, λ_j(B(0,t))<=M(R_jt)t^g, and M(R_jt)->M_*. So the λ_j are bounded on bounded sets, uniformly in j, and the tails ∫_{|y|>T}(1+|y|)^{-M}dλ_j^{x,r}(y) tend to 0 as T->∞, uniformly for (x,r) in compact sets. A subsequence converges weakly to a measure λ with λ(closed B(0,1))>=M_*>0 and λ(B(0,t))<=M_*t^g for all t>0.
As in (b), δ_{λ_j}(x,r)=R_j^{k-g}δ_μ(R_jx,R_jr). So for every A>1

    ∫_{B(0,A)}∫_{1/A}^A δ_{λ_j}^2(dr/r)dλ_j = R_j^{2(k-g)-g}∫_{B(0,AR_j)}∫_{R_j/A}^{AR_j}δ_μ^2(dr/r)dμ -> 0     (j->∞),

because 2(k-g)-g=2k-3g=0 and the integral in (b) is finite. By the bounds above δ_{λ_j}->δ_λ uniformly on B(0,A)×[1/A,A] (the argument for [A, (e5)]). Hence δ_λ(x,r)=0 for λ-almost every x and every r>0, and, by continuity of δ_λ, for all x in supp λ. As in [A, B.4], λ=cH^k|_{L'} for an affine k-plane L', and L' meets the closed ball B(0,1). So λ(B(0,t))>=cω_k(t^2-1)^{k/2} for t>=1 (ω_k the volume of the unit ball of R^k), and this is at most M_*t^{2k/3} for all t>=1 only if c=0. So λ=0, a contradiction.
(d) So M_*=0, and by (b) δ_μ(x,r)=0 for μ-almost every x and all r>0; hence μ=cH^k on an affine k-plane. As μ is nice and s<k, c=0. QED

*Remarks.* 1. The exponent 2k/3 is the exponent at which the bound R^{3g-2s-κ} of [A, 4.1(c)] is scale-invariant for κ=κ_c. For g>2k/3 the method gives no information.
2. By (b), the same proof gives, for every nice reflectionless μ and s as in the theorem, the inequality ∫∫_0^∞δ_μ^2(dr/r)dμ<=C(d,s)(limsup_{R->∞}R^{-2k/3}μ(B(0,R)))^3. (If the right side is finite, both sides are 0.)
3. We could not prove the analogous endpoint for the lower limit ([A, Theorem 2(a)], exponent 2k/(3s+3-2k)): the bound of [A, Proposition 6.3(a)] has the factor (1+log(1/a_*))^2 at the critical exponent, and small mass at a sequence of radii gives no control at the other radii.

---

# 4. Notes on the open directions (not proofs)

**4.1. The positivity statement (RP) of [A, 10.5] for 4/3<=s<3/2.** (RP) stays open. Two pieces of evidence, and one failed attack.
- *Second variation at planes [computation, formal].* Let 1<s<2, κ_c<κ<3-s, s'=s+κ in (2,3), and let ν_t=(c+tf)H^2 on the graph of tg over a 2-plane L=R^2 in R^d, f,g smooth. To second order in t only two kinds of terms remain (first-order terms vanish because R^s and R^{s'} vanish on L, and there are no mixed terms, since f moves mass inside L and g gives a normal component):
  J^0(ν_t)=t^2c∫_{R^2}{A|η|^{κ-κ_c}|f^(η)|^2+c^2B|η|^{κ-κ_c+2}|g^(η)|^2}dη+O(t^3), with constants A,B>0.
  The f-term comes from the tangential components, whose symbols in R^2 are c_siη|η|^{s-3} and c_{s'}iη|η|^{s'-3} with coefficients of the same sign; the g-term from the normal components, that is from the operators p.v.∫(g(x)-g(y))|x-y|^{-s-1}dy and the same with s', with positive symbols |η|^{s-1} and |η|^{s'-1}. The powers of |η| are those of the square function ∫D_ν^2r^{-κ}dr/r for a wave of length 1/|η| ([A, 10.5]). So (RP) holds to second order near planes, with the right scaling.
- *Planar densities [numerical, code_A2/].* For ν=h(x_1)H^2|_L the form J^0 per unit length in x_2 is a positive constant times a[h]=∫(K_p*h)(K_q*h)h dx_1, K_r(u)=sgn(u)|u|^{-r}, p=s-1, q=s'-1 (finite part for q in (1,2)). For (s,κ)=(1.5,1.25) we minimized the scale-invariant quotient a[h]/b[h] over continuous non-negative h with compact support (piecewise linear in log x_1 with 22 and 30 nodes), where b[h] is the integral of h(x)r^{κ_c-κ}(variance of h on B(x,r)) dr/r. All minima were positive, 12.4 for 22 nodes and 11.9 for 30 nodes; the minimizers are combs at the scale of the grid. With discontinuous h the quadrature is not reliable (values change sign under refinement).
- *A failed attack.* The density h_0=x_1^{-(3-s)/2} on a half-plane {x_1>0} of L satisfies K_p*h_0=0 for x_1>0 (a Beta integral), so the principal value of its s-Riesz transform vanishes on the open half-plane. It is NOT reflectionless: for f in Lip_0 with f=1 near a piece of the edge, <R(fν),1>_ν != 0, because the edge itself carries a force. (In the variable x_1 the form is ½∬K_p(x-y)(f(y)-f(x))h_0(x)h_0(y)dxdy, which is positive for decreasing f>=0.) So principal values that vanish almost everywhere do not imply the reflectionless property; such edges have to be excluded separately.

**4.2. Integer s (N051, N052(b)).** With the exponents (n-2τ,n), τ->0+, the argument of Section 2 would give, for every 1-nice reflectionless μ for the n-Riesz transform with (P) near s=n, the bound ∫∫_0^∞δ_ν^2(dr/r)dν<=Cμ(B(0,2R)), ν=χ_Rμ, with distances to n-planes [expected, not written out]. This is a Carleson condition (uniform rectifiability type). It cannot give flatness by itself: cones over smooth (n-1)-dimensional surfaces of a sphere satisfy conditions of this kind. A bound with an additional decaying factor would need positivity modulo planes at exponents above the critical one, that is, the analogue of (RP).

**4.3. N047 for all s in (1,d-1).** By [EN18], N047 for a given s follows from N052(a) for this s; we found no direct use of the identity for the maximum principle. So the range stays the one of [A, Theorems 3 and 5].

**4.4. N053 (kernel conj(z)/z^2, constant h).** On the rectifiable part of a reflectionless AD-regular ν with constant h=h_0, the jumps of the Cauchy transform C_ν across the support are ±2π|h_0|^{1/2} times one of the four numbers e^{-iα_0}i^j, so C_ν is, modulo the square lattice generated by them, continuous across the support, and C_ν' continues holomorphically across every arc. This gives a quick second proof of the vertex condition in Theorem D of `targets/ad-regular-zbar-kernel-2/constructor_A.md` (charges at vertices contradict the boundedness of u). We did not find a Liouville theorem for unrectifiable ν.

---

# 5. Proposed sheet text (LaTeX), "claimed, audit pending"

**For N055 (Question 10.4), after the item with the exponents 2k/(3s+3-2k) and 2k/3.**

```latex
\begin{quote}
\textbf{Claimed, audit pending: the exponent $\frac{2k}3$ itself.} Let $s\in(1,d-1)$ be not an integer, $k=\lceil s\rceil$, and let
$s\le3$, or $s\ge d-3$, or $d\le11$. If $\mu\ne0$ is reflectionless for the $s$-Riesz transform and $\mu(B(x,r))\le Cr^s$, then
$\limsup_{R\to\infty}R^{-2k/3}\mu(B(0,R))=\infty$. The proof uses a quantitative planarity statement at small scales: with
$\nu=\chi_R\mu$ and $\delta_\nu(x,r)$ the distance between $r^{-k}\nu(x+r\,\cdot)$ and the multiples of $\mathcal H^k$ on $k$-planes,
\[
\int\!\!\int_0^\infty\delta_\nu(x,r)^2\frac{dr}r\,d\nu(x)\le CR^{-2(k-s)}\mu(B(0,2R)) .
\]
If $\mu(B(0,R))=O(R^{2k/3})$, the integral over all $R^d$ and all scales is finite, and rescalings of $\mu$ converge to multiples of $\mathcal H^k$ on $k$-planes; the growth then forces $\mu=0$.
\end{quote}
```

**For N052, after item (6) of [A, 14.1]:** replace ``for every $g<\frac{2k}3$'' in the statement about the upper limit by ``for $g=\frac{2k}3$ (and hence for every smaller $g$)''.

---

# Errata after the audit (22 December 2026)

Added by the recorder after the hostile audit and the blind reconstruction. No statement, constant or argument changes. The audited text is everything above this section (md5 ebcc6b8b38eeb5d1f73425a7f20267aa).

1. The eleven points of `errata_A2.md` (md5 269473946f2b0de7ddc70cdae18f4ba1) belong to the corrected text.
2. *Title.* Read "for non-integer s with s<=3, or s>=d-3, or d<=11".
3. *Theorem A2.2, last sentence.* Read "for every nice reflectionless μ != 0".
4. *Credit, Lemma B (Section 2.2).* For integer n and measures with finite n-density, a bound of β-coefficients by a square function is Theorem 3.2 of B. Jaye, F. Nazarov, X. Tolsa, Adv. Math. 339 (2018), 60–112. Coefficients that measure the distance to multiples of H^k on planes go back to X. Tolsa, Proc. Lond. Math. Soc. (3) 98 (2009), 393–426; for AD-regular measures and square functions see V. Chousionis, J. Garnett, T. Le, X. Tolsa, Trans. Amer. Math. Soc. 368 (2016), 6063–6102.
5. *Other proofs.* Theorem A2.1 has a second proof and Theorem A2.2 two more: `blind_reconstruction_A2.md`, Sections 2 and 3, and `audit_hostile_A2.md`, Section 4. Theorem A2.2 does not need Theorem A2.1.
6. *Sections 4 and 5.* Section 4 contains notes only; nothing of it is recorded. The texts of Section 5 are replaced by the sheets N052 and N055.

