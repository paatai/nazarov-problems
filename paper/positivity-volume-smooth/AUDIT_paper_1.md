Curated by Paata Ivanisvili

# Paper audit 1: paper/positivity-volume-smooth/main.tex (problem N084, part (b))

**Verdict: ACCEPT WITH FIXES.** Theorem 1.1, Corollary 1.2, Theorem 4.2, Proposition 11.1 and all lemmas are correct as printed, with the printed constants, and the proofs are complete. No fatal and no major issue. Six small issues (four minor, two cosmetic), one of them on the sheet; replacement texts below.

main.tex read: md5 5d2ea16e4e096da46c2e8eec0a7229fc (31 pages, version 1, 29 December 2026, 19:04 PT). Sheet read: problems/N084-.../problem.tex, md5 68bf4e52100848c94e0dc3a419c536b4. Audit started 19:15 PT, first complete version 19:41 PT, last change 19:53 PT.

Not read before this text was written: reader_report_part1.md, reader_report_part2.md, targets/positivity-volume-smooth/, the report of the other auditor.

How the paper was read: main.tex line by line, twice, and the compiled PDF; every estimate was derived again by hand, every exponent and every numerical constant was recomputed; the main lemmas were attacked with short programs (Section 5). All twelve points of the list "What a paper auditor should attack first" in STATUS.md were checked; all of them hold.

## 1. Table of all statements

| Place | What I checked | Result |
|---|---|---|
| (2.1), Section 2 | necessity (contraction of D^2S grad S = 0 with the conjugate vector) and sufficiency (Lemma 13.1 with b = 1); exponent range r^2 < gamma/(1+gamma): the sum of the two second derivatives is N gamma t^{-gamma} r^{gamma-2}[gamma-(1+gamma)r^2] | VALID |
| Definition 4.1, remark on delta = tau^{1/m} | consistency of (P3), (P4) with later uses; c delta^{9/2} >= delta^5 | VALID |
| Lemma 5.1, (5.1), (5.2) | both cases of (a); the constant 1/(64n) is exactly 4 sqrt(n) s^{1/2} <= 1/2 | VALID |
| (6.1), Lemma 6.1 | exponents in units of 1/16: sigma w = 13, p: 28-13 = 15, second term 4-1+32 = 35, third 16-1+16 = 31, fourth 28-2 = 26, all > 24; the matrices with e_2 vanish on (xi,xi); (R4): 46+3 = 49 > 48 and 35/8 < 9/2; (R3): 18/16 < 21/16, sigma^2 w = s^{7/8}; volume C sigma | VALID |
| Lemma 7.1 | (7.1)-(7.3); map y: 1/300, 0.4+0.0015 <= 0.45; (7.4): max(b/2, s_1-b) >= max(s_1,b)/3; error (1/100+4 sqrt(n) s_1) beta <= beta/50; (7.5): 1/3-1/25 = 22/75; Step 3: 1/4-8/100 = 17/100; one plane for a whole cube uses only 2 delta_0 s_1 for D^2 phi_Q; (7.6): 2.4816 T; exactly two critical points; level set in N_F; (I4): 0.99-0.51 = 0.48 >= 0.404; (I5) | VALID |
| Lemma 8.1, Lemma 8.2 | parent argument, (8.1), type G(s_W), lower bound of s_W, all conditions on K and rho_0 one-sided; first cubes with the constant vectors | VALID |
| Section 9.1, 9.2, (9.1) | s_00^{7/8} = s_0; N(s_1', delta_0/2) => N(s_1, delta_0): 0.501+0.25 < 1; (9.1) for cells, ridge cubes, Whitney cubes (needs exactly rho_0 <= min(c_1/8, 1/C_2)) | VALID |
| Lemma 9.1 | Case 1: 1/8-1/16 = 1/16 and 2+23/112 < 5/2, e^{-X/16+X/40} <= e^{-X/32}, condition on s_0 free of eps; Case 2: 2/3+1/14 < 1, factor D^eps(1-c_1/2+C h(eps)) | VALID |
| Section 10.1, (10.1), (10.2) | inactive cubes stay inactive; J <= 1+log_2(1/delta)+1; volume; inheritance of the gradient bounds | VALID |
| Lemma 10.1 | contraction factors 2 q_c^2 <= 1/2 and 4 rho_0/c_1 <= 1/2; constants independent of j and delta | VALID |
| Section 10.3 (P1)-(P4) | all cases of a point x (no active cube; active cube without island cell; island cell); entering an island by at most tau; three kinds of cubes, boundary points; c_V = eps/70 | VALID |
| Remark 10.2 | subharmonicity across the islands, total mass 2 pi (1/2-8^{-1/2}/2), kernel in L^{3/2}, Hoelder | VALID |
| (11.1), Section 11.1 | Euler relation, |grad w_N|^2 = N^2(r^{2N-2}-w_N^2) (equality), Delta r^2 = 4-2(n+1)r^2 | VALID |
| Proposition 11.1 | statement against its use in Section 17 (r_- >= 1/6, r_+ <= 1/3, t_6 < 2t) | VALID |
| Section 12.1, (12.1)-(12.3) | T^t T = G for the block matrix; metric Euclidean at y = 0 and Sigma = {y' = 0}; the modified function \mathfrak r: vanishes only on Sigma, equals (s_0/N)|y'| for |x| <= 1/14, equals r for r >= 1/7; eta_0 = eta_0(n) | VALID |
| (12.4)-(12.6) | N F_t = Phi_* + H|y'|^{1/2}; H/N^{1/2} in (0.43, 0.62); sign of F_t - log on (0,2t] | VALID |
| Lemma 12.1 | Hessian in polar form; bracket 1/2-(3/2)r^2 >= 1/3 for r <= 1/3; perturbation relative to F_t'/r (also confirmed by finite differences, n = 3,4,5) | VALID |
| Lemma 12.2 | (12.7) at every b, also |b''| > 1 and balls that meet Q_0 (then c_3 <= 1/(4C_2) suffices); nearest points; contradiction with a second island; i = 0 | VALID |
| (12.8), (12.9) | N^{19/40}/4 >= N^{2/5}, N^{21/40} <= N^{3/5}, 1/100-1/5 = -0.19 < -1/6 < -1/40 | VALID |
| Lemma 12.3 | every regular centre falls into A, B or C; A: b^2 >= 0.2195 > 1/16, K ~ N \mathfrak r^{1/2}, constant margin; B: K in [cH tau^3, CH], losses H^{-2}tau^{-6} and 1/(N tau^2), margin c tau^2, K mu^3 >= c N^{11/40}; C: gradient ~ A_k d, sum of the two smallest eigenvalues >= c_0 A_k, K >= c N^{2 kappa}, constant margin; radii, supports and (c) in all cases; the constants \bar K_j do not depend on kappa | VALID |
| (12.11), (12.12) | 1-b^2 = Lambda/q^2; Hessian at the centre of normal coordinates | VALID |
| Lemma 13.1, 13.2 | compatibility <Ee,v> = <Ev,e>; bound without mu; nilpotent right inverse | VALID |
| Lemma 13.3 | eikonal and transport equations degree by degree; prescribed values; (13.3) term by term; Gaussian gap mu/8; exponents 2+J-eps(L-J)/2 and J-J_1; tail exp(-c K mu^3) | VALID |
| Lemma 13.4 | L_0 a_l^0 = 0; R_0 (degree in \bar Z, X_4..X_n; symbolic check n = 3,4); degree 3d+2; perturbation 2 kappa-2/5; telescoping; J_2, J_3 before kappa_0; the size q_* depends on J_2, J_3 only | VALID |
| Lemma 13.5 | gradient 2N^kappa; cubic term tau^{-1} H^{-1/2} N^kappa -> 0; quadratic form c_0/4, then c_0/8 | VALID |
| Proposition 13.6 | (W1) 3j/2+2j <= 4j+1, (W2) 3+3J/2-(D+3J+10) < -D; determinant +-K(1+O(1/K)); at saddles +-1+O(N^{2 kappa-1/10}); n+1 real functions in both cases; (W4) | VALID |
| Lemma 14.1 | barrier 1 <= B <= 1+32 s_0^2 = 9/8; 6N^2 > (9/4)N^2; mu_1 > 0; comparison both ways | VALID |
| Section 14.2, (14.1)-(14.4), Lemma 14.2 | n(5n+10)+2 = Gamma-6; d_N << tau; collars disjoint; (b) all four error sources; (c); (d) 2+2+2 <= 8, all three switches of the indicators | VALID |
| Proposition 14.3 | outside E_1: islands, r > t, 4N^{-3}; one point: 5n+9-(5n+10) = -1; net: nm+(n+1)(Gamma+1-B') = -1; Lipschitz step Gamma+8-m = -B'-1; the cases cover the sphere; B depends on n only | VALID |
| Proposition 15.1, (15.2)-(15.5), Lemmas 15.2, 15.3, Remark 15.4 | identities (also symbolically), powers of W cancel, order of J, D'; contraction; sigma_1 = beta_1^{n/(n-2)} for r < t_4'; determinant sigma_1^{n-2}; loss N^k; closeness N^{-P} | VALID |
| Lemma 16.1 | (16.2); Harnack in B(y_1, rho/4) with B_{4R} = B(y_1, rho); 2+2 Gamma < 2 Gamma+5; ball of radius 1/8; factor 2*8^n/omega_n | VALID |
| Lemma 16.2, Proposition 16.3 | rank argument; f'' = 0 needs N >= 2; trace-free K, (n-2)/(n-1); weak limit | VALID |
| Proof of Prop. 11.1, Lemma 17.1, proof of Thm 1.1 | order k, P -> J, D' -> D = D'+Gamma -> kappa -> N; c_V/40, /41, /84; nested balls; r^{(0)} = 1/6 | VALID |
| Corollary 1.2, Remark 1.3 | definition of alpha_n against [23, Thm 1.4] and [19, Thm 1.2] | VALID, see issue 1 |
| Section 18.1 | phi <= 1 on Omega, beta(D,u) <= N^{1/2}; quotation of [19, (5.1)] | VALID WITH FIX, issue 2 |
| Introduction, abstract, credits, references | see Section 4 | VALID, issues 3-5 |
| Sheet N084, part (b) | Theorem 3 (= Theorem 1.1), its proof in brief, credits, open questions; Theorem 4 only as a statement and outline: exponents recomputed, (3n-4)/8 for one sphere, beta^2 N^{n-1} = N^{-(n-2)/2} for many spheres, hence lambda^{-(n-2)/4} | VALID, issue 6 |

## 2. The twelve places of STATUS.md that no source text contains

1. Definition 4.1 (P4): the extra gap c_0 A_k follows from (I4) (0.48 a_1 against 0.404 a_1) and is used only in Lemmas 12.3 (Case C) and 13.5: correct. 2. Lemma 6.1, exponents: correct (table). 3. Lemma 7.1, radial potential in all variables: correct. 4. Lemma 9.1, end of the iteration: correct. 5. (P3) with constant scale and balls that enter an island: correct. 6. The function \mathfrak r: correct. 7. Lemma 12.3: correct. 8. Lemmas 13.4, 13.5: correct. 9. U, Gamma, B: correct. 10. Remark 15.4 (n = 2: conductivity 1, free density): correct. 11. c = c_V/84: correct, since N_j^{-c_V/41} = lambda_j^{-c_V/82+o(1)}. 12. Remark 1.3 correct; Section 18.1 correct except for the quotation in issue 2; Section 1.3 correct except for issues 3-5.

## 3. Issues

No fatal issue. No major issue. Line numbers are those of main.tex, except in issue 6.

**Issue 1 (minor).** Section 1.1, line 78, and the definition of alpha_n, line 104. The balls are arbitrary metric balls. [23] assumes that all radii are less than the injectivity radius (footnote 1 there), and [19, Theorem 1.2] is stated for geodesic balls. So "alpha_2 = 0 is the theorem of Nazarov, Polterovich and Sodin" is not literally true for the printed definition (it is true after a covering argument that is not mentioned). One sentence repairs this everywhere; the balls D_j of Theorem 1.1 satisfy the condition.

Line 78, replace `For a metric ball $D$ let $\frac12D$ be the concentric ball of half the radius.` by
```latex
For a metric ball $D$ let $\frac12D$ be the concentric ball of half the radius. As in \cite{NPS}, the radius of a metric ball is always assumed to be less than the injectivity radius of the metric.
```
Line 104, replace `and all metric balls $D$ in which $f$ has a zero in $\frac12D$.` by
```latex
and all metric balls $D$ for which $f$ has a zero in $\frac12D$.
```

**Issue 2 (minor).** Section 18.1, line 1324. The bound a max(beta,3)^{1-n} is proved in [19, Theorem 4.7 and (5.1)] for balls centred at a zero, with the doubling exponent of this ball. The printed sentence claims it for all small balls in question, with an unspecified beta. For a ball with a zero only in its half this is another statement ((5.1) uses the exponent of a smaller ball about the zero). The conclusion of the section concerns balls centred at zeros and is not affected. The remark on smaller balls also needs the exponent of the smaller ball.

Replace the two sentences `Mangoubi's bound \eqref{eq:mangoubi} follows from ... changes only by a constant factor.)` by
```latex
Mangoubi's bound \eqref{eq:mangoubi} follows from a bound in terms of the doubling exponent: if $D$ is centred at a zero of $f$ and its radius is at most a small multiple of $\lambda^{-1/2}$, then the fraction \eqref{eq:fraction} is at least $a\max(\beta(D,f),3)^{1-n}$ \cite[Theorem~4.7 and (5.1)]{Ma}. (If $\frac1{128}$ is not a small enough multiple, one applies this to a smaller concentric ball. The argument above gives the same bound for its doubling exponent, and the fraction changes only by a constant factor.)
```

**Issue 3 (minor).** Section 1.3, "Single nodal domains", line 127. "So a positive nodal domain that meets D_j ... has its maximum outside" does not follow from the sentence before it (a domain that leaves D_j can still have its maximum in D_j). It follows, for large j, from [7, Theorem 1.1] and Theorem 1.1: a ball of radius a lambda^{-1/2}(log lambda)^{-(n-2)/2} about a maximum point in D_j would fill at least the fraction c(log lambda_j)^{-n(n-2)/2} of D_j.

Replace `So a positive nodal domain that meets $D_j$ is thin inside $D_j$ and has its maximum outside.` by
```latex
So a positive nodal domain that meets $D_j$ is not contained in $D_j$. For large $j$ it attains its maximum only outside $D_j$, because otherwise the ball just mentioned would fill more than the fraction $\lambda_j^{-c}$ of $D_j$.
```

**Issue 4 (cosmetic).** Same paragraph. [6] is not only a parallel reference: its Theorem 1.1 improves the bound of [7] (loss (log log lambda)^{-1/2} for n = 3 and (log lambda)^{-(n-3)/2} for n >= 4). Replace `\cite[Theorem~1.1]{CM}; see also \cite{Ch}.` by
```latex
\cite[Theorem~1.1]{CM}; the unrefereed preprint \cite[Theorem~1.1]{Ch} improves the power of the logarithm.
```

**Issue 5 (cosmetic).** Section 1.3, "Nodal sets", line 125. The text says that the literature was searched up to 29 December 2026. A preprint of 22 December 2026 determines the order of the best exponent in the upper bound for the nodal measure for smooth metrics in high dimensions. It has no result on signs, but it belongs to this paragraph. After `and their survey \cite{LM}.` insert
```latex
 For large $n$ the order of the best power is determined in the unrefereed preprint \cite{XYZ}.
```
and at the end of the bibliography
```latex
\bibitem{XYZ}
L.~Xu, S.-T.~Yau and C.~Zhang, \emph{Nodal sets of {L}aplace eigenfunctions: sharp exponents in polynomial upper bounds for the {H}ausdorff measure}, unrefereed preprint, 22~December 2026, arXiv:2612.37358v1.
```

**Issue 6 (minor, sheet).** problems/N084-.../problem.tex, lines 214-215. "The metrics of Theorem 3 are round on an open set, so they are not real-analytic" is not a proof (the round metric itself is round on an open set). The paper has the correct argument after Corollary 1.2. Replace `The metrics of Theorem~3 are round on an open set, so they are not real-analytic, and there is no conflict with Theorem~1.` by
```latex
The metrics of Theorem~3 are round on an open set, and the eigenvalues $\lambda_j$ are simple. A real-analytic metric on $\mathbb S^n$ that is round on an open set is isometric to the round one, and all positive eigenvalues of the round metric are multiple. So the metrics of Theorem~3 are not real-analytic, and there is no conflict with Theorem~1.
```

## 4. Introduction, credits, references

* Question of the source: quoted verbatim ([23, Section 7.4]), and answered for smooth metrics, n >= 3, up to the exponent. The word "answer, up to the value of the exponent" is justified: upper bound [19, Theorem 1.2], lower bound Theorem 1.1.
* Opened and compared (arXiv versions): [4], [5], [6], [7], [9], [10], [15]-[17], [18], [19], [20], [21], [22] (versions 4 and 5), [23], [25], [26]. Theorem numbers, exponents and the two literal quotations are correct. [25, Prop. 2]: lambda is the frequency there, so -(n-1)/8 in the eigenvalue is correct; its second proof uses Sogge's L^p bounds and Hoelder's inequality, as stated.
* [2] and [3]: the site of the DOI refuses access, but public copies of both manuscripts could be opened (60 and 34 pages, dated 23 September 2026). All numbers quoted from them are correct: [2] Lemma 2.4, Section 3, Lemma 3.4, Section 4 (n = 3), Section 5, Section 6; [3] Section 3, Section 4, Lemma 5.1. The list of borrowed ideas in Section 1.4 is complete and fair. Neither text contains islands or a statement on the sign asymmetry. STATUS.md ("could not be opened") can be updated.
* [11]: Theorems 8.20 (B_{4R} contained in the domain) and 8.32 compared with the text of the book: correct.
* Companion papers [12], [13], [14]: the quoted theorems are there with the same hypotheses.
* Not opened: [1], [8] (used through [23, (1.3)] and [19]), [24] (used through [25]).
* All DOI records (volume, pages, year) checked: correct. Searches on 29 December 2026 found no earlier example of a power loss for smooth metrics.
* Formal points: title page, pdfauthor, acknowledgment, no names of companies or products elsewhere, no e-mail address, no undefined reference, nothing outside the margins.
* The lower bound a(log lambda)^{-n} lambda^{-(n-2)/4} in Section 1.3 is announced without proof and marked as such; it is not used.

## 5. Numerical and symbolic attacks (own programs, not kept)

* (6.2) for extremal Hessians of type G(s), gradients at distance 6s, ridges with gamma'' = -3/sigma, 80 digits, n = 3,4,5: trace/s^{3/2} >= 0.64 for s = 10^-16, 0.996 for 10^-32, 1.000 below. Holds.
* (7.4), (7.5): 20000 random configurations per case, |y| on all scales, n = 3,4,5, three values of s_1: minima 0.500 and 0.4976 (needed 1/3 and 1/4). Saddle: t_+ = 15.9 eps, a_2/a_1 = 0.494.
* Lemma 12.1: Hessian on the sphere by finite differences, n = 3,4,5: equality with 1/2-(3/2)r^2 up to 10^-5.
* Lemma 13.1: 20000 random matrices: Q P = 0, gap mu/2, |Q| <= 4.1 |Theta|.
* Symbolic: L_0 R_0 = 1 for random polynomials (n = 3,4), e^{-f} Laplacian(e^f a) = L_0 a, (15.2), (15.5).
* One complete generation of Part 1 on one cube of |y'|^{1/2} (n = 3, 4; s = 10^-24, 10^-32; exact 2-jets, 900-1100 digits): after the corrugation min S/s^{3/2} = 5.2 (needed 1/2), |grad - e_1| <= 0.5 s, |D^2| <= 0.93 s^{3/16}; in the cell with the island min (lambda_max+lambda_min)/s_1 = 1.00 (needed 1/4); saddle: eigenvalues -0.494, 1, 1(, 1) times A_q; F(y^-) < F(y^+); cubes W with a large K near the saddle are of type G(s_W). No contradiction found.
* Lemma 13.3 on random data (n = 3, random metric in normal form, random psi with margin exactly 0.05, L = 5, J_1 = 2): for z_1, z_2, z_3 all Taylor coefficients of degree < L of the eikonal and transport residuals vanish up to rounding (10^-10), and no solvability condition is violated.

## 6. Optional improvements

1. The labels (W1)-(W3) are used for Lemma 8.1 and again, with other meanings, for Proposition 13.6. Labels (U1)-(U4) in Proposition 13.6 would avoid confusion in Section 14.
2. Lemma 12.2: "for points x of the chart with |y''| < 3/2, y = y(x)".
3. Lemma 8.2: the condition rho_1 <= 1/(8 sqrt(n)) is never used.
4. Section 1.3, line 119: "namely on the first island" comes before the first island is defined. Better: `namely on the first island $I_0$, the tube around $\Sigma$ in Section~\ref{s:envelope}.`
5. Two companion papers say that for smooth metrics in dimension n >= 3 the question is open: paper/local-asymmetry-sharp, line 187, and paper/positivity-volume-analytic, abstract (last sentence) and line 157. Both should point to the present paper.
6. STATUS.md: the sentences on [2], [3] ("could not be opened") and on [11] ("quoted from memory") can be replaced: all quoted places have been compared (Section 4 above).

## 7. After the audit

Sections 1 to 5 were finished and saved at 19:42 PT (the last two tests of Section 5 at 19:49 PT). Only then I opened reader_report_part1.md, reader_report_part2.md and targets/positivity-volume-smooth/AUDIT.md. The 39 replacement texts of the two readers are all contained literally in the present main.tex; their verdicts agree with my table; they contain none of the issues 1-6, and I found nothing in them that is still open. I did not read the report of the other auditor.

Test build: main.tex compiles here to 31 pages without errors, warnings, overfull or underfull boxes. With the replacement texts of issues 1-5 the paper compiles equally clean (32 pages); the sheet with issue 6 compiles clean (9 pages).
