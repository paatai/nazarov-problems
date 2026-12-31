Curated by Paata Ivanisvili

**31 December 2026, 08:07 PT: note on a later result; the paper stays FINAL.** The main question of this paper, whether A_∞ = 4, is answered: yes (`paper/turan-exact-l2`, Theorem 1.3 and Corollary 1.4(b); sheet N129). This also answers Question 8.2 and the question on a fixed ratio r that follows Question 8.1. The abstract, Section 1 and the beginning of Section 8 now say so; one reference added. No theorem, no proof and no number changed, and the version number and the date on the first page stay. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, last section. 16 pages. `main.tex` md5 `d929f2758d69ff518e79e930b5eab920` (before: `9b0484d97b9c3f9f556adbac3721a044`), `main.pdf` md5 `668363a06adba629e69664d63b49e257` (before: `cff74cfa95dc53c7f36268048bafd736`). Build: three runs of pdflatex; no errors, no undefined references, no overfull boxes.

## Version 1.1 (00:57 PT, 22 December 2026): earlier bounds for ratios close to 1 are credited; the paper stays FINAL

For ratios r = |I|/|J| close to 1 the paper named only the bound of a preprint of 2026 (R. Zhang). Bounds of this kind are older: G. Halász (1983), Theorem 1, M_n(r) <= 30 n^2 exp(6n sqrt(r-1)) for r <= 2, with the question whether the Chebyshev polynomials furnish the best constant (p. 259), and L. Lorch and D. Russell (1988), Corollary 2.1, with 3.3 in place of 6. The subsection on related work and the remark after the main question of the last section now say so; the best known growth rate for arbitrary real frequencies is given accordingly.
No theorem and no proof changed. The only changed formula is the best known bound in the remark on a fixed ratio, which became smaller. The acknowledgment is the sentence prescribed for new versions, and the version line is printed on the first page. **The new sentences were not read by the paper auditors.** Exact old and new text: `REVISIONS.md`, section "Version 1.1".
Checked: Halász's statement and question in the publisher's version (pp. 259 and 260; his proof was not accessible); the paper of Lorch and Russell was read in full; that the rates of Halász, of Lorch and Russell and of Zhang exceed rho(r), and the range r < 1.1, numerically.
16 pages. `main.tex` md5 `9b0484d97b9c3f9f556adbac3721a044`, `main.pdf` md5 `cff74cfa95dc53c7f36268048bafd736`. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
Version 1, the text before: `main.tex` md5 `5c157f8255e7b675615f286011f1ce01`, `main.pdf` md5 `761281754298b79ebd2b659736cf06ac`; its record follows. The paper stays FINAL.

# turan-constant (P004-Q5, problem N129): paper status

**Title.** On the sharp constant in Turán's lemma for exponential sums
**Author.** Curated by Paata Ivanisvili (no affiliation, address or e-mail).
**Files.** `main.tex` (726 lines), `main.pdf` (**16 pages**, amsart, 525 KB), `code/` (five scripts, each with its output as `.txt`;
every file < 7 KB), `REVISIONS.md` (every change made in response to the two paper audits).
**Build.** pdflatex run twice from an empty directory after the last edit; `bookmark` is loaded, so a fresh build needs only two
passes. The log has no errors, warnings, overfull or underfull boxes, or undefined references. `pdfinfo`: Title as above, Author
"Curated by Paata Ivanisvili", empty Creator and Producer. Auxiliary files and `__pycache__` removed. The required acknowledgment
line is the last line before the bibliography. The paper names no company, lab or software agent anywhere else. A scan of every
file in this folder for company, lab and product names found nothing else.
**Status.** Draft complete (2026-12-06 14:05 PT). Both paper audits: PASS WITH MINOR REVISIONS.
(History; confirmed later, see the end of this file) **Revisions applied (2026-12-06 15:24 PT), awaiting confirmation by both auditors.** See `REVISIONS.md`.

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

**Answer.** The question remains open in general (is A_∞ = 4?).

What is classical. The sharp constant in Turán's first main theorem (Makai 1959, de Bruijn 1960; Dancs 1958 had the exponent
n − 1), quoted via [Ge, p. 1], gives the following through the discretization of Appendix A:
- A_n ≤ 2^{n/(n−1)}(n−1)/((n−1)!)^{1/(n−1)} < 2e for every n, so the range is 4 ≤ A_∞ ≤ 2e;
- A_3 = 2√2, with M_3(1 + k/2) = T_2(k+1);
- sup_I|p| ≤ e(4r)^{n−1} sup_J|p| for r = |I|/|J| ≤ 2.

So A_∞ = 4 is open only for ratios r > 2. The paper now states all this and credits it (§1.2, Appendix A).

What is new.
- Asymptotic constant 4 in the polynomial-like regime Λ|I| = o(n), new for r > 2.
- The sharp fixed-ratio rate ρ(r) in that regime, new for every r > 1. The classical rate 2r^r/(r−1)^{r−1} and the rate
  ρ(r)^4 from Zhang (arXiv:2607.10501) are larger.
- T_{n−1}(2r−1) is exact near the polynomial limit (Theorem B), but it is not the sharp constant for any n ≥ 3.

**n = 2.** The classical result gives M_2(r) ≤ 2⌈r⌉ − 1, and hence M_2(r) = 2r − 1 at integer r only. It gives just A_2 ≤ 3.
Proposition 1.1 (all r, every gap, A_2 = 2) does not follow from it. It is elementary, and the paper credits the agreement at
integer r.

## Results (paper numbering; status from `targets/turan-constant/AUDIT.md`)
| paper | statement | status |
|---|---|---|
| Prop. 1.1 | n = 2: exact ratio g_r(Λ\|J\|/4) for every gap Λ; M_2(r) = 2r − 1, approached only as Λ\|J\| → 0; A_2 = 2 | TC1: **VERIFIED (hostile + blind)**. At integer r, M_2(r) = 2r − 1 also follows from Makai–de Bruijn (credited in §1.4); the rest does not |
| (1.4), (1.5), App. A | classical consequences of the Makai–de Bruijn factor: A_n ≤ c_n < 2e, A_3 = 2√2, M_3(1+k/2) = T_2(k+1), e(4r)^{n−1} for r ≤ 2, limsup_n M_n(r)^{1/(n−1)} ≤ 2r^r/(r−1)^{r−1} > ρ(r) | derivations written in the paper from the auditors' texts (audit 1 R1/R2, audit 2 R1, O3); credited as classical |
| Theorem A | sup_I\|p\| ≤ (4r)^{n−1} exp{6.4θ(n−1) + Λ\|I\|(2.3 + (2/π) log(1 + 1/(4θ)))} sup_J\|p\|, θ ∈ (0, 1/2]; Remark 4.3 covers θ ∈ (1/2, 1] by Turán's lemma | **VERIFIED (hostile + blind)**; the Turán remark is the fix requested by the blind reconstruction |
| Corollary A1 | A(κ) = 4 exp{κ(8.7 + (2/π) log(1 + 1/(4κ)))}, all n and r, Λ\|I\| ≤ κ(n−1), κ ≤ 1/2; lim_{κ→0} A_∞(κ) = 4, sharp | **VERIFIED (hostile + blind)** |
| Remark 4.2 | A(κ) < 4e for κ ≤ 0.105 and A(κ) < 2e for κ ≤ 0.0303; constant 5.431 < 2e when Λ\|I\| ≤ 0.057(n−1) (θ = 0.00555), which improves A_∞ ≤ 2e, and improves the classical A_n ≤ c_n only for n ≥ 4308 | arithmetic certified in `check_constants.txt` |
| Theorem A′ | lim_{κ→0} limsup_n M_n(r;κ)^{1/(n−1)} = ρ(r) = 2r − 1 + 2√(r² − r) | **VERIFIED (hostile + blind)** |
| Theorem B(a) | V(λ;x) = T_{n−1}(x) − γ_n(x)σ² + O(σ³), γ_n(x) = x(x²−1)U_{n−2}(x)/(2n(n+1)), stated and proved with O(σ³) | **VERIFIED** (hostile; blind check 2) |
| Remark 5.1 | the remainder is O(σ⁴): w_j(−λ;x) = conj(w_j(λ;x)), so S is even and real-analytic | proof written by the paper writer (blind check 2 observed O(σ⁴) numerically): **check in paper audits** |
| Theorem B(b) | sup_I\|p\| ≤ T_{n−1}(2r−1) sup_J\|p\| if σ(λ′)\|J\| ≤ ε_0(n,r), where λ′ are the active frequencies | **VERIFIED** (fix F2 applied); ε_0 not explicit |
| Prop. 6.1 | \|c\| ≤ sup_J\|p\| once \|Ω − λ\|\|J\| ≥ 2(n−1)π; sup_I\|p\| ≤ B sup_J\|p\| + (B+1)\|c\|; the cluster form needs ω\|J\| ≥ 2(n−1)π + δ\|J\| (weakened from (2n−1)π + δ\|J\| as both audits suggested; immediate from the main hypothesis) | **VERIFIED in the corrected form**. "Costs nothing" is not said anywhere |
| Example 6.2 | B + 1 cannot be lowered (p = t + 0.04 e^{iΩ(t−1.4)}, Ω = 15π/2) | explicit computation in the paper; inequality certified in `check_constants.txt` |
| Corollary 6.3 | cluster plus one far outlier: ≤ 3(A(κ)r)^{n−2} | one-line consequence |
| Prop. H(a) | M_3(1 + h/2) ≥ 1 + (3/4)h^{2/3} > T_2(1+h) for 0 < h ≤ 0.0065 | **VERIFIED with the corrected range** (valid for h < 0.0065277, not for h ≤ 10⁻²); no credit to any role |
| Prop. H(b) | M_n(r) > T_{n−1}(2r−1) for every n ≥ 3 and 1 < r < 1 + 0.08(n−1)^{−6} | **VERIFIED** |
| §7.2, Tables 1–2 | 10 certified examples: n = 3 (r = 1.015, 1.025 hand-made, 1.025 optimized, 1.05, 1.06), n = 4 (r = 1.015, 1.025, 1.05), n = 5 (r = 1.005, 1.025); ratio to the polynomial value up to 1.1348; the two r = 1.025 optimized examples (1.0359, 1.0801) were added in the revision (audit 2 O5) | computer-assisted. Ball arithmetic with exact decimal inputs; method described in §7.2 |
| §8 | Question 8.1 (A_∞ = 4?; only r > 2 open), 8.2 (one outlier at intermediate distance, "Lemma O"; only r > 2 open), 8.3 (Remez inequality for the class 𝒵_m(Λ), "Lemma Z"), 8.4 (threshold r_*); sharpened fixed-ratio question limsup_n M_n(r)^{1/(n−1)} = ρ(r)? | open. No claims; only trivial implications are stated |
| Appendix A | Nazarov's form (A.1) (4e and 2e n^{1/(n−1)}); Satz VII (m ≥ −1, exponent n) and Dancs and Makai–de Bruijn, quoted via [Ge, p. 1] (checked on the scan); sharp factor ⇒ (A.3), c_n < 2e, n = 2 and n = 3, r ≤ 2, fixed r | derivations in the paper; constants certified in `check_constants.txt` |

Novelty is stated as "new as far as we can tell" for Theorems A, A′, B and Proposition H, with the qualification that for
|I| ≤ 2|J| the classical bound e(4r)^{n−1} is stronger than Theorem A for large n (new content: r > 2), while Theorem A′ is new for
every r > 1. Proposition 1.1 and Proposition 6.1 are called elementary.

## Code (`code/`)
| script | role | output |
|---|---|---|
| `certify_counterexamples.py` | **rigorous**: the 10 examples of Table 1. Arb ball arithmetic (python-flint 0.9.0, 128 bits); sup_J by cells plus a Lipschitz cushion of ≤ 10⁻⁴; T_{n−1}(x_0) exact | `certify_counterexamples.txt` ("All certified ratios exceed 1: True") |
| `check_constants.py` | **rigorous**: every numerical constant in §§4, 6, 7 (6.32, 2.25, 5.431, A(0.105) < 4e, 5.681, 0.0526, h_1, 0.1415, 1.0101, 0.409, Example 6.2) and the new ones in §1 and App. A (A(0.0303) < 2e; c_2 = c_3 = 4, c_10 < 4.69, c_100 < 5.30, c_n < 5.431 for 2 ≤ n ≤ 4307; 3 + 2√2 < 5.83; P_{m,2}, P_{m,3} identities) | `check_constants.txt` ("All certified: True") |
| `check_prop_H.py` | sanity check (not needed for the analytic proof): sup_J\|p_h\| ≤ 1 for h ∈ {0.0065, 0.003, 0.001}; the inequality in Prop. H(b) for m = 2..60 | `check_prop_H.txt` |
| `check_theorem_B.py` | floating-point illustration (mpmath 1.3.0, 60 digits): T − S ≈ γ_nσ², lower bound, σ⁴ coefficient, n = 3, 4, 5 | `check_theorem_B.txt` |
| `find_examples.py` | floating-point second-order cone search that produced the coefficients; plays no role in the verification | `find_examples.txt` |

On 2026-12-06 the first four scripts were re-run and reproduced their stored outputs byte for byte. Afterwards one heading in
`check_constants.py` was renamed to the paper's numbering ("Example 6.2"), and `check_constants.txt` was regenerated.
In the revision (15:24 PT) `find_examples.py` was re-run with two added cases (the seven old cases reproduced exactly);
`certify_counterexamples.py` and `check_constants.py` were extended and their outputs regenerated; both, and `check_prop_H.py`,
reproduce their stored outputs byte for byte.

## Points for the paper audits / unresolved
- Remark 5.1 (O(σ⁴) remainder): the evenness and real-analyticity argument was written by the paper writer.
- Theorem B, Steps 2–5, are condensed (Grönwall on the convex set U; the lower-bound estimate near the nodes).
- Lemma 2.3(b) repeats the argument of [Na2, proof of Lemma 1.3]; the bound π(n−1) is taken from that proof.
- Appendix A: Satz VII, Dancs and Makai–de Bruijn are quoted via Geijsel (Report ZW 1968-013, p. 1, checked on the scan). The three
  original papers are cited with data checked against their DOI records, but were not read. The page numbers in Turán's 1953 book
  were not checked, nor whether (A.1) appears there in this form; the paper says so. The English edition [Tu2] is cited only as
  "see also".
- A_∞ ≤ 2e and A_3 = 2√2 are classical (Dancs; Makai; de Bruijn), and so is e(4r)^{n−1} for r ≤ 2 through the discretization; the
  paper credits them. We did not find the consequences for (1.1) stated explicitly; the paper derives them in Appendix A.
- For confirmation by the auditors: the revisions listed in `REVISIONS.md`.
- Open: the main question (A_∞ = 4?, only ratios r > 2) and Questions 8.2–8.4. The constant ε_0(n,r) in Theorem B(b) is not
  explicit.

## Audits
- 2026-12-06 14:07 PT: paper audit 1 (bc-5896408b…) and paper audit 2 (bc-151ea5d2…) launched; both asked to check the writer's new O(σ⁴) proof
  (Remark 5.1) and Proposition H's certification.
- 2026-12-06 14:51 PT: paper audit 2: PASS WITH MINOR REVISIONS (all results reproduce). Required: add the Makai–de Bruijn sharp power-sum constant
  (reported in [Ge]): A_n < 2e for all n and A_3 = 2√2 — fix the 'best known bounds' statements (l. 100, 130, 324, 328, 582) and Appendix A; quote
  Satz VII with m ≥ −1 (l. 629). For the revision: re-examine the novelty claims for small n (A_2 = 2) in the light of Makai–de Bruijn.
- 2026-12-06 14:59 PT: paper audit 1: PASS WITH MINOR REVISIONS (R1: credit Dancs 1958 and Makai/de Bruijn 1959–60 — classical range 4 ≤ A_∞ ≤ 2e;
  R2: the classical sharp constant gives e(4r)^{n−1} for |I| ≤ 2|J|, so only ratios above 2 are open; R3: cite arXiv:2607.10501). Writer resumed with
  both lists, including a re-examination of the novelty of n = 2.
- 2026-12-06 15:24 PT: **revisions applied, awaiting confirmation by both auditors.** All required changes (audit 1 R1–R3, audit 2 R1–R2) and most
  optional ones are applied; each is recorded in `REVISIONS.md`. Conclusion on n = 2: Proposition 1.1 does not follow from the classical results,
  which give M_2(r) = 2r − 1 only at integer r and A_2 ≤ 3; this is credited in §1.4. 16 pages; clean two-pass build.
- 2026-12-06 15:26 PT: revisions applied (REVISIONS.md; 16 pp.): classical constants credited (4 ≤ A_∞ ≤ 2e, A_3 = 2√2); the bound e(4r)^{n−1} for
  r ≤ 2 proved in the paper; Theorem A new only for r > 2, Theorem A′ new for every r; n = 2 does not follow from the classical results (they give
  M_2(r) = 2r − 1 only at integer r). Confirmations requested from audit 1 (bc-5896408b…) and audit 2 (bc-151ea5d2…).
- 2026-12-06 15:37 PT: audit 1 re-review: **PASS** (new e(4r)^{n−1} proof checked; A_3 = 2√2 holds; novelty claims accurate incl. n = 2). Awaiting audit 2.
- 2026-12-06 15:44 PT: audit 2 re-review: **PASS** (the r ≤ 2 bound checked exactly to n = 400; n = 2 claim holds; new examples certify independently).
  **FINAL**: both paper audits PASS on the current version (16 pp.).
