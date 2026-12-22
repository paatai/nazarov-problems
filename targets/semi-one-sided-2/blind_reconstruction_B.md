Curated by Paata Ivanisvili

# Blind reconstruction B (level 1): Theorem R, a head lemma that does not degenerate at |F| = 1/2 (problem N134)

Work started 21 December 2026, 22:32 PT. Written from `blind_statements_B.md`, `blind_statements_A.md` and my own `blind_reconstruction_A.md` only. The proofs below were written before any literature search for this task.

## 0. Verdict table

| Claim | Verdict | Where | Comment |
|---|---|---|---|
| Theorem R | **VALID**, proved | Section 4 | the proof gives the slightly better bound 3n^{1/8}ρ^{1/64} |
| Addition | **VALID**, proved | Section 5 | with J = ⌊log(1/φ)/log(3/2)⌋: |ĥ(N)| ≤ 5(1+√2)^J √n ρ^θ, θ = φ^{J+3}/4 |

No correction and no extra hypothesis is needed.

**Idea.** For |F| > 1/2 each head coefficient is isolated by one translation t = a/d_j, and F ∩ (F − t) has positive measure for trivial reasons. For |F| ≤ 1/2 this set can be empty for all admissible t, so some indices j are "bad". But d_1 | d_2 | … is a divisor chain, and at each bad index the energy ‖E_{d_j}1_F‖² of the 1/d_j-periodic part of 1_F drops by a factor ≤ 2/3. The energy stays between |F|² and |F|. So there are at most log(1/|F|)/log(3/2) bad indices: at most one for |F| = 1/2. The bad coefficients are removed one after the other, each time with a loss of the factor |F| in the exponent.

## 1. Notation and tools

c_j = ĥ(N − k_j), f = |F|, ‖·‖ is the norm of L²(𝕋), ‖·‖_B that of L²(B), and ⟨y⟩ is the distance of y ∈ ℝ to the nearest integer. Always |c_j| ≤ 1 and |ĥ(N)| ≤ 1.

**Lemma A** (Section 1 of reconstruction A). Let G ∈ H², Ĝ(k) = 0 for 0 ≤ k < l, B ⊂ 𝕋 measurable, 0 < τ ≤ M, ‖G‖ ≤ M, ‖G‖_B ≤ τ. Then |Ĝ(l)| ≤ √2 M^{1−κ}τ^κ for every κ ∈ [0,|B|].

For 0 ≤ j ≤ n−1 let d_j = gcd(k_{j+1},…,k_n).

**Lemma T (one translation).** Let 1 ≤ j ≤ n−1, a ∈ ℤ, t = a/d_j. If |F ∩ (F − t)| ≥ κ ≥ 0, then sin(π⟨k_j t⟩)·|c_j| ≤ √2 ρ^κ.

*Proof.* G(x) = e(−Nt)h(x+t) − h(x) is in H² and Ĝ(k) = ĥ(k)(e((k−N)t) − 1). Let 0 ≤ k < N − k_j. Then either ĥ(k) = 0, or k = N − k_i with i > j and k_i t ∈ ℤ. So Ĝ(k) = 0 in both cases. At N − k_j we get |Ĝ(N−k_j)| = |c_j||e(−k_j t) − 1| = 2 sin(π⟨k_j t⟩)|c_j|. Further ‖G‖ ≤ 2, and ‖G‖_B ≤ ‖h(·+t)‖_{F−t} + ‖h‖_F ≤ 2ρ on B = F ∩ (F − t). Lemma A with M = 2, τ = 2ρ gives 2 sin(π⟨k_j t⟩)|c_j| ≤ 2√2 ρ^κ. ∎

## 2. The divisor chain and the energies

For an integer d ≥ 1 let E_d g(x) = (1/d)Σ_{a=0}^{d−1} g(x + a/d). This is the orthogonal projection of L²(𝕋) onto the 1/d-periodic functions; it keeps the Fourier coefficients at the multiples of d and removes the others. So, if d | d′, then ‖E_{d′}g‖ ≤ ‖E_d g‖.

For 1 ≤ j ≤ n−1 we have d_{j−1} = gcd(k_j, d_j). Hence d_{j−1} | d_j, and condition (G), d_j ∤ k_j, says exactly that

  q_j := d_j/d_{j−1} ≥ 2 (1 ≤ j ≤ n−1). (2.1)

Moreover k_j/d_j = p_j/q_j with p_j = k_j/d_{j−1}, and gcd(p_j, q_j) = 1.

Put ψ_j = E_{d_j}1_F and A_j = ‖ψ_j‖² for 0 ≤ j ≤ n−1. As E_{d_j} is an orthogonal projection,

  A_j = ∫1_F ψ_j = (1/d_j) Σ_{a mod d_j} |F ∩ (F − a/d_j)|. (2.2)

Since 0 ≤ ψ_j ≤ 1 and ∫ψ_j = f, Cauchy–Schwarz and the monotonicity give

  f² ≤ A_{n−1} ≤ A_{n−2} ≤ … ≤ A_1 ≤ A_0 ≤ f. (2.3)

## 3. There are few bad indices

Call j ∈ {1,…,n−1} *good* if there is an integer a with ⟨a k_j/d_j⟩ ≥ 1/5 and |F ∩ (F − a/d_j)| ≥ f²/4. Otherwise j is *bad*.

**Lemma C.** If j is bad, then A_{j−1} ≥ (3/2)A_j. So the number b of bad indices satisfies (3/2)^b ≤ 1/f.

*Proof.* Let j be bad and write d = d_j, q = q_j, p = p_j, d_{j−1} = d/q. Split the sum (2.2) according to the residue r of a modulo q: A_j = (1/q)Σ_{r mod q} m_r with

  m_r = (q/d) Σ_{a mod d, a ≡ r (q)} |F ∩ (F − a/d)|.

The value ⟨a k_j/d⟩ = ⟨rp/q⟩ depends only on r.

(i) If ⟨rp/q⟩ ≥ 1/5, then every term of m_r is < f²/4, because j is bad; so m_r ≤ f²/4.

(ii) For every r: the numbers a ≡ r (mod q) are a = r + ql, l mod d/q, and a/d = r/d + l/d_{j−1}. So m_r = ∫1_F(x)ψ_{j−1}(x + r/d)dx. The function x ↦ ψ_{j−1}(x + r/d) is 1/d_{j−1}-periodic, so 1_F may be replaced by its projection ψ_{j−1}, and by Cauchy–Schwarz m_r = ∫ψ_{j−1}(x)ψ_{j−1}(x + r/d)dx ≤ ‖ψ_{j−1}‖² = A_{j−1}.

(iii) The number of r mod q with ⟨rp/q⟩ < 1/5 is at most q/2. Indeed, p is invertible modulo q, so it is the number of r mod q with ⟨r/q⟩ < 1/5, which is 2⌈q/5⌉ − 1. For 2 ≤ q ≤ 5 this is 1 ≤ q/2. For q ≥ 6 it is ≤ 2(q+4)/5 − 1 = (2q+3)/5 ≤ q/2.

Together A_j ≤ f²/4 + ½A_{j−1}. By (2.3), f² ≤ A_j, so A_{j−1} ≥ 2(A_j − A_j/4) = (3/2)A_j. The second statement follows from this, from A_{j−1} ≥ A_j for the other j, and from A_0/A_{n−1} ≤ f/f² = 1/f. ∎

## 4. Theorem R

Let |F| ≥ 1/2. If F is replaced by a subset of measure exactly 1/2, all hypotheses remain true. So let f = 1/2. Since (3/2)² > 2, Lemma C shows that **at most one index is bad**. Put γ_0 = √2/sin(π/5) < 2.41.

*Coefficients that are not bad.* If j ≤ n−1 is good, Lemma T with κ = f²/4 = 1/16 gives |c_j| ≤ γ_0ρ^{1/16}. For j = n, h has no coefficients below N − k_n, and Lemma A with B = F, M = 1, τ = ρ, κ = 1/2 gives |c_n| ≤ √2ρ^{1/2} ≤ γ_0ρ^{1/16}. Put

  S_0 = min{1, ρ + (Σ_{j not bad}|c_j|²)^{1/2}} ≤ (1 + γ_0√n)ρ^{1/16} ≤ 3.41√n ρ^{1/16}. (4.1)

*The bad coefficient.* Let i be the bad index, if there is one (i ≤ n−1). The function h − Σ_{j>i}c_j z^{N−k_j} has norm ≤ ‖h‖ ≤ 1, no coefficients below N − k_i, the coefficient c_i at N − k_i, and, since no j > i is bad, on F a norm ≤ ρ + (Σ_{j>i}|c_j|²)^{1/2}. If S_0 < 1, this norm is ≤ S_0, and Lemma A (M = 1, τ = S_0, κ = 1/2) gives |c_i| ≤ √2S_0^{1/2}. If S_0 = 1, this is trivial. Hence, with or without a bad index,

  S_1 := min{1, ρ + ‖Σ_{j=1}^n c_j z^{N−k_j}‖} ≤ S_0 + √2S_0^{1/2} ≤ (1+√2)S_0^{1/2}. (4.2)

*The coefficient at N.* The function h − Σ_{j=1}^n c_j z^{N−k_j} has norm ≤ 1, no coefficients below N, and the coefficient ĥ(N) at N. If S_1 < 1, its norm on F is ≤ S_1, and Lemma A gives |ĥ(N)| ≤ √2S_1^{1/2}; if S_1 = 1, this is trivial. By (4.2) and (4.1)

  |ĥ(N)| ≤ √2(1+√2)^{1/2}S_0^{1/4} ≤ √2(1+√2)^{1/2}(3.41)^{1/4} n^{1/8}ρ^{1/64} < 3n^{1/8}ρ^{1/64} ≤ 4n^{1/4}ρ^{1/64}. ∎

## 5. The Addition

Let 0 < φ ≤ 1 and |F| ≥ φ; as before we may assume f = φ. Let J = ⌊log(1/φ)/log(3/2)⌋. By Lemma C there are b ≤ J bad indices i_1 > i_2 > … > i_b. As in Section 4, |c_j| ≤ γ_0ρ^{φ²/4} if j is not bad (for j = n use √2ρ^φ ≤ γ_0ρ^{φ²/4}). For 0 ≤ l ≤ b put

  S_l = min{1, ρ + (Σ_{j not bad}|c_j|²)^{1/2} + Σ_{r≤l}|c_{i_r}|}, so S_0 ≤ 3.41√n ρ^{φ²/4}.

*Claim:* S_l ≤ (1+√2)S_{l−1}^φ for 1 ≤ l ≤ b. If S_{l−1} = 1, this is clear. If S_{l−1} < 1, then h − Σ_{j>i_l}c_j z^{N−k_j} has norm ≤ 1, no coefficients below N − k_{i_l}, the coefficient c_{i_l} there, and norm ≤ S_{l−1} on F, because the bad indices j > i_l are i_1,…,i_{l−1}. Lemma A with κ = φ gives |c_{i_l}| ≤ √2S_{l−1}^φ, and S_l ≤ S_{l−1} + |c_{i_l}| ≤ (1+√2)S_{l−1}^φ.

Since S_0 ≤ 1 and φ ≤ 1, iteration gives S_b ≤ (1+√2)^b S_0^{φ^b} ≤ (1+√2)^J S_0^{φ^J}. As in Section 4, |ĥ(N)| ≤ √2S_b^φ. So

  |ĥ(N)| ≤ √2(1+√2)^J S_0^{φ^{J+1}} ≤ 5(1+√2)^J √n ρ^θ, θ = φ^{J+3}/4,

because 3.41√n ≥ 1 and √2·3.41 < 5. The constants depend only on φ. This is the Addition with C = 5(1+√2)^J. ∎

(For φ = 1/2 one has J = 1 and θ = 1/64, as in Theorem R.)
