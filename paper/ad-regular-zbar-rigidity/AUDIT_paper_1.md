Curated by Paata Ivanisvili

# Paper audit 1: `paper/ad-regular-zbar-rigidity` (N053)

**VERDICT: ACCEPT WITH FIXES.** The proof is complete and correct: I found no fatal and no major problem. For the paper there are three minor points (1, 3, 4) and one cosmetic point (2), each with an exact replacement text; issue 5 (minor) concerns the sheet only. No new check is needed after these changes.

Object: main.tex, md5 353c3a8be2f068a6774946d8cd5373af (read from EX/integration/n053/paper/ad-regular-zbar-rigidity/; not yet in the repository). Start: Tuesday 29 December 2026, 23:08 PT. End: Tuesday 29 December 2026, 23:31 PT. The other auditor's report was not opened.

## Table of statements

| Statement | Result | What I did |
|---|---|---|
| (2.1)-(2.4), (2.5) | VALID | every estimate derived again |
| uniqueness, rescaling (2.6), Lemma 2.1 (line) | VALID | jumps, rotation, poles computed |
| Lemma 2.2 (bound for u) | VALID | test function computed |
| Lemma 2.3 (limits; D3) | VALID | constant C_0 unchanged: yes; uniform L^p bounds, convergence of lambda_k checked |
| 2.5, forms (2.7), (2.8) and the law (2.9) | VALID | closedness and the exact term computed |
| Corollary 1.2, proof | VALID | means over discs, end point eps = diam E, T(1) with odd kernel |
| Lemmas 3.1-3.3 (support, Jordan domains, exponential type) | VALID | blow-up applied twice; D_b'(0) = 2 pi i nu(D); constant 3 in the bound by T(2r) |
| Lemmas 3.4-3.6 (flat length, Q_Lambda, lifts) | VALID | limit measure in K has connected complement, so C' = 0 is excluded; maximal lifts converge |
| Lemmas 4.1-4.5 (ends, limits of lines, structure, unbounded height, two ends) | VALID | uniqueness of the ray for generic phi; Rado with F = exp(e^{i phi}C); strict inequalities survive the limit |
| 5.1 (choice of parallelogram, z, ends, half-plane), Lemmas 5.1-5.3, definition of M_0, zeta_j | VALID | order of the choices consistent; Z is finite and non-empty; omega locally constant on E and at infinity |
| Lemma 6.1 (Y compact, omega-tilde), 6.3 (cycle b'), Lemma 6.2 (integers), Lemma 6.3 (main term) | VALID | orientation at the windows, same numbering of windows and valley lines, sign of J, Rudin 13.5 with Y_1 non-empty |
| 7.1 (half turn), Proposition 7.1 (sign), Lemma 7.3, Proposition 7.4 (gamma is a polynomial) | VALID | term by term: n = -1 forces omega = 1, n = +1 forces omega = 0; Watson with first exponent l_0/m; sectors with opening < pi |
| Lemma 8.1 (D2), Lemma 8.2 (D1), (8.4)-(8.6), end of the proof of Theorem 1.6 | VALID | injectivity and measurability; kappa >= d+1/m, so no boundary term at x = 0; Watson for S; identity holds for all x > 0 by analyticity; real n_j^i used where stated |
| **Theorem 1.6** | VALID | |
| (9.1)-(9.3), Lemma 9.1 (gamma converges, Theta_t closed), Lemma 9.2 (boundary layers) | VALID | Morrey/Sobolev for p = 4; iteration with p generations |
| Lemma 9.3 (tame circles) and (9.4) | VALID | mean zero by oddness; increments bounded; Azuma-Hoeffding constants for complex martingales; measure 0.4-0.05-0.05 = 0.3; 2n kappa = 1/16 |
| 9.4, Lemma 9.4 (gamma is meromorphic, closed on admissible curves) | VALID | see issue 2 (t_1 <= 1) |
| 9.5 (small cells), (9.7), (9.8) | VALID | covering, W away from E, exponents 4 n kappa = 1/8 and Hoelder (4, 4/3) |
| Proposition 9.5 (moments) | VALID | d varpi = 0; sigma^{3/2-1/4-1} = sigma^{1/4}; |tau+N| < 2|N|+1 < 2n; D does not depend on sigma |
| 9.7, Steps 1-5 (D4, new end) | VALID WITH FIX (issue 3) | Cauchy formula with cells; signs in dq; jumps of C and u; p.v. integrals: log x and -log x; D >= 1/(2C_0) on every segment gives finitely many chords |
| **Theorem 1.5** | VALID WITH FIX (issue 3) | |
| 10.1 (atoms, kappa, (10.2)), (10.5) | VALID | partial fractions with additive w - j wbar; comparison with the truncated operator at eps = 4A_0 s_n |
| Lemma 10.1 (exterior sums), (10.6) | VALID | all four parts derived again |
| (10.7)-(10.9), Lemma 10.2 (divided differences) | VALID | induction: (m+1,p) from (m,p+1); m = 1 with both cases; number of choices of b at most M+1 |
| Lemma 10.3 (bounded densities) | VALID | f_m satisfies the hypotheses with q = m |
| Lemma 10.4 (drift) | VALID | conditional expectation of the quotient is 1; exactly one factor beta in the j-part; induction of the exponents |
| Lemma 10.5 (Menger, p_K) | VALID | computed by hand on the unit circle; collinear case; bounds -2 and 3 |
| Lemma 10.6 | VALID | non-fat triples: p_K >= 3c^2, also in the collinear case; S <= A mu + 5F/3 |
| Lemma 10.7 (fat triples; D6), steps (1)-(6) | VALID | angle at the shortest side >= pi/8; (5) with three separated discs; number of l and x for a given triple |
| Corollary 10.8 | VALID | V(R) finite, so it can be absorbed |
| Lemma 10.10 (divided differences, L^p) | VALID | I_{m+1}(beta) <= A I_m(beta+p-1), beta < 1/2 |
| Lemma 10.11 (law from divided differences) | VALID | derivation L = dbar + j d, L kappa = pi delta; index shift m -> m+1 |
| Lemma 10.9 (compactness), Claims 1, 2, conclusion | VALID | order of limits h, then N; bound of f_h(0), g_h(0); near-diagonal tuples by Hoelder; orders t^2..t^{M+1}; constants of C and u; same limit for all r_0, rho |
| Proposition 10.12, Step 1 | VALID | cases (i)-(iii); \|l-i'\| <= J; ancestor 2J generations older; V_{k,n} finite, then absorbed |
| Proposition 10.12, Step 2 (D5) | VALID, two lines to add (issue 4) | cubes to BMO by (D3); large eps; oddness |
| Proof of Theorem 1.4, **Theorem 1.4** | VALID | bounds for gamma_m from P_phi, Q_phi; diagonal sequence stays in W(mu); constant C_0 kept |
| **Theorem 1.1, Corollary 1.2, Corollary 1.7** | VALID (with issue 1) | |
| Quoted theorems, hypotheses | VALID | Mattila 6.2 and Falconer 3.2 (locally finite length); boundary bumping (compact connected set in the sphere); Rado (F continuous, 0 on E); Besicovitch (sigma-finite length, purely unrectifiable); Rudin 13.5; Phragmen-Lindelof (order 1, openings < pi); Watson (powers x^{l/m}); Vitali; Azuma-Hoeffding (real and imaginary part); Hytonen-Kairema; T(1), MMV and David on AD-regular measures |
| Section 11, items 2, 4, 5 | VALID | exponents; three lines at 60 degrees: u_+ + u_- = 0 on every ray, computed |

## Issues

**1 (minor). Definition of AD-regular, line 68-71 (1.1).** A point mass satisfies (1.1) vacuously, because diam supp mu = 0. For it T_K = 0 is bounded and the support is purely unrectifiable in the sense of the paper. So the sentence after Theorem 1.1 ("In particular, T_K is not bounded on L^2(mu) if mu is AD-regular and supp mu is purely unrectifiable") and the corresponding sentence of the abstract are false for it. *Replace* "is called \emph{Ahlfors--David regular of dimension $1$}, for short \emph{AD-regular}, if there is a constant $C_0$ such that" *by* "is called \emph{Ahlfors--David regular of dimension $1$}, for short \emph{AD-regular}, if its support has more than one point and there is a constant $C_0$ such that".

**2 (cosmetic). Section 9.4, line 975.** For Lemma 9.4 the set T_0 must lie in |t| < 2n. Lemma 9.1 does not say that t_1 is small. *Replace in Lemma 9.1 (line 897)* "There is $t_1>0$ such that" *by* "There is $t_1\in(0,1]$ such that".

**3 (minor). Section 9.7, Step 5, line 1086.** "By the translation invariance of $\nu$, $\dd_xu=\dd_xC=0$ on the strip between them." Translation invariance gives only $C(z+h)-C(z)=c\,h$ and the same for $u$, i.e. constant derivatives (see (2.6)); that the constants are 0 needs an argument. The claim is true. *Replace the sentence by* "The derivatives $\dd_xu$ and $\dd_xC$ are given by absolutely convergent integrals over $\nu$, by \eqref{eq:tails}, and the integral of the $x$-derivative of $K(z-\cdot)$ or of $1/(z-\cdot)$ over a horizontal line is $0$. So $\dd_xu=\dd_xC=0$ on the strip between them."

**4 (minor). Section 10.7, Step 2, line 1520 (D5).** The step from (10.16) to the $T(1)$ theorem is correct, but two standard points are not said: the sharp truncations have no standard kernels, and (10.16) is a statement on cubes, not on $BMO$. *Replace* "Therefore \eqref{eq:T1} and the $T(1)$ theorem of David and Journ\'e for spaces of homogeneous type \cite{DJ,Ch} imply that the operators $\mathcal C_\eps$ are bounded on $L^2(\mu)$ uniformly in $\eps$." *by* "Let $B=B(x,r)$, $x\in E$. By (D3) there is a cube $R$ of a size comparable to $r$ (or $R=E$) with $E\cap2B\subset R$. On $E\cap B$ the function $\mathcal C_\eps\one_{E\setminus R}$ differs from a constant by at most $A$, so \eqref{eq:T1} shows that $\mathcal C_\eps1$ is in $BMO(\mu)$ with a bound that does not depend on $\eps$. If the truncation is replaced by a smooth one, then the operator changes at most by a multiple of the maximal function, and the kernels are standard kernels, uniformly in $\eps$. As they are odd, the $T(1)$ theorem of David and Journ\'e for spaces of homogeneous type \cite{DJ,Ch} implies that the operators $\mathcal C_\eps$ are bounded on $L^2(\mu)$ uniformly in $\eps$."

**5 (minor, SHEET, not the paper). `problems/N053-.../problem.tex`, "Precise restatement" and the problem.** The sheet says that ||T_mu(1)||_inf < infinity off the support "is equivalent to the $L^2(\mu)$-boundedness of $T_\mu$". The source writes this too (p. 1, with a reference to Nazarov, Treil, Volberg), but for a fixed measure only one direction is true. Example: length on [0,1]. T_mu is bounded on L^2(mu), and T_mu(1)(-eps) = -log((1+eps)/eps) is unbounded. The paper is careful here (it calls the condition "slightly different" and proves the needed direction). *Replace* "The condition $\|T_\mu(1)\|_{L^\infty(\C\setminus\operatorname{supp}\mu)}<\infty$ is equivalent to the $L^2(\mu)$-boundedness of $T_\mu$." *by* "The condition $\|T_\mu(1)\|_{L^\infty(\C\setminus\operatorname{supp}\mu)}<\infty$ implies that $T_\mu$ is bounded on $L^2(\mu)$. (The source calls the two conditions equivalent. For a fixed measure the converse is false: for length on a segment, $T_\mu$ is bounded on $L^2(\mu)$, but $T_\mu(1)$ is unbounded near the end points. The answer below covers both conditions.)" *and in the problem replace* "(equivalently, $T_\mu$ is bounded on $L^2(\mu)$)?" *by* "(or, under the weaker condition, such that $T_\mu$ is bounded on $L^2(\mu)$)?"

## Quoted sources that I opened

- Jaye, Nazarov, arXiv:1307.3678: both quotations are verbatim (p. 2); their condition is ||T_mu(1)||_inf < infinity off the support, as the paper says; Theorem 1.1 and the failure of the principal values as described.
- Jaye, Merchan, arXiv:2103.01155: Theorem 1.1 (upper density positive and finite; all odd k) and the description of Huovinen's theorem (positive lower density) agree with Section 1.3 and Section 11, item 2.
- Chunaev, Mateu, Tolsa, arXiv:1803.02854, Corollary 2: AD-regular mu, t < -sqrt 2 or t > -t_0: agrees with Section 1.3. arXiv:1607.07663, Theorem 1 (t in (-2,-sqrt 2)) and Theorem 3.
- Hytonen, Kairema, arXiv:1012.1985, Theorems 2.2, 4.1, Remark 4.13: delta = 1/100 is allowed (96 delta <= 1), a_1 = 1/12, A_0 = 4; (D3) holds, even with s_{k+1} in place of s_{k+2}.
- Mateu, Prat, arXiv:1912.11257 (abstract, kernel P_{2k+1}/|x|^{2k+d}); Jaye, Nazarov, arXiv:1507.08329, Proposition 3.1; arXiv:1307.1156.
- Not opened: Huovinen's thesis and Huo01, the books (Christ, David-Semmes, Falconer, Mattila, Nadler, Rudin), David 1984, David-Journe, MMV, Melnikov, Chunaev 2017. Their statements are used in the usual form; I compared from memory only.

## Notes

- Numerical refutation tests. (a) Lemma 10.5: 20,000 random triples, formula for p_K correct to 2e-9, p_K/c^2 >= -2, and >= 3.17 for an angle >= 3 pi/4. (b) (10.2) with j^2 = 0: error 1e-14. (c) Three lines at 60 degrees: u_+ + u_- = 0 on every ray. (d) Sections 5 and 6 on measures with 6 random atoms, 12 configurations (program and output: `code_audit1/pass_test.py` in the folder of the paper; (a)-(c): `code_audit1/formula_tests.py`). M_0 is the highest critical point whose two ascending lines end on different sides of the line; n_j^i as in the paper. The ratio of D_b(re^{i phi}) (integral with high precision) to the main term of Lemma 6.3 tends to 1: at r = 45 the error is at most 0.04 in 11 cases and 0.12 in one case, where a second such pass has almost the same height (1.957 against 2.023). In all 12 cases there are higher critical points whose lines end on the same side; as the paper says, they do not contribute. So the choice of the pass, the orientation and the signs of the n_j^i are right.
- D7: Remark 8.3 is only an indication and not used; I see no error in it (a conformal martingale that is not constant converges to a given number with probability 0). D8: see optional improvement 1.
- D1, D2, D6: valid. D3, D4, D5: read twice; D3 and D5 are valid (for D5 see issue 4). D4: the only place where a sentence of the new text does not prove what it says (issue 3); the conclusion is right.
- Formal points: first page and PDF author are "Curated by Paata Ivanisvili"; the acknowledgment sentence is there; no other product names, no e-mail addresses; no undefined references or citations, no uncited entries; 32 pages; the three figures are readable and agree with the text (signs of n_j^i in Figure 3 checked).
- Sheet N053: Main theorem, Corollary K, Theorems F, G, Y, Z and the eight steps agree with the paper; "What remains open" agrees with Section 11. Only issue 5. (Issue 1 does not concern the sheet: there the upper bound is required for all r.)

## Optional improvements (not required)

1. The letter kappa has four meanings (a path in Section 3.3, an exponent in Sections 7 and 8, 1/(32n) in Section 9, 1/(w - j wbar) in Section 10). Rename at least the constant 1/(32n).
2. Section 9.7, Step 4, "By (2.1) only finitely many chords meet B(0,r)": add "since their densities are at least 1/|N| by Step 2". The upper bound alone is not sufficient.
3. After Corollary 1.2 say that the converse is false: for length on a segment T_mu 1 is not bounded.
4. Section 9.2, (D3): cite also Remark 4.13 of [HK].
5. Section 10.7, Step 2: (10.16) and Melnikov's identity give the bound for the total Menger curvature of mu on cubes directly; so the proof of MMV can be used without the T(1) theorem.

*Note of 29 December 2026, 23:43 PT (at the merge): six equation numbers in this report were wrong and are corrected ((10.16) instead of (10.20) in issue 4, and five numbers in the table). Nothing else was changed.*
