Curated by Paata Ivanisvili

# AUDIT: target `union-two-spectra-popular` (problem N132; Theorems X, W, Z; 29 and 30 December 2026, PT)

**Subject.** Nazarov (1993, Section 3.4) asks whether the constant C(E,Λ) in Zygmund's inequality can be bounded in terms of μ(E) if Λ = A∪B and R(A), R(B) ≤ R. Known before: yes for μ(E) > 1/2 and for several classes of pairs. Here: bounds for all E of positive measure under hypotheses on the pairs (a,b) with popular differences a−b.

## Verdict (30 December 2026, 00:30 PT): VERIFIED (hostile audit and blind reconstruction passed)
The question itself stays **open for general pairs and μ(E) ≤ 1/2**; the status of N132 stays **partial** (reasons at the end).

| Claim (names of the text) | Hostile audit A | Blind reconstruction A (level 1) | Paper | Sheet |
|---|---|---|---|---|
| Theorem X: popular pairs thin on one side for each of J pieces | VALID | PROVED (Sections 1, 3, 4) | Corollary 1.3 | (xxi)(a) |
| X, special case: clusters with at most J blocks | VALID | PROVED | Corollary 1.4 | (xxi)(b) |
| Theorem W: potentials p, q | VALID | PROVED (Sections 1, 2) | Theorem 1.6 | (xxii) |
| W, special case: chains of blocks | VALID | PROVED | Corollary 1.7 | (xxii) |
| Theorem Z(a): energy condition on both sides, ε₀(R,m) | VALID | PROVED (Sections 1, 5, 6) | Theorem 1.2(a) | (xx)(a) |
| Theorem Z(b): one side of 0, at most D₀ dyadic intervals | VALID | PROVED (Sections 1, 5, 7, 8) | Theorem 1.2(b) | (xx)(b) |
| Theorem Z(c): J pieces | VALID | PROVED (Sections 1, 5, 7, 8) | Theorem 1.2(c) | (xx)(c) |

The blind reader changed no statement. The two proofs are different: the text works with the averaged matrix ρ and Jensen's inequality, the blind reader with cross compressions, outer functions with prescribed zero coefficients, and singular values. The proof of the main lemma (Lemma 3.2 of the paper) is the blind reader's Proposition 5.1 in another form.

## Files
| File | md5 | Content |
|---|---|---|
| `text_theorems_XWZ.md` | d6a5e069fdca520859d32d2fce4aed82 | audited text (in the exchange folder: `older_texts/n132_sidon_text.md`; it has nothing to do with Sidon sets of harmonic analysis, so the name is changed) |
| `audit_hostile_A.md` | d0697c5ab86d71192216b68679e5003c | hostile audit, 29 December 2026, 23:08–23:26 PT |
| `blind_statements_A.md` | 7833c4213743fdc0e31917303df93b2b | statements given to the blind reader |
| `blind_reconstruction_A.md` | 80854fbb65e83a60b9ff74b79485445a | blind reconstruction, level 1, 29 December 2026, 23:08–23:50 PT |
| `checks/integrator_checks.py` | 7775d9df18c3a03b598e0d71c6d6fe43 | finite checks of the integrator (Proposition 7.2(a), potentials of chains, Lemma 3.1, one inequality) |
| `INTEGRATION.md` | – | plan, text for `problems.yaml` and the records |

## Points of the hostile audit and where they were carried out
The files of the target are left as they were audited; the corrections are in the paper and on the sheet.

| Point | Carried out |
|---|---|
| 1: "for 𝒫 = ∅ X is Theorem 1(a) of T3" is false for D ≥ 1 | paper, Proposition 7.1(c): the theorem on few dyadic intervals is derived from Theorem 1.2(c), not from Corollary 1.3; sheet: "(xx)(c) contains (iii), (xvi) …" |
| 2: number of intervals and constants for J pieces | paper, Proposition 7.1(c): 2J pieces, D₀ = JD, ε(K) = 0 for K > JR |
| 3: ν_r ≤ M+4 in the example "W not contained in Z" (Section 8 of the text) | the example is not in the paper; the sheet mentions it with a reference to the text and to the correction |
| 4: Section 9, number 1 (g is only approximately −1/2) | not used |
| 5: R, Q ≥ 1; wording of (Z1), (Z3) | paper: R, K, Q ∈ ℕ in all statements; (Z1)–(Z3) not used |
| 6: remarks on (S), Theorem V, "Example over F_q"; file name | not used; file renamed |
| 7: the pairs of (x) are already a case of the theorem on few scales | no claim of novelty for them; the example in the paper is that of Section 7 of the audit |
| Section 7, own remark: (iii) and two translates in (ii) are themselves cases of (xvi) | paper, after the proof of Proposition 7.1, with the pieces written out; sheet, "Relation to the earlier items" |

## Deviations of the paper from the audited text
1. **Theorem X** (Corollary 1.3) is derived from Theorem Z(c) with ε(K′) = 4Q/K′ (consequence 1 of the text), not proved separately. Theorem U has no number of its own.
2. **Main lemma** (Lemma 3.2): blind reader's proof, in the dual form Σu_r q_r < σ, constants written in their order. The text's Key Lemma is a second proof.
3. **Localization**: the text's proof of Z(b), (c). The constants are chosen before n; no iterated limits.
4. **Theorem W**: the text's proof; the angles 2πk/L are finitely many, and an explicit L¹ bound replaces the limit L → ∞.
5. **Reduction and few dyadic intervals**: quoted from the final fourth paper (`paper/zygmund-union-few-scales`, Lemmas 2.1, 2.2, 4.2).
6. **Example** (Proposition 7.2): from Section 7 of the audit; "random numbers" are replaced by a counting argument with H = (LV²)⁴+1.
7. **Not in the paper:** (Z1)–(Z3), "Together", the remark on p sets, Sections 8 and 9 of the text.

## Statements that have not passed two independent proofs
Corollary 1.5 (few common differences), Corollary 1.8 (counterexamples), Proposition 7.1 (comparison): one proof (text), checked by the auditor and by the integrator. Proposition 7.2: from the audit; the generic choice and the constants in (c) were written by the integrator. Both paper auditors derived all of them again on 30 December 2026 (table in `paper/zygmund-union-popular-differences/STATUS.md`).

## Independence
Author of the text, hostile auditor A, blind reader A and integrator are four different readers. The integrator read all files completely and derived every step of the paper again. The text itself reports two earlier internal checks. All checks were made by automated readers. Two independent paper audits followed on 30 December 2026 (ACCEPT WITH FIXES, all fixes applied); the paper is final (version 1.1).

## Known and new
Known: the reduction to orthonormal functions that are small on E and the expansion step (Zygmund, Nazarov 1993); Jensen's inequality for semibounded spectra; the function g and the lemma on few dyadic intervals (fourth paper of the project). Mikheev (1975) and Hare (1988): C(E,A∪B) < ∞ for each single E, with constants that depend on E.
New as far as we can tell (search of the auditor, 29 December 2026, 23:20 PT): Theorems X, W, Z. New ideas: the weight of a difference and the main lemma with ε₀ independent of K; localization to one difference; change of gauge.

## Does this settle the printed question? No.
1. The question asks for a bound in terms of R and μ(E) for **all** pairs with R(A), R(B) ≤ R. Each of the new theorems has a further hypothesis on the pairs with popular differences.
2. The hypotheses can fail: there are pairs with R ≤ 1 and n = p(p−1) elements for which the sum in the energy condition is at least n²/9 for every fixed K and large p (fourth paper, Section 8: at least n²/8 with the r of small multiplicity included). For that example another theorem applies, because one set lies to the right of the other. For general pairs no theorem of the sheet applies.
3. Together with the sheet, what is left for μ(E) ≤ 1/2 are families of pairs with grids of all orders K, on both sides of 0 and at unboundedly many scales, that are not chains with popular differences only between neighbouring blocks and do not belong to the other classes of the sheet. No proof excludes such families, and no counterexample is known.
4. The smallest open case is unchanged: two B₂-sets (R = 1) and μ(E) ≤ 1/2.
