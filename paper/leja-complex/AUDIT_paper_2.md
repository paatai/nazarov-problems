STATUS: DRAFT (paper auditor 2). Duties 1, 2, 4, 5, 6, 7 done; duty 3 done except the web checks of [CT], [TT], [To], [Ra] (pending). Last saved 2026-12-07 21:05 UTC.

# Paper audit 2: `paper/leja-complex/main.tex` (md5 ec66bcd9bb0309b8a33145205486b6a7)

Author: Curated by Paata Ivanisvili. Role: paper auditor 2 of 2 (independent; `AUDIT_paper_1.md` not read).

Read: `targets/ROLES.md`; `main.tex` (all 700 lines), `main.pdf`, `STATUS.md`, `code/`; `targets/leja-complex/` (`NOTE.md`, `constructor_A.md`,
`audit_hostile.md`, `blind_reconstruction.md`, `blind_statements.md`, `AUDIT.md`); `data/src/P129/and.naz.21.1.tex`.
Third-party sources were downloaded to `/tmp/audit2/src` only: arXiv:2111.12974v1 (PDF and TeX), arXiv:2607.01836v2 (TeX and .bbl),
arXiv:1607.02006, arXiv:1503.01731, arXiv:1411.5527 (TeX), arXiv:2111.04607v1 (TeX and PDF), and arXiv metadata via the arXiv API.
Scratch: `/tmp/audit2/` (build copy, reruns). Nothing in the repository was changed except this file.

## Summary

The mathematics is correct as far as I checked, and I checked every proof line by line, with emphasis on §6 (Theorem C) and §7.
No statement exceeds the verified list in substance: the paper never claims polynomial growth for general regular compact
sets in the plane (the general case is Question 1.1 and Problem 9.1, and Proposition 7.2 is explicitly conditional on the separated
complex Key Lemma). The hostile fixes F1–F6 are all applied. Every use of Hauke's computer-assisted bound is labelled conditional.
One sentence uses Pouchol's unrefereed exponent without a conditional label (R2). The citations of Hauke's equations in
Remark 7.9 do not match arXiv:2111.12974v1, the version the bibliography fixes (R1). One bibliographic title is truncated (R3).
Build, PDF, metadata and hygiene pass. Numerics reproduce exactly.

## Duty 1: statements, proofs, fixes F1–F6, conditional labels

Checked line by line (all correct unless noted):

- §2. Lemma 2.1 (Bernstein–Walsh). Lemma 2.2 (R1) and Lemma 2.3 (R2): the argument of [AN, §3] uses no property of R; the
  case n′ = 0 is handled. Theorem 2.4 is [AN, Lemma 2] (checked against `data/src/P129`, lines 309–320: D ≥ Δ > 0, no separation
  required for x_q). Remark 2.5: γ_τ is used only in remarks; the arithmetic 1 + 2γ* = 2.2609 and 1 + 4γ* = 3.5218 is right.
  Lemma 2.6: Joukowski comparison, the ellipse distance ≥ a − 1 giving g_{[−1,1]}(w) ≤ √(2 dist(w,[−1,1])), |T(z) − T(x)| ≤ 3δ,
  the constant √(6δ)/sin(Θ/4), the extension to unions and to regularity. Lemma 2.7: r_0 = 1 by boundedness, the nearest point
  of E lies on ∂Ω, G_E(δ) ≤ 2^β C δ^β for δ ≤ 1/2.
- §3. Lemma 3.1 (Möbius covariance; c_i, e_i ≥ 0 with Σe_i = q − 1, log W), Lemma 3.2 (pole choice), the Cayley map
  φ_p(z) = i(p + z − 2c)/(p − z), the circle-to-line distortion −cot(θ/2), |A| = 2r.
- §4. Theorem A(i); Corollary 4.1; Theorem A(ii) including unions of arcs and the constant (d* ≥ 2r cos(Θ/2), diameter of the
  image ≤ 2r tan(Θ/2) after scaling, δ = r/n²). Remark 4.2 (wording, O1).
- §5. Lemma 5.1, all steps (Thales reformulation, reflection so that y_+ ≠ y_q, the arc of length θ_Δ/2, covering with
  ε = θ_Δ/8, sin(x/8) ≥ sin(x)/8). Proposition 5.2 (16rD/Δ² ≥ 8 for q ≥ 2; 32r²/Δ²; antipodal pole with
  2rD/(Δ√(4r² − D²)); (2D/Δ)^κ for D ≤ √3 r; crossing at s² = 256/65 giving √65). Remark 5.3 (q = 1 excluded). Theorem B(i)–(iv),
  including the small-n case of (iv). Remark 5.4 (lower Lipschitz constant 2r/π; γℓ/L). Remark 5.5 ((4/c)(r/Δ)^{1+s}).
- §6 (Theorem C). (i) x_k ∈ T for k ≥ 1 by the maximum principle, and (x_k)_{k≥1} is τ_a-Leja on T with τ_a = (1 − |a|)/(1 + |a|),
  from the Poisson bounds τ_a ≤ P_a ≤ 1/τ_a. (ii) ‖Q‖_T ≤ 1 + Λ′_{n−1}; |Q(a)| ≥ ‖Q‖_T^{1−1/τ_a} by the Poisson representation of
  log|Q| (the radial limit with |ρζ − x|² = (1 − ρ)² + ρ|ζ − x|² and dominated convergence is correct); the case n = 2.
  (iii) the exponent (1 + 2κ_a)/τ_a and the constant (1 + τ_a^{−1})(2c_a)^{1/τ_a}. Remark 6.1 (1) and (2) (O4).
- §7. Definition 7.1, Propositions 7.2–7.4 (packing q ≤ (1 + 2D/Δ)² ≤ 9(D/Δ)²; (A, C) ↦ (3A, 9^A C)). Proposition 7.5 (Sudler
  identity, including the empty composition for q = 1). Corollary 7.6 (independent brute force over the four switching sequences:
  I_1 = min(P_2, P_1²) = P_2(α) = 2.5183… > 2). Lemma 7.7 (each rule preserves the sum and raises the multiplicity vector
  lexicographically from the top index; terminal multisets are Zeckendorf). Proposition 7.8 (z(F_m − 1) = ⌊m/2⌋, checked for
  m = 1, …, 6; F_m ≤ φ^m; ρ^{−1/2} q^{log ρ/(2 log φ)}). Remark 7.9 (mathematical reading of Hauke correct; equation numbers wrong,
  R1). With ρ_H = 1.13 the exponent log ρ_H/(2 log φ) = 0.127 is right.

Verified list. No theorem, proposition, lemma or corollary claims polynomial growth for general regular K ⊂ C. Theorem B
covers regular subsets of circles (F6); Proposition 7.2 is conditional on CKL_sep; the abstract, §1 and §9 say the general case
is open.

Hostile fixes. F1: q ≥ 2 in Proposition 5.2 and Remark 5.3. F2: [CT, Theorem 1.7] and pp. 562–563 in Lemma 2.7. F3: [Po, Lemma 1.1]
and [Po, Remark 1.1] cited correctly (checked in the TeX source). F4: (3A, 9^A C) in Proposition 7.3. F5: the growth in
Remark 7.10 is called numerical evidence; the identity is proved. F6: Theorem B is stated for regular subsets of circles. All applied.

Conditional labels. Hauke: the introduction (line 152, "under a lower bound … implicit in a computer-assisted proof"),
Proposition 7.8 ("Assume (H)"), Remark 7.9 ("conditional on it") and §9 ("under (H)") are all labelled. Pouchol: Remark 2.5 and
the related-work paragraph are labelled; line 120, right after Theorem A, is not (R2).

## Duty 2: the 13 items beyond the verified list

| Item | Verdict |
|---|---|
| 1. Lemma 2.6, Steps 1–4, unions, regularity | Correct. |
| 2. Lemma 2.7, passage from [CT] to G_E(δ) ≤ 2^β C δ^β | Correct given [CT] as read in `audit_hostile.md` (web check of [CT] pending). |
| 3. Lemma 5.1 (V1), (V2) with Δ/8 | Correct. |
| 4. Proposition 5.2 constants, including 65^{1/4} in Theorem B(i) and Proposition 7.4 | Correct. |
| 5. Theorem A(ii) for unions of arcs with the explicit constant | Correct. |
| 6. Theorem B(ii)–(iv) constants, small-n case of (iv) | Correct. |
| 7. Theorem C(ii) exponent 1/τ_a; constant in C(iii) | Correct. |
| 8. Remark 6.1 (1), (2) | Correct (O4 optional). |
| 9. Corollary 7.6 | Correct (independent brute force). |
| 10. Lemma 7.7; explicit bound in Proposition 7.8 | Correct. |
| 11. Remark 7.9, reading of Hauke | Mathematics correct; equation numbers do not match arXiv v1 (R1). STATUS item 11 has the same error. |
| 12. Remarks 5.4, 5.5 | Correct. |
| 13. Remark 2.5 arithmetic | Correct; labelled conditional there (but see R2 for line 120). |

Detail for item 11. In the arXiv v1 PDF of [Ha] (37 pages; there is no later version and no journal reference on arXiv), the
decomposition P_N(φ) = P_{F_n}(φ) ∏ P_{F_{n_i}}(φ, ε_i) is an unnumbered display in §2.2, the formula for ε_i is (19), and the
bounds ε_i < 0.3 and ε_i > −0.19 are (20) and (21). Pseudo-concavity is (28), the minorant P_β is (29) (P*_β is (30)), and the
parameters are fixed by Corollary 5(i). Section 3 proves (31), (32), (33); the evaluation min{P(−0.19), P(0.3)} ≈ 1.13 is in the
proof of (32), and §3 states "We verify (31) – (33) for all n ⩽ 7 and hence, N < F_8 = 21, by explicit computations, so we will
assume throughout the rest of this section that n ⩾ 8, N ⩾ 22." Equations (46)–(54) belong to §4 (the case b = 5). Theorem 2(ii),
equation (7), is min_{N≥1} P_N(β) = P_1(β) for 1 ≤ b ≤ 5, so [Ha, Theorem 2(ii)] is correct. The shifted factors have indices
n_i ≥ 2, so they are P_{q_k}(φ, ε) with k ≥ 1, the range for which [Ha, §2.3] gives P_{q_k}(β, ε) ≥ min{P_β(a), P_β(b)}. So the
paper's argument holds, but "(28)–(32)", "(49)" and "proof of (54)" point to the wrong equations of v1.

## Duty 3: citations and bibliographic data

Checked against sources:
- [AN]: the quote is on printed page 5 of the arXiv v1 PDF, inside Section 2 "Main results" (pp. 4–5); Theorem 2, Lemma 1, Lemma 2,
  the universal bound τ^{−1}(2/τ)^{q−1} (stated in §3, proved in §5), the exponential example (§3), and [CT, pp. 562–563] cited in §2.
- [Po] (TeX, v2): title and author; Lemma 1.1 (q ≥ 2, constant 2τ^{−2}, exponent γ_τ = γ* + 2λ^{−1} ln(1/τ), γ* ≈ 0.6304);
  Remark 1.1 (log₂(3/2) ≈ 0.585); Theorem 1.1 (all τ ∈ (0,1], all τ-Leja sequences, every non-polar K ⊂ C, Widom factor);
  Theorem 1.2 (O(n^{1+γ_τ}) on finite unions of intervals when γ_τ < 1); the phrase "requires significantly new ideas" (line 1133).
  The environment numbering (Theorem 1.1, Lemma 1.1, Remark 1.1, Theorem 1.2) is right.
- [Ha]: title, author, v1; Theorem 2(ii), §§2.2, 2.3, 3 correct; equation numbers wrong (R1).
- [Ou] (TeX): title; Λ_{E_k} is the Lebesgue constant of the k points e_0, …, e_{k−1}, so "Λ_n ≤ n" (line 135) and "Λ_n ≤ 2n − 1"
  for a = 0 (line 146, from Theorem C(ii) with τ_a = 1) use the paper's convention correctly; 2^{−p_0/2} k; the summaries of [BCC]
  (structure), [CP] (O(k log k), Λ_{2^m−1} = 2^m − 1, conjecture Λ_k ≤ k), [Ch13] (2k) and [Ir] (π e^{3π}); all with e_0 ∈ T.
- [Ch15] (TeX): title as printed in the PDF; Λ_k ≤ 3√(k(2^{σ_1(k)} − 1)) (lines 609 and 1146 of the source).
- [Ir] (TeX): the constant π exp(3π) is right; the title in the bibliography is truncated (R3).
- Bibliographic data of [AN], [BCC], [CP], [Ch13], [Le], [Ou], [TT], [To] agree with the independently compiled bibliography of
  [Po]; [BP], [CP], [CT], [TT] agree with the bibliography of [AN].
- Pending: [CT] Theorem 1.7 and pp. 562–563, [TT] scope, [To] scope (τ-Leja), [Ra] Chapters 2–5 and §4.2.

## Duty 4: novelty

The only novelty claims are in §1 ("Novelty" paragraph): "As far as we can tell, …" and "as far as we can tell, the polynomial
bounds of Theorems A–C … are new", plus "we have not found its use for the quotient I_τ in the literature". This matches
`audit_hostile.md` §4 (items (i)–(iv): new as far as we can tell; subexponential growth known; the Möbius identity classical).
The a = 0 case is correctly presented as a reduction to known results (line 146). No other "first", "new" or "novel" claims.

## Duty 5: numerics

Reran copies of `code/checks.py` (2.1 s) and `code/lebesgue_table.py` (7.1 s) in `/tmp/audit2/code`; both outputs are identical
to `code/checks.txt` and `code/lebesgue_table.txt`. All 14 rows of Table 1 match. Remark 7.10: log I_1 = 4.021, 6.247, 8.004, 8.882
at q − 1 = 88, 986, 6764, 17710; ratios 0.8958–0.9080 ⊂ [0.89, 0.91]; Zeckendorf compositions optimal in all cases;
min_{N≤10⁵} P_N^{1/z(N)} = P_1. §8: |Q(a)| ∈ [0.700, 7.549] (paper: between 0.7 and 7.6); identity (3.1) max log-error
5.36·10^{−13}; antipodal transfer gap 2.2·10^{−16}. The finite check of (H) for N ≤ 21 in 50 digits gives P_1(α) = 1.8640… as the
minimum, as stated. Nit: the docstring of `code/checks.py` says "about 15 s"; it runs in about 2 s (O6).

## Duty 6: build, PDF, metadata, hygiene

- Three pdflatex passes on a scratch copy (`/tmp/audit2/build`): no warnings, no undefined references or citations, no overfull
  or underfull boxes; 15 pages.
- The committed `main.pdf` matches the source: the extracted text of the scratch build is identical to that of the committed PDF;
  only CreationDate/ModDate and the trailer /ID differ.
- Metadata: Author "Curated by Paata Ivanisvili"; Creator and Producer empty.
- Author line: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`.
- The required acknowledgment sentence (the one specified in the task) is line 647, the last line before
  `\begin{thebibliography}`; it is the only line of the source or of the PDF text that contains a company, lab, product or agent
  name (checked by searching `main.tex` and the text of `main.pdf`).

## Duty 7: writing

The paper is precise and plain. Conditional results are stated as conditional (except R2). Small wording points: O1–O5.

## Required changes (draft)

R1, R2, R3: see the final section (to be finalized after the pending checks).
