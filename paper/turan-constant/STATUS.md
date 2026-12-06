# turan-constant (P004-Q5, problem N129): paper status

**Title.** On the sharp constant in Turán's lemma for exponential sums
**Author.** Curated by Paata Ivanisvili (no affiliation, address or e-mail).
**Files.** `main.tex` (662 lines), `main.pdf` (**14 pages**, amsart, 509 KB), `code/` (five scripts, each with its output as `.txt`;
every file < 6 KB).
**Build.** pdflatex run twice after the last edit. The log has no errors, warnings, overfull or underfull boxes, or undefined
references. `pdfinfo`: Title as above, Author "Curated by Paata Ivanisvili", empty Creator and Producer. Auxiliary files and
`__pycache__` removed. The required acknowledgment line is the last line before the bibliography. The paper names no company, lab
or software agent anywhere else. A scan of every file in this folder for company, lab and product names found nothing else.
**Status.** Draft complete (2026-12-06 14:05 PT). **Awaiting two independent paper audits.**

## Problem addressed
F. L. Nazarov, "К теоремам Турана, Амрейна–Бертье и Зигмунда" (On the theorems of Turán, Amrein–Berthier and Zygmund),
Zap. Nauchn. Sem. POMI 201 (1992), 117–123. The English translation is J. Math. Sci. (New York) 78 (1996), no. 2, 195–198; volume,
issue and pages were checked against the DOI record 10.1007/BF02366034. The remark is on **p. 119** of the Russian original
(`data/pdf/P004.pdf`, page image `P004_pg-3.png`). It is in the sentence that introduces inequality (*), just before Problem 1:
"(если не интересоваться точным значением постоянной, а она неизвестна даже для двух отрезков)", that is, "(if one is not interested
in the exact value of the constant, which is unknown even for two intervals)". §1.1 quotes the whole sentence in Russian, with
(*), and gives an English translation.

Source notes:
- `catalog/papers/P004.md` gives only the Russian page range 117–123. The paper cites both versions.
- On p. 118 the note announces the constant 315 for measurable sets. [Na2, Theorem 1.5] proves it with 316. The paper states both.
- Havin's three questions (p. 117) were checked on the page image: question 1 is Turán's lemma in the form (4e|I|/|J|)^{n−1};
  question 2 is Amrein–Berthier (the companion paper [Iv]).
- The quotation from Friedland, arXiv:2606.24823, "No sharpness is claimed for the absolute constant in the algebraic base.", was
  checked verbatim against the arXiv text.

**Answer.** The question remains open in general (is A_∞ = 4?). The paper settles n = 2 completely and proves that the
asymptotic constant is 4 in the polynomial-like regime Λ|I| = o(n). It shows that the polynomial value T_{n−1}(2r−1) is the
exact extremal value near the polynomial limit, but that it is not the sharp constant for any n ≥ 3. The known range
4 ≤ A_∞ ≤ 4e is stated as classical. A_∞ ≤ 2e is derived in Appendix A from the first form of Turán's inequality as stated in
[Na2, (1.2)]. The exact form is given there.

## Results (paper numbering; status from `targets/turan-constant/AUDIT.md`)
| paper | statement | status |
|---|---|---|
| Prop. 1.1 | n = 2: exact ratio g_r(Λ\|J\|/4) for every gap Λ; M_2(r) = 2r − 1, approached only as Λ\|J\| → 0; A_2 = 2 | TC1: **VERIFIED (hostile + blind)** |
| Theorem A | sup_I\|p\| ≤ (4r)^{n−1} exp{6.4θ(n−1) + Λ\|I\|(2.3 + (2/π) log(1 + 1/(4θ)))} sup_J\|p\|, θ ∈ (0, 1/2]; Remark 4.3 covers θ ∈ (1/2, 1] by Turán's lemma | **VERIFIED (hostile + blind)**; the Turán remark is the fix requested by the blind reconstruction |
| Corollary A1 | A(κ) = 4 exp{κ(8.7 + (2/π) log(1 + 1/(4κ)))}, all n and r, Λ\|I\| ≤ κ(n−1), κ ≤ 1/2; lim_{κ→0} A_∞(κ) = 4, sharp | **VERIFIED (hostile + blind)** |
| Remark 4.2 | A(κ) < 4e for κ ≤ 0.105; constant 5.431 < 2e when Λ\|I\| ≤ 0.057(n−1) (θ = 0.00555) | arithmetic certified in `check_constants.txt` |
| Theorem A′ | lim_{κ→0} limsup_n M_n(r;κ)^{1/(n−1)} = ρ(r) = 2r − 1 + 2√(r² − r) | **VERIFIED (hostile + blind)** |
| Theorem B(a) | V(λ;x) = T_{n−1}(x) − γ_n(x)σ² + O(σ³), γ_n(x) = x(x²−1)U_{n−2}(x)/(2n(n+1)), stated and proved with O(σ³) | **VERIFIED** (hostile; blind check 2) |
| Remark 5.1 | the remainder is O(σ⁴): w_j(−λ;x) = conj(w_j(λ;x)), so S is even and real-analytic | proof written by the paper writer (blind check 2 observed O(σ⁴) numerically): **check in paper audits** |
| Theorem B(b) | sup_I\|p\| ≤ T_{n−1}(2r−1) sup_J\|p\| if σ(λ′)\|J\| ≤ ε_0(n,r), where λ′ are the active frequencies | **VERIFIED** (fix F2 applied); ε_0 not explicit |
| Prop. 6.1 | \|c\| ≤ sup_J\|p\| once \|Ω − λ\|\|J\| ≥ 2(n−1)π; sup_I\|p\| ≤ B sup_J\|p\| + (B+1)\|c\|; the cluster form needs ω\|J\| ≥ (2n−1)π + δ\|J\| | **VERIFIED in the corrected form**. "Costs nothing" is not said anywhere |
| Example 6.2 | B + 1 cannot be lowered (p = t + 0.04 e^{iΩ(t−1.4)}, Ω = 15π/2) | explicit computation in the paper; inequality certified in `check_constants.txt` |
| Corollary 6.3 | cluster plus one far outlier: ≤ 3(A(κ)r)^{n−2} | one-line consequence |
| Prop. H(a) | M_3(1 + h/2) ≥ 1 + (3/4)h^{2/3} > T_2(1+h) for 0 < h ≤ 0.0065 | **VERIFIED with the corrected range** (valid for h < 0.0065277, not for h ≤ 10⁻²); no credit to any role |
| Prop. H(b) | M_n(r) > T_{n−1}(2r−1) for every n ≥ 3 and 1 < r < 1 + 0.08(n−1)^{−6} | **VERIFIED** |
| §7.2, Tables 1–2 | certified examples: n = 3 (r = 1.015, 1.025, 1.05, 1.06), n = 4 (r = 1.015, 1.05), n = 5 (r = 1.005, 1.025); ratio to the polynomial value up to 1.1348 | computer-assisted. Ball arithmetic with exact decimal inputs; method described in §7.2 |
| §8 | Question 8.1 (A_∞ = 4?), 8.2 (one outlier at intermediate distance, "Lemma O"), 8.3 (Remez inequality for the class 𝒵_m(Λ), "Lemma Z"), 8.4 (threshold r_*) | open. No claims; only trivial implications are stated |
| Appendix A | 4e from the second form of [Na2, (1.2)]; A_n ≤ 2e n^{1/(n−1)} (hence A_∞ ≤ 2e) from the first form; Satz VII (exponent n), quoted via [Ge, p. 1], gives (2er)^n | derivations in the paper (the citation fix requested by the blind reconstruction) |

Novelty is stated as "new as far as we can tell" for Theorems A, A′, B and Proposition H. Proposition 1.1 and Proposition 6.1
are called elementary.

## Code (`code/`)
| script | role | output |
|---|---|---|
| `certify_counterexamples.py` | **rigorous**: the 8 examples of Table 1. Arb ball arithmetic (python-flint 0.9.0, 128 bits); sup_J by cells plus a Lipschitz cushion of ≤ 10⁻⁴; T_{n−1}(x_0) exact | `certify_counterexamples.txt` ("All certified ratios exceed 1: True") |
| `check_constants.py` | **rigorous**: every numerical constant in §§4, 6, 7 (6.32, 2.25, 5.431, A(0.105) < 4e, 5.681, 0.0526, h_1, 0.1415, 1.0101, 0.409, Example 6.2) | `check_constants.txt` ("All certified: True") |
| `check_prop_H.py` | sanity check (not needed for the analytic proof): sup_J\|p_h\| ≤ 1 for h ∈ {0.0065, 0.003, 0.001}; the inequality in Prop. H(b) for m = 2..60 | `check_prop_H.txt` |
| `check_theorem_B.py` | floating-point illustration (mpmath 1.3.0, 60 digits): T − S ≈ γ_nσ², lower bound, σ⁴ coefficient, n = 3, 4, 5 | `check_theorem_B.txt` |
| `find_examples.py` | floating-point second-order cone search that produced the coefficients; plays no role in the verification | `find_examples.txt` |

On 2026-12-06 the first four scripts were re-run and reproduced their stored outputs byte for byte. Afterwards one heading in
`check_constants.py` was renamed to the paper's numbering ("Example 6.2"), and `check_constants.txt` was regenerated. The search
script was not re-run.

## Points for the paper audits / unresolved
- Remark 5.1 (O(σ⁴) remainder): the evenness and real-analyticity argument was written by the paper writer.
- Theorem B, Steps 2–5, are condensed (Grönwall on the convex set U; the lower-bound estimate near the nodes).
- Lemma 2.3(b) repeats the argument of [Na2, proof of Lemma 1.3]; the bound π(n−1) is taken from that proof.
- Appendix A: Satz VII is quoted via Geijsel (Report ZW 1968-013, p. 1). The page numbers in Turán's 1953 book were not checked, nor
  whether (A.1) appears there in this form; the paper says so. The English edition [Tu2] is cited only as "see also".
- We did not find A_∞ ≤ 2e stated explicitly in the literature. The paper says so and derives it.
- Open: the main question (A_∞ = 4?) and Questions 8.2–8.4. The constant ε_0(n,r) in Theorem B(b) is not explicit.

## Audits
- 2026-12-06 14:07 PT: paper audit 1 (bc-5896408b…) and paper audit 2 (bc-151ea5d2…) launched; both asked to check the writer's new O(σ⁴) proof
  (Remark 5.1) and Proposition H's certification.
- 2026-12-06 14:51 PT: paper audit 2: PASS WITH MINOR REVISIONS (all results reproduce). Required: add the Makai–de Bruijn sharp power-sum constant
  (reported in [Ge]): A_n < 2e for all n and A_3 = 2√2 — fix the 'best known bounds' statements (l. 100, 130, 324, 328, 582) and Appendix A; quote
  Satz VII with m ≥ −1 (l. 629). For the revision: re-examine the novelty claims for small n (A_2 = 2) in the light of Makai–de Bruijn.
- 2026-12-06 14:59 PT: paper audit 1: PASS WITH MINOR REVISIONS (R1: credit Dancs 1958 and Makai/de Bruijn 1959–60 — classical range 4 ≤ A_∞ ≤ 2e;
  R2: the classical sharp constant gives e(4r)^{n−1} for |I| ≤ 2|J|, so only ratios above 2 are open; R3: cite arXiv:2607.10501). Writer resumed with
  both lists, including a re-examination of the novelty of n = 2.
