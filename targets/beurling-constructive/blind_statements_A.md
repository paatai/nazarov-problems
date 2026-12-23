Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `beurling-constructive`, problem(s) N148)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:** this brief; `targets/ROLES.md`; the problem sheet(s) `problems/N148-*/problem.tex`; the literature (keep third-party sources in /tmp, in a folder with a unique name).

**Forbidden:** every other file in `targets/beurling-constructive/` (constructor report, code, audits, `AUDIT.md`); every folder under `targets/` that is not listed above;
`STATE.md`, `PROGRESS.md`, planning notes and briefs in `targets/`; the git history of this target.

**Write only** `targets/beurling-constructive/blind_reconstruction_A.md` and code in `targets/beurling-constructive/code_blind_A/`.

## Setting
𝕋 = ℝ/2πℤ, ‖·‖ = sup norm on 𝕋, |E| = Lebesgue measure (|𝕋| = 2π). 𝒯_n = trigonometric polynomials of degree ≤ n with complex coefficients, E_n(f) = min_{P∈𝒯_n}‖f−P‖. Let n_0 ≥ 1 be an integer, λ = (λ_n)_{n≥n_0} a nondecreasing sequence with values in [5,∞], and
Λ ∈ [5,∞]. No regularity of λ is assumed. Put (with e^{−∞} = 0)
  S(Λ) = Σ_{n≥n_0} min(λ_n, Λ, n)/n².
The source asks for a constructive proof of (a special case of) a theorem of Beurling and for a quantitative version; see the sheet.

## Claims
**P1 (upper bound for level sets; main claim).** Let f ∈ C(𝕋), ‖f‖ = 1, E_n(f) ≤ e^{−λ_n} for all n ≥ n_0. Let E ⊂ 𝕋 be measurable, |E| > 0, and |f| ≤ e^{−Λ} on E. Then with absolute constants
  (1.1) S(Λ) ≤ C + C log log(C/|E|), that is |{x : |f(x)| ≤ e^{−Λ}}| ≤ C exp(−exp(cS(Λ))) for every Λ ∈ [5,∞];
  (1.2) min(λ_n, Λ) ≤ C n log(C/|E|) for all n ≥ n_0.
The proof should be constructive (no duality, no compactness, no theory of quasianalytic classes).
**P2 (sharpness).** (a) There is an absolute constant c > 0 such that if S(Λ) ≤ c, there is a real even f ∈ C(𝕋) with ‖f‖ = 1, E_n(f) ≤ e^{−λ_n} for all n ≥ n_0, and |f| ≤ e^{−Λ} on {π/2 ≤ |x| ≤ π}. (b) For every small δ > 0 there are f, n_0, λ as in P1 with f = 0 on a set of measure 2δ and S(∞) ≥ c log log(1/δ).
(c) For every small δ > 0 and n ≥ 1 there is f ∈ 𝒯_n, ‖f‖ = 1, with |f| ≤ e^{−Λ} on a set of measure 2δ, Λ = 2n log(2/δ).
**P3 (Beurling's theorem, both directions).** Let 1 ≥ e_n, e_n decreasing to a limit ≥ 0, and let 𝓕 be the class of f ∈ C[−1,1], f ≢ 0, whose best uniform approximation by algebraic polynomials of degree ≤ n is ≤ e_n for every n ≥ 1. Then 𝓕 contains a function vanishing on a set of positive measure if and only if Σ_{n≥1}n^{−2}log(1/e_n) < ∞.
**P4.** P1 holds in the same form for f ∈ C[−1,1], algebraic polynomials and measurable E ⊂ [−1,1].
**P5 (Bernstein classes).** Let 0 < β ≤ 1, n_1 < n_2 < …, n_{i+1} ≥ 2n_i, βn_1 ≥ 5, ‖f‖ = 1 and E_{n_i}(f) ≤ e^{−βn_i} for all i. Then |{|f| ≤ e^{−βn_j}}| ≤ C exp(−exp(cβj)) for all j, with absolute C, c > 0.
**P6 (literature).** P1 and P2 are not in print, and this answers both requests of the source (a constructive proof; a sharp quantitative form). Check this (Beurling's lectures; Nazarov–Sodin–Volberg I, II; Jaye–Mitkovski arXiv:1808.02149; Koosis; Borichev–Volberg; Bang; quasianalytic classes in the sense of Bernstein).

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise missing step). The main claim has priority over the others.
- Partial success is useful: say exactly what is proved (which range of parameters, which special case).
- Constants are not to be chased; any constant with the stated dependence is fine.
- For every imported result, state it with its exact hypotheses and check them, with the numbering of the version you read.
- For the literature claim: search yourself, and name anything in print that contains or implies a claim.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 1 core, `nice -n 10`).
