Curated by Paata Ivanisvili

# N058: the square function bounds all odd singular integrals, for all 0<s<d, without the energies (iv)

Constructor A. Started Tuesday 29 December 2026, 9:28 PM PT. **Status: PROVED (complete proof below; not audited).** Theorem 2 for s>1 uses two audited texts of the project (Section 2).

## 1. Statements

Setting of the sheet N058: 0<s<d real, φ∈C^∞([0,∞)) non-negative, non-increasing, φ=1 on [0,1), supp φ⊂[0,2). For a finite measure ν on ℝ^d
R_tν(x)=∫(x−y)t^{−s−1}φ(|x−y|/t)dν(y), S_ν(x)²=∫_0^∞|R_tν(x)|²dt/t, T_{K,δ}ν(x)=∫_{|x−y|>δ}K(x−y)dν(y).
ν has growth Λ if ν(B(x,r))≤Λr^s for all x and r. S is the unit sphere, B(x,r) closed balls. 𝒦(s,M): all odd K∈C^M(ℝ^d∖{0}) with |∂^βK(u)|≤|u|^{−s−|β|} for |β|≤M.

*Averages with cancellation.* Fix an integer N≥4 and let ||k||_N=Σ_{m≤N}sup_x|D^mk(x)|, |·| the operator norm of the m-linear form D^mk(x) (so the norm is invariant under rotations). We say that k has *radial cancellation about y* if ∫_0^∞k(y+ϱω)ϱ^{s−1}dϱ=0 for every ω∈S. Let
𝒦={k∈C^N(ℝ^d): supp k⊂B(0,1), ||k||_N≤1, k has radial cancellation about 0}, A_ν(x,t)=sup_{k∈𝒦}|t^{−s}∫k((y−x)/t)dν(y)|.
(Example: k=u·∇g(u)+s·g(u) for g∈C_c^∞, since ∫_0^∞(ϱ∂_ϱg+sg)ϱ^{s−1}dϱ=[ϱ^sg]_0^∞=0.)

> **Theorem 1.** Let 0<s<d, N≥4. There is C=C(s,d,N,φ) such that for every finite measure ν on ℝ^d with growth Λ
> ∫∫_0^∞A_ν(x,t)²(dt/t)dν(x) ≤ C(∫S_ν²dν+Λ²ν(ℝ^d)).
>
> **Theorem 2.** Let 0<s<d. There are M and C, depending only on s, d, φ, such that for every finite measure ν on ℝ^d with growth Λ, every δ>0 and every K∈𝒦(s,M)
> ∫|T_{K,δ}ν|²dν ≤ C(∫S_ν²dν+Λ²ν(ℝ^d)).
>
> **Corollary 3 (the question of the source, all pairs).** Let 0<s<d and let μ be a non-atomic locally finite measure on ℝ^d for which 𝒮_μ is bounded on L²(μ) with norm 𝒩. Then for every K∈𝒦(s,M) the operators f→T_{K,δ}(fμ) are bounded on L²(μ), uniformly in δ, with norm ≤C𝒩.
> So (iii)⇒(i), and in particular (iii)⇒(ii). As (ii)⇒(iii) is the elementary random-sign argument, also (ii)⇒(iii)⇒(i).

The proof estimates neither the Wolff energy nor the Jones energy (condition (iv)); the only quantities between S_ν and T_{K,δ}ν are the averages A_ν. Theorem 1 is proved by contradiction, with weak limits of random zooms of ν. Inside this argument planes appear as limit objects, and for integer s the heights of the zooms over the limit plane are used (6.3); no sum over scales of distances to planes is estimated for ν.

*Known before (sheet N058):* Theorem 2 for 0<s≤1 (all d), and for the "positive" pairs with s>1 (s≤14 or d−s≤14 or d≤57, and some more). New: all pairs.

## 2. Theorem 2 and Corollary 3 follow from Theorem 1

*0<s≤1.* Theorem 2 is inequality (A) of the sheet (`targets/square-function-sio-direct/constructor_A.md`, Theorem 1). Let now 1<s<d; [A2], [A3] are the files constructor_A2.md, constructor_A3.md of that folder. Put 𝓔=∫S_ν²dν+Λ²ν(ℝ^d), t_i=2^{−i}, and, as in [A3], Section 2,
𝒰_{l,i}(x)=sup_η|(∫t_i^{−s}η(|y−x|/t_i)Y_{lm}((y−x)/|y−x|)dν(y))_m|, η∈C_c^{N}((1/16,16)), ||η||_{C^N}≤1, ∫_0^∞η(ϱ)ϱ^{s−1}dϱ=0, (Y_{lm})_m an orthonormal basis of the spherical harmonics of degree l.
For |c|=1 the kernel Σ_mc_mη(|u|)Y_{lm}(u/|u|) has radial cancellation about 0, support in B(0,16) and C^N norm ≤C(1+l)^C. So 𝒰_{l,i}(x)≤C(1+l)^CA_ν(x,16t_i)≤C(1+l)^CA_ν(x,t) for 16t_i≤t≤32t_i, and Theorem 1 gives
(2.1) Σ_{i∈ℤ}∫𝒰_{l,i}²dν≤C(1+l)^{N_1}𝓔 for all l≥0.
This is Lemma 2 of [A3] with 𝓔 in place of 𝒬_δ. That lemma is the only place in [A3], Sections 3, 4 and 5(a), where the positivity of the pair (s,d) is used: Theorem A′ and Lemma 7.2 of [A2] are identities and estimates for functions of triangles, valid for all s>1, and the rest of the proofs of Propositions 3 and 4 and of Section 5(a) of [A3] uses only Lemma 2, the growth of ν and
Λ²ν(ℝ^d)≤𝒬_δ (this is erratum G3 of [A3], found by the auditor of that text). With 𝓔 instead of 𝒬_δ these proofs give ∫|T_{K,δ}ν|²dν≤C𝓔 for all K∈𝒦(s,M), which is Theorem 2. (N in 𝒰_{l,i} may be any fixed large integer, and Theorem 1 holds for every N≥4.) ∎

*Corollary 3.* As for Corollary J of [A3]: 𝒮_μ bounded gives growth Λ≤C𝒩 (sheet, Theorem 1(a), valid for all s>0); Theorem 2 for ν=1_Qμ gives ∫_Q|T_{K,δ}(1_Qμ)|²dμ≤C𝒩²μ(Q) for all cubes Q; then the T1 theorem for measures with growth. ∎

## 3. Random zooms

**3.1 Elementary facts.** C, c>0 depend on s, d, N, φ only.
(a) A_ν(x,t)≤t^{−s}ν(B(x,t)).
(b) If k∈C^N has support in B(y,b), radial cancellation about y, and ||k(y+b·)||_N≤1, then |∫k dν|≤b^sA_ν(y,b). In particular A_ν(x,t)≤CA_ν(x,t') for t≤t'≤2t.
(c) Fix η∈C^∞([0,∞)) non-increasing, η=1 on [0,1], η=0 on [2,∞), and θ_ν(x,t)=t^{−s}∫η(|y−x|/t)dν(y). Then A_ν(x,t)≤θ_ν(x,t) and t∂_tθ_ν(x,t)=t^{−s}∫g((y−x)/t)dν(y), g(u)=−sη(|u|)−|u|η'(|u|), and g has radial cancellation about 0 and support in B(0,2). So
(3.1) |θ_ν(x,t')−θ_ν(x,t)|≤C∫_t^{t'}A_ν(x,2τ)dτ/τ (0<t<t').
More generally let β∈C_c^∞((½,1)), ∫β(ϱ)ϱ^{s−1}dϱ=1, β_τ(ϱ)=τ^{−s}β(ϱ/τ), and m∈C^N(S), ||m||_{C^N(S)}≤1. Then τ∂_τ[m(ω)β_τ(ϱ)] has radial cancellation about 0, and with z−y=ϱω
(3.2) |∫m(ω)β_{τ'}(ϱ)dν(z)−∫m(ω)β_τ(ϱ)dν(z)|≤C∫_τ^{τ'}A_ν(y,σ)dσ/σ (0<τ<τ').

**3.2 The law.** Suppose that Theorem 1 is false for some s, d, N, φ. Both sides are homogeneous of degree 3 in ν, so we may take Λ=1: there are finite measures μ_j with growth 1 and ∫∫_0^∞A_{μ_j}²(dt/t)dμ_j>j(∫S_{μ_j}²dμ_j+μ_j(ℝ^d)). Choose δ_j>0 with
W_j:=∫∫_{δ_j}^∞A_{μ_j}(x,t)²(dt/t)dμ_j(x)≥j(∫S_{μ_j}²dμ_j+μ_j(ℝ^d)), W_j<∞ (by (a), A≤min(1,t^{−s}μ_j(ℝ^d))).
Let (x,t) have the probability law W_j^{−1}A_{μ_j}(x,t)²1_{t>δ_j}(dt/t)dμ_j(x), and let ν_j be the random measure ν_j(E)=μ_j(x+tE)/(t^sθ_{μ_j}(x,t)). E_j is the expectation. Almost surely x∈supp μ_j and A_{μ_j}(x,t)>0. With G=A, θ, or R (as a function of the point and the scale) G_{ν_j}(y,ρ)=G_{μ_j}(x+ty,ρt)/θ_{μ_j}(x,t). Put α_j=A_{ν_j}(0,1)∈(0,1]; θ_{ν_j}(0,1)=1.

**Lemma 1 (uniform bounds).** Let ϵ_j(ρ)=j^{−1}log⁺(1/ρ). For all ρ>0, R>0 and all j:
(i) E_j[α_j^{−2}A_{ν_j}(0,ρ)²]≤1+ϵ_j(ρ), and E_j[α_j^{−2}ν_j(B(0,R))^{−1}∫_{B(0,R)}A_{ν_j}(y,ρ)²dν_j(y)]≤C_d(1+ϵ_j(ρ));
(ii) E_j[α_j^{−2}|R_ρν_j(0)|²]≤1/j, and E_j[α_j^{−2}ν_j(B(0,R))^{−1}∫_{B(0,R)}|R_ρν_j(y)|²dν_j(y)]≤C_d/j;
(iii) E_j[θ_{ν_j}(0,R)²]≤C(1+log R)² for R≥1.
**C_d depends only on d, not on R and ρ.**
*Proof.* Write μ, W, δ for μ_j, W_j, δ_j. For G=A or |R| the second quantity is
W^{−1}∫∫_{t>δ,A_μ(x,t)>0}μ(B(x,Rt))^{−1}∫_{B(x,Rt)}G_μ(y',ρt)²dμ(y')dμ(x)dt/t ≤ W^{−1}∫∫_{t>δ}G_μ(y',ρt)²[∫_{B(y',Rt)}μ(B(x,Rt))^{−1}dμ(x)]dμ(y')dt/t.
Cover B(y',Rt) by C_d balls of radius Rt/2; if x lies in such a ball B, then B⊂B(x,Rt); so the bracket is ≤C_d. For G=|R|: ∫_0^∞|R_{ρt}μ|²dt/t=S_μ², and W^{−1}∫S_μ²dμ≤1/j. For G=A: substitute τ=ρt; the scales τ<δ contribute at most W^{−1}log⁺(1/ρ)μ(ℝ^d)≤ϵ_j(ρ), because A_μ≤1.
The quantities at the point 0 are the same without the inner average. (iii): by (3.1) θ_{ν_j}(0,R)≤1+C∫_1^RA_{ν_j}(0,2τ)dτ/τ; use the Cauchy–Schwarz inequality, α_j≤1 and (i). ∎

**3.3 The limit.** By Lemma 1(iii) the laws of ν_j are tight on the Polish space of locally finite measures with the vague topology. Pass to a subsequence and use Skorokhod's theorem: on one probability space ν_j→ν almost surely. For fixed ρ the functions A_ν(y,ρ), R_ρν(y), θ_ν(y,ρ) are continuous in (ν,y): vaguely convergent sequences have bounded masses on compact sets, and the kernels run through a relatively compact subset of C_c(ℝ^d). So α_j→α:=A_ν(0,1) almost surely.

**Lemma 2.** Almost surely: (a) θ_ν(0,1)=1, and R_ρν(y)=0 for all ρ>0 and all y∈supp ν∪{0}; (b) there is C_ν with ν(B(0,R))≤C_νR^{s+1} for R≥1. Moreover (c) for all ρ>0, R≥2
E[1_{α>0}α^{−2}ν(B(0,2R))^{−1}∫_{B(0,R)}A_ν(y,ρ)²dν(y)]≤C_d.
*Proof.* Let χ be continuous, 1_{B(0,R)}≤χ≤1_{B(0,2R)}. As limsup ν_j(B(0,2R))≤ν(B(0,2R)) for closed balls, Fatou's lemma and Lemma 1, applied with 2R, give (c), and with |R_ρ| in place of A_ν and without α (α_j≤1) the value 0 in place of C_d. So R_ρν=0 ν-almost everywhere for rational ρ, and by continuity for all ρ>0 on supp ν; for the point 0 use the first part of Lemma 1(ii). (b): Eθ_ν(0,2^i)²≤C(1+i)², so by Borel–Cantelli θ_ν(0,2^i)≤(1+i)² for large i. ∎ (ν(B(0,2))>0, because θ_ν(0,1)=1.)

## 4. Measures with vanishing averages of degree one

In this section ν is a fixed measure with the properties (a), (b) of Lemma 2. V is the linear span of supp ν, k=dim V. For x∈ℝ^d, ρ>0 let
Φ(u)=∫_u^∞vφ(v)dv, I_ρ(x)=∫Φ(|x−z|/ρ)dν(z), J_ρ(x)=∫φ(|x−z|/ρ)dν(z), ψ(u)=−uφ'(u)≥0.
Then ∇I_ρ=−ρ^{s−1}R_ρν, D²I_ρ(x)=−ρ^{−2}∫[φ·Id−ψ·ω⊗ω]dν(z) (functions at |x−z|/ρ, ω=(x−z)/|x−z|), and ρ∂_ρJ_ρ(x)=∫ψ(|x−z|/ρ)dν(z). Since supp ν⊂V,
(4.1) −ρ²tr_VD²I_ρ(x)=kJ_ρ(x)−ρ∂_ρJ_ρ(x) for x∈V.
By Lemma 2(a) ∇I_ρ=0 on supp ν∪{0} for every ρ>0.

**Lemma 3 (large scales).** There is G∈(0,∞) such that for every x∈V: ρ^{−k}J_ρ(x)→G and ρ^{−k}ρ∂_ρJ_ρ(x)→kG as ρ→∞.
*Proof.* If k=0, ν=cδ_0. Let k≥1 and let y_1,…,y_k∈supp ν be a basis of V. As ∇I_ρ(y_i)=∇I_ρ(0)=0 and |D³I_ρ(x)|≤Cρ^{−3}ν(B(x,2ρ)), Taylor's formula gives |D²I_ρ(0)v|≤C_ν|v|ρ^{−3}ν(B(0,3ρ)) for v∈V, ρ≥ρ_ν. By (4.1) and ν(B(0,3ρ))≤J_{3ρ}(0) the function g(ρ)=ρ^{−k}J_ρ(0) satisfies
(4.2) |g'(ρ)|≤C_νρ^{−2}g(3ρ), ρ≥ρ_ν.
By Lemma 2(b) g grows at most like a power of ρ; inserting this in (4.2) finitely many times lowers the power by 1 each time, until |g'(ρ)|≤C_νρ^{−3/2}. So g has a limit G≥0. If G=0, then g(ρ)≤C_ν∫_ρ^∞t^{−2}g(3t)dt≤C_νρ^{−1}sup_{t≥ρ}g(t), hence g=0 for large ρ and ν=0, impossible.
The second limit at x=0 is (4.2) again. For x∈V, |J_ρ(x)−J_ρ(0)|+|ρ∂_ρJ_ρ(x)−ρ∂_ρJ_ρ(0)|≤C|x|ρ^{−1}ν(B(0,3ρ))=O(ρ^{k−1}). ∎

For y∈supp ν let T_y⊂V be the span of all limits of (y_n−y)/|y_n−y| with y_n∈supp ν∖{y}, y_n→y (T_y={0} if y is isolated), and m(y)=dim T_y.

**Lemma 4.** For ν-almost every y: liminf_{ρ→0}ρ^{−m(y)}ν(B(y,ρ))>0.
*Proof.* Let m be fixed. If dim T_y=m, then for every m-dimensional subspace T' close enough to T_y there is i with |P_{T'^⊥}(z−y)|≤½|z−y| for all z∈supp ν∩B(y,1/i). For fixed T', i, the set of these y, intersected with a ball of diameter 1/i, is contained in the graph of a Lipschitz function over T'. With T' in a countable dense set we see that {y: m(y)=m} is covered by countably many m-dimensional Lipschitz graphs Γ.
Γ is bi-Lipschitz to ℝ^m, and a locally finite measure λ on ℝ^m has a positive lower density λ(B(w,ρ))ρ^{−m} at λ-almost every w (differentiation of measures). ∎

**Lemma 5 (planes).** Let k=s (so s is an integer), and suppose that J_ρ(y)=Gρ^s for all ρ>0 and all y∈supp ν, or that m(y)=s for ν-almost every y. Then ν=cℋ^s|_V with a constant c>0.
*Proof.* Let y∈supp ν and let v be a limit of (y_n−y)/|y_n−y|. From 0=∇I_ρ(y_n)−∇I_ρ(y)=D²I_ρ(y)(y_n−y)+O_ρ(|y_n−y|²) we get D²I_ρ(y)v=0 for every ρ>0. If m(y)=s, then D²I_ρ(y) vanishes on T_y=V, and (4.1) gives ρ∂_ρJ_ρ(y)=sJ_ρ(y) for all ρ>0; with Lemma 3, J_ρ(y)=Gρ^s. By continuity the second assumption implies the first one.
Assume the first one. Then ν(B(y,ρ))≤Gρ^s for y∈supp ν, so ν is absolutely continuous with respect to ℋ^s|_V: ν=fℋ^s|_V. At almost every point of {f>0} ρ^{−s}J_ρ(y)→f(y)∫_Vφ(|w|)dw as ρ→0; so f=c:=G/∫_Vφ(|w|)dw almost everywhere on F={f>0}. For y∈supp ν now c∫_{F}φ(|z−y|/ρ)dz=Gρ^s=c∫_Vφ(|z−y|/ρ)dz, hence V∖F has measure 0 in B(y,ρ) for every ρ. ∎

## 5. The limit is a plane, and α=0

**Proposition 6.** Let ν be the limit of 3.3. If s is not an integer, we have a contradiction, so that Theorem 1 holds. If s is an integer, then almost surely α=0 and ν=c_0ℋ^s|_V, where V is an s-dimensional linear subspace (it may be random) and c_0=(∫_{ℝ^s}η(|w|)dw)^{−1}.

*Proof.* Let g_φ(u)=−sφ(|u|)+ψ(|u|). It has radial cancellation about 0 (it is −(ϱ^sφ)'ϱ^{1−s}), support in B(0,2), and ρ^{−s}∫g_φ((z−y)/ρ)dν(z)=ρ^{−s}(ρ∂_ρJ_ρ−sJ_ρ)(y). So
(5.1) A_ν(y,2ρ)≥cρ^{−s}|(ρ∂_ρJ_ρ−sJ_ρ)(y)|.

*Step 1: k≤s almost surely on {α>0}.* If k>s, then by (5.1) and Lemma 3 A_ν(y,2ρ)→∞ as ρ→∞, for every y∈V. If this happened with positive probability on {α>0}, then Fatou's lemma (in y and in the probability) would contradict Lemma 2(c) with R=2, since ν(B(0,2))>0.

*Step 2: m(y)≥s for ν-almost every y, almost surely on {α>0}.* Let f_ρ(y)=∫_ρ^1A_ν(y,2τ)dτ/τ, 0<ρ<½. By the Cauchy–Schwarz inequality and Lemma 2(c), for every R≥2
E[1_{α>0}α^{−2}ν(B(0,2R))^{−1}∫_{B(0,R)}f_ρ²dν]≤C_dlog²(1/ρ).
If m(y)<s, then for ν-almost every such y Lemma 4 gives θ_ν(y,ρ)≥c_yρ^{m(y)−s} for small ρ, and by (3.1) f_ρ(y)≥c(θ_ν(y,ρ)−θ_ν(y,1)); so f_ρ(y)/log(1/ρ)→∞ as ρ→0. If the set {m(y)<s} had positive ν-measure with positive probability on {α>0}, this would hold in some ball B(0,R), and Fatou's lemma gives a contradiction.

*Step 3: α=0 almost surely.* As m(y)≤k, Steps 1 and 2 show that on {α>0} almost surely m(y)=k=s for ν-almost every y. If s is not an integer, this is impossible. If s is an integer, then ν=cℋ^s|_V by Lemma 5, V a linear subspace; every k∈𝒦 satisfies ∫_Vk dℋ^s=∫_{S∩V}∫_0^∞k(ϱω)ϱ^{s−1}dϱdω=0, so α=A_ν(0,1)=0, a contradiction. Hence P(α>0)=0.

*Step 4: ν is a plane.* Now α_j→0 almost surely. By Lemma 1(i) the variables X_j=α_j^{−2}ν_j(B(0,2R))^{−1}∫_{B(0,2R)}A_{ν_j}(y,ρ)²dν_j(y) and α_j^{−2}A_{ν_j}(0,ρ)² have bounded expectations; so α_j²X_j→0 and A_{ν_j}(0,ρ)→0 in probability, and as in the proof of Lemma 2 we get A_ν(y,ρ)=0 for all ρ>0 and all y∈supp ν∪{0}, almost surely.
By (5.1) ρ∂_ρJ_ρ(y)=sJ_ρ(y), that is J_ρ(y)=c(y)ρ^s for all ρ>0, y∈supp ν∪{0}. Here c(0)>0, because ν≠0. With Lemma 3 (x=0) k=s, so s is an integer: a contradiction if s∉ℤ. If s∈ℤ, Lemma 3 gives c(y)=G for all y∈supp ν, and Lemma 5 gives ν=cℋ^s|_V. Finally θ_ν(0,1)=1 and 0∈V give c=c_0. ∎

**For s∉ℤ the proof of Theorem 1 is complete.** From now on s is an integer, 1≤s<d.

## 6. Integer s: the deviation from the plane

**6.1 Choice of a sequence.** For i,m∈{0,1,2,…} let 𝔞_j^{i,m}(y)=Σ_{l=−m}^{i+4}A_{ν_j}(y,2^l) and
X_j=Σ_{i,m≥0}(1+i+m)^{−6}α_j^{−2}{𝔞_j^{i,m}(0)²+ν_j(B(0,2^i))^{−1}∫_{B(0,2^i)}𝔞_j^{i,m}(y)²dν_j(y)}.
By Lemma 1(i) E X_j≤CΣ_{i,m}(1+i+m)^{−4}(1+m)≤C. So lim inf X_j<∞ almost surely. By Lemma 1(ii), for every i the variable
Y_{j,i}=α_j^{−2}∫_{2^{−i}}^{2^i}{|R_ρν_j(0)|²+ν_j(B(0,2^i))^{−1}∫_{B(0,2^i)}|R_ρν_j|²dν_j}dρ/ρ tends to 0 in L¹; pass first to a subsequence for which Y_{j,i}→0 almost surely for all i. Now fix one point of the probability space where all this and Proposition 6 hold, and pass to a subsequence for which X_j stays bounded.
From now on ν_j is a *deterministic* sequence of finite measures, V a fixed s-dimensional linear subspace, and with a constant M:
(6.1) ν_j→c_0ℋ^s|_V vaguely, α_j=A_{ν_j}(0,1)>0, α_j→0;
(6.2) 𝔞_j^{i,m}(0)²+ν_j(B(0,2^i))^{−1}∫_{B(0,2^i)}(𝔞_j^{i,m})²dν_j≤M(1+i+m)^6α_j² for all i,m≥0 and all j;
(6.3) for every i: ∫_{2^{−i}}^{2^i}{|R_ρν_j(0)|²+∫_{B(0,2^i)}|R_ρν_j|²dν_j}dρ/ρ=o(α_j²) as j→∞.
We shall show that α_j^{−1}A_{ν_j}(0,1)→0, which is absurd. C(i) denotes constants that depend on i and M, but not on j.

**6.2 An exact identity.** For ψ∈C_c^{N+1}(ℝ^d) and y∈ℝ^d the function k_y(z)=(z−y)·∇ψ(z)+sψ(z) has radial cancellation about y, and k_y−k_{y'}=(y'−y)·∇ψ. If supp ψ⊂B(0,2^i) and y∈B(0,2^i), then supp k_y⊂B(y,2^{i+1}); so by 3.1(b), with y'=0,
(6.4) |y·∫∇ψdν_j|≤C(i)||ψ||_{C^{N+1}}(A_{ν_j}(y,2^{i+1})+A_{ν_j}(0,2^{i+1})) for all y∈B(0,2^i).

**6.3 Heights.** Let e_1,…,e_{d−s} be an orthonormal basis of V^⊥, χ∈C_c^∞(B(0,1)) with c_0∫_Vχdℋ^s=1, ψ_a(z)=(z·e_a)χ(z), T_{a,j}=∫∇ψ_adν_j. Since z·e_a=0 on V, T_{a,j}→c_0∫_V∇ψ_adℋ^s=e_a. Let V_j be the orthogonal complement of the span of the T_{a,j}, a≤d−s; for large j it is an s-dimensional subspace, and V_j→V. By (6.4)
dist(y,V_j)≤C(i)(A_{ν_j}(y,2^{i+1})+A_{ν_j}(0,2^{i+1})) for y∈B(0,2^i).
Rotations about 0 preserve all hypotheses. Apply to ν_j a rotation O_j→Id with O_jV_j=V. So we may assume V_j=V. Let P, P^⊥ be the projections onto V, V^⊥, and h_j(y)=α_j^{−1}P^⊥y. By (6.2)
(6.5) ∫_{B(0,2^i)}|h_j|²dν_j≤C(i), and so ν_j({y∈B(0,2^i): |P^⊥y|≥κ})≤C(i)κ^{−2}α_j² (κ>0).
*The same at the scale 2^i.* The measures 2^{−is}ν_j(2^i·) converge to c_0ℋ^s|_V too. The construction applied to them gives subspaces V_j^{(i)}→V (j→∞) with dist(y,V_j^{(i)})≤C2^i(A_{ν_j}(y,2^{i+1})+A_{ν_j}(0,2^{i+1})) for y∈B(0,2^i), j≥j(i), where C does **not** depend on i. Hence
(6.6) ν_j(B(0,2^i))^{−1}∫_{B(0,2^i)}dist(y,V_j^{(i)})²dν_j(y)≤CM(1+i)^62^{2i}α_j² for j≥j(i).

**6.4 Deviation.** Fix ζ∈C_c^∞([0,2)), ζ=1 on [0,1]. For a function q on V let q̃(z)=q(Pz)ζ(|P^⊥z|). Fix q_1∈C_c^∞(V∩B(0,1)) with ∫_Vq_1=1, and put c_j=∫q̃_1dν_j (→c_0),
dev_j(q)=∫q dν_j−c_j∫_Vq dℋ^s for q∈C_c(ℝ^d); so dev_j(q̃_1)=0.

**Lemma 7.** |dev_j(q)|≤C(i)||q||_{C^{N+1}}α_j for all q∈C_c^{N+1}(B(0,2^i)) and large j.
*Proof.* On V the functions q and (q|_V)^~ agree, and their difference is at most C||q||_{C^1}min(1,|P^⊥z|) in B(0,2^i+2) and 0 outside; so by (6.5) we may replace q by (q|_V)^~. Write q|_V=(∫_Vq)q_1+Σ_l∂_{v_l}ψ_l, (v_l) an orthonormal basis of V, ψ_l∈C_c^{N+1}(V∩B(0,2^{i+1})), ||ψ_l||_{C^{N+1}}≤C(i)||q||_{C^{N+1}}
(integrate one variable after the other). Then dev_j((q|_V)^~)=Σ_lv_l·∫∇ψ̃_ldν_j. Let T=∫∇ψ̃_ldν_j; |T|≤C(i)||ψ_l||_{C^1}. For y∈B(0,1), by (6.4), |Py·T|≤|y·T|+α_j|h_j(y)||T|≤C(i)||ψ_l||_{C^{N+1}}(A_{ν_j}(y,2^{i+3})+A_{ν_j}(0,2^{i+3})+α_j|h_j(y)|).
Square, integrate over B(0,1) with respect to ν_j, and use (6.2), (6.5). Since ∫_{B(0,1)}Py⊗Py dν_j→c_0∫_{V∩B(0,1)}w⊗w dw, which is a positive multiple of the identity on V, we get |PT|≤C(i)||ψ_l||_{C^{N+1}}α_j. ∎

**Lemma 8 (no loss of a derivative).** There is C such that for q∈C_c^N(B(0,4)) with ||q||_{C^N}≤1:
(i) |dev_j(q)|≤Cα_j for large j; (ii) if 0<ε≤¼ and |∂^βq|≤ε^{N−|β|} for |β|≤N, then |dev_j(q)|≤Cε^{N−2}α_j for j≥j(ε).
*Proof.* Polar coordinates about a point y: z=y+ϱω. β and β_τ are as in 3.1(c). Let Θ_j=sup{|dev_j(m(ω)β(ϱ))|: ||m||_{C^N(S)}≤1} (polar coordinates about 0); Θ_j≤C.
(a) *Re-centring at 0.* Let q∈C_c^N(B(0,8)), m_q(ω)=∫_0^∞q(ϱω)ϱ^{s−1}dϱ. Then ||m_q||_{C^N(S)}≤C||q||_{C^N}, and q−m_qβ has radial cancellation about 0, so its integral over V is 0 and |∫(q−m_qβ)dν_j|≤C||q||_{C^N}A_{ν_j}(0,8). With (6.2): |dev_j(q)|≤C||q||_{C^N}(α_j+Θ_j).
(b) *Small bumps.* Let q be as in (ii). Let {p_B} be a maximal ε-separated subset of V∩B(0,5) and ζ_B∈C_c^∞(B(p_B,2ε)), |∂^βζ_B|≤C_βε^{−|β|}, 0≤Σ_Bζ_B≤1, Σ_Bζ_B=1 on {z∈B(0,4): |P^⊥z|≤ε/2}; r_B=qζ_B. The function q−Σ_Br_B vanishes on V, is at most ε^N, and lives on {|P^⊥z|≥ε/2}∩B(0,4); by (6.5) its integral is O(ε^{N−2}α_j²).
Let 2^{−m}≤ε<2^{1−m} and 𝔠_j(y)=α_j^{−1}𝔞_j^{3,m}(y)+|h_j(y)|. By (6.2) and (6.5) ∫_{B(0,8)}𝔠_j²dν_j≤C(1+log(1/ε))^6. For j≥j(ε) every ball B(p_B,ε/4) has ν_j-measure ≥cε^s; choose y_B∈supp ν_j in it with 𝔠_j(y_B)² at most the mean of 𝔠_j² over this ball. These balls are disjoint, there are at most Cε^{−s} of them, so by the Cauchy–Schwarz inequality
(6.7) Σ_Bε^s𝔠_j(y_B)≤C(1+log(1/ε))^3.
Fix B, y=y_B, and let m_B(ω)=∫_0^∞r_B(y+ϱω)ϱ^{s−1}dϱ; supp r_B⊂B(y,3ε), ||m_B||_{C^N(S)}≤Cε^{N+s}. In polar coordinates about y, r_B=[r_B−m_Bβ_{3ε}]+m_B[β_{3ε}−β_1]+m_Bβ_1. The first bracket has radial cancellation about y, support in B(y,3ε), and C^N norm ≤Cε^N at the scale 3ε. So by 3.1(b) and (3.2)
|∫r_Bdν_j−∫m_Bβ_1dν_j|≤Cε^{N+s}(A_{ν_j}(y,3ε)+∫_{3ε}^1A_{ν_j}(y,τ)dτ/τ)≤Cε^{N+s}α_j𝔠_j(y).
The two functions r_B and m_Bβ_1 have the same integral over the affine plane V+P^⊥y through y. Replacing this plane by V changes the integrals by at most C|P^⊥y|ε^{N−1+s} and C|P^⊥y|ε^{N+s}, and |P^⊥y|=α_j|h_j(y)|≤α_j𝔠_j(y). Hence |dev_j(r_B)−dev_j(m_Bβ_1)|≤Cε^{N−1+s}α_j𝔠_j(y_B).
Sum over B with (6.7): with q'=Σ_Bm_Bβ_1(|·−y_B|) (each term in polar coordinates about y_B), |dev_j(q)|≤|dev_j(q')|+Cε^{N−2}α_j. Here supp q'⊂B(0,8), ||q'||_{C^N}≤CΣ_Bε^{N+s}≤Cε^N; so by (a)
(6.8) |dev_j(q)|≤Cε^{N−2}α_j+Cε^NΘ_j for j≥j(ε).
(c) *Θ_j≤Cα_j.* Let q=m(ω)β(ϱ), ||m||_{C^N(S)}≤1, and let q^ε=q*κ_ε, κ a mollifier with ∫κ=1 and vanishing moments of the orders 1,…,N−1. Then |∂^β(q−q^ε)|≤Cε^{N−|β|} for |β|≤N and ||q^ε||_{C^{N+1}}≤Cε^{−1}. By Lemma 7 and (6.8) |dev_j(q)|≤C_εα_j+Cε^{N−2}α_j+Cε^NΘ_j. Take the supremum over m and fix ε with Cε^N≤½: Θ_j≤Cα_j for large j.
Now (a) gives (i), and (6.8) gives (ii). ∎

**6.5 Limits.** For q∈C_c^∞(V) let F_j(q)=α_j^{−1}dev_j(q̃); F_j(q_1)=0. By Lemma 7 the F_j are bounded on bounded subsets of C_c^{N+1}(V∩B(0,2^i)); for a subsequence F_j→F, a distribution on V, uniformly on bounded subsets of C_c^{N+2}(V∩B(0,2^i)) for each i. By (6.5), for a further subsequence, the V^⊥-valued measures P_*(ζ(|P^⊥·|)h_jν_j) converge weakly to h c_0ℋ^s|_V with h∈L²_loc(V;V^⊥). Let λ_j=P_*(ζ(|P^⊥·|)ν_j), so ∫q dλ_j=∫q̃dν_j=c_j∫_Vq+α_jF_j(q).

For w∈C_c^∞((0,∞)), w≥0, w≢0, let φ_w(u)=∫_0^∞w(ρ)ρ^{−s−1}φ(u/ρ)dρ/ρ and R^wν(y)=∫w(ρ)R_ρν(y)dρ/ρ=∫(y−z)φ_w(|y−z|)dν(z). φ_w(|u|) is a non-negative C_c^∞ function of |u|². By (6.3), for every i,
(6.9) ∫_{B(0,2^i)}|R^wν_j|²dν_j=o(α_j²), R^wν_j(0)=o(α_j).

**6.6 F=0.** Let Ψ∈C_c^∞(V;V), Ψ̃(y)=Ψ(Py)ζ(|P^⊥y|). By (6.9) and antisymmetry
o(α_j)=∫Ψ̃·R^wν_jdν_j=½∬(Ψ̃(y)−Ψ̃(z))·(y−z)φ_w(|y−z|)dν_j(y)dν_j(z).
If |P^⊥y|,|P^⊥z|≤1, the integrand differs from 𝒢(Py,Pz), 𝒢(w,w')=(Ψ(w)−Ψ(w'))·(w−w')φ_w(|w−w'|), by at most C|P^⊥(y−z)|², on a bounded set; the pairs with |P^⊥y|>1 or |P^⊥z|>1 contribute O(α_j²) by (6.5). So ∬𝒢dλ_jdλ_j=o(α_j).
𝒢 is symmetric and lies in C_c^∞(V×V), ∬_{V×V}𝒢=2∫_VΨ(w)·∫_V(w−w')φ_w(|w−w'|)dw'dw=0, and (F_j⊗F_j)(𝒢)=O(1). Expanding λ_j we get 2c_jα_jF_j(𝒢_1)+O(α_j²)=o(α_j), 𝒢_1(w)=∫_V𝒢(w,w')dw'. Hence F(𝒢_1)=0.
Here 𝒢_1(w)=−∫_VΨ(w')·(w−w')φ_w(|w−w'|)dw'=(Φ_w*div Ψ)(w), Φ_w(u)=∫_{|u|}^∞vφ_w(v)dv≥0, because ∇Φ_w(u)=−uφ_w(|u|). So F(Φ_w*q)=0 for every q∈C_c^∞(V) with ∫_Vq=0 (such q are divergences). Let w concentrate at 0: Φ_w/∫_VΦ_w is an approximate identity, and F(q)=0 for all these q. So F is a constant multiple of ℋ^s|_V, and F(q_1)=0 gives F=0.

**6.7 h is linear.** Now let Ψ∈C_c^∞(V;V^⊥). In the same identity (Ψ̃(y)−Ψ̃(z))·(y−z)=α_j(Ψ̃(y)−Ψ̃(z))·(h_j(y)−h_j(z)). Divide by α_j. Replacing φ_w(|y−z|) by φ_w(|Py−Pz|) costs at most Cα_j∬_{bounded}|h_j(y)−h_j(z)|²dν_jdν_j=O(α_j), and the pairs with |P^⊥y|>1 or |P^⊥z|>1 contribute O(α_j), since |h_j|≤α_j|h_j|² where |P^⊥·|>1. So
½∬(Ψ(Py)−Ψ(Pz))·(h_j(y)−h_j(z))φ_w(|Py−Pz|)ζ(|P^⊥y|)ζ(|P^⊥z|)dν_jdν_j→0.
By weak convergence of the products of measures the limit is c_0²∫_VΨ·(m_wh−φ_w*h), m_w=∫_Vφ_w(|u|)du. Hence φ_w*h=m_wh for all w. So h is smooth, and letting w concentrate at 0 (Taylor's formula) Δh=0 on V.
*Growth.* For i≥1 and j≥j(i) the subspace V_j^{(i)} of 6.3 is the graph over V of a linear map α_jL_{i,j}: V→V^⊥, and dist(y,V_j^{(i)})≥½|P^⊥y−α_jL_{i,j}Py|. By (6.6) the mean of |h_j−L_{i,j}P|² over B(0,2^i) with respect to ν_j is ≤CM(1+i)^62^{2i}, C independent of i. With (6.5) L_{i,j} is bounded in j; let L_{i,j}→L_i. By lower semicontinuity
(mean over V∩B(0,2^i) of |h−L_i|²)≤CM(1+i)^62^{2i}.
h−L_i is harmonic; so |D²h|=|D²(h−L_i)|≤C2^{−2i}·M^{1/2}(1+i)^32^i on V∩B(0,2^{i−1}). As i→∞, D²h=0: h(w)=a+Lw with a∈V^⊥ and L: V→V^⊥ linear.
*The point 0.* P^⊥R^wν_j(0)=−α_j∫h_j(z)φ_w(|z|)dν_j(z)=o(α_j) by (6.9); in the limit c_0∫_V(a+Lw)φ_w(|w|)dw=c_0m_wa=0. So a=0.

**6.8 End of the proof of Theorem 1.** For every j choose k_j∈𝒦 with |∫k_jdν_j|≥½A_{ν_j}(0,1)=½α_j. Pass to a subsequence with k_j→k in C^{N−1}; k has radial cancellation about 0. As ∫_Vk_jdℋ^s=0, ∫k_jdν_j=dev_j(k_j). Let 0<ε≤¼, k_j^ε=k_j*κ_ε with the mollifier of Lemma 8(c). By Lemma 8(ii) |dev_j(k_j−k_j^ε)|≤Cε^{N−2}α_j for j≥j(ε).
For fixed ε, k_j^ε→k^ε=k*κ_ε in C^{N+3}. By Taylor's formula in the direction V^⊥ and (6.5)
α_j^{−1}dev_j(k_j^ε)=F_j(k_j^ε|_V)+∫(h_j(z)·∇)k_j^ε(Pz)ζ(|P^⊥z|)dν_j(z)+O_ε(α_j) → F(k^ε|_V)+c_0∫_V(Lw·∇)k^ε(w)dw=c_0∫_V(Lw·∇)k^ε(w)dw.
So limsup_jα_j^{−1}|∫k_jdν_j|≤Cε^{N−2}+c_0|∫_V(Lw·∇)k^ε(w)dw| for every ε. As ε→0 the last integral tends to ∫_V(Lw·∇)k(w)dw. This is 0: for τ∈ℝ the set {w+τLw: w∈V} is an s-dimensional linear subspace, so the radial cancellation gives ∫_Vk(w+τLw)dw=0 for all τ; differentiate at τ=0.
Hence α_j^{−1}∫k_jdν_j→0, although its modulus is at least ½. This contradiction proves Theorem 1. ∎

## 7. What is used, and in which sense this answers the question

* *From outside:* for 0<s≤1 the inequality (A) of the sheet; for s>1 Theorem A′ and Lemma 7.2 of [A2], Sections 3, 4, 5(a) of [A3] (algebra of three-point forms; both texts have passed a hostile audit and are on the sheet), the T1 theorem for measures with growth, Skorokhod's theorem, and differentiation of measures. Theorem 1 is proved here completely.
* *The energies (iv)* are not estimated and not used. For s∉ℤ Theorem 1 implies (iv) afterwards (the Wolff energy is comparable to a square function of differences of densities, Chousionis–Prat–Tolsa), as Theorem 3 of the sheet does for positive pairs. This is unavoidable: (i)–(iv) are equivalent.
* *Compactness* is used in Theorem 1, as in the source for (iii)⇒(iv). The constants are therefore not explicit. The source asks for a proof "without going through (iv)"; it does not ask for a proof without compactness. For the pairs covered by the sheet there are proofs without compactness.
* *The random zoom* weighted with A_ν² instead of the density has two effects: the averages with cancellation at all points and scales are bounded by the one at the base point, uniformly in the scale; and a structure whose dimension is not s is excluded without any selection of cubes.

## 8. Steps an auditor should attack

1. Lemma 1: the covering argument with the normalization by ν_j(B(0,R)), and that C_d does not depend on R and ρ (this is used for ρ→0, ρ→∞ in Section 5 and for the growth of h in 6.7).
2. Proposition 6, Steps 1 and 2: the use of Fatou's lemma for ρ→∞ and ρ→0; Lemma 3 (the growth exponent at infinity is dim V) and Lemma 4.
3. 6.1: the choice of a deterministic sequence; (6.2) for all i and m at the same time.
4. (6.4) and 6.3: the point 0 may be used as a second base point although it need not belong to supp ν_j.
5. Lemma 8: re-centring at 0, the bumps, the constant in front of Θ_j.
6. 6.6, 6.7: the quadratic terms are O(α_j²); the limit equations; the constant in the growth of h.
7. Section 2: that [A3], Sections 3, 4, 5(a), use positivity only through Lemma 2 (erratum G3 there).

## 9. Literature and proposed sheet text

*Literature.* The question: B. Jaye, F. Nazarov, X. Tolsa, Adv. Math. 339 (2018), Section 1.4 (arXiv:1612.04754). No direct proof is known for the open pairs (sheet N058, three searches until 22 December 2026; keyword searches of arXiv on 29 December 2026, 10 PM PT, found nothing new). Compactness arguments for the square function with one limit measure: the source, Sections 5–11; random zooms with a density cocycle: `reflectionless-all-dimensions`, Theorem 1.4 (weight density²);
the weight A_ν² and the treatment of the linear regime by the kernels (z−y)·∇ψ+sψ are new as far as we can tell. The cylindrical blow-up in the source, Section 11, is a relative of Section 6; there β-numbers are normalized and the limit is a harmonic function; here averages with cancellation are normalized. Verdict: NEW AS FAR AS WE CAN TELL.

```latex
\textbf{Our progress:} the question is answered for all pairs $(s,d)$, $0<s<d$: there is a proof of (iii)$\Rightarrow$(i), hence of (iii)$\Rightarrow$(ii), and (with the elementary implication (ii)$\Rightarrow$(iii)) of (ii)$\Rightarrow$(i), in which the energies (iv) are not used.
\begin{quote}\textbf{Theorem 5.} Let $0<s<d$. There are $M$ and $C$, depending only on $s,d,\varphi$, such that for every finite measure $\nu$ with growth $\Lambda$, every $\delta>0$ and every odd $K\in C^M(\R^d\setminus\{0\})$ with $|\partial^\alpha K(x)|\le|x|^{-s-|\alpha|}$, $|\alpha|\le M$,
\[\int|T_{K,\delta}\nu|^2d\nu\le C\Bigl(\int S_\nu^2\,d\nu+\Lambda^2\nu(\R^d)\Bigr).\]\end{quote}
\emph{Idea.} By Steps~2 and~3 of the proof of Theorem~3, which hold for all $1<s<d$, it suffices to bound the square functions of all averages with cancellation, $A_\nu(x,t)=\sup_k|t^{-s}\int k(\frac{y-x}t)d\nu(y)|$, $\int_0^\infty k(\varrho\omega)\varrho^{s-1}d\varrho=0$ for all $\omega$, by $\int S_\nu^2d\nu+\Lambda^2\nu(\R^d)$.
If this fails, choose a point $x$ and a scale $t$ at random with the weight $A_\nu(x,t)^2$ and zoom. The averages of all points and scales are then bounded in $L^2$ by the one at the base point, and the averages of degree one tend to $0$. In the limit all averages of degree one vanish; the bounds at very large and very small scales force the limit to be an $s$-plane (impossible if $s\notin\Z$).
For integers $s$ one divides the deviation from the plane by the average with cancellation at the base point. Since $k_y(z)=(z-y)\cdot\nabla\psi(z)+s\psi(z)$ has cancellation about $y$ and $k_y-k_{y'}=(y'-y)\cdot\nabla\psi$, the zooms are translation invariant up to the size of these averages; the limit of the normalized deviation satisfies the linearized equations, so it is a constant density and a linear height, which the averages with cancellation do not see. This is a contradiction. The argument uses compactness; the constants are not explicit.
```
