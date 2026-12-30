Curated by Paata Ivanisvili

# Blind statements (N149, target szego-all-weights): an exact condition for every weight, and the weights with an ℓ^p characterization

Statements only. Do not open `constructor_A.md` or the folder `code_A/` of this target, nor Section 12 of `targets/simon-one-critical-point/blind_reconstruction_A.md`, nor Section (e) of the file INTEGRATION.md there.

**You may read and quote** the sheet `problems/N149-jacobi-counterpart-of-simon-s-higher-order-szeg/problem.tex` and the three papers of this project, [I] = `paper/jacobi-higher-order-szego`, [II] = `paper/jacobi-higher-order-szego-2`, [III] = `paper/simon-one-critical-point`. For Claims A, B, C, D, G nothing from [I]–[III] is needed. For Claims E and F the following facts are meant: [I, Theorem 1(b)] (double zeros), [I, Theorem 2] (an interior zero of multiplicity ≥ 4), [I, Proposition 7.2] (first differences in ℓ²); [II, Lemma 5.2] and its proof (‖∇H_A(x)‖_2² ≤ CH_A(x), H_A(x+ρ) ≤ 2H_A(x)+C‖ρ‖_2²); [III, Theorem 1.2] (zeros exactly ±2 with equal multiplicities), [III, Theorem 1.5] (two-sided estimates), [III, Proposition 11.2] (one end point, multiplicity ≥ 6), [III, Lemmas 2.3, 2.5, 2.6] (two-sided sum rule, truncation, Geronimus relations), [III, Lemmas 4.1–4.3, 4.6, 8.1, Proposition 5.2] (slowly varying waves, symbols, coercivity of the limit energy).

## Setting (line)

J is a half-line Jacobi matrix, Je_n = p_ne_{n−1}+q_ne_n+p_{n+1}e_{n+1} (no term with p_0), p_n > 0, q_n ∈ ℝ, bounded; σ is the spectral measure of e_0, σ' the density of its absolutely continuous part; J^{(1)} is J without the first row and column. So the entries of J are q_0, p_1, q_1, p_2, …. 𝒥 is the class of all J with spectrum [−2,2] ∪ X, X ⊂ ℝ∖[−2,2] accumulating at most at ±2. For a polynomial A ≥ 0 on ℝ, A ≢ 0:
F_A(y) = |∫_{±2}^yA(x)√(x²−4)dx| (±y > 2), dν = (1/2π)A(x)√(4−x²)dx on [−2,2],
F⁰(σ) = ∫_{−2}^2log(√(4−x²)/(2πσ'(x)))dν(x), Λ_A(J) = F⁰(σ)+Σ_{y∈X}F_A(y) ∈ (−∞,∞].
dj_{2n} = 2(p_n−1) (n ≥ 1), dj_{2n+1} = q_n (n ≥ 0), dj_j = 0 (j ≤ 0), (Sx)_j = x_{j+1}; b is a real polynomial with A(2cos φ) = |b(e^{iφ})|²; (r2) is the condition b(S)dj ∈ ℓ²(ℤ).
In Claims A–D A is monic and all its zeros are in [−2,2]; deg A = 2k. (For J ∈ 𝒥, Λ_A(J) < ∞ does not change if A is replaced by the monic polynomial with the zeros of A in [−2,2], with multiplicities. Prove this too.) States: s = (q_0,p_1,…,q_{k−1},p_k); the free state is (0,1,…,0,1).

## Claims

**Claim A (minimizers).** There is a neighbourhood 𝒰 of the free state such that for every s ∈ 𝒰 there is exactly one probability measure of the form
σ_s = (1/2π)·A(x)√(4−x²)/ρ_s(x)dx|_{[−2,2]}+Σ_zτ_zδ_z,
ρ_s a polynomial of degree 2k, ρ_s ≥ 0 on ℝ, z real zeros of ρ_s, τ_z ≥ 0, whose Jacobi matrix J_s has the first coefficients s. It is the unique minimizer of F⁰ among all probability measures with compact support and these first coefficients (any spectrum is allowed). Let Ψ_A(s) = (q_k,p_{k+1}) be the next pair of J_s, and
g_A(s) = Σ_bF_A(b)−Σ_aF_A(a), b (a) the eigenvalues of J_s (of J_s^{(1)}) outside [−2,2].
Then Ψ_A is continuous on 𝒰, Ψ_A(free state) = (0,1), g_A ≥ 0, and g_A = 0 near the free state if A(2) ≠ 0 ≠ A(−2).

**Claim B (main theorem).** For J ∈ 𝒥 and s_n = (q_n,p_{n+1},…,q_{n+k−1},p_{n+k}): Λ_A(J) < ∞ if and only if p_n → 1, q_n → 0,
Σ_n|(q_{n+k},p_{n+k+1})−Ψ_A(s_n)|² < ∞ and Σ_ng_A(s_n) < ∞ (sums over all large n).

**Claim C (one sufficient condition for all A).** For s near the free state there is a unique minimizer of F⁰ among the probability measures carried by [−2,2] with first coefficients s; let Ψ^•_A(s) be the next pair of its Jacobi matrix. If p_n → 1, q_n → 0 and Σ_n|(q_{n+k},p_{n+k+1})−Ψ^•_A(s_n)|² < ∞, then Λ_A(J) < ∞.

**Claim D (computation).** Let K_A(λ) = ∫dν(x)/(λ−x), ν_j = ∫x^jdν, L_s(h) = ∫h dσ for deg h ≤ 2k (σ any measure with first coefficients s). (1) If ρ_s = r∏_{i≤k}|x−λ_i|² with different λ_i ∈ ℂ_+, then L_s(ρ_s) = ν_0 and L_s(ρ_s/(λ_i−x)) = K_A(λ_i), and these equations determine ρ_s. (2) The moments c_j of σ_s satisfy Σ_iρ_ic_{i+j} = ν_j for all j ≥ 0 (ρ_s = Σρ_ix^i). (3) If A(±2) ≠ 0, then Ψ_A is differentiable at the free state, and its linear part is the continuation of dj by the linear recursion b(S)x = 0. (4) For A = x², q = q_0, π = p_1²−1, R = (q²+π²)^{1/2}: q_1 = −q(1−R/2)+O(R³), p_2²−1 = −π(1−R/2)+½(π²−q²)+O(R³) for (q_1,p_2) = Ψ_A(q_0,p_1).

**Claim E (classification).** Let A ≥ 0 be any polynomial, A ≢ 0. There is an r ∈ (0,∞) such that for all J ∈ 𝒥 "Λ_A(J) < ∞ ⟺ (r2) and dj ∈ ℓ^r" (b with zeros on |z| = 1 only) if and only if A has no zeros in [−2,2], or only double zeros in [−2,2], or in [−2,2] exactly the zeros 2 and −2 with equal multiplicities, or in [−2,2] only one zero, at 2 or at −2, of multiplicity 4. If A has zeros in [−2,2], then r is their multiplicity plus 2.

**Claim F.** Let the only zero of A in [−2,2] be 2, with multiplicity 4. For J ∈ 𝒥: Λ_A(J) < ∞ ⟺ (S−1)⁴dj ∈ ℓ² and dj ∈ ℓ⁶.

**Claim G (circle).** Let W ≥ 0, W ≢ 0, be a trigonometric polynomial of degree ≤ L, L ≥ 1, dm = dθ/2π; let w be the density of the absolutely continuous part of a probability measure on the unit circle with infinite support and α = (α_n)_{n≥0} its Verblunsky coefficients. For a polynomial B of degree ≤ L−1 let A_B be the polynomial of degree ≤ L without zeros in |z| < 1 with A_B(0) > 0 and |A_B|² = W+|B|² on |z| = 1. Then B ↦ (first L Schur parameters of B/A_B) is a homeomorphism of ℂ^L onto 𝔻^L. Let Ψ_W(a) be the Schur parameter with the index L (the next one) of B/A_B if a ∈ 𝔻^L are the first L ones. Then
∫W log w dm > −∞ if and only if α_n → 0 and Σ_n|α_{n+L}−Ψ_W(α_n,…,α_{n+L−1})|² < ∞.

## Task

Find your own proofs, or a counterexample, for each claim. The main claims are B and E; then G, A, C, F, D. If a claim resists for a long time, write down what you have and ask the coordinator for a hint of level 2.
