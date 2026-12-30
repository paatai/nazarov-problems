Curated by Paata Ivanisvili

# Paper audit 2 of paper/constant-maximal-sections-analytic (problem N110) and of the changed parts of the sheet

**VERDICT: ACCEPT WITH FIXES**

main.tex md5 35d3a49bfc82dd3e3813aefd41149b2a, sheet problem.tex md5 3869a9b5b99775b026c708ad4d85e086 (commit 210d5686e). 29 December 2026, started 20:27 PT, this text 20:55 PT.

No fatal and no major issue; 4 minor (one of them on the sheet), 2 cosmetic. No statement, proof or constant of the paper has to change. The minor issues concern the abstract, two credits and a hypothesis that is missing on the sheet.

Not read before this report was finished: the report of the other paper auditor. `STATUS.md` and the target's `AUDIT.md` were read; of the blind reconstruction only the headings and lemma statements.

## 1. Table of statements

Every proof was derived again from the text. VALID means: true as printed, and the printed proof is complete.

| Statement | Result | What was recomputed |
|---|---|---|
| Lemma 2.3 | VALID | polar decomposition, eigenvalues of a_t, t(gz) <= tau(g)+t(z), totally real SO(d) |
| Lemma 2.5, (2.6) | VALID | three lines theorem on the curves gamma_{v,w}; N_f finite and nondecreasing |
| Lemma 2.7 (a), (b), (c) | VALID | (2.8)-(2.10), p_{k0} = (alpha)_k/(2 alpha)_k; (c), new: limit 4^k p_{k0} norm(Y)^2 > 0 |
| Lemma 2.12 | VALID | also for complex g; linear functions do not contribute |
| Lemma 3.2 | VALID | at most 4 L_i^4 steps per dyadic class, sum < h/8, factor sqrt 2 in the last step |
| Lemma 3.5 | VALID | d <= 6 and d > 6; induction N(t_j) >= B_0 h_j^(-3); all t_j < T+h/2 |
| Proposition 4.1 | VALID | see Section 3 |
| Remark 4.10 | VALID | limit 2 pi^((d-2)/2); example sinh(kappa z_1), also numerically |
| Lemma 5.1, 5.3, **Theorem 1.3** | VALID | (5.2); C_m e^(-T); order of the constants, Section 3 |
| Lemma 6.4 (inverse of Delta+n) | VALID | the factor n-k(k+d-2) has modulus >= 1 for even k; psi: delta^(-4) mu^2; A_1 = A+5 |
| Lemma 6.7 | VALID | see Section 3 |
| Proposition 6.13 | VALID | uniqueness of q and s_f when r is replaced by delta; two different open sets are allowed |
| Proposition 6.15 (one author) | VALID | C^2 is enough: h_s is C^2 because its gradient is grad_x p at (x,q(x,s)); step with Brunn's theorem; relative error |
| Remark 6.17 (one author) | VALID | h-yh' = pi, determinant 1+eps(y^3-(3/n)(1-y^2)y); also for w with w'(0) = 0 |
| Section 7: **Theorems 1.5, 1.4, Corollary 1.6** | VALID | Claim 1 with all powers of N; (7.7) with C_2 fixed before B; the limit |
| Propositions 8.1, 8.2, 8.3 | VALID | also d > 6; in 8.3 the degree 1 is included and not subtracted |
| Proposition 9.2 (a), (b) | VALID | div div formula; lists of representations; m_ij; norm < 2; contraction |
| Abstract, Section 1.5 | VALID WITH FIX | issue 1 |
| Sections 1.1, 1.3 (literature) | VALID WITH FIX | issues 2, 3 |
| Sheet, new parts (vii), (viii), Lemma V, "Still open" | VALID WITH FIX | issue 5 |

## 2. Issues, with old and new text

All fixes were compiled together in copies: paper 19 pages, sheet 13 pages, no undefined references, no overfull boxes (`n110_paper_audit2_code/apply_fixes.py`).

**Issue 1 (minor). Abstract, line 53, and Section 1.5, line 137.** The text promises "almost periodic solutions" g of the model equation. Proposition 9.2(b) proves that the gradient of g is almost periodic. For g itself this is not proved: the coefficients of g are q_nu/abs(xi(nu)), and nothing is said about small abs(xi(nu)).
Old:
```latex
has nontrivial almost periodic solutions.
```
New:
```latex
has nontrivial solutions with almost periodic gradients.
```
Old:
```latex
this equation has real-analytic almost periodic solutions that are not affine.
```
New:
```latex
this equation has real-analytic solutions that are not affine and have almost periodic gradients.
```
(Alternative: optional improvement 1.)

**Issue 2 (minor, credit). Section 1.1, line 69.** For equal constants only \cite{RYZ12} is cited. For d = 3 this case is already in Bonnesen's paper of 1926. The companion paper \cite{CS} and the sheet (line 91) say so; the credit was added there on 22 December.
Old:
```latex
If $c_1=c_2$, then $K$ is a ball \cite[remark after Question~10]{RYZ12}.
```
New:
```latex
If $c_1=c_2$, then $K$ is a ball \cite[remark after Question~10]{RYZ12}; for $d=3$ this is already in a paper of Bonnesen \cite[p.~271]{Bon26}.
```
New entry in the bibliography, before \bibitem[BRS08]:
```latex
\bibitem[Bon26]{Bon26}
T.~Bonnesen, \emph{Beweis f\"ur die Maximaleigenschaft der Kugel nebst einem Beitrag zur Theorie der konvexen K\"orper}, Math. Ann. \textbf{95} (1926), 267--276.
```
(I did not open this paper; page and wording are those of \cite{CS}, the bibliographic data agree with Crossref.)

**Issue 3 (minor, literature). Section 1.3, line 123.** The text reports parts (ii) and (iii) of Problem 8.9 and is silent on part (i). That part is also called Bonnesen's question (\cite[p. 2]{NRZ13}; Problem 2 of \cite{ANRY23}), so the reader can confuse the two. It has a negative answer, also near the ball, and this is relevant for Section 1.5: among smooth bodies near the ball, M_K and P_K do not determine K.
Old:
```latex
part~(ii) is Bonnesen's question \cite[Section~4]{GRYZ12}.
```
New:
```latex
part~(ii) is Bonnesen's question \cite[Section~4]{GRYZ12}. Part~(i), which is also attributed to Bonnesen \cite[p.~2]{NRZ13}, asks whether $M_K$ and $P_K$ determine $K$ up to congruence. The answer is negative: see \cite[Theorem~2]{NRZ13} for even $d\ge4$, and \cite[Theorem~1]{BQ} for all $d\ne4$, where the two bodies are smooth and arbitrarily close to the ball.
```
New entry in the bibliography, after the entry of issue 2:
```latex
\bibitem[BQ]{BQ}
Curated by Paata Ivanisvili, \emph{A negative answer to Bonnesen's uniqueness question for maximal sections and projections}, companion paper, 2026.
```

**Issue 4 (cosmetic). Section 7.1, line 654.** One of the functions o_i, e_i may be 0, and mu is defined for functions different from 0 only (Section 2.2).
Old:
```latex
We put $\mu_i=\max(\mu_{o_i},\mu_{e_i})$ and denote by $N_i$
```
New:
```latex
We put $\mu_i=\max(\mu_{o_i},\mu_{e_i})$, with $\mu_0=0$, and denote by $N_i$
```

**Issue 5 (minor, sheet N110, item (viii), line 300).** "If m(u) = <p,u> ..., there is no such g" is more than Proposition 9.2(a) proves: the proof needs that the derivatives of g are bounded (it passes to a limit in C^3 at a maximum of abs(Delta g)). The example in (b) has this property, so it can be put into the description of g.
Old:
```latex
such that $\nabla g$ is almost periodic with mean value $0$ and such that for every unit
```
New:
```latex
such that $\nabla g$ is almost periodic with mean value $0$, all derivatives of $g$ of order at least $1$ are bounded, and for every unit
```

**Issue 6 (cosmetic, sheet, lines 303 and 342; only when both paper audits are closed).**
Old:
```latex
(These two statements on the plane were checked line by line by one reader only.)
```
New:
```latex
(These two statements on the plane were checked line by line by one reader, and again in the two paper audits.)
```
Old:
```latex
19~pp.; draft of 29~December 2026, paper audit pending)
```
New:
```latex
19~pp.; paper final, passed two independent paper audits)
```

## 3. The main points of this audit

**Good radii (Lemmas 3.2, 3.5).** The constants do not depend on T, only on h, B and d. For d > 6 the induction works because (3.8) turns growth of Lambda into growth of N: exp((2/beta) B_0 h_(j-1)^(-2)) beats 8 B_0 h_(j-1)^(-3).

**Proposition 4.1, uniform for t in [t_*, infinity).** In (4.7) all errors are O(r^4 cosh 2t), divided by 2 sinh 2t; the second derivative of the inverse function is O(cosh^(-2) 2t). In (i) the constant is c' = 1-1/cosh 2t_*. With r = R N^(-1/2) the error in the exponent is O(R^4/N) + R^2/l^2. Step 4: the angle lambda abs(b) gives the factor exp(i b.xi), and tau(g_b) = t. Step 5: first term N^(3-d/2), second N^(4-d), quotient N^(1-d/2); outside abs(xi)^2 <= l the bound N^2 exp(-2c log^2 N) also covers the equator x_1 = 0. If the limit vanishes for abs(b) <= 1, the Fourier transform of G^2 vanishes, and G(0) = 1 gives the contradiction. Neither rho nor phi enters the constants.

**Order of the constants.** t_* = 1 gives c_*, N_0 (Prop. 4.1); then B = 1+2 abs(Sigma)/c_*; N_* (B,1,d) (Lemma 3.5); m >= max(N_0,N_*); kappa_m (Lemma 5.1); T_m (Lemma 5.3); rho_d = T_m+1; at last eps_d from Theorem 1.5 with rho = rho_d. No constant uses a later one; what makes this possible is that c_* and N_0 do not depend on rho. In Section 7.2: h and r = h/2 from t_* and rho, then c_*, then C_2, then B, then i to infinity; C_2 does not depend on B.

**Lemma 6.7.** c_2 is chosen before c_1. Rouche for q: 0.99 r/8 against c_2 r + C c_1 r. (6.12): 4 eta_R against 3/4. The step R_0 = 4 C_0 eps/r puts s_f into a disc where eta = O(eps r^(-2)), and only this gives the error C eps r^(-2) int abs(beta)^2 without a term c_2^2.

**Section 7.2.** (7.3) holds because m <= eps_i exp(-hN), while N_i <= 2N on J costs only exp(4 log^2 N). Lemma 6.4 with delta = 1/N needs l >= 4 for t'+2/N in J.

## 4. Own numerical tests (evidence only; programs in n110_paper_audit2_code/)

| Statement | Test | Result |
|---|---|---|
| Prop. 6.15 | d = 3, 4, 5; eps = 0.1 to 0.0125; three sets of degrees; exact second derivatives. The section area for d = 3 was computed a second time from boundary points of K: equal to 13 digits | ((P-M)/(V/2)-1)/eps at most 0.34 in modulus and convergent for eps -> 0; it tends to 0 for f odd of degree 3 |
| same, hard cases | V/eps^2 down to 2e-8 (f almost symmetric in u-perp); degrees up to 41 at a fixed C^2-norm | the relative error stays at most 0.34 eps |
| Lemma 6.7, (6.14) | f o g with complex g, tau(g) = 1.2, r = 1 to 1/8, d = 3, 4 | the constant needed in (6.9) is at most 0.14 |
| Prop. 6.13, continuation | D(g) computed directly at complex g and by the Fourier series of the real function P-M | relative difference 9e-9 at t = 0.3, amplitude 1e-4. For amplitude 1e-2 the continuation has a singularity near t = 0.77; this is outside the hypothesis abs(f) <= c_1 r^2 |
| Prop. 4.1, Remark 4.10 | N = 40, t = 0.3, 1, 3, d = 3, 4; sinh(kappa z_1), powers, random sums of degrees 37 to 41 | max over b of abs(V)/(N^(3-d/2) mu^2) between 1.7 and 6.1; agrees with the remark (1.73 predicted and found for sinh, t = 0.3, d = 3) |
| Remark 6.17 | d = 3, 4, 5; y^3 and y^3-2y^5 | P_K constant up to 3e-15, M_K not constant |
| Prop. 9.2(b) | explicit example, J = 6, M = 300, 450 frequencies; averages along lines | in two directions of K the line means vary by 1e-2 (truncation), with the wrong sign of m by 70; in a direction outside K, where m = 300, by 0.45 and 33 |
| (2.10) in Lemma 2.7 | Monte Carlo, d = 3, 4, 6 | agrees to 0.7 percent |

These tests cannot see rho_d or eps_d, and N = 40 is not "large" in the sense of the proof.

## 5. Literature

Opened and compared: \cite{ANRY23} (Problem 1 verbatim; "even in a small neighborhood"), \cite{NRZ13} (p. 2 verbatim), \cite{GRYZ12} Section 4, \cite{RYZ12} Question 10, \cite{Gar26} p. 37 ("Parts (ii) and (iii) appear to be open"), \cite{BIRS26} (text through a search service; the sentence is quoted correctly), \cite{BRS08} Section 2, \cite{CS} Theorems A-D and Section 9, \cite{BC} Theorem 1.5, \cite{CPMS} Theorem 1. All agree with the use, up to issues 2 and 3. Journal data of nine references agree with Crossref. Not opened: \cite{Sch14}, \cite{Gro96}, \cite{Gar06}, \cite{Hay74}, \cite{Mac38}, \cite{MM96}.
Openness: Gardner's page of tentative solutions has no entry for Problem 8.9. Searches found no result on constant M_K and P_K with c_1 < c_2; new preprints of October to December 2026 treat neighbouring questions (sections tangent to a ball, perimeters of maximal sections, surface areas of central sections).

## 6. Sheet and formal points

The new parts of the sheet agree with the paper, up to issue 5; in (vii)(c) the hypothesis is stated for all odd functions, in the paper for real ones, which is stronger and correct. "Lemma V", "Still open" and the head line do not claim too much. First page, pdfauthor and the acknowledgments sentence are as prescribed; no product names elsewhere, no e-mail addresses; all 18 references are cited.

## 7. Optional improvements

1. Proposition 9.2(b): g itself can be chosen almost periodic. For almost all x there is c > 0 with abs(sum nu_i x_i) >= c abs(nu)^(-J-1) for all nu != 0 in L (Borel-Cantelli); then the sum of q_nu/abs(xi(nu)) converges absolutely. With this sentence issue 1 needs no change of wording.
2. Section 1.4: say that a is the limit of tanh t, so a is in (0,1].
3. \cite{Gar26}: add the address of the file.
