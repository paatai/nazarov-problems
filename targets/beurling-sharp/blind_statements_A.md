Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `beurling-sharp`, problem N148)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims below independently, with your own complete proofs.

**Allowed reading:** this brief; `targets/ROLES.md`; the sheet `problems/N148-*/problem.tex`; from `targets/beurling-constructive/constructor_A.md` only the STATEMENTS of Theorem 1 and Theorem 2 (they are verified and may be used; Theorem 2(a) is needed for Q3); the literature (third-party sources only in /tmp, in a folder with a unique name).

**Forbidden:** every other file in `targets/beurling-sharp/`; the audit, the blind reconstruction and the code in `targets/beurling-constructive/`; every other folder under `targets/`; `STATE.md`, `PROGRESS.md`; the git history.

**Write only** `targets/beurling-sharp/blind_reconstruction_A.md` and code in `targets/beurling-sharp/code_blind_A/`.

## Setting
𝕋 = ℝ/2πℤ, ‖·‖ = sup norm on 𝕋, |E| = Lebesgue measure. 𝒯_n = trigonometric polynomials of degree ≤ n with complex coefficients, E_n(f) = min_{P∈𝒯_n}‖f−P‖. Let n_0 ≥ 1 be an integer and λ = (λ_n)_{n≥n_0} a nondecreasing sequence with values in [5,∞]. A function f ∈ C(𝕋) is *admissible* if ‖f‖ = 1 and E_n(f) ≤ e^{−λ_n} for all n ≥ n_0 (e^{−∞} = 0). Put
  N(s) = min{n ≥ n_0 : λ_n ≥ s} (∞ if there is no such n),  S(Λ) = Σ_{n≥n_0} min(λ_n, Λ, n)/n²,  E_s(f) = {x ∈ 𝕋 : |f(x)| ≤ e^{−s}}  (s, Λ ≥ 5).
Regularity conditions, with a constant A ≥ 2:
  (R)  N(2s) ≤ A·N(s) for all s ≥ 5 (that is, λ_n doubles when n is multiplied by A);
  (R′) λ_{2n} ≤ A·λ_n < ∞ for all n ≥ n_0.
Both hold for instance for λ_n = βn, n/log n, n/(log n·log log n), n^{1/2} (with suitable n_0). Constants c, C > 0 depend on A only, unless they are called absolute.

## Claims
**Q1 (two levels; all sequences).** There are absolute constants c, C with the following property. Let f be admissible, 5 ≤ s ≤ Λ, N(Λ) < ∞, 0 < ε ≤ 1, h = min(1, cεs/N(Λ)). If |E_s(f)| ≤ h/C, then
  |E_Λ(f)| ≤ C h (C|E_s(f)|/h)^p with p = (Λ−C)/((1+ε)(s+C)).
(No regularity of λ is assumed. The exponent is asymptotically Λ/s, which is best possible: zeros of polynomials.) In addition, if Λ ≥ Cs, then |E_s(f)| ≥ |E_Λ(f)| + c·min(|E_Λ(f)|, h) with h for ε = 1.
**Q2 (regular sequences, upper bound; a Remez-type inequality; main claim).** Assume (R). There are C, c depending on A only such that: if S(Λ_0) ≥ C, then for every admissible f and every Λ ≥ Λ_0
  |E_Λ(f)| ≤ exp(−cΛ/Λ_0).
Equivalently (up to constants): if |f| ≤ e^{−Λ} on a measurable set E, |E| > 0, then Λ ≤ C Λ_0 log(C/|E|); that is, 1 = ‖f‖ ≤ (C/|E|)^{CΛ_0} sup_E|f|.
**Q3 (regular sequences, lower bound).** Assume (R′). There are c, C depending on A only such that: if Λ_1 ≥ 5 and S(Λ_1) ≤ c, then there is an admissible f with |E_Λ(f)| ≥ c·exp(−CΛ/Λ_1) for all Λ ≥ Λ_1. (So for sequences with (R) and (R′) the exponent in Q2 is sharp, up to the value of the constant in S(Λ_0) = const.)
**Q4 (very lacunary classes; a quantitative form of Theorem A of the source).** Let 0 < β ≤ 1, n_1 < n_2 < …, ‖f‖ = 1, E_{n_j}(f) ≤ e^{−βn_j}; let ℓ_j be numbers with 5 ≤ ℓ_j, βn_j ≤ ℓ_j ≤ n_j, E_{n_j}(f) ≤ e^{−ℓ_j}, and m_j = |E_{ℓ_j}(f)|. If ℓ_{j+1} ≥ 8ℓ_j (this holds if n_{j+1}/n_j ≥ 8/β), 0 < m_j ≤ cβ² and m_{j+1} > 0, then
  |log m_{j+1}| ≥ cβ·min(n_{j+1}/n_j, m_j^{−1/2})·|log m_j|, with an absolute constant c > 0.
In particular the ratio tends to ∞ if n_{j+1}/n_j → ∞ and m_j → 0 (Theorem A of the source, there on [−1,1] and with ℓ_j = log(1/max(E_{n_j}(f), e^{−n_j}))).
**Q5 (comparison; literature).** For λ_n = βn, n ≥ n_0, Q2 and Q3 give the exponent Λ_0 = n_0·e^{O(1/β)}, which agrees with the two-constants theorem for functions analytic in a strip of width β. For regular quasianalytic sequences the order Λ in Q2 is the one of Theorem B of part I (Nazarov–Sodin–Volberg). Q1–Q4 are not in print. Check this (source and part I; Beurling; Koosis; Jaye–Mitkovski; Rainer 2026; Remez-type inequalities for quasianalytic classes).

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (failing step or counterexample), or NOT RECONSTRUCTED (with the precise missing step). Q2 has priority, then Q3, Q1, Q4.
- If a constant, a range or a hypothesis has to be changed, give the corrected statement. Constants are not to be chased.
- State every imported result with its exact hypotheses, and check them.
- Numerics are evidence only (at most 1 core, `nice -n 10`).

**Times (Pacific, 21 December 2026).** First version with a verdict table by 17:20; report due 17:45; hard limit 17:55. If you are done earlier, finish earlier.
