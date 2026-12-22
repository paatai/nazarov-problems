Curated by Paata Ivanisvili

# Blind reconstruction A — flat orthonormal bases (problem N187), level 1

Written from `blind_statements_A.md` alone; version of Monday 21 December 2026 (Pacific time). All four statements are proved below, without extra hypotheses. Lemmas are labelled L1–L8 to avoid confusion with the numbers in the statements file.

## 0. Verdicts

| Statement | Verdict | Constant obtained here |
|---|---|---|
| Theorem 1 (flat orthonormal bases) | **VALID**, complete proof in Sections 3–4 | C_1(B) = C (1+log B)^{1/2}, C absolute; this order in B is best possible (4.5) |
| Theorem 2 (absorption) | **VALID**, complete proof in Section 3 | C_2 = 8 |
| Theorem 3 (diam Ξ ≤ KN) | **VALID**, complete proof in Section 5 | C_3(K) = C K^{1/2}; with one more short lemma C (1+log K)^{1/2} |
| Corollary 4 (two clusters) | **VALID**, Section 6 | C_4(K) = C_3(K) |

**Route.**
1. *One vector.* On a k-dimensional space E take the Gaussian measure times smooth even log-concave cut-offs θ(⟨v,b_y⟩/T), where b_y = P_E a_y, |b_y|² ≤ τ, T² = 2τ log(28B/τ). The cut-off vanishes to third order at the end of its support, so the measure has finite Fisher information, bounded by 2 in every direction. By the Cramér–Rao inequality the variance of ⟨v,ℓ⟩ is at least |ℓ|²/2 in **every** direction ℓ, although all |⟨v,b_y⟩| ≤ 2T.
2. *One block.* When such vectors are removed one after another, |P_E a_y|² loses on average the factor 1 − c/k at each step. A potential function gives this for all y at once: from dimension k to k/2 one can keep |P_E a_y|² ≤ qτ for all y, q < 1 absolute, as long as k ≥ C log(2Bk/τ).
3. *All blocks.* So |P_E a_y|² ≤ C(dim E/N)^ε along the whole selection. This makes Σ_j sup_y|⟨u_j,a_y⟩|² ≤ C(1+log B): the logarithmic sum Σ 1/k becomes convergent, and the last C log(BN) vectors may be arbitrary.
4. *Absorption* (Theorem 2, a direct sum of Haar matrices) turns the bound for the sum into a bound for each vector.
5. *Theorem 3.* Normalized Taylor coefficients at a net of spacing ≍ 1/(KN) form a Bessel system on H(Ξ) ⊂ L²(3I). This uses an interpolation formula and the harmonic measure of a half-disc. Then Theorem 1 applies with B = 1.

## 1. Conventions and imported facts

log is the natural logarithm. C, c, C_5, … are absolute positive constants. g is a standard normal variable; P(|g| ≥ s) ≤ e^{−s²/2} for s ≥ 0 (the difference e^{−s²/2} − P(|g| ≥ s) vanishes at 0 and at ∞ and has derivative e^{−s²/2}((2/π)^{1/2} − s), so it is first increasing and then decreasing). P_E is the orthogonal projection onto E. "ONB" means orthonormal basis.

The only imported theorem that is not a textbook fact of a first course:

**(PL)** *Let f be an integrable log-concave function on an open convex set 𝒞 ⊂ ℝ^{m+n}. Then x ↦ ∫_{𝒞(x)} f(x,y) dy is log-concave on the projection of 𝒞 to ℝ^m, 𝒞(x) = {y : (x,y) ∈ 𝒞}.*
Source: A. Prékopa, *On logarithmic concave measures and functions*, Acta Sci. Math. (Szeged) 34 (1973), 335–343. I checked statement and proof in R. J. Gardner, *The Brunn–Minkowski inequality*, Bull. Amer. Math. Soc. (N.S.) 39 (2002), 355–405, Theorem 7.1 (Prékopa–Leindler inequality) and the first page of Section 9 (sections of log-concave functions).

## 2. Attempts to refute Theorem 1

- *Repeated vectors.* L copies of each vector multiply the Bessel constant by L and do not change the conclusion. No contradiction, and the constant is allowed to grow with B.
- *Nets in low dimension.* If (a_y) is a ½-net of the unit sphere of ℝ^N, no unit vector is flat. The Bessel constant is then exponential in N. So C_1(B) cannot be bounded: C_1(B) ≥ c(1+log B)^{1/2} (see 4.5). This is consistent with the statement and shows that the dependence on B is real.
- *Few dimensions left at the end.* This is the real danger. Let |a_1| = 1 and choose v_1,…,v_{N−1} in the orthogonal complement of a_1, as flat as one likes. Then v_N = c a_1 with |c| = 1, and |⟨v_N,a_1⟩| = 1. So a selection that controls only sup_y|⟨v_j,a_y⟩| step by step cannot work. In dimension k one gets sup_y|⟨v,a_y⟩|² ≤ C(1+log B)/k, and Σ_k 1/k = log N: this is not better than a Haar random basis, which gives (C log(BN)/N)^{1/2}. The proof must also make sup_y|P_E a_y| small when dim E is small. That is what Sections 4.2 and 4.3 do.
- *Real scalars.* Nothing breaks: N = 1 gives v_1 = ±1 and |⟨v_1,a_y⟩| ≤ 1. The missing Hadamard matrices matter only for the constant 1.
- *Short vectors.* Vectors with |a_y| ≤ N^{−1/2} are harmless; by (ii) there are at most BN² others. An arbitrary number of short vectors is therefore no obstruction.

No counterexample exists, by the proof below.

## 3. Theorem 2 (absorption)

**Lemma L1 (matrix form).** *Let D ≥ 1, let M_1,…,M_D ≥ 0 be not all 0 and A_0 = (D^{−1} Σ_j M_j²)^{1/2}. There is a real orthogonal D×D matrix O, depending only on (M_1,…,M_D), with*

Σ_j |O_{ij}| M_j ≤ 8A_0 for every i.

*Proof.* *Haar matrices.* Let n = 2^m, m ≥ 0. Rows are i = 0,…,n−1. Column 0 is constant n^{−1/2}. For 0 ≤ s < m and 0 ≤ l < 2^s the column (s,l) is supported on the block {l n2^{−s} ≤ i < (l+1)n2^{−s}}; it equals (2^s/n)^{1/2} on the first half of the block and −(2^s/n)^{1/2} on the second half. These are 1 + (n−1) = n columns of norm 1. Two different blocks are disjoint, or one is contained in a half of the other; in the second case the column of the larger block is constant on the smaller block, on which the other column has sum 0. Every column (s,l) has sum 0. So the matrix H^{(m)} is orthogonal. In a given row there is, for each s, exactly one l with a non-zero entry. Hence for each i

Σ_{(s,l)} |H^{(m)}_{i,(s,l)}| = Σ_{s=0}^{m−1} 2^{(s−m)/2} < Σ_{r≥1} 2^{−r/2} = 2^{1/2} + 1. (3.1)

*Groups.* Call j bad if M_j > 2A_0, and good otherwise. For bad j put x_j = M_j²/(4A_0²) > 1 and let n_j be the power of 2 in [x_j/2, x_j); it exists, is unique, and n_j ≥ 1 because x_j > 1. Then Σ_{bad} n_j ≤ Σ_{bad} x_j ≤ D/4. In particular there are at most D/4 bad indices, so there are at least 3D/4 ≥ Σ_{bad}(n_j − 1) good ones. Choose pairwise disjoint sets G_j of good indices with |G_j| = n_j − 1, by a fixed rule (go through the bad j in increasing order and take the first n_j − 1 good indices not yet used). On {j} ∪ G_j let O be the Haar matrix of order n_j, with column 0 corresponding to j. On the remaining good indices let O be the identity. O is orthogonal and depends only on (M_j). For a row in the group of a bad j, by (3.1) and n_j ≥ x_j/2 = M_j²/(8A_0²),

Σ_l |O_{il}| M_l ≤ n_j^{−1/2} M_j + (2^{1/2}+1)·2A_0 ≤ 8^{1/2}A_0 + (2·2^{1/2}+2)A_0 < 8A_0.

For the other rows the sum is at most 2A_0. ∎

*Proof of Theorem 2.* Let M_j = sup_X|f_j|. It is positive, since f_j is a non-zero function. A_0 ≤ A by hypothesis. (So A = 0 never occurs.) Put g_i = Σ_j O_{ij} f_j. Since O is real orthogonal, ⟨g_i,g_{i'}⟩ = Σ_j O_{ij}O_{i'j} = δ_{ii'}, so (g_i) is an ONB of V, and |g_i(x)| ≤ Σ_j|O_{ij}|M_j ≤ 8A_0 ≤ 8A for all x. The matrix depends only on the numbers sup_X|f_j|. ∎ (C_2 = 8.)

## 4. Theorem 1

### 4.1 The Gaussian measure with smooth cut-offs

**The cut-off.** Let θ(s) = 1 for |s| ≤ 1, θ(s) = (1−(|s|−1)²)³ for 1 ≤ |s| ≤ 2, θ(s) = 0 for |s| ≥ 2. Then θ is even, 0 ≤ θ ≤ 1, θ is nonincreasing in |s|, and θ′ is Lipschitz: with r = |s|−1 ∈ [0,1] we have θ′ = −sgn(s)·6r(1−r²)², which vanishes at r = 0 and r = 1. On (−2,2) put ψ = −log θ. Then ψ = 0 on [−1,1], and for 1 < |s| < 2

ψ′ = sgn(s)·6r/(1−r²), ψ″ = 6(1+r²)/(1−r²)², ψ″θ = 6(1+r²)(1−r²) ≤ 6. (4.1)

ψ′ is nondecreasing on (−2,2), so ψ is convex and θ is log-concave on ℝ.

**Setting.** E is a **real** Euclidean space of dimension n ≥ 1, (b_z)_{z∈Z} is a finite family in E, 0 < τ ≤ 1 ≤ B, and

|b_z|² ≤ τ for all z, Σ_z ⟨v,b_z⟩² ≤ B|v|² for all v ∈ E. (4.2)

Summing the second condition over an ONB of E we get Σ_z |b_z|² ≤ Bn. (4.3)

Let T = (2τ log(28B/τ))^{1/2}. Since B/τ ≥ 1, T² ≥ 2τ log 28 > 6τ. The function x ↦ x^{−1}e^{−T²/(2x)} is increasing on (0,T²/2] and |b_z|² ≤ τ < T²/2, so for b_z ≠ 0

P(|g| ≥ T/|b_z|) ≤ e^{−T²/(2|b_z|²)} ≤ (|b_z|²/τ) e^{−T²/(2τ)} = |b_z|²/(28B) ≤ τ/(28B) ≤ 1/28. (4.4)

Let γ be the standard Gaussian measure on E, Θ(v) = Π_z θ(⟨v,b_z⟩/T), 𝒵 = ∫Θ dγ > 0 and dμ = 𝒵^{−1}Θ dγ. On the support of μ we have |⟨v,b_z⟩| ≤ 2T for all z.

**Lemma L2 (the cut-off Gaussian measure).** *In this setting:*
- (a) E_μ⟨v,ℓ⟩² ≤ |ℓ|² and E_μ⟨v,ℓ⟩⁴ ≤ 3|ℓ|⁴ for all ℓ ∈ E;
- (b) 𝒵 ≥ e^{−n/20};
- (c) μ(|v|² > 4n) ≤ e^{−n/2} and μ(|v|² < n/4) ≤ e^{−n/4};
- (d) E_μ⟨v,ℓ⟩² ≥ |ℓ|²/2 for all ℓ ∈ E.

*Proof.* **Step 0 (sections).** Let |ℓ| = 1, Z′ ⊂ Z and h(t) = ∫_{ℓ^⊥} Π_{z∈Z′} θ(⟨tℓ+w,b_z⟩/T) dγ_{ℓ^⊥}(w), t ∈ ℝ, where γ_{ℓ^⊥} is the standard Gaussian measure of ℓ^⊥ (the point mass if n = 1). *Then h is even and nonincreasing on [0,∞).* Even: replace w by −w. For R > 0 the function 1_{|t|<R} Π_{z∈Z′}θ(⟨tℓ+w,b_z⟩/T) e^{−|w|²/2} of (t,w) is bounded, integrable and log-concave. By (PL) h is log-concave on (−R,R), hence on ℝ. If 0 ≤ t < t′, then t = λt′ + (1−λ)(−t′) with λ = (1+t/t′)/2, so h(t) ≥ h(t′)^λ h(−t′)^{1−λ} = h(t′).

**(a)** Let |ℓ| = 1. Under μ the variable t = ⟨v,ℓ⟩ has a density proportional to e^{−t²/2}h(t), with h from Step 0 for Z′ = Z. For s > 0, ∫_{|t|≥s} e^{−t²/2}h ≤ h(s)∫_{|t|≥s}e^{−t²/2} and ∫_{|t|<s} e^{−t²/2}h ≥ h(s)∫_{|t|<s}e^{−t²/2}. Hence μ(|⟨v,ℓ⟩| ≥ s) ≤ P(|g| ≥ s). Integration gives E_μ|⟨v,ℓ⟩|^p ≤ E|g|^p for p = 2, 4.

**(b)** Let z ∈ Z, b_z ≠ 0, Z′ ⊂ Z∖{z}. Condition γ on t = ⟨v,b_z⟩/|b_z|. By Step 0, both θ(t|b_z|/T) and the conditional expectation of Π_{Z′}θ are nonincreasing functions of |t|. Two nonincreasing functions α, β of the same real random variable X satisfy E α(X)β(X) ≥ E α(X) E β(X), because E(α(X)−α(X′))(β(X)−β(X′)) ≥ 0 for an independent copy X′. By induction on the number of factors

𝒵 ≥ Π_z ∫θ(⟨v,b_z⟩/T)dγ ≥ Π_{b_z≠0} (1−p_z), p_z = P(|g| ≥ T/|b_z|).

By (4.4) p_z ≤ 1/28 and p_z ≤ |b_z|²/(28B), so −log(1−p_z) ≤ p_z/(1−p_z) ≤ (28/27)p_z, and by (4.3) −log 𝒵 ≤ (28/27)·Bn/(28B) = n/27 ≤ n/20.

**(c)** In ∫e^{|v|²/4}e^{−|v|²/2}Θ(v)dv substitute v = 2^{1/2}w. Since θ is even and nonincreasing in |s|, Θ(2^{1/2}w) ≤ Θ(w). So E_μ e^{|v|²/4} ≤ 2^{n/2}, and μ(|v|² > 4n) ≤ e^{−n}2^{n/2} ≤ e^{−n/2}. Further, since Θ ≤ 1,

E_μ e^{−3|v|²/2} ≤ 𝒵^{−1}∫e^{−3|v|²/2}dγ = 𝒵^{−1}4^{−n/2},

so μ(|v|² < n/4) ≤ e^{3n/8}·e^{n/20}·2^{−n} ≤ e^{−n/4}, because 3/8 + 1/20 − log 2 < −1/4.

**(d)** Let ℓ ≠ 0 and let ∂ be the derivative in direction ℓ. Put ρ(v) = e^{−|v|²/2}Θ(v). Since θ ∈ C^{1,1}(ℝ), ρ is C¹, its gradient is locally Lipschitz, and ρ, ∇ρ and the second derivatives (which exist almost everywhere) decay like polynomials times e^{−|v|²/2}. On the open convex set Ω = {|⟨v,b_z⟩| < 2T ∀z} we have ρ = e^{−W}, W(v) = |v|²/2 + Σ_z ψ(⟨v,b_z⟩/T); off Ω, ρ = 0 and ∂ρ = 0.

*First identity.* −∫⟨v,ℓ⟩∂ρ dv = |ℓ|²∫ρ dv, that is, E_μ[⟨v,ℓ⟩ ∂W] = |ℓ|².

*Second identity.* The Lipschitz function ∂ρ satisfies ∫∂(∂ρ) dv = 0. On Ω, ∂²ρ = ((∂W)² − ∂²W)ρ almost everywhere; off Ω, ∂²ρ = 0 almost everywhere (∂Ω is a null set). By (4.1), ρ∂²W ≤ (|ℓ|² + 6T^{−2}Σ_z⟨ℓ,b_z⟩²)e^{−|v|²/2} is integrable. Hence E_μ(∂W)² = E_μ ∂²W, both finite, and

E_μ∂²W = |ℓ|² + T^{−2} Σ_z ⟨ℓ,b_z⟩² E_μψ″(⟨v,b_z⟩/T).

*Estimate.* Let b_z ≠ 0 and s_z = T/|b_z|. By Step 0 for Z′ = Z∖{z}, the density of t = ⟨v,b_z⟩/|b_z| under μ is proportional to e^{−t²/2}θ(t/s_z)h(t) with h even and nonincreasing in |t|. Since ψ″θ ≤ 6 on 1 < |s| < 2, ψ″ = 0 on |s| < 1, and θ = 1 on [−1,1],

E_μψ″(⟨v,b_z⟩/T) ≤ 6∫_{|t|≥s_z}e^{−t²/2}h dt / ∫_{|t|<s_z}e^{−t²/2}h dt ≤ 6P(|g| ≥ s_z)/P(|g| < s_z) ≤ 6·(28/27)·τ/(28B) = 2τ/(9B),

by (4.4). (If h(s_z) = 0, the numerator is 0.) With T² > 6τ and (4.2), E_μ∂²W ≤ |ℓ|² + (1/(6τ))(2τ/(9B))B|ℓ|² = (28/27)|ℓ|² ≤ 2|ℓ|².

*Conclusion.* By the first identity and the Cauchy–Schwarz inequality, |ℓ|⁴ ≤ E_μ⟨v,ℓ⟩²·E_μ(∂W)² ≤ 2|ℓ|² E_μ⟨v,ℓ⟩². ∎

*Remark.* With sharp cut-offs 1_{|⟨v,b_z⟩|≤T} the Fisher information is infinite. The third order zero of θ makes ψ″θ bounded. This is the point of the choice of θ.

### 4.2 One step

From here on, spaces are over 𝔽 and k denotes the dimension over 𝔽.

**Lemma L3 (one step).** *Let E be a Hilbert space over 𝔽 of dimension k ≥ 20, (b_y)_{y∈Y} a finite family in E, 0 < τ ≤ 1 ≤ B, |b_y|² ≤ τ and Σ_y|⟨v,b_y⟩|² ≤ B|v|² for v ∈ E. There is a Borel probability measure ν on the unit sphere of E such that*

|⟨u,b_y⟩|² ≤ 32τ log(28B/τ)/k for all y ∈ Y and ν-almost all u, (4.5)

∫|⟨u,ℓ⟩|²dν(u) ≥ |ℓ|²/(16k), ∫|⟨u,ℓ⟩|⁴dν(u) ≤ 96|ℓ|⁴/k² for all ℓ ∈ E. (4.6)

*Proof.* Let κ = dim_ℝ 𝔽, n = κk ≥ 20, and let E_ℝ be E with the inner product Re⟨·,·⟩. Let 𝒲 = {1} if 𝔽 = ℝ and 𝒲 = {1,i} if 𝔽 = ℂ. Since Re⟨v,iℓ⟩ = Im⟨v,ℓ⟩, we have |⟨v,ℓ⟩|² = Σ_{ω∈𝒲}(Re⟨v,ωℓ⟩)². So the real family (ωb_y)_{y∈Y,ω∈𝒲} satisfies (4.2) in E_ℝ with the same τ and B. Let μ be the measure of 4.1 for this family, G = {n/4 ≤ |v|² ≤ 4n}, and let ν be the law of u = v/|v| under μ(·|G). By Lemma L2(c), μ(G^c) ≤ 2e^{−n/4} ≤ 2e^{−5} < 0.0135.

On the support, (Re⟨u,ωb_y⟩)² ≤ (2T)²·4/n = 32τ log(28B/τ)/(κk). Summing over the κ elements ω gives (4.5).

For ℓ ∈ E and ω ∈ 𝒲, Lemma L2(a),(d) and the Cauchy–Schwarz inequality give

E_μ[(Re⟨v,ωℓ⟩)² 1_G] ≥ |ℓ|²/2 − (3|ℓ|⁴)^{1/2}μ(G^c)^{1/2} ≥ |ℓ|²/4,

so ∫(Re⟨u,ωℓ⟩)²dν ≥ (4n)^{−1}|ℓ|²/4 = |ℓ|²/(16κk). Also ∫(Re⟨u,ωℓ⟩)⁴dν ≤ (4/n)²·3|ℓ|⁴/μ(G) ≤ 96|ℓ|⁴/(κk)². Sum over ω; for the fourth moment use (Σ_ω x_ω²)² ≤ κΣ_ω x_ω⁴. This gives (4.6). ∎

### 4.3 One block

Let q = e^{−1/192} and L_0 = 3072·192.

**Lemma L4 (one block).** *Let E, k, (b_y), τ, B be as in Lemma L3, with k ≥ L_0 log(2Bk/τ) (so k ≥ L_0 log 2 > 40). Let m = ⌊k/2⌋. There are orthonormal vectors u_1,…,u_m in E such that*

|⟨u_j,b_y⟩|² ≤ 64τ log(28B/τ)/k for all 1 ≤ j ≤ m, y ∈ Y; (4.7)

|P_{E′}b_y|² ≤ qτ for all y ∈ Y, where E′ = E ⊖ span(u_1,…,u_m). (4.8)

*Proof.* Let Y_0 = {y : |b_y|² > qτ}. As in (4.3), Σ_y|b_y|² ≤ Bk, so |Y_0| ≤ Bk/(qτ) ≤ 2Bk/τ. Let p = k/3072 > 0. For orthonormal u_1,…,u_j put E_j = E ⊖ span(u_1,…,u_j), k_j = dim E_j = k−j, and

Φ_j = Σ_{y∈Y_0} (|P_{E_j}b_y|²/|b_y|²)^p, Φ_0 = |Y_0|.

We construct u_1,…,u_m such that (4.7) holds and Φ_{j+1} ≤ e^{−p/(32k)}Φ_j for 0 ≤ j < m. Suppose that u_1,…,u_j are chosen, j < m. Then k_j ≥ k−m+1 > k/2 ≥ 20. The family (P_{E_j}b_y)_y in E_j satisfies the hypotheses of Lemma L3 with the same τ and B, because ⟨v,P_{E_j}b_y⟩ = ⟨v,b_y⟩ for v ∈ E_j. Let ν be the measure of Lemma L3 for E_j. For a unit vector u ∈ E_j and E_j ⊖ 𝔽u in the place of E_{j+1} we have |P_{E_j⊖𝔽u}b_y|² = |P_{E_j}b_y|² − |⟨u,b_y⟩|². Let y ∈ Y_0, ℓ = P_{E_j}b_y ≠ 0 and D = |⟨u,ℓ⟩|²/|ℓ|² ∈ [0,1]. From (1−D)^p ≤ e^{−pD} ≤ 1 − pD + p²D²/2 and (4.6),

∫(1−D)^p dν ≤ 1 − p/(16k_j) + 48p²/k_j² ≤ 1 − p/(32k_j) ≤ e^{−p/(32k)},

because 48p/k_j < 96/3072 = 1/32 and k_j ≤ k. (If ℓ = 0, the y-term is 0 before and after the step.) Hence the ν-average of the new potential is at most e^{−p/(32k)}Φ_j. The set of u for which the new potential does not exceed its average has positive ν-measure, so it contains a u satisfying (4.5). Take u_{j+1} = u. By (4.5) and k_j > k/2 we get (4.7).

After m steps Φ_m ≤ e^{−pm/(32k)}|Y_0| ≤ e^{−p/96}|Y_0|, because m ≥ k/3. For y ∈ Y_0 therefore

|P_{E′}b_y|²/|b_y|² ≤ e^{−1/96}|Y_0|^{1/p} ≤ e^{−1/96}exp((3072/k) log(2Bk/τ)) ≤ e^{−1/96+1/192} = q.

So |P_{E′}b_y|² ≤ q|b_y|² ≤ qτ for y ∈ Y_0. For y ∉ Y_0, |P_{E′}b_y|² ≤ |b_y|² ≤ qτ. ∎

(No measurable selection is needed: each u_{j+1} is chosen deterministically by averaging. The number of elements of Y enters only through |Y_0| ≤ 2Bk/τ.)

### 4.4 End of the proof

**Proposition L5.** *Under the hypotheses of Theorem 1 there is an ONB u_1,…,u_N of ℋ with*

Σ_{j=1}^N sup_{y∈Y}|⟨u_j,a_y⟩|² ≤ C_5(1+log B), C_5 absolute.

*Proof.* Let k_0 = N, k_{i+1} = k_i − ⌊k_i/2⌋ = ⌈k_i/2⌉ and τ_i = q^i. By induction N2^{−i} ≤ k_i < N2^{−i}+1. Let s be the smallest i ≥ 0 with

k_i < L_0 log(2Bk_i/τ_i).

It exists, since k_i = 1 for large i and L_0 log 2 > 1. Let E^{(0)} = ℋ. For i < s apply Lemma L4 to E^{(i)}, dim E^{(i)} = k_i, with b_y = P_{E^{(i)}}a_y and τ = τ_i; let E^{(i+1)} be the space E′ obtained. By (i) and (4.8), |P_{E^{(i)}}a_y|² ≤ τ_i for all y and 0 ≤ i ≤ s, and the Bessel constant of the projected families is at most B. This gives Σ_{i<s}⌊k_i/2⌋ = N − k_s orthonormal vectors in ℋ ⊖ E^{(s)}. Complete them by an arbitrary ONB of E^{(s)}.

*The blocks.* For u in block i, ⟨u,a_y⟩ = ⟨u,P_{E^{(i)}}a_y⟩. By (4.7) the vectors of block i contribute at most (k_i/2)·64τ_i log(28B/τ_i)/k_i = 32q^i(log(28B)+i/192). The sum over all i ≥ 0 is at most C(1+log B).

*The last k_s vectors.* Each contributes at most τ_s = q^s, together at most k_sq^s. Let ε = 1/(192 log 2) ∈ (0,1), so q = 2^{−ε}. Since 2^{−s} ≤ k_s/N, q^s ≤ (k_s/N)^ε. Next, 2^s ≤ N: this is clear for s = 0, and for s ≥ 1 we have 40 < k_{s−1} < N2^{−(s−1)}+1, so 2^s < 2N/39. So 1/τ_s = 2^{εs} ≤ N, and as k_s ≤ N the choice of s gives

k_s ≤ L_0 log(2BN²) ≤ 2L_0(log(2B)+log N).

If N ≤ 2B, then k_sq^s ≤ k_s ≤ 4L_0 log(2B). If N > 2B, then k_s ≤ 4L_0 log N and k_sq^s ≤ k_s^{1+ε}N^{−ε} ≤ (4L_0 log N)^{1+ε}N^{−ε} ≤ C, since x ↦ (log x)^{1+ε}x^{−ε} is bounded on [1,∞). ∎

*Proof of Theorem 1.* Let (u_j) be the ONB of Proposition L5 and M_j = sup_y|⟨u_j,a_y⟩|. If all M_j = 0, take v_j = u_j. Otherwise let O be the matrix of Lemma L1 for (M_1,…,M_N) and v_i = Σ_jO_{ij}u_j. This is an ONB of ℋ since O is real orthogonal, and for all i and y

|⟨v_i,a_y⟩| ≤ Σ_j|O_{ij}|M_j ≤ 8(N^{−1}Σ_jM_j²)^{1/2} ≤ 8(C_5(1+log B))^{1/2}N^{−1/2}. ∎

So Theorem 1 holds with C_1(B) = 8C_5^{1/2}(1+log B)^{1/2}. The constant does not depend on N, on |Y| or on 𝔽.

### 4.5 Remarks on Theorem 1

**(R1) The order (1+log B)^{1/2} is best possible.** Let B ≥ 5 and N = ⌊log B/log 5⌋ ≥ 1. A maximal ½-separated subset (a_y) of the unit sphere of ℝ^N has at most 5^N ≤ B points (disjoint balls of radius ¼ in a ball of radius 5/4). So (i) and (ii) hold with this B. For every unit vector v there is y with |v−a_y| ≤ ½, so ⟨v,a_y⟩ = 1−|v−a_y|²/2 ≥ 7/8. Hence C_1(B) ≥ (7/8)N^{1/2} ≥ (7/8)(log B/(2 log 5))^{1/2}. For N = 1 and |a_1| = 1 we get C_1(B) ≥ 1 for all B ≥ 1.

**(R2) Condition (i) is only a normalization.** (ii) with v = a_y gives |a_y|⁴ ≤ B|a_y|², so |a_y| ≤ B^{1/2}. If (a_y) satisfies (ii), then (B^{−1/2}a_y) satisfies (i) and (ii) with constant 1. So the case B = 1 implies Theorem 1 for all B, with C_1(B) ≤ B^{1/2}C_1(1).

**(R3) Equivalent form of the case B = 1.** *For every finite set Y, every N-dimensional subspace W of ℓ_2(Y) has an ONB w_1,…,w_N with sup_{y}|w_j(y)| ≤ C_1(1)N^{−1/2}.* Indeed a_y = P_We_y satisfies (i) and (ii) with equality for B = 1 in (ii). Conversely, if (a_y) satisfies (ii) with B = 1, then Σ_y⟨·,a_y⟩a_y has eigenvalues λ_i ≤ 1 with an orthonormal eigenbasis e_i; after adding the vectors (1−λ_i)^{1/2}e_i the map v ↦ (⟨v,a_y⟩)_y is an isometry of ℋ onto a subspace of an ℓ_2 space.

**(R4) Infinite families.** Y may be infinite: for each finite Y′ ⊂ Y the set of orthonormal bases of ℋ which are good for Y′ is compact and not empty, and these sets have the finite intersection property.

## 5. Theorem 3

### 5.1 Reduction and an interpolation formula

Let η_0 be the midpoint of [min Ξ, max Ξ]. The map f ↦ e^{−iη_0x}f sends H(Ξ) onto H(Ξ−η_0) and does not change |f| on ℝ. So we may assume

|η| ≤ KN/2 for all η ∈ Ξ. (5.1)

Write H = H(Ξ) and ‖f‖² = ∫_{−1}^{2}|f|²dx, a Hilbert norm on H. The space H is invariant under f ↦ f(·+s), s ∈ ℂ.

**Lemma L6 (interpolation).** *Assume (5.1) and let h = 1/(2KN). For x_0 ∈ ℝ and z ∈ ℂ with |z−x_0| ≤ ½ there are q_0,…,q_{N−1} ∈ ℂ (depending on z, x_0, Ξ) with Σ_j|q_j| ≤ e^{6KN} and*

f(z) = Σ_{j=0}^{N−1} q_j f(x_0+jh) for all f ∈ H.

*Proof.* For η ∈ Ξ let w_η = e^{iηh}. By (5.1) |ηh| ≤ ¼, so these points are different for different η and |w_η−1| ≤ ¼. Let G(ζ) = exp(((z−x_0)/h) Log ζ), analytic for |ζ−1| < 1, and χ(ζ) = Π_{η}(ζ−w_η)^{m(η)}, of degree N. Let

Q(w) = (1/2πi)∮_{|ζ−1|=3/4} (G(ζ)/χ(ζ))·(χ(ζ)−χ(w))/(ζ−w) dζ = Σ_{j=0}^{N−1} q_jw^j,

a polynomial of degree at most N−1. By Cauchy's formula, for |w−1| < 3/4, G(w)−Q(w) = χ(w)·(1/2πi)∮G(ζ)/(χ(ζ)(ζ−w))dζ. So G−Q vanishes at w_η at least to the order m(η).

*The formula.* For ζ′ near η, G(e^{iζ′h}) = e^{iζ′(z−x_0)}. Therefore Σ_jq_je^{iζ′(x_0+jh)} − e^{iζ′z} = e^{iζ′x_0}(Q−G)(e^{iζ′h}) vanishes at ζ′ = η at least to the order m(η). Apply (−i d/dζ′)^r at ζ′ = η for 0 ≤ r < m(η): this is the claim for f(x) = x^re^{iηx}. These functions span H.

*The bound.* On |ζ−1| = 3/4: |Log ζ| ≤ Σ_{n≥1}(3/4)^n/n = log 4 and |z−x_0|/h ≤ KN, so |G(ζ)| ≤ 4^{KN}; and |χ(ζ)| ≥ 2^{−N}, since |ζ−w_η| ≥ ½. For |w| = 2: |χ(w)| ≤ 3^N and |ζ−w| ≥ 2−7/4 = ¼. So |χ(ζ)−χ(w)|/|χ(ζ)| ≤ 1+6^N ≤ 2·6^N and |Q(w)| ≤ (3/4)·4^{KN}·2·6^N·4 = 6^{N+1}4^{KN}. By Cauchy's estimate on |w| = 2, |q_j| ≤ 2^{−j}6^{N+1}4^{KN}. Hence Σ_j|q_j| ≤ 12·6^N·4^{KN} ≤ e^{(log 12+log 6+log 4)KN} ≤ e^{6KN}. ∎

### 5.2 Growth off the real line

**Lemma L7 (growth).** *Assume (5.1). For f ∈ H, −¼ ≤ x_1 ≤ 5/4 and |t| < ½,*

∫_{x_1−1/4}^{x_1+1/4}|f(x+it)|²dx ≤ e^{32KN|t|}‖f‖².

*Proof.* Let f ≠ 0. Let F(z) = f(z+·) restricted to [−¼,¼], an entire function with values in 𝒳 = L²[−¼,¼]. For real x ∈ [−3/4,7/4], ‖F(x)‖_𝒳² = ∫_{x−1/4}^{x+1/4}|f|² ≤ ‖f‖². Let |z−x_1| ≤ ½. Lemma L6 with x_0 = x_1, applied to the functions f(·+s) ∈ H, |s| ≤ ¼, gives F(z) = Σ_jq_jF(x_1+jh) with the same q_j for all s. The nodes lie in [x_1,x_1+½] ⊂ [−¼,7/4], since (N−1)h < 1/(2K) ≤ ½. Hence ‖F(z)‖_𝒳 ≤ e^{6KN}‖f‖ for |z−x_1| ≤ ½.

Let u(z) = log(‖F(z)‖_𝒳/‖f‖). It is the supremum of the subharmonic functions log|⟨F(z),g⟩|−log‖f‖, ‖g‖_𝒳 ≤ 1, and it is continuous with values in [−∞,∞); so it is subharmonic. We have u ≤ 0 on [x_1−½,x_1+½] ⊂ [−3/4,7/4] and u ≤ 6KN on |z−x_1| ≤ ½. In the half-disc U = {x_1+ζ : |ζ| < ½, Im ζ > 0} let

ω(x_1+ζ) = (2/π)(arg(ζ+½) + π − arg(ζ−½)), arg ∈ [0,π].

This function is harmonic in U, 0 on the open diameter, and 1 on the open half-circle (the diameter is seen under a right angle). It is non-negative. So limsup(u−6KNω) ≤ 0 at every boundary point of U; at the two corners because u is upper semicontinuous and u ≤ 0 there. By the maximum principle u ≤ 6KNω in U. For 0 < t < ½, ω(x_1+it) = (4/π)arctan(2t) ≤ 8t/π, so u(x_1+it) ≤ (48/π)KNt ≤ 16KNt. The lower half-disc is treated in the same way. ∎

### 5.3 A Bessel system

Let ρ = 1/(16KN) ≤ 1/16 and 𝒴 = {jρ/2 : j ∈ ℤ, 0 ≤ jρ/2 ≤ 1+ρ/2}. For y ∈ 𝒴, r = 0,1,2,… and f ∈ H let

λ_{y,r}(f) = N^{−1/2}(ρ/2)^r f^{(r)}(y)/r!.

**Lemma L8 (Bessel system).** *Assume (5.1). For f ∈ H,*

Σ_{y∈𝒴}Σ_{r≥0}|λ_{y,r}(f)|² ≤ B_K‖f‖², B_K = (512e²/π)K, (5.2)

|f(x)| ≤ N^{1/2}Σ_{r≥0}2^{−r}|λ_{y,r}(f)| if x ∈ ℝ, y ∈ 𝒴, |x−y| ≤ ρ/4. (5.3)

*Proof.* Put c_r = f^{(r)}(y)/r!. (5.3) follows from f(x) = Σ_rc_r(x−y)^r and |c_r|(ρ/4)^r = N^{1/2}2^{−r}|λ_{y,r}(f)|.

Let Δ(y,ρ) be the disc |z−y| < ρ and dA the area measure. The powers (z−y)^r are orthogonal in Δ(y,ρ), so ∫_{Δ(y,ρ)}|f|²dA = πΣ_r|c_r|²ρ^{2r+2}/(r+1). Since (r+1)4^{−r} ≤ 1,

Σ_r|λ_{y,r}(f)|² = N^{−1}Σ_r4^{−r}|c_r|²ρ^{2r} ≤ (πNρ²)^{−1}∫_{Δ(y,ρ)}|f|²dA.

The discs lie in {−½ ≤ Re z ≤ 3/2, |Im z| < ρ}, and a real number belongs to at most 4 of the intervals (y−ρ,y+ρ), since the points y have spacing ρ/2. By Lemma L7 for x_1 = −¼, ¼, ¾, 5/4 we have ∫_{−1/2}^{3/2}|f(x+it)|²dx ≤ 4e^{32KNρ}‖f‖² = 4e²‖f‖² for |t| ≤ ρ. Therefore

Σ_yΣ_r|λ_{y,r}(f)|² ≤ (πNρ²)^{−1}·4·2ρ·4e²‖f‖² = (32e²/(πNρ))‖f‖² = (512e²/π)K‖f‖². ∎

### 5.4 End of the proof

By the Riesz theorem λ_{y,r}(f) = B_K^{1/2}⟨f,a_{y,r}⟩ with a_{y,r} ∈ H. By (5.2) the family (a_{y,r}) satisfies (ii) with constant 1, and so also (i) (see (R2)). Let R = ⌈log_2 N⌉. Theorem 1 for ℋ = H ⊂ L²(3I), 𝔽 = ℂ, B = 1 and the finite family {a_{y,r} : y ∈ 𝒴, 0 ≤ r ≤ R} gives an ONB u_1,…,u_N of H with |λ_{y,r}(u_j)| ≤ B_K^{1/2}C_1(1)N^{−1/2} for r ≤ R. For r > R we use only |λ_{y,r}(u_j)| ≤ B_K^{1/2}. Every x ∈ I has a point y ∈ 𝒴 with |x−y| ≤ ρ/4. By (5.3)

|u_j(x)| ≤ 2B_K^{1/2}C_1(1) + N^{1/2}2^{−R}B_K^{1/2} ≤ (2C_1(1)+1)B_K^{1/2}.

This is Theorem 3 with C_3(K) = (2C_1(1)+1)(1205K)^{1/2}. ∎

### 5.5 Better dependence on K

**Theorem 3 holds with C_3(K) = C(1+log K)^{1/2}.** In other words, for *every* finite multiset Ξ of N points the space H(Ξ) has an ONB in L²(3I) with sup_I|u_j| ≤ C(1+log⁺(diam Ξ/N))^{1/2}.

*Proof.* (Nikolskii type inequality; compare P. Borwein, T. Erdélyi, Proc. Amer. Math. Soc. 134 (2006), 3243–3246.) For f ∈ H, x ∈ ℝ and δ > 0,

|f(x)|² ≤ (N/δ)∫_{x−δ}^{x+δ}|f|². (5.4)

Indeed, let e_1,…,e_N be an ONB of H for the norm of L²(0,δ). Then ∫_0^δΣ_j|e_j|² = N, so Σ_j|e_j(x_2)|² ≤ N/δ for some x_2 ∈ [0,δ], and |g(x_2)|² ≤ (N/δ)∫_0^δ|g|² for g ∈ H. Apply this to g = f(·+x−x_2).

With δ = ¼, |f| ≤ 2N^{1/2}‖f‖ on [−3/4,7/4]. The proof of Lemma L7, with f itself in the place of F, gives |f(x_1+it)| ≤ e^{16KN|t|}2N^{1/2}‖f‖ for −¼ ≤ x_1 ≤ 5/4, |t| < ½. On the circle |z−y| = ρ, y ∈ 𝒴, this is at most 2eN^{1/2}‖f‖, so by Cauchy's estimate |λ_{y,r}(f)| ≤ 2^{−r}·2e‖f‖ ≤ 6‖f‖. So the vectors representing λ_{y,r}/6 satisfy (i), and (ii) with B = max(1,B_K/36). As in 5.4, Theorem 1 with this B gives sup_I|u_j| ≤ 12C_1(max(1,B_K/36)) + 6 ≤ C(1+log K)^{1/2}. ∎

This does not answer the general question of the statements file (an absolute constant for all finite Ξ); it only shows that the loss is at most (1+log⁺(diam Ξ/N))^{1/2}, already for the weight 1_{3I}.

## 6. Corollary 4 and the reformulation

For D ≠ 0 the space {p+e^{iDx}q : deg p < n, deg q < m} is H(Ξ) for the multiset Ξ consisting of 0 with multiplicity n and D with multiplicity m. Here N = n+m and diam Ξ = |D| ≤ KN. For D = 0 the space of polynomials of degree < n+m is H(Ξ) with Ξ = {0}, multiplicity N = n+m, diam Ξ = 0. So Theorem 3 applies in both cases, with C_4(K) = C_3(K). ∎

The reformulation is correct: w = 1_{3I} is C-admissible for every C ≥ 1, so (1_{3I},(u_j)) is a max(1,C_3(K))-good pair.

## 7. Numerical checks (folder `code_blind_A/`)

They are sanity checks; no proof depends on them.

- `check_constants.py`: all inequalities between explicit constants used above.
- `check_absorption.py`: Lemma L1 for 540 profiles (M_j), D ≤ 700; O is orthogonal, the largest ratio Σ_j|O_{ij}|M_j/A_0 is 5.83 (proved: < 8).
- `check_onestep.py`: Lemma L2. Part A: 40 random configurations in the plane by quadrature, T from 0.35 to 2.5, including repeated vectors: variance × Fisher information ≥ 1, the two integrations by parts, the bound for E_μψ″, the bound for 𝒵. Part B: sampling for n = 40, 80, 160 and five families; the covariance equals the identity up to the sampling error, |v|²/n ∈ [0.35,2.03].
- `check_pipeline.py`: the whole construction for N = 32,…,256 over ℝ and ℂ (one ONB, repeated ONB, four ONBs, subspaces of ℓ_2(8N), spiky subspaces). sup_y|P_Ea_y|² decays like (dim E/N)^{0.6…0.9}. At these sizes the cut-offs of the proof are too wide to act, so these runs show the decay of |P_Ea_y|², not the removal of log N.
- `check_log_removal.py`: the removal of log N, with small cut-offs T² = ½τ(1+log(B/τ)) and exact slice sampling, real scalars, one ONB (B = 1) or two (B = 2), N = 32, 64, 128, 256. For B = 1 the largest value of k sup_y|⟨u,a_y⟩|²/(τ(1+log(B/τ))) during the selection (without the last max(8,N/16) steps) is 5.7, 5.2, 5.6, 5.3 with the cut-off, and 8.6, 9.9, 12.6, 15.7 for Gaussian vectors without cut-off. The decay of sup_y|P_Ea_y|² is about the same in both cases (exponents 0.4–0.75), as Lemma L2(d) predicts.
- `check_exponentials.py`: Lemmas L6–L8 and (5.4) with 70 digits, N ≤ 12, K = 1, 3, with multiplicities: log Σ|q_j|/(KN) ≤ 1.8 (proved 6), growth exponent ≤ 1.2 (proved 32), Bessel constant/K ≤ 32 (proved 1205), sup_I k(x,x)/N ≤ 0.52 (proved 1).
- `check_flat_exponentials.py`: Theorem 3 end to end for N = 16, 32, 64, K = 1, 4 (one point, two clusters n = m and n = 1, random, random clusters): sup_I|u_j| ≤ 1.6.

## 8. Literature

The proofs were found before I searched the literature (first version of this report with the complete route: 21:55 PT; first search: about 22:00 PT).

- *Logarithmic version.* B. S. Kashin, S. J. Szarek, *On the Gram matrices of systems of uniformly bounded functions*, Proc. Steklov Inst. Math. 243 (2003), 227–233 (Russian original pp. 237–243), formula (4): N vectors of the unit ball of ℝ^N can be rotated so that all coordinates are at most C(log(N+1))^{1/2}N^{−1/2}; without a further condition this is sharp. They call it of interest to find conditions under which the corresponding bound for functions in L^∞(0,1) holds without the logarithm. Theorem 1 says: a Gram matrix of norm ≤ B is such a condition, even for rotations.
- *A question of A. M. Olevskii* (*Fourier Series with Respect to General Orthogonal Systems*, Springer 1975, p. 58), quoted as open in B. S. Kashin, S. J. Szarek, C. R. Acad. Sci. Paris 336 (2003), 931–936, and in B. S. Kashin, Russian Math. Surveys 77 (2022), 171–173: *is every positive semidefinite p×p matrix G ≤ I the Gram matrix of functions f_1,…,f_p ∈ L^∞(0,1) with ‖f_y‖_∞ ≤ C, C absolute?* **Theorem 1 with B = 1 implies the answer yes.** Write G_{yy'} = ⟨a_y,a_{y'}⟩ with a_y in a space ℋ of dimension N = rank G ≥ 1. G ≤ I is condition (ii) with B = 1. For the ONB (v_j) of Theorem 1 let f_y = N^{1/2}⟨a_y,v_j⟩ on [(j−1)/N,j/N). Then ∫_0^1f_y\bar f_{y'} = ⟨a_y,a_{y'}⟩ and |f_y| ≤ C_1(1). For an infinite system take a weak limit of the joint distributions of the f_y on the compact product of discs of radius C_1(1). Theorem 1 is stronger, since for finite systems only N steps are used. A preprint of August 2026 (arXiv:2608.12280) announces a positive answer to Olevskii's question with the sharp constant 1. I saw only its abstract and introduction in a search result, after the proofs were complete; it is unrefereed and is not used here.
- *Theorem 2.* The Haar matrix trick is due to Olevskii (Izv. Akad. Nauk SSSR Ser. Mat. 30 (1966), 387–432, Lemmas 3 and 4, as quoted in the next reference); see also R. I. Ovsepian, A. Pełczyński, Studia Math. 54 (1975), 149–159, Lemma 1 and Proposition 2. The proof in Section 3 is complete and does not use these papers.
- *Theorem 1 itself, and Theorem 3 for general Ξ:* I found no refereed source. One cluster is classical (normalized Legendre polynomials of [−1,2] are bounded on [0,1]).
- The preprints of 2026 excluded by the statements file were not opened.

## 9. Comments on the statements

No correction is needed. Possible improvements of the text:
1. C_1(B) can be taken as C(1+log B)^{1/2}, and this is the exact order (4.5). The remark "it is not claimed that C_1(B) is bounded in B" can be replaced by "C_1(B) is necessarily unbounded".
2. Hypothesis (i) follows from (ii) up to the factor B^{1/2} (R2), and the case B = 1 is equivalent to a statement on subspaces of ℓ_2(Y) (R3).
3. In Theorem 2 the case A = 0 does not occur.
4. C_3(K) and C_4(K) can be taken as C(1+log K)^{1/2} (5.5).
