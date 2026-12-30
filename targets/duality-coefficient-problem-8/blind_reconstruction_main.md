Curated by Paata Ivanisvili

# N141, blind reconstruction (level 1): Theorem A, Corollaries A.1, A.2

Input: EX/blind_inputs/n141_A8main_blind_statements.md (md5 522b61d54af9cd03481344d5602374af). Started: Tue 29 Dec 2026, 23:50 PT. Also read: only the sections "Statement" and "Previous results" of the sheets N141 and N142 (not "Our progress"). Nothing else was opened.

## Status table

| Claim | Verdict | Level |
|---|---|---|
| Theorem A | PROVED (with the constant 8δ^{−3/2}c^{−1} as stated) | 1 |
| Corollary A.1 | PROVED (constant as stated) | 1 |
| Corollary A.2 | PROVED (N141 ⇔ FD-Q3; FD-Q3 ⇒ N142 with C' = 16δ^{−3/2}Cφ(c₁), c₁ = max(c₀, 1/(2C)), δ = 1−c₁C) | 1 |

Notation. x(f) = (x_j(f))_j ∈ ℓ², |x(f)| ≤ ‖f‖. For an interval I of indices, u^I is the restriction of u to I. ⟨u,v⟩ = Σu_jv_j.

## 1. Theorem A

**Constants.** ε = δ/8 ≤ 1/16, q = (1+ε)^{−1/2}, θ_k = q^{k−1}, η_k = ε q^{k+1}2^{−k}, σ = 1−|a|² > 0.

**Step 1 (blocks, weights, finite sets of elements).** We choose inductively 0 = n₀ < n₁ < n₂ < … , put I_k = (n_{k−1}, n_k], and finite sets 𝓕_k ⊂ B_X such that
(1.1) for every d ≥ 0 with support in I_k and |d| = 1 there is f ∈ 𝓕_k with Σ_{j∈I_k}d_j|x_j(f)| ≥ (1−2ε)c;
(1.2) |x(f)^{(n_k,∞)}| ≤ η_k for all f ∈ 𝓕₁∪…∪𝓕_{k−1};
(1.3) Σ_{j>n_k}a_j² ≤ σ2^{−k}q^{2k}.
Given n_{k−1} and 𝓕₁,…,𝓕_{k−1}, conditions (1.2), (1.3) hold for all large n_k, because x(f) ∈ ℓ² for the finitely many f in question and a ∈ ℓ². Then (1.1): by (D_c), for each such d there is f_d ∈ B_X with Σd_j|x_j(f_d)| ≥ (1−ε)c. If |d−d'| ≤ εc, then Σd'_j|x_j(f_d)| ≥ (1−ε)c−εc|x(f_d)| ≥ (1−2ε)c. The set of these d is compact (it lies in R^{I_k}), so finitely many f_d suffice.
Put τ_j = θ_k for j ∈ I_k. Then 1 = τ₁ ≥ τ₂ ≥ … > 0, and by (1.3)
Σ_ja_j²/τ_j² = |a|²+Σ_{k≥2}(q^{−2(k−1)}−1)|a^{I_k}|² ≤ 1−σ+Σ_{k≥2}q^{−2(k−1)}σ2^{−(k−1)}q^{2(k−1)} ≤ 1.
For F ∈ X let y(F) = (x_j(F)/τ_j)_j.

**Step 2 (one element at its own scale).** Let f ∈ 𝓕_k and v = y(θ_kf). On I_i we have v = (θ_k/θ_i)x(f) = q^{k−i}x(f). So
- on I_k: v = x(f) (weight 1); for i < k the factor q^{k−i} is ≤ 1; for i = k+1 it is q^{−1};
- for i ≥ k+2, (1.2) (with n_{i−1}, since 𝓕_k is among 𝓕₁,…,𝓕_{i−2}) gives |v^{I_i}| ≤ q^{−(i−k)}η_{i−1} = εq^k2^{−(i−1)} ≤ ε2^{−(i−1)}.
Hence |v|² ≤ q^{−2}|x(f)|²+ε²Σ_{i≥3}4^{−(i−1)} ≤ 1+ε+ε²/12 ≤ 1+2ε.
(1.4)

**Step 3 (random signs).** Let b ∈ c_00^+, |b| = 1, β_k = |b^{I_k}|, 𝒦 = {k : β_k > 0} (finite). For k ∈ 𝒦 let f_k ∈ 𝓕_k satisfy (1.1) for d = b^{I_k}/β_k, and v_k = y(θ_kf_k). Let ε_k, k ∈ 𝒦, be independent random signs, and
F = Σ_{k∈𝒦}ε_kβ_kθ_kf_k, y(F) = Σ_kε_kβ_kv_k, Y = |y(F)|, Z = Σ_jb_j|x_j(F)|/τ_j = ⟨b,|y(F)|⟩ ≤ Y.
(a) *Norm:* ‖F‖ ≤ Σ_kβ_kθ_k ≤ (Σβ_k²)^{1/2}(Σθ_k²)^{1/2} ≤ (1−q²)^{−1/2} = ((1+ε)/ε)^{1/2} ≤ (2/ε)^{1/2} for every choice of the signs.
(b) *Weighted ℓ² norm:* E Y² = Σ_kβ_k²|v_k|² ≤ 1+2ε by independence, so E Y ≤ 1+ε.
(c) *No loss from overlaps:* if W' is independent of ε_i, then E|ε_ia+W'| ≥ ½(|a+W'|+|W'−a|) ≥ |a|. So for j ∈ I_i, i ∈ 𝒦, conditioning on the other signs gives E|y_j(F)| ≥ β_i|v_{i,j}| = β_i|x_j(f_i)|. Hence by (1.1)
E Z ≥ Σ_{i∈𝒦}β_iΣ_{j∈I_i}b_j|x_j(f_i)| = Σ_iβ_i²Σ_j(b_j/β_i)|x_j(f_i)| ≥ (1−2ε)cΣβ_i² = (1−2ε)c.

**Step 4 (a good realization).** Some choice of the signs satisfies Y ≥ δc/2 and Z ≥ (1−δ)cY. Otherwise, for every choice, Z ≤ Y < δc/2 or Z < (1−δ)cY, so Z ≤ δc/2+(1−δ)cY, and with (b) and (c)
(1−2ε)c ≤ E Z ≤ δc/2+(1−δ)(1+ε)c ≤ (1−δ/2+ε)c,
i.e. δ/2 ≤ 3ε = 3δ/8, a contradiction. Fix such a choice and put G_b = F/Y. Then
(1.5) |y(G_b)| = 1, Σ_jb_j|x_j(G_b)|/τ_j ≥ (1−δ)c, ‖G_b‖ ≤ (2/(δc))(2/ε)^{1/2} = (2/(δc))(16/δ)^{1/2} = 8δ^{−3/2}c^{−1}.

**Step 5 (the set W).** Let 𝒢 = {G_b : b ∈ c_00^+, |b| = 1} and let W be the closed convex hull of 𝒢∪(−𝒢).
*Compactness.* By (a) for the tails, for every K the part Σ_{k∈𝒦,k>K} of F has norm ≤ (Σ_{k>K}θ_k²)^{1/2} = q^K(1−q²)^{−1/2}, and 1/Y ≤ 2/(δc). So every G_b is within (2/(δc))q^K(1−q²)^{−1/2} of the set {Σ_{k≤K}t_kg_k : g_k ∈ 𝓕_k∪{0}, |t_k| ≤ 2/(δc)}, which is a finite union of compact sets. Since this distance tends to 0 as K → ∞, 𝒢 is totally bounded, and by Mazur's theorem W is norm-compact. W is convex and symmetric, and W ⊂ 8δ^{−3/2}c^{−1}B_X by (1.5).
*(A1).* F ↦ Σ_j|x_j(F)|²/τ_j² is convex and lower semicontinuous (a supremum of continuous partial sums), and it is ≤ 1 on ±𝒢; so it is ≤ 1 on W.
*(A2).* For b ∈ c_00^+, b ≠ 0, (1.5) for b/|b| gives sup_{F∈W}Σ_jb_j|x_j(F)|/τ_j ≥ (1−δ)c|b|; for b = 0 it is trivial. ∎

*Order of the constants:* δ, c, a → ε, q, θ_k, η_k, σ → (n_k, 𝓕_k) one after the other → for each b: f_k, the signs, G_b → W.

## 2. Corollary A.1

Let δ = 1−c₀/c ∈ (0,½], so (1−δ)c = c₀. Take τ and W from Theorem A for a and δ. For m ∈ N let K_m = {(x_j(F)/τ_j)_{j≤m} : F ∈ W} ⊂ R^m. As the image of a compact convex symmetric set under a continuous linear map, K_m is compact, convex and symmetric, and K_m ⊂ B_2^m by (A1). For b ≥ 0 in R^m, |b| = 1, (A2) (for b extended by 0) gives max_{v∈K_m}Σb_j|v_j| ≥ c₀. So d(K_m) ≥ c₀ and L(K_m) ≤ φ(c₀) < ∞.
Let a' = (a_j/τ_j)_{j≤m}, |a'| ≤ 1. If a' = 0, let F_m = 0. Otherwise, by the definition of L(K_m) for the unit vector a'/|a'|, there are λ ≤ φ(c₀) and v ∈ K_m with λ|v_j| ≥ a'_j/|a'| ≥ a'_j for j ≤ m. (The minimum in L is over a nonempty closed set, because L(K_m) < ∞ and K_m is compact.) Let v = (x_j(F')/τ_j)_{j≤m}, F' ∈ W, F_m = λF'. Then F_m ∈ φ(c₀)W (W is convex, symmetric), and |x_j(F_m)| ≥ a_j for j ≤ m.
φ(c₀)W is norm-compact, so a subsequence of (F_m) converges in norm to some F ∈ φ(c₀)W. The x_j are continuous, so |x_j(F)| ≥ a_j for all j, and ‖F‖ ≤ 8δ^{−3/2}c^{−1}φ(c₀). ∎

*Remark.* φ is nonincreasing: d(K) ≥ c' > c implies d(K) ≥ c. Every K with d(K) > 0 has L(K) < ∞: for each j some v ∈ K has v_j ≠ 0, so the coordinates v ↦ v_j do not vanish on span K, and a generic v ∈ K has all v_j ≠ 0.

## 3. Corollary A.2

**(a) FD-Q3 positive ⇒ N141 positive.** Let (D_c) hold, 0 < c ≤ 1. By assumption φ(c/2) < ∞. By Corollary A.1 (c₀ = c/2, δ = ½) for every a ∈ ℓ²_+ with |a| ≤ 1 there is F' with |x_j(F')| ≥ ½a_j for all j and ‖F'‖ ≤ 8·2^{3/2}c^{−1}φ(c/2). So F = 2F' shows that X is C-large with C = 16·2^{3/2}c^{−1}φ(c/2). (C depends only on c.)

**(b) N141 positive ⇒ FD-Q3 positive.** Suppose φ(c₀) = ∞ for some c₀ > 0. Then there are K_i ⊂ B_2^{m_i} compact convex symmetric with d(K_i) ≥ c₀ and L(K_i) ≥ i2^i, i = 1, 2, …; by the remark L(K_i) < ∞. Let X_i = span K_i with the Minkowski functional of K_i as norm (K_i has interior points in its span), and let X be the ℓ²-sum of the X_i, a Banach space. The system consists of the coordinate functionals x_{i,j}(f) = (f_i)_j, 1 ≤ j ≤ m_i, enumerated by N. Since K_i ⊂ B_2^{m_i}, Σ_j|(f_i)_j|² ≤ ‖f_i‖², so Σ|x_{i,j}(f)|² ≤ ‖f‖².
*(D_{c₀}) holds.* Let b ∈ c_00^+, b ≠ 0, with blocks b^{(i)}. As d(K_i) ≥ c₀, there is g_i ∈ K_i with Σ_jb^{(i)}_j|(g_i)_j| ≥ c₀|b^{(i)}|. Put f_i = (|b^{(i)}|/|b|)g_i. Then ‖f‖² ≤ Σ|b^{(i)}|²/|b|² = 1 and Σb|x(f)| ≥ c₀Σ|b^{(i)}|²/|b| = c₀|b|. (In particular c₀ ≤ 1.)
*X is not C-large for any C.* Let a^{(i)} ≥ 0 be a unit vector in R^{m_i} such that λ ≥ ½L(K_i) for all λ ≥ 0 for which some v ∈ λK_i has |v_j| ≥ a^{(i)}_j for all j. Let a = (2^{−i}a^{(i)})_i, |a|² = Σ4^{−i} < 1. If F ∈ X satisfies |x_{i,j}(F)| ≥ 2^{−i}a^{(i)}_j for all i, j, then 2^iF_i ∈ 2^i‖F_i‖K_i dominates a^{(i)}, so 2^i‖F_i‖ ≥ ½L(K_i) ≥ ½i2^i and ‖F‖ ≥ ‖F_i‖ ≥ i/2 for every i, which is impossible. So X satisfies (D_{c₀}), but N141 fails for X. ∎

**(c) FD-Q3 positive ⇒ N142 positive; the precise form.** Let X be finitely C-large (at least one index; otherwise there is nothing to prove).
*Then (D_{1/C}) holds and C ≥ 1.* Let b ∈ c_00^+, b ≠ 0, with support in a finite J, and a_j = b_j/|b| for j ∈ J. There is F ∈ X with ‖F‖ ≤ C and |x_j(F)| ≥ a_j for j ∈ J. For f = F/C: ‖f‖ ≤ 1 and Σb_j|x_j(f)| ≥ C^{−1}Σb_ja_j = |b|/C. On the other hand Σb_j|x_j(f)| ≤ |b||x(f)| ≤ |b| for ‖f‖ ≤ 1. So 1/C ≤ 1, and (D_c) holds with c = 1/C.
*Conclusion.* Suppose φ(c₀) < ∞ for some c₀ < 1/C = c. Let c₁ = max(c₀, c/2) ∈ [c/2, c). Since φ is nonincreasing, φ(c₁) ≤ φ(c₀) < ∞. Corollary A.1 with c₁ in place of c₀ and δ = 1−c₁C, applied to a/2, gives for every a ∈ ℓ²_+ with |a| ≤ 1 an F ∈ X with |x_j(F)| ≥ a_j for all j and
‖F‖ ≤ C' := 16δ^{−3/2}Cφ(c₁).
For given C we fix one such c₀; then C' depends only on C. In particular, if FD-Q3 has a positive answer, this applies to every C, and N142 has a positive answer. ∎

## 4. Remarks

- Main idea of Theorem A: weights τ constant on blocks and decreasing by the factor (1+δ/8)^{−1/2} from one block to the next. For given b, combine one good element per block, at the scale of the block, with independent random signs: E|ε a+W'| ≥ |a| means that the overlaps with neighbouring blocks cost nothing in the first moment, independence gives the second moment, and Σθ_k² < ∞ gives the norm and the compactness. The three parts of the constant 8δ^{−3/2}c^{−1} are: 2/(δc) from the choice of a realization that is not too small, (2/ε)^{1/2} from Σθ_k², ε = δ/8.
- Used from the literature: Mazur's theorem (closed convex hull of a compact set in a Banach space is compact). Everything else is proved above. Corollary A.2(b) also shows that a positive answer to N141 in the weak form ("some C, which may depend on X") implies the uniform form (C depends only on c).

*Order of the constants in A.2:* C → c = 1/C → c₀ (fixed for C) → c₁ → δ → C'.
