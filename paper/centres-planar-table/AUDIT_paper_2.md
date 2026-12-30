Curated by Paata Ivanisvili

# Second hostile audit of integration/n121/paper/centres-planar-table (N121, plane)

**Verdict: ACCEPT WITH FIXES.** Fatal 0, major 0, minor 2, cosmetic 3. Audited: main.tex md5 7abeeb824f7698493f627af46b1044e7 (28 pages, version 0.1). Started Wednesday 30 December 2026, 00:24 PT, finished 00:58 PT. Every proof was derived again line by line, every program was read line by line and run. Numbers are those of the PDF; lines are those of main.tex.
(An older report with this file name, on version 2 of paper/centres-of-convex-bodies, is in the repository as paper/centres-of-convex-bodies/audit2_v2.md, same content.)

## 1. Table of statements

| statement | verdict | what was checked |
|---|---|---|
| (Q1)-(Q4), Lemmas 2.1-2.3 | VALID | degenerate sets, converse of 2.1, sum of 2 sin(alpha_i) |
| Lemma 3.2 (curves x_tau) | VALID | Phi' (two terms cancel), Phi(k/2) > 0, x_tau <= q, sign of p', equality |
| Lemma 3.3 (C') | VALID | (3.3), both ranges of sin(tau), (i), C'' and the numbers 0.324, 0.91, 0.1521 |
| Lemma 3.4, (3.4), (F1)-(F3) | VALID | case z in S^1, tau_1+tau_2 >= 0, projection, surface of revolution |
| Prop. 3.5 (A), (B), (C) | VALID | overhang, (3.7), both cases of V, V >= 2k with all constants (0.586, 0.584, 0.11) |
| Lemma 3.6 (maximum of Pi) | VALID | 1.6 for 0.33 <= k <= 0.39 (value 1.630), case u > cos(kappa) (0.97, 0.27, 0.25) |
| Prop. 3.1, Remark 3.7 | VALID | equality; A and B below m(k); envelope |
| Theorem 1, R and diameter | VALID | (3.9), all numbers of cases (B)(i)-(iii), (C) recomputed |
| Theorem 1, mean width | VALID | completion of the square; uniqueness of k_w |
| Lemma 4.1, (4.1), Lemma 4.2, (4.2)-(4.4) | VALID | signs, separation in R^3, choice of the constant in M |
| Section 4.3 (a)-(d) | VALID | gap argument for -1 < B < 0, four sets on the lower normals, (4.6) from both one-sided inequalities |
| Section 4.4 (B > 0) | VALID | both cases at pi/2, (4.8)-(4.10), A_1, A_2, X_1, X_2 derived again; numbers 0.109, 0.155, 0.584, 1.31 > 1.16, 1.335 |
| Lemma 4.3 (one lower edge, new proof) | VALID | (4.13) by projection on the bisector, (4.14), (4.15) derived term by term, both cases of the bracket |
| Section 4.6 (symmetry), 4.7, Theorem 2(a) | VALID | sum-to-product with half difference < pi/2, B = cos(phi), one solution of (4.17), J_w |
| Lemma 5.1 | VALID (with (P2)) | V' = mt' by elimination of k', m' > 0.6, the three intervals beyond 1.2; all bounds recomputed |
| Lemmas 5.2-5.6 | VALID | orientation, split at the arc, k = 0, equality for at most two x, choice of mu, U_k = H_k/pi |
| Lemmas 5.7, 5.8 | VALID | ell monotone, variance, both ends omega = 0 and q - delta |
| Section 5.7 (path) | VALID | N right-continuous, both cases at r_0, (5.6) on every piece |
| Section 5.8 (inequality), Lemma 5.9 | VALID (with (P1), (P3)-(P5)) | Case 1 = pi/8 - 1/pi, Pieces I-V, K_D in the disc over its chord |
| Section 5.10 (equality), Theorem 2(b) | VALID (with (P1)-(P5)) | strictness of all other cases, 1.-3. |
| Lemma 6.1, Cor. 6.2, contact points, (6.2), (6.3), Lemmas 6.3, 6.4 | VALID | choice of p, q; heights in the lower part of the disc; P_psi |
| Lemmas 6.5-6.7 (dual bound) | VALID | three modes, continuity of gamma, end terms, tau = 0 |
| Lemmas 6.8, 6.9, system F | VALID (with (R0)) | all three partial derivatives derived again; f_2(y_1) = -0.02927 |
| Lemma 6.10 (antipodal points) | VALID | (6.7), (i)-(iii): derivative > 0.05 (value 0.0550); upper semicontinuity |
| Props. 6.11, 6.12, Lemma 6.13 | VALID (with (R1), (R2)) | constants 1.6, 0.0621, 3 kappa^2/8, 1.8433 |
| Lemma 6.14 (S >= 0.93) | VALID | (a) zeta' < 0.58, (b) h', (c) 0.0189, 16.9, 0.2979, 14.897, discriminant |
| Lemma 6.15, chain (6.9), equality, Theorem 3 | VALID (with (R0)-(R6)) | radicand, dependence on Y, W_1'(G_*) = 0, all steps of the equality case |
| Section 7, formulas for the derivatives of B, N, Q | VALID | derived again; concavity and convexity of the integrands |
| (P1)-(P5): cert_N121_plane_diam.py | VALID | read line by line; D of the program = D of the paper; one-sided use of Gamma_1, Gamma_2; beta = lower end; run again |
| (R0), (R1), (R3)-(R5): cert_N121_centroid.py | VALID | jets, Krawczyk step, W_S/S derived again and equal to the function WS, boxes meeting c = G'; run again |
| (R2): cert_N121_ds.py | VALID | overlap of the pieces, last piece; run again |
| (R6): cert_N121_centroid_boxes.cpp | VALID | modes, trapezoidal sums from below, exclusion of boxes, strips at S = 0.05 and 0.30 (points beyond the limit lie in the next strip), inflation 1e-12; run again: 19386 boxes, 0 failures |
| Table 1 | VALID | every entry against the d = 2 case of the table of [Five]; c_2 = 0.427873 and c_2/2 = 0.213937 recomputed |
| Quotation of [NRY], attributions | VALID | verbatim (one sentence left out and marked); [Iva] has both width entries for s |

## 2. Issues
**1 (minor), Theorem 3 (line 131) and (R0) (lines 1077-1081): the last printed digits of C_* are not proved.** (R0) gives |pi m - 0.26349020013| <= 7*10^{-12}, that is, C_* in [0.263490200123, 0.263490200137]; this proves 0.2634902001 but not "0.26349020013...". The value is right. Fix: in `cert_N121_centroid.py` replace `rad = arb('1e-12')` by `rad = arb('1e-15')`. I ran this version: all parts are proved again, and Part 0 gives 0.26349020013107 +/- 8.87e-15. Then replace in (R0):
`There is a box $\mathcal X\subset\mathcal O$ with half-widths $10^{-15}$ and a centre near \[(0.42665687144034,\ 0.12385920269795,\ -0.04999619110195)\] in which $F$ has exactly one zero $(G_*,\tau_*,\gamma_*)$. At this point $m:=-G_*\tau_*/\cB_*$ satisfies $|\pi m-0.26349020013107|\le9\cdot10^{-15}$.`
(The other program uses only C_* in [0.26349020012, 0.26349020014]; it need not be changed.) Without this change print `0.2634902001\ldots` in Theorem 3.

**2 (minor, credit), Section 1.1 (line 58) and Section 1.4 (line 162): the mean width in the first row of the table is in [NRY].** The abstract of [NRY] states the sharp bound 1/12 of the length of the boundary, that is, pi/12 times the mean width; the paper says that they treat the width and the diameter and that the entry for the mean width "follows". (The sheet is correct here.) Replace in line 58 "for the width in a given direction and for the diameter; for all dimensions see \cite{MRTY}" by:
`for the width in a given direction, the diameter and the perimeter; for the width and the diameter in all dimensions see \cite{MRTY}`
and in line 162 "\cite{NRY}; the entries for $\wb(K)$ and $R$ follow from the one for $\diam K$." by:
`\cite{NRY}: the entry for $\wb(K)$ is their bound $|g-b|\le\frac1{12}L(K)$, and the entry for $R$ follows from the one for $\diam K$.`

**3 (cosmetic), Section 7.4 (R6): "A box is left out only if it lies completely in one of the two excluded sets".** The program compares S + h_S with 0.05 + 10^{-9} and 0.30 + 10^{-9}, and the strips are widened by the factor 1 + 10^{-12}; so a box that is left out can reach over S = 0.05 or S = 0.3 by about 5*10^{-15}. The proof is not affected, because these points lie also in the next strip, where they are tested. Add after this sentence:
`(In the direction of $S$ such a box may reach over the end $0.05$ or $0.3$ by less than $10^{-14}$; these points belong also to the next strip of boxes.)`

**4 (cosmetic), Section 1.4, line 162.** The constant 0.21393... is attributed to Eggleston; he prints .2140... (p. 125), and his equation gives 0.21393... (I recomputed c_2/2 = 0.213937). After "was found by Eggleston \cite{Egg}" add: ` (he prints $0.2140\ldots$; his equation gives $0.21393\ldots$)`

**5 (cosmetic), page 1.** The build gives one warning, "Overfull \vbox (3.28pt too high)", on page 1. It disappears when the line `\date{Draft, ...}` is removed (tested).

The texts of 1, 2, 3 and 4 were compiled in a copy: no error, no undefined reference.

## 3. Sheet (plane only; problem.tex md5 b69fe87c9896bff708a603deec2ca022)
Table 1 (all forty entries), Theorem B(f), Theorem E (a)-(c), the literature on the plane and the outlines of the plane proofs agree with the paper and are correct. My values from the definitions: C_* = 0.263490200131073, phi_5 = 1.0253121181, C_5 = 0.04057788123, B(phi_5) = 0.431738. With the change of issue 1 the digits 0.2634902001310 are proved; the last digit 7 on the sheet is numerical (`0.2634902001310\ldots` is safe). The sentence "draft, paper audit pending" has to be updated. The items marked CHECKS (d >= 3) were not audited.

## 4. Optional improvements
* README of the programs: a list "Lemma A4 of PLANE_1.md = Lemma 6.5 of the paper, (B.6) = (5.11)" etc.; the comments of the programs use only the old numbers.
* Section 5.7(b): say that for t = 0.372, q = q_2 the numbers k of the pieces I and II differ (0.237762 and 0.237774); the text allows either.

## 5. Sources, programs, log
* *Sources opened:* arXiv:2305.15646 (quotation verbatim, abstract, introduction), arXiv:2611.11635 (abstract, introduction, Theorem 1.1), Eggleston 1969 (first page), the table and the theorems of [Five], the abstract of [Iva]; eight DOI records at Crossref (Dutkevich, Johansson, Krawczyk, Linhart, Moore, NRY, Schneider, Scott): all data agree. Not opened: Dutkevich's and Scott's texts, Linhart's paper (Lemma 2.2 has its own proof), Croft-Falconer-Guy.
* *Novelty:* four arXiv queries and three web searches: no earlier result on the seven cases.
* *Programs:* own run on 30 December 2026: outputs as in the paper (P3 983, P4 29, R1 2097, R4/R5 2867, R6 19386 boxes, 0 failures; W_1'' <= -4.788, W_S/S <= -0.049, Omega(0) = -1.0008e-5).
* *Own tests (floating point, own code):* k_R, k_w, C_w and the numbers of Remark 3.7 from the definitions; C_*, phi_D, C_D with 30 digits; (R1) maximum -0.0147, (R2) -1.0008e-5 at S = 0, (R3) -6.63, (R4) -0.108, (P3) -0.00173, (P4) -0.00196 on random points or grids; hill climbing among polygons with 5 to 16 vertices for all seven quotients (the largest values are 0.4 to 1.5 percent below the constants) and random polygons in the unit circle for Theorem 1 (60000 trials, about half of them with the circumcentre 0): no value above a constant.
* *Formal points:* author, pdfauthor, acknowledgment sentence, no other names, no e-mail address, no undefined reference.
* *Not used:* the report of the other auditor was not opened.
