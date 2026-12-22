Curated by Paata Ivanisvili

# Paper reading 2 of version 2 — paper/mps-critical-length (and version 5 of paper/mps-inequality)

22 December 2026, 13:38 PT to 13:56 PT.

| Audited file | md5 |
|---|---|
| `/tmp/coord/drafts_N138/main.tex` (version 2, draft 2, 22 pages) | 5d9846e5246107d76584e208464498fb |
| `/tmp/coord/drafts_N138/mps-inequality_v5/main.tex` (version 5, 25 pages) | 83ac6764f12f88e8e2d1ee71665c07bd |

I also read draft 1 of version 2 (c91aa84d44210a609169afbc48392e84) completely; the parts of Section 9 that draft 2 takes over were compared with it line by line. I did not open the other reading. Context that I read: the README, the note on Theorem F, the sheet, `targets/mps-alternating-cosets/AUDIT.md`, `constructor_A2.md`, `audit_hostile_A2.md`.

## Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 4 in version 2 and 1 in version 5.**
All new statements are correct and all new proofs are complete. The three steps that had been checked only by their writer (N1, N2, N3 of the README) are correct. The multiplier V, which on the sheet had been read only by the recorder, is correct too (the bound on the sheet and the shorter one in the paper).

Scope: I checked everything that is new in version 2 and in version 5. Sections 2-8 are the text of version 1, which has two paper audits; I used Lemmas 2.1 and 2.6 and Remark 4.2 from there and did not audit those sections again.

## 1. The new statements

| Statement | Checked before | Result here |
|---|---|---|
| Theorem 1.9, Corollary 1.10 (Theorem E) | hostile audit, blind reconstruction (other proofs) | statement as on the sheet; proof complete and correct |
| Theorem 1.11, Corollary 1.12 (Theorem F) | hostile audit, blind reconstruction (other proofs) | statement as on the sheet; proof complete and correct |
| constant c_3(1-2 eta)^2/(1+Q) | recorder only | correct |
| last paragraph of Section 1.6 (what (1.6) implies) | writer only | correct |
| Lemma 9.1 (block functions give the inequality) | writer only | proof complete and correct, with the constant 2^{k_0+10}B^2 |
| Proposition 9.2 (weights 1/lambda, no density condition) | one proof, read by the recorder | proof complete and correct |
| Lemmas 9.3, 9.4, Proposition 9.5 | writer only in this form | proofs complete and correct |
| Remark 9.6 | in part in version 1 | correct; wording I2 |
| Proposition 9.7 (weights 1/lambda) | blind reconstruction, remark; sheet | proof complete and correct |
| Lemma 9.8 (Kadec, with proof) | known theorem | proof complete and correct |
| Question 10.2 and the three paragraphs after it | writer only | correct; wording I3, I4 |

## 2. What I checked, step by step

**Reductions.** Theorem 1.9: lambda_1 = 1, lambda_j <= (Q+1)j, p_{i+1}-p_i >= r_{i+1}-r_i >= kappa r_i >= kappa p_i/(Q+1). Corollary 1.10: r_i = 2^i-i, r_{i+1}-2r_i = i-1, lambda_j-lambda_1 < j+i-1 <= 2j. Corollary 1.12: the residues 0 and theta lie in an arc of length dist(theta,Z) < 1/2. All right.

**Lemma 9.1.** For k >= m-1 the terms add up to 16B eps 2^{-m}, for k <= m-2 to 4B eps 4^{-m} 2^{m-1} = 2B eps 2^{-m}; 18B eps 2^{-m} <= 36B eps/lambda; eps = 1/(72B). 288(1+2^{k_0+1})+2^{k_0+1} <= 866 * 2^{k_0} <= 2^{k_0+10}. T_k(+-1/2) = 0, so |T_k| is Lipschitz on R/Z, as Lemma 2.1 needs.

**Lemma 9.3.** The closed formula: the finite products are quotients of h; reflection for the junctions to the right of y; the sines telescope because q_i-g_i-q_{i-1} is an integer; what remains is the sine of the last zero before the next junction. Case 1: dist(y,Z) = dist(y,zeta_0+Z), also if y lies in a long gap. Case 2 (0 < x = q_{m+1}-y < 1): the product is x|g-x|h(1+x)h(1+g-x), with 1+g-x in (1/4,5/2). If y >= zeta_0, the quotient by dist(y,Z) is max{x,g-x}, between 1/8 and 3/2. If y < zeta_0, then g < x < 1, zeta_0-1 is in Z, and the quotient is between 1/4 and 3. Growth in the plane by the reflection formula and Stirling. Right.

**(N1) Junctions on the negative axis and Lemma 9.4.** The numbers p_i/rho and rho p_i have quotients >= rho^2, so [2^k,rho^2 2^k) contains at most one of them and one of the two intervals is free. The exponents add up to 0 for every i and to -2 for the eight added junctions. (9.3) fixes t_j' modulo 1, one after the other. All g lie in [1/4,3/2] (7/8 to 11/8, 5/4, and (1/4,5/4]). In Lemma 9.4: for |y| <= p_i/2 the logarithms cancel because (p_i/rho)(rho p_i) = p_i^2; for |y| >= 2p_i because the exponents add up to 0; the errors are summable by (9.8). Every junction q with |y-q| < c_0|y|/4 is among the remaining ones (checked for the three types), there is at most one, it is the nearest one, and its factor is exactly w(y). Right.

**(N2) The L^2 bound in Proposition 9.5.** The coset x+Z of the run Gamma_i gives an orthonormal basis of L^2(I). On the zeros between p_i and p_{i+1}-g_{i+1} the values are b_y or 0. All other points of the coset near the block lie on the other side of p_i or p_{i+1}, up to 1/4. |y-lambda| >= (2/7)(v+v_lambda): with u = |y-q|+|lambda-q| this is max{1,u-1/2} >= (2/7)(u+2), equality at u = 3/2. The two sums in the last display need only alpha < 1 and alpha > -1/2, in the quantitative form alpha <= 3/4, alpha >= -1/4. If y is near a third junction, then v >= c_1 2^k and the term w(y) covers it by (9.9) and (9.10). Right.

**(N3) Proposition 9.7.** Completion: f_1 = 0, n_1 = 1, the n_j are different, zeta_n = n for n <= 0; the centre is x_0+eta/2. A <= (1-2 eta)^{-1} by concavity. V: the poles are -(2M+m) and -(5M+m), |m| < M, two disjoint sets of negative integers. On 1/2+Z: for |xi| < 2M the terms m = -xi+r and m = -xi-r combine to (w_{-xi+r}-w_{-xi-r})/r, at most 2/M, and there are 3M values of r; so the sum is at most 6; for |y| >= 10M each sum is at most 4M/|y|. V >= 1/64 on the block. E = V S^ is entire, of type at most pi, E and yE are integrable. The bounds for T_k are read off from the values on 1/2+Z, where V has no pole, by Parseval's identity and the Cauchy-Schwarz inequality; the decay from 0 < V(y+l) <= M^2/y^2. This is right, and shorter than the proofs in the target folder.
The bound (11) on the sheet for all y < 0 (second reading, as the note asks): correct. The paired terms are at most (2j/M)/(j-1/2) <= 4/M for j < 3M and (j^2-1/4)^{-1}, whose sum is 2; so 12+2.

**Lemma 9.8 (Kadec).** Both Fourier expansions derived again; at t = 1/2 the terms of each kind have one sign; the coefficients are monotone in |delta| on [0,1/4]; sum 1-cos(pi L)+sin(pi L). The functional exists by the lower bound and gives S.

**Remark 9.6.** The generalized Hilbert matrix (1/(x+y+g)) has norm pi for g >= 1/2, so the smallest eigenvalue tends to 0. Right.

**Section 10.** For Lambda_{n,L} with theta in place of 1/2: lambda_j-lambda_1 = i(L+1)+theta_i+l-1 <= 2(iL+l) = 2j, so Q = 2. n = 2, L -> infinity: Hilbert matrix with g = 5/2. The sets with all gaps 5/3 have residues 0, 2/3, 1/3, which lie in no arc shorter than 2/3; no theorem of the paper applies when n and L are unbounded.

**Abstract, introduction, credit.** The abstract has 1912 characters and claims nothing beyond the theorems. The credit to Kadec, Lyubarskii and Seip, Nazarov, and McGehee, Pigno and Smith is fair. The claim of novelty is worded as "as far as we know".

**Version 5 of `paper/mps-inequality`.** The seven passages agree with version 2 above (numbers of theorems, conditions). Question 9.4(a) keeps the condition lambda_j-lambda_1 <= Qj; in (b) it holds with Q = G. One sentence is too broad (I5).

## 3. References

Lyubarskii-Seip: Crossref, doi 10.4171/rmi/224, 13 (1997), no. 2, 361-376. Kadec 1964 and Young (Chapter 1, Theorem 14): as cited in arXiv:2401.08042 ([24], [25], p. 36) and arXiv:2404.05469 ([17], [30]); I have not seen the two originals. The paper proves Kadec's theorem, so nothing depends on them.

## 4. Issues, all MINOR

Exact replacements; each old text occurs exactly once. `code_audit_v2_2/fixes.diff` (version 2) and `code_audit_v2_2/fixes_mps-inequality_v5.diff` (version 5), both for `patch -p1`, tested: no warnings, no bad boxes.

- **I1, Section 1.5, last paragraph.** "the answer is positive for such chains if the starting points of the runs grow geometrically" is not proved in this form: the theorem needs lambda_j-lambda_1 <= Qj, and it speaks of ranks. New: "The results of the next subsection show, for sets with $\lambda_j-\lambda_1\le Qj$ and a fixed $Q$, that the answer is positive for such chains if the starting ranks of the runs grow geometrically, and that it is positive without any condition on the runs if $\frac12$ is replaced by another number in $(0,1)$."
- **I2, Remark 9.6.** It is not said which of lambda, mu lies in which block, and the sign of lambda-mu depends on it. New: "If $\lambda$ in the $(i+1)$-st block and $\mu$ in the $i$-th block have the distances $x$ and $y$ from the ends of these blocks at the common junction, then ..."
- **I3, Section 10, after Question 10.2.** The constant for theta in place of 1/2 depends on theta (it tends to 0 for theta -> 1/2). New: "... with $Q=2$, with a constant that depends on $\theta$."
- **I4, Section 10, last paragraph.** For fixed n the answer is known (Proposition 6.1). New: "We also cannot decide whether there is a constant that does not depend on $n$ and $L$ for the unions of $n$ runs ..."
- **I5, version 5 of `paper/mps-inequality`, after Question 9.1, last sentence.** Sets without the condition lambda_j-lambda_1 <= Qj are also open. New: "What is missing, for sets with $\lambda_j-\lambda_1\le Qj$, is a dual function ..."

## 5. Numerical tests (own programs, evidence only)

`own_lemma9.py`: the quotient in Lemma 9.3 for 300 random sets of junctions; the quotient in Lemma 9.4 for 3, 10 and 25 runs, kappa = 1 and 1/2. The bounds do not grow with the number of the runs beyond a constant (logarithm between -4.8 and 13.4). `own_multiplier.py`: V for M = 1, ..., 4096: the two bounds for y >= 0 hold; for y < 0 the constant is 12.2.
