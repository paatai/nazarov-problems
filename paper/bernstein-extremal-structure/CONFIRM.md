Curated by Paata Ivanisvili

# CONFIRM: `paper/bernstein-extremal-structure/` (problem N155)

Independent reading of the merged version, Monday 21 December 2026, 17:30–17:50 PT. I did not write, audit or merge the paper.
File read: `main.tex`, md5 `21f017d89147498db1ba82a7636f3c3d` (the same at the start and at the end). Statement and formula numbers are those of the compiled paper.

## Verdict: CONFIRMED

No statement and no proof is wrong, nothing in the paper is stronger than what was verified, all fixes of both paper audits are in the text, and none of them
damaged anything. No correction of `main.tex` is needed, so there is no `corrections.diff`.

## 1. Demanded fixes

"Verbatim": the text demanded by the audit occurs exactly once in `main.tex`, and the old text no longer occurs. The difference between draft 1 (md5 `c45c6a73…`) and the
final file consists of the places below and of one word in Remark 9.3 ("written" for "printed", line 799, correct). Both files `fixes.diff` were applied to draft 1 and compared with
the final file word by word; they demand nothing beyond the texts of the audits.

| Fix | Place (line of `main.tex`) | In the final text | Correct in its context, nothing damaged |
|---|---|---|---|
| Audit 1, M1 ([·] and E) | §1.1 (49), §1.2 (68) | [p/2] as in m1; "(here E is the error, that is, E = μ(p))" | yes. [p/2] is defined in §1.1, before the quoted formula and before (1.7); the sentence before the display reads well |
| Audit 1, M2 (the constant L) | §1.2 (93) | verbatim | yes. Theorem 1.4 shows that without v → π neither L nor the map is determined |
| Audit 1, M3 (arcsin) | §4 (438) | verbatim | yes. (3.4) extends by h(z̄) = h(z), as in the proof of Lemma 3.3 |
| Audit 1, M4 (recent preprint) | §1.4 (224), references (867) | present, in own words ("minimizers of ∫\|f\|^q") | yes; agrees with the abstract and the introduction of the preprint |
| Audit 1, M5 (version of Lubinsky 2007) | §1.4 (222), references (859) | verbatim, both places | yes; the information now stands once |
| Audit 1, M6 (pointer) | §1.4 (222) | verbatim | yes: (1.11) for F is (2.8) in Lemma 2.3, with the sign (−1)^{j+[p/2]+1} |
| Audit 1, M7 (F_1 real) | after Theorem 1.8 (219) | verbatim | yes; agrees with Remark 9.3 |
| Audit 1, M8 (question 3) | §10.3 (826) | without the numerical clause: "does not decide whether there are solutions with v → 0 and ψ(z) = z + β + o(1) …, β ≠ 0" | yes. Steps 1–3 of Proposition 7.1 give ψ_1 − ψ_2 = az/Λ, and for v → 0 nothing there forces a = 0. It agrees with "We do not know …" on the sheet |
| Audit 2, m1 | §1.1 (49) | verbatim | yes |
| Audit 2, m2 (L¹, L²) | §1.1 (65) | verbatim | yes |
| Audit 2, m3 (p = 1, a > 0) | §1.4 (224) | verbatim | yes; the next sentence now names the paper whose proof is meant |
| Audit 2, m4 (three replacements) | §1.4 (224), references (847, 849) | verbatim | yes; Theorem 3 is the statement meant, and the new entry is cited |
| Audit 2, m5 | §1.4 (222) | in the wording of M5 | yes |
| Audit 2, m6 | after Theorem 1.7 (209) | verbatim | yes: Theorem 1.8 is the next theorem and says this |
| Audit 2, m7 (delete Remark 3.4) | §3 | deleted, with its label | yes. It was the last numbered item of Section 3 and was not cited; no number changed |
| Audit 2, m8 (Remark 9.3) | §9.9 (789) | verbatim | yes. By (1.7) the derivative of \|x\|^p − F is a multiple of sin φ_0 · φ_0', and φ_0' is decreasing by Theorem 1.6; F − F_1 has type at most 1 and is bounded on ℝ |

## 2. Statements

Compared with `targets/bernstein-extremal-structure/` (`AUDIT.md`, `constructor_A.md` = C, `blind_reconstruction_A.md` = B, `audit_hostile_A.md`) and with the sheet of N155.

| Paper | Verified as | Result |
|---|---|---|
| Theorem 1.2 | C, Theorem 1; u(x) > x: C, Corollary 6; B2, B3 | same; the range of p, the strict inequalities and the open and closed half-planes agree |
| Theorem 1.3 | C, Theorem 2; B4 | same: neither symmetry nor univalence is assumed |
| Theorem 1.4, (1.9) | C, Theorem 3; B5 | the paper has only ψ(iy)/(iy) → 1 in the definition of a solution, C has ψ(z)/z → 1 in the closed half-plane. The stronger form is the remark at the end of B, §6; it is listed in `STATUS.md`, both paper audits found it correct, and so do I (Proposition 7.1(a) uses only the radial normalization) |
| Proposition 1.5 | C, Theorem 4; B6 | same |
| Theorem 1.6 | C, Corollary 6; B8 | same |
| Theorem 1.7 | C, Corollary 5; B7 | same; y_j lies in the open interval |
| Theorem 1.8 | C, Proposition 9.3; B7 | same; credited to Akhiezer as the hostile audit demands |

The abstract and the introduction claim nothing beyond these statements. The abstract says that the printed right-hand side is correct only for p = 1, as on the sheet.

## 3. Proofs

I read the whole proof of the main theorem (Sections 2–9) line by line and recomputed the formulas. I found no step that I cannot justify. The points that carry the proof:

- **Lemma 2.2.** (2.4): the metric |dw|/sin(Im w) of the strip and e^d ≤ 2 cosh d = 2 + |z−i|²/Im z are right. (c) needs only x ≠ 0, so p < 1 is covered.
- **Lemma 3.1.** (3.2) is right: the terms are jε_j for j ≤ r, then p/2, then −jε_j. Family I has V = m. In family II ω̃_m < 0 excludes V = m, so there is one pair of neighbours with equal signs or one zero term, and the change of sign lies in
  {r, …, m−1} because ω̃_r > 0 > ω̃_m.
- **Lemma 3.2.** The change of the argument is 2πm + 2(ℓ−m)π in both families; f(0) = 1 − c > 0, so the point 0 is harmless.
- **Lemma 3.3.** The boundary values are 0 on both sides of [1,∞) and in [0,π) on the imaginary axis; h is bounded near infinity because e^{−iΦ} = 2G − e^{iΦ}. The maximum principle with log|z+2| is correct.
- **Proposition 4.1.** The bound for P*_m is uniform near the imaginary axis (mean values over discs); λ > 0 because z^p has no even entire extension; φ(0) = 0 is proved. The boundary equation has the constant λ/|s|.
- **Lemmas 5.1–5.3.** The lower bound for S(R) from the rays and the sign of the tail give v → 0 or v → π. The expansion of 1/(t−z) and the bound for J up to the real axis are right.
- **Proposition 6.1.** (6.2)–(6.4) recomputed; W ≥ p comes from the term j = 0 with σf_0 = λ.
- **Proposition 7.1.** The coefficient of index k in (z²−R²)²T is a_{k−4} − 2R²a_{k−2} + R⁴a_k; this gives a_k = 0 for k ≥ 3 and for k ≤ −3. The kernel in (7.2) and its sign near 0 and near infinity are right. Step 4: (a) Λ(iy) and D(iy) are purely imaginary, so
  T(iy) = iay is real; (b) |Λ(iy)| ≤ Cy^{−1+η}.
- **Lemma 8.2, Proposition 8.3.** The coefficient of log k is 2 − (2a+1) = 1 − 2a > 0. Complex-valued competitors are treated correctly.
- **Section 9.** No circularity: Proposition 9.2 uses neither Theorem 1.3 nor the results of Bernstein and Lubinsky. In §9.5 the alternative "j_0(m) → ∞ or constant" is exhaustive after passing to a subsequence, and the first case is excluded by Theorem 1.3.
  In §9.3 the signs of Im(1/ψ_0'(x_1)) and of the logarithm are right. In §9.7 the formulas for q, q', q'' and (1.10) are right.
- Remarks 9.3 and 10.1 were recomputed and are right.

No proof uses a computation. As evidence only: (i) an own test with 40 digits for p = 1/2, 1, 3, 4.6 and m = 5, both families, confirms the signs in Lemma 3.1(iii), ε_0 = M and (3.4); (ii) the programs in `code_audit2/` for Section 10.2 and Figure 1 were rerun on a copy
with the final `main.tex`: all digits printed in Section 10.2 agree, and the plotted points lie within 0.012 of the computed curves.

## 4. Open problems and credit

- The three questions in Section 10.3 are proved neither in the paper nor on the sheet. Question 2: the paper and the sheet both have u' > 0 only where v ≥ π/2. Question 3: the sheet says the same.
- The credits agree with the sheet: Bernstein for μ(p) = A(p); Lubinsky for the uniqueness, the convergence and the alternation conditions; Akhiezer for the sufficient condition; the method for a > 0 to the authors of the conjecture. The strongest wording for novelty is "As far as we know".
- Sources opened (third-party texts in a temporary folder): the 2009 paper of the four authors (arXiv version: Conjecture 7.1, (5.3), (7.1)–(7.7), Theorem 5.1, Remark 5.2 and all quotations agree), Peherstorfer–Yuditskii (Theorem 7.1), Eremenko–Yuditskii 2007 (Theorem 3), the author's version of
  Lubinsky 2007 (Theorem 1.2, Remarks (a) and (b), the sentence after Theorem 3.2), and the preprint of M4. The quotations are exact, and Remark (a) does have e^{2y}.

## 5. Form

Author line and disclosure sentence as prescribed (the sentence occurs once, line 830); no other name of the excluded kind and no e-mail address. A copy compiled in three passes: 0 errors, 0 warnings, 0 undefined references, 0 overfull boxes, 18 pages, 14 references,
all cited. The text of the new PDF is identical with that of `main.pdf`. All md5 values in `STATUS.md` agree with the files.

## 6. Anything else

Nothing that needs a change.
