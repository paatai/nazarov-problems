Curated by Paata Ivanisvili

# Paper audit 1 of version 2: `reflectionless-growth-all-radii` (N055)

**VERDICT: ACCEPT WITH FIXES.** No fatal and no major issue; I found no gap and no counterexample. Six minor points (B1-B6), the others cosmetic or formal. No theorem, exponent or constant changes.
Object: `EX/n055_paper_v2_audit_version/main.tex`, md5 53bb060f0770029f07cab1d441039993, 47 pages. Start: Wednesday 30 December 2026, 03:36 PT; end: 04:15 PT. The report of auditor 2 was not opened. Automated reader.

**What the verdict means for the two parts that wait for a blind reconstruction.** I read every line of the case s = 2 (Theorem 4.1(b), Lemmas 4.7-4.9 with b = 0, Lemma 4.12, Section 8, Section 9) and of Section 10 ("no planes"), and I derived each estimate again. Both are VALID. This is a reading of the printed proof, not a blind reconstruction.

**The seven attack points of STATUS.md.** 1: Prop. 4.4 is right for both signs of kappa; [CI, Lemma 4.1] needs only 1 -+ kappa/2 >= theta and 2 + kappa - theta > 0, and [CI, Prop. 6.3] uses kappa only through sigma. 2: the limit kappa -> s-1 in Lemma 4.10 is right; the quotient of the multipliers has a positive minimum up to gamma = 0. 3: (H2) holds for s = 2, 3 with error C(N^{-s} + N^{-2s}). 4: Lemma 5.2 uses only (4.1) with A < 1, at centres. 5: (D2) and (6.1) are right. 6: A_D belongs to eps = 1/12 and to a constant C_f(d,s), and it is chosen before eps_*. 7: the constants of Section 10 have the order c_m, eta, (A_2, lambda_0), Lambda_0, (delta_0, omega_1), N_0, (N, omega_0), and then A_0, A_0', delta_3, (delta_4, K_1), (N, eta_0, c_6), r_4; there is no circle; Step 4 of Lemma 10.7 is right, and so is the crossing of the exponent m.

## A. Table of statements

| Statement | Result | What I did |
|---|---|---|
| (1.2), Table 1, comparison of exponents | VALID | g_1 - (2s-1)/3 has the sign of (11-3s)(s+1) for k = 4 and of (13-3s)(s+1) for k = 5; g_1 > s/2 for s < 3 |
| remarks after Theorem 1.2 (hyperplanes, convergence of (L3)) | VALID, one sentence to correct (B5) | hyperplanes: (L1) with A = s-k+1, (L2) iff kappa_- < -2(s-k+1) |
| (2.1), (2.4), (F1), (F2) | VALID | identity for h_kappa; constant 2C' >= C'/ln 2 |
| Lemma 2.1 | VALID | concavity of Gamma_eta; q = d/4 <= 19/4 < 5; numerically max S_l/pi = 0.958 for d = 19 and 1.001 for d = 20, so d <= 19 is sharp; the number quoted from [PG, 14.7] is at most 1.505 < pi/2 |
| Section 3: (3.1)-(3.8), Lemma 3.1, Lemma 3.2 | VALID | independence of delta; expansion of F; all inequalities (3.4); algebra in (a); Q_R = T_{4R}(z) - ... in (c) |
| Theorem 4.1, statement; condition (a) | VALID (proof below) | (s-kappa_-)/3 < 1 iff kappa_- > s-3; intervals for s |
| (F3), (F4) | VALID | compared with [CI], Lemmas 5.2, 7.1, Propositions 7.2, 7.3 |
| Proposition 4.2, Corollary 4.3, case (a) of Theorem 4.1 | VALID | all three steps derived again: N_0 against N_1, Hardy with 0 < 2-kappa < 2, choice of j, geometric sums, absorption; far terms of D(z,R) |
| Proposition 4.4 (two kernels, both signs of kappa; attack point 1) | VALID | every estimate of [CI, Lemma 4.1] done again with w = min(u,1/u)^theta; [CI, Prop. 6.3] uses kappa only through H_eps < infinity (2s+kappa = s+s' > 0) and through sigma; t^{sigma-1/4} in (iii) is right |
| Lemma 4.5 (multipliers) | VALID, one phrase wrong | (i): a_1 = (s_+ - s_-)/4 is not bounded away from 0; see B1. (ii): all four regimes checked |
| (4.12), Corollary 4.6 | VALID | s - b = k-1 or s-2+2e_0; s - b/2 not an integer; dominated convergence |
| Lemma 4.7, Proposition 4.8, Corollary 4.9 | VALID | (F5) compared with [SO, Thm 1.3]; trivial case m_0 = 0 not mentioned, see B11 |
| Lemma 4.10 (one centre; attack point 2) | VALID; B4 (use of (C)) | formula for q_0/h_0 derived from [PG, 14.12]; for gamma = 0 the phase is pi/2 - S_0; the quotient tends to (tau - b + 2 b sigma)/tau > 0 at infinity |
| Proposition 4.11 | VALID | exponent 3s - Lambda_1 in Case 1 and s^2 + 2 s eps - eps Lambda_1/2 in Case 2 confirmed |
| Lemma 4.12 (hole filling), cases (b), (c) of Theorem 4.1 (attack point 3) | VALID | summation by parts; order N, then gamma; three cases of (H2) with N >= 16; A = min{s/3,1} - gamma |
| Lemma 5.1, Lemma 5.2 (attack point 4) | VALID | choice of r (maximal up to a factor 2), order epsilon, then C_7; the points of B(x,2r) and B(x,t) are centres; only (4.1) with A < 1 is used |
| (5.6), (5.7), Proposition 5.3 (thinness) | VALID | signs in (3.3), convexity inequalities, order C_1, c_1, C_2, T; constant (5/8) c_s C_2 >= (1/2) c_s C_2 |
| Proposition 6.1 (blow-up; attack point 5) | VALID | choice of r_j; J_j -> infinity from s > lambda; (6.3) for centres z = r_j p' on the support, abs(z) <= t_#/2; scaling of h_kappa gives (E(rho r_j)/E(r_j))^3 rho^{s-kappa}; mass near 0: 1/2 - 1/4; tail C l^{-lambda} + C T^{-eps_4}; (6.1) from D(0,R) <= C E(R) |
| Corollary 6.2, (6.6) | VALID | all cases of kappa_- checked, including s = 2, 3 |
| Theorem 6.3, (6.8) | VALID (depends on Theorems 1.2 and 10.1) | algebra of g(s,A); (ii): eps_0 is chosen with s-1 before A is known, g(s,A) >= g(s,1) |
| Proposition 7.1 (improvement of (L2)) | VALID; B3 for its use in Theorem 1.2 | scaling; Prop. 4.4 in R^{n+1}; b_1 exists because kappa_e < 2 + min(kappa_-,0); absorption with tau_0 < theta/(12 C_0); the step jumps over kappa = 0 |
| 7.2 notation, (7.6), Lemma 7.2 | VALID | kappa_c = 2 alpha - 2 < alpha; constants c_3, c_4 |
| Proposition 7.3 (renormalized positivity) | VALID | I_x = (kappa'/2) int (w(y)-w(x)) abs(y-x)^{-s-1} dy, sign of both multiples; majorant in the three cases; lifting to R^{k+1} |
| Proposition 7.4, case kappa' >= 1/4 | VALID | Jensen with p_{2 sigma} |
| Lemma 7.5 (coefficients delta_nu) | VALID; B12 cosmetic | good pairs, order A_0, then (N, eta_0) independent of kappa'; atoms excluded by 2^{ki} against 2^{i/4}; linearization; tails l^{k-(2k+4)+2+1/2}; v^2 2^{n_0/4} = v^{7/4} |
| Proposition 7.4, case kappa' <= 1/4 | VALID | l_i = O(kappa'), kappa'^2 E(q) absorbed by e_kappa >= c kappa'^2; I_kappa <= C W |
| Lemma 7.6 (commutator) | VALID | m_1+m_2+m_3 = 1, m_1 >= (2/3) beta, m_3 >= 1/2 - beta; heat identity derived |
| Lemma 7.7, Lemma 7.8 | VALID | -6 zeta = kappa_- - kappa_c; gamma_0 depends only on k, s, kappa_*; induction in steps 2 gamma_0 |
| Lemma 7.9 (maximum principle) | VALID WITH FIX B2 | for s = k the bound of K_s*q near the diagonal needs the gradient of nu_sigma |
| Theorem 1.2 for s < k | VALID | exponent 1/2 - 2 beta + kappa_*'/2 = (kappa_* - 1)/2 > 0 confirmed |
| 8.1 positivity for s = k, points (1)-(4) | VALID | l^{2-kappa} and l^{-kappa}(1+log l) confirmed; factor s-k+kappa/2 = kappa/2 |
| Lemma 8.1, Lemma 8.2, Lemma 8.3 | VALID | kernel of d_i R_j; antisymmetry of R_j; powers of tau cancel; powers of 2: -1/2 - kappa/6 for i and j; C_8 independent of kappa |
| Lemma 8.4, Lemma 8.5 | VALID | J_u(S); u^{-zeta}; sigma^{-3 zeta}; order gamma_0, then zeta; Theta -> 0 gives the quantitative bound |
| Lemma 8.6, end of the proof for s = k | VALID | div K = -abs(v)^{-k-1}; C_13 and gamma_1 depend only on k, so kappa_* can be chosen afterwards; (i), (ii) of Lemma 7.9 |
| 9.2 first level, (9.1), (9.2), (9.3) | VALID | (5/6)(s-A) >= g_2(s,A) iff A >= 2/5; b and eigenvalues; no circle in the choice of C_f and A_D |
| Lemma 9.2 (effective far field) | VALID | both cases z, R against c_1 T/4 |
| Regime (D), (9.4), (9.5) | VALID | S = t_3^{s+2}/t_2^{s+1}; exponent 2(s-A)/(2+A) - eps_*(s+2)/(2+A) |
| Regime (F): Lemma 9.3, Proposition 9.4 | VALID | min(ar,Z) <= (ar)^u Z^{1-u}; all powers T^{j eps_1} (j <= 10) checked; (5/8)T^{9 eps_1} - 9 T^{8 eps_1} |
| End of regime (F), choice of parameters, Theorem 9.1 with s = 2 (attack point 6) | VALID | (D1)-(D4); c_2 = 2/3 - 1/6 = 1/2, c_s = 1 for s >= 3; A_D (eps = 1/12) before eps_*; for s = 2 the gain comes from gamma in Lemma 4.12 |
| Remark 9.5 (s = 3) | VALID | A_D < 6/7; eps_* > 1/6 |
| Lemma 10.2, (10.2), Lemma 10.3 | VALID | 1+gamma <= b < 2; tail of D(0,rho); Q = 0 by doubling radii |
| 10.3: (10.6), definition, (10.7), (10.8) | VALID | exponents -(gamma - alpha_3) and -1-gamma+alpha_3 |
| Lemma 10.5 (no masses off the plane), Corollary 10.6 | VALID | De Giorgi iteration: beta' = (1-A)/(s-A), Lambda_2 = 1/beta' + s; distances rho 2^{-i-3}; condition on Lambda_0 |
| Lemma 10.7 (distances improve; attack point 7) | VALID | Steps 1-5 derived: identity for p^2 v; (10.11); order R, n; Step 4: identity for I_2, c eta tau^{-1-gamma} against a constant C_rho that does not depend on tau; Step 5: 2^{-1-alpha_2} < 2^{-1-alpha_1} |
| Lemma 10.8 (crossing below m), Lemma 10.9, Lemma 10.10, Lemma 10.11 | VALID | Prop. 7.1 with n = m < s: all five conditions; entropy identity; Z(t) <= C t^{-eps/4}; Chebyshev and covering; order epsilon, N_0 |
| 10.5: order of the constants, Lemma 10.12 (one block) | VALID | c_m, eta, (A_2, lambda_0), Lambda_0, (delta_0, omega_1), N_0; conditions (c) for the blown-up measures; Omega_i <= omega_n 2^{3 + 2 i_2 + alpha_1 i/16 - alpha_1 i} |
| Theorem 10.13, Theorem 1.3 | VALID | density doubles, contradiction to niceness |
| Lemma 10.14, Lemma 10.15 (crossing of m; attack point 7), Theorem 10.1 | VALID | exponent 12-4 = 8 for nu-bad pairs; formula for nu^{x',r,c}; c >= r^{1/2}; order A_0, A_0', delta_3, (delta_4, K_1), (N, eta_0, c_6), r_4 without a circle; b_1 = b |
| **Theorem 1.1** | VALID | from Theorem 6.3, Theorem 9.1 (s = 2, 4, 5, ...) and [CI, Theorem 1]; every pair (d,s) of the statement is covered by a row of Table 1 |
| Sections 1.3-1.6, Section 11, abstract | VALID with B6, B8 | every sentence compared with the theorems; numbers in Remark 11.1 and limits 8/7, 5/3 in Remark 11.2 confirmed |

## B. Necessary corrections (old text / new text)

**B1** (minor). Section 4.3, proof of Lemma 4.5(i), line 507 of main.tex. For l = 1 the number a_1 = (s_+ - s_-)/4 tends to 0 if s_+ - s_- tends to 0, and this is allowed in the lemma (it is used with kappa near 0 in Prop. 7.1). The proof of [CI, Lemma 3.1] covers this case: there a_l >= 0 is enough for l >= 1. Only the sentence is wrong.

Old:

```latex
for every $l$ the arguments of the Gamma functions that occur there stay in compact subsets of $(0,\infty)$, except for $a_0=-\frac12+\frac14(s_+-s_-)$, which stays in a compact subset of $[-\frac12,0)$.
```

New:

```latex
for every $l$ the numbers $a_l+M_1$, $a_l+M_2$ and $a_l+M_1+M_2$ that occur there stay in compact subsets of $(0,\infty)$, and $a_l=\frac{l-1}2+\frac14(s_+-s_-)$ stays in a compact subset of $[0,\infty)$ if $l\ge1$, and of $[-\frac12,0)$ if $l=0$.
```

**B2** (minor). Section 7.7, proof of Lemma 7.9, line 1354 of main.tex. The lemma is stated for k-1 < s <= k. For s = k the kernel is not locally integrable, and a bound for sup q alone does not bound K_s*q. With the gradient the printed estimate is true for all s.

Old:

```latex
By (L1) we have $\nu_\sigma\le C_\sigma\rho^{A-\lambda}$ on $B(0,2\rho)$ and $\nu_\sigma(B(0,2\rho))\le C\rho^{s-\lambda}$.
```

New:

```latex
By (L1) we have $\nu_\sigma+|\nabla\nu_\sigma|\le C_\sigma\rho^{A-\lambda}$ on $B(0,2\rho)$ and $\nu_\sigma(B(0,2\rho))\le C\rho^{s-\lambda}$. (The bound for the gradient is needed for $s=k$, because then $K_s*q$ is a principal value.)
```

**B3** (minor). Section 7.1, after Proposition 7.1, line 1031 of main.tex. Theorem 1.2 allows every kappa_- in (-2,2), also kappa_- >= 2(k-s). Proposition 7.1 needs kappa_- < kappa_e. The missing case is trivial, but it is not mentioned. (All applications in the paper have kappa_- < 2(k-s).)

Old:

```latex
So under the hypotheses of Theorem~\ref{t:L}, (L2) holds for all exponents smaller than $2(k-s)$, with constants that depend on the exponent.
```

New:

```latex
For exponents $\kappa_e\le\kappa_-$ the conclusion of the proposition follows directly from (L1) and (L2): we have $r^{-\kappa_e}\le\rho^{\kappa_--\kappa_e}r^{-\kappa_-}$ for $r\le\rho$, and the radii $r\ge\rho$ contribute at most $C\rho^{s-\kappa_e-3\lambda}$ to $h_{\kappa_e}(\chi_\rho\,\nu)$ if $\kappa_e>-2$. So under the hypotheses of Theorem~\ref{t:L}, (L2) holds for all exponents in $(-2,2(k-s))$, with constants that depend on the exponent.
```

**B4** (minor). Section 4.5, proof of Lemma 4.10, line 656 of main.tex. Section 2.3 says that only the conclusion of Lemma 2.1 is used and not (C) itself, and Remark 11.1 repeats this; but this proof uses (C) directly. Only kappa near s-1 is needed, and there (14.2) of [PG] follows from S_l < pi: for large l or eta and for small eta, l >= 1, Theta is small; for l = 0 and small eta Theta = arctan(eta/x_0) + O(eta); on compact sets use max S_l < pi.

Old:

```latex
By \cite[Lemma~14.4(a)--(c)]{PG} and \eqref{eq:C} the condition \cite[(14.2)]{PG} holds, and by \cite[(14.15)]{PG} and the remark after it
```

New:

```latex
If $\kappa$ is close to $s-1$, then the condition \cite[(14.2)]{PG} holds. This follows from Lemma~\ref{l:phase} by continuity and compactness, as in the proof of Lemma~\ref{l:mult}(ii); under \eqref{eq:C} it is also contained in \cite[Lemma~14.4(a)--(c)]{PG}, for all $\kappa<s-1$. By \cite[(14.15)]{PG} and the remark after it
```

**B5** (minor). Section 1.2, after Theorem 1.2, line 140 of main.tex. For the Lebesgue measure and s = k the integral in (L3) does not converge absolutely (the kernel is |y|^{-k} at infinity).

Old:

```latex
For $s=k$ the Lebesgue measure on $\R^k$ satisfies (L3), and the decay is necessary.
```

New:

```latex
For $s=k$ the Lebesgue measure on $\R^k$ satisfies (L3), if the integral is understood as the limit of the integrals over $\{|x-y|<R\}$ for $R\to\infty$; so a condition of decay is necessary.
```

**B6a** (minor (older papers of the project)). Section 1.4, line 149 of main.tex. Two final companion papers (N052) are missing. For these s Theorem 1.1 is empty.

Old:

```latex
For $1<s<\frac43+\eta_d$ with some $\eta_d>0$ there is no measure $\mu\ne0$ of this kind \cite[Theorem~1]{CI}. For most of the other non-integer $s$ it is open whether there is one \cite[Question~1.2]{JN19}.
```

New:

```latex
There is no measure $\mu\ne0$ of this kind for $1<s<\frac43+\eta_d$ with some $\eta_d>0$ \cite[Theorem~1]{CI}, for $s$ slightly larger than an integer $n\in[2,d-2]$ for many pairs $(n,d)$, among them all pairs with $d\le11$ \cite[Theorem~1]{NI}, and for $s$ slightly smaller than $d-1$ \cite[Theorem~1]{BC}. For the other non-integer $s$ it is open whether there is one \cite[Question~1.2]{JN19}.
```

**B6b** (minor). bibliography, before [Eil], line 2218 of main.tex. Entries for B6a.

Old:

```latex
\bibitem{Eil} S.~Eilertsen
```

New:

```latex
\bibitem{NI} Curated by Paata Ivanisvili, \emph{Reflectionless measures for Riesz transforms of dimension slightly larger than an integer}, companion paper, 2026.
\bibitem{BC} Curated by Paata Ivanisvili, \emph{Reflectionless measures for Riesz transforms of codimension slightly larger than one}, companion paper, 2026.
\bibitem{Eil} S.~Eilertsen
```

**B7a** (cosmetic). Section 4.6, proof of Theorem 4.1, case (c), line 760 of main.tex. The lemma that gives the conclusion is not cited.

Old:

```latex
So \eqref{eq:PD} holds with $A=1-\gamma$.
```

New:

```latex
So Lemma~\ref{l:hole} gives \eqref{eq:PD} with $A=1-\gamma$.
```

**B7b** (cosmetic). Section 4.6, proof of Theorem 4.1, case (b), line 774 of main.tex. The same.

Old:

```latex
and \eqref{eq:PD} holds with $A=\frac s3-\gamma$.
```

New:

```latex
and Lemma~\ref{l:hole} gives \eqref{eq:PD} with $A=\frac s3-\gamma$.
```

**B8** (cosmetic). Section 1.1, line 92 of main.tex. (1+sqrt 17)/2 = 2.56155..., rounded 2.562 (so also in [CI]).

Old:

```latex
\approx2.561
```

New:

```latex
\approx2.562
```

**B9a** (formal, before publication). before Theorem 1.3, line 143 of main.tex. Internal comment line; delete it.

Old:

```latex
% BLIND: Theorem 1.3 (Theorem H4 of constructor H3): hostile audit VALID, blind reconstruction in work.
```

New:

```latex
(nothing)
```

**B9b** (formal, before publication). before Theorem 6.3, line 971 of main.tex. Internal comment line; delete it.

Old:

```latex
% BLIND: part (ii) for 4 < s < d-3, d >= 12 (Theorem H3(a)): hostile audit VALID, blind reconstruction in work.
```

New:

```latex
(nothing)
```

**B9c** (formal, before publication). before Theorem 9.1, line 1606 of main.tex. Internal comment line; delete it.

Old:

```latex
% BLIND: the case s = 2 of Theorem 9.1 (Theorem G2): blind reconstruction in work. The +eps for s = 3 and s >= 5 is new in this paper.
```

New:

```latex
(nothing)
```

**B10** (formal). bibliography, [RUR], line 2222 of main.tex. The other papers of the project say that the text is unrefereed and that no human author is named.

Old:

```latex
\bibitem{RUR} \emph{Riesz transforms and uniform rectifiability in higher codimension}, preprint, 24 September 2026, doi:10.83295/x64v-efgw.
```

New:

```latex
\bibitem{RUR} \emph{Riesz transforms and uniform rectifiability in higher codimension}, unrefereed preprint dated 24 September 2026, released 6 October 2026, doi:10.83295/x64v-efgw; no human author is named.
```

**B11** (cosmetic). Section 4.4, proof of Proposition 4.8 (i), line 604 of main.tex. If m_0 = 0, the index j need not exist; then the claim is trivial. (In Proposition 4.2 this case is mentioned.)

Old:

```latex
and let $j\ge0$ be the first index with $\mu(B(0,R_{j+1}))\le\Gamma m_j$. It exists, because $m_i\le(2R_i)^s$. We have
```

New:

```latex
and let $j\ge0$ be the first index with $\mu(B(0,R_{j+1}))\le\Gamma m_j$. We may assume that $m_0>0$, since otherwise $\cH(0,R)=0$. Then $j$ exists, because $m_i\le(2R_i)^s$. We have
```

**B12** (cosmetic). Section 7.5, proof of Lemma 7.5, line 1196 of main.tex. The normalization N = 1 below needs N_nu(x,r) < infinity.

Old:

```latex
for all good pairs of all measures $\nu$.
```

New:

```latex
for all good pairs with $\delta_\nu(x,r)<\infty$ of all measures $\nu$; since $\cW<\infty$, the other pairs do not matter.
```

## C. Notes

**Test of the corrections.** The script `n055_AUDIT_paper_v2_1_code/apply_fixes.py` makes all replacements B1-B12 in a copy of main.tex (each old text occurs exactly once); four runs of pdflatex: no error, no undefined reference, no overfull box, 47 pages.

**Numerical tests** (`n055_AUDIT_paper_v2_1_code/`, no proofs). `phase.py`: max S_l/pi = 0.958 for d = 19 and 1.001 for d = 20. `forms.py`: the four intervals in Remark 11.1 are right, with the maximum at l = 0; Theta_l in (0,pi) for s_- = s-2+2e with small e; the quotient in Lemma 4.10 is at least 0.39 for gamma = 0 in seven cases (d,s). `coercive.py`: the quotient T_kappa(q)/I_kappa[q] in Proposition 7.4 stays bounded below for kappa' from 0.3 down to 0.001, for k = 2, 3, also for s = k, and 60 functions q >= 0 (mixtures of Gaussians, also with negative coefficients). `exponents.py`: the exponents of Theorems 6.3 and 9.1 as linear programs in log M, log a, log a_2; both regimes give G_s.

**Quoted results that I opened and compared:** [CI] Lemma 2.1, (1.7), (1.8), (2.6), Theorem 7, (3.5), Lemmas 3.1, 3.2, 4.1, 5.1, 5.2, 6.1, 6.2, Prop. 6.3, (6.4), Lemma 7.1, Props. 7.2, 7.3, Theorem 1, Cor. 4; [PG] (14.2), Lemmas 14.4, 14.6, 14.7, 14.12, (14.15); [SO] Theorem 1.3; [JN19] Question 1.2, Prop. 3.3, Prop. 10.2, Question 10.4 (the quotation is exact); [JN18] (3.16), (3.18), (4.1), Lemmas 5.2, 7.1; [Cal] Theorem 2 (hypotheses and exponents agree). All numbers of statements and equations in the citations are right. Not opened: [Eil], [Lan], [CC], [RUR] (their use agrees with the descriptions in [PG] and in the hostile audit of H3). The proofs of [CI], [PG], [SO] were read only where the text says "the proof shows".

**Sources.** Of the audited constructor texts I used only the lists of issues in the hostile audits (G, G2, H2, H3, R2, R3). The corrections there are built in, or the new text does not need them: a > 0 for integer s follows from (F2); the induction in Lemma 10.5 starts correctly; in Prop. 4.11, Case 1, the sum of Prop. 4.8 contains only radii for which (4.23) holds.

**Formal points.** First page, pdfauthor, acknowledgment sentence: right. No names of companies or products elsewhere, no e-mail address, no undefined reference, no overfull box.

**Optional improvements.**
1. Section 7.7: say that for nice measures and s < k the maximum principle for this operator is the method of [JN19, Section 9.1].
2. Section 6.2, proof: the number A of Theorem 4.1 occurs for two values of eps (eps_0/2 and eps'/2); only the first one enters the exponent. One sentence would help.
3. Lemma 10.7, Step 3: add "By approximation the equation holds for all Schwartz functions phi whose Fourier transform vanishes near 0", before the sentence on the Fourier transform.
4. Section 4.5: "this is false for 5 < s < d-3 if d is large" should read "for every fixed s > 5 this is false if d is large".
5. Corollary 4.9, proof: the second estimate uses the first one for 8R; say that eps may be replaced by eps/2.
6. Section 10.5: "N >= N_0 is chosen large, depending on i_2, lambda_0, C_m and gamma".
7. The cut-off function chi and Lip_0 are defined twice (Sections 1.2 and 2.1).
8. Unused macros: `\fh`, `\lgg`, `\linspan`.

**For the sheet N055** (after the decision on the paper): the answer is yes for all s in (1,d-1), s != 3, with s <= 5 or s >= d-3 or d <= 19; for s = 3 every exponent up to 4/3 + eps(d); open: s = 3 and 5 < s < d-3 with d >= 20, and the last sentence of the question.
