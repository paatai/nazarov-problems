Curated by Paata Ivanisvili

# What a force-free structure must do at larger scales; frequency of light balls (N041, N045; all pairs (s,d))

Constructor A, second report. Started Tuesday 29 December 2026, 19:25 PT.

**Status: PARTIAL (no progress on the open pairs themselves).** I looked for a multi-scale argument for N041(a), N045, N050, N058 and did not find one; Section 5 says where each attempt stops. The inequalities (C+) and (T) with constant 1 are false (constructor B, `CPLUS_AND_T_FALSE.md`).
Finished, with complete proofs, in every dimension: a one-scale rigidity theorem with the growth at LARGER scales as an additional hypothesis (Theorem 1), its consequence for finite measures (Corollary 2: the correct substitute for (C)), and a quantitative form of Vihtilä's theorem (Theorem 3: for s∉ℤ and bounded R^s, light balls have positive frequency near every dense ball).

## 1. Setting and claims

B(x,r) are closed balls. ν−y is the image of the measure ν under z→z−y. A random locally finite measure ν on ℝ^d is *unimodular* if
(1.0) E∫h(ν,y)dν(y)=E∫h(ν−y,−y)dν(y) for all Borel h≥0.
Example: a finite measure μ≠0 seen from a random point, ν=μ−x, x with the law μ/μ(ℝ^d) (exchange the two integration variables). Put e(ρ)=E∫exp(−|y|²/(2ρ))dν(y), ρ>0, the two-point density at the scale ρ^{1/2}.

> **Theorem 1 (a force-free structure spreads).** Let ν be unimodular, almost surely ν(B(x,1))≤Λ for all x∈ℝ^d, e(1)>0, and suppose that almost surely
> (1.1) ∫y exp(−|y|²/2)dν(y)=0 (no force at the scale 1).
> Let s₁=e(1)^{−1}E∫|y|²exp(−|y|²/2)dν(y) (=2dlog e/dlog ρ at ρ=1, the effective dimension at the scale 1). Then
> (a) liminf_{ρ→∞}2log e(ρ)/log ρ≥⌈s₁⌉ (the smallest integer ≥s₁);
> (b) if liminf_{ρ→∞}2log e(ρ)/log ρ≤s₁, then s₁ is an integer and almost surely ν=0 or ν=cℋ^{s₁}|_V with an s₁-dimensional linear subspace V and c>0 (both may be random).
>
> **Corollary 2 (one-scale inequality with the growth at larger scales).** Let 0<s<d, s∉ℤ, Λ≥1. There is δ>0, depending only on s, d, Λ, such that for every finite measure μ with μ(B(x,r))≤Λr^s for all x∈ℝ^d and all r≥1, and with
> ∬e^{−|x−y|²/2}dμdμ≥Λ^{−1}μ(ℝ^d), ∬|x−y|²e^{−|x−y|²/2}dμdμ≥(s−δ)∬e^{−|x−y|²/2}dμdμ,
> one has ∫|∫(x−y)e^{−|x−y|²/2}dμ(y)|²dμ(x)≥δμ(ℝ^d).
>
> **Theorem 3 (light balls are frequent).** Let 0<s<d, s∉ℤ, Λ≥1, 0<ε₀≤1. There are L>1 and c>0, depending only on s, d, Λ, ε₀, such that for every finite measure μ with μ(B(x,r))≤Λr^s for all x, r and R^s_μ bounded on L²(μ) the following holds.
> For μ-almost every x there is r_x>0 such that for all 0<r<r_x with μ(B(x,r))≥ε₀r^s
> ∫_{B(x,2r)}∫_{r/L}^r 1{μ(B(y,ρ))<ε₀ρ^s}(dρ/ρ)dμ(y)≥cμ(B(x,r)).
> (The norm of R^s_μ does not enter L and c.)

*Remarks.* (1) In Theorem 1 the bound (a) replaces (C): a structure without force at one scale can be curved there (the midpoints of the edges of ℤ^D, D≥1000: s₁≈11.2, constructor B), but its dimension at infinity is at least s₁. (2) δ in Corollary 2 comes from compactness; it must depend on the growth bound at large scales, by the same example.
(3) Theorem 3 contains: for s∉ℤ and bounded R^s the lower density of μ is 0 at μ-almost every point of positive upper density. A counterexample to N045 must have light balls in a positive proportion of all places and scales near every dense ball.

## 2. Proof of Theorem 1

*Preliminaries.* F(ν,x)=∫e^{−|x−y|²/2}dν(y)≤Λ':=C_dΛ. Taking h(ν,y)=1{0∉supp ν}h₁(y) in (1.0) one sees that almost surely ν=0 or 0∈supp ν. e(ρ)≤C_dΛ(1+ρ)^{d/2} is finite. Let P̃ be the law with the density F(ν,0)/e(1); it lives on {ν≠0}.
Given ν let X₀=0, X₁, X₂,… be the Markov chain with the transitions p(x,dy)=e^{−|x−y|²/2}dν(y)/F(ν,x), D_j=X_j−X_{j−1}, ℱ_j=σ(ν,X₁,…,X_j). By (1.0), Ẽh(ν,X₁)=e(1)^{−1}E∫h(ν,y)e^{−|y|²/2}dν(y)=Ẽh(ν−X₁,−X₁). So (ν−X_n)_n is a stationary (reversible) Markov chain, (D_j) is stationary, Ẽ|D₁|^q<∞ for all q, and Ẽ|D₁|²=s₁.
By (1.1) and stationarity Ẽ[D_j|ℱ_{j−1}]=0: **X_n is a martingale**, Ẽ|X_n|²=ns₁.
Let 𝓘 be the invariant σ-field of this chain; its elements are, up to null sets, events {ν∈A} with 1_A(ν)=1_A(ν−y) for ν-almost every y. Put Σ=Ẽ[D₁⊗D₁|𝓘], a function of ν, and let Σ⁺ be its pseudo-inverse.

**Lemma 4 (positivity).** Let a=a(ν)∈ℝ^d be bounded, Borel, and a(ν−y)=a(ν) for ν-almost every y, almost surely. Then E∫(|a|²−(a·y)²)e^{−|y|²/2}dν(y)≥0, with equality only if almost surely ν is invariant under the translations by ta(ν), t∈ℝ.
*Proof.* Let G(x)=e^{−|x|²}, f_ν=a(ν)·∇G, N(x)=e^{−3|x|²/4}, φ_ν(x)=∫f_ν(x−y)dν(y), n_ν(x)=∫N(x−y)dν(y); |φ_ν|≤Cn_ν. As f_ν is odd, ∫f_ν(x)f_ν(x−y)dx=−(a·∇)²(G*G)(y)=c_d(|a|²−(a·y)²)e^{−|y|²/2}, c_d>0. Hence
c_dE∫(|a|²−(a·y)²)e^{−|y|²/2}dν(y)=E∫f_ν(x)φ_ν(x)dx=E∫h(ν,y)dν(y), h(ν,y)=∫f_ν(x)N(x−y)φ_ν(x)n_ν(x)^{−1}dx, |h(ν,y)|≤Ce^{−3|y|²/8}.
Since φ_{ν−y}(x)=φ_ν(x+y), n_{ν−y}(x)=n_ν(x+y) and f_{ν−y}=f_ν for ν-almost every y, h(ν−y,−y)=∫f_ν(x−y)N(x)φ_ν(x)n_ν(x)^{−1}dx. By (1.0) the expression equals E∫N(x)φ_ν(x)²n_ν(x)^{−1}dx≥0.
Equality gives (a·∇)(G*ν)=0; the convolution with G is injective on measures of polynomial growth, so ν is invariant under translations along a. ∎

*Consequence.* With a=1_A e, A invariant, |e|=1: Ẽ1_A(D₁·e)²≤P̃(A). Hence 0≤Σ≤I almost surely.

**Step 1: entropy, upper bound.** Let k≥1 be an integer with P̃(rank Σ=k)>0. Choose K such that A={rank Σ=k, all positive eigenvalues of Σ are ≥1/K} has P̃(A)>0, and let P̂=P̃(·|A). A is invariant and belongs to ℱ_0, so stationarity and the martingale property remain true; |Σ⁺|≤K on A.
Let κ_ν(dy)=F(ν,y)dν(y), and let p_n(x,y) be the density of X_{m+n} given X_m=x with respect to κ_ν: p₁(x,y)=e^{−|x−y|²/2}/(F(ν,x)F(ν,y)). Put H_n=−Êlog p_n(0,X_n).
H_n is well defined: t log⁺t is convex and p_n(0,·)=∫p_{n−1}(0,z)p₁(z,·)dκ_ν(z), so Êlog⁺p_n(0,X_n)≤Êlog⁺p₁(0,X₁)≤2Ê|log F(ν,0)|<∞ (F≤Λ' and F|log F| is bounded for F≤1). By the Gibbs inequality −∫p log p dκ≤∫pψdκ+log∫e^{−ψ}dκ with ψ=|y|²/(2n), and by Jensen's inequality,
(2.1) H_n≤Ê|X_n|²/(2n)+Êlog(Λ'∫e^{−|y|²/(2n)}dν(y))≤C+log e(n), C independent of n
(Ê∫e^{−|y|²/2n}dν≤(P̃(A)e(1))^{−1}Λ'e(n)).
By stationarity H_{n−1}=−Êlog p_{n−1}(X₁,X_n). So δ_n:=H_n−H_{n−1}=Êlog[p_{n−1}(X₁,X_n)/p_n(0,X_n)]≥0 is the mean mutual information of X₁ and X_n given ν. Since X_{n+1} and X₁ are independent given (ν,X_n), δ_{n+1}≤δ_n.

**Step 2: entropy, lower bound: liminf_n nδ_n≥k/2.** Fix 0<η<1, M≥1, m=⌊ηn⌋. Let T(u)=u for |u|≤M, T(u)=Mu/|u| for |u|>M. For 1≤j≤m let Q_j, Q'_j be the laws of X_n given ℱ_j and given ℱ_{j−1}. By stationarity δ_{n−j+1}=Ê KL(Q_j‖Q'_j), and KL(Q_j‖Q'_j)≥∫φdQ_j−log∫e^φdQ'_j for bounded φ. Take
φ_j(w)=n^{−1/2}(Σ⁺D̄_j)·T(n^{−1/2}w), D̄_j=D_j1{|D_j|≤n^{1/4}}; |φ_j|≤KMn^{−1/4}≤1 for large n, so log∫e^{φ_j}dQ'_j≤∫(φ_j+½φ_j²+|φ_j|³)dQ'_j. Hence Σ_{j≤m}δ_{n−j+1}≥S₁−S₂−S₃−S₄, where:
* S₁=Σ_jÊφ_j(X_n)=Ê[Σ⁺(n^{−1/2}X_m)·T(n^{−1/2}X_n)]+o(1); the error of the truncation is at most KMn^{−1/2}·n·Ê|D₁|1{|D₁|>n^{1/4}}≤KMn^{1/2}n^{−3/4}Ê|D₁|⁴.
* S₂=Σ_jÊ∫φ_jdQ'_j. Given ℱ_{j−1}, D_j and a point w with the law Q'_j are independent, and Ê[D̄_j|ℱ_{j−1}]=−Ê[D_j−D̄_j|ℱ_{j−1}] because of the martingale property. So |S₂| has the same bound, S₂→0.
* S₃=½Σ_jÊ∫φ_j²dQ'_j≤½Ê[T(n^{−1/2}X_n)·Σ⁺(n^{−1}Σ_{j≤m}Ŝ_j)Σ⁺T(n^{−1/2}X_n)], Ŝ_j=Ê[D_j⊗D_j|ℱ_{j−1}] (the same independence; Q'_j is the law of X_n given ℱ_{j−1}).
* S₄=Σ_jÊ∫|φ_j|³dQ'_j≤n(KM)³n^{−3/2}Ê|D₁|³→0.

Let n→∞. By the ergodic theorem n^{−1}Σ_{j≤m}Ŝ_j→ηΣ in L¹. By the central limit theorem for stationary martingale differences (Billingsley; Hall–Heyde, Theorem 3.2, applied to b·D_j, j≤m, and b'·D_j, m<j≤n) the vectors n^{−1/2}(X_m,X_n) converge in law, jointly with Σ, to (B_η,B_1), B a Brownian motion with the covariance Σ given Σ. T is bounded and continuous and n^{−1/2}X_m is bounded in L². So
liminf_nΣ_{j≤m}δ_{n−j+1}≥Ê[Σ⁺B_η·T(B₁)]−½ηÊ[T(B₁)·Σ⁺T(B₁)]≥Ê[Σ⁺B_η·T(B₁)]−½ηÊ[B₁·Σ⁺B₁] (Σ⁺ΣΣ⁺=Σ⁺, and T(u) is a multiple c·u with 0≤c≤1).
As M→∞ the right side tends to ηk−½ηk=½ηk. The δ's decrease, so (ηn)δ_{n−m+1}≥½ηk−o(1), that is liminf nδ_n≥½(1−η)k for every η>0. ∎(Step 2)

**Step 3: conclusion.** By Step 2, H_n≥(k/2−o(1))log n; with (2.1), and since e is increasing,
(2.2) liminf_{ρ→∞}2log e(ρ)/log ρ≥k for every k with P̃(rank Σ=k)>0.
As 0≤Σ≤I, s₁=Ẽtr Σ≤Ẽrank Σ. So there is an integer k≥s₁ with P̃(rank Σ=k)>0; this proves (a).
If the lower limit is ≤s₁, then rank Σ≤s₁ almost surely, so tr Σ=rank Σ=s₁ almost surely, and Σ is the orthogonal projection onto a subspace V=V(ν), dim V=s₁∈ℤ. Lemma 4 with a=Σ(ν)e gives E∫(|a|²−(a·y)²)e^{−|y|²/2}dν=e(1)Ẽ[|a|²−a·Σa]=0; so ν is invariant under translations along V.
Further Ẽ|(I−Σ)D₁|²=Ẽtr((I−Σ)Σ)=0, so ν is supported in V (P̃-almost surely, that is, almost surely on {ν≠0}). A non-zero locally finite measure on V that is invariant under the translations of V is cℋ^{s₁}|_V. ∎

*Remarks.* 1. The proof uses the force at the scale 1 only through the martingale property, and the Gaussian kernel only through Lemma 4 (the second moment of the kernel is minus the Hessian of a positive definite function) and the moments. 2. The entropy argument (information of the first steps about X_n, upper bound by the growth) is the method of Benjamini, Duminil-Copin, Kozma and Yadin for harmonic functions on random graphs; what is needed here is the sharp constant k/2, which comes from the central limit theorem, and the sharp inequality Σ≤I.

## 3. Proof of Corollary 2

Suppose that there are μ_n as in the corollary with δ=1/n for which the conclusion fails. Let ν_n=μ_n−x, x with the law μ_n/μ_n(ℝ^d). The random measures ν_n are unimodular and take values in 𝒦={ν: ν(B(x,r))≤Λr^s for all x and r≥1}, which is compact in the vague topology. Pass to a limit ν in law.
For continuous h with compact support in y both sides of (1.0) are continuous in ν∈𝒦, so ν is unimodular. Because of the uniform growth the Gaussian integrals converge: e(1)≥Λ^{−1}, s₁≥s, and E|∫ye^{−|y|²/2}dν|²=0, that is (1.1). Moreover e(ρ)≤CΛρ^{s/2} for ρ≥1. By Theorem 1(a) s≥⌈s₁⌉≥⌈s⌉>s, a contradiction. ∎

## 4. Proof of Theorem 3

"Reflectionless" is as in `constructor_A.md`, 3.0: ν(B(x,r))≤Cr^s for all balls and ⟨Rν,φ⟩=0 for all Lipschitz φ with compact support and ∫φdν=0. Translations, dilations ν→λ^{−s}ν(λ·) and vague limits (with a common C) of reflectionless measures are reflectionless.

**Lemma 5 (Vihtilä; Nazarov–Tolsa–Volberg).** Let s∉ℤ, 0<c₁≤c₂. There is no reflectionless σ≠0 with c₁ρ^s≤σ(B(y,ρ))≤c₂ρ^s for all y∈supp σ, ρ>0.
*Proof.* Let 𝒯 be the class of all such σ with 0∈supp σ. It is invariant under translations by support points and dilations, and closed under vague limits (sequences have convergent subsequences, and the limits are in 𝒯). Suppose 𝒯≠∅.
(i) *There is T<∞ with |∫_{r<|z|≤R}K(z)dσ(z)|≤T for all σ∈𝒯, 0<r<R.* Let η(u)=min(1,(2−u)_+), φ_r=η(|·|/r)/∫η(|·|/r)dσ; Lip φ_r≤C/r^{s+1}. Use ⟨Rσ,φ_r−φ_R⟩=0 with the ball B(0,M), M≥8R; the exterior part is O(R/M). The interior part for φ_r is J_r=½∬_{B(0,M)²}K(x−y)(φ_r(x)−φ_r(y))dσdσ. The pairs with |x−y|≤4r contribute at most
Cr^{−s−1}∫_{|x|≤2r}∫_{|x−y|≤4r}|x−y|^{1−s}dσ(y)dσ(x)≤C. The other pairs give ∫φ_r(x)∫_{|x−y|>4r,|y|≤M}K(x−y)dσ(y)dσ(x), and for |x|≤2r the inner integral differs from −∫_{4r<|y|≤M}K(y)dσ(y) by at most C+Cr∫_{|y|>2r}|y|^{−s−1}dσ≤C. The same holds for φ_R. Subtract and let M→∞: |∫_{4r<|y|≤4R}K(y)dσ(y)|≤C.
(ii) *Decrease of dimension.* Let P(σ) be the affine hull of supp σ, a linear subspace. Choose σ∈𝒯 for which m=dim P(σ) is minimal. If supp σ=P(σ), then B(0,1)∩P(σ) contains about ρ^{−m} points with mutual distances ≥ρ, and the balls B(·,ρ) cover it; the disjoint balls B(·,ρ/3) give m≤s, the covering gives s≤m; so s=m∈ℤ, impossible.
Otherwise let p∈P(σ)∖supp σ, q∈supp σ a nearest point, e=(q−p)/|q−p|. For z∈supp σ−q we have |z+q−p|≥|q−p|, so z·e≥−|z|²/(2|q−p|). A blow-up τ∈𝒯 of σ at q has supp τ⊂{z∈P(σ): z·e≥0}. By (i) ∫(z·e)|z|^{−s−1}dτ(z)≤T, all terms being ≥0; so ∫_{|z|≤ρ}(z·e)|z|^{−s−1}dτ→0 as ρ→0. This integral is invariant under dilations;
hence a blow-up τ'∈𝒯 of τ at 0 satisfies z·e=0 on supp τ', and dim P(τ')≤m−1, a contradiction. ∎

**Proof of Theorem 3.** Suppose the theorem is false for some (s,d,Λ,ε₀). Then for every n there is a measure μ_n as in the theorem and a set E_n, μ_n(E_n)>0, such that for each x∈E_n there are arbitrarily small r with μ_n(B(x,r))≥ε₀r^s for which the left side (with L=n) is less than n^{−1}μ_n(B(x,r)).
Let h_n∈L²(μ_n) be a weak limit of R_{μ_n,ε}1 as ε→0; then ⟨Rμ_n,φ⟩=∫φ·h_ndμ_n if ∫φdμ_n=0. For μ_n-almost every x and every T, ∫_{B(x,Tr)}|h_n−h_n(x)|dμ_n=o(r^s) as r→0. So we can choose x_n∈E_n and r_n as above with |⟨Rμ_n,φ⟩|≤n^{−1}r_n^s for all Lipschitz φ with |φ|≤n, supp φ⊂B(x_n,nr_n), ∫φdμ_n=0.
Let ν_n=r_n^{−s}μ_n(x_n+r_n·). Then |⟨Rν_n,ψ⟩|≤1/n if |ψ|≤n, supp ψ⊂B(0,n), ∫ψdν_n=0. As in the proof of Theorem 6 in `constructor_A.md`, a vague limit ν of a subsequence is reflectionless, ν(B(x,r))≤Λr^s, and ν(B(0,1))≥ε₀.
*Claim: ν(B(y,ρ))≥ε₀ρ^s for y∈supp ν, |y|<2, 0<ρ<1.* Otherwise choose 0<η<min(ρ/2,2−|y|) with ν(B(y,ρ+η))<ε₀(ρ−η)^s. For large n also ν_n(B(y,ρ+η))<ε₀(ρ−η)^s and 1/n<ρ−η. So for |y'−y|<η, ρ−η<ρ'<ρ we have ν_n(B(y',ρ'))<ε₀ρ'^s, and the left side of the inequality in the theorem, for ν_n, x=0, r=1, L=n, is at least
η·ν_n({|y'−y|<η}), whose lower limit is ≥η·ν({|y'−y|<η})>0. But it is less than n^{−1}ν_n(B(0,1))≤Λ/n. Contradiction.
Now take y₀∈supp ν, |y₀|≤1, and a vague limit σ of λ^{−s}ν(y₀+λ·), λ→0. Then σ is reflectionless, 0∈supp σ, and ε₀ρ^s≤σ(B(y,ρ))≤Λρ^s for all y∈supp σ, ρ>0. This contradicts Lemma 5. ∎

## 5. Decision on a multi-scale argument for N041(a), N045, N050, N058: none found

What Theorem 1 does for one scale is what one would like to do for the Riesz field, which is a sum over all scales. The attempts stop at the following points [all heuristic or sketches].

**M1. Theorem 1 with the kernel |x−y|^{−s−1}.** ν is reflectionless iff the coordinates are harmonic for the jump process with the kernel |x−y|^{−s−1}dν(y), and for a unimodular law that is invariant under dilations the entropy is exactly s·log t+const. But the displacement in time t is decided by a few jumps of size ≈t: there is no central limit theorem, the environment is not averaged, and the
sharp lower bound k/2 of Step 2 has no substitute. With an explicit test function it works if the density is constant (constructor B, B14). If the density varies, the jump rate at the starting point is correlated with the displacement, and the sign is lost.
**M2. Weights.** The compactness argument for N041 gives a law with the weight (density)², for N045 any weight (density)^p, p≥2 (constructor C, Theorem 4). A reversible process with harmonic coordinates whose rates do not change under ν→cν belongs to the weight (density)^1. For p=1 the law need not be finite. So M1 would give at best the case of laws that are invariant under dilations without a weight.
**M3. Truncation at the scale N.** The process with jumps ≤N has the drift R_{>N}. For a dilation-invariant law E|R_{>N}|² does not depend on N, and, since R_{<N}=−R_{>N} on the support, E|R_{>N}|²=−½E∫_{|y|≤N}(R_{>N}(0)−R_{>N}(y))·K(−y)dν(y). So the far field never becomes negligible unless it is zero, and Theorem 1 cannot be applied to the truncated field.
**M4. First choose the scale with maximal density.** (This is (MD) of `constructor_A.md`, Theorem 6.) If the density at all larger scales is much smaller, the cluster is almost isolated and the virial identity gives a contradiction. If it is comparable, the far scales contribute a force of the same order as the scale of the maximum. No sign was found for the scales next to the maximum; two-point arguments do not suffice there (constructor_A.md, I1).
**M5. Hydrostatic picture.** At the scale r the pressure is P=Fκ, κ(x)=average density at the smaller scales near x, and ∇P=F∇U with the far potential U. If κ is constant, the far field is screened and the structure becomes flat at small scales (constructor_A.md, I12). If κ varies, regions with low density and high κ can stand next to regions with high density and low κ; when one zooms in, they change roles.
I could neither exclude such oscillations nor construct them. This is the same obstacle as the correlation in M1.
**M6. Induction on scales with the three-point identity.** The form is not positive for large s, d−s, and the dual objects on the sheet of N041 satisfy the growth bound at all scales. So the growth has to be used for more than three points, as in Theorem 1, where unboundedly many points (long paths of the chain) enter.

**Smallest open case.** (ML₀) *For s∉ℤ there is no unimodular random measure ν≠0 with ν(B(x,r))≤r^s, invariant in law under ν→λ^{−s}ν(λ·), λ>0, that is almost surely reflectionless.* For regular ν this is Lemma 5. By the argument of Theorem 3 every such law has P(ν(B(0,1))<ε₀)≥c(s,d,ε₀)>0 for every ε₀>0. (ML₀) would settle N045 for sets whose density is bounded below at a positive proportion of the scales; N041 and N045 need the weighted versions.
*Consistency.* For products of many factors the Riesz field concentrates at the scale of maximal density of the product, so N041 in all dimensions predicts a one-scale rigidity statement of the type of Theorem 1(b), with the growth at larger scales as a hypothesis (constructor B). Theorem 1 confirms this prediction, so (C+) being false is no evidence against N041.

**Bridge formulas [proved, elementary; the inequality built on them is false].** For the chain of (C+) let f_t=P_tμ, W_t with the density f_tf_{1−t}/const, X, Y independent given W_t, S_t=Cov(Y|W_t)/(1−t), S̃_t=Cov(X|W_t)/t. Then E v_02−E v_01=∫_0^{1/2}E|S_t|²dt and E Var(v|X)≥I:=∫_0^1tE tr(S_t²S̃_t)dt (constructor B, B11).
I≥E v_02−E v_01 holds for Gaussian measures and in 60 random tests on the line (`bridge_test_output.txt`), with equality for planes and in the limit of small sets; it is false in high dimension, because it would imply (C+).

## 6. Literature and credit (29 December 2026)

* Theorem 1: the entropy method for harmonic functions on stationary random graphs is due to Benjamini, Duminil-Copin, Kozma and Yadin (*Disorder, entropy and harmonic functions*, arXiv:1111.4853); compare Kleiner's proof of Gromov's theorem. The question whether zero force at one scale together with maximal two-point density at larger scales forces flatness comes from constructor B, who also has a sketch of an entropy argument for (b)
(`CPLUS_AND_T_FALSE.md`, last lines); I have seen only these lines, not the sketch. Point sets with zero force for all radial laws ("balanced configurations"): Cohn, Elkies, Kumar, Schürmann, arXiv:0812.2579 (finite sets on spheres). In keyword searches of arXiv I found no statement of the type of Theorem 1 or Corollary 2: NEW AS FAR AS WE CAN TELL (short search).
* Theorem 3: compactness together with the known Lemma 5 (M. Vihtilä, Proc. AMS 124 (1996); the version for reflectionless measures: Jaye–Nazarov I, arXiv:1409.8556). That regular measures are impossible is KNOWN; the statement on the frequency of light balls was not found in the literature, but it is a routine consequence. NEW AS FAR AS WE CAN TELL, minor.
* The four problems N041, N045, N050, N058 remain open for the pairs named on the sheets.

## 7. Steps an auditor should attack

1. Theorem 1, Step 2: the conditional independence used in S₂ and S₃, the truncation errors, and the joint limit of (X_m,X_n) when the invariant σ-field is not trivial.
2. Theorem 1, Step 1: H_n is well defined and finite; (2.1) under the conditioned law P̂.
3. Lemma 4 for vectors a(ν) that depend on ν; the identity E∫f_νφ_ν=E∫Nφ_ν²/n_ν.
4. Corollary 2: unimodularity and tail bounds in the limit.
5. Theorem 3: the lower bound for the light set along the sequence, and that L, c do not depend on the norm of R^s_μ.

## 8. Proposed sheet text (LaTeX, one paragraph for "What remains" of N041 and N045)

\begin{quote}
\emph{Two facts for all pairs} (proofs in \texttt{targets/riesz-all-dimensions/constructor\_A2.md}; not audited). (i) Let $s\notin\mathbb Z$ and $\varepsilon_0>0$. There are $L,c>0$, depending only on $s,d,\Lambda,\varepsilon_0$, such that if $\mu(B(x,r))\le\Lambda r^s$ for all balls and $R^s_\mu$ is bounded on $L^2(\mu)$, then for $\mu$-almost every $x$ and all small $r$ with $\mu(B(x,r))\ge\varepsilon_0r^s$
\[\int_{B(x,2r)}\int_{r/L}^r\mathbf 1_{\{\mu(B(y,\rho))<\varepsilon_0\rho^s\}}\frac{d\rho}\rho\,d\mu(y)\ge c\,\mu(B(x,r)).\]
So a counterexample must have light balls in a positive proportion of all places and scales near every dense ball. (ii) For $s\notin\mathbb Z$ there is $\delta(s,d,\Lambda)>0$ such that $\int|\int(x-y)e^{-|x-y|^2/2}d\mu(y)|^2d\mu(x)\ge\delta\mu(\mathbb R^d)$ for every finite $\mu$ with $\mu(B(x,r))\le\Lambda r^s$ for $r\ge1$, whose mean Gaussian density at the scale $1$ is at least $1/\Lambda$ and whose effective dimension
$\iint|x-y|^2e^{-|x-y|^2/2}d\mu d\mu/\iint e^{-|x-y|^2/2}d\mu d\mu$ is at least $s-\delta$. The growth bound at large scales cannot be omitted. The Riesz field sums over all scales, and for it no such inequality is known.
\end{quote}

Numerical sanity checks (`code_A/check_A2.py`, `check_A2_output.txt`): Lemma 4 for 3000 random finite measures; s₁ and the dimension D for the midpoints of the edges of ℤ^D; nδ_n→½ for lattices on the line. They are illustrations, no part of a proof.

Finished: Tuesday 29 December 2026, 20:00 PT.
