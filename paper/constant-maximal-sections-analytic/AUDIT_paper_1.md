Curated by Paata Ivanisvili

# Paper audit 1 of `paper/constant-maximal-sections-analytic` (problem N110), draft 1

**Verdict: ACCEPT WITH FIXES.** 0 fatal, 0 major, 5 minor (4 in the paper, 1 on the sheet), 2 cosmetic. No proof has to be changed.
`main.tex` md5 35d3a49bfc82dd3e3813aefd41149b2a, commit 210d5686e. 29 December 2026, 20:27-20:51 PT. The report of the other auditor was not opened. This is an automated reader.

## 1. Table of statements
Every proof was derived again by hand from the text; "test" = own program in `n110_paper_audit1_code/` (evidence only).

| Statement | Result | What was checked in particular |
|---|---|---|
| Lemma 2.3 | VALID | polar decomposition g = k exp(iX); t(gz) <= tau(g)+t(z) by (a) and the case z in the sphere; G_rho connected; SO(d) totally real |
| Lemma 2.5, (2.6) | VALID WITH FIX (cosmetic) | convexity on (-rho,rho), right derivative at 0; f_1 = 0 occurs in Section 7.1 (Issue 5) |
| Lemma 2.7 (a), (b), (c) | VALID | addition theorem on Q, p_k0 > 0, Schur's lemma for d >= 3, projection formula, exponent A; the new proof of (c) is correct: 2e^{-s}a_s e_1 -> nu, limit 4^k p_k0; test t1, t2 |
| Lemma 2.12 | VALID | holomorphic in g; linear part drops out also for complex b |
| Lemma 3.2 | VALID | counting of the steps, last step without growth, midpoint, constant sqrt 2 |
| Lemma 3.5 | VALID | d <= 6; d > 6: induction N(t_j) >= B_0 h_j^{-3}, order B_0 after B, d; N_* last; test t3 (d = 7, 9, 12, 20) |
| Prop. 4.1 | VALID | uniformity in t on [t_*, infinity): (4.4), c', (4.6) with 1/(2 sinh 2t) and second derivative O(cosh^{-2}2t); limits tanh t_i -> a in [tanh t_*, 1]; (iii), (iv); powers of N for all d; the set \|xi\|^2 > l; Fourier uniqueness; tests t1, t4 |
| Remark 4.10 | VALID | formula for V, d = 3,...,9: test t4; for small t a function with V(g_0) close to 0 and V(g_b) of full size was found, so the spheres g_b are really needed |
| Lemmas 5.1, 5.3, Theorem 1.3 | VALID | (5.2), test t1; osc argument with 1/4 - 2/16 = 1/8; order c_*, N_o -> B -> N_* -> m -> T_m -> rho_d |
| Lemma 6.4 | VALID | extension of s_j(A_f), delta^{-4}, spectrum n-k(k+d-2) for even k, delta^{-A-1}: the new bound of the inverse is correct |
| Lemma 6.7 | VALID | (6.8), (6.9), both Rouche arguments, order c_2 -> c_1; complex f on Q_r, r = 1, 0.3, 0.1, d = 3, 4: test t2 (constant in (6.9) at most 0.06) |
| Prop. 6.13 | VALID | uniqueness of the zeros for delta <= r; g in G_{rho-r} |
| **Prop. 6.15** (one author) | VALID | h_s is C^2; order s_1 -> eps_0; Brunn between the mean and s_*; relative error; functions that are only C^2, directions with V/eps^2 down to 10^{-7}: test t2 |
| **Remark 6.17** (one author) | VALID WITH FIX (minor) | determinant symbolically for n = 2,...,5 and three w; "not a ball" has no reason in the text (Issue 4) |
| Theorems 1.4, 1.5, Section 7 | VALID | normalization; t_i + h < rho; (7.2)-(7.6) with delta = 1/N; C_2 before B; N^p sup mu -> 0; limit function is odd, nonzero, without linear part |
| Corollary 1.6 | VALID | three lines bound with rho' -> rho |
| Props. 8.1, 8.2, 8.3 | VALID | gamma complex; degree 1 included; 8.2 uses 6.15 in all d |
| Prop. 9.2 (a), (b) | VALID | div div T = 0; all representations (brute force); (9.6)-(9.8), order J -> eta -> M; cell problem solved numerically for J = 4, 5: test t3 |

## 2. Issues
All replacements are in `n110_paper_audit1_code/fixes.diff` (each old text occurs exactly once; the patched paper has 19 pages, the sheet 13, no warnings).

**1 (minor), Section 1.2, comment (1), line 112.** False as printed: Propositions 6.15 and 8.2 are new for bodies that are only C^2.
Old: `We prove nothing new for bodies near the ball that are only smooth.`
New: `For bodies near the ball that are only smooth we prove no new case of Bonnesen's question.`

**2 (minor), abstract, line 53, and Section 1.5, line 137.** Proposition 9.2(b) proves that the gradient of g is almost periodic, not g itself (the numbers 1/|xi(nu)| are not controlled).
Old: `has nontrivial almost periodic solutions.` New: `has nontrivial solutions whose gradient is almost periodic.`
Old: `this equation has real-analytic almost periodic solutions that are not affine.`
New: `this equation has real-analytic solutions that are not affine and whose gradient is almost periodic.`

**3 (minor), Section 9, line 754.** More than Proposition 9.2(a) proves; there the derivatives are bounded and the gradient is almost periodic.
Old: `In two variables there are other solutions, but not if $m$ is linear.`
New: `In two variables there are other solutions, also with bounded derivatives and an almost periodic gradient; solutions of this kind do not exist if $m$ is linear.`

**4 (minor), Remark 6.17, lines 638 and 642.** The claim "K is not a ball" has no proof, and w = 0 must be excluded.
Old: `tends to $0$ uniformly on $Q_\rho$ as $\eps\to0$. In fact, let`
New: `tends to $0$ uniformly on $Q_\rho$ as $\eps\to0$. The body $K$ is not a ball, because $h_K$ is not the sum of a constant and a linear function: the coefficient of $y^3$ is $-\frac{\eps}{2n}\ne0$. Now let`
Old: `with every odd polynomial $w$ with $w'(0)=0$` New: `with every odd polynomial $w\ne0$ with $w'(0)=0$`

**5 (cosmetic), Lemma 2.5, line 192.** In Section 7.1 the even or the odd part of f_i may be 0.
Old: `if $f_1$ is a second function of this kind.`
New: `if $f_1$ is a second holomorphic function on $Q_\rho$; here $f_1=0$ is allowed, with $\mu_0=0$.`

**6 (cosmetic), `code/check_second_order_c2.py`, lines 2 and 3.** Old numbers. Old: `Proposition 6.6`, `Remark 6.7`. New: `Proposition 6.15`, `Remark 6.17`.

**7 (minor), sheet, (viii), line 300.** "If m(u) = <p,u>, there is no such g" is proved for bounded derivatives only, and the sheet does not mention this condition.
Old: `not affine, such that $\nabla g$ is almost periodic with mean value $0$ and such that for every unit`
New: `not affine, such that all derivatives of $g$ of order $\ge1$ are bounded, $\nabla g$ is almost periodic with mean value $0$, and for every unit`

## 3. Optional improvements
(a) Section 1.5: say what m is. After "Here $m$ is an odd function on the unit circle" add: ": $m(u)$ is the mean value of $\pa_u\varphi_0$ over $C_u$ minus its value at the point". (b) Section 7.2: before (7.6) say that N >= N_o for large i. (c) Sheet (viii): after the paper audits the last sentence
("checked line by line by one reader only") can be changed.

## 4. Sheet N110, changed parts
Header, (vii), (viii), "What remains open", credits, bibliography: they agree with the paper; Theorem (a)-(c), the consequence for the Hausdorff metric, the state of Lemma V and the quotation of [Gar26] are correct. (c) assumes the statement for all odd functions, the paper only for real ones; this is no contradiction. One fix: Issue 7.
The status "open" is stated correctly in the paper and on the sheet: Bonnesen's question is not answered, also not near the ball.

## 5. Sources
Opened: [NRZ13] (p. 2 and Theorem 1), [NRZ14] (Theorem 1), [GRYZ12] (Section 4), [BRS08] (introduction, Section 2), [Gar26] (p. 37); companion papers [CS] (Theorems A-D, Section 9), [BC] (Theorem 1.5), [CPMS] (Theorems 1, 3): quoted and described correctly. [ANRY23]: authors' version, Section 7, Problem 1 and the sentence "even in a small neighborhood of the unit ball": quoted correctly.
Bibliographic data of eight entries: Crossref. Not opened: [RYZ12], [MM96], [Hay74], [Mac38], [Gar06], [Gro96], [Sch14] (books and journals), [BIRS26] (the site refuses automated access; only the project's record of the quotation was seen).
Credits: Wiman, Valiron, Macintyre, Bergweiler-Rippon-Stallard, and the second proof are named; Short search on 29 December 2026 (five arXiv queries, newest first, and one web search): no result on Bonnesen's question near the ball and no later paper on it was found. So I know of nothing that is claimed as new and is known.

## 6. Work log
- 20:33 PT: first complete reading of main.tex (893 lines) done.
- 20:34 PT: all proofs of Sections 2-9 derived once by hand (group and polar decomposition, Lemma 2.7 (a)-(c), Lemmas 3.2 and 3.5, Prop. 4.1 with uniformity in t, Section 5, Lemmas 6.4 and 6.7,
  Props. 6.13 and 6.15, Remark 6.17, Section 7, Section 8, Section 9): no gap found so far. Next: numerical tests, sources, older papers, sheet.
- 20:39 PT: tests t1, t2 (n110_paper_audit1_code): (2.10) by exact quadrature (d=3,4,5) to 10^-14; (5.2) for d=3..8; (4.6) and (i) in 20000 cases each; Lemma 6.7 for complex f on Q_r, r = 1, 0.3, 0.1:
  |E(s_f)-V/2|/(eps r^-2 int|beta|^2) <= 0.06, no growth as r -> 0 (a first run showed growth; it was rounding in P-A and disappeared with a cancellation-free formula); Prop. 6.15 for functions that are only C^2;
  Remark 6.17 symbolically for general odd w. No violation.
- 20:44 PT: test t3: the list of representations in Section 9 is complete (brute force, J = 6); the cell problem (9.6) solved for J = 4, 5 (truncated), line means in 14 directions constant to 10^-13 on the solved frequencies;
  Lemma 3.5 for d = 7, 9, 12, 20 on four types of N(t) with N(T) = 10^9, 10^12: a good point with the gain exists.
- 20:44 PT: quotations compared with the sources: [NRZ13] p. 2 and Theorem 1 (d = 4), [NRZ14] Theorem 1 (all d >= 3), [GRYZ12] Section 4, [Gar26] p. 37, [BRS08] introduction and Section 2: correct. [CS] Theorems A-D, Section 9,
  [BC] Theorem 1.5, [CPMS] Theorems 1, 3: described correctly. [BIRS26]: the site refuses automated access; only the record catalog/recheck/E.md was seen.
- 20:51 PT: test t4 (Remark 4.10, order N^{3-d/2}, a function that needs the spheres g_b); short novelty search; fixes.diff built and tested; report completed.
