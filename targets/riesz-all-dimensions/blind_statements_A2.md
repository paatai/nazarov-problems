Curated by Paata Ivanisvili

# Statements for a blind check (force-free structures at one scale; light balls; N041, N045, constructor A, second report)

**Setting.** d≥1 is an integer. All measures are non-negative Borel measures on ℝ^d; B(x,r) is the closed ball. ν−y is the image of ν under z→z−y. A random locally finite measure ν on ℝ^d is *unimodular* if
E∫h(ν,y)dν(y)=E∫h(ν−y,−y)dν(y) for all Borel functions h≥0.
ℋ^k is the k-dimensional Hausdorff measure (ℋ^0 is the counting measure), ⌈t⌉ the smallest integer ≥t.
For 0<s<d and a finite measure μ, R^s_μ is bounded on L²(μ) if the operators f→∫_{|x−y|>ε}(x−y)|x−y|^{−s−1}f(y)dμ(y) are bounded on L²(μ) uniformly in ε>0.

**Theorem 1.** Let ν be a unimodular random measure and Λ<∞ such that almost surely ν(B(x,1))≤Λ for all x∈ℝ^d. Put e(ρ)=E∫exp(−|y|²/(2ρ))dν(y) for ρ>0, suppose e(1)>0, and suppose that almost surely ∫y exp(−|y|²/2)dν(y)=0.
Let s₁=e(1)^{−1}E∫|y|²exp(−|y|²/2)dν(y). Then
(a) liminf_{ρ→∞}2log e(ρ)/log ρ≥⌈s₁⌉;
(b) if liminf_{ρ→∞}2log e(ρ)/log ρ≤s₁, then s₁ is an integer, and almost surely either ν=0 or ν=c·ℋ^{s₁}|_V, where V is a linear subspace of dimension s₁ and c>0 (V and c may be random).

**Corollary 2.** Let 0<s<d, s∉ℤ, Λ≥1. There is δ>0, depending only on s, d, Λ, with the following property. Let μ be a finite measure with μ(B(x,r))≤Λr^s for all x∈ℝ^d and all r≥1, with
∬e^{−|x−y|²/2}dμ(x)dμ(y)≥Λ^{−1}μ(ℝ^d) and ∬|x−y|²e^{−|x−y|²/2}dμ(x)dμ(y)≥(s−δ)∬e^{−|x−y|²/2}dμ(x)dμ(y).
Then ∫|∫(x−y)e^{−|x−y|²/2}dμ(y)|²dμ(x)≥δμ(ℝ^d).

**Theorem 3.** Let 0<s<d, s∉ℤ, Λ≥1, 0<ε₀≤1. There are L>1 and c>0, depending only on s, d, Λ, ε₀, with the following property. Let μ be a finite measure with μ(B(x,r))≤Λr^s for all x∈ℝ^d, r>0, and let R^s_μ be bounded on L²(μ) (its norm does not enter L and c).
Then for μ-almost every x there is r_x>0 such that for all 0<r<r_x with μ(B(x,r))≥ε₀r^s
∫_{B(x,2r)}∫_{r/L}^r 1{μ(B(y,ρ))<ε₀ρ^s}(dρ/ρ)dμ(y)≥cμ(B(x,r)).

**Task.** Decide whether the claims are true, and prove or refute them independently.
