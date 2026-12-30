Curated by Paata Ivanisvili

# Blind reconstruction, second set (A2): force-free structures at one scale; light balls (Theorem 1, Corollary 2, Theorem 3)

Started: 29 December 2026, 20:21 PT. Level 1. Input: only `targets/riesz-all-dimensions/blind_statements_A2.md` (md5 89f384c66fade8e1c8f96f0111e585bf); no other file of that folder, no audit and no other person's report on this target was opened. (I wrote the blind reconstruction of the first set, `n041_blind_reconstruction.md`; the present report does not need it.)

## Status table

| claim | verdict | level | where |
|---|---|---|---|
| Theorem 1 (a) | PROVED | 1 | Sections 1–3 |
| Theorem 1 (b) | PROVED | 1 | Sections 1–3 |
| Corollary 2 | PROVED | 1 | Section 4 |
| Theorem 3 | PROVED | 1 | Sections 5–6 |

## 1. Theorem 1: conventions and tools

𝓜 is the space of locally finite measures on ℝ^d with the vague topology (a Polish space); ν is a random element of 𝓜 with law P. We may enlarge Λ, so let Λ≥1. c₀ denotes constants depending only on d,Λ and on displayed parameters. Notation, for ν≠0, x∈ℝ^d, ρ≥1:

- g(y)=e^{−|y|²/2}, U_ρ(ν,x)=∫e^{−|y−x|²/(2ρ)}dν(y), F₁(ν)=U_1(ν,0), b(ν)=1+log⁺(1/F₁(ν)); so e(ρ)=E U_ρ(ν,0);
- P_{x,ρ}= the probability measure U_ρ(ν,x)^{−1}e^{−|y−x|²/(2ρ)}dν(y), ξ=(y−x)/√ρ, C_ρ(ν,x)=Cov_{P_{x,ρ}}(ξ) (a matrix), ψ_ρ=log U_ρ;
- M(ν)=∫y⊗y g(y)dν(y), N_j(ν)=∫|y|^jg(y)dν(y). So s₁=E tr M/E F₁.

All these functions are covariant: U_ρ(ν−y,x)=U_ρ(ν,x+y), etc.

**Exchange formula.** (EX) E∫h(ν,y)dν(y)=E∫h(ν−y,−y)dν(y) holds for h≥0, hence for signed h if one of the two sides (then also the other one) converges absolutely.

**Invariant σ-field.** A Borel function φ on 𝓜 is called *invariant* if a.s. φ(ν−y)=φ(ν) for ν-a.e. y. If φ=φ' P-a.s., then a.s. φ(ν−y)=φ'(ν−y) for ν-a.e. y, because by (EX) E∫1{φ≠φ'}(ν−y)1{|y|<R}dν(y)=E[1{φ≠φ'}(ν)·ν({|y|<R})]=0. So invariance depends only on the P-class of φ. The Borel sets I with 1_I invariant form a σ-field 𝓘, and φ is invariant iff it is 𝓘-measurable. If w is bounded and invariant (scalar or matrix valued), then (EX) applied to w(ν)h(ν,y) gives
(EX_w) E[w(ν)∫h(ν,y)dν(y)]=E[w(ν)∫h(ν−y,−y)dν(y)].

**Reduction.** Clearly {ν≠0}∈𝓘, and e(1)>0 gives p:=P(ν≠0)>0. By (EX_w) with w=1{ν≠0} the conditional law given {ν≠0} is unimodular and satisfies all hypotheses; e is multiplied by 1/p, and s₁ and the liminf in (a),(b) do not change. **From now on ν≠0 a.s.** Then U_ρ(ν,x)>0 for all x and ρ, in particular F₁(ν)>0 and F₁(ν−y)=U_1(ν,y)>0 for all y.

**Lemma 1.1.** Let k∈{0,1,2,3}, j,m≥0.
(i) For ρ≥1: ∫|ξ|^ke^{−|ξ|²/4}dν(y)≤c₀ρ^{d/2} and U_ρ(ν,x)≤c₀ρ^{d/2}.
(ii) For ρ≥2: U_ρ(ν,x)≥e^{−|x|²/ρ}F₁(ν).
(iii) For ρ≥2: E_{P_{x,ρ}}|ξ|^k≤c₀(log ρ+|x|²+b(ν))^{k/2}.
(iv) |∇ψ_ρ|≤ρ^{−1/2}E_{P_{x,ρ}}|ξ|, ρ∇²ψ_ρ=C_ρ−I, |∇³ψ_ρ|=ρ^{−1}|∇C_ρ|≤c₀ρ^{−3/2}E_{P_{x,ρ}}|ξ|³ (derivatives in x).
(v) N_j≤c₀(j)F₁^{1/2}, hence N_j b^m≤c₀(j,m).
(vi) tr C_ρ(ν,x)≤E_{P_{x,ρ}}|ξ|²≤4log(U_{2ρ}(ν,x)/U_ρ(ν,x)).
*Proof.* (i) Cover ℝ^d by unit balls centred at a lattice; each has mass ≤Λ; compare the sum with an integral. (ii) |z−x|²≤2|z|²+2|x|² and 1/ρ≤1/2. (iii) By (i), ∫_{|ξ|>R}|ξ|^ke^{−|ξ|²/2}dν≤c₀e^{−R²/4}ρ^{d/2}. So E|ξ|^k≤R^k+c₀e^{−R²/4}ρ^{d/2}/U_ρ(ν,x); take R²=4(1+log⁺(ρ^{d/2}/U_ρ(ν,x))) and use (ii); note log ρ+|x|²+b≥1. (iv) ∇U_ρ=∫(y−x)ρ^{−1}e^{…}dν etc.: ∇ψ_ρ=ρ^{−1/2}Eξ, ∇²ψ_ρ=ρ^{−1}(Cov(ξ)−I), and ∇³ψ_ρ=ρ^{−3/2}·(third central moment tensor of ξ). (v) Cauchy–Schwarz: N_j²≤∫|y|^{2j}g dν·F₁≤c₀(j)F₁; and F₁≤c₀. (vi) Jensen: E[|ξ|²/4]≤log E e^{|ξ|²/4}=log(U_{2ρ}/U_ρ). ∎

**Lemma 1.2 (positivity).** Let γ(u)=e^{−|u|²}, W(ν,z)=∫γ(y−z)dν(y)>0, c_d=(2/π)^{d/2}. For every bounded invariant function w and all i,j
(1.1) E[w∫(δ_{ij}−y_iy_j)g(y)dν(y)]=c_dE[w∫γ(z)∂_{z_i}W(ν,z)∂_{z_j}W(ν,z)W(ν,z)^{−1}dz],
where the right side converges absolutely. Consequently, with M̄:=E[M|𝓘] and F̄₁:=E[F₁|𝓘],
(1.2) 0≤M̄≤F̄₁I a.s.
*Proof.* From |x−z|²+|y−z|²=2|z−(x+y)/2|²+|x−y|²/2 we get g(x−y)=c_d∫γ(x−z)γ(y−z)dz. Apply ∂_{x_i}∂_{y_j} and put x=0:
(δ_{ij}−y_iy_j)g(y)=c_d∫(∂_iγ)(−z)(∂_jγ)(y−z)dz.
Let G_j(ν,z)=∫(∂_jγ)(y−z)dν(y)=−∂_{z_j}W(ν,z); |G_j|≤c₀. Integrate in dν(y) and insert 1=W(ν,z)^{−1}∫γ(y−z)dν(y):
∫(δ_{ij}−y_iy_j)g(y)dν(y)=c_d∫(∂_iγ)(−z)G_j(ν,z)dz=c_d∫h(ν,y)dν(y), h(ν,y)=∫(∂_iγ)(−z)G_j(ν,z)γ(y−z)W(ν,z)^{−1}dz.
With absolute values inside, ∫…dν(y)≤∫|∂_iγ(−z)||G_j(ν,z)|dz≤c₀, so (EX_w) may be applied. As G_j(ν−y,z)=G_j(ν,z+y), W(ν−y,z)=W(ν,z+y), the substitution z'=z+y and γ(−z')=γ(z') give
h(ν−y,−y)=∫(∂_iγ)(y−z')G_j(ν,z')γ(z')W(ν,z')^{−1}dz', ∫h(ν−y,−y)dν(y)=∫G_i(ν,z')G_j(ν,z')γ(z')W(ν,z')^{−1}dz'.
This is (1.1). If w≥0 is a bounded invariant scalar and e∈ℝ^d, multiply (1.1) by e_ie_j and sum: E[w e·(F₁I−M)e]≥0. So e·(F̄₁I−M̄)e≥0 a.s. for each e in a countable dense set, hence for all e. M̄≥0 is clear. ∎

## 2. The growth lemma

**Lemma 2.1.** Let ν be as in Theorem 1, ν≠0 a.s. Let I₀∈𝓘, P(I₀)>0, and let k₀≥0 be an integer with rank M̄≥k₀ a.s. on I₀. Then liminf_{T→∞}2log E[1_{I₀}U_T(ν,0)]/log T≥k₀.

*Idea.* Test the force-free condition ∫y g dν=0 with the vector A∇log U_ρ(ν,0), where ρ→∞ and A is an inverse of M̄. By exchange this gives E[tr(M(ν)A(C_ρ(ν,0)−I))]→0. The average of C_ρ over log-scales is asymptotically an invariant function, so M may be replaced by M̄, and M̄A is a projection of rank ≥k₀. So on average tr C_ρ≥k₀, while ρ∂_ρlog U_ρ(ν,0)≥½tr C_ρ.

*Proof. Step 1 (choice of A).* For κ>0 let Π=1_{[κ,∞)}(M̄) (spectral projection) and A=M̄^{−1}Π (zero on ker Π). Both are symmetric, invariant (functions of M̄), |A|≤1/κ and M̄A=Π. As κ↓0, rank Π↑rank M̄; so for some κ, which we fix, I₁:=I₀∩{rank Π≥k₀}∈𝓘 has P(I₁)>0. Let w=1_{I₁}. In this proof c₀ may also depend on κ.

*Step 2 (the force-free identity).* Let ρ≥2. Since ∫y g(y)dν(y)=0 a.s., E[w∫(Ay)·∇ψ_ρ(ν,0)g(y)dν(y)]=0. The integral converges absolutely: by Lemma 1.1(iii)–(v), E[N₁|∇ψ_ρ(ν,0)|]≤c₀(ρ). Apply (EX_w) (w and A are invariant, ∇ψ_ρ(ν−y,0)=∇ψ_ρ(ν,y), and y→−y changes the sign of Ay): E[w∫(Ay)·∇ψ_ρ(ν,y)g(y)dν(y)]=0. Subtract:
(2.1) E[w∫(Ay)·(∇ψ_ρ(ν,y)−∇ψ_ρ(ν,0))g(y)dν(y)]=0.
Taylor's formula and Lemma 1.1(iii),(iv) on the segment [0,y] give
ρ|∇ψ_ρ(ν,y)−∇ψ_ρ(ν,0)−∇²ψ_ρ(ν,0)y|≤c₀ρ^{−1/2}|y|²(log ρ+|y|²+b)^{3/2}≤c₀ρ^{−1/2}(1+log ρ)^{3/2}|y|²(1+|y|)³b^{3/2}.
Multiply (2.1) by ρ and use ρ∇²ψ_ρ=C_ρ−I, ∫(Ay)·((C_ρ−I)y)g dν=tr(M A(C_ρ−I)) and N_jb^{3/2}≤c₀:
(2.2) |E[w tr(M(ν)A(ν)(C_ρ(ν,0)−I))]|≤c₀ρ^{−1/2}(1+log ρ)^{3/2}, ρ≥2.

*Step 3 (averages over scales).* For T≥3 let c̄_T(ν)=(log T)^{−1}∫_2^TC_ρ(ν,0)dρ/ρ, a positive semidefinite matrix. By Lemma 1.1(vi), and since ρ→U_ρ(ν,0) is increasing,
∫_2^Ttr C_ρ(ν,0)dρ/ρ≤4∫_2^T(log U_{2ρ}−log U_ρ)(ν,0)dρ/ρ=4(∫_T^{2T}−∫_2^4)log U_ρ(ν,0)dρ/ρ≤4log2·(log U_{2T}(ν,0)−log F₁(ν)),
so by Lemma 1.1(i)
(2.3) tr c̄_T(ν)≤c₀(1+b(ν)/log T)≤2c₀b(ν).
Averaging (2.2) with weight dρ/(ρ log T) over [2,T] (∫_2^∞ρ^{−1/2}(1+log ρ)^{3/2}dρ/ρ<∞):
(2.4) lim_{T→∞}E[w tr(M(ν)A(ν)(c̄_T(ν)−I))]=0.
(Fubini is allowed since |M|tr C_ρ(ν,0)≤c₀(ρ)N₂b≤c₀(ρ).)

*Step 4 (limits are invariant).* Let T_j→∞. The matrices c̄_{T_j}/b are bounded in L^∞(P), and L¹(P) is separable. So, after passing to a subsequence, there is a matrix function c_* with
(2.5) E[φc̄_{T_j}]→E[φc_*] for all φ with E[|φ|b]<∞.
c_*≥0, and by (2.3) E[φ tr c_*]≤lim(c₀E φ+c₀E[φb]/log T_j)=c₀E φ for bounded φ≥0 with E[φb]<∞; so tr c_*≤c₀ a.s.
*Claim: c_* is invariant.* Let R<∞, η>0 and let h be Borel, |h|≤1, h(ν,y)=0 unless |y|<R, F₁(ν)≥η, F₁(ν−y)≥η. Since C_ρ(ν−y,0)=C_ρ(ν,y) and |∇C_ρ|=ρ|∇³ψ_ρ|, Lemma 1.1 gives, where h≠0, |C_ρ(ν−y,0)−C_ρ(ν,0)|≤c₀(R,η)ρ^{−1/2}(1+log ρ)^{3/2}, hence |c̄_T(ν−y)−c̄_T(ν)|≤c₀(R,η)/log T. Therefore, as ν({|y|<R})≤c₀(R),
E∫h(ν,y)(c̄_{T_j}(ν−y)−c̄_{T_j}(ν))dν(y)→0.
On the other hand, by (EX) this equals E[c̄_{T_j}(ν)(h₁(ν)−h₂(ν))] with h₁(ν)=∫h(ν−y,−y)dν(y), h₂(ν)=∫h(ν,y)dν(y); both are bounded and vanish if F₁(ν)<η. So by (2.5), and (EX) again, it converges to E[c_*(h₁−h₂)]=E∫h(ν,y)(c_*(ν−y)−c_*(ν))dν(y). This is 0 for all such h; hence a.s. c_*(ν−y)=c_*(ν) for ν-a.e. y with |y|<R, F₁(ν)≥η, F₁(ν−y)≥η. Let R→∞, η→0; F₁(ν)>0 and F₁(ν−y)>0 always hold, so the claim follows.

*Step 5 (replacing M by M̄).* Let v≥0 be bounded and invariant. Everything in Steps 1–3 holds with w replaced by wv (only boundedness and invariance of w were used). By (2.4), (2.5) with φ=wvM_{ij}A_{kl} (E[|M|b]≤c₀ by Lemma 1.1(v)): E[wv tr(M A(c_*−I))]=0. Since w,v,A,c_* are bounded and 𝓘-measurable, M may be replaced by M̄, and tr(M̄A(c_*−I))=tr(Π(c_*−I)). As v is arbitrary (also v replaced by the indicator of the positivity set of ±tr(Π(c_*−I))): tr(Πc_*)=rank Π a.s. on I₁. Since c_*≥0,
(2.6) tr c_*≥tr(Πc_*)=rank Π≥k₀ a.s. on I₁.

*Step 6 (growth of the logarithm).* ρ∂_ρlog U_ρ(ν,0)=½E_{P_{0,ρ}}|ξ|²≥½tr C_ρ(ν,0). So for T≥3
(2.7) log U_T(ν,0)≥log F₁(ν)+½(log T)·tr c̄_T(ν).
Choose η>0 such that φ:=1_{I₁}1{F₁≥η} has E φ>0. Then E[φlog U_{T_j}(ν,0)]≥(log η)E φ+½(log T_j)E[φtr c̄_{T_j}], and E[φtr c̄_{T_j}]→E[φtr c_*]≥k₀E φ by (2.5), (2.6). By Jensen's inequality for the probability measure φP/E φ,
log(E[φU_{T_j}(ν,0)]/E φ)≥E[φlog U_{T_j}(ν,0)]/E φ≥½(k₀−o(1))log T_j.
As φ≤1_{I₀}, liminf_j2log E[1_{I₀}U_{T_j}(ν,0)]/log T_j≥k₀. Every sequence T→∞ has a subsequence with this property, so the lemma is proved. ∎

## 3. Theorem 1 — PROVED (level 1)

Let ν≠0 a.s. (reduction in Section 1). F̄₁>0 a.s., because E[F₁;F̄₁=0]=E[F̄₁;F̄₁=0]=0 and F₁>0. By (1.2) all eigenvalues of M̄ lie in [0,F̄₁], hence
(3.1) tr M̄≤F̄₁·rank M̄ a.s.

**(a)** E[tr M̄−s₁F̄₁]=E tr M−s₁E F₁=0. So I₀:={tr M̄≥s₁F̄₁}∈𝓘 has P(I₀)>0. By (3.1), rank M̄≥s₁ on I₀, that is rank M̄≥⌈s₁⌉. Lemma 2.1 with k₀=⌈s₁⌉ and e(T)≥E[1_{I₀}U_T(ν,0)] give liminf 2log e(T)/log T≥⌈s₁⌉. ∎

**(b)** Let liminf 2log e(ρ)/log ρ≤s₁. By (a), ⌈s₁⌉≤s₁; so k:=s₁ is an integer ≥0. If P(rank M̄≥k+1)>0, Lemma 2.1 with I₀={rank M̄≥k+1} would give liminf 2log e/log ρ≥k+1>s₁. So rank M̄≤k a.s., and by (3.1) tr M̄≤kF̄₁. Since E tr M̄=s₁E F₁=kE F̄₁, we have tr M̄=kF̄₁ a.s. With (1.2) and rank M̄≤k this means: rank M̄=k and all k nonzero eigenvalues are equal to F̄₁. Thus M̄=F̄₁Π, where Π is the orthogonal projection onto the (random, 𝓘-measurable) subspace V=M̄(ℝ^d), dim V=k.

*ν lives on V.* I−Π is bounded and invariant, so 0=E tr((I−Π)M̄)=E tr((I−Π)M)=E∫|(I−Π)y|²g(y)dν(y). So a.s. supp ν⊂V.

*ν is invariant under translations by vectors of V.* Apply (1.1) with w=Π_{ij} and sum over i,j:
0=E tr(Π(F̄₁I−M̄))=E tr(Π(F₁I−M))=c_dE∫γ(z)|Π∇_zW(ν,z)|²W(ν,z)^{−1}dz.
So a.s. Π∇_zW(ν,z)=0 for a.e. z and, by continuity, for all z. Hence W(ν,z+v)=W(ν,z) for v∈V, i.e. γ∗ν=γ∗(ν−v). Both ν and ν−v are tempered (unit balls have mass ≤Λ), and the Fourier transform of γ is smooth without zeros; so ν̂ and the Fourier transform of ν−v coincide on C_c^∞, and ν−v=ν.

So a.s. ν is a nonzero locally finite translation invariant measure on V≅ℝ^k, that is ν=c·ℋ^k|_V with c>0 (for k=0: ν=cδ_0). For the original law (before the reduction) this holds a.s. on {ν≠0}. ∎

## 4. Corollary 2 — PROVED (level 1)

Suppose that for some s∉ℤ, d, Λ there is no δ. Then for δ_j=1/j there are finite measures μ_j satisfying the hypotheses with δ=δ_j and
(4.1) ∫|∫(x−y)g(x−y)dμ_j(y)|²dμ_j(x)<δ_jμ_j(ℝ^d);
in particular m_j:=μ_j(ℝ^d)>0. Let 𝓜_Λ={ν: ν(B(x,r))≤Λr^s for all x∈ℝ^d, r≥1}. With the vague topology it is compact and metrizable (closed balls: if ν_j→ν, then ν(B(x,r))≤liminf ν_j(B(x,r'))≤Λr'^s for r'>r; let r'↓r). Let P_j be the law of μ_j−x, where x is chosen with law μ_j/m_j; P_j lives on 𝓜_Λ.

*P_j is unimodular.* With ν=μ_j−x, y=z−x we have ν−y=μ_j−z, −y=x−z, so the two sides of the exchange formula are m_j^{−1}∬h(μ_j−x,z−x)dμ_j(z)dμ_j(x) and m_j^{−1}∬h(μ_j−z,x−z)dμ_j(z)dμ_j(x), which are equal.

*Limit.* Let P_j→P weakly (subsequence). If h≥0 is continuous on 𝓜_Λ×ℝ^d with support in 𝓜_Λ×B(0,R), then ν→∫h(ν,y)dν(y) and ν→∫h(ν−y,−y)dν(y) are continuous on 𝓜_Λ (uniform continuity of h on compact sets; (ν,y)→ν−y is continuous). So the exchange formula passes to P for such h; both sides are integrals of h against locally finite measures on 𝓜_Λ×ℝ^d, so these measures coincide and P is unimodular. For every polynomial q the function ν→∫q(y)g(y)dν(y) is continuous and bounded on 𝓜_Λ (uniformly small tails). Hence under P:
- e(1)=lim m_j^{−1}∬g(x−y)dμ_jdμ_j≥Λ^{−1}>0;
- E|∫y g(y)dν(y)|²=lim m_j^{−1}∫|∫(y−x)g(y−x)dμ_j(y)|²dμ_j(x)=0 by (4.1);
- E∫|y|²g(y)dν(y)≥lim(s−δ_j)m_j^{−1}∬g(x−y)dμ_jdμ_j=s e(1), i.e. s₁≥s;
- ν(B(x,1))≤Λ, and for ρ≥1: e(ρ)≤E[ν(B(0,√ρ))+Σ_{i≥0}e^{−4^i/2}ν(B(0,2^{i+1}√ρ))]≤C(s)Λρ^{s/2}.
So the hypotheses of Theorem 1 hold and liminf 2log e(ρ)/log ρ≤s. By Theorem 1(a) it is ≥⌈s₁⌉≥⌈s⌉>s (s∉ℤ). Contradiction. ∎

## 5. Theorem 3: tools

0<s<d, Λ≥1, 0<ε₀≤1. C denotes constants depending only on s,d,Λ,ε₀. Let 𝒢={ν: ν(B(x,r))≤Λr^s for all x∈ℝ^d, r>0}; it is compact and metrizable in the vague topology. For ν∈𝒢 put
b_ν(x,r)=r^{−s−2}∫(x−y)e^{−|x−y|²/(2r²)}dν(y); then (5.1) |b_ν(x,r)|≤C/r, |∇_xb_ν(x,r)|≤C/r²,
because ∫(|x−y|/r)^ke^{−|x−y|²/(2r²)}dν(y)≤C(k)r^s. A Lipschitz function φ:ℝ^d→ℝ with compact support is *ν-admissible* if ∫φdν=0; then we put T_ν(φ)=∫_0^∞(∫φ(x)b_ν(x,r)dν(x))dr. We call ν∈𝒢 *reflectionless* if T_ν(φ)=0 for all ν-admissible φ. (With c_s=∫_0^∞ρ^{−s−2}e^{−1/(2ρ²)}dρ one has c_su|u|^{−s−1}=∫_0^∞r^{−s−2}u e^{−|u|²/(2r²)}dr, so T_ν(φ)/c_s is the usual weak form of ∫φ·(Riesz transform of ν)dν.) For a∈ℝ^d, ϱ>0 let ν_{a,ϱ}(E)=ϱ^{−s}ν(a+ϱE)∈𝒢.

**Lemma 5.1.** Let ν∈𝒢, supp φ⊂B(a,ϱ), |φ|≤1, Lip φ≤2/ϱ. (i) |∫φb_ν(·,r)dν|≤Cϱ^{s−1} for all r>0. (ii) If ∫φdν=0 and r≥ϱ, then |∫φb_ν(·,r)dν|≤Cϱ^{s+1}r^{−2}. So T_ν(φ) converges absolutely. (iii) T_{ν_{a,ϱ}}(φ)=ϱ^{−s}T_ν(φ((·−a)/ϱ)).
*Proof.* (i) The kernel is odd, so the integral equals ½r^{−s−2}∬(x−y)e^{−|x−y|²/(2r²)}(φ(x)−φ(y))dν(x)dν(y). Here |φ(x)−φ(y)|≤2|x−y|/ϱ, and it is 0 unless x or y is in B(a,ϱ). So the modulus is ≤2r^{−s−2}ϱ^{−1}∫_{B(a,ϱ)}∫|x−y|²e^{−|x−y|²/(2r²)}dν(y)dν(x)≤Cϱ^{−1}ν(B(a,ϱ)). (ii) Replace b_ν(x,r) by b_ν(x,r)−b_ν(a,r) and use (5.1). (iii) b_{ν_{a,ϱ}}(x,r)=ϱb_ν(a+ϱx,ϱr); substitute. ∎

**Lemma 5.2.** Let ν_j∈𝒢, ν_j→ν vaguely, and suppose that for every ϱ there are τ_j(ϱ)→0 with |T_{ν_j}(φ)|≤τ_j(ϱ)sup|φ| for all ν_j-admissible φ with supp φ⊂B(0,ϱ). Then ν∈𝒢 and ν is reflectionless.
*Proof.* ν∈𝒢 by compactness. Let φ be ν-admissible, supp φ⊂B(0,ϱ−1), and let ψ:ℝ^d→[0,1] be Lipschitz, ψ=1 on B(0,ϱ−1), supp ψ⊂B(0,ϱ). If ∫ψdν=0 then φ=0 ν-a.e. and T_ν(φ)=0. Otherwise α_j:=∫φdν_j/∫ψdν_j→0, and φ_j=φ−α_jψ is ν_j-admissible. For fixed r, b_{ν_j}(·,r)→b_ν(·,r) pointwise (uniformly small tails), and by (5.1) locally uniformly; so ∫φ_jb_{ν_j}(·,r)dν_j→∫φb_ν(·,r)dν. By Lemma 5.1 these numbers are ≤C_φmin(1,r^{−2}) uniformly in j. Dominated convergence: T_ν(φ)=lim T_{ν_j}(φ_j)=0. ∎

**Lemma 5.3.** Let ν∈𝒢 be reflectionless, z∈ℝ^d, 0<δ≤1, ν(B(z,δ))≥ε₀δ^s, ν(B(z,1))≥ε₀. Then |∫_δ^1b_ν(z,r)dr|≤C.
*Proof.* For ϱ∈{δ,1} let χ_ϱ(x)=min(1,(2−|x−z|/ϱ)_+), I_ϱ=∫χ_ϱdν≥ε₀ϱ^s, β_ϱ(r)=I_ϱ^{−1}∫χ_ϱb_ν(·,r)dν. By Lemma 5.1(i) (ball B(z,2ϱ)) |β_ϱ(r)|≤C/ϱ, and by (5.1) |β_ϱ(r)−b_ν(z,r)|≤Cϱ/r². The function χ_δ/I_δ−χ_1/I_1 is ν-admissible, so 0=∫_0^∞(β_δ−β_1)dr, that is
−∫_δ^1b_ν(z,r)dr=∫_0^δβ_δdr−∫_0^1β_1dr+∫_δ^1(β_δ−b_ν(z,·))dr+∫_1^∞(β_δ−β_1)dr.
The four terms are bounded by C, C, C∫_δ^∞δr^{−2}dr=C and C∫_1^∞(δ+1)r^{−2}dr≤2C. ∎

**Lemma 5.4.** Let s∉ℤ. There is no reflectionless ν∈𝒢 with 0∈supp ν and
(5.2) ν(B(y,ρ))≥ε₀ρ^s for all y∈supp ν and all ρ>0.
(This is a reflectionless-measure version of a theorem of M. Vihtilä, Proc. Amer. Math. Soc. 124 (1996), 3797–3804. The proof below is self-contained: blow up at a point where a ball in the complement touches the support.)
*Proof.* For an integer 0≤n≤d let (A_n) be the statement: there is a reflectionless ν∈𝒢 with 0∈supp ν, (5.2), and supp ν contained in an n-dimensional linear subspace X.

*(A_n) is false for n<s.* B(0,1)∩X is covered by ≤C_nρ^{−n} balls of radius ρ∈(0,1), so ν(B(0,1))≤C_nΛρ^{s−n}→0 as ρ→0, contradicting (5.2).

*(A_n) implies (A_{n−1}) if n>s.* Let ν, X be as in (A_n).
(1) supp ν≠X: otherwise choose ≥c_nρ^{−n} points of X∩B(0,1) with mutual distances >2ρ, ρ<1; the disjoint balls B(y_i,ρ)⊂B(0,2) have mass ≥ε₀ρ^s each, so c_nε₀ρ^{s−n}≤2^sΛ, which is false for small ρ.
(2) Let p∈X∖supp ν, let z∈supp ν be a point nearest to p, R=|z−p|>0, e=(z−p)/R∈X. For y∈supp ν: R²≤|y−p|²=|y−z|²+2R(y−z)·e+R², so (y−z)·e≥−|y−z|²/(2R).
(3) Put a_±(r)=r^{−s−2}∫((y−z)·e)_±e^{−|y−z|²/(2r²)}dν(y). Then −e·b_ν(z,r)=a_+(r)−a_−(r), and 0≤a_−(r)≤(2R)^{−1}r^{−s−2}∫|y−z|²e^{−|y−z|²/(2r²)}dν(y)≤C/R. By (5.2) Lemma 5.3 applies at z for every δ∈(0,1]: ∫_δ^1a_+dr≤C+C/R. Let δ→0: ∫_0^1r(a_++a_−)(r)dr/r<∞. Hence there are r_j→0 with
r_j(a_++a_−)(r_j)=∫|y·e|e^{−|y|²/2}dν_{z,r_j}(y)→0.
(4) Let ν_{z,r_j}→ν' vaguely (subsequence). By Lemma 5.1(iii) and Lemma 5.2 (with τ_j=0) ν'∈𝒢 is reflectionless. Further ∫|y·e|e^{−|y|²/2}dν'(y)=0, and supp ν_{z,r_j}⊂X (z∈X); so supp ν'⊂X∩e^⊥, a subspace of dimension n−1. The measures ν_{z,r_j} satisfy (5.2) and 0∈supp ν_{z,r_j}. We use the following fact:
(5.3) if ν_j→ν' vaguely, y_j→y, ρ_j→ρ>0, then limsup ν_j(B(y_j,ρ_j))≤ν'(B(y,ρ))
(for η>0, B(y_j,ρ_j)⊂B(y,ρ+η) for large j; let j→∞, then η→0). It gives ν'(B(0,ρ))≥ε₀ρ^s, so 0∈supp ν'. If y∈supp ν', there are y_j∈supp ν_{z,r_j} with y_j→y, and (5.3) gives ν'(B(y,ρ))≥ε₀ρ^s. So (A_{n−1}) holds.

If the lemma were false, (A_d) would be true. As s<d and s∉ℤ, the implication can be used for n=d,d−1,…,⌈s⌉ (all are >s), and gives (A_{⌈s⌉−1}) with ⌈s⌉−1<s. Contradiction. ∎

**Lemma 5.5.** Let μ∈𝒢 be finite and let R^s_μ be bounded on L²(μ). For μ-a.e. x₀ and every ϱ<∞ there are numbers τ(r)→0 (r→0) with |T_{μ_{x₀,r}}(φ)|≤τ(r)sup|φ| for all μ_{x₀,r}-admissible φ with supp φ⊂B(0,ϱ).
*Proof.* Let K(u)=u|u|^{−s−1} and R_ε1(x)=∫_{|x−y|>ε}K(x−y)dμ(y). These functions are bounded in L²(μ) (μ is finite); let R_{ε_i}1→g weakly in L²(μ), ε_i→0. For Lipschitz φ with compact support, by oddness,
∫φR_ε1dμ=½∬_{|x−y|>ε}K(x−y)(φ(x)−φ(y))dμ(x)dμ(y).
The integrand is dominated by Lip(φ)|x−y|^{1−s}1{|x−y|<1}+2sup|φ|, which is integrable since ∫_{|x−y|<1}|x−y|^{1−s}dμ(y)≤CΛ. Let ε=ε_i→0, insert c_sK(u)=∫_0^∞r^{−s−2}u e^{−|u|²/(2r²)}dr and use Fubini and oddness once more:
(5.4) c_s∫φg dμ=∫_0^∞∫φ(x)b_μ(x,r)dμ(x)dr=T_μ(φ) for all μ-admissible φ.
By the Lebesgue–Besicovitch theorem (Mattila, *Geometry of Sets and Measures in Euclidean Spaces*, Cor. 2.14), for μ-a.e. x₀: ∫_{B(x₀,r)}|g−g(x₀)|dμ=o(μ(B(x₀,r))), r→0. For such x₀ and φ as in the lemma put Φ(x)=φ((x−x₀)/r). Then ∫Φdμ=0, and by Lemma 5.1(iii) and (5.4)
|T_{μ_{x₀,r}}(φ)|=r^{−s}|T_μ(Φ)|=c_sr^{−s}|∫Φ(g−g(x₀))dμ|≤c_ssup|φ|·r^{−s}∫_{B(x₀,ϱr)}|g−g(x₀)|dμ=sup|φ|·o(1)·Λϱ^s. ∎

## 6. Theorem 3 — PROVED (level 1)

Suppose the theorem is false for some s∉ℤ, d, Λ, ε₀. Then for every integer j≥2 it fails with L=j, c=1/j: there are a finite μ_j∈𝒢 with R^s_{μ_j} bounded on L²(μ_j) and a set E_j, not contained in a μ_j-null set, such that for each x∈E_j and each r₀>0 there is r∈(0,r₀) with
μ_j(B(x,r))≥ε₀r^s and ∫_{B(x,2r)}∫_{r/j}^r1{μ_j(B(y,ρ))<ε₀ρ^s}(dρ/ρ)dμ_j(y)<j^{−1}μ_j(B(x,r)).
Choose x_j∈E_j in the full-measure set of Lemma 5.5 for μ_j. Apply that lemma with ϱ=j, and then choose r_j as above so small that τ(r_j)≤1/j. (The norm of R^s_{μ_j} influences only the choice of r_j; this is why it does not enter L and c.) Put ν_j=(μ_j)_{x_j,r_j}∈𝒢. Since ν_j(B(y,ρ))=r_j^{−s}μ_j(B(x_j+r_jy,r_jρ)), we have

(6.1) ν_j(B(0,1))≥ε₀;
(6.2) ∫_{B(0,2)}∫_{1/j}^11{ν_j(B(y,ρ))<ε₀ρ^s}(dρ/ρ)dν_j(y)<j^{−1}ν_j(B(0,1))≤Λ/j;
(6.3) |T_{ν_j}(φ)|≤j^{−1}sup|φ| for all ν_j-admissible φ with supp φ⊂B(0,j).

Let ν_j→ν vaguely (subsequence). By (6.3) and Lemma 5.2, ν∈𝒢 is reflectionless. By (6.1) and (5.3), ν(B(0,1))≥ε₀.

**Claim.** ν(B(y,ρ))≥ε₀ρ^s for all y∈supp ν with |y|<2 and all 0<ρ<1.
*Proof.* Let O={(y,ρ): |y|<2, 0<ρ<1, ν(B(y,ρ))<ε₀ρ^s}. By (5.3) with ν_j replaced by ν, O is open. Let K⊂O be compact. For all large j we have ν_j(B(y,ρ))<ε₀ρ^s for all (y,ρ)∈K; otherwise there are, for infinitely many j, (y_j,ρ_j)∈K with ν_j(B(y_j,ρ_j))≥ε₀ρ_j^s, and a limit point (y,ρ)∈K satisfies ν(B(y,ρ))≥ε₀ρ^s by (5.3), which contradicts K⊂O. Let λ=dρ/ρ on (0,1), and let f be continuous, 0≤f≤1, with compact support K⊂O. By (6.2), as soon as also 1/j<min{ρ: (y,ρ)∈K},
∫f d(ν_j⊗λ)≤∫_{B(0,2)}∫_{1/j}^11{ν_j(B(y,ρ))<ε₀ρ^s}dλ(ρ)dν_j(y)≤Λ/j→0,
and the left side tends to ∫f d(ν⊗λ). So (ν⊗λ)(O)=0. Hence for ν-a.e. y with |y|<2 the inequality ν(B(y,ρ))≥ε₀ρ^s holds for a.e. ρ∈(0,1), and therefore for all ρ∈(0,1), because ν(B(y,ρ))=lim_{ρ'↓ρ}ν(B(y,ρ')) for closed balls. Such y are dense in supp ν∩{|y|<2}, and by (5.3) the inequality extends to all y in this set. ∎

**Blow-up and conclusion.** As ν(B(0,1))>0, there is y₀∈supp ν∩B(0,1). Let ν_{y₀,1/i}→ν̃ vaguely along a subsequence of i→∞. By Lemma 5.1(iii) and Lemma 5.2 (τ=0), ν̃∈𝒢 is reflectionless. Let ρ>0. By the claim, ν_{y₀,1/i}(B(0,ρ))=i^sν(B(y₀,ρ/i))≥ε₀ρ^s for i>ρ, so ν̃(B(0,ρ))≥ε₀ρ^s by (5.3), and 0∈supp ν̃. If y∈supp ν̃, there are y_i∈supp ν_{y₀,1/i}, y_i→y. Then y₀+y_i/i∈supp ν, |y₀+y_i/i|<2 and ρ/i<1 for large i, so by the claim ν_{y₀,1/i}(B(y_i,ρ))=i^sν(B(y₀+y_i/i,ρ/i))≥ε₀ρ^s, and (5.3) gives ν̃(B(y,ρ))≥ε₀ρ^s. So ν̃ satisfies all conditions in Lemma 5.4, which says that such a measure does not exist. This contradiction proves Theorem 3. ∎

## 7. Summary and remarks

Proofs complete at 29 December 2026, 20:35 PT. Result: **Theorem 1 (a), (b), Corollary 2 and Theorem 3 are true as stated; all are proved above at level 1.** No hints were requested.

**Main ideas.**
- Theorem 1. Invariant σ-field 𝓘 and M̄=E[∫y⊗y g dν|𝓘]. (i) Positivity: 0≤M̄≤E[F₁|𝓘]·I, with an exact formula (1.1) for the defect. (ii) Growth lemma 2.1: the growth exponent of e(ρ) is at least rank M̄. The proof tests the force-free condition with M̄^{−1}∇log U_ρ(ν,0), ρ→∞, averages over log-scales (the averages are bounded by b(ν), and their weak-∗ limits are invariant), and ends with Jensen. (iii) tr M̄≥s₁E[F₁|𝓘] on an event of positive probability, so rank M̄≥⌈s₁⌉ there. In (b) equality holds in (1.2) on V=range M̄, and (1.1) gives translation invariance along V.
- Corollary 2. Compactness: the root is chosen with law μ/μ(ℝ^d); the limit law is unimodular, force-free, has s₁≥s and growth exponent ≤s<⌈s⌉, against Theorem 1(a).
- Theorem 3. Compactness and blow-up at Lebesgue points of R_μ1 give a reflectionless measure with lower density ≥ε₀ at all points and all scales. Such a measure does not exist for s∉ℤ (Lemma 5.4): at a point where a ball in the complement touches the support, the normal component of the force has essentially one sign on all scales, so its integral over scales converges; a blow-up is then contained in a hyperplane, and one descends until the dimension is <s.

**Order of quantifiers and constants.** Lemma 2.1: κ (hence A, I₁) → subsequence T_j and c_* → η. Theorem 3: (s,d,Λ,ε₀) fixed; for each j first μ_j, then x_j, then r_j (depending on the norm of R^s_{μ_j} and on x_j); L and c come from the compactness argument and are not explicit. The same holds for δ in Corollary 2.

**Remarks.**
- The proof of Theorem 1 gives slightly more: liminf 2log e(ρ)/log ρ≥ess sup rank M̄ (conditionally on ν≠0).
- Theorem 3 was proved without Corollary 2 and without Theorem 1. The hypothesis s∉ℤ enters only through Lemma 5.4. For integer s<d the statement of Theorem 3 is false: μ=ℋ^s restricted to a unit ball of an s-dimensional plane has a bounded transform, growth constant ω_s (volume of the unit ball of ℝ^s) and no light balls with ε₀<ω_s at interior points at small scales.
- Lemma 5.4 can be replaced by published theorems: a reflectionless measure of growth s has a bounded transform by the T(1) theorem for non-doubling measures, and M. Vihtilä's theorem (Proc. Amer. Math. Soc. 124 (1996), 3797–3804: μ(B(x,r))≈r^s on supp μ for r≤1 and boundedness of the Riesz s-transform imply s∈ℤ) applies. This route was not used.

**Cross-check (numerical, not part of the proofs).** Formula (1.1) for d=1: lattices aℤ with a=0.8, 1.5, 3 and the two-point measure with random root (distance 0.5, 1.7): both sides agree to 11 digits.

**Literature used** (statement checked in the text of the book): P. Mattila, *Geometry of Sets and Measures in Euclidean Spaces*, Cambridge 1995, Cor. 2.14(2) (differentiation of integrals for Radon measures), in Lemma 5.5. Everything else is proved above, apart from standard facts (weak-∗ compactness, Jensen, uniqueness of translation invariant measures, injectivity of Gaussian convolution on tempered measures).

**Not examined:** novelty, credit, relation of the statements to the open question.
