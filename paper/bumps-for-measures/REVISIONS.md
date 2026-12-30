Curated by Paata Ivanisvili

# REVISIONS: "Bump conditions for arbitrary measures in the two-weight problem"

| Version | `main.tex` | Remark |
|---|---|---|
| draft 1 (03:15 PT, 22 December 2026, 18 pages) | `0defab31ca602c30a0960071da03ed80` | read completely by both paper auditors |
| version 1.0, final (04:16 PT, 22 December 2026, 18 pages) | `b724827c6644ea992aa2a9e69a3372ae` | parts A–C below; the numbers there are those of version 1.0 |
| version 1.1, final (20:32 PT, 22 December 2026, 18 pages) | `8867853816293eb81a11d83783806604` | part D |
| **version 1.2** (12:44 PT, 29 December 2026, 31 pages) | `edd6203e06ff727ccc7e76829da6b62b` | this version: part E; paper audit of the new parts: pending |

## A. Fixes of the two paper audits

A1 = `AUDIT_paper_1.md`, A2 = `AUDIT_paper_2.md` (version of 04:09 PT). All fixes are applied. They concern the description of the literature and the wording; no statement and no proof of draft 1 was changed.

| Place | Change | A1 | A2 | Text used |
|---|---|---|---|---|
| Abstract | "classical" in place of "known" bump conditions | 4 | C1 (major) | same |
| Section 1.1 | the relation to v^{1/2}Tw^{1/2} holds "at least formally" | 5 | – | A1 |
| Section 1.1 | "not sufficient": reference to Theorem 1.1(b) | – | W1 | A2 |
| Section 1.2 | "almost all" x outside the support | 6 | – | A1 |
| Section 1.2 | for densities the boundedness of T_μ implies that of v^{1/2}Tw^{1/2}; reason added | 5 | – | A1 |
| Section 1.4, Orlicz bumps | Zhou also outlined the general case | 2 | C4 | A1, "proof" in place of "argument" |
| Section 1.4, Orlicz bumps | Wu's theorem: the *estimate* fails for the sum | 3 | W2 | A2 (same) |
| Section 1.4, General measures | Li, Shen, Volberg, Wick (19 December 2026): testing characterization for the Riesz vector | 1 | C2a, C2d (major) | A2 |
| Section 1.4, General measures | the MathOverflow post itself mentions bump conditions | – | M3 (C2a) | A2 |
| Section 1.4, Doubling measures | "were known before" | – | C2b (major) | A2 |
| Section 1.4, Doubling measures | Kakaroumpas and Treil extended an unpublished result of Nazarov | 7 | – | A1 |
| Section 1.4, What is new | the sufficiency of bumps by the averages | 8 | W7 | A2 |
| Section 1.5, references | numbers of theorems refer to the arXiv versions; said once | – | W3, W3b, W3c | A2 |
| Remark 3.2 | entropy bumps are infinite for singular parts | – | W8 | A2 |
| Remark 6.4 | dilations of measures defined | 9 | W4a, W4b | A2 |
| Section 7 | the question of the source on bumping one weight; example with densities; companion paper [4] | – | C3a–C3c | A2 |
| Corollary 8.2 | the converse uses Proposition 8.1 | – | W5 | A2 |
| Section 8.2 | common atoms: Liaw–Treil, Section 3.3, and the Riesz vector | – | M4, C2c (major) | A2 |
| Section 8.3 (1) | "without common atoms" | 10 | W6 | A2 |
| Section 8.3 (1) | Treil and Volberg on necessary and sufficient conditions | 11 | – | own wording, see `STATUS.md` |
| References | two new entries [4], [20]; second version of Zhou's preprint | 1, 2 | C2d, C3c | both |

The new citations were compared with the originals before they were used (Li–Shen–Volberg–Wick, Theorem 1.1; Zhou, version 2, Section 8; Kakaroumpas–Treil, Section 1.4; Liaw–Treil, Section 3.3; Treil–Volberg, Section 1; the source, Section 5.1; the post on MathOverflow).

## B. New mathematics

- **Proposition 7.2 for all 1 < p < ∞** (draft 1: p = 2) and **Remark 7.4**, from `code_audit2/optional_1.diff`; second check: `SECOND_CHECK_optional.md`, VALID. Open point (2) of draft 1 is answered and deleted.

## C. Changes that follow from B

- Section 1.3, after Theorem 1.1: both statements of Section 7 have versions for all 1 < p < ∞.
- Section 7, first paragraph, and the paragraph after Proposition 7.2.
- Section 8.3 (1) begins with "Let p = 2", because condition (7.2) now contains p.
- The former Remark 7.4 is now Remark 7.5; the former open point (3) is (2).

## D. Version 1.1 (22 December 2026, 20:32 PT): the exact condition as a theorem in the introduction

Recommended in both paper audits; done by decision of the coordinator. The text is `optional_main_theorem.diff`, applied without any change. No new mathematics; no proof was changed.

- New Theorem 1.2 in Section 1.3. Part (a) is Proposition 7.1(b) for p = 2, part (b) is Proposition 7.2 for p = 2. The abstract states both in one sentence.
- The old Theorems 1.2, 1.3, 1.4 are now 1.3, 1.4, 1.5, and the formulas (1.5)–(1.9) are now (1.6)–(1.10). The numbers in Sections 2–8 did not change. The audit reports, `SECOND_CHECK_optional.md` and parts A–C of this file use the numbers of their versions.
- Section 1.4 ("What is new"), the last paragraph but one of Section 1.5, the first paragraph of Section 7, the paragraph on bumping one weight in Section 7, and Section 8.3 (1) refer to the new theorem. The sentence on θ(t) = (1 + log⁺t)^(1+ε) moved from Section 7 to Section 1.3.

## E. Version 1.2 (29 December 2026): the limits of one-cube conditions

New results from `targets/bumps-no-exact/` (verified there by a hostile audit and a blind reconstruction, with cross checks of the additions). No statement and no proof of version 1.1 was changed. All numbers of Sections 1–8.2 are the same as in version 1.1; Theorem 1.6 and formula (1.11) are new, Section 8.3 is now Section 10, and the numbers of the references changed.

**E1. New text.**

| Place | Content | Source in `targets/bumps-no-exact/` |
|---|---|---|
| Abstract | two sentences on Theorem 1.6 | – |
| Section 1.3, end | definitions (bump, [μ,ν]_{β,γ}, 𝓑, necessary, sufficient), **Theorem 1.6**, what it says and does not say, one sentence on the question of the source, one paragraph on Theorem 9.16 | `constructor_A_v2.md`; `cross_check_additions.md`, text in Section 5 |
| Section 1.4 | new paragraph "Necessary conditions" with the credits; "What is new" mentions Theorem 1.6 and Section 9 | "Literature and credits" of `constructor_A_v2.md`; for Nazarov's preprint see E4 |
| Section 1.5 | two sentences on the proof of Theorem 1.6; the overview of the sections | – |
| **Theorem 9.1, Corollary 9.2**, Remark 9.3 | one pair of measures satisfies all necessary conditions; no family is exact; the sets 𝓑_𝒯 | Theorem 1; F4, F8 of the audit; S1 |
| Lemmas 9.4, 9.5 | necessary bumps are at most averages with a tail | Lemma 1; `blind_reconstruction_A.md`, 1.1 and 7.5 |
| **Proposition 9.6** and the text before it | the averages with a tail are themselves necessary | (H2); text 6.2 of the cross check; S4 |
| Lemma 9.7 | criterion for the condition with two tails | Lemma 2 |
| Section 9.3 with Lemma 9.8 | the pairs for n ≥ 2 and n = 1 | "The pair for n ≥ 2", "The pair for n = 1" |
| Remark 9.9 | other classes of pairs | Remark 2 of the blind reconstruction, with S3 |
| Lemma 9.10, **Theorem 9.11** | suprema and monotone functions of two bumps | Theorem 5 = (H1); Proposition 4 |
| **Proposition 9.12** | functions of the averages | (H1)(iii); Proposition 4 |
| Remark 9.13 | alternatives are not excluded | F4, (H4), with the additions of the cross check |
| **Theorem 9.14** | weights | Theorem 1′ (`blind_reconstruction_A.md`, Section 7), with S1, S2 |
| **Theorem 9.15** | ⟨μ⟩_Q⟨ν⟩_Q → 0 at the singular parts for all pairs in 𝓑 | Theorem 2 |
| **Theorem 9.16** | bumps on singular measures | Theorem 3 (a)–(d), (a′), (b′), (d′), in the form S5 |
| Remarks 9.17, 9.18 | the hypotheses; finite measures; invariance under dilations | F3, F6; text 2.3 of the cross check without its last sentence |

**E2. Changes in the old text.**

- Section 8 is now called "A converse, and common atoms". Its Section 8.3 "Open points" is now **Section 10**, at the end of the paper, because it refers to Section 9. Item (1) is new: the question for a bump that is both necessary and sufficient is answered by Corollary 9.2 and Theorem 9.14, and the remarks on pairs for which the product of the averages does not tend to 0 are replaced by Theorem 9.15. The necessary condition that was displayed there is now (9.10). Item (2) on positive weights is new. Item (3), on one operator, was item (2); two sentences are added.
- Remark 6.4, last sentence: reference to Theorem 9.16(c). Section 7, paragraph on bumping one weight: one sentence with a reference to Theorem 9.16(a). Section 8.1 has a label.
- Section 3.3: "neighbors" (spelling).
- Four commands for calligraphic letters and one operator name in the preamble.
- Six new references: [3] Cruz-Uribe, [12] Lacey (primer), [24] Nazarov 1997, [29] Nikolski–Treil, [31] Pérez 1994, [35] Slavíková. There are now 41.

**E3. Places where an argument of the sources was changed or completed. They need a second look in the paper audit.**

1. The distinguished coordinate is x₁ and the operator is the *first* Riesz transform, as in the rest of the paper; the sources use x_n.
2. Lemmas 9.4 and 9.5: one lemma for all measures. The test measure τ always has a density (normalized Lebesgue measures on small cubes in the holes, as in 7.5 of the blind reconstruction), also for singular σ, where the constructor uses point masses. Part (b), the constructor's Lemma 1, is deduced from part (a) with a shorter inequality.
3. Lemma 9.8(c): one statement on holes for both Cantor pairs (at most four additional points in every gap, constant 1/512). The proof is the constructor's porosity proof; that two adjacent intervals do not both belong to 𝓘_k follows from the distance in (a). A numerical test found no violation.
4. Theorem 9.11: Step 1 of (H1) is replaced by the remark that sup_αβ^α and the averages form a necessary pair, so that Lemma 9.5 can be applied. The sentence on 𝓑_𝒯 is added.
5. Lemma 9.10 is Step 2 of (H1) as a lemma; Proposition 9.12(b) uses it in place of the explicit points 8^je of Proposition 4.
6. Theorem 9.14: the same proof as in Section 7 of the blind reconstruction, with constants C(n) and a small number η(n) in place of explicit constants; the mass bounds are stated for centers near the Cantor set.
7. Theorem 9.15: the sparse family is that of the blind reconstruction (open sets of small Lebesgue measure); the contradiction is the constructor's (finite subfamilies and Corollary 8.2). So it is not needed that ⟨μ⟩_P → ∞.
8. Theorem 9.16: in (a) the theorem on the differentiation of measures is quoted; (c) follows the blind reconstruction; in (d) the measure on all scales is defined as a sum of translates, and (d) and (d′) are proved together.

**E4. Credits.** Every new reference was compared with the source or with a database. Opened: arXiv:1001.4043v7 (Section 1, Proposition 2.1, Sections 10.1, 10.2); arXiv:1304.5004v4 (Sections 1.4, 9); arXiv:1509.08958 (Theorem 1.2); arXiv:1412.4157 (Section 6); arXiv:1408.0385 (Section 1); arXiv:1010.6184 (Section 5); Pérez 1994 (author's version, Theorem 1.1 and the example in its proof); Nazarov's preprint of 1997 (copy in a web archive, §§0, 1). Titles, volumes and pages: Crossref. *Not opened:* Nikolski–Treil 2002; the number "Theorem 2.1" is taken from arXiv:1001.4043, Section 1, and from auditor A, who opened the paper.
New in comparison with the sources: Nazarov writes in the introduction of his preprint that "no slight modification of the Muckenhoupt condition can be necessary and sufficient simultaneously" (weights, Hilbert transform). This is now quoted in Section 1.4. The sentence of the sources that testing with point masses is the usual proof that A₂ is necessary is not used.

**E5. Not used,** because only one reader has checked it: the two examples in Section 6 of `audit_hostile_A_supplement.md`, Example E and the last sentence of text 2.3 in `cross_check_additions.md`, S7, S8. Section 10 (2) says that weights that are positive almost everywhere are not treated. The second proof for weights ((H3), locally bounded weights) is not in the paper.

## F. Version 1.3 (29 December 2026, 16:32 PT): the fixes of the third paper audit

Fixes 1–11 of `AUDIT_paper_3.md` are applied with `code_audit3/apply_fixes.py`. No theorem, lemma or proof was changed.

1. Abstract: the statements on the limits are for measures without common atoms (for μ = ν = δ₀ all truncated operators vanish).
2. "Every sufficient condition" is replaced by "every condition that implies (μ,ν) ∈ 𝓑" (Section 1.3, after Theorem 9.15, Section 10(1)).
3. Section 1.4: the weighted inequality with M³ for p = 2, and its failure with M², are credited to J. M. Wilson (1989).
4.–6. Section 1.3: which conditions have the form [μ,ν]_{β,γ} < ∞; what Theorem 1.6(a) does not exclude; finite measures.
7. Section 1.4: the necessity of the condition with two Poisson averages is credited to Treil, as in Nazarov's preprint.
8. After Lemma 9.5: the averages with a tail have to be finite.
9.–11. A remark on A_∞ weights is marked as well known; two references are added.

Not used: the optional addition 12 of the audit (only one reader has checked it).
