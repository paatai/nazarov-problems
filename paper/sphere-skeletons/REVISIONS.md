# Revisions — paper/sphere-skeletons

## Round 1 (2026-12-07 12:57 PT), after paper audits 1 and 2 (both PASS WITH MINOR REVISIONS)
Source before the round saved as /tmp/ss_before_rev.tex (md5 5f52cbdcbf8932a19133e6c3e270a29b); after: `main.tex` md5
3851a49defb7aaf65a716a345df516d3, `main.pdf` md5 e79b5b8604f8082e5cddf3437ef22ce3 (21 pp.).

| Request | Location | Change |
|---|---|---|
| Audit 1 R1 (required) | Theorem 1.7(b); Lemma 5.2 | "if and only if" for both the maximum and the saddle criterion |
| Audit 1 R2 + audit 2 R7 (required; merged) | proof of Corollary 3.2 | a compact real-analytic arc Σ in the interior of 𝓑, with q in its relative interior, transversal to Y_{A_1}; for A near A_1, Y_A is transversal to Σ and forward orbits from Σ leave 𝓑 through the exit side without meeting Σ again |
| Audit 1 R3 (required) | after Conjecture 3.1 | the expectation about a first-variation proof replaced by an honest statement (Melnikov-type integral; finitely many conditions; not shown) |
| Audit 1 R4 (required) | §1.4 | Kidambi's three-vortex counts: Proposition 4.3 of [Kid99] |
| Audit 2 R1 + audit 1 R5 (required; merged) | §1.4 | KhN06 Proposition 1 (2n − 2 zeros with |r′| ≤ 1; 3n − 3 when no zero has |r′| = 1); LSL15 Thm 1.1 pointed out the gap (w = 1/z can create zeros with |r′| = 1), gave a new proof, and stated 3n − 3 for every r |
| Audit 2 R2 (required; = audit 1 O2) | §1.4 | "(and, for every configuration, the bounds in Remark~\ref{rem:general}(a))" |
| Audit 2 R3 (required; = audit 1 O3) | §1.4 | Platonic configurations are equilibria of identical point vortices; their stagnation points are the critical points of U_A |
| Audit 2 R4 (required) | §8 | clustered samples have FEWER maxima (N = 5: M ≥ 2 in 280/9999 clustered vs 2104/15000 uniform) |
| Audit 2 R5 (required; = audit 1 O5) | (P1) | Hatcher Prop. 2B.1(b) for the first statement; derivation of the boundary statement from Prop. 2B.1(a) |
| Audit 2 R6 (required; = audit 1 O6) | (P3); proof of Thm 1.4(e) | Euler's formula V − E + F = 2 for connected multigraphs [Die17, Thm 4.2.9]; "2 − 3 + 3 = 2" |
| Audit 2 R8 (required; = audit 1 O7) | §9 | "when A is Morse--Smale" |
| Audit 1 O1 (optional) | §1 | "a linear bound …, attained for $N=3,4,6,12$" (instead of "sharp") |

Not applied (optional): audit 1 O4, O8; audit 2 O1–O9. Build: three pdflatex passes, 0 warnings, no over/underfull boxes; 21 pp.; metadata unchanged.

## Round 2 (2026-12-07 13:05 PT), after the round-1 re-reviews (audit 2 PASS; audit 1: one remaining change)
`main.tex` md5 7f1e0d2d97ff5b2b4bcfe9795b0962e6, `main.pdf` md5 9057780d406a64a4547025e7fa73d496 (21 pp.).

| Request | Location | Change |
|---|---|---|
| Audit 1 re-review (required) | §1.4 | "when no zero has $|r'|=1$" → "when no zero has $|r'|=1$ and $r(\infty)\ne\infty$" (Khavinson–Neumann's proof gives 3n − 3 only when deg q ≥ deg p) |

## Version 2 (2026-12-08)
Version 2 adds the results on three points from `targets/sphere-skeletons/` (`constructor_B.md`, `audit_hostile_B.md` with Fixes
1–6, `blind_reconstruction_B.md`, `blind_reconstruction_B2.md`, `AUDIT.md`).
- The source before this version is v1 (`main.tex` md5 7f1e0d2d97ff5b2b4bcfe9795b0962e6, copied to /tmp/ss_v2/main_v1.tex).
- After: `main.tex` md5 b4731d9b65e4a6b82fa95e8f0de60fef and `main.pdf` md5 2e18083d472d602b970d77b0c07ca3f4, 33 pp.
- Build: three pdflatex passes, 0 warnings, no over- or underfull boxes; the metadata is unchanged.
- No v1 statement or proof was changed, except the sentences listed below that describe what is open. No claim was weakened.

| Location | Change |
|---|---|
| Abstract | "one of six explicit maps" → "one of five explicit maps". New sentences for N = 3: the centre-of-mass map is conjugate to 1/w²; the critical points are located on a parameter ball; the dumbbell never occurs; a.e. configuration is Morse–Smale; the remaining question is reduced to the absence of saddle connections. The last sentence now says "almost every configuration of N ≥ 4 points". |
| §1.1, last paragraph | One sentence on the N = 3 results, before "We do not obtain a complete description." |
| Remark 1.3(b) | "which we can only prove conditionally" → "which we prove for N ≤ 3 (Theorems 1.8 and 1.10) and only conditionally for N ≥ 4". |
| Figure 1, caption | Theorem 1.10 excludes the dumbbell (4); Conjecture 10.1 asserts that none of the maps (3)–(6) is realised. |
| §1.3, after Theorem 1.9 | New Theorem 1.10 (three points), parts (a)–(c), and a paragraph on the method and the reduction. |
| §1.4 | New paragraph on attributions for §8: Laguerre's centre of mass [Mar66, Pra04]; Proposition 8.1 known in substance through Bôcher [Boc04]; Lemma 8.3 by Möbius covariance; three or five critical points [Kid99, Prop. 4.3]; [KiN00] is about streamline topologies. Novelty "as far as we can tell" for Theorems 8.14, 8.19, 8.21 and Proposition 8.23. |
| §1.5 | The first open question is now for N ≥ 4, with Conjecture 3.1 proved for N = 3. For Conjecture 10.1, maps (3), (5), (6) remain, and their exclusion would follow from the absence of saddle connections on an explicit connected open set. |
| §1.6 | Section 8 added. |
| §3, "Saddle connections" | "We do not know whether …" → "For N ≥ 4 we do not know whether …". After the proof of Corollary 3.2: for N = 3, Conjecture 3.1 and the conclusion of Corollary 3.2 hold (Theorem 8.21); "For N ≥ 4 we do not know how to prove Conjecture 3.1." |
| New §8, "Three points" | §8.1: the centre-of-mass map, Möbius covariance (8.1), Proposition 8.1 (gradient formula), Lemma 8.2 (barrier). §8.2: Lemma 8.3 (conjugacy to 1/w²), Proposition 8.4 (the parameter ball, U_c, submersion), formula (8.5) for ν_c, Remark 8.5 (Klein model, not used), the group 𝒟 and the chamber Ch, Lemma 8.6, Remark 8.7 (walls), sectors. §8.3: Lemma 8.8 (chords, fold point, none at 0 and ∞), Lemma 8.9 (crossing) and (8.7), Figure 2, Lemma 8.10 (fold points, Σ0), Lemma 8.11 (exclusion), Lemma 8.12 (index counts), Lemma 8.13 (ridge lemma), Theorem 8.14 (Theorem A, with M counting degenerate maxima and M = 1 on Σ0: Fix 2). §8.4: Lemma 8.15 (forward invariance), Lemma 8.16 (Tube Lemma, B2's hypotheses), Corollary 8.17, Lemma 8.18 (T₀, type table, no dumbbell), Theorem 8.19. §8.5: Lemma 8.20 (passage), Theorem 8.21 (Conjecture 3.1 for N = 3; Δ_k tied to the labelled ascending separatrix: Fix 3). §8.6: statements (B), (B′), Proposition 8.22 (B ⇔ B′ ⇒ Conjecture 10.1; Conjecture 10.1 ⇔ B on Ω \ E; the converse on E not known: Fix 1), Proposition 8.23 (walls Π_C, Π_0, Π_60), Remark 8.24 (numerics, evidence only). |
| §9 (old §8) | One sentence pointing to Remark 8.24. |
| §10 (old §9) | First paragraph: N ≥ 4, and Conjecture 3.1 holds for N = 3. After Conjecture 10.1: the dumbbell is excluded, maps (3), (5), (6) remain; the reduction (Proposition 8.22, statement (B′)); the walls (Proposition 8.23); the evidence (Remark 8.24); what a proof by continuation would need. |
| Bibliography | Added [Boc04], [Mar66], [Pra04]. |

## Version 2, revision 1 (2026-12-08), after paper audits 1 and 2 of version 2 (both PASS WITH FIXES)
The reports are `AUDIT_paper_1_v2.md` (five required fixes: M1, S1, C1, P1, P2) and `AUDIT_paper_2_v2.md` (one required fix,
M1, in two parts). Every required fix is applied with the auditor's exact replacement text. No other sentence was changed.
- Before: v2, `main.tex` md5 b4731d9b65e4a6b82fa95e8f0de60fef and `main.pdf` md5 2e18083d472d602b970d77b0c07ca3f4, 33 pp.
  Copies are in /tmp/ss_v2r1/main_v2.tex and /tmp/ss_v2r1/main_v2.pdf.
- After: `main.tex` md5 60028d5b8ed80f9eea9f6fd60255381f and `main.pdf` md5 5022f8623b7a56da73436d5b706e79dc, 34 pp.
- Build: three pdflatex passes in /tmp/ss_v2r1/build. There are 0 warnings, no undefined references and no over- or underfull
  boxes. The metadata is unchanged, and there are no auxiliary files in the paper folder.
- Numbering: the new proof is unnumbered. All section, theorem and equation numbers are those of v2, which the `main.aux`
  label tables of the two builds confirm; only page numbers moved.

| Request | Location | Change |
|---|---|---|
| Audit 1 M1 (required) | §8.6, between the paragraph "We do not know whether Conjecture 10.1 implies (B) …" and "The next proposition proves (B) near parts of the boundary of Ω." | New "Proof of Theorem 1.10", in the auditor's text. (a) is Theorem 8.19 and (b) is Theorem 8.21. For (c): a configuration A with c(A) = c ∈ Ω has three distinct mutual distances and does not lie on a great circle (Remark 8.7), and has two local maxima (Proposition 8.4(b)). By the hypothesis, U_A has no saddle connection, hence neither has U_c, since μ_A maps gradient curves of U_c onto those of U_A. So E = ∅, (B′) holds, and Proposition 8.22 gives Conjecture 10.1. |
| Audit 1 S1 (required) | §10, paragraph after Conjecture 10.1, end of the sentence "A proof by continuation …" | "a comparison of critical values does not suffice (Remark 8.24)" → "the computations in Remark 8.24 indicate that a comparison of critical values would not suffice" |
| Audit 1 C1 (required) | §1.4, paragraph on the attributions for §8 | "… three or five in the nondegenerate case is in Kidambi's thesis [Kid99, Proposition 4.3]." → "… three or five in the nondegenerate case follows from Kidambi's count of the stagnation points of three vortices [Kid99, Proposition 4.3], since U_A has a local maximum." |
| Audit 1 P1 (required) | Proof of Theorem 8.21, paragraph "Conclusion" | "By Steps 2 and 3, no Δ_k vanishes identically, so" → "By Steps 3 and 4, V = ∅, so no Δ_k of Step 2 vanishes identically on the ball 𝒩 (otherwise 𝒩 ⊂ E); hence" |
| Audit 1 P2 (required) | Paragraph after the proof of Proposition 8.23 | "Thus a hypothetical open set" → "Since ∂Ω ∩ Ch ⊂ Σ₀ (a parameter of Ch \ Σ₀ with one maximum has three nondegenerate critical points, and so have the parameters near it) and Π₁₂₀ meets the closure of Ch only on the vertical axis, a hypothetical open set" |
| Audit 2 M1 (required), first part | Proof of Proposition 8.1, first paragraph | "So we may assume that ∞ ∉ A and that x = −e₃, which is the point z = 0 of the chart." → "So we may assume that x = −e₃, which is the point z = 0 of the chart; a point of A may lie at ∞, and p is as in (1.2)." The proof now also covers −x ∈ A, which (8.6) and Lemmas 8.8 and 8.9 use at ξ = −1 and ξ = e^{±iπ/3}. |
| Audit 2 M1 (required), second part | §8.1, after "… defined by (8.1) also when a point of A is at ∞." | New sentences, in the auditor's text. If ∞ ∈ A and z ∈ ℂ \ A, then (8.1), applied with a Möbius map T such that ∞ ∉ T(A), shows that T₀(h_A(z)) is again the centre of mass of T₀(a₁), …, T₀(a_N) for T₀(u) = 1/(z − u). As T₀(∞) = 0, this gives h_A(z) = z − Np(z)/p′(z) = −1/R(z) with p and R as in (1.2), now with deg p = N − 1. "So this formula holds in every chart." |

Not applied (optional): audit 1 O1–O4; audit 2 O1 and O2.

## Version 2.1 (2026-12-21 23:15 PT): credits only
| Location | Change |
|---|---|
| First page | version number and date |
| §1.4, after the first paragraph | new paragraph: the skeleton is the Weinstein skeleton of ℂP¹ \ A; Tyurin's papers [Tyu15, Tyu23, Tyu25]; his examples N = 2 and N equally spaced points on a great circle; his statement on generic sections of O(3) holds only for a part of the configurations |
| §1.4, sentence on novelty | "… Theorem 1.8(c) and Theorem 1.9 are new." → "… Theorem 1.8(c) and Theorem 1.9 are new, apart from the examples of Tyurin mentioned above." |
| §7.1 | new first sentence: "For equally spaced points on the equator the following description of the skeleton is due to Tyurin [Tyu15, Section 3]." |
| Acknowledgments | sentence replaced |
| References | [Tyu15], [Tyu23], [Tyu25] added |

# Version 3 (22 December 2026, PT): new version

Version 2.1 is in the git history: `git show 6cd191ba:paper/sphere-skeletons/main.tex` (md5 1b3e96fe8ac357b976d45b2a1213bb2e, 34 pp.). Version 3 has 42 pp. Reasons: Question 12.6 is now answered for three points
(the second half of Conjecture 10.1 of version 2.1 is a theorem), vertices of degree one are excluded for every N, and `paper/skeleton-topology` (version 3) cites the theorem on domains of area at most 2π. Sources and checks: `STATUS.md`.

## New in version 3 (numbers of version 3)
- Theorem 1.8(c): the complete list for N = 3, and Theorem 1.10 (three points; new content under the old number); Section 10 (Lemmas 10.1–10.5, Remark 10.6, Figure 2).
- Theorem 1.11 (no vertex of degree one; both sides of a loop saddle contain points of A), Sections 9.1 and 9.2.
- Theorem 1.12 (one sink), Section 8: Proposition 8.1 (inequality for meromorphic functions), Lemma 8.2 (Neumann function), Lemma 8.3 (comparison), Proposition 8.4 (classical solutions).
- Theorem 1.13 (degree two for every N ≥ 4, loop saddles for every N ≥ 13), Sections 9.3 and 9.4.
- Corollary 11.15 (end points of the separatrices in the normal form).
- Section 1.7: paragraphs on rational Newton flows [JJT91], on the narrow escape problem and on Neumann eigenfunctions; the sentence on Tyurin's statement for generic sections of O(3) is now exact.
- Section 13 (open problems) is rewritten. Definition 1.1 now defines "loop saddle", J_s and the degree of a local maximum for every configuration with nondegenerate critical points.
- References [DJYZ26], [JJT91], [Pom92], [SSH06]. Subject classes and keywords.

## Removed from version 2.1 (numbers of version 2.1)
- Theorem 1.4(e) (area 2θ/N of a region with a pendant vertex) and its proof: there are no vertices of degree one (Theorem 1.11).
- Theorem 1.10(a)–(c) and Sections 8.4–8.6: Lemmas 8.15–8.18, 8.20, Theorems 8.19 and 8.21, Propositions 8.22 and 8.23, Remark 8.24. Everything that they say about skeletons of three points is contained in Theorems 1.8(c) and 1.10 of version 3: almost every configuration is
  Morse–Smale (8.21), one maximum gives the figure-eight and the dumbbell does not occur (8.19), statements (B) and (B') (8.22) are true, the walls (8.23) are special cases. The Tube Lemma 8.16 (for every N) is not needed any more.
- Conjecture 10.1: proved. Question 10.3 (simple zero graphs): answered for N = 3; for N ≥ 4 see Theorem 1.13(a) and the discussion after Question 13.1.

## Old and new numbers
| Version 2.1 | Version 3 |
|---|---|
| Definitions 1.1, 1.2, Remark 1.3, Theorem 1.4(a)–(d), Propositions 1.5, 1.6, Theorems 1.7, 1.9 | the same |
| Theorem 1.4(e) | removed (no such vertices, Theorem 1.11) |
| Theorem 1.4(f) | Theorem 1.4(e) |
| Theorem 1.8 | Theorem 1.8, part (c) stronger |
| Theorem 1.10 (three points) | Theorems 1.8(c) and 1.10, stronger |
| Sections 1.4, 1.5, 1.6 | Sections 1.7, 1.8, 1.9 |
| Sections 2–7 with all lemmas, remarks and equations (2.1–2.5, 3.1, 3.2, 4.1–4.4, 5.1–5.6, 6.1, 6.2) | the same; new Remark 4.5 (= Remark 10.2 of version 2.1) |
| 8.n for n = 1,…,14 (Proposition 8.1, …, Theorem 8.14) and equations (8.1)–(8.7) | 11.n and (11.1)–(11.7) |
| 8.15–8.24 | removed, see above |
| Section 9 (numerical evidence), Table 1 | Section 12, Table 1 |
| Section 10, Conjecture 10.1 | Section 13; Theorem 1.8(c) |
| Remark 10.2 | Remark 4.5 |
| Question 10.3 | Question 13.1 and the text after it |
| Question 10.4 | Question 13.3 |

## Edits inside text that is taken over from version 2.1
Sections 2, 5 and 7, and the statements 1.4(a)–(d), 1.5–1.7 and 1.9 are copied line by line, with these changes: "[Iva3, Section 2.4]" is now "[Iva3, Section 3.4]" (Section 2.4); Theorem 1.4(d) uses the definition of a loop saddle. Section 3: the last paragraph. Section 4: the proof of the old part (e)
is deleted, "(f)" is "(e)". Section 6: the proof of Theorem 1.8 is divided into three subsections (N ≤ 2; the family A_t; the six maps), with new first sentences. Section 11: headings and first paragraph. Section 12: one sentence deleted, two added. Remark 1.3(b): one reference. `code/` is unchanged.

## Version 3, final: merge of the two paper audits (22 December 2026)
Before: draft of 03:06 PT, `main.tex` md5 10a062aca26d7f8357bb91f1690e4d29, 42 pp. After: md5 4bad7168942ba66543cf07d4c0db91fb, 44 pp. No number of a statement changes; new: Theorem 1.12(d) and Remark 9.1; removed: Question 13.4 (the last question), with its subsection "One sink".
Reports: `AUDIT_paper_1_v3.md` (findings 1–3), `AUDIT_paper_2_v3.md` (m1–m11).

| Finding | Location | Change |
|---|---|---|
| Audit 1, finding 1 = audit 2, m1 | Section 9.3, "The degree of 0" | the ascending separatrix comes from 0 because the descending separatrices of s^± lie on J; this holds after the perturbation as well (text of audit 2) |
| Audit 1, finding 2; audit 2, m2 | Theorem 1.12(c) and its proof | new statement and proof (audit 1, optional addition): for caps the conclusions of (b) hold exactly up to the area 3π. The sentence with "if and only if c² > 3" is gone |
| Audit 1, optional addition; `SECOND_CHECK_sharp_area.md` | abstract; Theorem 1.12(d); text after the theorem; Section 8.2; Section 13 | the constant 2π is best possible, and so is π/2 in Proposition 8.1; complete proof with the additional reason O1 of the second check. Question 13.4 and the numerical sentence on the area 2.964π are removed |
| Audit 1, finding 3 | Section 1.7 | polynomials: Marin [Mar87]; Shub, Tischler and Williams [STW88] |
| Audit 2, m3 | abstract, Section 1.1 | "vertices" and "isthmuses" only for flows without saddle connections |
| Audit 2, m4 | Sections 1.8, 12 | no statement on how rare loop saddles are for N ≥ 13 |
| Audit 2, m5 | Section 1.5, beginning of Section 10 | the direction of the crossing changes at the critical point and at one further point |
| Audit 2, m6 | text after Theorem 1.12; list of new results in Section 1.7 | credit to [Iva3], Proposition 2.5(c) and Section 2; "Theorem 1.12(b),(d)" instead of "Theorem 1.12" |
| Audit 2, m7 | Section 1.7 | the statement of [Tyu15, Section 3] on generic polynomials of degree N, and why it is not true for a generic polynomial |
| Audit 2, m8 (with audit 1, finding 3) | Section 1.7 | [JJT91, Theorems 1.1, A and B]; [JJT88, Example 3.1] for cubic polynomials |
| Audit 2, m9 | Section 1.7 | Griffin, McConnell and Verchota [GMV93], Theorem 2.1 |
| Audit 2, m10 | Section 9.1 | the ascending separatrices do not meet J_s; with s they form a curve that crosses J_s at s |
| Audit 2, m11 | Section 9.3 | 𝒬 instead of 𝒪 for the domain bounded by J |
| Audit 2, optional diff 2; `SECOND_CHECK_optional.md`, part A | Remark 9.1; text after Theorem 1.13; text after Question 13.1 | for N = 4 the configuration of Section 9.3 is Morse–Smale; so 𝒯₄ contains a map with a vertex of degree two, and zero graphs are not always simple |
| Writer | text after Theorem 1.13; after Question 13.2 | "We do not know whether …" → "our proof does not show that …"; "For 4 ≤ N ≤ 12 we do not know the answer" → "The case 4 ≤ N ≤ 12 is not treated here" (reasons: `STATUS.md`, Section 2, items 4 and 5) |
| – | references | new: [GMV93], [JJT88], [Mar87], [STW88] |

Not used: audit 2, optional diff 1 (area slightly less than 3π; contained in Theorem 1.12(d)).
