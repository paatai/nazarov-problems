Curated by Paata Ivanisvili

# N110: paper audit 2 of `paper/constant-maximal-sections-rotations`

- **Verdict: ACCEPT WITH FIXES.** 0 fatal, 0 major, 5 minor (Issues 1 to 5), 3 cosmetic (Issues 6 to 8); 2 minor changes on the sheet N110 (Section 6). No theorem, hypothesis or constant changes.
- **Read:** `main.tex` md5 6f03127b0ea6cb97023c8c329fa44a47, `main.pdf` md5 4d9fbd697210df4524ad1236ed5bb93d (10 pages), commit d4617d178.
- **Time:** 30 December 2026, 01:36 to 02:03 PT. Automated reader. The report of the other auditor was not opened.
- All replacement texts were applied to a copy of `main.tex` by a program (each old text occurs exactly once); three runs of pdflatex, no warnings, 11 pages. The same was done for the two changes of the sheet.

## 1. Table of statements

| Statement | Result |
|---|---|
| Theorem 1.1 | VALID, all N >= 2, all d >= 3 |
| Theorem 1.3 | VALID |
| Theorem 1.4 | VALID; its Proposition 3.2 needs one more sentence (Issue 1) |
| Corollary 1.5 | VALID |
| Theorem 1.6 | VALID |
| Theorem 1.7 | VALID; one sentence after it says too much (Issue 5) |
| Theorem 1.8 (a), (b) | VALID |
| Corollary 1.9 | VALID |
| Theorem 1.10 | VALID WITH FIX (Issue 2: C_d is not introduced; Issue 3: a factor 2 in the proof) |
| (F1) to (F4), (1.11), (1.12) | VALID; quoted correctly from [RAP] (Issue 8) |
| Remark 2.2 (new, integrator only) | VALID, also for N = 2 |
| Lemma 3.1 | VALID |
| Proposition 3.2 | VALID WITH FIX (Issue 1) |
| Proposition 4.1, (4.2), (4.3) | VALID |
| Lemma 4.4 | VALID |
| Section 5.1, (5.1) | VALID |
| Section 6, (1), (3), (4) | correct (Issue 7 for (3)) |
| Section 6, (2) | wording says too much (Issue 4) |

## 2. Necessary changes

No fatal and no major issue. All changes are short; none changes a theorem.

**Issue 1 (minor, proof). Proposition 3.2, proof, main.tex line 257.** The proposition divides \(\tilde f_i\) by \(\sup_{S^{d-1}}|\tilde f_i|\). [RAP, Section 7.3] divides by \(\pi_i\), the larger one of the suprema of the odd and of the even part, and proves that the limit has supremum 1 for this normalization. One sentence is missing. By [RAP, Section 7.3] the even part is \(O(\pi_i^2)\), so \(\pi_i-C\pi_i^2\le\sup|\tilde f_i|\le\pi_i+C\pi_i^2\).
Old:
```
There $r_i$ is chosen such that $P_{r_i(K_i-b_i)}\equiv\omega_n$.
```
New:
```
There $r_i$ is chosen such that $P_{r_i(K_i-b_i)}\equiv\omega_n$, and $\tilde f_i$ is divided by the maximum $\pi_i$ of the suprema of its odd and of its even part. The even part is $O(\pi_i^2)$, so $\sup_{\Sd}|\tilde f_i|/\pi_i\to1$, and the limit is the same.
```

**Issue 2 (minor, statement). Theorem 1.10, main.tex line 154.** The number \(C_d\) occurs in the hypothesis and in the conclusion, but it is not introduced in the theorem.
Old:
```
For every $d\ge3$ and $A<\infty$ there is $c=c(A,d)>0$ with the following property.
```
New:
```
Let $C_d$ be the constant of Theorem~\ref{t:poly}. For every $d\ge3$ and $A<\infty$ there is $c=c(A,d)>0$ with the following property.
```

**Issue 3 (minor, constant). Section 5.3, step (iii), main.tex line 415.** With the definitions of Section 1.4 the norm of \(C^1\) is a sum of two suprema and the norm of \(C^2\) is the supremum of a sum. So \(\|f\|_{C^1}\le\|f\|_{C^2}\) is not clear; clear is \(\|f\|_{C^1}\le2\|f\|_{C^2}\). The factor goes into \(C_1\).
Old:
```
and since $\|f_o\|_{C^1}\le\|f\|_{C^1}\le A\delta$,
```
New:
```
and since $\|f_o\|_{C^1}\le\|f\|_{C^1}\le2\|f\|_{C^2}\le2A\delta$,
```

**Issue 4 (minor, wording that says too much). Section 6, (2), main.tex line 425.** "Is the ball stable in a stronger norm?" suggests that the ball is not stable in the uniform norm. This is not proved, and in the usual sense it is false if the answer to Bonnesen's question is "yes, a ball": the bodies with \(P_K\equiv\omega_n\) are compact up to translations (their surface area measures satisfy \(\int|\langle u,\theta\rangle|\,\mathrm dS_K=2\omega_n\) for all \(u\)), so \(\mathrm{osc}\,M_K\to0\) would imply that \(K\) tends to a ball. Theorem 1.7 excludes only the \emph{linear} estimate of the gap; an estimate like \(c_2-\min M_K\le C(\mathrm{osc}\,M_K)^{1/2}\) is not excluded, because for a fixed \(\eta\) the gap of the bodies \(K_\varepsilon\) tends to \(0\).
Old:
```
(2) Is the ball stable in a stronger norm? For $\alpha<\frac{d-2}2$ the gap $c_2-\min M_K$ cannot be bounded by a multiple of $\|M_K-\min M_K\|_{C^\alpha}$, by Theorem~\ref{t:almost}. We do not know whether this is possible for large $\alpha$. Such an inequality would imply that there is no counterexample near the ball.
```
New:
```
(2) Consider the bodies near the ball with $P_K\equiv c_2$. For $\alpha<\frac{d-2}2$ the gap $c_2-\min M_K$ cannot be bounded by a multiple of $\|M_K-\min M_K\|_{C^\alpha}$, by Theorem~\ref{t:almost}. We do not know whether this is possible for large $\alpha$, or for $\alpha=0$ with a power of the norm in place of the norm. Each of these inequalities would imply that there is no counterexample near the ball.
```

**Issue 5 (minor, wording). Section 1.3, after Theorem 1.7, main.tex line 129.** "also not on an inequality with the \(C^\alpha\) norm" excludes more than is proved (see Issue 4).
Old:
```
A proof that there is no counterexample cannot rest on such an inequality, and for $d>2+2\alpha$ also not on an inequality with the $C^\alpha$ norm.
```
New:
```
A proof that there is no counterexample cannot rest on such an inequality, and for $d>2+2\alpha$ also not on the inequality $\|M_K-\min M_K\|_{C^\alpha}\ge\kappa\,(c_2-\min M_K)$. Inequalities that are not linear, for example with a power of the left side, are not excluded.
```

**Issue 6 (cosmetic). Section 5.3, step (iii), main.tex line 415.** The infimum in Theorem 1.10 is over all \(p\in\mathcal O_L\); the proof takes real \(p\) without a word (in the proof of Theorem 1.8(b) it is said).
Old: `(iii) Let $p\in\cO_L$ be real and $\delta_1=\|f_o-p\|_{C^1}$.`
New: `(iii) Let $p\in\cO_L$ and $\delta_1=\|f_o-p\|_{C^1}$. Taking real parts we may assume that $p$ is real.`

**Issue 7 (cosmetic). Section 6, (3), main.tex line 427.** The partial sums are in \(\mathcal O_L\) only if \(\varphi\) is odd and has no linear part.
Old: `Indeed, for $\varphi\in C^\infty(\Sd)$ the partial sums $p$ of degree $L$ satisfy`
New: `Indeed, we may subtract the linear part of $\varphi$; then for $\varphi\in C^\infty(\Sd)$ the partial sums $p\in\cO_L$ of the expansion into spherical harmonics satisfy`

**Issue 8 (cosmetic). (F4), main.tex line 191.** [RAP, (6.5)] is printed inside a proof in which \(f\) is holomorphic. Its derivation, [RAP, Section 6.2], needs \(f\in C^2\) only, and this is what is used here (this is the step from \(C^{12}\) to \(C^2\)).
Old: `where $|\psi|\le C\|f\|_{C^2}^2$ if $\|f\|_{C^2}\le1$ \cite[(6.5)]{RAP}.`
New: `where $|\psi|\le C\|f\|_{C^2}^2$ if $\|f\|_{C^2}\le1$; see \cite[Section~6.2 and (6.5)]{RAP}, where only two derivatives of $f$ are used.`

## 3. Derivations, section by section

All steps were derived again from `main.tex`; the companion paper [RAP] was read in Sections 2 to 8.1, because eleven of its statements are used.

**Theorem 1.1.** \(K_y\) is invariant under \(\gamma\), so \(0\in K_y\) if \(K_y\ne\emptyset\). A point \(x\) with \(\langle x,w\rangle=h_y(w)\) gives an \(N\)-gon with the inscribed radius \(|x|\cos\frac\pi N\ge h_y(w)\cos\frac\pi N\). The fibres of the projection and of the central section over \(y\in E^\perp\) are \([-h_y(-v),h_y(v)]\) and \([-r_y(-v),r_y(v)]\). Correct for all \(N\ge2\), also for \(x=0\), for empty slices and for \(\dim E^\perp=1\).

**Remark 2.2.** \(r_y/h_y=\cos\frac\pi N/(\cos\beta\cos(\frac\pi N-\beta))\) for the polygon, \(2\cos\beta\cos(\frac\pi N-\beta)=\cos\frac\pi N+\cos(2\beta-\frac\pi N)\), maximum at \(\beta=\frac\pi{2N}\); \(1-\tan^2\frac\pi{2N}=2c/(1+c)\) with \(c=\cos\frac\pi N\). For odd \(N\) the vertices nearest to \(-v\) have the angles \(\frac\pi{2N}\), \(\frac{3\pi}{2N}\), so \(\beta=\frac\pi{2N}\) for \(-v\) also. Correct. (The formula is true for \(N=2\), too: both sides are \(0\).)

**Lemma 3.1.** (a) \(\beta(u)=\langle\nabla\varphi(\theta),u\rangle\) for all \(u\perp\theta\); two vectors have a common normal vector \(\theta\), because \(d\ge3\); so \(\beta\) is linear. (b) In \(C_u\) the set \(s\ne0\) is the complement of a great subsphere (for \(d=3\) of two points), so it is dense. Correct.

**Theorem 1.3.** The normalization keeps the invariance, since the linear part is invariant. (F2) = [RAP, Prop. 8.1], which holds for complex-valued odd functions; the limit is real on the sphere. The angles \(2\pi k/N_i\) become dense, so the limit is invariant under all rotations of \(E\). Correct.

**Proposition 3.2.** I read [RAP, Sections 7.1 to 7.3] line by line for this question. The hypothesis of [RAP, Theorem 1.5] is used once, in the sentence "By the hypothesis of Theorem 1.5 the function \(\varphi\) is linear" near the end of Section 7.3. Claim 1 uses [RAP, Lemmas 2.12, 3.5, 6.4, Prop. 4.1 and (6.14)] only, and these hold for every \(\rho>0\). So the proposition is proved there, with one difference in the normalization: Issue 1.

**Theorem 1.4.** \(\gamma_ib_i=b_i\), so \(r_i(K_i-b_i)\) is invariant under \(\gamma_i\). Constancy on open sets: [RAP, Prop. 6.13], also for two different open sets. Correct.

**Corollary 1.5.** \(|b\cdot z|\le|b|\,|z|\le3\sup|f|\,(\cosh2\rho)^{1/2}\) on \(Q_\rho\). \(|\Gamma|\ge122\) gives \(|\Gamma^+|\ge61\); cyclic of order \(\ge\frac12N_0\) or dihedral with a rotation of order \(\ge\frac14N_0\). Infinite \(\Gamma\): a one-parameter subgroup. Correct.

**Theorem 1.6.** \(\kappa_i\to\omega_n\) by Theorem 1.1. The limit body has interior points, because a body in a hyperplane has projections of volume \(0\). \(M_K(u)\) is continuous on bodies with interior points (\((1-\varepsilon)K\subset K_i\subset(1+\varepsilon)K\) after a translation). The linear part of \(h_i\) converges to the linear part \(\langle b,\cdot\rangle\) of \(h\), and \(b_i\in E^\perp\), so \(b\in E^\perp\) and \(\gamma_ib=b\). \(\{|\mathrm{Im}z|\le\sinh\frac\rho2\}\) is compact in \(Q_\rho\). Correct.

**Proposition 4.1.** Covariance: at \(s=s'=0\) the first derivatives of \(\langle x,y\rangle\) vanish and the mixed one is \(1\), so it is \(P_l'(\langle\theta,\theta'\rangle)\). Mean: \(\int_{C_u}\partial_u\varphi=|\Sigma|P_l'(0)\varphi(u)\) and \(\mathbb E\varphi(u)^2=1\). \(P_l'(1)=l(l+d-2)/(d-1)\) from the differential equation. (4.2): degree \(l-1\) in dimension \(d+2\) has the exponent \(-\frac{(d+2)-2}2=-\frac d2\). \(s_l^2\le Cl^4\cdot l^{-(d-2)}=Cl^{6-d}\); the integral converges, the integrand is \(O(x^{-3})\). Moment: \(-r-\frac12\log(1-2r)=\sum_{k\ge2}(2r)^k/(2k)\le1.55r^2\) for \(|r|\le\frac14\). Exponent \(2\sum\nu_j^2/(16s_l^2)=\frac18\); \(2e^{-\lambda/4+1/8}\le2e^{-\lambda/8}\) if and only if \(\lambda\ge1\). Net: \(\sup|\Phi|\le\max_{\mathcal N}|\Phi|+\frac1{4l}\cdot2l\sup|\Phi|\). Correct for every \(d\ge3\).

**Section 4.2.** \(\Delta+n\) is \(n-l(l+n-1)\) on \(H_l\), zero only for \(l=1\). \(\mathcal D(h)\) is orthogonal to the linear functions, because surface area measures are centred. Inverse function theorem in \(C^{m+2,1/2}\to C^{m,1/2}\), elliptic regularity, Cauchy's formula. Correct.

**Lemma 4.4.** \(p\in C^{m+2}\), \(q\in C^{m+1}\), section function \(C^{m+1}\), volume \(C^{m-1}\), \(s_*\in C^{m-2}\), \(\mathbf M\in C^{m-2}\); the remainder needs \(k+3\le m-2\), which is the choice \(m\ge k+5\). \(p-sq\) with \(\partial_qp=s\) is the minimum over \(q\), because \(p\) is convex in \(q\); so it is the support function of the section. The coefficients are found for fixed \(u\) from (1.11) and (1.12). Correct.

**Theorem 1.7.** \(\frac12\varepsilon^2\cdot\frac\eta2v+\frac\eta4\varepsilon^2v=\eta(c_2-c_1)\) with \(c_2-c_1=\frac12\varepsilon^2v\). The consequence after the theorem: \(\max M_K-\min M_K\le2\eta(c_2-c_1)\) and \(c_2-\min M_K\ge(1-\eta)(c_2-c_1)\). Correct.

**Theorem 1.8.** The constants are those of the proof of [RAP, Theorem 1.3]; [RAP, Lemma 3.5] is about convex functions, [RAP, Prop. 4.1] about odd holomorphic functions, neither uses that \(V\) is constant. \(c_*B=c_*+2|\Sigma|\); \(2Lt\le(2T+1)L\); \(a\le|\Sigma|\mu_p(T)^2\); so \(\eta e^{(2T+1)L}\ge(c_*+|\Sigma|)\mu_p(T)^2\). (b): \(\sup|p|\ge\frac s2\), \(2|\Sigma|\delta(2+\frac12)\|\varphi\|_{C^1}=5|\Sigma|\delta\|\varphi\|_{C^1}\), \(c_d=\min(\frac12,\frac1{20|\Sigma|})\). Correct.

**Corollary 1.9.** \(se^{-\sqrt s}\) decreases for \(s\ge4\); \(L^3e^{-L^{3/2}}\) is smaller than \(e^{-C_dL}\) times every constant for large \(L\). Correct.

**Theorem 1.10.** (i), (ii) correct: \(\partial_uf_o\) is even and \(\partial_uf_e\) is odd on \(C_u\), so the mixed terms and the mean of \(\partial_uf_e\) vanish. (iii) correct up to the constant in Issue 3; \(\frac1{16}-\frac1{32}=\frac1{32}\) gives \(\delta_1\ge\delta e^{-C_dL}/(32C_1A)\). The step from \(C^{12}\) to \(C^2\) (integrator only) is right: (F3) and (F4) need only \(f\in C^2\); [RAP, (6.5)] is stated for holomorphic \(f\), but its derivation in [RAP, Section 6.2] uses two derivatives only.

## 4. Program and own tests (evidence only)

- `code/check_axis.py`: read and run (exit code 0); the output is identical to `check_axis_output.txt`. It tests what STATUS.md says: random polytopes in R^3 with a rotation of order N = 2, ..., 8, and the prism of Remark 2.2 with the angle pi/(2N). The smallest quotients lie above 1 - tan^2(pi/2N), the prism attains it.
- Own programs, in `n110_AUDIT_paper_rotations_2_code/`:
  - `t_axis.py`: r_y and h_y by linear programming, d = 3 and d = 4, N = 2, 3, 4, 5, 8. The smallest r_y/h_y is 0.674, 0.829, 0.895, 0.961 for N = 3, 4, 5, 8 (bounds 0.667, 0.828, 0.894, 0.960).
  - `t_harm.py`: P_l' against a difference quotient; (4.2) for d = 3, ..., 10 and l up to 151 (the quotient stays bounded); v_l/l^2 and s_l/l^((6-d)/2) stay between positive bounds for d = 3, ..., 8; the eigenvalue of the constant functions is |Sigma| P_l'(0)^2. Random harmonics for d = 3: the mean of V is v_l up to the sampling error; the oscillation relative to v_l decreases from about 2.5 (l = 3) to about 1 (l = 21, 35), few samples.
  - `t_body.py`: (1.11) for a body without symmetry, d = 3: the relative error of P_K - M_K = V_f/2 tends to 0 with the size of f.
  - `t_osc.py`: Theorem 1.8(a), d = 3: the smallest osc V_p/(sup|p|)^2 found by local minimization is 7.5, 7.6, 5.8 for L = 3, 5, 7. No sign of a counterexample, and no sign of exponential decay.

## 5. Quotations, sources, credits

- Opened and compared: [ANRY23] (authors' version, Section 7: Problem 1 verbatim; "even in a small neighborhood of the unit ball"), [NRZ13] (p. 2 verbatim; Theorems 1, 2), [GRYZ12] (Section 4), [RYZ12] (Question 10 and the remark after it), [Gar26] (p. 37: "Parts (ii) and (iii) appear to be open", version 3.0 of 14 September 2026). All quotations are correct.
- Companion papers: [RAP] Sections 1 to 8.1 (all numbers quoted here were compared with a new build), [CS] Theorems A, C, [CPMS] Theorem 1, [SYM] introduction: described correctly. [SYM] is still a draft; the paper cites it only for "some other groups of symmetries".
- Bibliographic data of [ANRY23], [Bon26], [GRYZ12], [NRZ13], [NRZ14], [RYZ12]: Crossref, correct.
- Not opened: [Gar06], [Gro96], [Sze75], [Bon26] (p. 271 was read in the scan by an earlier checker, `catalog/recheck/LOG.md`). [Sze75, Theorem 7.32.2] is the usual bound for Jacobi polynomials; I checked (4.2) numerically.
- Nothing known is claimed as new, as far as I can see. The statements on what was known are correct.

## 6. Comparison with the sheet N110

Read: `problems/N110-…/problem.tex`, md5 c9413371da76a520bf6480e59fe2c8d4 (header, (vii), (x) to (xii), credits, "What remains open", bibliography).

- (x)(a) = Theorem 1.1, (x)(b) = Theorem 1.4 and Corollary 1.5, (x)(c) = Theorem 1.6, (xi) = Theorem 1.7, (xii) = Theorem 1.8, Corollary 1.9 and (in words) Theorem 1.10. Hypotheses and constants agree. Theorem 1.3 is on the sheet in the proof of (x)(b) and under Lemma V.
- Two sentences of the sheet say more than is proved (reason: Issue 4 of the paper). Both must be changed.

**Sheet issue 1 (minor). Header, point (4), last sentence but one.**
Old:
```
So uniqueness of the ball, if it is true, is not stable in the uniform norm.
```
New:
```
So the gap $c_2-\min M_K$ is not bounded by a multiple of the oscillation of $M_K$, not even near a ball.
```

**Sheet issue 2 (minor). "What remains open", first paragraph.**
Old:
```
By (xi) no inequality between $c_2-\min M_K$ and the oscillation of $M_K$ in $C^\alpha$, $\alpha<\frac{d-2}2$, can prove uniqueness near the ball.
```
New:
```
By (xi) no linear inequality $c_2-\min M_K\le C\,\|M_K-\min M_K\|_{C^\alpha}$, $\alpha<\frac{d-2}2$, can prove uniqueness near the ball.
```

## 7. Formal points

First page and pdfauthor "Curated by Paata Ivanisvili"; acknowledgment sentence as prescribed; no other names of companies or products, no e-mail addresses; three runs of pdflatex: no warnings, no undefined references, no overfull or underfull boxes; 10 pages, 14 references, all cited.

## 8. Optional improvements

1. Abstract, (2): "the ball is locally unique among the bodies whose ..." can be misread. Better: "near the ball there is no other body with constant $M_K$ and $P_K$ among the bodies whose ...".
2. Abstract, (3): "In every dimension $d\ge3$".
3. After Theorem 1.8: "The theorem in \cite{RAP}" -> "\cite[Theorem~1.3]{RAP}".
4. After Theorem 1.1: $M_K$ and $P_K$ do not change under translations, so the inequality $M_K(u)\ge\cos\frac\pi N\,P_K(u)$ holds also if the axis $E^\perp$ of the rotation is translated.
5. Remark 2.2 is true for $N=2$, too (both factors are $0$).
6. Section 6, (2): one may add that uniqueness, if it is true, implies stability without a rate: if $P_{K_i}\equiv\omega_n$ and $\osc M_{K_i}\to0$, then the $K_i$, suitably translated, tend to the unit ball. Proof: if a segment of length $D=\mathrm{diam}\,K$ and direction $w$ in $K$ has the midpoint $0$, then $d\,\vol(K)=\int h_K\,dS_K\ge\frac D2\int|\langle w,\theta\rangle|\,dS_K=D\,\omega_n$, and $\vol(K)$ is bounded by the isoperimetric inequality; then Blaschke's selection theorem.
