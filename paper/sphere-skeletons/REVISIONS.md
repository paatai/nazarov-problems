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

## Version 3.1 (15:07 PT, 29 December 2026): the bound 2N − 4 for the number of local maxima is attained for every N ≥ 6; correction of the numerical section, credits

Reason: `catalog/recheck/sweep_2026_12_29/sheet_updates.md`, Section 9 (N069). Changes 2, 3, 8 and 9 correct the impression that the bound 2N − 4 is attained only for N = 3, 4, 6, 12.

1. version line (line 48 of the text before)
   Old:
```tex
\date{Version 3, 22 December 2026}
```
   New:
```tex
\date{Version 3.1, 29 December 2026}
```

2. abstract (line 54 of the text before)
   Old:
```tex
and at most $5N-10$ critical points, with equality for the vertices of the regular tetrahedron, octahedron and icosahedron;
```
   New:
```tex
and at most $5N-10$ critical points, and that these bounds are attained for $N=3$, $N=4$ and every $N\ge6$, for $N\ge6$ by the two poles and a regular $(N-2)$-gon on the equator;
```

3. Theorem 1.7(d) (line 161 of the text before)
   Old:
```tex
\item[(d)] All three bounds in (c) are attained: for $N=3$ by every configuration $\{t,-t,\infty\}$ with $0<t<\sqrt{2/3}$, and for $N=4,6,12$ by the vertices of the regular tetrahedron, octahedron and icosahedron.
```
   New:
```tex
\item[(d)] All three bounds in (c) are attained for $N=3$, $N=4$ and every $N\ge6$: for $N=3$ by every configuration $\{t,-t,\infty\}$ with $0<t<\sqrt{2/3}$, for $N=4,6,12$ by the vertices of the regular tetrahedron, octahedron and icosahedron, and for every $N\ge6$ by $0$, $\infty$ and the $(N-2)$-th roots of unity.
```

4. Theorem 1.9, new part (e) (line 234 of the text before)
   Old:
```tex
Here $G_A$ is a path with $N$ vertices.
\end{enumerate}
```
   New:
```tex
Here $G_A$ is a path with $N$ vertices.
\item[(e)] For $N\ge6$, the $1$-skeleton of the prism over a regular $(N-2)$-gon, realised by $0$, $\infty$ and the $(N-2)$-th roots of unity. Here $G_A$ is the $1$-skeleton of the bipyramid over a regular $(N-2)$-gon.
\end{enumerate}
```

5. Section 1.7, new paragraph on earlier results (line 308 of the text before)
   Inserted before
```tex
The function $V$ of Theorem~\ref{thm:sink} is a multiple of the Neumann Green's function
```
   the text
```tex
The same potential has been studied in quantum information. A permutation-symmetric state of $N$ qubits is described by $N$ points of $S^2$. Its overlap with the product states is, up to a constant factor and the antipodal map, $e^{U_A}$, and the global maxima of $U_A$ are called the closest product points of the state. Aulbach, Markham and Murao~\cite[Section~VI.D, Figure~7]{AMM10} found ten of them, that is, $2N-4$, for $N=7$ and the two poles with a regular pentagon on the equator. For the two poles and a regular $(N-2)$-gon with large $N$ the number $2N-4$ follows from Table~4.1 and Lemma~20(a) of Aulbach's thesis~\cite{Aul11}; it is not stated there. Theorem~\ref{thm:crit}(d) for $N\ge6$ is therefore known in part. Our computation in Section~\ref{sec:bipyramid} is similar to that for Rhie's gravitational lenses with the maximal number of images~\cite{Rhi03}. Aulbach conjectured~\cite[Conjecture~23]{Aul11} that every symmetric state of $N$ qubits which is not a Dicke state has at most $2N-4$ closest product points; for $N$ different points this is contained in Remark~\ref{rem:general}(a).
```

6. Section 1.7, list of new results (line 314 of the text before)
   Old:
```tex
Theorem~\ref{thm:families} apart from the examples of Tyurin mentioned above,
```
   New:
```tex
Theorem~\ref{thm:families}(b)--(e) (for (e) see the remarks above on the number of maxima),
```

7. Section 7, new subsection with Proposition 7.1 (line 751 of the text before)
   Old:
```tex
This proves Theorem~\ref{thm:families}(b).

\subsection{Petals}
```
   New:
```tex
This proves Theorem~\ref{thm:families}(b).

\subsection{Two poles and a regular polygon on the equator}\label{sec:bipyramid}
\begin{proposition}\label{prop:bipyramid}
Let $N\ge6$, $n=N-2$ and $A=\{0,\infty\}\cup\{\omega_n^k:0\le k<n\}$. Then $A$ is Morse--Smale, $M=2N-4$ and $S=3N-6$. The zero graph $G_A$ is the $1$-skeleton of the bipyramid over a regular $n$-gon, and $K_A$ is the $1$-skeleton of the prism over it.
\end{proposition}

\begin{proof}
Put $z=e^{s+i\phi}$ with $s\in\R$. Then $p=z(z^n-1)$, $|z^n-1|^2=2e^{ns}(\cosh ns-\cos n\phi)$ and $1+|z|^2=2e^s\cosh s$, so by Lemma~\ref{lem:formulas}(a), with a constant $c$,
\[
2U_A=\log(\cosh ns-\cos n\phi)-(n+2)\log\cosh s+c .
\]
The critical points and their types can be determined in the coordinates $s,\phi$. We have $2\partial_\phi U_A=n\sin n\phi/(\cosh ns-\cos n\phi)$. So $\cos n\phi=\pm1$ at every critical point, and there $\partial_s\partial_\phi U_A=0$.

\emph{Case $\cos n\phi=-1$.} Here $\partial_\phi^2U_A<0$, and $2\partial_sU_A=g(s)$ with
\[
g(s)=n\tanh\tfrac{ns}2-(n+2)\tanh s=\bigl(n\,q(s)-(n+2)\bigr)\tanh s,\qquad q(s)=\frac{\tanh(ns/2)}{\tanh s}.
\]
On $(0,\infty)$ the function $q$ decreases strictly from $\frac n2$ to $1$, because its logarithmic derivative is $\frac n{\sinh ns}-\frac2{\sinh2s}<0$. For $n\ge4$ we have $n^2-2n-4>0$, that is, $\frac n2>\frac{n+2}n$. So $g$ has exactly one zero $s_*$ in $(0,\infty)$; moreover $g'(s_*)=n\,q'(s_*)\tanh s_*<0$ and $g'(0)=\frac{n^2}2-(n+2)>0$. Since $g$ is odd, there are $2n$ nondegenerate local maxima, with $s=\pm s_*$, and $n$ nondegenerate saddles, with $s=0$.

\emph{Case $\cos n\phi=1$.} Here $s\ne0$, $\partial_\phi^2U_A>0$, and on $(0,\infty)$ the function $2\partial_sU_A=n\coth\frac{ns}2-(n+2)\tanh s$ decreases from $+\infty$ to $-2$, with a negative derivative. So it has exactly one zero $s_1>0$, and since $U_A$ is even in $s$, there are $2n$ nondegenerate saddles, with $s=\pm s_1$.

Hence $M=2n=2N-4$ and $S=3n=3N-6$. The unit circle is the mirror circle of $z\mapsto1/\bar z$, and the circle through $0$, $\omega_n^k$ and $\infty$ is that of $z\mapsto\omega_n^{2k}\bar z$; these reflections preserve $A$. The saddles with $s=0$ lie on the $n$ open arcs of the unit circle between neighbouring roots of unity, one on each arc, and the saddles with $s=\pm s_1$ lie on the $2n$ open arcs $\{\rho\omega_n^k:0<\rho<1\}$ and $\{\rho\omega_n^k:1<\rho<\infty\}$, one on each arc. These arcs contain no point of $A$ and no other critical point. So by Lemma~\ref{lem:arc}(i) the descending separatrices of every saddle end at the end points of its arc. Hence there is no saddle connection, $A$ is Morse--Smale, and $G_A$ consists of these $3n$ arcs. This is the $1$-skeleton of the bipyramid with the apices $0$ and $\infty$. By Theorem~\ref{thm:structure}(b) $K_A$ is its geometric dual, the $1$-skeleton of the prism.
\end{proof}

For $N=6$ this is the octahedron. The proposition proves Theorem~\ref{thm:families}(e) and, since $M+S=5N-10$, Theorem~\ref{thm:crit}(d) for $N\ge6$. For $N=5$ the same computation gives only $M=3$, because then $g<0$ on $(0,\infty)$ and $g'(0)<0$.

\subsection{Petals}
```

8. Section 12, table of the search for many maxima (line 1562 of the text before)
   Old:
```tex
M&4&5&8&7&10&11&12&11&20&15&16&16&20&19&22&20&26
\end{array}
\]
so that $M=2N-4$ was attained only for the Platonic values $N=4,6,12$.
```
   New:
```tex
M&4&5&8&7&10&11&12&11&20&15&16&16&20&19&22&20&26\\
2N-4&4&6&8&10&12&14&16&18&20&22&24&26&28&30&32&34&36
\end{array}.
\]
So this search found $M=2N-4$ only for $N=4,6,12$. It missed better configurations: by Proposition~\ref{prop:bipyramid} the largest possible value of $M$ is $2N-4$ for every $N\ge6$, for example $10$, and not $7$, for $N=7$ (for $N=7$ this is due to Aulbach, Markham and Murao~\cite{AMM10}). For $7\le N\le20$, $N\ne12$, the values of $M$ in the table are therefore only lower bounds, and none of them is the maximum.
```

9. Question 13.3 and the text after it (line 1587 of the text before)
   Old:
```tex
For which $N\ge5$ is there a Morse--Smale configuration with $M=2N-4$, that is, one for which the vertices of $K_A$ have average degree $3$? Equality holds for $N=3,4,6,12$ (Theorem~\ref{thm:crit}(d)), and the numerical search of Section~\ref{sec:numerics} found it for no other $N\le20$.
\end{question}
```
   New:
```tex
Is there a Morse--Smale configuration of five points with $M=6$? Which maps with $2N-4$ vertices, that is, with vertices of average degree $3$, belong to $\cT_N$?
\end{question}

The bound $M\le2N-4$ is attained for $N=3$, $N=4$ and every $N\ge6$ (Theorem~\ref{thm:crit}(d)). For $N=5$ the numerical search of Section~\ref{sec:numerics} found at most five local maxima, and five is also the largest number in~\cite[Section~VI.B]{AMM10}. On the second question there is a result on a related problem. By Theorem~\ref{thm:crit}(a),(b) the critical points of $U_A$ are the fixed points of the anti-holomorphic map $f$ of degree $N-1$, and the nondegenerate local maxima are the attracting ones. Those anti-holomorphic rational maps of degree $N-1$ all of whose critical points are fixed are classified by the $2$-connected simple plane graphs with $N$ vertices, by Lodge, Luo and Mukherjee~\cite[Theorem~1.1]{LLM22} and by Geyer and Hlushchanka~\cite[Theorem~A]{GH26}. An anti-holomorphic rational map with the maximal number of attracting fixed points is quasiconformally conjugate, near its Julia set, to a map of this kind (McKay~\cite[Corollary~32]{McK22}). This suggests, but does not prove, that the maps in $\cT_N$ with $2N-4$ vertices are duals of simple triangulations of the sphere.
```

10. new references (line 1598 of the text before)
   Inserted before
```tex
\bibitem[Boc04]{Boc04}
```
   the text
```tex
\bibitem[AMM10]{AMM10}
M. Aulbach, D. Markham and M. Murao, \emph{The maximally entangled symmetric state in terms of the geometric measure}, New J. Phys. \textbf{12} (2010), 073025; arXiv:1003.5643.

\bibitem[Aul11]{Aul11}
M. Aulbach, \emph{Classification of entanglement in symmetric states}, Ph.D. thesis, University of Leeds, 2011; preprint, arXiv:1110.5200.
```

11. new reference (line 1613 of the text before)
   Inserted before
```tex
\bibitem[GMV93]{GMV93}
```
   the text
```tex
\bibitem[GH26]{GH26}
L. Geyer and M. Hlushchanka, \emph{Classification of critically fixed anti-Thurston maps}, preprint, arXiv:2006.10788v5, 2026.
```

12. new reference (line 1643 of the text before)
   Inserted before
```tex
\bibitem[LSL15]{LSL15}
```
   the text
```tex
\bibitem[LLM22]{LLM22}
R. Lodge, Y. Luo and S. Mukherjee, \emph{Circle packings, kissing reflection groups and critically fixed anti-rational maps}, Forum Math. Sigma \textbf{10} (2022), Paper No.~e3.
```

13. new reference (line 1652 of the text before)
   Inserted before
```tex
\bibitem[Mil06]{Mil06}
```
   the text
```tex
\bibitem[McK22]{McK22}
C.~M. McKay, \emph{Critically fixed anti-rational maps, Tischler graphs, and their applications}, Ph.D. thesis, Montana State University, Bozeman, 2022.
```

14. new reference (line 1673 of the text before)
   Inserted before
```tex
\bibitem[SSH06]{SSH06}
```
   the text
```tex
\bibitem[Rhi03]{Rhi03}
S.~H. Rhie, \emph{$n$-point gravitational lenses with $5(n-1)$ images}, preprint, arXiv:astro-ph/0305166, 2003.
```

md5 before: `main.tex` 4bad7168942ba66543cf07d4c0db91fb; after: `main.tex` 0f62df062cdb96a5a53674f10e64c752, `main.pdf` 0d7d72639139fe3c2aa406c3a9abe8e2, 46 pages. Every old string occurred exactly once.

## Version 3.1, corrections after the second reading (16:26 PT, 29 December 2026)

Reason: `SECOND_CHECK_bipyramid.md`. Changes 1 to 7 are the fixes of the second reader; in change 4 the second half (the exception "up to a rotation" in the sentence on Conjecture 23) and the words "that is, unless all its points lie in two antipodal points" were added by the writer, and change 8 as well. No statement and no number changed.

1. Section 1.1, last paragraph: an outdated sentence (found by the second reader) (line 77 of the text before)
   Old:
```tex
which is attained for $N=3,4,6,12$
```
   New:
```tex
which is attained for $N=3$, $N=4$ and every $N\ge6$
```

2. Section 1.7: credit (line 311 of the text before)
   Old:
```tex
with a regular pentagon on the equator.
```
   New:
```tex
with a regular pentagon on the equator; they also found $2N-4$ of them for the regular tetrahedron, octahedron and icosahedron (Sections~VI.A, VI.C and~VI.I there).
```

3. Section 1.7: credit (line 311 of the text before)
   Old:
```tex
Theorem~\ref{thm:crit}(d) for $N\ge6$ is therefore
```
   New:
```tex
Theorem~\ref{thm:crit}(d) for $N=4$ and $N\ge6$ is therefore
```

4. Section 1.7: credit, and the exact form of the exception in the conjecture (line 311 of the text before)
   Old:
```tex
Aulbach conjectured~\cite[Conjecture~23]{Aul11} that every symmetric state of $N$ qubits which is not a Dicke state has at most
```
   New:
```tex
For $N\ge4$, a symmetric state with nonnegative coefficients in the basis of the Dicke states has at most $2N-4$ closest product points, unless it is a Dicke state up to a rotation, that is, unless all its points lie in two antipodal points~\cite[Theorem~1]{AMM10}. Aulbach conjectured~\cite[Conjecture~23]{Aul11} that every symmetric state of $N$ qubits which is not a Dicke state up to a rotation has at most
```

5. Section 1.7, list of new results: credit (line 317 of the text before)
   Old:
```tex
(for (e) see the remarks
```
   New:
```tex
(for (b) and (e) see the remarks
```

6. Section 7.3, end of the proof of Proposition 7.1: Theorem 1.4(b) states the duality in the other direction (line 776 of the text before)
   Old:
```tex
$K_A$ is its geometric dual, the
```
   New:
```tex
$K_A$ is connected and $G_A$ is its geometric dual; so $K_A$ is the geometric dual of $G_A$, the
```

7. Section 12, after the table: incomplete reference (line 1594 of the text before)
   Old:
```tex
by Proposition~\ref{prop:bipyramid} the largest
```
   New:
```tex
by Theorem~\ref{thm:crit}(c) and Proposition~\ref{prop:bipyramid} the largest
```

8. reference [AMM10] (line 1630 of the text before)
   Old:
```tex
New J. Phys. \textbf{12} (2010), 073025; arXiv:1003.5643.
```
   New:
```tex
New J. Phys. \textbf{12} (2010), 073025; arXiv:1003.5643 (section numbers as in the arXiv version).
```

md5 before: `main.tex` 0f62df062cdb96a5a53674f10e64c752, `main.pdf` 0d7d72639139fe3c2aa406c3a9abe8e2; after: `main.tex` 7c454e16aa73dfbcb569450f8868e51b, `main.pdf` ecbc0fdb570066c674e11ac87d5f25d5, 46 pages. Every old string occurred exactly once.
