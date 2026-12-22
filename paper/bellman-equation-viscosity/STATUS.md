Curated by Paata Ivanisvili

# STATUS: paper/bellman-equation-viscosity

**Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)** — 21 December 2026, 18:10 PT.

- Title: *The Bellman equation of a dyadic estimate: necessity and sufficiency in the viscosity sense*
- 17 pages, 22 references. Problem N012. Target: `targets/bellman-equation-solvability/`.
- The results have passed the hostile audit and the blind reconstruction of the target and are recorded on the problem sheet N012.

| file | md5 |
|---|---|
| `main.tex` | `8354c1234fe2d06869994ac3a5a3805b` |
| `main.pdf` | `ba0d5fa64e7bd1f4607f60cb1cf14b1c` |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no warnings, no undefined references, no overfull or underfull boxes; auxiliary files removed. The PDF contains a time stamp, so its md5 changes with every build. No git write command was run. The paper relies on no computation, so there is no folder `code/`; the folders `code_audit1/` and `code_audit2/` belong to the audits and are evidence only.

## Paper audits

Both audits read the version of `main.tex` with md5 `ddd28e4bb6d2cd392db902d6cfe8c152` (16 pages).

| audit | verdict | md5 of the report |
|---|---|---|
| `AUDIT_paper_1.md` | ACCEPT WITH FIXES (0 fatal, 0 major, 9 minor) | `2fda5c42e202b350ee896710cd5491d5` |
| `AUDIT_paper_2.md` | ACCEPT WITH FIXES (0 fatal, 1 major, on credit, 5 minor) | `91a015fe9541369a93b9aefaa1bcfbd2` |

Applied fixes: hypothesis (I) in full in the abstract and in Section 1.1 (F5); "under some additional assumption" (F2, m1); V_0 and the equivalence for the Carleson embedding credited to Nazarov and Treil 1996 (F4, M1); pages 17 and 19 and the set with c^2 in Section 1.7 (F3); Alvarez–Lasry–Lions and Oberman–Ruan, Lemma 2.11 (F7, m2); Section 2.4 of the square function paper (m3); the book of Vasyunin and Volberg (F9); what is not discussed, Section 1.9 (F6); Aleksandrov's theorem for semiconvex functions (F1, m4); B > g and the supremum over all weights in Remark 5.1 (F8, m5). No theorem, formula or proof was changed. Three references are new.

Where the two audits differ:
- Pages of the arguments for non-convex domains: 17 (two weights) and 19 (inverse Hölder), as in audit 1; compared with the preprint. Audit 2 keeps 17–18.
- Title of Nazarov–Treil 1996: as in Math-Net.Ru (audit 2). The authors' preprint has "of" and "in" where the journal has "for" and "of".
- F7 and m2: one text, with the reference of audit 2. F8 and m5: one text; "whose positions lie in D" (audit 1), because D is smaller in part (i) of the remark.
- Not applied: the optional remark of audit 2 on the word "additive".

Read again line by line in the merge, without a finding: Lemmas 2.2 and 3.2, Section 3.2, Section 4.2 (Cases 2 and 3), Section 5.2, formulas (5.2) and (5.5).

## Sources (read only)

| file | md5 |
|---|---|
| `targets/bellman-equation-solvability/constructor_A.md` ("C") | `f63d01f05211c063f54fc7f3c01c2dcf` |
| `targets/bellman-equation-solvability/audit_hostile_A.md` ("H") | `edfd989292930c0de45e6b6063cfdc26` |
| `targets/bellman-equation-solvability/blind_reconstruction_A.md` ("R") | `1ca372b1f5fbda24aef1ef7f12bcbea6` |
| `problems/N012-*/problem.tex` (sheet) | `3af18ad8ae0564cfce047d3187a2df23` |

## Map

| paper | source | remarks |
|---|---|---|
| Theorem 1 | C, Theorem A; sheet, Theorem 1 | the sentence on a bound m is on the sheet (H, §3) |
| Theorem 2 (a)–(d) | C, Theorem B (i)–(iv), Theorem D; sheet, Theorem 2 | |
| Theorem 3 (a)–(c) | C, Theorem C (a), (b); (c); (d); sheet, Theorem 3 | (c) with c' > c, as on the sheet (F4 of H) |
| Definition 1.1 and the text after it | C, "Setting" | two elementary examples (−\|t\|, −\|x_1\|) added |
| Lemma 2.1 | C, (2a), (2b) | (b) with an explicit test function |
| Lemma 2.2 | C, Lemma 1, Step 1 | written out in full |
| Lemma 2.3 | C, Lemma 1, Step 3 | (b) with F1 of H |
| Lemmas 3.1–3.3 | C, Lemma 0, (3)⇒(1), (i), (ii) | |
| Section 3.2 | C, §3 (iii) | end shortened as in H, §3 (iii): (c)⇒(a) is applied to the lowered function |
| Remark 3.4 | C, end of §3 | |
| Section 4.1 | C, §4 (i) | infinite value shown with the chain of points of R, 3.1 |
| Section 4.2 | R, 3.2 | the discrete majorant of R replaces the stopping argument of C; the claim is that of C and of the sheet |
| Section 4.3 | C, §4 (iii), (iv) | |
| Section 4.4 | C, §6 | strict monotonicity of the function (cited, §2.5 of its source) replaces Step 2 of C, as in R, §5, last remark |
| Sections 5.1, 5.2 | C, §5 (a), (b) | infimum over {uv = m²} as in R, 4.3; "Relation to (P)" as in R, 4.2, 4.3 (C claims it: "B is the least solution") |
| Sections 5.3, 5.4 | C, §5 (c) | with F5, F6 of H |
| Section 5.5, Remark 5.1 | C, §5 (d); H, F4 | derivatives as in R, 4.1; part (ii) of the remark: H and paper audit 2 |

## Corrections of the checks of the target (F1–F7 of H)

- F1: Lemma 2.3(b) approximates the drift gain by a polynomial, so all test functions are C².
- F2: (P3) is required for internal admissible moves only.
- F3: title, abstract, Section 1.5: "a solution need not give the estimate, and the Bellman function need not be a solution"; the paper does not say that (P) is unsolvable in the examples, and it says where (P) is solvable (Theorem 2(b), (c)).
- F4: Theorem 3(c) is stated for the closed domain with c' > c; Remark 5.1(ii) treats (P4) on the upper boundary.
- F5: Section 5.4, "B is this supremum". F6: text after Theorem 3. F7: Section 1.7, all credits.
- R demands no correction.

## Left out

- Proposition N of H (solvability of (P) whenever the estimate holds); the remarks of H that (P4) follows from (P2) for continuous data on convex domains and that local boundedness from above is automatic.
- The stronger facts of R (infinite value on all of the interior; necessity of (P3); the sharper bound in the comb, which appears only inside the proof).
- All numerical checks of the sources and of the audits.

## Remarks

- Quotations: the two from Nazarov–Treil–Volberg (p. 30, p. 24) and the one from Nazarov–Treil (Section 1.1.4) were compared with the preprints and are verbatim.
- Bibliography: compared with the DOI registry; the item without a DOI (Nazarov–Treil) with Math-Net.Ru. Two-weight paper of Vasyunin and Volberg: the registry gives the pages 201–223, but the next article of that issue begins on p. 223, so 201–222 is right.
