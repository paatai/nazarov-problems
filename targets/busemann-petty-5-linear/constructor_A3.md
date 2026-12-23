Curated by Paata Ivanisvili

# Problem 5 of Busemann and Petty in dimensions 5, 7 and 8 (problem N112), part A3

Constructor A, target `busemann-petty-5-linear`. Tuesday 22 December 2026, 14:15–15:02 PT. Continuation of `constructor_A2.md` (dimension 6, frozen). Sections 1–4 of that file (normalization, a priori bounds, pointwise inequalities, Lemma 4.1) are proved there for every n ≥ 3 and are used here with the same notation.

**Status: PROVED WITH COMPUTER ASSISTANCE (interval arithmetic) for n ∈ {5, 7, 8}. Sections 1–3 are proved by hand for every n ≥ 3; the numbers are verified by the programs of Section 4. Not yet audited.**

> **Theorem 1′.** Let n ∈ {5, 7, 8}, and let K = −K ⊂ ℝⁿ be a convex body such that h_K(u)·|K∩u^⊥| does not depend on u ∈ S^{n−1}. Then K is an ellipsoid.

**What is new compared with A2.** In dimension 5 the numbers λ_l|ν_l| are not bounded (they grow like l^{1/2}), and the certificates of A2, Section 6, do not exist: they allow ripples of very high degree and very small amplitude whose gradient is not small. The remedy is one more inequality (Lemma 1): convexity of 1/ρ tested with functions that vanish where ρ = h. It bounds |∇log ρ|² in the mean by D = 1−ρ/h, not only by the oscillation of ρ. This gives one type of certificate for all dimensions.

---

# 1. Two more inequalities

Notation (A2): φ = log ρ, ψ = log h, y = |∇φ|², z = |∇ψ|², s = ⟨∇φ,∇ψ⟩, D = 1−ρ/h ∈ [0,1), b = Rp = c/h.

**Lemma 1 (every convex body with 0 in its interior).** *For all integers a and k ≥ 1*

 (1) E[(n−1)ρ^{a−1}D^k + ρ^{a−1}(aD^k−kD^{k−1}(1−D))·y + kρ^{a−1}D^{k−1}(1−D)·s] ≥ 0.

*Proof.* q = 1/ρ is the restriction of the gauge of K to S. So (n−1)E[Fq]−E⟨∇F,∇q⟩ ≥ 0 for every Lipschitz function F ≥ 0 (A2, proof of Proposition 2). Take F = ρ^aD^k. We have ∇q = −ρ^{−1}∇φ and, since D = 1−e^{φ−ψ}, ∇D = (1−D)(∇ψ−∇φ). So −⟨∇F,∇q⟩ = ρ^{−1}⟨∇F,∇φ⟩ = ρ^{a−1}[aD^ky+kD^{k−1}(1−D)(s−y)]. ∎

**(2)** *If K ⊂ RB, then z ≤ B² := R²/h²−1 almost everywhere,* because X = h(v+∇ψ) ∈ K (A2, Section 3), so h²(1+z) ≤ R².

# 2. Certificates

*Data:* numbers c₁ ≤ c₂, 0 < r < R; exponents a₀ = n−1, a₁ = n+2, a₂, a₃; symmetric 4×4 matrices T⁰, T¹; σ, τ ∈ ℝ⁴; η; Z > 0; affine functions μ₁(c), μ₂(c); finitely many (α_j,κ_j,ω_j) with ω_j ≥ 0; nodes t_j with weights k_j ≥ 0 (all this as in A2, Section 5); **and finitely many triples (a_j′,k_j′,w_j), a_j′ ∈ ℤ, k_j′ ∈ ℕ, w_j ≥ 0.** With g_i = ρ^{a_i}−1, ġ_i = a_iρ^{a_i}, A² = ρ²/r²−1 put

 Φ = gᵀT⁰g+2(b−1)σᵀg+η(b−1)²+Σ_jω_j(g₀−α_jg₁+κ_j)²−μ₁(c)g₀−μ₂(c)(b−1)+((n−1)/ρ)Σ_jk_j(t_j−ρ)₊+(n−1)Σ_jw_jρ^{a_j′−1}D^{k_j′},
 K_y = ġᵀT¹ġ−Σ_{t_j>ρ}k_j+Σ_jw_jρ^{a_j′−1}(a_j′D^{k_j′}−k_j′D^{k_j′−1}(1−D)),
 K_s = −2bτᵀġ+Σ_jw_jk_j′ρ^{a_j′−1}D^{k_j′−1}(1−D).

**(S)** as in A2: M_l = T⁰+λ_lT¹+ν_l(eσᵀ+σeᵀ)+λ_lν_l(eτᵀ+τeᵀ)+(ην_l²−Zλ_lν_l²)eeᵀ is positive definite for l = 4,6,8,…; M₂+(Σω_j)eeᵀ is positive definite after removal of row and column 1; T⁰ is positive definite after removal of row and column 0.

**(P)** For all ρ ∈ [r,R], h ∈ [ρ,H(ρ)], c ∈ [c₁,c₂] there are θ, θ₂ ≥ 0 with
 Φ−θD+θ₂B² < 0 and Φ−θD+θ₂B²+A²·(K_y+(K_s+θ)²/(4(Zb²+θ₂))) < 0.

**Proposition 2.** *If (S) and (P) hold, there is no solution in the normalization of A2, Section 1, with c ∈ [c₁,c₂] and r ≤ h ≤ R.*

*Proof.* Let K be such a solution and Ψ = Φ+K_yy+K_ss−Zb²z. EΨ ≥ 0: this is A2, Section 5 (i); the new terms have mean ≥ 0 by Lemma 1. On the other hand, for θ, θ₂ ≥ 0, by s ≥ D, z ≤ B² and s² ≤ yz,
 K_yy+K_ss−Zb²z ≤ K_yy+(K_s+θ)s−(Zb²+θ₂)z−θD+θ₂B² ≤ y·(K_y+(K_s+θ)²/(4(Zb²+θ₂)))−θD+θ₂B².
As 0 ≤ y ≤ A², (P) gives Ψ < 0 almost everywhere, a contradiction. ∎

# 3. Certificates near the ball

Now c₁ = 1, μ₁(1) = μ₂(1) = 0, κ_j = 0, and for a number δ > 0 with t_j ≤ 1−δ for all j:

**(P″)** (P) holds outside of the box N = {|ρ−1| ≤ δ, 0 ≤ D ≤ δ, 0 ≤ c−1 ≤ δ}. There is a constant θ ≥ 0 such that in N, as functions of (ρ,D,c) (with h = ρ/(1−D), b = c(1−D)/ρ): K_y+(K_s+θ)²/(4Zb²) < 0; ∂_D(Φ−θD) < 0; and the Hessian of (ρ,c) ↦ Φ|_{D=0} is negative definite.

**Proposition 3.** *If (S) and (P″) hold, the only solution in the normalization of A2, Section 1, with 1 ≤ c ≤ c₂ and r ≤ h ≤ R is the unit ball.*

*Proof.* Outside of N, Ψ < 0 as before. In N, Ψ ≤ y·(K_y+(K_s+θ)²/(4Zb²))−θD+Φ ≤ Φ−θD ≤ Φ|_{D=0}. In N no term with k_j is present, and the terms with w_j vanish for D = 0. At ρ = c = 1, D = 0 we have g = 0, b = 1, μ_i = 0; so Φ|_{D=0} and its gradient vanish there. By the Hessian condition Φ|_{D=0} ≤ 0 in N, with equality only for ρ = c = 1. So Ψ ≤ 0 everywhere, with equality only where ρ = 1, D = 0 (and only if c = 1). As EΨ ≥ 0, ρ = h = 1 almost everywhere. ∎

# 4. The verification

**4.1. (S).** T¹ is positive definite in all certificates used here. The programme checks the degrees l ≤ L one by one. For l > L it checks M_l/λ_l = T¹+λ_l^{−1}T⁰+(ν_l/λ_l)(eσᵀ+σeᵀ)+ν_l(eτᵀ+τeᵀ)+(ην_l²/λ_l−Zν_l²)eeᵀ with 1/λ_l, ν_l, ν_l² replaced by the intervals [0,1/λ_L], [−|ν_L|,|ν_L|], [0,ν_L²]; |ν_l| decreases and λ_l increases for even l, for every n ≥ 3. L is the first of the numbers 64, 128, 256, … for which this succeeds. Positive definiteness: elimination in interval arithmetic.

**4.2. (P), (P″)** as in A2, 7.2: adaptive boxes in (ρ,D,c), divided at the nodes t_j; in each box θ, θ₂ are constants, and the two functions are bounded with the mean value theorem and interval enclosures of the derivatives; the Hessian by second order automatic differentiation. Program `code_A3/verify3.cpp` (IEEE double precision, directed rounding).

**4.3. The parameters** exactly as in A2, 7.3, with the same program `code_A2/check_cover.py`: every cell of the (c,v₀,w)-region is empty or is covered by a verified certificate.

**4.4. Result.** The multipliers are the double precision numbers in `code_A3/certs_nN.txt` (N = n); how they were found (`code_A3/search3.py`) is irrelevant for the proof.

| n | exponents a₀,…,a₃ | certificates | with c₁ = 1 | boxes in 4.2 | largest upper bound in (P) | cells in 4.3 | of these empty by the rule of Descartes | bound for R/r and c |
|---|---|---|---|---|---|---|---|---|
| 5 | 4, 7, −3, 12 | 150 | 2, for 1 ≤ c ≤ 1.004 | 585271 | -4e-14 | 124518 | 53843 | 1.507119 |
| 7 | 6, 9, −5, 17 | 152 | 3, for 1 ≤ c ≤ 1.004 | 72222 | -3e-09 | 220071 | 100085 | 1.656758 |
| 8 | 7, 10, −6, 20 | 204 | 3, for 1 ≤ c ≤ 1.004 | 102073 | -3e-09 | 295964 | 137454 | 1.716857 |

For each n all certificates are verified and all cells are covered (`code_A3/verify_nN.txt`, `code_A3/cover_nN.txt`).

So in these dimensions a solution in the normalization of A2, Section 1, is the unit ball, and Theorem 1′ follows. ∎

*Commands, in `code_A3/`:* `g++ -O2 -frounding-math -ffp-contract=off -o verify3 verify3.cpp; ./verify3 < certs_nN.txt > verify_nN.txt; python3 ../code_A2/check_cover.py verify_nN.txt > cover_nN.txt`.

# 5. Remarks and checks

1. *Why Lemma 1 helps.* At ρ = h = 1 the term with a′, k′ = 1 contributes −w y+w s. So K_y < 0 at the ball is possible although T¹ is positive definite; and T¹ > 0 controls all high degrees in (S), because |ν_l| → 0. This works for every n ≥ 3 if [r,R] is short; the question in a fixed dimension is only whether the a priori range of A2, Section 2, is short enough.
2. *Independent checks (floating point, evidence only)*, `code_A3/check3.py`: written from the text, no common code with the search and the verifier. For each n: smallest eigenvalue of the matrices in (S), l ≤ 3000, after scaling to unit diagonal; largest value of Ψ at random admissible points, certificates with c₁ > 1; largest value of Ψ/((ρ−1)²+(b−1)²+(c−1)²), certificates with c₁ = 1; smallest value of EΨ over all certificates for six convex bodies of revolution in isotropic position that are not solutions (here D and s are taken from the true support function, and b := Rp). n = 5: 1.27e-06; -2.73e-06; -2.23e-02; 1.2e-05. n = 7: 3.96e-06; -5.33e-06; -7.97e-02; 3.2e-06. n = 8: 3.76e-06; -3.66e-06; -7.05e-02; 7.2e-08. The signs are as they must be.
3. *Not claimed:* n = 3, n = 4 and all dimensions that are not in the list. *Numerical evidence for n = 4:* near the ball the semidefinite programme with exactly these terms has solutions only if the a priori interval is about half as long (r ≥ 0.94, R ≤ 1.06 instead of r = 0.842, R = 1.153 for c close to 1). For c = 1.02 it has solutions if min h ≥ 0.91 and none if min h ≤ 0.89. The pseudo-solution that survives has 97 percent of the variance of p in degree 6; it looks like a ball with flat facets at the smallest possible distance. So for n = 4 (and n = 3) more inequalities are needed.
4. The local theorem (`volume-product-global/constructor_A4.md`, Theorem 6) is not used.

# 6. What an auditor should attack hardest

1. Lemma 1: signs, and that F = ρ^aD^k is Lipschitz and ≥ 0 (D ≥ 0 because ρ ≤ h).
2. (P″): one constant θ for the whole box N; the terms with w_j and k_j on {D = 0}; that μ₁(1) = μ₂(1) = 0 and κ_j = 0 are checked by the program (`structure`).
3. 4.1: the interval replacement in the tail.
4. The programs, by an independent implementation from this text; the covering (same code as in A2).

# Errata after the audit (22 December 2026, 16:36 PT)

The text above is unchanged (md5 24c481799e82734fc66de18c7af5d82f). No step of the proof changes.

1. The theorem is computer-assisted; read "Theorem 1′ (computer-assisted)".
2. Section 5, remark 1: the sentence "This works for every n ≥ 3 if [r,R] is short" is a statement to second order at the ball (`audit_hostile_A3.md`, Section 5). It is not proved in the text, and it is not used.
3. `code_A2/check_cover.py`: see errata 3 of `constructor_A2.md`. With the change the outputs for n = 5, 7, 8 are the same.
