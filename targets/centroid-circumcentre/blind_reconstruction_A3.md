Curated by Paata Ivanisvili

# N121, supplement A3: blind reconstruction (level 1)

**Statement:** `blind_statements_A3.md` (md5 `3ee21e0bba592671a0ebd35cb7a62baf`), Theorem 10.
**Files read:** the statement file, `blind_statements_A.md` (the statement refers to it), `RULES_BLIND2.md`. No hints file was opened. `blind_statements_A2.md` was not opened for this task; I know its content from my earlier reconstruction A2.
**Not opened:** constructor files, sketches, audits, the sheet N121, git history.

## Verdict (first version, 07:10 PT)

| Statement | Verdict | Level |
|---|---|---|
| Theorem 10, inequality for all convex bodies, d ≥ 3 | **not decided yet** (reduction and partial results below; no counterexample) | 1 |
| Theorem 10, c_d cannot be replaced by a smaller constant | follows from Theorem 3 of `blind_statements_A.md` (black box) | – |

## 1. Setting

o = 0, R = 1, B = B(0,1). P = {p_1,…,p_m} ⊂ K∩∂B, λ_j > 0, Σλ_j = 1, Σλ_jp_j = 0. v is a unit vector, t = ⟨x,v⟩, γ = c_d, h = (d+1)γ/d. We want ∫_K(t−γ)dx < 0 for v = g/|g|. All d×d matrices are symmetric.

## 2. K contains an ellipsoid of trace one

**Lemma 1.** Let 𝓜 = Σλ_jp_jp_jᵀ. Then 𝓜 ⪰ 0, tr 𝓜 = 1, and 𝓜B ⊂ conv P ⊂ K. So h_K(n) ≥ |𝓜n| for all n.
*Proof.* tr 𝓜 = Σλ_j|p_j|² = 1. For |c| ≤ 1 the numbers λ_j(1+⟨c,p_j⟩) are nonnegative with sum 1+⟨c,Σλ_jp_j⟩ = 1, and Σλ_j(1+⟨c,p_j⟩)p_j = 𝓜c. ∎

**Lemma 2 (certificates).** Let α ≥ 0 and c be fields on B, piecewise C¹ with integrable derivatives and without inward jumps, |c| ≤ 1, and div(α(𝓜c−x)) ≥ t−γ in B. Then ∫_K(t−γ)dx ≤ 0 for every convex K with 𝓜B ⊂ K ⊂ B.
*Proof.* On ∂K, ⟨𝓜c−x,n⟩ ≤ |𝓜n|−h_K(n) ≤ 0. Use the divergence theorem. ∎

**Lemma 3 (equal heights).** Let s² = ⟨𝓜v,v⟩. Then 𝓜 = Σμ_iq_iq_iᵀ with μ_i > 0, Σμ_i = 1, |q_i| = 1 and ⟨q_i,v⟩² = s² for all i.
*Proof.* Let 𝓜 = ΣX_iX_iᵀ be any decomposition with r = rank 𝓜 vectors and let 𝒢(x) = ⟨x,v⟩²−s²|x|². Then Σ𝒢(X_i) = s²−s² tr 𝓜 = 0. If not all 𝒢(X_i) vanish, there are 𝒢(X_1) > 0 > 𝒢(X_2). Replace X_1, X_2 by cosθX_1+sinθX_2, −sinθX_1+cosθX_2; the sum of the two dyads does not change, and for a suitable θ the first vector has 𝒢 = 0. Repeat. Finally q_i = X_i/|X_i|, μ_i = |X_i|². ∎

**Lemma 4 (one tilted diameter and a horizontal part).** If s > 0, then 𝓜 = π_1q̂q̂ᵀ+(1−π_1)𝒱 with π_1 = |𝓜v|²/s² ∈ [s²,1], q̂ = 𝓜v/|𝓜v|, ⟨q̂,v⟩ = s/√π_1, and 𝒱 ⪰ 0, tr 𝒱 = 1, 𝒱v = 0 (if π_1 < 1).
*Proof.* Schur complement: 𝓜−𝓜vvᵀ𝓜/s² ⪰ 0, and this matrix annihilates v. ∎

By Lemma 3, a field pair (α,β), β = αc, that satisfies for *every* unit vector q with ⟨q,v⟩ = s the inequality ⟨q,Dβ q⟩−div(αx) ≥ t−γ, |β| ≤ α, proves the claim for all K with ⟨𝓜v,v⟩ = s². This is a linear problem for each s ∈ [0,1].

## 3. The case 𝓜v = 0: a short proof with rays from the circumcentre

*(This is the case σ = 0 of Theorem 3: all contact points in v^⊥.)* Write x = (t,z). By Lemma 1 and the identity div(((h−t)/(d+1))x) = γ−t,

∫_{K∩{t<h}}(γ−t)dx = ∫_{∂K∩{t<h}}((h−t)/(d+1))h_K(n)dS ≥ ∫_{∂K∩{t<h}}((h−t)/(d+1))⟨𝓜c,n⟩dS = ∫_{K∩{t<h}}((h−t)/(d+1))div(𝓜c)dx

for each field c(x) with |c| ≤ 1 (⟨𝓜c,v⟩ = 0). Take c(x) = κ(h|z|/t)z/|z| for t > 0 and c = z/|z| for t ≤ 0, where κ is increasing, κ(0) = 0, κ′ is nonincreasing on [0,ρ], κ = 1 on [ρ,∞), ρ = √(1−h²). Then div(𝓜c) ≥ (h/t)κ′(h|z|/t) for t > 0 and div(𝓜c) ≥ 0 for t ≤ 0. K contains the cone with vertex 0 over K_h = K∩{t = h}, and K∩{t > h} lies in the cone over K_h. Hence with Ψ(T) = T^d(T−h)/(d+1)

∫_K(t−γ)dx ≤ ∫_{K_h}{h^{1−d}Ψ(h/√(h²+|z|²)) − (h²/((d−1)d(d+1)))κ′(|z|)}dz.

Choose κ′ so that the bracket vanishes. Then κ(ρ) = 1 is exactly the equation that defines c_d (substitute T = h/√(h²+R²)). So ∫_K(t−γ)dx ≤ 0. ∎

## 4. Numerical evidence for the general case (d = 3)

For given s the linear problem at the end of Section 2 was discretized (rotation invariant fields, cone program), with γ as the variable to minimize. Results γ_min(s), to be compared with c_3 = 0.59708: 0.5965 (s = 0, discretization error 0.0006), 0.5967 (s = 0.1), 0.5939 (0.2), 0.5885 (0.3), 0.5708 (0.5), 0.544 (0.7), 0.514 (0.9). So a common certificate for all 𝓜 with given s seems to exist for every s, which would prove Theorem 10 for d = 3. This is not a proof.

## 5. Time line (22 December 2026, Pacific time)

- 06:17 statement read. 06:45–07:05 Lemmas 1–4, Section 3, numerical exploration. 07:10 first version. No hints, no literature search.
