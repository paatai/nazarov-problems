Curated by Paata Ivanisvili

# N133, constructor B: statements for an independent check (setting and claims only)

## Setting
𝕋=ℝ/ℤ with Lebesgue measure |·| (total mass 1), e(t)=e^{2πit}. For Λ⊂ℤ^L (L≥1) let R(Λ)=sup_{r≠0}#{(λ,λ')∈Λ²: λ−λ'=r} and L²_Λ(𝕋^L)={f∈L²(𝕋^L): f^(λ)=0 for λ∉Λ}. For measurable E⊂𝕋^L, |E|>0, C(E,Λ) is the best constant in ‖f‖²_{L²(𝕋^L)} ≤ C(E,Λ)∫_E|f|² for all f∈L²_Λ(𝕋^L). C, C_0 denote absolute constants. "Arc" = closed interval in 𝕋.

## Claim 1 (multi-scale product model)
Let L≥1, 0<η≤1/2, R≥1, J⊂𝕋 an arc or J=𝕋, |J|=μ_1. For 2≤i≤L let D_i⊂J×𝕋^{i−2} be measurable and let I_i(x')⊂𝕋, x'∈D_i, be measurable sets with |I_i(x')|≤1−η, depending measurably on x'. Put
H_i={x∈𝕋^L: (x_1,…,x_{i−1})∈D_i, x_i∈I_i(x_1,…,x_{i−1})}, E={x∈𝕋^L: x_1∈J}∖(H_2∪…∪H_L),
φ=|{x∈𝕋^L: x_1∈J, (x_1,…,x_{i−1})∉D_i for all 2≤i≤L}|.
If φ>0, then for every Λ⊂ℤ^L with R(Λ)≤R: log C(E,Λ) ≤ C(R/φ+L)·log(C/(ηφ)).
In particular, if J=𝕋, Σ_i|D_i|≤1/2 and |I_i|≤1/2, then log C(E,Λ) ≤ C(R+L).

## Claim 2 (from the model to 𝕋)
Let Λ⊂ℤ^L be finite and let E⊂𝕋^L have a boundary of measure zero, |E|>0. For Q∈ℕ let Λ_Q={Σ_iλ_iQ^{i−1}: λ∈Λ}⊂ℤ and E_Q={x∈𝕋: (x,Qx,…,Q^{L−1}x)∈E}. Then R(Λ_Q)=R(Λ) for all large Q, and |E_Q|→|E|, C(E_Q,Λ_Q)→C(E,Λ)<∞ as Q→∞.

## Claim 3 (sets of nearly full measure)
For all R≥1, all Λ⊂ℤ with R(Λ)≤R and all measurable E⊂𝕋 with |E|≥1/2: log C(E,Λ) ≤ C(1+R²|𝕋∖E|²).

## Claim 4 (separated scales on 𝕋)
Let R≥1, J⊂𝕋 an arc or J=𝕋, |J|=μ_1, L≥1, Q≥2, and s_1>…>s_L>0 with Qs_1≤μ_1, Qs_{i+1}≤s_i. For 1≤i≤L let D_i⊂J be a finite union of disjoint arcs of length ≥Qs_i, and H_i⊂D_i a measurable set such that
(H1) |H_i∩I|≤|I|/4 for every arc I⊂D_i of length s_i;
(H2) for i<L, H_i is a finite union of disjoint arcs of length ≥Qs_{i+1};
(H3) Σ_i|D_i|≤μ_1/2.
Let E=J∖(H_1∪…∪H_L). There is an absolute constant C_0 such that Q≥exp(C_0(R/μ_1)²) implies, for every Λ⊂ℤ with R(Λ)≤R,
log C(E,Λ) ≤ C_0(R/μ_1+L·log(2/μ_1)).

## Claim 5 (linear Remez inequality for exponential sums, solid exceptional set)
There is an absolute constant C with the following property. Let q≥1, P(x)=Σ_{j=1}^q c_j e(λ_jx) with c_j∈ℂ, λ_j∈ℝ; let J be an interval of length ℓ, 0<κ≤1/4, 0<β≤κℓ/16, s∈ℝ, and let B⊂J be a finite union of intervals [s+iβ, s+(i+1)β], i∈ℤ, with |B|≤vℓ, 0≤v≤1/2. If |P|≤1 on J∖B, then for all x∈J with dist(x,∂J)≥κℓ:
log|P(x)| ≤ (C/κ)·(q v log(eq)+1)·log(C q ℓ/(κβ)).

## Claim 6 (Theorem LF1: local statement with exponent one)
For every ε>0 there is C_ε such that for all n≥1, all p(x)=Σ_{j=1}^n c_j e(λ_jx) with c_j∈ℂ, λ_j∈ℝ, all bounded intervals I and all measurable H⊂I with |H|=ρ|I|, ρ≤1/100: if |p|≤1 on I∖H, then
log sup_{I*}|p| ≤ C_ε n^ε (nρ+1), where I* is the interval with the same centre as I and length |I|/5.

## Claim 7 (β*=1)
For every ε>0 there is C(ε) such that log C(E,Λ) ≤ C(ε)·(R/|E|)^{1+ε} for all R≥1, all Λ⊂ℤ with R(Λ)≤R and all measurable E⊂𝕋, |E|>0. (Claim 7 follows from Claim 6 by the reduction theorem in Part I of constructor A, whose statement is checked separately.)

## Claim 8 (summability of the logarithm)
For s<1 and R≥1 there is C(s,R) with ∫_𝕋 log^s(1+1/|f|) ≤ C(s,R) for all f∈L²_Λ(𝕋), ‖f‖_2=1, R(Λ)≤R. For every s>1 there is Λ⊂ℤ with R(Λ)<∞ for which the supremum of this integral over f∈L²_Λ(𝕋), ‖f‖_2=1, is infinite. (For the second part Mandelbrojt's theorem, as quoted in `problem.tex`, may be used.)

## Claim 9 (many almost-periods)
There is an absolute constant C such that for R≥1, R(Λ)≤R, E⊂𝕋 measurable, μ=|E|>0, n=R/μ, m=⌈8n⌉+1 and S_E={t∈𝕋: |∩_{0≤k≤m}(E−kt)|≥μ/2}: if |S_E|>0, then log C(E,Λ) ≤ C n log(Cn/(μ|S_E|)).

## Known facts that may be used
(K1) log C(E,Λ) ≤ CR²/|E|² for all measurable E⊂𝕋 and R(Λ)≤R, R≥1. (K2) log C(J,Λ) ≤ CR/|J| for arcs J. (K3) Nazarov's form of Turán's lemma: for an exponential sum q with m real frequencies, an interval S and a measurable G⊂S, |G|>0: sup_S|q| ≤ (C|S|/|G|)^{m−1}sup_G|q|. All three, and the local estimate on which (K1) is based, are proved or quoted in `problems/N133-optimal-exponent-in-the-quantitative-zygmund-the/problem.tex`.
