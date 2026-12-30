Curated by Paata Ivanisvili

# Blind statements (N149): zeros of any multiplicity at ±2, and critical points of equal multiplicity on the circle

Statements only. Do not open `constructor_A.md` in this folder, nor anything in `catalog/recheck/sweep_2026_12_29_older/`.

**You may read and quote (these are audited texts of this project):** the sheet `problems/N149-jacobi-counterpart-of-simon-s-higher-order-szeg/problem.tex`, and the paper `paper/jacobi-higher-order-szego-2/main.tex` ("paper II"), in particular
- the setting, Theorem 12 (all multiplicities at most 2 on the circle) and Theorem 2 (double zeros on the line) of the sheet;
- Lemma `lem:trunc` of paper II (for every weight W ≥ 0: if α_n → 0, then ∫W log w dm > −∞ if and only if the numbers H_W(α^{(N)}) of the truncated sequences are bounded), formula `eq:Hint` (H_W(α) = −∫W log(1−|f|²)dm for finitely supported α, f the Schur function);
- Lemma `lem:HA` of paper II (H_A ≥ 0; Λ_A(J) < ∞ if and only if sup_nH_A(x^{(n)}) < ∞; comparison of weights; Λ_A(J) < ∞ implies dj → 0) and Lemma `lem:l2err`;
- Proposition `prop:two` of paper II (two-sided estimate of H on the circle if all multiplicities are at most 2) and Theorem 2 of the sheet (two-sided estimate of H_A if all zeros are double).

## Setting

*Circle.* w is the density of the absolutely continuous part of a probability measure on the circle with infinite support, α = (α_n)_{n≥0} its complex Verblunsky coefficients, (Sα)_n = α_{n+1}.

*Line.* 𝒥 is the class of half-line Jacobi matrices J with the spectrum [−2,2] ∪ X, where X accumulates at most at ±2. x = dj: x_{2n} = 2(p_n−1) (n ≥ 1), x_{2n+1} = q_n (n ≥ 0), x_j = 0 for j ≤ 0. For a polynomial A ≥ 0, Λ_A(J) is the functional of the sheet, b is a real polynomial with A(2cos φ) = |b(e^{iφ})|², and (r2) is the condition b(S)dj ∈ ℓ²(ℤ).

## Claims

**Theorem A.** Let N ≥ 1, m ≥ 1, θ_0 ∈ ℝ. Then
∫(1−cos N(θ−θ_0))^m log w(θ) dθ/2π > −∞ if and only if (S^N − e^{−iNθ_0})^m α ∈ ℓ² and α ∈ ℓ^{2m+2}.
(N = 1: Simon's conjecture for one critical point of any order m, without assumptions on α.)

**Theorem B.** Let k ≥ 1 and let the polynomial A ≥ 0 have in [−2,2] exactly the zeros 2 and −2, both of multiplicity 2k, for example A = (4−x²)^{2k}. Then for every J ∈ 𝒥: Λ_A(J) < ∞ if and only if (r2) holds and dj ∈ ℓ^{2k+2}. (Equivalently: p_n−1, q_n ∈ ℓ^{2k+2}, and the 2k-th differences of p_n and of q_n are in ℓ².)

**Corollary.** Let m, N ≥ 1 and A = (4−x²)^{m−1}U_N(x)^{2m}, up to a factor that is positive on [−2,2]; U_N(2cos φ) = sin Nφ/sin φ. Let J = J(α) be the Jacobi matrix with spectrum [−2,2] that belongs to real Verblunsky coefficients α_n → 0 (sheet, Geronimus relations). Then Λ_A(J(α)) < ∞ if and only if (S^{2N}−1)^mα ∈ ℓ² and α ∈ ℓ^{2m+2}.

**Theorem C.** Let k ≥ 2 and A = (x(4−x²))^{2k}. There is J ∈ 𝒥 with (r2) and dj ∈ ℓ^{2k+2}, but Λ_A(J) = ∞.

**Proposition (coercivity; it is the main step, you may use another one).** Circle: W_m(θ) = (1−cos N(θ−θ_0))^m, H_m = H_{W_m}, b_0(z) = z^N − e^{−iNθ_0}, κ = 1. Line: A_m = (4−y²)^{2m}, H_m = H_{A_m}, b_0(z) = z²−1, κ = 2. For every m ≥ 1 there are δ, c, C > 0 such that for all finitely supported sequences x with ‖x‖_∞ ≤ δ
c·N_m(x) ≤ H_m(x) ≤ C·N_m(x), N_m(x) = ‖b_0(S)^{κm}x‖_2² + ‖x‖_{2m+2}^{2m+2}.

## Task

Find your own proofs, or a counterexample. If one of the claims resists for a long time, write down what you have, say so, and ask the coordinator for a hint of level 2 (one key idea).
