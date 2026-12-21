Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `jacobi-simon-counterpart`, problem(s) N149)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:** this brief; `targets/ROLES.md`; the problem sheet(s) `problems/N149-*/problem.tex`; the literature (keep third-party sources in /tmp).

**Forbidden:** every other file in `targets/jacobi-simon-counterpart/` (constructor report, code, audits, `AUDIT.md`); every folder under `targets/` that is not listed above;
`STATE.md`, `PROGRESS.md`, planning notes and briefs in `targets/`; the git history of this target.

**Write only** `targets/jacobi-simon-counterpart/blind_reconstruction_A.md` and code in `targets/jacobi-simon-counterpart/code_blind_A/`.

## Setting
J is a bounded half-line Jacobi matrix, Je_n = p_ne_{n−1}+q_ne_n+p_{n+1}e_{n+1} (n ≥ 1), Je_0 = q_0e_0+p_1e_1, p_n > 0, q_n ∈ ℝ; σ is the spectral measure of e_0; J_0 is the free matrix (p ≡ 1, q ≡ 0). The perturbation is coded in x = dj: x_{2n} = 2(p_n−1) (n ≥ 1), x_{2n+1} = q_n
(n ≥ 0), x_j = 0 for j ≤ 0. 𝒥 is the class of J with spectrum [−2,2] ∪ X, X discrete with ±2 as its only possible accumulation points. A ≥ 0 is a real polynomial, A ≢ 0. As in [NPVY] (Nazarov–Peherstorfer–Volberg–Yuditskii, IMRN 2005, arXiv:math/0311469)
Λ_A(J) = Σ_{x∈X}F_A(x) + (1/2π)∫_{−2}^2log(√(4−x²)/(2πσ'_{ac}(x)))A(x)√(4−x²)dx ∈ (−∞,+∞], F_A(x) = |∫_{±2}^xA(t)√(t²−4)dt|.
Let a(φ) = A(2cos φ) = |b(e^{iφ})|² (Fejér–Riesz) and (Sx)_j = x_{j+1}. The quadratic condition is (r2): b(S)x ∈ ℓ²(ℤ). If the zeros of A in [−2,2] are x_1,…,x_N with multiplicities μ_k, (r2) is equivalent to Π_k(S²−x_kS+1)^{μ_k/2}x ∈ ℓ².
You may use the theorems of [NPVY] (Theorem 1.4 and Corollary 2.3 in the arXiv version) and Denisov's theorem (Proc. AMS 132 (2004)).

## Claims
**P1.** For every A (zeros of any multiplicity, also at ±2): if dj ∈ ℓ⁴, then Λ_A(J) < ∞ if and only if (r2) holds.

**P2.** Let all zeros of A in [−2,2] be double and lie in the open interval (−2,2). For J ∈ 𝒥, Λ_A(J) < ∞ if and only if (r2) holds and dj ∈ ℓ⁴.

**P3.** Let A have a zero x_0 = 2cos θ ∈ (−2,2) of multiplicity at least 4 which is its only zero in [−2,2]. (a) There is J with dj ∈ ℓ^r for every r > 4 and (S²−x_0S+1)dj ∈ ℓ² (so (r2) holds) but Λ_A(J) = ∞. (b) There is J' with Λ_A(J') < ∞ for which (r2) fails and dj' ∉ ℓ⁴.
So for such A no condition "(r2) and dj ∈ ℓ^r" characterizes Λ_A(J) < ∞. (Examples of the type dj_j ~ j^{−1/4}cos(θj+τ) may help.)

**P4 (circle).** Let α = (α_n) be the Verblunsky coefficients of a probability measure on the unit circle with infinite support and density w of the absolutely continuous part, and θ_1,…,θ_N distinct points. Then ∫Π_k(1−cos(θ−θ_k))log w dθ/2π > −∞ if and only if α ∈ ℓ⁴ and
Π_k(S−e^{−iθ_k})α ∈ ℓ². (Simon's conjecture with all multiplicities equal to 1.)

**P5.** P2 also holds when double zeros at 2 and at −2 are allowed.

**P6 (literature).** For A = U_l² the statement P2 is Theorem 6.4 of [NPVY]. P1, P2 in general, P3 and P5 are not in print. For P4 check Golinskii–Zlatoš, Lukic, Breuer–Simon–Zeitouni, Gamboa–Nagel–Rouault, Yan, and later papers: is it already known for N ≥ 3 distinct points?

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise missing step). Order of priority: P1, P2, P3(a), P3(b), P4, P5, P6.
- Partial success is useful: say exactly what is proved (which range of parameters, which special case).
- Constants are not to be chased; any constant with the stated dependence is fine.
- For every imported result, state it with its exact hypotheses and check them, with the numbering of the version you read.
- For the literature claim: search yourself, and name anything in print that contains or implies a claim.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
