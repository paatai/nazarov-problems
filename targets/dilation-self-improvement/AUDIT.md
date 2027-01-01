Curated by Paata Ivanisvili

# AUDIT — target `dilation-self-improvement` (N104, P051-Q1; third target on this problem; 21:36 PT, 29 December 2026)

**Verdict: VERIFIED as a theorem about a class of operations. Status of the problem: PARTIAL until the status panel decides.** (State of 29 December 2026. N104 is solved since 30 December 2026, 12:21 PT, see the last note of this file.) Both checks passed. Whether the theorem answers the remark in the source is a separate question. This file does not decide it (Section 6).

## 1. Files

| File | md5 |
|---|---|
| `constructor_S.md` (audited version, 21:05 PT) | e20eeb8038fa53283797ae41119b6885 |
| `blind_statements_S.md` | 5ec708e1c23b42f2a5a43ca3dd1faa14 |
| `n104_audit_hostile.md` (final, 21:26 PT) with `n104_audit_code/` | 1993279ea06a48c1c8602c20b7c9409c |
| `n104_blind_reconstruction.md` (21:15 PT) | 6bd99b5bcc47505908b4e603b5b3520e |

## 2. Claims and verdicts

A core operation is an assignment A -> A^flat, a subset of A, that is monotone (M) and compatible with affine maps into K (P). (E) is the extension property on intervals. (1.1): |A| >= |A^flat|^delta |K|^(1-delta). (1.3): |A|^(1/n) >= delta |A^flat|^(1/n) + (1-delta)|K|^(1/n).

| Claim of `constructor_S.md` | Hostile audit | Blind reconstruction (level 1) |
|---|---|---|
| Theorem 1: (M), (P), (E) and (1.1) for intervals imply (1.3) in every dimension, if A^flat has positive measure | VALID | PROVED, other proof |
| Corollary: A -> A_delta has (M), (P), (E) | VALID | PROVED |
| Lemmas 1-4, Step 3 (localization) | VALID | not in the statements file |
| "The hypotheses are needed" | VALID for (1.1), (P), (E); (M) was missing (F2) | not in the statements file |
| Remark on kappa-concave measures | VALID WITH FIXES (C5) | not in the statements file |
| "It answers the printed remark in the literal sense", "New here" | to be changed (F1, F3) | the same observation (its Remark 1) |

The two proofs have the same first step (a change of scale gives A^flat inside A_delta). For the rest the constructor uses the localization theorem of Fradelizi and Guédon and a rearrangement on one gap. The blind reconstruction uses the lemma of Lovász-Simonovits and Kannan-Lovász-Simonovits for two integrals, after an approximation by open sets, and a direct inequality on the line.

## 3. Fixes and where they were carried out

| Fix | Content | Where |
|---|---|---|
| F1 | as a statement, Theorem 1 is the last sentence of Theorem 1.4 of `paper/dilation-from-dimension-free`; new is only the proof | sheet, paragraph after Theorem 4; paper, Section 1.4 and beginning of Section 7 |
| F2 | an example without (M) | sheet, end of the proof of Theorem 4; paper, Proposition 7.3 |
| F3 | no sentence "(1.1) implies (1.3) for A_delta" without the remark that both are theorems and that (1.1) drops out | sheet, header and the same paragraph; the auditor's text was rewritten, not copied |
| C1, C2 | Borel set D of full measure for n = 1; the segment lies in K, no atoms | sheet, Step 3; paper, proof of Theorem 7.2 |
| C3 | 0 < \|A\| < \|K\| in the example A^flat = A | paper, proof of Proposition 7.3 |
| C4 | details of the constructor's Lemmas 2-4 | not needed; these lemmas were replaced (Section 4) |
| C5 | kappa-concave measures | the remark was not taken over; for these measures the result follows from the inclusion in A_delta and Bobkov-Nazarov, Theorem 1.1 |
| C6 | the exponent 1/n comes from the Brunn-Minkowski inequality and not from the change of scale | sheet and paper |

`constructor_S.md` itself was not changed. F1-F3 and C1-C6 are its errata.

## 4. The proof on the sheet and in the paper

It is a combination, chosen because it is the shortest:
- Step 1 (change of scale): constructor, Lemma 1; the same as Step 1 in the final paper (22 December 2026).
- Reduction to dimension one: constructor, Step 3 (Fradelizi-Guédon, one constraint and one functional). It avoids the approximation by open sets and the passage to a limit of needles in the blind reconstruction.
- Dimension one: gaps with a monotone density as in Fradelizi 2009, Step 2, and Section 5 of the audit; the final inequality (replace Y by Z) from the blind reconstruction, Lemma 2(v). It avoids the constructor's Lemmas 3 and 4 and the superadditivity of the function chi.

Nobody has read this combination as a whole except the integrator. All its parts are in texts that were checked. *(Added on 31 December 2026: both auditors of version 1.1 of `paper/dilation-from-dimension-free` have derived it again, in the paper (Lemma 7.1, Theorem 7.2) and on the sheet: valid. The paper is final since 29 December 2026, 23:10 PT.)*

## 5. What is covered by one check only

- The example without (M) (Proposition 7.3 of the paper): by the auditor, who asked for a second reader. The integrator checked (P), (E), the inequality and the failure of (1.3), and found no error.
- Remark 7.4 of the paper ((1.1) can be replaced by |A|/|K| >= 1 - delta t - C t^2, t = 1 - |A^flat|/|K|): stated in Section 8 of the audit, details by the integrator.
- **No third independent reader.** The integrator is the same reader as the blind reconstructor. The rules for integrators ask for somebody who did not take part in the checks. If a third reading is wanted: one page of the sheet (Theorem 4) or Section 7 of the paper.

*(Added on 31 December 2026: the two paper audits of version 1.1 cover Section 7 of the paper. Auditor 2 derived the theorem and Proposition 7.3 again and found an example without (M) of his own before he read the one in the paper. Both auditors confirm Remark 7.4, with C = 1 − δ.)*

A numerical point from the blind reconstruction: its first test of the one-dimensional inequality showed apparent violations. The cause was the test (whole grid cells, which makes the core too large). With the exact core there was no violation in 141 931 cases. Details are in that file, Section 6.

## 6. What the theorem means (no vote)

- For A -> A_delta alone both inequalities are theorems, and the only step that uses (1.1) gives back the definition of A_delta. For n >= 2 a passage from (1.1) to (1.3) by a change of scale is not known.
- Theorem 1 is equivalent to the theorem of Bobkov and Nazarov for the volume: one direction is the case A^flat = A_delta, the other one is the inclusion of A^flat in A_delta.
- As a formal implication for a class of operations it is true, (1.1) is one of the hypotheses, and no hypothesis can be dropped.
The reasons for "solved" and for "partial" are listed in `SHEET_READY.txt`.

## 7. Known and new

Known: (1.1), (1.2): Nazarov-Sodin-Volberg 2002. (1.3) and the kappa-concave forms: Bobkov-Nazarov 2007, Fradelizi 2009. Localization: Lovász-Simonovits 1993, Kannan-Lovász-Simonovits 1995, Fradelizi-Guédon 2004. Reduction of (1.3) to the line with the last theorem: Fradelizi 2009. Sum over the gaps: Nazarov-Sodin-Volberg 2002, Bobkov-Nazarov 2007 (Section 4), Fradelizi 2009. Definition of core operations, (E), the inclusion in A_delta, the operation sharp: this project, 22 December 2026.
New, as far as we can tell: the implication with a proof that does not quote (1.3), and the example without (M). The auditor found no derivation of (1.3) from (1.1) in a short search on 29 December 2026.

Checked by the integrator in the sources: the printed sentence (scan of p. 55 of Zapiski 351), Theorem 2 of Fradelizi-Guédon, Section 4 of Fradelizi 2009 (arXiv version), Lemma 4.2 and the case of a monotone density in Section 4 of Bobkov-Nazarov, Lemma 2.1 of Kannan-Lovász-Simonovits.

## 8. Open

For A -> A_delta and n >= 2: a derivation of (1.3) from (1.1) or (1.2) that applies these inequalities to other bodies, sets or measures and does not repeat a known proof of (1.3).

## Decision on the status (29 December 2026, 9:55 PM PT)

A panel of three readers voted 3 to 0 for "stays partial" (80 to 20, 85 to 15, 80 to 20): `catalog/recheck/panel_N104_A.md`, `_B.md`, `_C.md`. Reason: for the operation of the source and n ≥ 2 the dimension-free inequality plays no role in the proof. What is missing: a derivation of (1.3) that applies (1.1) to other bodies and sets, or a theorem that excludes a natural class of such derivations.

**Added on 30 December 2026, 07:01 PT.** N104 is labelled solved since 06:53 PT (3 of 3): a derivation applies (1.1) to discs in the plane, `../dilation-averages/AUDIT.md`. A derivation in the strict sense of Section 8, which does not repeat a known proof of (1.3), is still not known: the second part of the new one is the known proof by localization in dual form.

**Added on 30 December 2026, 10:27 PT.** N104 is partial again: the review of pull request #9 set the label back, because the derivation in `../dilation-averages` does not need the dimension-free inequality; see the end of `../dilation-averages/AUDIT.md`.

**Added on 30 December 2026, 12:21 PT.** N104 is **solved, the answer is yes**, since 30 December 2026, 12:21 PT (commit d4d7849f9; votes 3 of 3, `catalog/recheck/panel_N104_v4_A.md` to `panel_N104_v4_C.md`), by a new theorem: `../dilation-self-improvement-3/AUDIT.md`. (1.1), used for half-space cuts of convex bodies in all higher dimensions, gives the Brunn–Minkowski inequality for convex bodies with the exponent 1/n, by a change of scale; the known reduction to segments then gives (1.3). For the volume alone the Brunn–Minkowski inequality can take the place of (1.1); for homogeneous measures on cones (1.1) in all dimensions is necessary and sufficient. This is a derivation that applies (1.1) to other bodies and sets, as asked for above. Its second part is the known proof by localization. A derivation in the strict sense of Section 8, which does not repeat a known proof of (1.3), is still not known. The theorems of this target do not change.
