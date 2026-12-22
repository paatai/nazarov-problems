Curated by Paata Ivanisvili

# AUDIT_paper_1: hostile audit of `main.tex` (problem N193)

- Paper: "Factor of i.i.d. colourings of the regular trees of degree 7 and 10", 15 pages, 680 lines.
- Audited version (Sections 1–8): `main.tex` md5 `d5da459501dd2bca76713a83376aa5f6`. While I was finishing, the file was replaced by the merged version, md5 `2427a0379b62cf3be4ccb3639ed6ea81` (16 pages). It already uses the first version of this report. I checked it too: see Section 9.
- Date: 22 December 2026. Auditor 1. The files of auditor 2 (`AUDIT_paper_2.md`, `code_audit2/`) were not opened.
- Corrections: `code_audit1/fixes.diff`, for the version `d5da…` (use `patch -p1`). Applied to a fresh copy it builds without warnings and without overfull lines: 16 pages, the last one with six references.

## 1. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 1, MINOR 7.**

All proofs are complete and correct. Proposition 5.1 is confirmed three times: by the two programs of the paper (rerun, same results) and by my own program, which was written from the text of the paper. The major issue is not mathematical. It is the statement of what is known: the paper has to say which theorem gives which half of the asymptotic answer, and that the question of Lyons and Nazarov is answered asymptotically in the literature.

## 2. Issues

The diff contains all the replacements. In each case the old text occurs exactly once.

### MAJOR

**A1 (F1 in the diff; abstract and Section 1.2, "Large degree").** The paragraph says that the upper bound follows "from theorems of Bernshteyn [Ber, Ber3]" and the lower bound from Rahman and Virág. This is not exact.

| number | upper bound | lower bound |
|---|---|---|
| \chi_FIID(T_d), all automorphisms | Bernshteyn 2023, Theorem 3.9 | Rahman–Virág 2017, Theorem 2.1 |
| \chi^Γ_FIID(T_d), Γ = F_n, d = 2n | Bernshteyn 2019, Theorem 1.1 | Bernshteyn 2022, Section 3, deduced from Rahman–Virág |

The theorem of 2019 bounds only the smaller number χ^Γ from above, and its abstract says that it answers a question of Lyons and Nazarov. The theorem of Rahman and Virág is about Aut(T_d) and bounds only the larger number from below. The paper of 2022 is not cited. The abstract of the present paper names the question of Lyons and Nazarov and does not say that its asymptotic form is settled; so a reader can get a wrong idea of the state of the problem.
*Fix:* one sentence in the abstract ("For large d it is (1+o(1)) d/log d, by theorems of Bernshteyn and of Rahman and Virág."); the paragraph is replaced by the agreed text of `NOTE_STATUS.md`, with the theorem numbers and with the sentence "The exact number is known for a few degrees only, and this paper is about exact values."; new entry `Ber2`.

### MINOR

**B1 (F2; Section 1.2, "Small degree"; credit).** It is not said that the value for d = 3 is due to Conley, Marks and Tucker-Drob, and Thornton's paper (arXiv:2402.02575) is not mentioned. *Fix:* two sentences and the entry `Th`.

**B2 (F3; Section 1.1; free groups).** Problem 6.61 of Kechris and Marks asks also for the approximate measurable chromatic number. The question for F_2 is also Problem 4.1 of Thornton and Problems 1.1 and 1.2 of the AIM list. The values 3 and 4 for F_2 and F_3 [C, Corollary 1.4] should be named, because Corollary 1.2 is about F_5 only; for the approximate number the value for F_2 and the upper bound for F_3 are due to Thornton (Theorem 2.18). *Fix:* three sentences and the entry `AIM`.

**B3 (F4; Section 5.4, line 610).** "at most about … 0.973 for (10,4)" is wrong. My computation gives 0.9764 at t = 0.0139. For (7,3) it gives 0.9444 at t = 0.0140, so "about 0.945" is right as an upper bound. *Fix:* 0.977. (This number is not used in any proof. The recorded audit of the target had found the same slip.)

**B4 (F5; Table 3).** "largest component of the vectors v_k: 47.3". The certificate gives 47.246, and its output file says 47.2. *Fix:* 47.2.

**B5 (F6; Section 5, after Table 2).** "The density of I is … 0.2496… for d = 10". The density is 0.2495950…, so the digits before the dots are wrong. *Fix:* 0.2495…. (The rounded value 0.2496 in Section 1.4 is right.)

**B6 (F7; Section 1.5, question (1)).** The question lists d = 5, 8, 9, 11, 12. The exact value is open for d = 5, 8, 9 and for all d ≥ 11. *Fix:* "for d = 5, 8, 9 and for d ≥ 11". The sentence after Corollary 1.2 is restricted to 3 ≤ d ≤ 12 and is right.

**B7 (F8; Section 1.5, question (2); random 7-regular graphs).** Two references are missing. (i) The cavity method predicts that random regular graphs of degree 8 and 9, hence also of degree 7, are 4-colourable: Krząkała, Pagnani, Weigt, Phys. Rev. E 70 (2004), 046705, Table I. (ii) Chen, Wang, Zhang, arXiv:2610.40510v2, Theorem 4.3, prove that a random d-regular graph is q-colourable with high probability if d is below a threshold d_RSB(q) that is defined by a variational problem; the value for q = 4 is not computed there. So the sentence "we know from the literature only that it is 4 or 5" stays right, but the reader should know this theorem. *Fix:* two sentences and the entries `CWZ` and `KrPW`.

## 3. Proofs

Every line was checked. Results:

| place | content | result |
|---|---|---|
| 2.1 | I is independent; exactly one of the ways to leave | correct |
| (2.3), Lemma 2.1 | scripts for u; for each of the five kinds of types the process and the event of Table 1 | correct; the influence of u on v is only through "v joins" and through the availability of u |
| (2.4)–(2.6), Step 3 | meaning of α, β, γ, δ, σ, p_n | correct; the induction uses only that the statement holds for all directed edges |
| (2.7)–(2.10), Steps 4 and 5 | generating functions | correct; no circle in the definition of ν_n, because H(1) does not depend on ν |
| types of probability 0 | y_κ does not occur | correct |
| Remark 2.3 | density of I | correct; an independent forward recursion for one vertex gives 0.298617802679 and 0.249595008432, the same values as 1 − R_0(d) |
| (R1)–(R3), (M), (3.3), (3.4) | the rule Ψ, messages | correct |
| Lemma 3.1, (3.9), (3.10) | formulas for G and M, monotonicity, largest solution | correct; q ≥ 3 is used for G > 0 |
| before Section 4 | spectral radius < 1 if and only if Mv < v for some v > 0 | correct |
| (4.1) | law of the times and uniform colours | correct |
| Lemma 4.1 | continuity of x, uniform convergence, common Lipschitz constant, weights | correct; the continuity from the right uses the strict inequality, that is, the hypothesis |
| Lemma 4.2 | cases 0, 1, 2 | correct; in case 1 the factor 2/q · P(…) and the integration against μ_λ are right |
| Lemma 4.3 | induction over intervals of length h | correct; c does not depend on t_0, t_1 |
| Theorem 3.2 | Borel–Cantelli; proper; equivariant; measurable | correct |
| Lemma 5.2 | from finitely many inequalities to all t | correct, with the conventions for k = 0 and k = K |
| (5.1) | bound on a box | correct |
| Section 6 | 128/243, 243/256; Corollary 1.2, approximate version, theorem of Bowen | correct |

**The groups Γ.** The reduction is complete. The upper bound for every Γ is trivial, because Γ is a subgroup of Aut(T_d). The lower bound is Theorem 1.5 of the companion paper [C]. Theorem 1.1 depends on it, so I checked its proof too (Γ as a free product of groups of order two and infinite cyclic groups; random involutions without fixed points and random permutations as finite models; first moment; δ → 0, then θ → ∞): it is correct for every Γ and for approximate colourings. The definition of a Λ-FIID colouring for a general transitive group Λ (Section 1.1) is correct; the paper uses it only for Aut(T_d) and Γ. The theorem on two colour classes in the second report on the problem, which is false for a general transitive group, is not in the paper.

## 4. Computations

All programs are in `code_audit1/`, the outputs in the files with the same names.

1. **Rerun of the paper's programs.** `phase1.py`: the enclosures are identical to the recorded files. `certificate.cpp`: both outputs are identical. `second_check.py`: VERIFIED for both cases. The programs were read line by line: formulas, roundings and the order of the tests agree with the text. Table 2 agrees with the threshold files. The largest relative widths are 1.2e−145 and 4.2e−141, so "less than 10^{−140}" is right. 390 and 393 types, 116 and 306 intervals: right.
2. **Own program `check_paper.py`.** It reads the thresholds from Table 2 of `main.tex`, uses the printed formulas (2.1), (2.4)–(2.10), (3.5), its own candidates and ball arithmetic of a different kind (1500 bits in the first phase). Result: VERIFIED for (7,3), 116 boxes, largest quotient 0.994455, and for (10,4), 306 boxes, largest quotient 0.994963. Only the grids are taken from the paper.
3. **Simulation of the first phase, `phase1_simulation.py`.** Lemma 2.2 holds for every J and all thresholds. For four short schedules (d = 5, 7, 7, 10) and random weights y the probabilities of all types and all quotients H_κ(y)/H_κ(1) were compared with random regular graphs (20 independent graphs in each case, 200000 to 400000 vertices). The deviations have the size of the statistical error; the mean of t² is between 0.4 and 1.4 (expected 1.1). *Note for other readers:* a direct simulation with the thresholds of Table 2 does not work with graphs of this size. A random deviation in one round is amplified in the next rounds. This is the same effect that the paper mentions for the widths of the enclosures.
4. **Simulation of both phases, `phase2_simulation.py`.** The thresholds are adapted to the graph in each round. For (7,3) and (10,4), on graphs with 200000 and 1000000 vertices, 1, 2, 5 and 5 vertices get no colour, and there is no edge with two equal colours. In a tree there is no conflict at all. With the fixed thresholds of Table 2 and 1000000 vertices the density of I is wrong and the second phase fails (six runs of six). For contrast: for (d,q) = (8,3) and (11,4) about 3.8 and 2.3 per cent of the vertices of F get no colour, for both sizes of the graph, and there are chains that contain more than half of F. With the exponents D and 6D − 5 instead of 3D − 2 in (3.1), and with 700 rounds and activation probability 0.002, the percentage is still at least 3.1 and 1.8. This agrees with the numerical statement in question (1) of Section 1.5, which speaks only of the rule of this paper. It should not be extended to all local rules.

## 5. Citations

Compared with the sources: Lyons–Nazarov, Section 5 (quotation); Conley–Marks–Tucker-Drob, Corollary 5.4; Bernshteyn 2019, Theorem 1.1 and abstract; Bernshteyn 2022, Section 3; Bernshteyn 2023, Theorem 3.9; Rahman–Virág, Theorem 2.1; Backhausz–Gerencsér–Harangi, inequality (1); Bowen, Theorem 1.1; Kechris–Marks, version of 9 October 2020, Problem 6.61; Kemkes–Pérez-Giménez–Wormald, Theorem 1 (it gives 5 for d = 10, because 7 log 4 < 10 < 8 log 4, and only "4 or 5" for d = 7); Hoppen–Wormald, Table 8.1 (0.31068 for degree 7) and its reference [16] = Duckworth–Zito; Aronesty; Thornton, Theorems 1.1, 1.2, 2.18, Problem 4.1; AIM list, Problems 1.1 and 1.2; [C], Theorems 1.1, 1.3, 1.5, Corollary 1.4, Section 1.2. For Shi–Wormald only the abstract was available (ranges for d = 7, 8, 9 and d = 10: right); that the proof of the bound of Molloy and Reed is Theorem 1.3 there is confirmed by Kemkes et al., who quote it with this number. Bibliographic data agree with the registry of the publishers. The statements quoted from [C] about (4,3), (6,4) and the failure for (7,4) and (10,5) were also checked numerically.

*Novelty.* Searches for factor of i.i.d. colourings of regular trees and for measurable chromatic numbers of shifts of free groups found no earlier result for d = 7 or d = 10, or for F_5. The phrase "As far as we know" is appropriate.

## 6. Scope: d = 4, 6 and F_2, F_3, F_5

Recommendation to the merger: **leave the scope as it is.**

- The values for d = 4 and d = 6 and the numbers for F_2 and F_3 are results of the finished companion paper ([C], Theorem 1.3 and Corollary 1.4). There the proof for d = 4 and d = 6 is short: the condition follows from two explicit polynomial identities, which I checked in exact arithmetic. Here the table (1.1) and the sentence of B2 are enough. A second proof would be a double publication.
- F_5 belongs here (Corollary 1.2), because it needs d = 10.
- The second report on the problem (`constructor_A2.md`) decides no further value. Its proved statements (a theorem on two colour classes, two propositions on the limits of entropy and first moment arguments) are not in the paper and are not needed for its theorems. The remark in Section 3 of `NOTES_FROM_AUDIT_A2.md` is optional; I recommend to leave it out, because it needs four more references. Numerical rules without a proof should not be added.

## 7. House rules

Author line and pdfauthor "Curated by Paata Ivanisvili": right. The disclosure sentence occurs exactly once, in the Acknowledgments. No names, no addresses, no internal words. "As far as we know" is used for the novelty. No explicit constants are claimed beyond what the proof gives.

## 8. Not checked

- Printed versions of the journal articles: theorem numbers were compared with the arXiv versions (Kechris–Marks: with the version of 9 October 2020). The full text of Shi–Wormald.

## 9. Check of the merged version (md5 `2427a0379b62cf3be4ccb3639ed6ea81`)

**Verdict: ACCEPT. FATAL 0, MAJOR 0, MINOR 0.** One optional wording.

The differences to the audited version were read line by line. No statement and no proof of the first version changed. All corrections of Section 2 are in the text. For B3 and B5 the merger chose other correct roundings (0.944 and 0.976; 0.24959…). New texts:

| place | result |
|---|---|
| Abstract, Section 1.1 (F_2, F_3, quotation of Thornton's Problem 4.1) | correct; the quotation is verbatim |
| Table (1.3), the sentences after it | correct: five exact values; each is the least k ≥ 3 with (1.2); open for d = 5, 8, 9 and d ≥ 11 |
| Density 0.31068 (Section 1.4) | agrees with Table 8.1 of Hoppen and Wormald |
| Question (2) | correct; Table I of Krząkała, Pagnani and Weigt has four colours for the degrees 8 and 9 |
| Remark 3.3 | correct. For J = 1, θ_1 = 1: α_1 = β_1 = γ_1 = δ_1 = 0, σ_1 = 1, W_1(d) = 1, so H = y_e^{d−1} for the types s_1 and e; G has the factor (1−t)·(1−t)^{3(d−1)}; M has only one column different from 0, so its spectral radius is the entry (e,e); z > 0 by Lemma 3.1. The condition is (1.2) in Theorem 1.1 of [C], and the number of Lemma 3.2 there is right |
| Paragraph on simulations after Table 2 | correct. Own computation (`amplification.py`): a perturbation of p_1(i) changes P_100 by the factor 7·10^5 (d = 7) and 8·10^6 (d = 10), and the last law l_100 by 1·10^5 and 1·10^6. The two statements on simulations agree with my runs |
| Section 5.2, "interval arithmetic overestimates this effect" | correct: 10^5 to 10^7 in 100 rounds against a factor of about 5 per round |
| Bibliography, 21 entries | all are cited; the data are right |

Build: 16 pages, no warnings, no overfull lines, all fonts of Type 1. Disclosure sentence exactly once; author line right.

*Optional* (`code_audit1/optional_v2.diff`, for this version): in the abstract "as far as we know, exact values were known only for d = 3, 4, 6", in agreement with Section 1.3 ("all exact values that are known to us").
