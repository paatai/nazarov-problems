Curated by Paata Ivanisvili

# N138: rank weights for subsets of θ+⅓ℤ (Constructor A, supplement to `constructor_A3.md` and `constructor_A4.md`)

Time: Tuesday 29 December 2026, 18:06 PT.

**Status line: PROVED** (short; it combines the two files named above). For 1-separated subsets of θ+⅓ℤ the inequality at the critical length holds with an absolute constant and with the rank weights 1/j, without any condition on the gaps.
This contains the second undecided example of the sheet (runs with all gaps 5/3) and the same runs with arbitrary larger gaps.

## 1. Claim

**Theorem 9.** There is an absolute constant c > 0 such that for all θ ∈ ℝ, all 1-separated λ_1 < … < λ_N in θ+⅓ℤ and all a_1, …, a_N ∈ ℂ
  ∫_{−1/2}^{1/2}|Σ_ja_je(λ_jt)|dt ≥ cΣ_{k≥0}2^{−k/2}(Σ_{2^k≤j<2^{k+1}}|a_j|²)^{1/2} ≥ cΣ_j|a_j|/j.

## 2. The coefficient bound for all exponents q > n

**Lemma 1.** Let n ≥ 2 and n < q < ∞. There is C(n,q) such that for every finite 1-separated Λ ⊂ (1/n)ℤ, f = Σ_{λ∈Λ}a_λe(λ·) and φ(ξ) = ∫_0^1f(τ)e(−ξτ)dτ:  ‖a‖_{ℓ^q(Λ)} ≤ C(n,q)‖φ‖_{L^q(ℝ)} ≤ C'(n,q)‖(φ(m))_{m∈ℤ}‖_{ℓ^q}.

*Proof.* The second inequality is (PP) of `constructor_A3.md`. For the first one we use the notation and Lemmas 1 and 2 of `constructor_A4.md`, which hold for all q ≥ 2, and repeat the proof in its Section 4 with L^{q/n} in place of L². Let X = ‖h_+‖_q+‖h_−‖_q, Y = ‖φ‖_q. As e(nλ) = 1 for λ ∈ Λ,
Lemma 2 there gives h_−^n = (−1)^nh_+^n+r', |r'| ≤ n(M+|r|)^{n−1}|r|, |r| ≤ κ_1M+C(η,κ)φ*. By Hölder's inequality ‖r'‖_{q/n} ≤ n(‖M‖_q+‖r‖_q)^{n−1}‖r‖_q.
The function h_+^n is the boundary function of a function in the Hardy space H^{q/n} of the upper half-plane, h_−^n of one in H^{q/n} of the lower half-plane (R(ξ) = O(1/|ξ|) and q > n). Since q/n > 1, the Riesz projection onto H^{q/n} of the upper half-plane is bounded in L^{q/n}(ℝ); it maps h_−^n−(−1)^nh_+^n to −(−1)^nh_+^n. So ‖h_+^n‖_{q/n} ≤ C(q/n)‖r'‖_{q/n}, and then
‖h_−^n‖_{q/n} ≤ C(q/n)‖r'‖_{q/n}. Hence X^n ≤ C(n,q)(‖M‖_q+‖r‖_q)^{n−1}‖r‖_q, and the rest of the proof (choice of η and κ, Lemma 1(c)) is the same. ∎

## 3. Proof of Theorem 9

We may assume θ = 0. Let q_1 = 7/2, r_1 = 7/5 (1/q_1+1/r_1 = 1). We follow `constructor_A3.md`.
*Interpolation.* Its Lemma 3 holds for r = r_1 and finite 1-separated Λ_1 ⊂ ⅓ℤ: the proof uses only the bound ‖a‖_{ℓ^{q_1}} ≤ C‖(φ(m))_{m∈ℤ}‖_{ℓ^{q_1}}, and this is Lemma 1 with n = 3, q = 7/2 > 3.
*Lemmas 4 and 5* there do not depend on the cosets.
*Proposition 6* there holds for Λ ⊂ ⅓ℤ with ϑ ∈ {0,⅓,⅔} and with 2^{−5(m−k)/7} in place of 2^{−2(m−k)/3} in (c). In Step 1, for λ ∈ ⅓ℤ at most two integers i satisfy |i−λ| < 1, so 𝓕_Q is defined and estimated in the same way, and Λ∪𝓕_Q ⊂ ⅓ℤ is 1-separated. In Steps 2–4 one replaces the pair of exponents (3/2, 3) by (r_1, q_1):
 (2) becomes ‖ρ_QE_Q‖_{r_1} ≤ C|Q|^{1/r_1−1/2}‖b_Q‖_2. In Step 3, ‖ρ_Q^{−1}‖_{q_1} ≤ C|Q|^{1/q_1}, and 1/r_1−1/2+1/q_1 = 1/2 as before. In Step 4, N = (𝓜(g̃^{q_1}))^{1/q_1} is bounded in L⁴ because 4/q_1 > 1, and
 ‖gρ_Q^{−1}‖_{ℓ^{q_1}} ≤ C2^{−j_0/r_1}|Q|^{1/q_1}inf_QN; the exponents of |Q| add up to 1/2 again, and the rest is unchanged, with 1/r_1 = 5/7 in place of 2/3. Step 5 is the same.
*Section 6* there: ϑ runs through {0,⅓,⅔}; for k < m the bound is ‖d_k‖_m ≤ C2^{−k/4}2^{−5(m−k)/7}ε2^{−k/4} = Cε2^{−m/2}2^{−3(m−k)/14}, which is summable over k < m. The iteration and the conclusion are the same. ∎

## 4. Remark

For n ≥ 4 this argument does not give rank weights: it needs an exponent q_1 with n < q_1 < 4, because the error terms are estimated by the Hausdorff–Young inequality. `constructor_A4.md` gives the weights 1/(1+λ_j−λ_1) for every n.

## 5. Claim ledger

Lemma 1, Theorem 9: [proved], given `constructor_A3.md` (Section 2, Lemma 3 of Section 3, Sections 4–6) and `constructor_A4.md` (Sections 2–4).
