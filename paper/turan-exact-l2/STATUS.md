Curated by Paata Ivanisvili

Status: DRAFT, paper audit pending

# turan-exact-l2 (problem N129): paper status

**Title.** The exact L² form of Turán's lemma and the constant 4
**Version.** 1 (first version), 29 December 2026, 17:50 PT
**Pages.** 16 (amsart, margins 1in). `main.tex` md5 `905a66a8ae7c6b4348cc6f812db4b0cf`, `main.pdf` md5 `f4711667c557fe9a1d5f93616435dcc8` (the PDF contains a time stamp).
**Build.** pdfTeX (TeX Live 2023), three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no undefined references, no overfull or underfull boxes, no warnings.

## Sources

| file (in `targets/turan-exact-l2/`) | md5 |
|---|---|
| `constructor_A.md` | b6cad8c8328bf46e2d131c0fa269ee8d |
| `audit_hostile_A.md` (VALID WITH FIXES, F1–F6) | ed299bb9063e047fc84121c88a0ea822 |
| `blind_reconstruction_A.md` (all claims VALID, level 1) | fde047e69292da268188e10db4b5911b |

The record of the checks, the fixes and the choice of the proofs is `targets/turan-exact-l2/AUDIT.md`.

## What the paper proves

- **Theorem 1.1.** For 0 ≤ a < b, Im λ_j ≤ 0 and p in the span H_Λ of the exponentials e^{iλ_j t} (with polynomial factors for multiple λ_j): |p(0)|² ≤ κ_n(a,b)∫_a^b|p|², κ_n(a,b) = (b−a)^{−1}Σ_{k<n}(2k+1)P_k((b+a)/(b−a))², the constant of the polynomials of degree n − 1. Equality only for λ_1 = … = λ_n real.
- **Theorem 1.2.** One polynomial q of degree ≤ n − 1 with q(0) = p(0) and ∫_a^b|q|² ≤ ∫_a^b|p|² for all a ∈ [0,b).
- **Theorem 1.3.** Turán's lemma for two intervals with the constant 4, all n, complex frequencies; 4·2^{−1/(n−1)} ≤ A_n < 4, sup A_n = 4. **Corollary 1.4.** Nikolskii type inequality; growth rate ρ(r) for a fixed ratio; Halász' constant 6 replaced by 2.
- **Theorem 1.5.** Exact ℓ² inequality for power sums, |z_j| ≥ 1, m ≥ −1, N ≥ n.
- **Theorem 1.6, Corollary 1.7.** Measurable sets: polynomials, n = 2, reduction, monotone weights; sup_I|p| ≤ (2|I|/|E| − 1)sup_E|p| for n = 2.

Not claimed: anything for general measurable sets and n ≥ 3; the value of A_n for a fixed n ≥ 4.

## Relation to `paper/turan-constant` (final, version 1.1)

Superseded: Theorem A, Corollary A1, Theorem A′ (small spread of the frequencies); Questions 8.1 and 8.2 are answered (yes). Not superseded: Proposition 1.1 (two exponentials with a given gap), Theorem B (nearly coinciding frequencies), Proposition 6.1, Proposition H and the certified examples (the Chebyshev value is not the sup-norm constant for n ≥ 3), Appendix A (classical constants, A_3 = 2√2), Questions 8.3 and 8.4. That paper was not changed; a sentence with a pointer to the new paper is proposed in `targets/turan-exact-l2/INTEGRATION.md`, part (e).

## What is new, and what is known

New as far as we can tell: Theorem 1.1 for real frequencies and for complex exponents; Theorems 1.2, 1.3; Corollary 1.4; Theorem 1.5 for N > n; Theorem 1.6, Corollary 1.7. Known: Theorem 1.1 for real exponents (Erdélyi, Adv. Math. 208 (2007), Lemma 3.4, method of Smith and Pinkus; for all L^q norms); Theorem 1.5 for N = n (Makai, Dancs 1958; de Bruijn 1960). Both are said in Section 1.6.

## References

Opened by the integrator on 29 December 2026: Nazarov 1992 (English translation, pp. 195–196) and 1993 (Russian text: Theorem I, Section 1.1, Theorem 1.5, Section 4.1); Halász 1983 (pp. 259–260); Makai 1958 and 1959, Dancs 1958, de Bruijn 1960, Tijdeman 1970, Kós 2008 (first two pages of each); Lorch–Russell 1988 (scan); Denisov 2016 (author's version); Erdélyi 2017 (arXiv v1, author's version of November 2016, Russian journal text) and 2007; Zhang v2; Friedland v1; Dobrowolski 2017; Lawton 1983 (text of Theorem 1); Elliott–Jury (arXiv:0907.0350); Carlson 1963 ((2.8), (7.3)); Boole 1857 (Articles 31–33); Montgomery 2001 (pp. 281–283); Erdélyi–Musco–Musco (Section 6.1); Protasov (Introduction, Conjecture 1); Szegő, Section 2.8; Rudin, Theorems 19.2, 19.3; Remez 1936 (first page); Totik–Varjú 2007 (pp. 593–594); Ma 1965 (p. 1249, for the theorem of Uzkov 1946). Only abstract or bibliographic record: Parsons 1987, Letac 1977, Smith 1978, Littlewood 1925, Chen–Price 2019 (Remark 8.6 read), Gorbachev–Tikhonov 2026 (abstract). Not opened: Turán 1953 (p. 40 quoted from Makai 1959).

## Points that a paper auditor should attack

1. Lemma 2.1: reduction to c = 1 by homogeneity for W(z) = z^l; formula (2.3) for the two families 1/ζ_j − x and 1 − xζ_j; the equal binomial coefficients.
2. Lemma 2.2(ii): m_θ(s) = s + O(1) at ∞ for fixed θ, orientation of the contour, ∫Im g = π.
3. Proposition 2.4: (2.7) is an identity on the upper half-plane only, and G is *defined* by its right side; growth bound on ℂ; Paley–Wiener with the type b + ε; identification of the function with Sh; multiplicities.
4. Theorem 1.2: duality with the bilinear pairing; the case n = 1; one q for all a.
5. Theorem 1.1, equality (this text was not in the audited files in full): the left side is monotone in y; F_θ = G for all θ; periods τ with Im τ > 0 and real τ.
6. Section 4.1: x in the interior of J; the factor e^{2B|I|}; the numbers c_k; the lower bound for A_n. Corollary 1.4(b), limit, and (c), "exact up to 2n", "2 is best possible".
7. Theorem 1.5: m = −1 is included; |z_j| > 1; degree at most m + N; lower order. Remarks 5.1–5.4 (discrete Chebyshev polynomials, polynomials with prescribed zeros, Denisov's problem, second proof by Riemann sums).
8. Lemma 6.1: f′(d) = q_d(1−d)², sign of the symmetrized sum. Lemma 6.2: |1 − s_jt| ≥ |1 − t/τ_j| also for σ_j ≤ 1/T; ψ(τ_j) ≥ τ_j.
9. Theorem 1.6(c): intervals between the maximum points, limit T′ → T_i. (b): choice of z, T < 2z. Corollary 1.7.
10. Section 1.6: every quotation and every comparison; the restriction of the novelty claims (paragraphs "Coinciding exponents" and "What is new"); the remarks on arcs, on Tijdeman's inequality and on arrays of radiators.
11. Section 1.7 and Section 7: the numbers of the statements quoted from `paper/turan-constant`.

Text that is not in the audited files is listed in `targets/turan-exact-l2/AUDIT.md` ("Text of the paper that the two checkers did not read").
