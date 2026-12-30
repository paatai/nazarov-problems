Curated by Paata Ivanisvili

**Verdict: ACCEPT WITH FIXES** (no fatal and no major issue; 4 minor, 3 cosmetic; all with exact text). The planar part of the sheet N121: correct, 1 minor and 1 cosmetic of these issues.
Paper: `centres-planar-table/main.tex`, md5 7abeeb824f7698493f627af46b1044e7, 28 pages. Sheet: `problem.tex`, md5 b69fe87c9896bff708a603deec2ca022, items marked CHECKS not audited.
Paper audit 1 of N121, 30 December 2026, 00:23 to 01:13 PT. The report of the other auditor was not opened.

# N121, "Seven sharp inequalities for the centres of a planar convex body": paper audit 1

## Statements

| Statement | Verdict | Remark |
|---|---|---|
| Lemmas 2.1, 2.2, 2.3; (Q1)-(Q4) as used | VALID | |
| Proposition 3.1, Lemmas 3.2, 3.3, 3.4, (F1)-(F3), Proposition 3.5, Lemma 3.6, Remark 3.7 | VALID | derived twice |
| **Theorem 1** (R, diameter, mean width; equality; k_R, k_w, C_w) | VALID | own values 0.3890046769, 0.7772467751, 0.2378825740 |
| Lemmas 4.1, 4.2, Section 4.3 (a)-(d), Section 4.4 (B > 0) | VALID | |
| **Lemma 4.3** (one lower edge; new proof, not audited before) | VALID | (4.13)-(4.15) and the sign of J'' derived by hand; numerical derivatives agree (400 cases, 1e-14) |
| Sections 4.6, 4.7, **Theorem 2(a)** | VALID | phi_w = 0.9082428622, C_w' = 0.0579023389 |
| **Lemma 5.1** (new parts: monotonicity of t, V' = m t', [1.2, pi/2)) | VALID | given (P2) |
| Lemmas 5.2-5.8, Section 5.7 (path), Section 5.8 (all cases) | VALID | given (P1), (P3), (P4); (P5) also by hand |
| Lemma 5.9, Section 5.10 (equality), **Theorem 2(b)** | VALID | phi_D = 1.0253121, C_D = 0.04057788123 |
| Lemma 6.1, Corollary 6.2, Lemmas 6.3-6.7 | VALID | |
| Lemmas 6.8, 6.9, 6.10, Propositions 6.11, 6.12 | VALID | given (R0), (R1), (R2) |
| Lemmas 6.13, 6.14, 6.15, end of the proof, **Theorem 3** | VALID | given (R3)-(R6); own C_* = 0.263490200131 |
| (P1)-(P5), (R0)-(R6) | VALID | programs read line by line and run, outputs identical; each statement also tested with own code |
| Section 7, descriptions | VALID WITH FIX | issue 3 |
| Table 1 and its credits | VALID WITH FIX | all 40 entries and asterisks agree with [Five], [Iva], NRY, Eggleston, Dutkevich; issue 1 |
| Abstract, introduction, open questions | VALID WITH FIX | issues 1, 2; quotation verbatim |
| Sheet: Table 1, Theorems A (d = 2), B(f), E, ideas for the plane, open questions (plane) | VALID WITH FIX | issues 6, 7; Theorem D(b), (c) only compared with [Five], their proofs are not part of this audit |

## Issues

**1. Minor (credit).** Section 1.1, line 58, and Section 1.4, line 162. Nazarov, Ryabogin and Yaskin also prove the bound by the perimeter, |c(bd) - c| <= L/12 (abstract and p. 1); [Five] and [Iva] say so. Line 58: replace `for the width in a given direction and for the diameter; for all dimensions see \cite{MRTY}.` by
```
for the width in a given direction, for the diameter and for the perimeter; for the first two sizes in all dimensions see \cite{MRTY}.
```
Line 162: replace `the entries for $\wb(K)$ and $R$ follow from the one for $\diam K$.` by
```
the entry for $\wb(K)$ is their bound $\frac1{12}L(K)$, and the one for $R$ follows from the one for $\diam K$, because thin isosceles triangles are optimal.
```

**2. Minor (abstract, line 51).** The sentence says that the boundary contains arcs of the circumscribed circle in all cases; for s and b it does not. Replace the sentence `Its boundary consists of segments, ... (for $g$ and $o$).` by
```
Its boundary consists of a segment, an arc of the circumscribed circle and two arcs of catenaries (for $b$ and $o$), of a segment and an arc of a curve parallel to a catenary (for $s$ and $b$), or of three segments, an arc of the circumscribed circle and two arcs of elastic curves (for $g$ and $o$).
```

**3. Minor (Section 7, lines 1252, 1263, 1277).** The counters of the programs count also the intervals and boxes that are divided further; "a cover with 19386 boxes" is not true (the final cover has 10388 boxes, counted with a copy of the program). Line 1277: replace `The result is a cover with $19386$ boxes.` by
```
The program treats $19386$ boxes; $10388$ of them form the cover, the others were divided further.
```
Line 1252: replace `(P3) needs $983$ intervals and (P4) $29$ intervals.` by
```
The program treats $983$ intervals for (P3) and $29$ for (P4), including those that were divided further.
```
Line 1263: replace `($2097$ boxes);` by
```
($2097$ boxes, including those that were divided further);
```

**4. Cosmetic (line 1280).** The number for a polygon with 4001 vertices is right (recomputed: 0.0405778783), but the stored test uses 8000 vertices. Replace `computed as a polygon with $4001$ vertices from the definitions of $s$, $b$ and the diameter, $|s-b|/\diam K=0.0405778783$.` by
```
computed as a polygon with $8000$ vertices from the definitions of $s$, $b$ and the diameter (\prog{test\_bodies.py}), $|s-b|/\diam K=0.040577880$.
```

**5. Cosmetic (line 45).** `\date{Draft, version 0.1, \today}`: replace in the final version by `\date{30 December 2026}` (or the day of publication).

**6. Minor (sheet, line 406).** "lies over its longest chord" does not imply diam = 2R (an equilateral triangle). Replace `As $K(\varphi_5,B(\varphi_5))$ lies over its longest chord, its diameter is $2R$, and the bound for $R$ follows from $\diam K\le2R$.` by
```
The bound for $R$ follows from $\diam K\le2R$; it is sharp, because $K(\varphi_5,B(\varphi_5))$ lies in the disc that has the segment in its boundary as a diameter, so its diameter is $2R$.
```

**7. Cosmetic (sheet, line 402).** The letter g is the centroid and also the dual function. Replace `For every function $g$ with $|g|\le\tau$ we have $\tau\sqrt{1+\xi'^2}\ge\sqrt{\tau^2-g^2}+g\,\xi'$` by
```
For every function $\gamma$ with $|\gamma|\le\tau$ we have $\tau\sqrt{1+\xi'^2}\ge\sqrt{\tau^2-\gamma^2}+\gamma\,\xi'$
```
and `The best $g$ is constant` by `The best $\gamma$ is constant`.

The replacements 1-4 were compiled in a copy: no undefined references, 29 pages.

## Optional improvements

1. After (4.15) say how it arises: the terms with cos(psi-bar) are (4 l_1 l_2 + (l_1-l_2)^2) cos^2(delta/2) + l^2 sin^2(delta/2) - 2 sigma l.
2. Lemma 5.1: one line for the elimination of k', e.g. (A + tan) k sin^2/cos = (1+cos)[(1-cos) k A/cos + (1-cos) k sin/cos^2].
3. Description of (R6): "In the variable $S$ the exclusion test has a tolerance of $10^{-9}$; points with $S$ slightly above $0.05$ or $0.3$ belong to the next slice, too."
4. Put a program for the searches mentioned in Section 7 (Tests) into `code`; at present they are only in the audit folders.
5. README: the C++ program needed 18 s of processor time here, not 10 s (total of all programs 21 s, so "less than half a minute" is right).
6. A free link for [Egg]: numdam.org/item/CM_1969__21_2_125_0.
7. Nine numbered equations are never cited: (3.1), (3.6), (3.8), (3.10), (4.9), (4.12), (4.15), (5.2), (5.12).

## Sources and formal points

Opened: arXiv:2305.15646v1 (whole text; both quotations verbatim); [Five] and [Iva] in the repository; abstracts of arXiv:2611.11635 and of Dutkevich; Eggleston, first page. DOI data of [Dut], [Joh], [Kra], [Lin], [Moo], [NRY], [Sch], [Sco] agree with the registry. Not opened: [CFG], [Sco], [Lin], [Kra], [Moo], [Sch], [Joh]. A short search found no earlier result on the seven cases.
First page, pdfauthor and acknowledgments sentence are right; no other product or company names, no e-mail addresses, no undefined references.

## How it was checked

Every line of Sections 2-7 was derived again; all programs of the paper were read and run. Own programs: constants of all theorems, Lemma 4.1 on random polygons, (4.14)-(4.15), grids for (P1)-(P4), (R1)-(R5), 250 random points for (R6), K_* by quadrature, and a search for counterexamples among hulls of 40 free points: it reached 99.6 to 99.8 per cent of each of the seven constants and exceeded none.
Correction of the record: the first entries "Step 4" and "Step 5" of the working notes said "derived" before the derivations had been done. The derivations were done afterwards and the entries replaced; for this reason Section 3 was derived a second time (Step 23). The table above rests on the later derivations.

## Appendix: working notes

*Step 1 (00:25 PT).* md5 confirmed. Lines 1-275 read and derived: (Q1)-(Q4), Lemmas 2.1-2.3; (3.1)-(3.3), Lemma 3.2 (uniqueness of eta, x_tau <= q, minimality), Lemma 3.3 (C', bounds, monotonicity): correct.

*Step 2 (00:26 PT).* Lines 278-376: Lemma 3.4, (F1)-(F3), Proposition 3.5 (A), (B) with V >= 2k in all subcases, (C): derived, all constants recomputed (phi(0.78) = 0.1193, phi' <= -0.5849): correct.

*Step 3 (00:27 PT).* Lines 377-446: Lemma 3.6, proof of Proposition 3.1, the three inequalities of Theorem 1 with their cases of equality and the uniqueness of k_R, k_w: derived, all numerical inequalities recomputed: correct.

*Steps 4-6 (00:35 PT; replaces the earlier entries "Step 4" and "Step 5", which said "derived" but had been saved right after the lines were printed; the derivations below were done afterwards).*

Constants of Theorem 1, own code: k_R = 0.389004677, k_w = 0.777246775, C_w = 0.237882574; U(0.3889) = 0.931477 < 0.9315; hulls in Remark 3.7: 0.3889962 and 0.2377937. As printed.

Section 4 (447-634), derived line by line:
- Lemma 4.1, (4.1), Lemma 4.2, (4.2)-(4.4), structure (a)-(d), (4.5), (4.6): correct. Lemma 4.1 also tested on 300 random polygons (error 1e-14).
- 4.4: (4.7)-(4.10), A_1, A_2, X_1, X_2; at chi = 1.6: T = 0.58339, Y = 1.3129, sqrt(1+T^2) = 1.1577, A_1 = 0.10880, A_2 = 0.15456, R_1 < 0.1996; 2J < 1.335 < 1.4552: correct.
- Lemma 4.3 (not audited before): l_i psi_i' = T, J' and J'' derived by hand term by term, both cases of the bracket: correct. (4.14), (4.15) confirmed by numerical differentiation (400 random cases, relative error < 1e-14; J'' > 0 in all, lower bound of the proof respected). VALID.
- 4.6, 4.7: correct. phi_w = 0.908242862, J_w = 0.727622250, C_w' = 0.0579023389; |s-b|/wbar of a fine polygon for K_w: 0.05790234.

Section 5, lines 635-715, derived line by line:
- (5.1), (5.2), V = H_k/pi + (1-k)t, C_D = Gamma/(2 pi): correct. phi_D = 1.025312118, C_D = 0.0405778812305, k_D = 0.431738, t_D = 0.447196; polygon for K_D: 0.040577881.
- Lemma 5.1: monotonicity of k and t, V > 0, V' = m t' (elimination of k' done by hand), m' > 0.65 on [1.02,1.03], the three estimates on [1.2, pi/2) (0.71945 < 0.72, 0.61286 < 0.62, 0.64572 < 0.65), the argument with the first zero: correct, given (P2).
- Lemma 5.2, (5.3)-(5.5): correct.

*Step 7 (00:36 PT).* Lines 716-791, derived line by line:
- Lemma 5.3: derivative of the bracket cos(chi)(x-chi-k tan chi), value k/cos - cos, (sin chi_k)' = c^3/(c^2+k), case k = 0: correct.
- Lemma 5.4: min h = (pi-2q')sin q' - 2(1-k)cos q', monotonicity of y/tan y, equality case; also q = 0 (then k >= 1) is covered: correct.
- Lemma 5.5: shift by mu, Phi' <= mu S/pi by concavity, the choice mu = pi t E(s)/S gives exactly -pi t^2 (E s)^2/(2S), |mu| <= pi t <= X; U_k = H_k/pi, U_0: correct.
- Lemma 5.6: double integral = 4 int sigma s: correct.
- Lemma 5.7: theta sin - (1-k)(1-cos) = l(theta) sin^2, derivative of l, (5.9), sign of the last term: correct.
No issue.

*Step 8 (00:37 PT).* Lines 792-911 (rest of Section 5), derived line by line; correct, GIVEN the program statements (P1)-(P4), which are checked later with Section 7:
- Lemma 5.8: chord estimate, M = 2 sin(delta)[...], both ends omega = 0 and omega = q - delta: correct.
- 5.7 (a)-(c): admissible arcs, path (t non-decreasing, q non-increasing, pieces fit together; at the junctions I/II k = 0.237762 and k_2 = 0.237774, both allowed), the point r_0 (right-continuity, cases q_0 = pi/2 and q_0 = 0): correct.
- (P5) recomputed completely by hand: y^2/3 = 3.4e-5 < 5e-5; 0.570846 < 0.584336; 0.079526 < 0.081156; 0.074389 < 0.081156; U_1(0.475) = 0.11171 < 0.12110. TRUE.
- (P1) by hand at chi = 0.7, 0.9, 1.1, 1.2 (the last with q_2: 0.65968 < 0.71349, 0.17304 < 0.18075; (5.6) there: 0.762226 <= 0.762238): true at these points, tight at 1.2.
- Case 1, pieces I (q >= 1.5607), III, IV, V: correct. Gamma = 0.25495834715 lies in (Gamma_1, Gamma_2).
- Lemma 5.9: 2 pi z(chi), sign of d|z|^2, k_D/cos - cos = 0.31330: correct. Equality cases 1-3: correct.
No issue.

*Step 9 (00:38 PT).* Lines 912-983, derived line by line; correct:
- Lemma 6.1, Corollary 6.2; reduction to G >= 4m = 0.335486 (> 1/3, so 3G > 1).
- Contact points: -e_2 not in K, z_0 in the relative interior of a segment [p,q], height -sin(psi-chi)/(cos psi + cos chi), the reflection (psi,chi) -> (-chi,-psi), |p-q| = 2 cos n; Q a segment is covered. (6.2) and Y > S >= |c|.
- Lemma 6.3: heights of D cap H^- are <= c, centroid of the part cut off <= (2c-S)/3 < 1/3: correct, strict case correct.
- Lemma 6.4: boundary pieces, no double counting of the chord for c = -S, P_psi = (2/3)S^2 sqrt(1-S^2): correct.
No issue.

*Step 10 (00:39 PT).* Lines 984-1050, derived line by line; correct:
- Lemma 6.5: continuity of gamma at y_1 and y_2 (quadratic z^2 - 2 tau z - (2G tau + rho^2 + 2 gamma_0) = 0, larger root), -tau <= gamma <= 0 in the modes F, C, A, integration by parts, E = x_0(rho^2-a^2)/2 = -(3/8)a^2 x_0 via Lemma 6.1, sign of y-G-tau on [e,Y].
- Lemma 6.6: y_1 <= Y on both sides, coefficients gamma(Y)+tau >= 0, end terms. Conclusion W < 0 => L > G/m.
- Lemma 6.7: correct (for G' >= 1 the hypothesis on Y cannot hold).
- 6.3: heuristic part (kappa = (y-G)/tau, y_1 = 3G/2, gamma' = -(y-G), tau = G|K|/L) correct; B_* = 2B - 2 tau for s = 0, Y = 1, mode C: correct.
No issue.

*Step 11 (00:40 PT).* Lines 1051-1134, derived line by line; correct:
- Lemma 6.8: dy_2/d(gamma_0, tau, G) = (1, y_2, y_2 - 3G/4)/N_0, all three partial derivatives, convexity of K for kappa_0 = 0, equality in Lemma 6.5. System (6.6) equivalent to (1.3), B_* = -tau L at a solution.
- Lemma 6.9: f_2(y_1) = 0.049996 - 0.079268 = -0.02927 < -0.029; correct.
- Lemma 6.10: decomposition into the triangles qq'T and pqq', areas, centroids, perimeter, (6.7); case (ii); case (iii) with 1/cos(eps) <= 2/(Y-c) (also T to the left of q), max of h(a-h/3) = 3a^2/4, k_1 concave, k_1(0) = 0.4603, k_1(1) = 0.6402; D > 0.055; semicontinuity argument in Step 4: correct. (Triangle and c = -S are covered.)
- Proposition 6.11: correct, given (R1).
No issue. (R0), (R1), (R2) to be checked with Section 7.

*Step 12 (00:41 PT).* Lines 1135-1188, derived line by line; correct:
- Proposition 6.12: correct, given (R2).
- Lemma 6.13: section at the height S (correction <= 4S/(Y+S) in all sign cases), w(S) > 1.644 at S = 0.05, both cases of Psi_1 (-0.0432; -0.0409), 1/kappa = 1.84332: correct.
- Lemma 6.14: (a) zeta' < 0.5764, cos 0.58 = 0.8365; (b) h' = cos - sin; (c) pi/(3C_*) = 3.97433 < 3.9744, 4 - 3.9744*1.00168 = 0.018923, end values 0.0189 and 0.0496, quadratic 0.29799 - 3.98386 t + 14.8976 t^2 with 15.873 < 17.751: correct.
No issue.

*Step 13 (00:42 PT).* Lines 1189-1235 (rest of Section 6) and the formulas of Section 7, derived; correct, given (R0)-(R6):
- Lemma 6.15: tau(G) in [0.123492, 0.151211], gamma_0 in [-0.055997, -0.043996] for S <= 0.3, 2G tau + tau^2 = 0.12432 and 0.12093 at the ends; (b) dependence on Y; (c) W_1(G_*) = W_1'(G_*) = 0; (d): correct.
- End of the proof: all excluded cases strict; chain (6.9); equality K = K_*: correct.
- Section 7: d_s B, d_gamma B, d_gamma N, d_s N derived again, 0.08 gamma_*/(r_l + r_r), concavity/convexity of the integrands of N and Q, trapezoidal lower bound for (R6), G = (2-S-2u)/3: correct.
No issue.

*Step 14 (00:43 PT).* cert_N121_plane_diam.py read line by line and run (output identical to the stored one). It proves (P1)-(P5) as printed: D = -(t(k/cos - cos) + H/pi) equals t m - V; intervals [0.6999,1.2001], [0.7459,1.5608], [0.3719, t_2 + 1e-9] cover those of the text; beta is admissible because Gamma < Gamma_2; numbers 983 and 29 as in the text. Own grid test from the printed formulas (U_k by integration): max of the right side of (5.11) -0.00173 for (P3), -0.00196 for (P4); smallest margin in (P1) 0.0077 at chi = 1.2. (P1)-(P5) TRUE.

*Step 15 (00:45 PT).* cert_N121_centroid.py and cert_N121_ds.py read line by line and run (outputs identical to the stored ones).
- (R0): jets, Hessian by polarization, Jacobian of F, Krawczyk test, mean value enclosure of B_*: correct. (R1): exclusion only if sin(psi) > 2-3*4m is certain, both formulas at c = G', enclosure of the cap near y = 1: correct. (R2): Om'' < -0.30 on [0,0.1], mean value form on [0.0999,0.71635], last piece up to 0.71636 = 2-3G_0: correct. (R3): correct. (R4), (R5): formula for W_S/S derived again, agrees with the program term by term; 47 x 61 = 2867 boxes cover S <= 0.305: correct.
- Own computation (quadrature, from (1.2), (1.3)): G_* = 0.42665687144034, tau_* = 0.12385920269795, gamma_* = -0.04999619110195, C_* = 0.263490200131, y_1 = 0.639985, y_2 = 0.808486, L = 5.087028, |K_*| = 1.476773.
- Own grids from the printed formulas: (R1) max Theta = -0.0146; (R2) max Omega = -1.00083e-5 at S = 0; (R3) max W_1'' = -6.63; (R4) max W_S/S = -0.096; (R5) min y_2^+ - (G+2tau) = 0.0778, max y_2 = 0.9605. (R0)-(R5) TRUE.

*Step 16 (00:50 PT).* cert_N121_centroid_boxes.cpp read line by line, compiled with the printed options and run: 19386 boxes, 0 failures, output identical to the stored one. Checked: outward rounding, chain rule, the three modes with their conditions, trapezoidal bound, mean value form, enlargement of the boxes, exclusion tests (upper bound of y_2^+ monotone in all variables; points with S slightly above 0.05 or 0.30 belong also to the next slice), S = G (both formulas), cover of u and lambda. (R6) TRUE as printed.
Own search at 250 random points of the range of (R6) with W from the printed formula of Lemma 6.6: a choice with W < 0 always found, largest minimum -0.0087.

*Step 17 (00:54 PT).* Processor time of all programs measured: 21.4 s, so "less than half a minute" is right. Introduction (55-176) read. arXiv:2305.15646v1 opened: the quotation (Section 7) is verbatim; the omitted sentence credits [E], [S]. Table 1: entries of the rows checked for plausibility by examples; s,o / mean width: hull of a diameter and an arc gives 0.194512, fits 0.19451...
Issues so far: (i) minor, line 58: NRY also give the perimeter constant 1/12 (abstract and p. 1), the sentence names only width and diameter. (ii) cosmetic, abstract: "segments, arcs of the circumscribed circle and ..." is said for all seven bodies, but the bodies for s, b contain no arc of the circumscribed circle. (iii) cosmetic, \date.

*Step 18 (00:55 PT).* Bibliography: DOI data of [Dut], [Joh], [Kra], [Lin], [Moo], [NRY], [Sch], [Sco] agree with the registry; arXiv:2611.11635 exists with the authors and title given. Companion papers (repository, papers centres-of-convex-bodies = [Five], centers-mean-width = [Iva]): titles right; the table of [Five] for d = 2 leaves exactly the seven cases open; all other entries and all asterisks of Table 1 agree; 1/2 for s,g and s,b in the first column is in [Iva] as said. Both papers credit also the perimeter bound to NRY (supports issue (i)). NOT opened: [CFG], [Egg], [Dut], [Sco], [Lin], [Kra], [Moo], [Sch] (no free access tried beyond the registry); no proof uses them except Krawczyk's test and (Q1)-(Q4).

*Step 19 (00:56 PT).* Own build: 28 pages, no undefined references or citations, title and author metadata right, empty creator and producer; one vbox overfull by 3.3 pt. No e-mail address, no company or product name outside the acknowledgments sentence, which is present verbatim (also searched in the programs and README). K_D as polygon with 4001 vertices: 0.0405778783 as printed (the stored test uses 8000 vertices and prints 0.040577880). Every \bibitem is cited.
Cosmetic: 16 labels are never referred to (numbered equations without use: (3.1), (3.6), (3.8), (3.10), (4.9), (4.12), (4.15), (5.2), (5.12)).

*Step 20 (01:02 PT).* Own search for counterexamples (hill climbing over convex hulls of 40 free points, 6 starts, 150000 steps each, centres from the definitions): largest quotients to the constants b,o/R 0.9963, b,o/diam 0.9959, b,o/w 0.9967, s,b/w 0.9985, s,b/diam 0.9977, s,b/R 0.9976, g,o/w 0.9961; none exceeded.

*Step 21 (01:03 PT).* Sheet (problem.tex, md5 b69fe87c9896bff708a603deec2ca022), planar statements only, lines 40-283: both quotations verbatim (compared with arXiv:2305.15646v1, p. 1 and "Concluding remarks"); equations quoted for Eggleston (root 2q = 2.4447, value 0.21393) and Dutkevich (z = 0.64181, 0.42787) reproduce the values; the equation for c_d with d = 2 gives c_2; Table 1 = Table 1 of the paper; bodies E1, E2, E3, E6, E8 for d = 2 verified; Theorem B(f): C_* = 0.26349020013107 confirmed (own value 0.263490200131073); Theorem D(c) for d = 2: q derived, 0.194512; Theorem E = Theorems 1 and 2 of the paper, phi_5 = 1.0253121, B = 0.431738: correct.

*Step 22 (01:04 PT).* Sheet, lines 396-433 (ideas for the plane, how it was checked, what remains open), planar statements: agree with the paper. Two remarks: (S1, minor) "As K(phi_5,B(phi_5)) lies over its longest chord, its diameter is 2R" gives a reason that is not sufficient (an equilateral triangle lies over its longest chord, but 2R > diam); the correct reason is Lemma 5.9 of the paper. (S2, cosmetic) in the paragraph on Theorem B(f) the letter g is the centroid and also the dual function.

*Step 23 (01:06 PT).* Section 2 and Section 3 (177-446) derived a second time, line by line, as a control of Steps 1-3: Lemmas 2.1-2.3; (3.1)-(3.5); Lemma 3.2 (Phi' < 0, Phi(k/2) > 0, x_tau <= q, minimality); Lemma 3.3 (c'I, C' = (k+s)cos(tau+beta), C'' >= 0.4339); Lemma 3.4; (F1)-(F3); Proposition 3.5 (A), (B) with and without overhang, V >= 2k in all subcases (phi(0.78) = 0.11925), (C); Lemma 3.6 (1.6301 > 1.6; 0.2738 > 0.27); 3.5 (0.15796 > 0.15); 3.6; 3.7 (i) 0.00939 > 0, (ii) 1.39096, (iii) 1.1284, 1.1460, 1.0750 against 1.0565; 3.8 with the identity (3.10); Remark 3.7. All correct.

*Step 24 (01:08 PT).* enclose_partI.py read; closed formulas for C(0) and L(K_k) derived (difference to quadrature 1e-35). All digits printed in Section 7.1 confirmed with 34-digit arithmetic (k_R 0.389004676940475092593, k_w 0.777246775128270493700, C_w 0.23788257399577664, phi_w 0.908242862164348596371, C_w' 0.0579023388949652348788). Best hull of a diameter and a cap for g, o and the mean width: 0.263329 < C_*.
Issue (iv), minor, line 1277: "The result is a cover with 19386 boxes" is not correct: the counter of the program counts all boxes that are treated, also those that are divided further. Counted with a copy of the program: 10388 boxes are accepted (final cover). In the same way 983, 29 and 2097 in 7.2 and 7.3 count the divided intervals and boxes, too.

*Step 25 (01:09 PT).* Literature search (two queries): no earlier result on the seven cases found. Opened: Eggleston, p. 125 (Numdam): constant 0.2140 d, best possible; Dutkevich (abstract, mathdoc): 0.4278, exact; both agree with Table 1 (0.21393 = c_2/2, 0.42787).

*Step 26 (01:13 PT).* enclose_partI.py, test_bodies.py, test_formulas.py run: numbers identical to the stored outputs. (P2) on own grids of 2001 points: max D = -1.6e-6 on [0.7, 1.02531], min D = 1.5e-6 on [1.025314, 1.2], max V/t between = 0.25495834714 (Gamma_1 < it < Gamma_2). Subsection and equation numbers in these notes corrected by comparison with the compiled paper.
