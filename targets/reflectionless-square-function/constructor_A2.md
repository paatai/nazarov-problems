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
